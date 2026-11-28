#!/usr/bin/env python3
"""Build Chunk 4 (Beats 29-40) for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 3 checkpoint (beat_count == 28,
running build_chunk_03.py first if needed), validates every beat with
validate_beat() (asserting 0 errors, 0 warnings, 350-500 visible words, and
~80% dialogue discipline), folds all inline W/M/N state changes and conditional
triggers, appends a crisp ~120-word chronicle entry to engine.arc_summaries,
and exports:
  - world_state.json (40 cumulative beats)
  - beats.jsonl (40 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 40 beats)
  - benchmark_qa.jsonl
  - chunk_05_handoff.md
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
CHUNK3_SCRIPT = OUT_DIR / "build_chunk_03.py"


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


def ensure_chunk_03_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-28 Chunk 3 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 28:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 3 checkpoint (Beats 1-28) first...")
        subprocess.run([sys.executable, str(CHUNK3_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 28, f"Expected Chunk 3 checkpoint at beat_count==28, got {engine.beat_count}"
    return engine


def build_chunk_04_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 29-32: First Preview pre-call, probation expiry & Halvorsen leak, live Cue 42, post-curtain loft."""

    # =========================================================================
    # BEAT 29: Thu Nov 12, 2026 - 18:45:00Z (+19 hours 27 minutes, Time Skip #1)
    # St. Mark Repertory stage-left wing before First Preview half-hour call.
    # Claire discovers retired brass lighter; Martha pushes 2-person NYT pitch;
    # Julian & Simone plant NEW TRIGGER #1: trg_ensemble_press_parity.
    # =========================================================================
    p29 = (
        "I fast-forward nineteen hours and twenty-seven minutes to Thursday evening at 6:45 PM in the "
        "stage-left wing of St. Mark Repertory, forty-five minutes before First Preview half-hour call. "
        "When Claire lifts my tarnished brass lighter out of her prop catchall drawer with two fingers "
        "and Martha steps out of the corridor waving Nadia Osei's Friday ten-thirty confirmation for just "
        "me and Simone, I do not touch the lighter or blink at Martha. Meeting Simone's eyes cleanly beside "
        "the prop table, I lay down one clear rule aloud for Claire's book: "
        '"Leave the lighter locked in stage management inventory, Claire; it is a retired prop, nothing more. '
        'And Martha, call Nadia Osei back right now with one binding press rule: Friday morning is four chairs '
        'at one table, Julian, Simone, Rafael, and Daniel on the record together, nobody speaking for another '
        'person\'s craft or private history. If you or the Times try to peel us into a two-person director-and-muse '
        'sidebar, any single member of this company walks out and freezes all press access for forty-eight hours."'
    )
    script29 = "\n".join([
        "INT. ST. MARK REPERTORY - STAGE LEFT WING - EVENING",
        "",
        "Distant vacuum hum fades across the auditorium. Claire holds a tarnished brass lighter above her open prop catchall drawer as Martha Rosen marches up clutching a cream schedule card. Simone stands beside the wardrobe rail in her black stage slip, watching without moving.",
        "",
        "JULIAN",
        f"""Leave the lighter locked in stage management inventory, Claire; it is a retired prop, nothing more. And Martha, call Nadia Osei back right now with one binding press rule: Friday morning is four chairs at one table, Julian, Simone, Rafael, and Daniel on the record together, nobody speaking for another person's craft or private history. If you or the Times try to peel us into a two-person director-and-muse sidebar, any single member of this company walks out and freezes all press access for forty-eight hours. {sc("N", "rule_or_effect", "trg_ensemble_press_parity", 75, {"name": "The Four-Chair Press Compact", "activation_status": "active", "condition": "Whenever press interviews the company during previews, Julian, Simone, Rafael, and Daniel sit at one shared table on the record and no participant may answer for another member's private biography or artistic motive; if Martha or a journalist forces a two-person director-and-muse sidebar or exploits off-clock personal disclosures, any single member may trigger an immediate walkout freezing all company press access for 48 hours.", "exceptions": ["Brief red-carpet photo calls strictly under two minutes with zero verbal Q-and-A"], "hard_invariants": ["Binds Julian equally with Martha and the press; if Julian himself breaks parity by weaponizing a colleague's private truth onstage or at the table, the compact boomerangs directly onto him"], "intensity_driver": "Heightens press-room friction as Martha and Nadia Osei chase the profitable Svengali myth", "cooldown_or_timer_hours": 24.0, "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"]}, "Julian established the Four-Chair Press Compact aloud before Claire, Simone, and Martha prior to First Preview", trigger_id="trg_ensemble_press_parity", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"])}""",
        "",
        "Claire weighs the closed brass case on her palm, glances once at Simone, and drops it into a labeled brown envelope.",
        "",
        "CLAIRE",
        f"""Logged under non-show personal property held by stage management, six-forty-six PM. {sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "Discovered Julian permanently retired his brass lighter into stage-management props", "emotional": "sharp_protective_precision -> quietly_approving_steadiness"}, "Claire discovered and sealed the retired brass lighter in stage management inventory")}""",
        "I have a seventy-five-minute countdown to curtain, Martha. If you are renegotiating New York Times seating, do it off my prop table.",
        "",
        "Martha taps the cream card against her palm, mouth pulling into a thin, sharp line.",
        "",
        "MARTHA",
        "You two really are allergic to easy money. Nadia Osei's editor cleared a two-thousand-word Sunday Arts anchor specifically because I pitched the friction between an avant-garde provocateur and his fearless lead.",
        f"""You put four polite artists around a mezzanine coffee urn talking about collaborative democracy, and Nadia files six hundred words on page nine while we bleed midweek grosses in January. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "energized_commercial_partnership -> clipped_combative_calculation", "knowledge_gained": "Learned Julian permanently retired the brass lighter and joined Simone in demanding a four-chair NYT press table"}, "Martha collided with Julian and Simone's unified Four-Chair Press Compact")}""",
        "",
        "SIMONE",
        "Then tell her editor to run a profile of your accountant, Martha. Nobody calls me a muse in the New York Times while Rafael holds half that porch on his back every night.",
        "Four chairs at ten-thirty tomorrow morning, or Nadia can transcribe the sound of an empty lounge.",
        "",
        "Martha studies Simone for two silent seconds, then pulls her phone from her blazer pocket.",
        "",
        "MARTHA",
        "Fine. Four chairs in the mezzanine lounge tomorrow at ten-thirty sharp. I will text Nadia before house opens.",
        "Just pray she still cares about collaborative democracy once she sits across from you, Julian. Because twenty minutes ago Nadia emailed my publicist asking why Peter Halvorsen stayed at the St. Regis until four o'clock this afternoon instead of boarding his eight-fifteen flight to Chicago.",
    ])

    beat29 = {
        "turn_metadata": {
            "beat_id": 29,
            "scene_title": "Four Chairs and an Unboarded Flight",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-12T18:45:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 6:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 27 minutes",
            "calendar_check": "Advances monotonically +19h 27m from Wednesday 2026-11-11T23:18:00Z to Thursday 2026-11-12T18:45:00Z (First Preview evening, 75 minutes before 8:00 PM curtain).",
            "why_cut_here": "Pays off Claire discovering the retired lighter and Simone's ensemble press demand, plants the Four-Chair Press Compact, and cuts on Martha revealing Peter Halvorsen delayed his Chicago flight until 4:00 PM and sparked Nadia Osei's inquiry.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want Martha to lock a four-chair ensemble press table with Nadia Osei; Martha wants a high-heat two-person director-and-muse narrative to protect January grosses.",
                    "what_if_they_fail": "Nadia Osei prints a Svengali myth sidelining Rafael and exposing Friday's Equity citation unchecked.",
                    "why_now": "First Preview opens in 75 minutes and Martha must confirm Friday morning's 10:30 AM NYT table before house doors open.",
                },
                "value_charge_flip": "post_dress_calm: secure -> punctured_by_halvorsen_delay",
                "active_opposition_and_clock": "75 minutes until First Preview curtain (and Martha's probation expiration); Peter Halvorsen stayed in Manhattan eight extra hours before flying out.",
                "someone_behaves_badly": "Martha dismisses the company's ensemble solidarity as 'allergic to easy money' and waits until after conceding four chairs to drop the Halvorsen bomb.",
            },
            "core_problem": "IS: Julian and Simone have finally unified around transparent ensemble craft, yet Halvorsen lingered in Manhattan all day feeding press curiosity. SHOULD: Winning tech week cleanly ought to have closed the Halvorsen chapter.",
            "pressure_and_dilemma": "Julian cannot cancel the NYT table without handing Nadia a vacuum full of Halvorsen's whispers, yet walking into a four-chair interview with Halvorsen's afternoon shadow hanging over the room puts every member of the company in live crossfire.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "75 minutes remain until 8:00 PM First Preview curtain lifts the probation leash; Julian keeps the conversation fully open in front of Claire.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On theater property; Julian reinforces parity seamlessly by backing Simone's four-chair demand and retiring the lighter publicly.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Active in Claire's tab four; protects Act Two beats tonight while Halvorsen shifts from tech disruption to press/investor flanking.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Armed for live First Preview Cue Forty-Two in front of 500 paying seats.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Newly planted press-room compact; collides directly with Martha's Svengali marketing angle and Nadia Osei's investigative trail.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Claire sealed the retired brass lighter in stage management inventory",
                        "Martha agreed to four chairs for Friday's 10:30 AM NYT table",
                        "Peter Halvorsen delayed his Chicago flight until 4:00 PM and Nadia Osei already asked about it",
                    ],
                    "falsely_believes": [
                        "Halvorsen probably only met Nadia Osei for coffee to vent wounded pride",
                    ],
                    "hides": [
                        "Sharp protective concern that Halvorsen may have also contacted someone with real financial power over the show",
                    ],
                    "must_not_know": [
                        "That Halvorsen actually had a two-hour lunch with lead investor Arthur Lindholm at the St. Regis",
                    ],
                    "nested_tom": [
                        "Simone believes Martha is angrier about losing control of the Times narrative than she is letting on",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Julian voluntarily surrendered his brass lighter into her prop drawer last night",
                        "Four-Chair Press Compact is set for Friday 10:30 AM",
                        "Halvorsen stayed at the St. Regis until 4:00 PM",
                    ],
                    "falsely_believes": [
                        "Lead investor Arthur Lindholm is arriving tonight purely as a routine preview celebration",
                    ],
                    "hides": [
                        "Quiet respect for Julian not reaching for the brass lighter once when she held it up",
                    ],
                    "must_not_know": [
                        "Lindholm's afternoon meeting with Halvorsen until the house manager flags Lindholm's early arrival",
                    ],
                    "nested_tom": [
                        "Claire believes Martha will still try to steer Nadia before 10:30 AM tomorrow",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Julian permanently retired the lighter and backed Simone's four-chair press compact",
                        "Nadia Osei emailed her publicist asking about Peter Halvorsen's extended St. Regis stay",
                    ],
                    "falsely_believes": [
                        "Halvorsen stayed late purely to take a routine meeting with a Chicago donor or agent",
                    ],
                    "hides": [
                        "Real unease that Nadia Osei's inquiry about Halvorsen may also uncover Tuesday's Sardi's lawyer meeting",
                    ],
                    "must_not_know": [
                        "That Halvorsen met her own lead investor Arthur Lindholm directly behind her back at the St. Regis",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will have to prove his brilliance to Nadia tomorrow morning or watch the profile turn toxic",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "First Preview half-hour is in 45 minutes and his cousin from Newark is already en route to row six",
                    ],
                    "falsely_believes": [
                        "Halvorsen flew back to Chicago at 8:15 AM and is completely out of their lives",
                    ],
                    "hides": [
                        "Warm anticipation of finally playing Act Two in front of a paying Broadway crowd",
                    ],
                    "must_not_know": [
                        "Martha originally tried to exclude him from Friday's NYT table",
                    ],
                    "nested_tom": [
                        "Rafael believes the company is walking into First Preview completely united",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "First Preview house is 100 percent sold out and his Guild timing rider sits locked in Claire's binder",
                    ],
                    "falsely_believes": [
                        "Nadia Osei's Friday piece will focus on the play's pared-down writing",
                    ],
                    "hides": [
                        "First-preview stomach butterflies masked behind checking his sister's house seats",
                    ],
                    "must_not_know": [
                        "Halvorsen delayed his flight until 4:00 PM or spoke to press/investors",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian and Simone are handling Martha cleanly backstage",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "He briefed lead investor Arthur Lindholm at the St. Regis over lunch and dropped a quiet background tip to Nadia Osei's desk before boarding his 4:00 PM O'Hare flight",
                    ],
                    "falsely_believes": [
                        "Julian will fold back into defensive control tricks the moment Nadia Osei corners him under investor eyes",
                    ],
                    "hides": [
                        "Quiet satisfaction sitting in first class over Lake Erie knowing Tuesday's extension vote now has leverage",
                    ],
                    "must_not_know": [
                        "Julian permanently surrendered his brass lighter to Claire's prop inventory",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Arthur Lindholm will attend tonight's preview looking for cracks beneath the surface",
                    ],
                },
            },
            "cause_and_effect": "Julian retired the brass lighter and agreed to back Simone's ensemble press demand under the ghost light in Beat 28 -> Because of that, Claire seals the lighter in props and Julian plants the Four-Chair Press Compact against Martha's muse pitch -> Irreversible consequence: Martha concedes four chairs for Friday 10:30 AM while revealing Peter Halvorsen delayed his Chicago flight until 4:00 PM and triggered Nadia Osei's suspicion.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Explodes in anger and threatens to fire Julian before curtain.",
                    "original_chosen_reaction": "Concedes the four chairs briskly like a veteran producer preserving curtain morale, then drops the Halvorsen flight-delay email as a cold reality check.",
                    "new_light_reframe": "Shows Martha is fighting on commercial arithmetic, not petty pride, while proving Halvorsen left a live minefield behind.",
                    "voice_fingerprint_check": "Broadway business-office cadence ('Sunday Arts anchor', 'bleed midweek grosses in January').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Thanks Julian warmly for defending her honor.",
                    "original_chosen_reaction": "Slices Martha's muse pitch down with dry sarcasm and immediately names Rafael's share of the porch.",
                    "new_light_reframe": "Demonstrates Simone's solidarity is architectural and proud, never dependent on Julian rescuing her.",
                    "voice_fingerprint_check": "Dry, cutting Broadway lead wit ('run a profile of your accountant', 'transcribe the sound of an empty lounge').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Dramatically asks Julian why he gave up his lighter.",
                    "original_chosen_reaction": "Logs the lighter deadpan as non-show personal property and kicks Martha's press fight off her prop table.",
                    "new_light_reframe": "Keeps stage management fiercely neutral and grounded as curtain approaches.",
                    "voice_fingerprint_check": "Crisp ledger shorthand ('six-forty-six PM', 'seventy-five-minute countdown').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Leaving the lighter sealed feels lighter in his pocket, yet Halvorsen's eight unaccounted Manhattan hours spark immediate tactical vigilance.",
                    "whole_life_pressure": "His dry-cleaned preview jacket still smells faintly of cedar from the tailor bag.",
                    "sensory_perceptions": {
                        "sight": "Dull brass disappearing into Claire's brown paper envelope; Martha's neat manicure tapping the cream card.",
                        "hearing": "Distant auditorium vacuum clicking off; usher voices tuning up in the lobby.",
                        "touch_and_kinesthetics": "Empty wool coat pockets resting flat against his ribs.",
                        "smell": "Stage dust, fresh garment steam, faint citrus from Martha's perfume.",
                        "taste": "Clean mint from a lozenge.",
                    },
                    "triggered_memories": ["A West End press officer warning him once that dismissed consultants never leave town before lunch."],
                    "emotions": {
                        "surface_emotion": "steady_commanding_poise",
                        "hidden_underlying_emotion": "alert_anticipation_of_halvorsen_counterstrike",
                    },
                    "needs": ["Keep First Preview spotless through 8:00 PM curtain and uncover who Halvorsen saw before 4:00 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pride in watching Julian back the four-chair rule without flinching mixes with instant radar over Halvorsen's delayed departure.",
                    "whole_life_pressure": "Her vocal steamer is still warming in dressing room two.",
                    "sensory_perceptions": {
                        "sight": "Claire sealing the lighter away cleanly; Martha's tight half-smile.",
                        "hearing": "Rafael laughing once upstairs near the dressing-room stairwell.",
                        "touch_and_kinesthetics": "Cool silk slip against her collarbones; bare soles steady on black stage linoleum.",
                        "smell": "Eucalyptus steam and pine floor cleaner.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Reading a 2022 profile of a female star that praised her director nine times before mentioning her training."],
                    "emotions": {
                        "surface_emotion": "cool_dry_resolve",
                        "hidden_underlying_emotion": "fierce_gratitude_sharpening_into_alertness",
                    },
                    "needs": ["Protect her vocal focus for curtain while making sure Rafael is briefed before Friday morning"],
                    "intentions": "Finish vocal warm-up and refuse to let Halvorsen rattle First Preview.",
                    "internal_monologue": "He did not even glance back at that envelope when Claire folded the flap. Good. Now let us figure out whose ear Peter Halvorsen rented between breakfast and four o'clock before Nadia sits down tomorrow.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive commercial alarm at losing her cleanest press hook colliding with irritation over Nadia's unexpected Halvorsen question.",
                    "whole_life_pressure": "Lead investor Arthur Lindholm texted twenty minutes ago saying he is arriving early for row four.",
                    "sensory_perceptions": {
                        "sight": "Julian and Simone standing two feet apart with zero nervous twitching.",
                        "hearing": "Lobby doors unbolting as house management preps the Playbill stacks.",
                        "touch_and_kinesthetics": "Phone buzzing softly in her blazer pocket with another publicist ping.",
                        "smell": "Dusty velvet curtains and fresh ink on Playbills.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["A 2019 drama that opened to raves and still closed in eleven weeks for lack of a front-page story."],
                    "emotions": {
                        "surface_emotion": "crisp_pragmatic_command",
                        "hidden_underlying_emotion": "quiet_suspicion_about_halvorsen_afternoon",
                    },
                    "needs": ["Keep Friday's Times story profitable and figure out why Nadia asked about the St. Regis"],
                    "intentions": "Text Nadia confirming four chairs and greet Arthur Lindholm in the lobby before half-hour.",
                    "internal_monologue": "Four chairs it is. Fine, let them try selling restraint to the Sunday Arts desk. What bothers me is why Peter did not get on the plane I paid for at eight-fifteen.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Protective stage-manager discipline smoothing out pre-curtain static.",
                    "whole_life_pressure": "Spot operator called in with a mild head cold; backup deck hand is shadowing booth cues.",
                    "sensory_perceptions": {
                        "sight": "Neat brown prop envelope labeled with Julian's initials.",
                        "hearing": "Dimmer rack humming steadily backstage.",
                        "touch_and_kinesthetics": "Cool metal weight of the lighter vanishing inside the locked drawer.",
                        "smell": "Electrical warmth and gaffer tape.",
                        "taste": "Plain club soda.",
                    },
                    "triggered_memories": ["Her first Broadway First Preview where a producer started an argument in the wings ten minutes to places."],
                    "emotions": {
                        "surface_emotion": "clipped_procedural_calm",
                        "hidden_underlying_emotion": "quiet_relief_seeing_julian_empty_handed",
                    },
                    "needs": ["Clear the wing, call half-hour at 7:30 PM, and get curtain up cleanly at 8:00 PM"],
                    "intentions": "Lock the prop drawer, check lobby readiness with house management, and call half-hour.",
                    "internal_monologue": "Brass lighter locked, probation lifting in seventy-five minutes, and Martha still cannot resist dropping a hand grenade on my prop table. Everybody out of my wing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Buoyant preview adrenaline grounded by Monday's craft clarity.",
                    "whole_life_pressure": "Double-checking that his cousin's two tickets are waiting cleanly at Will Call.",
                    "sensory_perceptions": {
                        "sight": "Freshly steamed wool porch coat hanging on dressing room three's hook.",
                        "hearing": "Distant street sirens muffled behind brick.",
                        "touch_and_kinesthetics": "Warm water splashing over his wrists at the sink.",
                        "smell": "Soap and pressed wool.",
                        "taste": "Tap water.",
                    },
                    "triggered_memories": ["His first off-Broadway preview when his mother sat in row three beaming."],
                    "emotions": {
                        "surface_emotion": "loose_electric_readiness",
                        "hidden_underlying_emotion": "deep_pride_in_belonging_on_this_stage",
                    },
                    "needs": ["Stay loose and save his breath for Act Two"],
                    "intentions": "Check Will Call via Claire's assistant and run vocal sirens.",
                    "internal_monologue": "Five hundred paying seats and my cousin in row six. Let us give them a porch they remember on the PATH train home.",
                    "offscreen_activity": "Confirms his cousin's Will Call tickets with the assistant stage manager and warms up quietly in dressing room three.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Authorial pride tempered by pre-preview superstition.",
                    "whole_life_pressure": "His sister and her two neighbors are grabbing early pasta on Ninth Avenue before curtain.",
                    "sensory_perceptions": {
                        "sight": "Fresh glossy Playbill bearing his name on the cover.",
                        "hearing": "Quiet murmur of early ticket holders lining up under the St. Mark marquee.",
                        "touch_and_kinesthetics": "Capped red pen tucked firmly inside his breast pocket.",
                        "smell": "Fresh print ink and damp November pavement.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Standing in the back of a regional theater in 2019 watching an audience lean forward together for the first time."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_poise",
                        "hidden_underlying_emotion": "quiet_gratitude_that_the_script_survived_intact",
                    },
                    "needs": ["Take his seat in row seven cleanly before house opens"],
                    "intentions": "Walk through the stage door to wish Simone and Rafael a quiet break-a-leg before half-hour.",
                    "internal_monologue": "Capped pen, stamped Guild rider, sold-out house. First time in a decade I am not dreading hearing my own second act aloud.",
                    "offscreen_activity": "Stands briefly across 44th Street watching the First Preview ticket line form before heading in through the stage door.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cool professional vengeance disguised as prudent investor counsel.",
                    "whole_life_pressure": "Landing at O'Hare in twenty minutes with an 8:30 PM Chicago board dinner ahead.",
                    "sensory_perceptions": {
                        "sight": "Chicago skyline lights breaking beneath gray cloud cover through the cabin oval.",
                        "hearing": "Jet flaps whining low during final descent.",
                        "touch_and_kinesthetics": "Cool glass of sparkling water against his fingertips.",
                        "smell": "Recycled cabin air and espresso.",
                        "taste": "Mineral water and lime.",
                    },
                    "triggered_memories": ["Arthur Lindholm nodding slowly across the St. Regis corner table at 1:30 PM."],
                    "emotions": {
                        "surface_emotion": "aristocratic_detachment",
                        "hidden_underlying_emotion": "sharp_curiosity_whether_julian_cracks_under_press_light",
                    },
                    "needs": ["Keep his hands spotless while Lindholm and Nadia Osei apply pressure on their own"],
                    "intentions": "Land in Chicago, check Friday's Times online edition, and wait for Arthur Lindholm's call.",
                    "internal_monologue": "I never touched a single word of Daniel's play. I merely answered an old friend's lunch invitation at the St. Regis and returned a reporter's background inquiry. Let us see how saintly Julian Kaczmarek stays once the lights turn bright.",
                    "offscreen_activity": "Lands at Chicago O'Hare after spending his delayed Manhattan afternoon briefing lead investor Arthur Lindholm and speaking on background with Nadia Osei's desk.",
                },
            ],
        },
        "screenplay_beat": {"script": script29},
        "player_handoff": {
            "active_dilemma": "The Four-Chair Press Compact is set for Friday at 10:30 AM and the brass lighter is sealed in props, yet Martha just revealed Peter Halvorsen stayed at the St. Regis until 4:00 PM and Nadia Osei is already asking why.",
            "prompt": "With seventy-five minutes left until First Preview curtain lifts Martha's probation leash, how do you navigate pre-curtain countdown and Halvorsen's lingering shadow?",
        },
    }

    # =========================================================================
    # BEAT 30: Thu Nov 12, 2026 - 19:56:00Z (+1 hour 11 minutes)
    # Four minutes to First Preview curtain at St. Mark tech booth / back aisle.
    # Reveals Arthur Lindholm in Row 4 (met Halvorsen at St. Regis) & Nadia Osei in Row 9.
    # At 8:00 PM curtain, trg_martha_probation_leash EXPIRES EXPLICITLY!
    # =========================================================================
    p30 = (
        "I step forward seventy-one minutes to 7:56 PM at the rear aisle beside Claire's lighting booth "
        "as five hundred paying voices swell beneath the St. Mark chandelier and house ushers close the "
        "brass lobby doors. Spotting Nadia Osei taking her notebook seat in row nine while Martha glides "
        "down to row four beside a silver-haired financier I recognize instantly as lead backer Arthur "
        "Lindholm, I lean once to Claire's headset rail and say quietly: "
        '"Four minutes to eight, Claire. Keep the porch levels locked exactly where we set them last night, '
        'do not let Martha pull a single backstage runner during intermission, and note the exact second '
        'curtain clears eight o\'clock in your ledger so Martha\'s Open-Door Probation closes clean on the record."'
    )
    script30 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR AUDITORIUM & BOOTH - NIGHT",
        "",
        "Five hundred theatergoers settle across crimson velvet. Down in row nine, Nadia Osei clicks a slim pen against her Playbill. In row four, Martha Rosen leans beside silver-haired investor Arthur Lindholm as house doors latch shut. Julian stands calmly beside Claire's booth window.",
        "",
        "JULIAN",
        "Four minutes to eight, Claire. Keep the porch levels locked exactly where we set them last night, do not let Martha pull a single backstage runner during intermission, and note the exact second curtain clears eight o'clock in your ledger so Martha's Open-Door Probation closes clean on the record.",
        "",
        "Claire checks her glowing booth clock, tapping one finger briskly beside her headset mic.",
        "",
        "CLAIRE",
        "Already underlined in blue ink, Julian. Three minutes and forty seconds.",
        f"""Though you should know before house goes to half: house manager told me Arthur Lindholm pulled up to Forty-Fourth straight from a two-hour afternoon sit-down at the St. Regis with Peter Halvorsen. {sc("W", "person_or_agent", "npc_lindholm", 50, {"location": "row_four_auditorium", "age": 62, "role": "lead_investor", "emotional": "suave_evaluating_reserve", "knowledge_gained": "Briefed directly by Peter Halvorsen at the St. Regis on Julian's London brass-lighter history and Friday's Equity citation"}, "Lead investor Arthur Lindholm arrived in row four straight from a private St. Regis lunch with Peter Halvorsen")}""",
        f"""Martha did not even know they met until Lindholm mentioned Halvorsen's name in the lobby ten minutes ago. She nearly dropped her Playbill. {sc("M", "person_or_agent", "pc_julian", 50, {"knowledge_gained": "Learned Peter Halvorsen spent his delayed afternoon briefing lead investor Arthur Lindholm at the St. Regis before flying to Chicago"}, "Claire relayed the house manager's lobby report about Halvorsen and Lindholm")}""",
        "",
        "Daniel slips into the shadow behind the rear standing rail, glancing down toward row four without raising his voice.",
        "",
        "DANIEL",
        "Look at Arthur Lindholm's posture down there, Julian. That is not a man checking whether our lighting gels flatter the clapboard. He is pricing a transfer option and deciding whose name sells January.",
        "Good news for you: my Guild Comma Firewall is clipped inside Claire's binder, and Rafael just told me in the wings his cousin drove ninety minutes from Newark just to watch him tear the roof off Act Two. Keep your hands off the console and let them run.",
        "",
        "Down in row four, Lindholm turns his head briefly toward the rear booth, lifting two fingers in a polished, unreadable salute before facing the dark curtain.",
        "",
        "CLAIRE (OVER HEADSET)",
        "House doors sealed. Standby Lights One, Sound One. Clock hits eight o'clock sharp.",
        f"""Entering into the official St. Mark Equity ledger: First Preview curtain rises eight-zero-zero PM, zero infractions, Martha Rosen Open-Door Probation expired clean on schedule. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 75, {"activation_status": "active -> expired", "intensity_level": "expired_cleanly_at_first_preview_curtain"}, "First Preview curtain rose at 8:00 PM sharp with zero infractions, formally expiring Martha's Open-Door Probation Leash", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}""",
        "House to half. House out. Sound One and Lights One, go.",
        "",
        "Golden chandelier bulbs dim smoothly into velvet darkness. Rain swells softly across the sound system as the heavy curtain lifts onto the lone clapboard porch.",
    ])

    beat30 = {
        "turn_metadata": {
            "beat_id": 30,
            "scene_title": "Eight Sharp and Row Four",
            "location_id": "lighting_booth",
            "in_world_timestamp": "2026-11-12T20:00:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 8:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from 18:45:00Z across the 7:56 PM booth briefing through exact 8:00 PM First Preview curtain (2026-11-12T20:00:00Z).",
            "why_cut_here": "Pays off Halvorsen's unaccounted Manhattan afternoon by unveiling lead investor Arthur Lindholm in row four, explicitly expires Martha's Open-Door Probation Leash at 8:00 PM sharp, and cuts as First Preview curtain rises into darkness.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants a spotless 8:00 PM probation closure and clean First Preview run; Lindholm wants to assess whether Julian's controversial aura can carry a six-month extension or requires Halvorsen.",
                    "what_if_they_fail": "Any stumble in front of Lindholm and Nadia Osei hands Halvorsen's Chicago camp immediate financial leverage.",
                    "why_now": "The 8:00 PM First Preview curtain simultaneously closes Martha's probation leash and opens a far larger investor-and-press battlefield.",
                },
                "value_charge_flip": "institutional_threat: union_probation_closed -> investor_press_pincer_opened",
                "active_opposition_and_clock": "Lead investor Arthur Lindholm (briefed by Halvorsen) in row four + NYT writer Nadia Osei in row nine as the live two-hour preview begins.",
                "someone_behaves_badly": "Arthur Lindholm deliberately offers Julian a cool, proprietorial two-finger salute from row four after taking a secret St. Regis lunch with Julian's would-be replacement.",
            },
            "core_problem": "IS: Julian just defeated Martha's probation leash cleanly on the record, yet Halvorsen bypassed Martha altogether to brief the man who holds the show's extension money. SHOULD: Passing Equity and reaching First Preview curtain should secure creative sovereignty.",
            "pressure_and_dilemma": "Julian can no longer touch a single actor or cue once curtain rises—his entire defense against Halvorsen, Lindholm, and Nadia Osei now rests strictly on the live unassisted truth Simone and Rafael built onstage.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Explicitly expired in Claire's Equity logbook at 8:00 PM First Preview curtain with zero infractions.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Inactive onstage; Simone enters First Preview under full unconditioned partnership.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel affirms the Guild firewall remains locked in Claire's binder against any post-preview investor tampering.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Counting down toward live Act Two execution in ~108 minutes before 500 paying seats.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Armed for Friday 10:30 AM while Nadia Osei watches tonight's performance from row nine.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": [
                        "Martha's Open-Door Probation officially expired at 8:00 PM sharp",
                        "Arthur Lindholm came straight from a two-hour St. Regis meeting with Peter Halvorsen",
                        "Martha was blindsided by Lindholm mentioning Halvorsen in the lobby",
                    ],
                    "falsely_believes": [
                        "Lindholm will wait until next week's box-office tally before pushing any commercial demands",
                    ],
                    "hides": [
                        "Genuine pride calling First Preview curtain for a company that survived tech week clean",
                    ],
                    "must_not_know": [
                        "The exact contents of Halvorsen's background tip to Nadia Osei",
                    ],
                    "nested_tom": [
                        "Claire believes Martha is furious at Halvorsen for going around her to Lindholm",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Arthur Lindholm is seated in row four evaluating the extension",
                        "Nadia Osei is watching from row nine",
                        "Rafael's cousin from Newark is seated in row six",
                    ],
                    "falsely_believes": [
                        "Julian's calm tonight means Friday's press interview will stay squarely about the text",
                    ],
                    "hides": [
                        "Quiet awe watching five hundred strangers hush simultaneously for his opening rain cue",
                    ],
                    "must_not_know": [
                        "That Halvorsen specifically briefed Lindholm on Julian's London brass-lighter reputation",
                    ],
                    "nested_tom": [
                        "Daniel believes Lindholm is looking for a reason to monetize controversy if the play hits",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Arthur Lindholm met privately with Peter Halvorsen at the St. Regis behind her back",
                        "Probation just expired cleanly at 8:00 PM",
                    ],
                    "falsely_believes": [
                        "She can still steer Lindholm smoothly once tonight's audience erupts",
                    ],
                    "hides": [
                        "Sharp territorial anger at Halvorsen bypassing her to whisper in her lead financier's ear",
                    ],
                    "must_not_know": [
                        "That Halvorsen's camp also fed a blind item about her Tuesday Sardi's dinner to StageWire",
                    ],
                    "nested_tom": [
                        "Martha believes Lindholm expects Julian to either melt down or prove bankable tonight",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Peter Halvorsen told him Julian's brilliance comes from razor-edge psychological tension and warned him about Friday's Equity citation",
                        "Nadia Osei is writing a major New York Times feature tomorrow morning",
                    ],
                    "falsely_believes": [
                        "Julian is still secretly using offstage psychological leverage to generate Simone's electricity",
                    ],
                    "hides": [
                        "Readiness to put $1.8 million in extension escrow behind the show only if Julian leans into the marketable 'Architect of Silence' mystique",
                    ],
                    "must_not_know": [
                        "That Julian permanently retired the brass lighter and committed to the Four-Chair Press Compact",
                    ],
                    "nested_tom": [
                        "Lindholm believes Martha will fall into line once he ties extension cash to publicity branding",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Curtain is rising on First Preview with a packed house and Claire just closed the probation clock",
                    ],
                    "falsely_believes": [
                        "The lobby chatter is just ordinary Broadway opening-week buzz",
                    ],
                    "hides": [
                        "Steady, exhilarated focus holding her opening mark in the dark",
                    ],
                    "must_not_know": [
                        "Arthur Lindholm's afternoon St. Regis lunch with Halvorsen",
                    ],
                    "nested_tom": [
                        "Simone believes Julian is standing quietly by the booth trusting her and Rafael completely",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "His cousin is seated in row six and First Preview is live",
                    ],
                    "falsely_believes": [
                        "Tonight is pure victory after winning tech week",
                    ],
                    "hides": [
                        "Electric gratitude feeling the rumble of five hundred people go silent",
                    ],
                    "must_not_know": [
                        "Arthur Lindholm's presence in row four or Halvorsen's Manhattan afternoon",
                    ],
                    "nested_tom": [
                        "Rafael believes tonight's run will lock his standing on Broadway for good",
                    ],
                },
            },
            "cause_and_effect": "Martha revealed Halvorsen's delayed 4:00 PM departure in Beat 29 -> Because of that, Claire flags the house manager's report that Halvorsen spent two hours briefing lead investor Arthur Lindholm at the St. Regis right before curtain -> Irreversible consequence: Martha's probation leash expires cleanly at 8:00 PM just as a deadlier investor-and-press pincer locks onto First Preview.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Panics about Lindholm meeting Halvorsen and delays curtain.",
                    "original_chosen_reaction": "Delivers the St. Regis intelligence cleanly in two crisp sentences, logs Martha's probation expiry on the exact second of 8:00 PM, and calls Lights One without dropping a beat.",
                    "new_light_reframe": "Anchors the institutional shift in hard timestamps while proving stage management runs the room cleanly.",
                    "voice_fingerprint_check": "Headset-clipped calling rhythm ('Already underlined in blue ink', 'House to half. House out.').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives Julian an inspirational pep talk about believing in art.",
                    "original_chosen_reaction": "Reads Lindholm's row-four posture like an experienced veteran ('pricing a transfer option') and tells Julian to keep his hands off the console.",
                    "new_light_reframe": "Shows Daniel's alliance with Julian is grounded in unsentimental craft solidarity rather than hero-worship.",
                    "voice_fingerprint_check": "Dry observant playwright phrasing ('pricing a transfer option and deciding whose name sells January').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Relief of seeing Martha's probation closed yields instantly to sharp strategic awareness of Lindholm's row-four salute.",
                    "whole_life_pressure": "His phone sits powered off inside his coat pocket for the duration of the performance.",
                    "sensory_perceptions": {
                        "sight": "Arthur Lindholm's cool two-finger salute from row four; chandelier bulbs fading to velvet black.",
                        "hearing": "Five hundred voices dropping into hush; low analog rain track swelling across the speakers.",
                        "touch_and_kinesthetics": "Cool painted rail of the lighting booth beneath his fingertips.",
                        "smell": "Warm house velvet, faint wool, dry theater dust.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching a London financier clap politely in row three two days before pulling transfer money."],
                    "emotions": {
                        "surface_emotion": "watchful_still_composure",
                        "hidden_underlying_emotion": "fierce_curiosity_testing_pure_craft_against_money",
                    },
                    "needs": ["Watch Act Two hold cleanly under live audience pressure without interfering"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Peak calling focus locking out lobby politics the second her headset clicks live.",
                    "whole_life_pressure": "Backup deck hand in the wings needs crisp early standbys on Act One transitions.",
                    "sensory_perceptions": {
                        "sight": "Blue ink line marking 8:00 PM probation closure; glowing amber cue monitor.",
                        "hearing": "Deck crew confirming places cleanly over channel two.",
                        "touch_and_kinesthetics": "Plastic headset band resting snug behind her ears.",
                        "smell": "Warm dimmer electronics and faint coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Calling opening night of her first Broadway transfer three years ago."],
                    "emotions": {
                        "surface_emotion": "laser_operational_calm",
                        "hidden_underlying_emotion": "quiet_triumph_closing_probation_clean",
                    },
                    "needs": ["Call a spotless First Preview through final blackout"],
                    "intentions": "Run every light and sound cue to the exact tenth of a second.",
                    "internal_monologue": "Eight sharp. Probation dead and buried. Let Lindholm and Halvorsen play chess after curtain; right now this house belongs to the actors.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective playwright radar watching both the audience's breathing and row four's money.",
                    "whole_life_pressure": "Spotted his sister smiling nervously from row ten moments before house lights faded.",
                    "sensory_perceptions": {
                        "sight": "Gold curtain rising smoothly over the dark clapboard sill.",
                        "hearing": "First collective hush rolling back from the orchestra floor.",
                        "touch_and_kinesthetics": "Capped red pen pressed flat against his breastbone inside his jacket.",
                        "smell": "Old cedar paneling and faint perfume from the mezzanine.",
                        "taste": "Dry mouth from anticipation.",
                    },
                    "triggered_memories": ["Sitting in the back of a 99-seat basement theater ten years ago wondering if anyone would ever listen this quietly."],
                    "emotions": {
                        "surface_emotion": "dry_wry_vigilance",
                        "hidden_underlying_emotion": "deep_unmistakable_pride",
                    },
                    "needs": ["Hear his play land honestly on five hundred paying strangers"],
                    "intentions": "Stay at the standing rail through Act Two and gauge every breath.",
                    "internal_monologue": "Look at them go dead quiet before a single word is spoken. Try pricing that in a spreadsheet, Lindholm.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold fury at Halvorsen's backchannel lunch disguised behind smooth host poise.",
                    "whole_life_pressure": "Must manage Lindholm at intermission without letting him see she was blindsided.",
                    "sensory_perceptions": {
                        "sight": "Lindholm's silver watch gleaming once before blackout.",
                        "hearing": "Rain sound cue sweeping smoothly overhead.",
                        "touch_and_kinesthetics": "Stiff Playbill spine crisp between her fingers.",
                        "smell": "Lindholm's dry cedar cologne.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Cutting a consultant out of a 2017 partnership for talking directly to her syndicate."],
                    "emotions": {
                        "surface_emotion": "poised_producer_charm",
                        "hidden_underlying_emotion": "icily_furious_at_halvorsen_end_run",
                    },
                    "needs": ["Ensure First Preview dazzles Lindholm so she dictates Friday's terms"],
                    "intentions": "Watch the crowd reaction like a hawk and intercept Lindholm at intermission.",
                    "internal_monologue": "Peter Halvorsen went straight to my lead syndicate chair at the St. Regis. Fine. Wait until Arthur hears five hundred people stop breathing in Act Two.",
                    "offscreen_activity": "Seats herself beside Arthur Lindholm in row four, hiding her irritation over Halvorsen's St. Regis backchannel while tracking audience response.",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic reporter discipline scanning for cracks between myth and craft.",
                    "whole_life_pressure": "Arts editor wants a crisp draft angle filed by 4:00 PM Friday for early online publication.",
                    "sensory_perceptions": {
                        "sight": "Porch set emerging cleanly in cool amber light; Martha leaning briefly toward Lindholm five rows ahead.",
                        "hearing": "Crowd settling with unusual attentiveness.",
                        "touch_and_kinesthetics": "Spiral reporter's pad balanced cleanly across her knee.",
                        "smell": "Fresh Playbill ink.",
                        "taste": "Faint black tea.",
                    },
                    "triggered_memories": ["Interviewing London actress Hannah Doyle by phone this afternoon about Julian's brass lighter."],
                    "emotions": {
                        "surface_emotion": "calm_observant_neutrality",
                        "hidden_underlying_emotion": "sharp_investigative_intrigue",
                    },
                    "needs": ["Watch whether the work onstage is genuine mastery or coercive theater"],
                    "intentions": "Take precise live notes on Act Two's silence and send Julian her formal pre-interview fact-check email by 7:30 AM tomorrow.",
                    "internal_monologue": "Hannah Doyle's London quote was sharp, and the anonymous Chicago consultant sounded eager to settle a score. Now show me what actually happens onstage.",
                    "offscreen_activity": "Observes First Preview from row nine, logging Martha's seating beside Arthur Lindholm and tracking audience reaction ahead of Friday's interview.",
                },
            ],
        },
        "screenplay_beat": {"script": script30},
        "player_handoff": {
            "active_dilemma": "Martha's Open-Door Probation has formally expired at 8:00 PM, but Arthur Lindholm is seated in row four straight from a private lunch with Peter Halvorsen while Nadia Osei watches from row nine.",
            "prompt": "Jump forward to Act Two, Cue Forty-Two live in front of five hundred paying seats—how do you watch the Three-Count Porch Threshold Pact meet its first real audience?",
        },
    }

    # =========================================================================
    # BEAT 31: Thu Nov 12, 2026 - 21:48:00Z (+1 hour 48 minutes)
    # Live First Preview Act II Climax — Cue 42 before 500 paying seats!
    # trg_three_count_porch_silence FIRES live through a row-four phone chime!
    # =========================================================================
    p31 = (
        "I fast-forward one hour and forty-eight minutes to 9:48 PM at the back standing rail as Act Two "
        "reaches Cue Forty-Two in front of five hundred dead-silent strangers. Standing completely still "
        "with both hands tucked quietly behind my back and never looking toward Martha or Arthur Lindholm "
        "in row four, I watch Simone and Rafael step up to the wooden porch sill under Amber Nine and murmur "
        "barely audibly beside Daniel: "
        '"Nobody helps them from back here, Daniel. Five hundred seats, live air, zero props. Watch how they hold it."'
    )
    script31 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & STANDING RAIL - NIGHT",
        "",
        "Amber Nine narrows onto the painted clapboard porch. Five hundred silhouettes lean forward across the dark house. At the rear standing rail, Julian keeps both hands quiet behind his back beside Daniel.",
        "",
        "JULIAN",
        "Nobody helps them from back here, Daniel. Five hundred seats, live air, zero props. Watch how they hold it.",
        "",
        "On the apron, Rafael stops two clean feet from Simone at the wooden sill, voice carrying effortlessly to the balcony.",
        "",
        "RAFAEL",
        f"""You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 75, {"activation_status": "active -> firing", "intensity_level": "first_preview_live_crowd_phone_disturbance_test"}, "Rafael delivered the porch-light line live on First Preview, firing the Three-Count Porch Threshold Pact before 500 paying seats", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "Count one drops across five hundred people like snow. Halfway through count two, a crisp metallic chime rings twice from an unmuted phone in row four right beside Arthur Lindholm. Half a dozen heads twitch in the orchestra.",
        "",
        "Up on the porch, neither Rafael nor Simone blinks toward row four. Rafael holds his breath steady at the sill, shoulders unmoving; Simone keeps her gaze pinned dead level into his eyes as the phone clicks frantically silent. Count three lands heavy and unbroken.",
        "",
        "SIMONE",
        f"""No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_simone", 50, {"artistic_flow": "shared_ensemble_stillness -> transcendent_live_crowd_command", "emotional": "grounded_incandescent_partnership -> luminous_unshakeable_triumph"}, "Simone and Rafael absorbed a live row-four phone chime without flinching, turning disruption into devastating stillness")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Blackout. Sound out.",
        "",
        "Pitch black swallows the porch. One second. Two. Three. Four. Five full seconds of stunned quiet hold five hundred people motionless before the entire orchestra erupts upward onto its feet in a roaring ovation.",
        "",
        "Beside Julian at the rail, Daniel lets out a short, rough laugh and wipes beneath his glasses with one knuckle.",
        "",
        "DANIEL",
        f"""A phone went off right on count two and they ate it alive. Five hundred strangers forgot how to clap for five straight seconds. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "warm_grudging_comradeship -> awe_struck_artistic_vindication"}, "Daniel watched his Act Two silence hold 500 paying audience members through a live distraction")}""",
        "Look at row six, Julian. Rafael's cousin is standing on his chair. And look at row four: Arthur Lindholm's guest is the one who forgot to silence his phone, and Lindholm is not smiling anymore. He is clapping like he just saw oil strike.",
        "",
        "In the rising house glow, Nadia Osei stands in row nine without clapping, scribbling rapidly across her open pad while glancing once back toward the booth where Julian stands.",
    ])

    beat31 = {
        "turn_metadata": {
            "beat_id": 31,
            "scene_title": "Count Two Through the Chime",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-12T21:48:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 9:48 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 48 minutes",
            "calendar_check": "Advances monotonically +1h 48m from 20:00:00Z curtain through Act One, intermission, and Act Two Cue Forty-Two climax at 21:48:00Z.",
            "why_cut_here": "Pays off the Three-Count Porch Threshold Pact under genuine live Broadway disruption (an unmuted phone chime in row four), delivers an undeniable artistic triumph, and cuts on the ominous image of Nadia Osei scribbling instead of clapping while Lindholm smells commercial gold.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone and Rafael want to hold the live three-count stillness against real-world audience chaos; Lindholm and Nadia Osei want to see whether the play's tension is real.",
                    "what_if_they_fail": "Breaking on a phone chime shatters the Act Two climax in front of the Times and the lead financier.",
                    "why_now": "Live First Preview Cue Forty-Two has zero second takes.",
                },
                "value_charge_flip": "live_artistic_risk: terrifying -> transcendent_yet_magnetizing_predators",
                "active_opposition_and_clock": "Live unmuted phone chime in row four mid-silence; Nadia Osei's Friday 10:30 AM interview now carrying white-hot stakes.",
                "someone_behaves_badly": "Arthur Lindholm's own row-four guest leaves a phone unmuted during the play's quietest climax, yet Lindholm reacts not with embarrassment but with predatory investor excitement.",
            },
            "core_problem": "IS: Pure unassisted ensemble craft just conquered five hundred paying seats—making the play so undeniably hot that both Arthur Lindholm's commercial appetite and Nadia Osei's investigative hunger just doubled. SHOULD: Artistic perfection ought to buy peace, not a bigger target.",
            "pressure_and_dilemma": "Tonight's ovation guarantees the show is a phenomenon, which means tomorrow morning's NYT interview will no longer be a quiet arts feature—it will define who owns the myth of St. Mark.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Onstage; Simone's luminous presence reflects unconditioned partnership without a single prop.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Vindicated live; Daniel's registered three-count silence just earned a five-second stunned blackout.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Fired live under paying audience pressure; both actors held straight through a row-four phone chime without looking at the booth.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Armed for 10:30 AM tomorrow while Nadia Osei scribbles intently in row nine.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "She and Rafael held all three counts straight through a row-four phone chime and brought 500 paying theatergoers to their feet",
                    ],
                    "falsely_believes": [
                        "Tonight's ovation gives them effortless high ground walking into Friday's Times interview",
                    ],
                    "hides": [
                        "Electric, unguarded joy wanting to get out of the building with Julian once curtain call clears",
                    ],
                    "must_not_know": [
                        "That the phone belonged to Arthur Lindholm's guest or that Nadia Osei didn't clap because she was writing down questions about the stillness",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael finally felt what it is like to own a Broadway house",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He stood toe-to-toe with Simone through a live phone chime and heard his cousin cheering from row six",
                    ],
                    "falsely_believes": [
                        "Tomorrow's New York Times interview will celebrate his and Simone's shared partnership equally",
                    ],
                    "hides": [
                        "Deep, breathless joy taking his curtain call bow beside Simone",
                    ],
                    "must_not_know": [
                        "That StageWire is already drafting a midnight blind item calling him interchangeable scenery",
                    ],
                    "nested_tom": [
                        "Rafael believes nobody in New York can dismiss him as second billing after tonight",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His Act Two pause survived a live phone chime and triggered a five-second blackout hush",
                        "Arthur Lindholm looked like a man striking oil in row four",
                        "Nadia Osei stood scribbling rather than applauding",
                    ],
                    "falsely_believes": [
                        "Lindholm's enthusiasm will naturally align with protecting the ensemble",
                    ],
                    "hides": [
                        "Rare, unguarded emotion seeing his writing land with total force",
                    ],
                    "must_not_know": [
                        "Halvorsen's specific accusations fed to Nadia Osei",
                    ],
                    "nested_tom": [
                        "Daniel believes Nadia Osei is already hunting for the secret behind that stillness",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "The play is an undeniable Broadway thunderbolt capable of selling out six months at premium ticket prices",
                    ],
                    "falsely_believes": [
                        "That terrifying three-count silence proves Peter Halvorsen was right about Julian's dangerous Svengali intensity",
                    ],
                    "hides": [
                        "Decision to tie $1.8M in extension money to marketing Julian's 'Architect of Silence' mystique",
                    ],
                    "must_not_know": [
                        "That the stillness came from retiring the brass lighter rather than using it",
                    ],
                    "nested_tom": [
                        "Lindholm believes Julian will happily trade ensemble piety for a six-month extension and $150,000 bonus once offered",
                    ],
                },
                "npc_nadia": {
                    "knows": [
                        "The silence on 'hallway' and 'You knew I would' held 500 strangers through a live phone chime",
                    ],
                    "falsely_believes": [
                        "There may be genuine fire beneath Hannah Doyle's London story and the Chicago consultant's tip about private biographical pressure",
                    ],
                    "hides": [
                        "Determination to test Julian directly at 10:30 AM tomorrow on where Simone's terrifying stillness actually comes from",
                    ],
                    "must_not_know": [
                        "Simone's Boston wedding truth or the Offstage Parity Rule",
                    ],
                    "nested_tom": [
                        "Nadia believes Julian will try to charm the table tomorrow unless pressed with specific quotes",
                    ],
                },
            },
            "cause_and_effect": "First Preview curtain rose under Lindholm's and Nadia's scrutiny in Beat 30 -> Because of that, Simone and Rafael meet Cue Forty-Two live before 500 paying seats and hold unbroken stillness through a row-four phone chime -> Irreversible consequence: The standing ovation seals the play as a Broadway sensation while convincing Lindholm to monetize Julian's Svengali myth and sharpening Nadia Osei's investigative focus.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hugs Julian tearfully and declares all past grievances forgotten.",
                    "original_chosen_reaction": "Laughs roughly once, rubs beneath his glasses, points out Rafael's cousin standing on a chair, and reads Arthur Lindholm's predatory applause with sharp cynicism.",
                    "new_light_reframe": "Grounds a huge emotional triumph in dry New York realism and warns that success attracts sharks.",
                    "voice_fingerprint_check": "Dry observant syntax ('ate it alive', 'clapping like he just saw oil strike').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Pauses angrily to glare at the phone offender in row four.",
                    "original_chosen_reaction": "Never shifts her eyes an inch from Rafael, absorbing the chime inside count two so the final four words land twice as sharp.",
                    "new_light_reframe": "Proves live ensemble flow beats real-world disruption without a single director cue.",
                    "voice_fingerprint_check": "Surgical economy onstage ('Stay out of the hallway. You knew I would.').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative exhilaration watching his actors conquer live noise without needing him to pull a single string.",
                    "whole_life_pressure": "His shoulders ache mildly from standing motionless at the rail for nearly two hours.",
                    "sensory_perceptions": {
                        "sight": "Five hundred people rising simultaneously; Nadia Osei's pen moving swiftly in row nine.",
                        "hearing": "Roaring applause echoing off the gilded balcony plaster.",
                        "touch_and_kinesthetics": "Warmth of the packed auditorium rising toward the rear rail.",
                        "smell": "Wool coats, stage fog residue, faint champagne popping in the lobby bar.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Hearing a standing ovation in London once and feeling hollow because he knew he had bullied the lead into tears to get it—contrasting starkly with tonight."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_exhilaration",
                        "hidden_underlying_emotion": "rare_uncorrupted_pride_mixed_with_press_vigilance",
                    },
                    "needs": ["Celebrate tonight cleanly with Simone off 44th Street before Friday morning's press table"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic relief loosening ten days of defensive armor.",
                    "whole_life_pressure": "His sister will be waiting by the lobby pillar wanting dinner afterward.",
                    "sensory_perceptions": {
                        "sight": "Rafael grinning hugely at curtain call while clasping Simone's hand; Lindholm applauding hard in row four.",
                        "hearing": "Whistles and rhythmic clapping shaking the rail.",
                        "touch_and_kinesthetics": "Slight vibration of wooden floorboards under five hundred pairs of feet.",
                        "smell": "Old plush velvet and city rain.",
                        "taste": "Dry breath.",
                    },
                    "triggered_memories": ["Reading his first bad regional review in 2018 and swearing he would never write polite parlor dialogue again."],
                    "emotions": {
                        "surface_emotion": "dry_beaming_satisfaction",
                        "hidden_underlying_emotion": "protective_watchfulness_over_nadia_and_lindholm",
                    },
                    "needs": ["Congratulate the cast briefly, grab a late bite with his sister, and prepare for 10:30 AM tomorrow"],
                    "intentions": "Head downstairs to the stage door before the crowd spills onto 44th.",
                    "internal_monologue": "They held straight through a ringing phone in row four. Best night I have ever had in a theater. Just hope Julian sees the look in Nadia Osei's eyes before ten-thirty tomorrow.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, incandescent creative flow lingering in every nerve after curtain call.",
                    "whole_life_pressure": "Needs to sign twenty Playbills at the stage door before slipping down to Hell's Kitchen.",
                    "sensory_perceptions": {
                        "sight": "Bright footlights blinding the front rows; Rafael's huge grin beside her on the bow.",
                        "hearing": "Wave after wave of applause washing onto the apron.",
                        "touch_and_kinesthetics": "Warm clasp of Rafael's palm as they take their company bow.",
                        "smell": "Stage lamp heat and fresh greasepaint.",
                        "taste": "Salt and exhilaration.",
                    },
                    "triggered_memories": ["Standing on a Boston conservatory stage at twenty-one realizing live silence can hold a whole room still."],
                    "emotions": {
                        "surface_emotion": "radiant_unruffled_command",
                        "hidden_underlying_emotion": "deep_desire_to_share_tonight_unmasked_with_julian",
                    },
                    "needs": ["Change out of costume, clear the stage door cleanly, and spend tonight off 44th Street with Julian"],
                    "intentions": "Meet Julian on Ninth Avenue once the lobby empties.",
                    "internal_monologue": "That chime hit right on count two and neither of us flinched. Zero lighter, zero tricks, five hundred people on their feet. Tonight belongs to us.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Surge of earned Broadway confidence sweeping away tech-week insecurity.",
                    "whole_life_pressure": "His cousin is waiting at the stage door to buy him midnight empanadas.",
                    "sensory_perceptions": {
                        "sight": "His cousin cheering wildly from row six; Simone smiling straight at him on the bow.",
                        "hearing": "Cheers breaking over the balcony lip.",
                        "touch_and_kinesthetics": "Adrenaline humming smoothly down both arms.",
                        "smell": "Warm wool stage coat and dust.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Auditioning four times for understudy slots before finally landing a Broadway porch."],
                    "emotions": {
                        "surface_emotion": "buoyant_fierce_triumph",
                        "hidden_underlying_emotion": "unbounded_pride_showing_his_family_what_he_built",
                    },
                    "needs": ["Hug his cousin at the stage door and sleep hard before tomorrow's Times table"],
                    "intentions": "Walk out the stage door proud and arrive sharp at 10:30 AM Friday.",
                    "internal_monologue": "Row six lost its mind. Simone held my hand like an equal on that bow. Let Friday bring whoever it wants.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Pure Broadway producer adrenaline seeing a monster hit materialize in real time.",
                    "whole_life_pressure": "Must lock Arthur Lindholm's extension enthusiasm before he leaves the lobby.",
                    "sensory_perceptions": {
                        "sight": "Standing crowd stretching all the way to the rear boxes.",
                        "hearing": "Deafening applause.",
                        "touch_and_kinesthetics": "Lindholm touching her elbow lightly to signal a private word after curtain.",
                        "smell": "Expensive perfume and warm velvet.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Opening night of her Tony-winning revival in 2016."],
                    "emotions": {
                        "surface_emotion": "triumphant_radiance",
                        "hidden_underlying_emotion": "sharp_calculation_about_lindholm_price",
                    },
                    "needs": ["Keep Lindholm aligned while preparing for Nadia's morning sit-down"],
                    "intentions": "Walk Lindholm to his car and hear what Halvorsen planted in his head.",
                    "internal_monologue": "That ovation just added twenty million to our gross projection. Now let us hear what Arthur wants in exchange for his extension check.",
                    "offscreen_activity": "Escorts Arthur Lindholm out of row four into the private donor alcove to discuss extension terms right after curtain call.",
                },
            ],
        },
        "screenplay_beat": {"script": script31},
        "player_handoff": {
            "active_dilemma": "First Preview ended in a five-second stunned blackout and a roaring standing ovation after Simone and Rafael held straight through a row-four phone chime, yet Nadia Osei stood scribbling and Lindholm looked ready to buy the myth.",
            "prompt": "Cut forward to late Thursday night off 44th Street with Simone—how do you spend the quiet hours before Friday morning's New York Times interview?",
        },
    }

    # =========================================================================
    # BEAT 32: Thu Nov 12, 2026 - 23:25:00Z (+1 hour 37 minutes)
    # Julian's Hell's Kitchen Loft — Adult consenting intimacy!
    # 50% non-graphic soft-erotic sensual prose -> crisp HBO FADE TO BLACK!
    # Honors trg_offstage_parity_vow completely right before tomorrow's rupture!
    # =========================================================================
    p32 = (
        "I skip forward one hour and thirty-seven minutes to 11:25 PM back in my Hell's Kitchen loft, "
        "leaving St. Mark, Martha's lobby champagne, and Arthur Lindholm forty blocks of night noise "
        "behind. Setting two cold glasses of white wine onto the scarred oak table without turning on "
        "the overhead lamps, I step close to Simone beside the tall brick window where streetlamp gold "
        "catches her throat, rest one warm hand lightly along the nape of her neck, and say softly: "
        '"No notes, no box-office numbers, no Nadia Osei until sunrise. You ate a ringing phone alive '
        'in front of five hundred strangers tonight without needing a single cue from me, Simone. Stay right '
        'here with me tonight, zero armor."'
    )
    script32 = "\n".join([
        "INT. JULIAN'S HELL'S KITCHEN LOFT - NIGHT",
        "",
        "Low amber streetlamp glow slants across tall brick windows and the scarred oak table. Two untouched glasses of chilled white wine bead softly in the quiet room. Julian stands close beside Simone near the window frame, one warm palm resting lightly at the nape of her neck.",
        "",
        "JULIAN",
        "No notes, no box-office numbers, no Nadia Osei until sunrise. You ate a ringing phone alive in front of five hundred strangers tonight without needing a single cue from me, Simone. Stay right here with me tonight, zero armor.",
        "",
        "Simone exhales a slow, quiet laugh against his cheek, her fingers sliding smoothly under the lapel of his dark jacket to ease it off his shoulders onto the oak chair.",
        "",
        "SIMONE",
        f"""Look at you, Julian Kaczmarek, finally leaving the director outside in the hallway. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "active -> firing", "intensity_level": "peak_unmasked_post_preview_closeness"}, "Julian and Simone honored the Offstage Parity Rule completely after First Preview with zero cues or status games", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "Five hundred people went dead still while somebody's phone chimed twice in row four, and for the first time in my career I did not look at the front row to check whether anyone approved. I just breathed with Rafael and trusted the floor you helped us clear.",
        "If you mention Martha Rosen, Arthur Lindholm, or page sixty-four before coffee tomorrow, I am pouring that wine straight into your shoes.",
        "Come here.",
        "",
        "She turns smoothly inside the circle of his arm and meets his mouth in an unhurried, warm kiss, her lips parting softly against his as her free hand glides up along his jaw and into his hair. Breath mingles warm and steady between them by the glass.",
        "",
        "Slowly, Simone lets the top buttons of her black silk blouse slip open, tilting her head back with quiet trust as warm lips trace the line beneath her ear down along the smooth curve of her neck and collarbone. Her fingers tighten lightly at his waist, pulling him closer until chest meets warm chest in the dim streetlamp glow.",
        "",
        "SIMONE",
        f"""Not a single game left between us tonight. Zero props, zero armor, nobody keeping score in the dark. Just stay right there and let me keep you until sunrise. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "luminous_unshakeable_triumph -> deeply_unguarded_sensual_trust", "social_relational": "peak_intimate_parity_before_press_storm"}, "Simone gave herself fully to unmasked consensual closeness in Julian's loft after First Preview")}""",
        "",
        "Warm palms slide gently across the silk falling from her shoulder, skin meeting warm skin without rush or performance as she guides him backward across the quiet oak floor toward the darkened bedroom doorway, kissing him slowly once more against the timber frame.",
        "",
        "FADE TO BLACK.",
    ])

    beat32 = {
        "turn_metadata": {
            "beat_id": 32,
            "scene_title": "Zero Armor After Curtain",
            "location_id": "julian_hells_kitchen_loft",
            "in_world_timestamp": "2026-11-12T23:25:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 11:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 37 minutes",
            "calendar_check": "Advances monotonically +1h 37m from 21:48:00Z curtain climax through stage door to 23:25:00Z in Julian's Hell's Kitchen loft.",
            "why_cut_here": "Delivers the emotional and sensual peak of Julian and Simone's unmasked adult parity (honoring the 50% non-graphic soft-erotic sensual prose / 50% crisp HBO fade-to-black rule) right before Friday morning's press ambush makes Act II's betrayal hurt to the bone.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unguarded night together free of Broadway politics and manipulative armor.",
                    "what_if_they_fail": "Letting Martha, Lindholm, or Nadia into the room tonight would reduce their real connection back into backstage strategy.",
                    "why_now": "First Preview triumph has opened a rare quiet pocket before Friday's 10:30 AM NYT reckoning.",
                },
                "value_charge_flip": "intimacy_trust: guarded_parity -> incandescent_unguarded_closeness",
                "active_opposition_and_clock": "Eleven hours until Nadia Osei's 10:30 AM recorder rolls; StageWire blind item already circulating off-screen before midnight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Authentic connection and genuine creative flow feel vastly richer than any brass-lighter ego game Julian ever engineered. SHOULD: This unmasked trust ought to be strong enough to survive daylight—making tomorrow's relapse devastating.",
            "pressure_and_dilemma": "The deeper and more honest tonight becomes, the higher the personal stakes climb if Julian's old strategist instinct resurfaces under press fire tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Honored at peak depth off theater property; zero cues, zero stage games, pure adult parity.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Inactive off-clock; remains armed in Claire's binder.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Inactive offstage; freshly proven under live First Preview pressure.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Scheduled for 10:30 AM Friday in St. Mark's mezzanine lounge.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian left all directorial posture outside the door and met her as a full equal",
                        "First Preview triumphed cleanly on shared craft",
                    ],
                    "falsely_believes": [
                        "Julian's old Svengali strategist reflex is completely behind him now that the lighter is gone",
                    ],
                    "hides": [
                        "Quiet awe at how completely safe she feels letting her guard drop beside him",
                    ],
                    "must_not_know": [
                        "Nadia Osei's 7:35 AM fact-check email or the StageWire blind item dropping overnight",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will protect their private truths tomorrow morning as fiercely as he protected the four-chair rule tonight",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Arthur Lindholm offered $1.8M in extension escrow conditional on amplifying Julian's 'Architect of Silence' mystique",
                    ],
                    "falsely_believes": [
                        "Julian will be flattered when she floats Lindholm's bonus after Friday's interview",
                    ],
                    "hides": [
                        "Quiet anxiety that Nadia Osei's morning fact-check will also touch Tuesday's Sardi's lawyer dinner",
                    ],
                    "must_not_know": [
                        "Julian and Simone spending a wholly unguarded night together in Hell's Kitchen",
                    ],
                    "nested_tom": [
                        "Martha believes tomorrow's Times interview will either make the show iconic or blow up in their faces",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He just nailed First Preview in front of his cousin from Newark",
                    ],
                    "falsely_believes": [
                        "Friday morning will be a celebratory four-person Times sit-down",
                    ],
                    "hides": [
                        "Exhausted joy heading uptown on the A train",
                    ],
                    "must_not_know": [
                        "The StageWire blind item going live at 6:15 AM calling him interchangeable scenery",
                    ],
                    "nested_tom": [
                        "Rafael believes the company finally has zero fault lines left",
                    ],
                },
            },
            "cause_and_effect": "First Preview ended in an unassisted standing ovation in Beat 31 -> Because of that, Julian and Simone step completely clear of 44th Street into unmasked consensual closeness honoring trg_offstage_parity_vow -> Irreversible consequence: Their trust reaches its highest peak right before Friday morning's press storm tests whether Julian has truly outgrown his old strategist reflex.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Delivers a sweeping romantic monologue declaring eternal love.",
                    "original_chosen_reaction": "Teases him warmly about pouring wine into his shoes if he mentions Martha before coffee, then pulls him close with unhurried, grounded sensuality.",
                    "new_light_reframe": "Keeps her voice sharp, witty, and wholly adult even in complete vulnerability.",
                    "voice_fingerprint_check": "Wry, grounded intimacy ('pouring that wine straight into your shoes', 'Not a single game left between us tonight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Rare stillness free of strategic calculation—feeling the stark gulf between hollow ego-control and genuine mutual presence.",
                    "whole_life_pressure": "His phone rests face-down on the kitchen counter across the loft.",
                    "sensory_perceptions": {
                        "sight": "Streetlamp amber tracing Simone's collarbone and dark eyes by the brick window.",
                        "hearing": "Soft rustle of silk and quiet breath mingling in the dim room.",
                        "touch_and_kinesthetics": "Warmth of Simone's lips, smooth skin along her neck, steady pulse beneath his fingertips.",
                        "smell": "Clean eucalyptus, warm skin, cool night air at the sash.",
                        "taste": "Trace of crisp white wine on her mouth.",
                    },
                    "triggered_memories": ["Realizing he cannot remember the last opening week where he felt genuinely awake instead of wired on control."],
                    "emotions": {
                        "surface_emotion": "unhurried_warm_presence",
                        "hidden_underlying_emotion": "quiet_astonishment_at_real_closeness",
                    },
                    "needs": ["Stay fully present in this unmasked night without letting tomorrow intrude"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete absence of defensive performance armor; genuine physical and emotional surrender on equal ground.",
                    "whole_life_pressure": "Set her alarm quietly for 7:30 AM before stepping into the loft so she is fresh for Friday's 10:30 AM table.",
                    "sensory_perceptions": {
                        "sight": "Julian's unguarded face inches from hers in warm streetlamp light.",
                        "hearing": "Distant Ninth Avenue cab rolling past four floors down; Julian's steady breath against her throat.",
                        "touch_and_kinesthetics": "Warmth of his palm at her nape, silk slipping gently off her shoulder, steady closeness against her ribs.",
                        "smell": "Cedar wool, warm skin, chilled Pinot Grigio.",
                        "taste": "Warmth of his mouth.",
                    },
                    "triggered_memories": ["Walking out of her brother's Boston reception swearing she would never shrink for anyone again—and realizing tonight she doesn't have to shrink an inch."],
                    "emotions": {
                        "surface_emotion": "warm_teasing_tenderness",
                        "hidden_underlying_emotion": "deep_luminous_trust",
                    },
                    "needs": ["Rest wholly inside this honest night before Friday's storm"],
                    "intentions": "Guide him smoothly into the bedroom and leave 44th Street locked outside until sunrise.",
                    "internal_monologue": "Zero armor, zero brass, zero scorekeeping. I did not think a man wired like Julian Kaczmarek could actually put down every string and just stay in the room. Tonight I am glad I was wrong.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Journalistic adrenaline assembling an explosive morning fact-check list.",
                    "whole_life_pressure": "Her Arts editor wants the draft framed cleanly around the power dynamics behind St. Mark's sudden hit.",
                    "sensory_perceptions": {
                        "sight": "Bright laptop screen displaying Hannah Doyle's London transcript alongside her St. Mark notes.",
                        "hearing": "Soft clack of keyboard keys in her Brooklyn apartment.",
                        "touch_and_kinesthetics": "Cool ceramic mug of chamomile tea beside her wrist.",
                        "smell": "Herbal tea and newsprint.",
                        "taste": "Dry chamomile.",
                    },
                    "triggered_memories": ["A celebrated theater director in 2021 who fooled three reporters until a former cast member spoke up."],
                    "emotions": {
                        "surface_emotion": "cool_forensic_focus",
                        "hidden_underlying_emotion": "determination_not_to_be_charmed_tomorrow",
                    },
                    "needs": ["Send a tight, unsparing pre-interview fact-check email by 7:35 AM sharp"],
                    "intentions": "Finalize her four hardest questions on London's brass lighter, Equity, Halvorsen, and Simone's stillness.",
                    "internal_monologue": "That silence tonight was extraordinary. Which makes the question even sharper: did Julian Kaczmarek earn it cleanly, or did he mine something private to buy it?",
                    "offscreen_activity": "Drafts her formal pre-interview fact-check email citing Hannah Doyle, the brass lighter, Friday's Equity warning, and an anonymous consultant's claim of private biographical leverage, scheduling send for 7:35 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": script32},
        "player_handoff": {
            "active_dilemma": "Julian and Simone have reached complete, unmasked consensual parity in Hell's Kitchen—just hours before Nadia Osei's pre-interview fact-check and Halvorsen's overnight blind item hit at sunrise.",
            "prompt": "Fade in on Friday morning at 7:40 AM after the fade-to-black—how do you meet the morning aftermath when your phone starts buzzing on the kitchen counter?",
        },
    }

    return [
        (p29, beat29),
        (p30, beat30),
        (p31, beat31),
        (p32, beat32),
    ]


def build_chunk_04_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 33-36: Friday morning fact-check ambush, NYT four-chair table, Act II reversal, corridor rupture."""

    # =========================================================================
    # BEAT 33: Fri Nov 13, 2026 - 07:40:00Z (+8 hours 15 minutes, Time Skip #2)
    # Crisp HBO Fade-to-Black Morning Aftermath in Julian's Hell's Kitchen Loft.
    # Nadia Osei's 7:35 AM fact-check email + Rafael's StageWire blind-item text!
    # =========================================================================
    p33 = (
        "I cut eight hours and fifteen minutes forward past the fade-to-black to Friday morning at 7:40 AM "
        "in the pale gray light of my Hell's Kitchen kitchen, pouring two small cups of dark espresso while "
        "Simone stands by the counter in my folded linen shirt. When my phone lights up twice in a row on "
        "the butcher block, first with a 7:35 AM pre-interview fact-check email from Nadia Osei and second "
        "with a furious link from Rafael, I slide the phone face-up across the wood between us without "
        "hiding a single line and say evenly: "
        '"Read both screens before we touch a word of breakfast, Simone. Nadia Osei just sent her morning '
        'fact-check citing Hannah Doyle from London, Friday\'s Equity warning, and an anonymous Chicago '
        'consultant claiming I mine actors\' private family wounds for stage silence. And Rafael just sent '
        'a StageWire blind item that went live at six-fifteen calling you a director\'s prized instrument, '
        'leaking Martha\'s Sardi\'s lawyer dinner, and calling Rafael interchangeable porch furniture. '
        'Halvorsen did not leave New York empty-handed."'
    )
    script33 = "\n".join([
        "INT. JULIAN'S HELL'S KITCHEN LOFT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "7:40 AM. Pale November daylight falls across two steaming espresso cups on the butcher block. Simone stands beside the counter in an oversized white linen shirt, dark hair pinned loosely back, looking down at the glowing phone Julian slides squarely between them.",
        "",
        "JULIAN",
        "Read both screens before we touch a word of breakfast, Simone. Nadia Osei just sent her morning fact-check citing Hannah Doyle from London, Friday's Equity warning, and an anonymous Chicago consultant claiming I mine actors' private family wounds for stage silence. And Rafael just sent a StageWire blind item that went live at six-fifteen calling you a director's prized instrument, leaking Martha's Sardi's lawyer dinner, and calling Rafael interchangeable porch furniture. Halvorsen did not leave New York empty-handed.",
        "",
        "Simone scrolls Nadia's email once with her dry thumb, then flips cleanly to the StageWire screenshot. She does not flinch or raise her voice.",
        "",
        "SIMONE",
        f"""Look at the timestamp on StageWire: six-fifteen AM, right while Martha's publicist was still asleep. Peter Halvorsen sat at the St. Regis yesterday afternoon, poisoned Arthur Lindholm over lunch, fed Nadia Osei Hannah Doyle's London quote on background, and tossed Rafael under a gossip bus to split our cast before ten-thirty. {sc("M", "person_or_agent", "npc_simone", 50, {"knowledge_gained": "Read Nadia Osei's 7:35 AM fact-check email citing Hannah Doyle and private-wound extraction, plus StageWire's blind item demeaning Rafael and exposing Martha's Sardi's lawyer dinner", "emotional": "deeply_unguarded_sensual_trust -> razor_focused_solidarity"}, "Simone read Nadia Osei's fact-check and Rafael's StageWire blind item together with Julian at breakfast")}""",
        "And read Rafael's text underneath the link, Julian. He is not mad at Halvorsen. He is half-convinced Martha planted that blind item herself to shrink him down to a footnote before the Times prints.",
        "I am calling Rafael right now while you shower so he walks into that mezzanine lounge at ten-thirty knowing we are not letting anybody turn him into scenery.",
        "",
        "She sets the phone down beside the espresso pot and looks straight across the butcher block at Julian, voice cooling into steady clarity.",
        "",
        "SIMONE",
        "One more thing before we leave this apartment, Julian. Look at Nadia's third bullet point again: an anonymous source claiming you harvest actors' private biographical wounds to buy silence onstage.",
        f"""When Nadia sits across from us in two hours and fifty minutes, she is going to poke at that porch silence looking for a crack in your armor. Do not try to out-philosophize her and do not reach for some clever grand theory to win the room. {sc("M", "person_or_agent", "pc_julian", 25, {"knowledge_gained": "Learned Nadia Osei's pre-interview dossier explicitly pairs Hannah Doyle's brass-lighter story with Halvorsen's anonymous accusation of mining private biographical wounds"}, "Julian reviewed Nadia Osei's 7:35 AM fact-check email and Simone's blunt pre-interview warning")}""",
        "Answer plain, let Daniel hold the script, let Rafael claim his half of the floor, and keep what belongs in this room locked strictly inside this room. Promise me you do not try to be the smartest man at that walnut table today.",
    ])

    beat33 = {
        "turn_metadata": {
            "beat_id": 33,
            "scene_title": "Seven-Forty Fact Check",
            "location_id": "julian_hells_kitchen_loft",
            "in_world_timestamp": "2026-11-13T07:40:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 7:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 15 minutes",
            "calendar_check": "Advances monotonically +8h 15m across the overnight fade-to-black from Thursday 23:25:00Z to Friday 2026-11-13T07:40:00Z (2h 50m before the 10:30 AM NYT table).",
            "why_cut_here": "Delivers the crisp HBO fade-to-black morning aftermath, detonates Halvorsen's coordinated media strike (Nadia's fact-check + StageWire blind item), and plants Simone's devastatingly prophetic warning ('keep what belongs in this room locked strictly inside this room') right before Beat 35's reversal.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to walk into Nadia's ambush with plain humility rather than strategic fireworks; Julian wants to neutralize Halvorsen's three-pronged press trap before 10:30 AM.",
                    "what_if_they_fail": "Rafael arrives fractured, Nadia prints a devastating Svengali takedown, and Lindholm gets cover to dictate commercial terms.",
                    "why_now": "Two hours and fifty minutes remain before Nadia Osei's recorder clicks on at St. Mark.",
                },
                "value_charge_flip": "morning_sanctuary: peaceful_parity -> besieged_under_countdown",
                "active_opposition_and_clock": "Nadia Osei's 10:30 AM NYT interview in 170 minutes; StageWire blind item already splitting Rafael's confidence across Broadway.",
                "someone_behaves_badly": "Halvorsen's offscreen camp weaponized a 6:15 AM gossip blind item mocking Rafael as 'interchangeable porch furniture' specifically to inflame his Monday fear of erasure.",
            },
            "core_problem": "IS: Halvorsen left town having primed Lindholm, Nadia Osei, and StageWire simultaneously, aiming directly at Julian's past London reputation and Rafael's deepest insecurity. SHOULD: Plain honesty ought to disarm a trap built on Julian's old habits—if Julian can actually resist his old strategist instinct under fire.",
            "pressure_and_dilemma": "Simone explicitly asks Julian not to try to be the smartest man at the walnut table—yet Julian's deepest lifelong reflex under ambush is to out-think and reframe the room.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Active off theater property; Simone directly invokes its boundary ('keep what belongs in this room locked strictly inside this room') ahead of the press table.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Remains armed to anchor the Act Two silence in Daniel's registered script during press questioning.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Becomes the focal point of Nadia's investigative scrutiny over whether Simone's stillness is pure craft or private leverage.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Directly stressed by StageWire's blind item targeting Rafael; four-chair solidarity is vital in 170 minutes.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Nadia Osei's 7:35 AM fact-check cites Hannah Doyle's brass lighter, Friday's Equity citation, and anonymous claims of private biographical leverage",
                        "StageWire ran a 6:15 AM blind item calling her a 'prized instrument', mocking Rafael as furniture, and exposing Martha's Tuesday Sardi's dinner",
                        "Rafael is furious and suspects Martha planted the item",
                    ],
                    "falsely_believes": [
                        "Julian will easily resist grand intellectual framing once she warns him plainly",
                    ],
                    "hides": [
                        "Quiet dread at how closely Nadia's bullet point ('private family wounds') brushes against her Boston wedding truth—even though Nadia cannot possibly know it",
                    ],
                    "must_not_know": [
                        "That Martha and Arthur Lindholm are already meeting over breakfast to discuss turning Nadia's article into an extension branding push",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael needs to hear her voice directly before 10:30 AM or he will walk into the lounge spoiling for a fight",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "StageWire just published a 6:15 AM blind item dismissing him as interchangeable porch furniture while hyping Julian and Simone",
                        "Martha met a termination lawyer at Sardi's Tuesday night",
                    ],
                    "falsely_believes": [
                        "Martha's publicity machine may have quietly fed StageWire the 'director and muse' framing to push him down the billing",
                    ],
                    "hides": [
                        "Stinging humiliation remembering how proud his cousin looked in row six twelve hours ago",
                    ],
                    "must_not_know": [
                        "That Julian and Simone spent the night together in Hell's Kitchen",
                    ],
                    "nested_tom": [
                        "Rafael believes Nadia Osei is going to treat him like a prop at 10:30 AM unless he claims his space aggressively",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "StageWire just leaked her Tuesday midnight Sardi's lawyer meeting alongside the Svengali blind item",
                        "Arthur Lindholm is arriving at St. Mark at 10:20 AM to watch the NYT interview from the mezzanine doors",
                    ],
                    "falsely_believes": [
                        "Julian will welcome the press heat if it locks in Lindholm's $1.8M extension escrow",
                    ],
                    "hides": [
                        "White-hot anger over her private Sardi's dinner ending up on a gossip blog—knowing only Halvorsen or her own lawyer could have leaked it",
                    ],
                    "must_not_know": [
                        "The contents of Julian and Simone's private morning conversation",
                    ],
                    "nested_tom": [
                        "Martha believes Nadia Osei will hand them front-page heat if Julian plays bold instead of apologetic",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Just woke up to StageWire's blind item and Martha's terse reminder about 10:30 AM",
                    ],
                    "falsely_believes": [
                        "Nadia Osei's interview will focus mostly on the StageWire gossip rather than London history",
                    ],
                    "hides": [
                        "Annoyance at gossip blogs dragging a masterpiece through tabloid mud twelve hours after First Preview",
                    ],
                    "must_not_know": [
                        "Hannah Doyle's specific London quote in Nadia's 7:35 AM email to Julian",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian has finally learned to keep his mouth clean under scrutiny",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen briefed Lindholm and tipped Nadia Osei and StageWire before flying to Chicago -> Because of that, Nadia's 7:35 AM fact-check email and StageWire's 6:15 AM blind item shatter Julian and Simone's peaceful morning aftermath -> Irreversible consequence: Simone explicitly warns Julian not to out-philosophize Nadia or expose anything private at 10:30 AM while racing to steady Rafael.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics and blames Julian for his London past catching up to them.",
                    "original_chosen_reaction": "Maps Halvorsen's entire three-pronged strategy in ten calm seconds, immediately takes responsibility for calling Rafael, and gives Julian one razor-clear warning against his own intellectual vanity.",
                    "new_light_reframe": "Establishes Simone's warning with tragic precision so Julian's relapse in Beat 35 carries maximum personal devastation.",
                    "voice_fingerprint_check": "Crisp, strategic, unsentimental warmth ('tossed Rafael under a gossip bus', 'do not try to be the smartest man at that walnut table today').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old competitive strategist instinct stirs sharply at seeing Hannah Doyle's name paired with Halvorsen's ambush—fighting directly against his genuine desire to protect Simone.",
                    "whole_life_pressure": "His phone already shows four unread missed texts from Martha Rosen.",
                    "sensory_perceptions": {
                        "sight": "Bright white email bullet points glowing against scarred butcher block; Simone's steady eyes across the espresso pot.",
                        "hearing": "Soft radiator clank in the corner; traffic rising along Ninth Avenue.",
                        "touch_and_kinesthetics": "Warm ceramic cup resting between his fingers.",
                        "smell": "Fresh dark roast espresso and morning chill through the window sash.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Standing outside a London press room four years ago wishing he had crushed a hostile profile before it went to print."],
                    "emotions": {
                        "surface_emotion": "cool_analytical_alertness",
                        "hidden_underlying_emotion": "stung_pride_colliding_with_protective_resolve",
                    },
                    "needs": ["Protect Simone, steady Rafael, and survive Nadia Osei's 10:30 AM ambush cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce instinct to shield Rafael's dignity and guard the fragile sanctuary she built with Julian last night.",
                    "whole_life_pressure": "Needs to pick up a clean sweater from Grove Street or wear yesterday's blazer to St. Mark.",
                    "sensory_perceptions": {
                        "sight": "StageWire's cruel phrase about Rafael glowing on the glass screen; Julian's focused brow.",
                        "hearing": "Quiet hum of the refrigerator and city buses braking on 42nd.",
                        "touch_and_kinesthetics": "Soft cotton of Julian's linen shirt against her forearms; cool wood counter under her palm.",
                        "smell": "Dark espresso and faint sandalwood soap.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["How fast a single careless quote in a major paper can brand an actor for five years."],
                    "emotions": {
                        "surface_emotion": "composed_protective_clarity",
                        "hidden_underlying_emotion": "quiet_hope_that_julian_truly_hears_her_warning",
                    },
                    "needs": ["Reassure Rafael immediately and hold Julian to plain truth at 10:30 AM"],
                    "intentions": "Dial Rafael right now and get dressed for the St. Mark mezzanine table.",
                    "internal_monologue": "Halvorsen wants Rafael angry and Julian showing off. If Julian just keeps his ego in his coat pocket for forty minutes, Nadia leaves with a real story about the play. Please hear me, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh wound from StageWire colliding painfully with last night's joy.",
                    "whole_life_pressure": "His cousin texted 'Congrats man, saw you on Broadway!' ten minutes before Rafael saw the blind item.",
                    "sensory_perceptions": {
                        "sight": "Phone screen glowing in his Washington Heights kitchen.",
                        "hearing": "Elevated subway rumbling blocks away.",
                        "touch_and_kinesthetics": "Cold kitchen tile under his socks.",
                        "smell": "Toasted bread and café bustelo.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Being cut out of a promotional poster photo two years ago after carrying half a workshop."],
                    "emotions": {
                        "surface_emotion": "tight_wounded_anger",
                        "hidden_underlying_emotion": "fear_of_being_erased_all_over_again",
                    },
                    "needs": ["Hear straight from Simone and Julian that nobody is trading him away for press heat"],
                    "intentions": "Answer Simone's call and walk into St. Mark at 10:30 AM refusing to shrink an inch.",
                    "internal_monologue": "Interchangeable porch furniture. Twelve hours after five hundred people jumped out of their seats. Let Martha or Nadia try treating me like a coat rack at ten-thirty.",
                    "offscreen_activity": "Paces his Washington Heights kitchen staring at StageWire's blind item while waiting for Julian or Simone to respond.",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic discipline checking her recorder batteries before heading to 44th Street.",
                    "whole_life_pressure": "Editor bumped her deadline up to 4:30 PM so the piece lands online before Friday Preview Night 2.",
                    "sensory_perceptions": {
                        "sight": "Sent-mail confirmation of her 7:35 AM fact-check to Julian Kaczmarek.",
                        "hearing": "Subway train clattering beneath Manhattan Bridge.",
                        "touch_and_kinesthetics": "Cool metal body of her digital recorder inside her coat pocket.",
                        "smell": "Wet concrete and subway ozone.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Her editor telling her this morning: 'If Kaczmarek dodges, let the silence speak.'"],
                    "emotions": {
                        "surface_emotion": "calm_methodical_focus",
                        "hidden_underlying_emotion": "keen_curiosity_how_four_people_share_one_table",
                    },
                    "needs": ["Test Julian's craft claims directly against Hannah Doyle's quote and last night's live silence"],
                    "intentions": "Arrive at St. Mark Mezzanine Lounge at 10:25 AM sharp and open the recorder immediately.",
                    "internal_monologue": "Four chairs instead of two. Interesting—that means Simone forced Martha's hand. Let us see who actually steers that table when the red light turns on.",
                    "offscreen_activity": "Rides the Q train into Midtown reviewing Hannah Doyle's London transcript and her First Preview porch notes ahead of the 10:30 AM interview.",
                },
            ],
        },
        "screenplay_beat": {"script": script33},
        "player_handoff": {
            "active_dilemma": "Nadia Osei's 7:35 AM fact-check email pairs Hannah Doyle's brass-lighter story with Halvorsen's anonymous claim of biographical extraction, while StageWire's blind item has rattled Rafael and Simone has begged you not to try out-philosophizing the room at 10:30 AM.",
            "prompt": "Jump forward to 10:35 AM at the St. Mark Mezzanine walnut table with Nadia Osei's recorder rolling—how do you open the Four-Chair Press Compact?",
        },
    }

    # =========================================================================
    # BEAT 34: Fri Nov 13, 2026 - 10:35:00Z (+2 hours 55 minutes)
    # St. Mark Mezzanine Lounge — The NYT Four-Chair Press Table!
    # trg_ensemble_press_parity FIRES! Nadia Osei puts Hannah Doyle & Halvorsen's
    # poisoned ammo onto the walnut table while Martha & Lindholm watch!
    # =========================================================================
    p34 = (
        "I step forward two hours and fifty-five minutes to 10:35 AM in St. Mark's oak-paneled mezzanine "
        "lounge, seated evenly along one side of the walnut table with Simone, Rafael, and Daniel while "
        "Nadia Osei clicks her silver digital recorder onto the wood opposite us and Martha Rosen stands "
        "by the glass doors beside Arthur Lindholm. Keeping both hands open on the tabletop, I meet Nadia's "
        "calm gaze directly and open on the record: "
        '"Before we start, Nadia, our company rule for previews is simple: four chairs, four voices, nobody '
        'speaks for another person\'s craft or private life. You sent a sharp fact-check list at seven-thirty-five '
        'citing London and an unnamed Chicago consultant. Ask your hardest question straight into the mic, '
        'and every person at this table will answer for their own work."'
    )
    script34 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "Bright overcast light fills the walnut-paneled lounge. Julian, Simone, Rafael, and Daniel sit side by side across from New York Times writer Nadia Osei, whose red recorder light blinks steadily between two china cups. Through the tall glass doors, Martha Rosen watches beside Arthur Lindholm.",
        "",
        "JULIAN",
        f"""Before we start, Nadia, our company rule for previews is simple: four chairs, four voices, nobody speaks for another person's craft or private life. You sent a sharp fact-check list at seven-thirty-five citing London and an unnamed Chicago consultant. Ask your hardest question straight into the mic, and every person at this table will answer for their own work. {sc("N", "rule_or_effect", "trg_ensemble_press_parity", 75, {"activation_status": "active -> firing", "intensity_level": "live_nyt_recorder_with_lindholm_observing"}, "The Four-Chair Press Compact went live on the record before Nadia Osei, Martha, and Arthur Lindholm", trigger_id="trg_ensemble_press_parity", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"])}""",
        "",
        "Nadia Osei offers a polite, unhurried nod, flipping her slim spiral pad cleanly to page one.",
        "",
        "NADIA",
        f"""Appreciate the ground rules, Mr. Kaczmarek. Let us skip the Broadway puffery then. {sc("W", "person_or_agent", "npc_nadia", 50, {"location": "mezzanine_lounge", "age": 34, "role": "nyt_arts_reporter", "emotional": "cool_forensic_precision"}, "Nadia Osei opened her recorded New York Times interview with the four principals")}""",
        "Hannah Doyle, who led your 2023 London staging, told me yesterday on the record that you carried a brass lighter into late-night rehearsals to break actors out of defensive polish. Two separate sources also confirm Actors' Equity issued you a formal written warning last Friday over offstage rehearsal wagers, and a visiting consultant brought in this week claims you build theatrical stillness by mining performers' private personal wounds.",
        "I watched five hundred people go dead silent last night right through a ringing phone in row four. Extraordinary theater. So I am asking plainly: how much of that silence is craft, and how much is psychological extraction?",
        "",
        "Rafael leans cleanly forward before Julian can open his mouth, resting both forearms on the walnut.",
        "",
        "RAFAEL",
        f"""Start with the person standing two feet across that porch sill, Ms. Osei, since some gossip blog called me furniture at six this morning. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "tight_wounded_anger -> fierce_combative_dignity"}, "Rafael pushed back directly on the record against StageWire's dismissal and Halvorsen's anonymous accusation")}""",
        "I asked Julian Monday night in a Forty-Fourth Street diner to scrap every backstage exercise and give us one open stage rule Claire could log in ink. Three silent counts measured by breath. Equity Deputy Greg Okafor audited it live Wednesday under bright fluorescents and cleared us clean.",
        "",
        "DANIEL",
        "And those three counts are stamped into my Dramatists Guild timing rider under Article Eight, Nadia. That consultant from Chicago tried to trim two beats off page sixty-four Tuesday and got stopped by copyright law, not mysticism.",
        "",
        "Nadia writes three brisk lines, completely unfazed, then lifts her eyes squarely back to Julian and Simone.",
        "",
        "NADIA",
        "Clean legal answers, gentlemen. Yet I saw Simone's last two Broadway runs. Brilliant technician, immaculate control. Never once did she freeze on a single ordinary word like 'hallway' with the raw stillness I saw last night.",
        "Mr. Kaczmarek, when the brass lighter is allegedly sitting in a prop drawer and a consultant insists you still tap private biographical nerves off the clock, why does that doorway silence hit like an open wound? What are you giving her in rehearsal that nobody else in New York gave her?",
    ])

    beat34 = {
        "turn_metadata": {
            "beat_id": 34,
            "scene_title": "The Red Light on Walnut",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-13T10:35:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 10:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 07:40:00Z breakfast to 10:35:00Z in St. Mark's Mezzanine Lounge.",
            "why_cut_here": "Fires the Four-Chair Press Compact live on the record, lets Rafael and Daniel defend the ensemble cleanly, and cuts right on Nadia Osei's surgical kill-shot question aiming straight at Simone's stillness on 'hallway' while Lindholm watches through the glass.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia wants Julian to either slip into defensive Svengali brilliance or admit private biographical extraction; Julian wants to kill the Svengali narrative without sacrificing the show's artistic aura in front of Lindholm.",
                    "what_if_they_fail": "If Julian sounds evasive or hollow, Nadia frames the play around Hannah Doyle's London scandal and Lindholm loses confidence.",
                    "why_now": "The red recorder light is blinking live and Arthur Lindholm is watching every gesture through the glass doors.",
                },
                "value_charge_flip": "press_defense: unified_and_winning -> cornered_at_julian_ego_nerve",
                "active_opposition_and_clock": "Nadia Osei's live microphone, Hannah Doyle's on-the-record quote, and Arthur Lindholm observing from the doorway.",
                "someone_behaves_badly": "Nadia smoothly sidesteps Rafael and Daniel's solid ensemble answers as 'Clean legal answers, gentlemen' to laser-lock back onto Julian and Simone's personal mystery.",
            },
            "core_problem": "IS: Rafael and Daniel already answered the institutional charge cleanly, yet Nadia deliberately prods Julian's intellectual pride ('What are you giving her that nobody else in New York gave her?'). SHOULD: Under his own Four-Chair Press Compact, Julian should hand the floor straight to Simone and refuse to speak for her stillness.",
            "pressure_and_dilemma": "Nadia's question hits the exact intersection of Julian's deepest temptation (proving his directorial mind is unmatched in front of Lindholm and the Times) and his most sacred vow (protecting Simone's autonomy and private Boston truth).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Standing on a razor edge; Nadia's question directly tempts Julian to draw on private offstage knowledge to defend onstage craft.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Cited openly on the record by Daniel to dismantle Halvorsen's credibility.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Explained openly by Rafael as a logged, actor-requested blocking standard.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Live at the walnut table—explicitly forbidding Julian from speaking for Simone's private history or artistic motive.",
                },
            ],
            "who_knows_what": {
                "npc_nadia": {
                    "knows": [
                        "Hannah Doyle went on the record about Julian's London brass lighter",
                        "Equity cited Julian Friday and cleared him Wednesday under Greg Okafor",
                        "Daniel locked the porch counts under Dramatists Guild Article Eight",
                    ],
                    "falsely_believes": [
                        "Julian is still actively steering Simone's emotional vulnerability behind the scenes",
                    ],
                    "hides": [
                        "Deep professional thrill sensing she just found the exact nerve that makes Julian want to explain himself",
                    ],
                    "must_not_know": [
                        "Simone's Boston wedding reception walkout",
                    ],
                    "nested_tom": [
                        "Nadia believes Julian's ego will make him answer for Simone rather than letting Simone answer for herself",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Rafael and Daniel just nailed their side of the table cleanly",
                        "Nadia is deliberately baiting Julian into claiming authorship over her performance on 'hallway'",
                    ],
                    "falsely_believes": [
                        "Julian is about to kick the question straight over to her under his own Four-Chair rule",
                    ],
                    "hides": [
                        "Ready sharpness to answer Nadia herself with zero sentimentality",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm already signaled Martha outside the glass to watch how Julian handles the mystique",
                    ],
                    "nested_tom": [
                        "Simone believes Julian remembers her 7:40 AM kitchen warning word for word",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He put his own craft on the record cleanly, yet Nadia brushed straight past him back toward Julian and Simone",
                    ],
                    "falsely_believes": [
                        "Julian is going to pull Nadia's focus back onto the whole ensemble",
                    ],
                    "hides": [
                        "Simmering irritation watching Nadia dismiss his answer as 'clean legal answers'",
                    ],
                    "must_not_know": [
                        "What happened at Simone's brother's wedding in Boston or inside Julian's loft",
                    ],
                    "nested_tom": [
                        "Rafael believes the next thirty seconds will show whether the Four-Chair Compact is real or just pretty theater",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Nadia is setting a classic ego trap right in front of Julian",
                    ],
                    "falsely_believes": [
                        "Julian has grown disciplined enough since Monday to keep his mouth shut and let Simone answer",
                    ],
                    "hides": [
                        "Watchful tension with his uncapped red pen resting against his pad",
                    ],
                    "must_not_know": [
                        "Simone's private Grove Street confession to Julian",
                    ],
                    "nested_tom": [
                        "Daniel believes Arthur Lindholm through the glass is praying Julian says something dangerously quotable",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Nadia just handed Julian a microphone to sound like the most magnetic director on Broadway",
                    ],
                    "falsely_believes": [
                        "Julian's Four-Chair rule was mostly a negotiation tactic",
                    ],
                    "hides": [
                        "Tight calculation watching Arthur Lindholm lean forward beside her at the glass",
                    ],
                    "must_not_know": [
                        "How disastrously speaking for Simone will break the company backstage",
                    ],
                    "nested_tom": [
                        "Martha believes Julian cannot resist a killer quote when $1.8 million is watching through the glass",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen's media ambush landed at breakfast in Beat 33 -> Because of that, Julian opens the Four-Chair Press Compact on the record and Nadia bypasses Rafael and Daniel's clean institutional defenses to aim straight at Julian's pride over Simone's stillness on 'hallway' -> Irreversible consequence: Julian sits on a razor edge between honoring his own parity compact and seizing the room with his old intellectual brilliance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia",
                    "obvious_cliche_reaction": "Accuses Julian loudly of being a monster who abuses actresses.",
                    "original_chosen_reaction": "Praises the performance sincerely, validates Rafael and Daniel's legal answers with cool politeness, and then baits Julian's intellectual vanity with velvet precision.",
                    "new_light_reframe": "Makes Nadia genuinely formidable and believable as a top-tier New York Times Arts profiler.",
                    "voice_fingerprint_check": "Calm forensic journalism ('Clean legal answers, gentlemen', 'hit like an open wound').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Sits silently feeling sorry for himself.",
                    "original_chosen_reaction": "Jumps cleanly onto the mic first, names the 6:15 AM gossip hit aloud without shame, and claims his half of the porch.",
                    "new_light_reframe": "Makes it sting twice as hard when Nadia pivots right past him back to Julian and Simone.",
                    "voice_fingerprint_check": "Blunt grounded cadence ('called me furniture at six this morning', 'audited it live Wednesday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Every lifelong strategist reflex surges simultaneously—the urge to dismantle Nadia's frame with one unforgettable insight while Lindholm watches through the glass.",
                    "whole_life_pressure": "Bright morning glare off the glass doors makes Lindholm's silver watch catch the corner of Julian's eye.",
                    "sensory_perceptions": {
                        "sight": "Blinking red recorder dot; Arthur Lindholm stepping half a pace closer to the glass; Nadia's waiting pen.",
                        "hearing": "Quiet tick of the mezzanine wall clock; hum of distant 44th Street trucks.",
                        "touch_and_kinesthetics": "Cool polished walnut beneath his fingertips.",
                        "smell": "Fresh coffee urn and lemon furniture polish.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Winning over a skeptical London critic in thirty seconds by delivering a dazzling psychological thesis that made the front page."],
                    "emotions": {
                        "surface_emotion": "taut_razor_focus",
                        "hidden_underlying_emotion": "intoxicating_pull_of_old_intellectual_mastery",
                    },
                    "needs": ["Decide in two seconds whether to pass the mic to Simone or dominate the room himself"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran interviewer patience—leaving a deliberate pocket of air so a proud subject fills it.",
                    "whole_life_pressure": "Needs her lead quote locked cleanly by 11:00 AM to file before Friday's online push.",
                    "sensory_perceptions": {
                        "sight": "Julian's fingers resting still against the walnut; Simone sitting composed beside him.",
                        "hearing": "Faint hiss of the steam radiator by the window.",
                        "touch_and_kinesthetics": "Balanced weight of her slim pen ready above lined paper.",
                        "smell": "Waxed wood and fresh coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Her first big Times profile where the director talked himself straight into the headline while his cast watched."],
                    "emotions": {
                        "surface_emotion": "polite_unhurried_attention",
                        "hidden_underlying_emotion": "keen_expectation_of_a_telling_slip",
                    },
                    "needs": ["Get Julian speaking unguardedly about the psychology behind Simone's porch silence"],
                    "intentions": "Hold silence two full beats and let Julian take the bait.",
                    "internal_monologue": "Rafael and Daniel are clean. Now let us see if Julian Kaczmarek can actually let Simone answer her own question, or if he still needs to prove he built her.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Poised readiness to claim her own craft—anchored by full trust in Julian after last night.",
                    "whole_life_pressure": "Afternoon physical therapy appointment for her stiff shoulder sits at 2:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nadia's unblinking gaze locked on Julian; Rafael's shoulders still stiff beside her.",
                        "hearing": "Quiet scrape of Lindholm's dress shoes outside the glass door.",
                        "touch_and_kinesthetics": "Warm china cup against her palm.",
                        "smell": "Lemon polish and black tea.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Julian whispering 'zero armor' by the brick window twelve hours ago."],
                    "emotions": {
                        "surface_emotion": "cool_ready_poise",
                        "hidden_underlying_emotion": "quiet_expectation_that_julian_passes_her_the_floor",
                    },
                    "needs": ["Take Nadia's question cleanly on her own terms"],
                    "intentions": "Wait one beat for Julian to yield the floor under the Four-Chair Compact, then dismantle Nadia's Svengali theory herself.",
                    "internal_monologue": "Classic press trap, Nadia. Pass me the floor, Julian, and let me bury Hannah Doyle's ghost in two sentences.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Old Broadway bruise throbbing as Nadia glides right past his words.",
                    "whole_life_pressure": "Still has the StageWire tab open on his phone face-down in his lap.",
                    "sensory_perceptions": {
                        "sight": "Nadia's pen skipping straight from his name back to Julian and Simone.",
                        "hearing": "The word 'gentlemen' landing like a polite pat on the head.",
                        "touch_and_kinesthetics": "Forearms pressing steady against cool walnut.",
                        "smell": "Bitter urn coffee.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Being cropped to the edge of a press call photo in 2024."],
                    "emotions": {
                        "surface_emotion": "controlled_watchful_stiffness",
                        "hidden_underlying_emotion": "rising_suspicion_that_nothing_has_changed",
                    },
                    "needs": ["See Julian enforce the Four-Chair rule instead of taking center stage"],
                    "intentions": "Watch Julian's next ten seconds like a hawk.",
                    "internal_monologue": "Clean legal answers, gentlemen. She barely wrote my last name down. Come on, Julian, prove that four-chair speech wasn't just for show.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Playwright's finely tuned radar for when a director is about to step into his own spotlight.",
                    "whole_life_pressure": "Needs to email Dramatists Guild counsel by noon confirming First Preview timing compliance.",
                    "sensory_perceptions": {
                        "sight": "Julian's right knuckles lifting half an inch above the walnut tabletop.",
                        "hearing": "Silence stretching across the lounge.",
                        "touch_and_kinesthetics": "Red pen poised still between thumb and index finger.",
                        "smell": "Wood polish and damp wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Warning Julian in the 44th Street diner that his Guild shield drops the second Julian plays head-games."],
                    "emotions": {
                        "surface_emotion": "dry_skeptical_alertness",
                        "hidden_underlying_emotion": "sharp_unease_seeing_julian_coil_to_answer",
                    },
                    "needs": ["Ensure the interview stays anchored in authored craft"],
                    "intentions": "Watch closely whether Julian honors his own four-chair promise.",
                    "internal_monologue": "Shut up and let Simone answer, Kaczmarek. Do not take the bait.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Steady operational focus prepping Friday Preview Night 2 maintenance notes.",
                    "whole_life_pressure": "Checking why the stage-right rain speaker hummed mildly during intermission last night.",
                    "sensory_perceptions": {
                        "sight": "Prop drawer key ring sitting beside her Friday cue binder.",
                        "hearing": "Deck electrician testing channel three onstage.",
                        "touch_and_kinesthetics": "Cool clipboard edge against her hip.",
                        "smell": "Stage dust and warm cables.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Arthur Lindholm asking the house manager last night where the director's famous brass lighter was kept."],
                    "emotions": {
                        "surface_emotion": "methodical_calm",
                        "hidden_underlying_emotion": "mild_foreboding_about_the_mezzanine_interview",
                    },
                    "needs": ["Keep Friday tech notes spotless before evening call"],
                    "intentions": "Stay near the mezzanine stairwell once the interview breaks in case Martha tries to schedule an unlogged press stunt.",
                    "internal_monologue": "Four artists, one Times reporter, and Arthur Lindholm looming outside the glass. I give that lounge twenty minutes before somebody needs a fire extinguisher.",
                    "offscreen_activity": "Runs speaker diagnostics onstage with the deck electrician while logging Arthur Lindholm's lobby inquiry about the retired brass lighter.",
                },
            ],
        },
        "screenplay_beat": {"script": script34},
        "player_handoff": {
            "active_dilemma": "Nadia Osei just baited your pride directly in front of Arthur Lindholm and the live microphone, asking why Simone freezes on 'hallway' like an open wound and what you give her that nobody else in New York ever did.",
            "prompt": "With the red light blinking and Lindholm watching through the glass, how do you answer Nadia Osei's question?",
        },
    }

    # =========================================================================
    # BEAT 35: Fri Nov 13, 2026 - 10:48:00Z (+13 minutes)
    # THE COSTLY ACT II REVERSAL!
    # Julian's old intellectual-strategist reflex hijacks him under pressure:
    # he reframes Simone's private Boston wedding truth (from Beat 23) as an
    # "abstract dramaturgical thesis" AND double-taps the walnut table!
    # =========================================================================
    p35 = (
        "Seeing Arthur Lindholm step halfway through the glass doors while Nadia Osei's recorder blinks red "
        "in the silence, my old strategist reflex fires before I stop myself. Instead of handing the floor "
        "to Simone, I lean forward cleanly to dismantle Nadia's Svengali frame with an unforgettable artistic "
        "thesis, tapping my knuckles twice in crisp cadence against the walnut tabletop toward Simone as I say: "
        '"You are looking for a parlor trick where there is only human recognition, Nadia. Nobody needs a brass '
        'lighter to feel what happens on that word hallway. Every woman who has ever stood in a vestibule '
        'listening to her father lecture her about smoothing over awkward silences knows the exact second '
        'she refuses to cross back through a door and spend twenty years apologizing for taking up air. '
        'My job is not mining wounds; my job is holding the room quiet enough for an actress to walk into '
        'that recognition without flinching. Isn\'t that right, Simone?"'
    )
    script35 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "Arthur Lindholm steps one quiet pace inside the glass doors beside Martha Rosen. Across the walnut table, Julian leans forward and taps his knuckles twice in crisp, measured rhythm against the polished wood toward Simone.",
        "",
        "JULIAN",
        f"""You are looking for a parlor trick where there is only human recognition, Nadia. Nobody needs a brass lighter to feel what happens on that word hallway. Every woman who has ever stood in a vestibule listening to her father lecture her about smoothing over awkward silences knows the exact second she refuses to cross back through a door and spend twenty years apologizing for taking up air. My job is not mining wounds; my job is holding the room quiet enough for an actress to walk into that recognition without flinching. Isn't that right, Simone? {sc("N", "rule_or_effect", "trg_ensemble_press_parity", 100, {"activation_status": "active -> suppressed", "intensity_level": "violated_by_julian_appropriating_simone_private_boston_truth_on_record"}, "Julian broke his own Four-Chair Press Compact by speaking for Simone's craft and recycling her private Boston wedding confession as a press-room thesis", trigger_id="trg_ensemble_press_parity", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"])}""",
        "",
        "Dead quiet drops over the walnut table. Simone does not move a single muscle. Her hand lifts slowly off her china cup and rests flat beside her napkin, color draining clean from her cheekbones.",
        "",
        "Nadia Osei stops writing halfway through the word vestibule, looking slowly from Julian's double-tapped knuckles to Simone's frozen profile.",
        "",
        "NADIA",
        f"""What an extraordinarily vivid image, Mr. Kaczmarek. Standing in a vestibule refusing to apologize for taking up air. Simone, is that the exact emotional recognition Julian built with you for page sixty-five? {sc("M", "person_or_agent", "npc_nadia", 75, {"emotional": "cool_forensic_precision -> electrified_journalistic_clarity", "knowledge_gained": "Captured Julian's verbatim 'vestibule silence' quote and witnessed Simone go stone-cold immediately after his knuckle-tap"}, "Nadia captured Julian's astonishingly personal 'vestibule' quote and caught the instantaneous freeze across the table")}""",
        "",
        "Simone's gaze lifts cleanly to Nadia's recorder, voice smooth, polished, and dead cold.",
        "",
        "SIMONE",
        f"""Mr. Kaczmarek always loves the sound of his own architecture, Ms. Osei. My performance on page sixty-five belongs strictly to Daniel's script and my own craft. {sc("M", "person_or_agent", "npc_simone", 100, {"emotional": "cool_ready_poise -> ice_cold_betrayed_devastation", "social_relational": "shattered_personal_trust_invoking_immediate_armor"}, "Simone heard Julian recycle her private Grove Street Boston confession verbatim into a press-room shield and cue-tap the table")}""",
        "If you will excuse me, I have a two o'clock appointment and nothing left to add for the New York Times.",
        "",
        "Beside her, Rafael stares straight at the spot on the walnut where Julian's knuckles tapped twice. Daniel's uncapped red pen drops onto his legal pad with a flat plastic clack.",
        "",
        "RAFAEL",
        f"""Wait a minute. Four chairs, four voices, right? Funny how fast the room shrunk right back down to one voice tapping the table. {sc("M", "person_or_agent", "npc_rafael", 75, {"emotional": "controlled_watchful_stiffness -> bitter_vindicated_alienation", "social_relational": "lost_trust_in_julian_press_parity"}, "Rafael saw Julian hijack the Four-Chair table with a private cue-tap and leave him erased")}""",
        "",
        "At the glass doors, Arthur Lindholm's mouth curves upward in slow, unmistakable approval as Martha Rosen checks her watch.",
        "",
        "NADIA",
        "Thank you all very much. I have everything I need for tonight's early online edition.",
    ])

    beat35 = {
        "turn_metadata": {
            "beat_id": 35,
            "scene_title": "The Stolen Vestibule",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-13T10:48:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 10:48 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13m from 10:35:00Z across Nadia's questioning to the devastating Act II reversal at 10:48:00Z.",
            "why_cut_here": "Stages the major, genuinely costly Act II reversal: Julian's old intellectual-strategist habit hijacks him under press/investor pressure, weaponizing Simone's private Boston confession from Beat 23 plus a ghost double-tap cue right into Nadia Osei's microphone—winning Lindholm's approval at the exact instant he shatters Simone, Rafael, and Daniel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian tries to outflank Nadia and impress Lindholm with one brilliant reframe; Simone wants her private truth protected; Nadia wants the unmasked power dynamic on tape.",
                    "what_if_they_fail": "Julian 'wins' the soundbite and loses the real human trust that actually made the play transcendent.",
                    "why_now": "Lindholm stepping inside the doorway triggered Julian's deepest ego-control reflex at the exact second Nadia left silence open.",
                },
                "value_charge_flip": "relational_and_ensemble_trust: peak_parity -> catastrophic_self_inflicted_fracture",
                "active_opposition_and_clock": "Nadia Osei locks her headline for Friday's early online edition; Arthur Lindholm loves the Svengali flash he just witnessed.",
                "someone_behaves_badly": "Julian himself commits the devastating betrayal—recycling Simone's unguarded Grove Street confession word for word as 'universal dramaturgy' and double-tapping the walnut like his old brass lighter.",
            },
            "core_problem": "IS: Julian just proved Halvorsen's thesis by accident in front of the New York Times—turning Simone's most sacred private gift into press-room currency to win a room. SHOULD: Genuine love and parity never turn a partner's vulnerability into rhetorical ammunition.",
            "pressure_and_dilemma": "Julian succeeded in dazzling Arthur Lindholm and shutting down Nadia's simple legal attack, yet the victory is pure poison: Simone has gone dead cold, Rafael feels betrayed back into scenery, and Daniel caught the cue-tap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Catastrophically breached in spirit and letter by Julian's knuckle-tap and recycling of Simone's offstage Boston truth; penalty detonation imminent outside the lounge.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Endangered directly—Daniel's hard invariant warns he drops the Guild shield if Julian returns to psychological manipulation.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Tonight's Preview Night 2 execution is now severely poisoned by the rupture between Simone, Rafael, and Julian.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Shattered from within by Julian himself speaking for Simone's craft and exploiting her private biography on the record.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian recycled her exact private Boston wedding confession ('vestibule', 'smoothing over awkward silences', 'apologizing for taking up air') into Nadia Osei's microphone",
                        "Julian double-tapped the walnut table like a ghost cue while asking 'Isn't that right, Simone?'",
                    ],
                    "falsely_believes": [
                        "Julian may have consciously filed her Boston confession away Tuesday night waiting for a useful moment to spend it",
                    ],
                    "hides": [
                        "Deep, raw ache beneath her polished Broadway ice—refusing to give Nadia Osei a single tear on tape",
                    ],
                    "must_not_know": [
                        "That Julian's relapse was an automatic panic-ego reflex rather than premeditated malice",
                    ],
                    "nested_tom": [
                        "Simone believes Nadia Osei caught the exact freeze in her eyes and is about to print Julian's 'vestibule' quote as the centerpiece of the profile",
                    ],
                },
                "npc_nadia": {
                    "knows": [
                        "Julian delivered an astonishingly specific 'vestibule' monologue, tapped his knuckles twice on the table, and made Simone go ice-cold on the spot",
                        "Rafael openly called out Julian for shrinking the four-chair table back to one voice",
                    ],
                    "falsely_believes": [
                        "Julian still exerts a dark, hypnotic Svengali control over his lead actress in plain sight",
                    ],
                    "hides": [
                        "Pure journalistic triumph knowing she just captured the exact front-page portrait her editor wanted",
                    ],
                    "must_not_know": [
                        "The literal Boston wedding origin of the 'vestibule' metaphor",
                    ],
                    "nested_tom": [
                        "Nadia believes Martha and Arthur Lindholm are thrilled by the dramatic fireworks she just recorded",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian hijacked the table, tapped twice like a cue, and turned Simone stone-cold while leaving him totally sidelined again",
                    ],
                    "falsely_believes": [
                        "Julian's Four-Chair Press Compact was just another sleek mind game to keep him docile through First Preview",
                    ],
                    "hides": [
                        "Hot, bitter resolve never to let Julian steer his breath onstage again",
                    ],
                    "must_not_know": [
                        "What Simone specifically told Julian about her brother's wedding in Boston",
                    ],
                    "nested_tom": [
                        "Rafael believes tonight's Times piece is going to erase him completely while crowning Julian a dark genius",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian double-tapped the table and dropped an eerily personal speech that froze Simone solid",
                    ],
                    "falsely_believes": [
                        "Julian intentionally slipped back into offstage conditioning the moment Arthur Lindholm stepped inside the door",
                    ],
                    "hides": [
                        "Cold disappointment realizing he almost trusted Julian completely last night",
                    ],
                    "must_not_know": [
                        "The literal Boston wedding story behind Julian's words",
                    ],
                    "nested_tom": [
                        "Daniel believes he must confront Julian immediately about the Guild firewall before Preview Night 2",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Julian just captivated a cynical New York Times writer with a razor-edged 'Architect of Silence' monologue",
                    ],
                    "falsely_believes": [
                        "The cold tension around the table is proof of Julian's profitable avant-garde ruthlessness",
                    ],
                    "hides": [
                        "Decision to draft his $1.8M Myth-or-Pullback extension rider immediately for Saturday",
                    ],
                    "must_not_know": [
                        "That Julian just broke the genuine trust powering Act Two's stillness",
                    ],
                    "nested_tom": [
                        "Lindholm believes Julian will jump at his Saturday bonus offer once the Times article sells out December",
                    ],
                },
            },
            "cause_and_effect": "Nadia Osei baited Julian's ego in front of Arthur Lindholm in Beat 34 -> Because of that, Julian's old strategist reflex hijacks him into quoting Simone's private Boston confession verbatim as 'universal recognition' and cue-tapping the table -> Irreversible consequence: Julian dazzles Nadia and Lindholm at the exact instant he shatters Simone's trust, alienates Rafael, and puts Daniel's Guild shield in jeopardy.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Bursts into tears or shouts at Julian in front of the Times reporter.",
                    "original_chosen_reaction": "Goes impeccably cold in front of the recorder, slashes Julian with one surgical polite sentence ('loves the sound of his own architecture'), claims her craft back, and walks cleanly out of the interview.",
                    "new_light_reframe": "Protects her own dignity in public while making the looming corridor reckoning ten times more terrifying.",
                    "voice_fingerprint_check": "Glacial Broadway discipline ('Mr. Kaczmarek always loves the sound of his own architecture').",
                },
                {
                    "character_id": "npc_nadia",
                    "obvious_cliche_reaction": "Lectures Julian on ethics during the interview.",
                    "original_chosen_reaction": "Catches the freeze instantly, repeats Julian's exact phrase smoothly to confirm the blood in the water, and closes her recorder with polite efficiency.",
                    "new_light_reframe": "Shows how a real investigative profiler lets her subject hang himself on tape.",
                    "voice_fingerprint_check": "Velvet journalistic precision ('What an extraordinarily vivid image', 'I have everything I need').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant, sickening clarity hitting one second too late—recognizing the exact horror of winning a room with the same old reflex he swore he had buried.",
                    "whole_life_pressure": "The faint echo of his own two knuckle-taps feels louder than the whole room.",
                    "sensory_perceptions": {
                        "sight": "Color draining clean from Simone's face; Daniel's red pen clacking flat onto paper; Arthur Lindholm's approving smile at the glass.",
                        "hearing": "Click of Nadia's recorder switching off; Simone's quiet footsteps crossing the rug.",
                        "touch_and_kinesthetics": "Cold sting across his two right knuckles still resting on walnut.",
                        "smell": "Stale urn coffee and lemon wax.",
                        "taste": "Bitter ash in his mouth.",
                    },
                    "triggered_memories": ["Simone whispering in his kitchen three hours ago: 'Keep what belongs in this room locked strictly inside this room.'"],
                    "emotions": {
                        "surface_emotion": "stricken_stillness",
                        "hidden_underlying_emotion": "hollow_self_disgust_at_his_own_victory",
                    },
                    "needs": ["Follow Simone into the corridor immediately and face the cost without a single excuse"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Every survival mechanism honed since her brother's Boston reception snaps back into iron discipline.",
                    "whole_life_pressure": "Refuses to let Nadia Osei print a single crack in her public composure.",
                    "sensory_perceptions": {
                        "sight": "Julian's knuckles lifting off the polished walnut; Nadia's gleaming pen.",
                        "hearing": "Her own private Grove Street words echoed back across a press table.",
                        "touch_and_kinesthetics": "Smooth china rim releasing cleanly from her fingers.",
                        "smell": "Cold hallway air waiting beyond the lounge.",
                        "taste": "Metallic bitterness.",
                    },
                    "triggered_memories": ["Sitting in the dark on Grove Street thinking it was finally quiet enough to leave one real thing in the open."],
                    "emotions": {
                        "surface_emotion": "glacial_impeccable_control",
                        "hidden_underlying_emotion": "searing_grief_and_fury_at_being_mined_again",
                    },
                    "needs": ["Clear Nadia's sightline and lock the Offstage Parity Rule's penalty into stone"],
                    "intentions": "Wait ten seconds in the brick corridor outside the lounge until Nadia exits, then shut the personal door cleanly.",
                    "internal_monologue": "Vestibule. Smoothing over awkward silences. Apologizing for taking up air. And two little taps on the walnut like the brass never left his hand. Never again.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Bitter vindication turning Monday's vulnerability into hardened self-protection.",
                    "whole_life_pressure": "Must still walk onstage beside Simone tonight in front of five hundred paying people.",
                    "sensory_perceptions": {
                        "sight": "Two faint finger marks on the walnut where Julian tapped.",
                        "hearing": "Nadia snapping her recorder shut without asking Rafael one more question.",
                        "touch_and_kinesthetics": "Chair legs scraping sharply back as he stands.",
                        "smell": "Burnt coffee.",
                        "taste": "Bitter salt.",
                    },
                    "triggered_memories": ["Julian swearing in the 44th Street diner that the old whisper games were finished."],
                    "emotions": {
                        "surface_emotion": "cutting_dry_scorn",
                        "hidden_underlying_emotion": "stinging_betrayal_after_finally_trusting_a_director",
                    },
                    "needs": ["Reclaim total ownership of his performance onstage tonight without taking another note from Julian"],
                    "intentions": "Walk straight down to his dressing room and stay clear of Julian until half-hour.",
                    "internal_monologue": "Four chairs, four voices. Took thirteen minutes for Julian Kaczmarek to turn the room right back into his private chess match. Fine. Watch me play page sixty-four on my own clock tonight.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, protective writer's fury snapping straight back into place.",
                    "whole_life_pressure": "Guild filing sits in his coat pocket reminding him why he never dropped his guard.",
                    "sensory_perceptions": {
                        "sight": "Simone's rigid back disappearing toward the corridor; Lindholm smiling outside the glass.",
                        "hearing": "Plastic clack of his own red pen hitting the pad.",
                        "touch_and_kinesthetics": "Tight grip folding his legal pad shut.",
                        "smell": "Wood polish.",
                        "taste": "Sour coffee.",
                    },
                    "triggered_memories": ["Telling Julian Monday night: 'You pull one parlor trick yourself, and I fold that rider back into my briefcase.'"],
                    "emotions": {
                        "surface_emotion": "cold_clipped_disgust",
                        "hidden_underlying_emotion": "anger_at_himself_for_believing_julian_had_changed",
                    },
                    "needs": ["Confront Julian the instant Nadia clears the stairs"],
                    "intentions": "Stay by the lounge doorway and put Julian on formal notice over the Guild firewall.",
                    "internal_monologue": "Look at Lindholm grinning through the glass. Julian just won the New York Times and broke his own cast in twenty seconds flat.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Commercial adrenaline misreading backstage catastrophe as riveting press heat.",
                    "whole_life_pressure": "Lindholm just whispered 'Saturday one-fifteen, Martha, bring the extension draft.'",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei hurrying happily down the stairs toward 44th Street.",
                        "hearing": "Arthur Lindholm's low approving chuckle beside her elbow.",
                        "touch_and_kinesthetics": "Cool brass stair rail under her gloved palm.",
                        "smell": "Lindholm's cedar cologne.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["A 2015 Broadway drama whose backstage feud sold out nine straight months."],
                    "emotions": {
                        "surface_emotion": "smooth_commercial_triumph",
                        "hidden_underlying_emotion": "fleeting_unease_at_simone_cold_exit",
                    },
                    "needs": ["Escort Lindholm to his town car and lock Saturday's extension terms"],
                    "intentions": "Walk Nadia and Lindholm cleanly downstairs while leaving Julian to patch up backstage morale.",
                    "internal_monologue": "That quote is going straight above the fold. Whatever Simone is annoyed about, a six-month extension cures bruised feelings fast.",
                    "offscreen_activity": "Escorts Arthur Lindholm and Nadia Osei down the mezzanine stairs while confirming Saturday's 1:15 PM extension meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": script35},
        "player_handoff": {
            "active_dilemma": "You dazzled Nadia Osei and Arthur Lindholm by recycling Simone's private Boston wedding truth into a press-room thesis and cue-tapping the table—shattering your own Four-Chair Compact, freezing Simone solid, alienating Rafael, and alarming Daniel.",
            "prompt": "Seventeen minutes later in the quiet brick corridor outside the mezzanine lounge as Nadia and Martha clear the stairs, Simone is waiting by the exit door—what do you say?",
        },
    }

    # =========================================================================
    # BEAT 36: Fri Nov 13, 2026 - 11:05:00Z (+17 minutes)
    # St. Mark Mezzanine Brick Corridor — THE RUPTURE!
    # trg_offstage_parity_vow BREACH PENALTY FIRES (active -> suppressed,
    # strict rehearsal-room formality locked!); Daniel puts trg_guild_comma_firewall
    # on a knife-edge warning!
    # =========================================================================
    p36 = (
        "Seventeen minutes later at 11:05 AM, once Martha and Arthur Lindholm finish escorting Nadia Osei "
        "down the marble stairs, I step into the quiet brick corridor where Simone stands by the stage-door "
        "stairwell zipping her wool coat with Daniel leaning silently in the lounge doorway behind me. "
        "Stopping four full feet away without reaching for her arm or pretending it was a clever accident, "
        "I keep my voice bare and level: "
        '"I broke it, Simone. Not by accident and not for the play. Lindholm stepped into the door, Nadia '
        'left a pocket of air, and I reached straight for the one true thing you gave me off 44th Street '
        'because my ego wanted to win the room. I am not asking you to smooth it over."'
    )
    script36 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE CORRIDOR - MORNING",
        "",
        "Heavy brass lobby doors thud shut one floor below. Pale stairwell light falls across exposed brick. Simone finishes zipping her wool coat neatly to her collarbone as Julian stops four full feet away. Behind him in the lounge doorway, Daniel stands motionless with his legal pad tucked beneath one arm.",
        "",
        "JULIAN",
        "I broke it, Simone. Not by accident and not for the play. Lindholm stepped into the door, Nadia left a pocket of air, and I reached straight for the one true thing you gave me off 44th Street because my ego wanted to win the room. I am not asking you to smooth it over.",
        "",
        "Simone slips her dark scarf once around her neck, eyes clear, dry, and utterly devoid of tears.",
        "",
        "SIMONE",
        "Good. Because you are never smoothing anything over with me again, Julian.",
        "Vestibule. Smoothing over awkward silences. Apologizing for taking up air. You sat in my bedroom at one-fifteen in the morning listening to the one piece of my life I never gave a single person in this industry, and forty-eight hours later you packaged it into a Times soundbite and tapped the wood twice so I would nod on cue.",
        f"""Look at how well your old habit works: Arthur Lindholm walked down those stairs smiling like he bought a racehorse, and Nadia Osei got her front-page Svengali. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 100, {"activation_status": "active -> suppressed", "intensity_level": "breached_strict_rehearsal_formality_locked"}, "Simone enforced the exact penalty clause of the Offstage Parity Rule, terminating personal closeness and locking strict rehearsal-room formality", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "You know the exact rule I laid down on your oak table last Friday night, Julian. Slip back into director-and-instrument games once, and the offstage door shuts permanently.",
        f"""From this minute through opening night, we do not meet off Forty-Fourth Street, we do not speak alone in a hallway, and every single blocking note you have for me goes strictly through Claire's headset. Clear, Mr. Kaczmarek? {sc("M", "person_or_agent", "npc_simone", 75, {"emotional": "ice_cold_betrayed_devastation -> surgical_unbreakable_detachment", "social_relational": "enforced_strict_rehearsal_formality_banning_offstage_contact"}, "Simone locked her boundary cleanly into strict professional formality without yelling or pleading")}""",
        "",
        "Simone pushes the steel stairwell bar open without waiting for an answer; the latch clicks clean behind her.",
        "",
        "From the lounge doorway, Daniel steps two paces into the brick hall, red pen capped tight between his fingers.",
        "",
        "DANIEL",
        "I do not know what happened in Boston or wherever you pulled that vestibule speech from, Julian, and I do not want to know.",
        f"""What I saw was two neat little knuckle-taps on walnut and my lead actress turning to glass while Rafael got shoved back into the wings. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "cold_clipped_disgust -> stern_conditional_watchfulness", "social_relational": "placed_guild_firewall_on_knife_edge_probation"}, "Daniel warned Julian directly that his Guild protection drops the instant another head-game touches the cast")}""",
        "My Dramatists Guild Comma Firewall stays in Claire's binder solely because I refuse to let Arthur Lindholm butcher my play. You pull one more private trick on my cast tonight, Julian, and I hand my shield straight back to Martha myself.",
    ])

    beat36 = {
        "turn_metadata": {
            "beat_id": 36,
            "scene_title": "Strict Formality Locked",
            "location_id": "mezzanine_corridor",
            "in_world_timestamp": "2026-11-13T11:05:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 11:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 minutes",
            "calendar_check": "Advances monotonically +17m from 10:48:00Z to 11:05:00Z after Nadia Osei, Martha, and Lindholm descend to the lobby.",
            "why_cut_here": "Executes the exact, non-negotiable mechanical penalty of trg_offstage_parity_vow (locking Simone and Julian into strict rehearsal-room formality via Claire), refuses cheap forgiveness, and adds Daniel's cold Guild warning right before Friday Preview Night 2.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to own his betrayal plainly without hiding; Simone wants her inviolable boundary enforced to the letter; Daniel wants to protect his play and cast from Julian's relapse.",
                    "what_if_they_fail": "If Simone softens or accepts an apology, her parity vow was hollow; if Julian retreats into resentment, the company collapses tonight.",
                    "why_now": "Immediate reckoning before Nadia's online piece drops at 5:45 PM and Preview Night 2 opens at 8:00 PM.",
                },
                "value_charge_flip": "personal_bond_and_alliance: shattered -> formally_quarantined",
                "active_opposition_and_clock": "Simone's strict formality lock; Daniel's knife-edge Guild warning; 6 hours 40 minutes until Nadia's early online piece drops before Preview Night 2.",
                "someone_behaves_badly": "Daniel coldly withholds any sympathy for Julian's confession, treating Julian's remorse as irrelevant compared to the visible damage done to Simone and Rafael.",
            },
            "core_problem": "IS: Admitting a betrayal honestly does not undo the wound—Julian's own past rule now locks him out of Simone's life while Nadia's article is already being typeset. SHOULD: Real accountability means accepting the penalty cleanly without trying to maneuver around it.",
            "pressure_and_dilemma": "Julian cannot approach Simone offstage or bypass Claire without proving her worst fear true, yet tonight's Preview Night 2 has to go up with a fractured lead pair and an explosive Times article hitting phones right before half-hour.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Breach penalty formally executed: offstage personal contact terminated, strict rehearsal-room formality via Claire's headset enforced.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel explicitly reinforces the hard invariant—shield protects the play from Lindholm/Halvorsen only, and drops immediately if Julian pulls another mind-game.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Still live for tonight's 8:00 PM Preview Night 2 despite the cast fracture.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Broken by Julian in Beat 35; press fallout now hurtling toward 5:45 PM online publication.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted outright his ego stole her private truth to win the room",
                        "She formally enforced the Offstage Parity Rule penalty banning offstage contact and routing all notes through Claire",
                    ],
                    "falsely_believes": [
                        "Julian will probably try to exploit Lindholm's incoming extension praise once the Times piece drops tonight",
                    ],
                    "hides": [
                        "Sharp ache walking down the cold stairwell knowing how real last night felt before ten-forty-eight",
                    ],
                    "must_not_know": [
                        "Arthur Lindholm's incoming Saturday ultimatum demanding Rafael's billing demotion and the brass lighter display",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael is going to walk onstage tonight burning with anger at both Julian and the press",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Simone shut down all private contact with Julian and routed notes strictly through Claire",
                        "Julian admitted breaking his word rather than spinning an excuse",
                    ],
                    "falsely_believes": [
                        "Simone's cold detachment will keep tonight's Preview Night 2 technically clean even if joyless",
                    ],
                    "hides": [
                        "Grudging sliver of notice that Julian didn't lie or blame Nadia when cornered—though still refuses to let him off the hook",
                    ],
                    "must_not_know": [
                        "The literal Boston wedding story behind the vestibule quote",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha and Lindholm have zero idea how badly Julian just fractured the company behind their backs",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Just saw Simone stride straight out the stage door looking ice-cold right after Nadia Osei left smiling",
                    ],
                    "falsely_believes": [
                        "Nadia Osei probably ambushed Simone with a hostile personal question",
                    ],
                    "hides": [
                        "Immediate stage-manager readiness to buffer the backstage room before evening call",
                    ],
                    "must_not_know": [
                        "That Julian himself caused the rupture inside the mezzanine lounge",
                    ],
                    "nested_tom": [
                        "Claire believes Martha is about to come backstage asking for press favors before 7:30 PM",
                    ],
                },
            },
            "cause_and_effect": "Julian weaponized Simone's private Boston confession and cue-tapped the table in Beat 35 -> Because of that, Simone enforces the exact breach penalty of trg_offstage_parity_vow locking them into strict rehearsal-room formality via Claire, and Daniel puts trg_guild_comma_firewall on knife-edge probation -> Irreversible consequence: Julian faces Preview Night 2 completely isolated from the woman he loves and the ensemble he built.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Slaps Julian or breaks down sobbing while demanding he swear he loves her.",
                    "original_chosen_reaction": "Zips her wool coat calmly, quotes his stolen words with clinical precision, invokes the exact penalty clause she set on Day 3, and exits cleanly calling him 'Mr. Kaczmarek'.",
                    "new_light_reframe": "Honors Simone's formidable intelligence and proves conditional narrative vows carry real, agonizing teeth.",
                    "voice_fingerprint_check": "Surgical dignity ('Clear, Mr. Kaczmarek?', 'never smoothing anything over with me again').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Tells Julian how to win Simone back.",
                    "original_chosen_reaction": "Explicitly refuses to hear the gossip ('do not want to know') and lays down a blunt contractual warning tying his Guild shield strictly to cast safety.",
                    "new_light_reframe": "Keeps Daniel's focus fiercely on the play and the actors' welfare rather than romantic advice.",
                    "voice_fingerprint_check": "Dry contractual severity ('my lead actress turning to glass', 'hand my shield straight back to Martha myself').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Stark, sobering realization that every intellectual trick he ever prized just cost him the one real unguarded thing in his life.",
                    "whole_life_pressure": "His phone buzzes twice inside his pocket with exuberant texts from Martha Rosen.",
                    "sensory_perceptions": {
                        "sight": "Steel stairwell door swinging shut behind Simone; Daniel's capped red pen pointed flat at his chest.",
                        "hearing": "Metallic click of the stairwell latch echoing down exposed brick.",
                        "touch_and_kinesthetics": "Draft of cold street air rushing up the stairs.",
                        "smell": "Cold stone, dry plaster, faint trace of Simone's wool coat fading.",
                        "taste": "Bitter emptiness.",
                    },
                    "triggered_memories": ["Peter Halvorsen's Wednesday evening warning: 'See whether you can survive four months of loving the people you used to dissect once the spotlight stops feeling dangerous.'"],
                    "emotions": {
                        "surface_emotion": "hollow_accepting_stillness",
                        "hidden_underlying_emotion": "sharp_undeniable_grief_at_his_own_failure",
                    },
                    "needs": ["Honor Simone's strict formality without trying a single manipulative shortcut before Preview Night 2"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-preservation overriding the warm pull of last night.",
                    "whole_life_pressure": "Physical therapy at 2:00 PM followed by 7:30 PM Preview Night 2 call.",
                    "sensory_perceptions": {
                        "sight": "Julian standing four feet away without reaching for her; clean steel exit bar ahead.",
                        "hearing": "Her own voice landing flat and final against brick.",
                        "touch_and_kinesthetics": "Cold wool zipper touching her chin; cold steel bar yielding under her palm.",
                        "smell": "Cold November street draft.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Stepping out of the Boston reception vestibule swearing nobody would ever turn her silence into their property."],
                    "emotions": {
                        "surface_emotion": "impeccable_glacial_calm",
                        "hidden_underlying_emotion": "deep_bruised_heartbreak_locked_behind_steel",
                    },
                    "needs": ["Put forty blocks between herself and Julian until evening call and protect her work onstage tonight"],
                    "intentions": "Walk down 44th Street, make her 2:00 PM therapy appointment, and return at 7:30 PM strictly as a professional.",
                    "internal_monologue": "At least he did not insult my intelligence by calling it an accident. Does not change a single word. Claire's headset only, Mr. Kaczmarek.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty to his cast hardening into watchful distance.",
                    "whole_life_pressure": "Needs to call Dramatists Guild business affairs before lunch.",
                    "sensory_perceptions": {
                        "sight": "Julian standing wholly alone in the cold corridor after the stairwell door shuts.",
                        "hearing": "Distant murmur of box-office phones ringing downstairs.",
                        "touch_and_kinesthetics": "Stiff cardboard back of his legal pad pressed against his ribs.",
                        "smell": "Dusty stairwell brick.",
                        "taste": "Stale coffee.",
                    },
                    "triggered_memories": ["Watching a brilliant off-Broadway ensemble implode mid-previews in 2019 because the director loved his own press clips."],
                    "emotions": {
                        "surface_emotion": "dry_unsparing_warning",
                        "hidden_underlying_emotion": "grave_worry_for_tonight_preview_run",
                    },
                    "needs": ["Keep his play intact through Preview Night 2 and watch whether Julian actually changes under fire"],
                    "intentions": "Walk down to the stage door, check on Rafael quietly, and wait for Nadia's online piece to hit.",
                    "internal_monologue": "He owned it without lying, I will give him that much. Does not fix a broken porch at eight o'clock tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded pride crystallizing into solitary stage focus.",
                    "whole_life_pressure": "Missed two calls from his agent asking how the Times sit-down went.",
                    "sensory_perceptions": {
                        "sight": "Empty dressing room three mirror framed by cool white bulbs.",
                        "hearing": "Distant vacuum starting up in the mezzanine lobby.",
                        "touch_and_kinesthetics": "Warm wool cuff of his stage coat gripped tight in one hand.",
                        "smell": "Soap and cold radiator metal.",
                        "taste": "Tap water.",
                    },
                    "triggered_memories": ["Promising himself Monday night he would never let anyone turn him into doorway furniture again."],
                    "emotions": {
                        "surface_emotion": "hardened_self_reliance",
                        "hidden_underlying_emotion": "deep_disillusionment_with_julian",
                    },
                    "needs": ["Survive Nadia's article when it drops and hold his own ground onstage tonight"],
                    "intentions": "Grab lunch alone on Ninth Avenue and return at 6:30 PM ready to read the damage.",
                    "internal_monologue": "Let Nadia print whatever monument to Julian Kaczmarek she wants. When those lights hit page sixty-four tonight, nobody owns my tempo except me.",
                    "offscreen_activity": "Packs his bag in dressing room three without waiting for Julian or Daniel and walks out to Ninth Avenue alone.",
                },
            ],
        },
        "screenplay_beat": {"script": script36},
        "player_handoff": {
            "active_dilemma": "Simone has formally enforced the Offstage Parity Rule breach penalty—locking all contact strictly to Claire's headset—and Daniel has placed his Guild firewall on knife-edge probation while Nadia Osei rushes her profile to early online print.",
            "prompt": "Jump forward seven hours and twenty-five minutes to Friday evening at 6:30 PM backstage right after Nadia Osei's New York Times piece drops online—how do you walk into the green room?",
        },
    }

    return [
        (p33, beat33),
        (p34, beat34),
        (p35, beat35),
        (p36, beat36),
    ]


def build_chunk_04_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 37-40: NYT online fallout, Preview Night 2 fracture, Lindholm's rider, Act II crucible cliffhanger."""

    # =========================================================================
    # BEAT 37: Fri Nov 13, 2026 - 18:30:00Z (+7 hours 25 minutes, Time Skip #3)
    # St. Mark Green Room — Friday Preview Night 2 Half-Hour Call!
    # Nadia Osei's online NYT piece ("The Architect of Silence") just dropped!
    # =========================================================================
    p37 = (
        "I fast-forward seven hours and twenty-five minutes to Friday evening at 6:30 PM in the backstage "
        "green room, forty-five minutes after Nadia Osei's online New York Times profile 'The Architect of "
        "Silence' hit every phone in Manhattan and pushed box-office sales out three extra weeks. Standing "
        "quietly inside the brick doorway without crossing into Simone's path or trying to soften the room, "
        "I glance at the folded printout slapping flat onto the coffee counter in front of Rafael and say "
        "evenly to the whole company: "
        '"I read every paragraph on the walk over. My vestibule quote is at the top of column two, Hannah '
        'Doyle\'s brass lighter is in paragraph four, and Rafael got reduced to two lines of scenery while '
        'box office just sold out another twenty-one nights. I am not asking anyone here for absolution '
        'before eight o\'clock. Tell me straight what you need from me to get through Preview Night Two clean."'
    )
    script37 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING",
        "",
        "Harsh yellow bulbs glare over the stained coffee counter. A folded printout of Nadia Osei's online New York Times article sits flat beside the kettle beneath Rafael's open palm. Simone stands near the costume rack fastening her silver watch without looking toward the doorway where Julian stands motionless.",
        "",
        "JULIAN",
        "I read every paragraph on the walk over. My vestibule quote is at the top of column two, Hannah Doyle's brass lighter is in paragraph four, and Rafael got reduced to two lines of scenery while box office just sold out another twenty-one nights. I am not asking anyone here for absolution before eight o'clock. Tell me straight what you need from me to get through Preview Night Two clean.",
        "",
        "Rafael taps the folded paper once with his knuckle, voice low, flat, and razor sharp.",
        "",
        "RAFAEL",
        f"""Two sentences, Julian. Out of two thousand words, Nadia Osei gave my entire Act Two performance two sentences and spent four paragraphs analyzing how Julian Kaczmarek sculpts a woman's vestibule silence. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "bitter_vindicated_alienation -> cold_defiant_detachment", "knowledge_gained": "Read Nadia Osei's online NYT profile reducing his role to two sentences while quoting Julian's vestibule speech and Halvorsen's four-month warning"}, "Rafael read the published NYT profile confirming his worst fear of being erased beside Julian's myth")}""",
        "And read the last quote from your unnamed Chicago consultant before you walk out to row ten: four months before the mirror cracks. Tell you what I need tonight? Stay out of my wings and do not touch my tempo.",
        "",
        "Without turning her head an inch from the wardrobe mirror, Simone speaks cleanly across the room to Claire beside the corkboard.",
        "",
        "SIMONE",
        f"""Claire, please inform Mr. Kaczmarek that my blocking at mark three is set, my vocal check is complete, and I require zero pre-curtain notes tonight. {sc("M", "person_or_agent", "npc_simone", 25, {"knowledge_gained": "Read Nadia Osei's published NYT profile featuring Julian's vestibule quote as its centerpiece"}, "Simone enforced strict rehearsal-room formality publicly by routing all communication strictly through Claire")}""",
        "If anything shifts electrically on Cue Forty-Two, relay it strictly through your stage-management headset.",
        "",
        "Simone picks up her black shawl and walks cleanly out toward the stage-left wings without sparing Julian a single glance. Rafael follows two paces behind her, letting the heavy corridor door thud shut.",
        "",
        "Claire exhales quietly, steps to the counter, and slides a sealed brown prop envelope slowly across the laminate toward Julian.",
        "",
        "CLAIRE",
        f"""You should know what hit Martha's inbox fifteen minutes after Nadia's piece went live, Julian. {sc("M", "person_or_agent", "npc_claire", 50, {"knowledge_gained": "Learned Arthur Lindholm asked Martha to put Julian's retired brass lighter in a velvet lobby vitrine for Sunday's press rush", "emotional": "quietly_approving_steadiness -> dry_sober_concern"}, "Claire delivered Arthur Lindholm's lobby vitrine request for the retired brass lighter")}""",
        "Arthur Lindholm loved the article so much he asked Martha if stage management can hand over your famous tarnished brass lighter for a velvet lobby display case beside the Playbill board before Sunday's press rush.",
        "I told Martha it is locked personal property until you sign a release. Your call, Julian, because tonight's house is already five hundred deep and nobody in that green room is breathing together anymore.",
    ])

    beat37 = {
        "turn_metadata": {
            "beat_id": 37,
            "scene_title": "The Architect of Silence",
            "location_id": "green_room",
            "in_world_timestamp": "2026-11-13T18:30:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 6:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 25 minutes",
            "calendar_check": "Advances monotonically +7h 25m from Friday 11:05:00Z corridor rupture to 18:30:00Z Preview Night 2 pre-call.",
            "why_cut_here": "Pays off Nadia Osei's double-edged online profile (box-office gold paired with backstage devastation), shows Simone ruthlessly enforcing the breached Offstage Parity formality lock via Claire, ignites Rafael's alienation ahead of live Cue Forty-Two, and drops the bitter irony of Arthur Lindholm wanting the retired brass lighter for a lobby display case.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to keep Preview Night 2 from shattering onstage; Rafael wants Julian out of his orbit; Simone wants her strict formality boundary respected without friction; Lindholm wants to monetize Julian's retired lighter.",
                    "what_if_they_fail": "Preview Night 2 fractures live in front of 500 seats while Martha and Lindholm push deeper into the Svengali myth.",
                    "why_now": "Nadia's piece just went viral across Broadway 45 minutes ago and half-hour call arrives in 60 minutes.",
                },
                "value_charge_flip": "commercial_vs_human: box_office_surging -> company_hollowed_out",
                "active_opposition_and_clock": "Nadia Osei's viral 'Architect of Silence' profile; Lindholm demanding the brass lighter for a lobby vitrine; 90 minutes until Preview Night 2 curtain.",
                "someone_behaves_badly": "Simone freezes Julian out completely in front of Rafael and Claire, referring to him in the third person strictly through stage management.",
            },
            "core_problem": "IS: The exact press myth Julian once thrived on just sold out twenty-one extra nights while destroying the living trust of his cast—and now the investor wants to put the brass lighter itself under museum glass. SHOULD: Success bought by selling out your own people feels like ash.",
            "pressure_and_dilemma": "Julian cannot force Simone or Rafael to talk to him without repeating his exact sin, yet watching them walk onto the porch estranged guarantees Cue Forty-Two will mutate tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Penalty actively enforced in public—Simone addresses Julian exclusively in third person via Claire.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Still intact in Claire's binder; Daniel stays wary ahead of tonight's run.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Now dangerously strained—Rafael explicitly warns Julian not to touch his tempo tonight.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Collapsed into Nadia's viral Svengali spread erasing Rafael to two sentences.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Nadia Osei's NYT piece gave him two lines while devoting four paragraphs to Julian's 'vestibule silence'",
                        "Halvorsen's anonymous quote warns of 'four months before the mirror cracks'",
                    ],
                    "falsely_believes": [
                        "Julian will probably fold and accept Lindholm's Svengali marketing push once the box office numbers roll in",
                    ],
                    "hides": [
                        "Hot impulse to seize back his own rhythmic autonomy on Cue Forty-Two tonight even if it breaks Monday's pact",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm already plans to demand Rafael's billing demotion Saturday afternoon",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone is furious enough at Julian to play tonight like cold steel",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Her private 'vestibule' phrasing is now sitting in column two of the New York Times online",
                        "Box office surged twenty-one extra nights on the back of Julian's soundbite",
                    ],
                    "falsely_believes": [
                        "Julian is only apologizing cleanly now because he sees the cast pulling away",
                    ],
                    "hides": [
                        "Cold fury every time she sees the word 'vestibule' in print",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm just asked to display Julian's tarnished brass lighter in a velvet lobby vitrine",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael is on edge enough to rush page sixty-four tonight unless she holds the porch iron-tight",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Simone is routing all notes strictly through stage management",
                        "Arthur Lindholm wants Julian's retired brass lighter placed in a velvet lobby case before Sunday",
                    ],
                    "falsely_believes": [
                        "Julian and Simone's rupture was caused solely by Julian hogging the Times spotlight",
                    ],
                    "hides": [
                        "Deep concern that tonight's Cue Forty-Two will crack under live backstage ice",
                    ],
                    "must_not_know": [
                        "Simone's Boston wedding truth behind the vestibule phrase",
                    ],
                    "nested_tom": [
                        "Claire believes Julian is genuinely shaken rather than scheming right now",
                    ],
                },
            },
            "cause_and_effect": "Simone enforced strict rehearsal formality and Nadia rushed her piece to print in Beat 36 -> Because of that, 'The Architect of Silence' surges ticket sales while publicly erasing Rafael, locking Simone behind Claire's headset, and prompting Lindholm to ask for the brass lighter as a lobby trophy -> Irreversible consequence: The ensemble walks into Preview Night 2 emotionally splintered with Cue Forty-Two set to detonate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Turns around and argues with Julian about the published article.",
                    "original_chosen_reaction": "Refuses to turn from the wardrobe mirror and delivers her blocking confirmation strictly to Claire in crisp third person.",
                    "new_light_reframe": "Demonstrates how mercilessly clean real adult boundaries feel once violated.",
                    "voice_fingerprint_check": "Immaculate third-person formality ('please inform Mr. Kaczmarek that my blocking at mark three is set').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Lectures Julian about mistreating his actors.",
                    "original_chosen_reaction": "Slides the brown prop envelope cleanly across the counter, reports Lindholm's velvet vitrine request deadpan, and notes that nobody in the green room is breathing together anymore.",
                    "new_light_reframe": "Highlights the grotesque commercial irony of turning Julian's retired weapon into a Broadway lobby souvenir.",
                    "voice_fingerprint_check": "Grounded stage-manager realism ('locked personal property until you sign a release', 'nobody in that green room is breathing together').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Bitter irony hitting hard—watching the exact commercial triumph he spent ten years chasing feel completely hollow the moment it lands on his actors' backs.",
                    "whole_life_pressure": "Twenty-one extra sold-out nights and his phone has seventeen congratulatory messages from Broadway agents he hasn't opened.",
                    "sensory_perceptions": {
                        "sight": "Brown prop envelope sliding across stained laminate; Simone's reflection fastening her watch without glancing at him.",
                        "hearing": "Heavy corridor door thudding shut behind Rafael.",
                        "touch_and_kinesthetics": "Cool paper edges of the sealed envelope resting beside his fingertips.",
                        "smell": "Burnt green-room coffee and dusty wardrobe wool.",
                        "taste": "Flat copper dryness.",
                    },
                    "triggered_memories": ["Smiling through a London opening party where nobody in the cast met his eyes."],
                    "emotions": {
                        "surface_emotion": "sober_unflinching_stillness",
                        "hidden_underlying_emotion": "sharp_repulsion_at_lindholm_vitrine_request",
                    },
                    "needs": ["Refuse Lindholm's lobby display and watch Preview Night 2 honestly without interfering"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Burn of public erasure overriding Monday's collaborative loyalty.",
                    "whole_life_pressure": "His cousin texted asking why the New York Times barely printed his name.",
                    "sensory_perceptions": {
                        "sight": "Two thin lines of newsprint summarizing two months of his work.",
                        "hearing": "Julian's flat admission from the doorway.",
                        "touch_and_kinesthetics": "Crisp paper creasing under his palm.",
                        "smell": "Kettle steam and hairspray.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Standing on the porch last night thinking he had finally broken through."],
                    "emotions": {
                        "surface_emotion": "cold_clipped_defiance",
                        "hidden_underlying_emotion": "burning_determination_to_force_the_room_to_see_him_tonight",
                    },
                    "needs": ["Reclaim total agency onstage tonight regardless of Monday's pact"],
                    "intentions": "Walk onstage at 8:00 PM owning every breath on his own terms.",
                    "internal_monologue": "Two sentences. My cousin read that piece on his lunch break in Newark. Nobody is keeping me standing still like a statue behind that sill tonight.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Armored precision holding grief completely out of reach until curtain falls.",
                    "whole_life_pressure": "Her mother called twice from Boston after seeing the online Times alert—Simone let both calls go to voicemail.",
                    "sensory_perceptions": {
                        "sight": "Silver clasp snapping cleanly shut on her wrist in the lit mirror.",
                        "hearing": "Julian's voice stopping politely at the doorway.",
                        "touch_and_kinesthetics": "Soft weight of her black stage shawl settling across her shoulders.",
                        "smell": "Powder and pressed silk.",
                        "taste": "Warm water.",
                    },
                    "triggered_memories": ["Seeing the word 'vestibule' bolded in a pull-quote on her phone an hour ago."],
                    "emotions": {
                        "surface_emotion": "impenetrable_professional_ice",
                        "hidden_underlying_emotion": "exhausted_rage_that_her_family_could_read_that_quote",
                    },
                    "needs": ["Deliver an untouchable performance tonight without letting Julian or Rafael throw her off center"],
                    "intentions": "Head straight to the wings and lock onto Daniel's text alone.",
                    "internal_monologue": "Two missed calls from Boston already. Thank God my father never reads the Arts section. Stay out of my way tonight, Julian.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Protective stage-manager alarm watching a brilliant cast turn cold in twelve hours.",
                    "whole_life_pressure": "House manager just confirmed standing-room tickets sold out within ten minutes of Nadia's online drop.",
                    "sensory_perceptions": {
                        "sight": "Empty doorway swinging shut behind both leads; brown envelope resting between herself and Julian.",
                        "hearing": "Crowd chatter building early in the lobby beyond the brick wall.",
                        "touch_and_kinesthetics": "Weight of the closed brass lighter sliding inside the brown paper.",
                        "smell": "Coffee and gaffer tape.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["A 2020 Broadway company that stayed sold out for four months while the two leads stopped speaking offstage."],
                    "emotions": {
                        "surface_emotion": "frank_unsentimental_steadiness",
                        "hidden_underlying_emotion": "deep_worry_over_tonight_second_act",
                    },
                    "needs": ["Keep Cue Forty-Two safe tonight even if the actors go to war inside it"],
                    "intentions": "Head up to the calling booth and keep both eyes locked on the porch sill.",
                    "internal_monologue": "Velvet lobby display case for a lighter he voluntarily retired. Broadway really will bottle poison if the ticket line wraps the corner.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Bleak literary vindication mixed with dread for his play's second act.",
                    "whole_life_pressure": "Three college friends texted congratulating him on the Times buzz without noticing the article's sharp teeth.",
                    "sensory_perceptions": {
                        "sight": "Sold-out lobby crowd clutching fresh Playbills.",
                        "hearing": "Two strangers in the aisle quoting Julian's 'vestibule silence' line excitedly.",
                        "touch_and_kinesthetics": "Spiral notebook gripped tight against his coat pocket.",
                        "smell": "Lobby champagne and damp wool.",
                        "taste": "Plain club soda.",
                    },
                    "triggered_memories": ["Last night's pure five-second silence before anyone knew the word 'vestibule'."],
                    "emotions": {
                        "surface_emotion": "grim_quiet_watchfulness",
                        "hidden_underlying_emotion": "dread_that_the_magic_is_already_cracking",
                    },
                    "needs": ["Watch Preview Night 2 from row seven and see whether the actors can still share air"],
                    "intentions": "Take his seat early and track every breath on pages 64 and 65.",
                    "internal_monologue": "Strangers in the aisle are already repeating Julian's quote like scripture. Watch the porch tonight, everyone; let us see what survives.",
                    "offscreen_activity": "Takes his seat early in row seven listening to sold-out audience members quote Nadia Osei's online article excitedly before curtain.",
                },
            ],
        },
        "screenplay_beat": {"script": script37},
        "player_handoff": {
            "active_dilemma": "Nadia Osei's viral profile sold out twenty-one extra nights while fracturing your cast: Rafael is burning over his two-line erasure, Simone is routing all speech strictly through Claire, and Arthur Lindholm wants your retired brass lighter under lobby glass.",
            "prompt": "Jump forward to 9:52 PM during live Preview Night 2 as Cue Forty-Two arrives in front of five hundred buzzing seats—what happens on the porch sill?",
        },
    }

    # =========================================================================
    # BEAT 38: Fri Nov 13, 2026 - 21:52:00Z (+3 hours 22 minutes)
    # Live Preview Night 2 — Cue Forty-Two ONSTAGE FRACTURE!
    # trg_three_count_porch_silence FIRES — AND CRACKS! Rafael steps early on
    # count two; Simone invokes the pact penalty seizing glacial 5-count tempo!
    # Audience roars fooled; Martha/Lindholm beam; Claire calls it a knife fight!
    # =========================================================================
    p38 = (
        "I jump forward three hours and twenty-two minutes to 9:52 PM at Claire's rear lighting booth "
        "during Preview Night Two, the brown prop envelope still unopened in my coat pocket as five hundred "
        "people who just read Nadia Osei's profile lean forward for Act Two's porch climax. Watching Martha "
        "and Arthur Lindholm sit rapt in row four while Rafael approaches the wooden sill with stiff, coiled "
        "shoulders, I touch nothing on Claire's console and say quietly into the booth dark: "
        '"Keep your hands off the lobby case, Claire; that lighter stays sealed in your drawer. Watch Rafael\'s '
        'feet right now on page sixty-four. He is not waiting for count three tonight."'
    )
    script38 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & BOOTH - NIGHT",
        "",
        "Amber Nine cuts crisp light across the clapboard porch. Five hundred silhouettes sit electric in the dark. In the rear booth, Julian stands beside Claire without touching the dimmer desk.",
        "",
        "JULIAN",
        "Keep your hands off the lobby case, Claire; that lighter stays sealed in your drawer. Watch Rafael's feet right now on page sixty-four. He is not waiting for count three tonight.",
        "",
        "Down on the apron, Rafael delivers the porch-light line louder and faster than Thursday, cutting straight toward Simone without yielding an inch of floor.",
        "",
        "RAFAEL",
        f"""You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 100, {"activation_status": "active -> firing", "intensity_level": "pact_broken_by_rafael_early_step_triggering_icy_tempo_seizure"}, "Rafael deliberately crossed the wooden porch sill early on count two, triggering the tempo-surrender clause of the Three-Count Porch Threshold Pact", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "Count one drops across the house. Halfway through count two, Rafael deliberately steps half a foot over the wooden porch sill straight into Simone's light, breaking the Three-Count Pact clean in front of five hundred strangers.",
        "",
        "Simone does not blink or yield half an inch of wood. Claiming total tempo command under the pact's exact forfeit rule, she stretches the silence past three, past four, straight into an unbearable fifth count that freezes Rafael mid-step before her voice slices cold as surgical steel.",
        "",
        "SIMONE",
        f"""No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_simone", 50, {"artistic_flow": "transcendent_live_crowd_command -> brittle_weaponized_precision", "emotional": "impenetrable_professional_ice -> razor_combative_dominance"}, "Simone punished Rafael's early step by seizing ruthless five-count tempo control onstage")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Blackout. Sound out.",
        "",
        "Instant thunderous applause breaks before two full seconds even pass. In row four, Arthur Lindholm leans swiftly toward Martha Rosen smiling broadly as the orchestra climbs to its feet cheering the fierce clash. In row seven, Daniel snaps his spiral notebook shut with one sharp crack and stares up toward the booth.",
        "",
        "Beside Julian, Claire lowers her headset boom off her mouth, voice flat and sober over the roaring house.",
        "",
        "CLAIRE",
        f"""Listen to them roar out there, Julian. Five hundred people just paid two hundred dollars a seat to watch a knife fight and applauded because they thought it was music. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "cold_defiant_detachment -> raw_stung_isolation", "social_relational": "fractured_onstage_trust_with_simone_after_breaking_pact"}, "Rafael broke the three-count sill early and felt Simone freeze him out before 500 cheering strangers")}""",
        "Martha just texted my console phone: she and Arthur Lindholm want you alone onstage tomorrow afternoon at one-fifteen sharp before Saturday matinee. They are bringing contracts.",
    ])

    beat38 = {
        "turn_metadata": {
            "beat_id": 38,
            "scene_title": "A Knife Fight Called Music",
            "location_id": "lighting_booth",
            "in_world_timestamp": "2026-11-13T21:52:00Z",
            "in_world_day_label": "Friday, Nov 13, 2026 | 9:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 22 minutes",
            "calendar_check": "Advances monotonically +3h 22m from 18:30:00Z green room to 21:52:00Z Preview Night 2 Cue Forty-Two climax.",
            "why_cut_here": "Pays off the Three-Count Porch Threshold Pact's exact forfeit mechanic under live backstage fracture—Rafael steps early, Simone punishes him with a glacial five-count guillotine, the crowd and investors cheer blindly for weaponized cruelty while Daniel and Claire see the soul draining out of the play, and Martha summons Julian for Saturday 1:15 PM contracts.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rafael wants to force the stage to acknowledge him; Simone wants to lock down control on her own terms; Lindholm wants to harvest the profitable friction.",
                    "what_if_they_fail": "The play turns into a brilliant, loveless Broadway bloodsport that sells tickets for months while hollowing out everyone who built it.",
                    "why_now": "Live Preview Night 2 immediately tests whether the real creative flow can survive Julian's press betrayal—and proves it cannot.",
                },
                "value_charge_flip": "onstage_artistry: shared_transcendence -> applauded_hollow_combat",
                "active_opposition_and_clock": "Saturday 1:15 PM contract ambush from Martha Rosen and Arthur Lindholm; ensemble flow cracked wide open.",
                "someone_behaves_badly": "Rafael deliberately breaches the logged Three-Count Pact onstage out of wounded pride, and Simone answers with icy, merciless five-count dominance.",
            },
            "core_problem": "IS: Commercial applause cannot tell the difference between authentic collaborative flow and a cold onstage knife fight—which means Lindholm is about to reward Julian handsomely for the exact poison breaking his company. SHOULD: Real theater dies the day you trade shared breath for marketable cruelty.",
            "pressure_and_dilemma": "Julian sees clearly that he could accept Lindholm's incoming contract tomorrow, ride a cynical smash hit for six months, and lose everything authentic forever—or fight a brutally costly war to earn back a company that currently wants nothing to do with him.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Breached formality lock continues chilling Simone's emotional presence onstage.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel snaps his notebook shut seeing his registered three-count beat warped into a five-count combat pause.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Fired and explicitly breached by Rafael stepping early on count two, triggering Simone's exact tempo-forfeit clause on 'You knew I would'.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Its collapse directly fueled Rafael's onstage rebellion tonight.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": [
                        "Julian refused Lindholm's lobby display case for the brass lighter",
                        "Rafael deliberately broke the three-count sill early and Simone punished him with a five-count freeze",
                        "Martha and Arthur Lindholm summoned Julian alone onstage at 1:15 PM Saturday with contracts",
                    ],
                    "falsely_believes": [
                        "Lindholm's contracts are just standard extension offers with pushy marketing clauses",
                    ],
                    "hides": [
                        "Deep sadness watching Thursday's miracle turn cold in twenty-four hours",
                    ],
                    "must_not_know": [
                        "That Lindholm's rider explicitly demands demoting Rafael's billing and puts Halvorsen back on Tuesday standby",
                    ],
                    "nested_tom": [
                        "Claire believes Julian finally sees the real cost of his press-room cleverness",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Rafael crossed early on count two and Simone dragged the beat to five counts like a guillotine",
                        "The audience cheered anyway without realizing the scene lost its soul",
                    ],
                    "falsely_believes": [
                        "Julian may actually take Martha's contract extension tomorrow and let the show rot into slick prestige combat",
                    ],
                    "hides": [
                        "Cold heartache hearing applause hit after only two seconds instead of Thursday's stunned five-second hush",
                    ],
                    "must_not_know": [
                        "That Julian just told Claire the brass lighter stays sealed and never enters a lobby case",
                    ],
                    "nested_tom": [
                        "Daniel believes Saturday matinee will tell him whether this play is worth fighting for anymore",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "The crowd leaped up cheering faster than Thursday night, completely captivated by the razor hostility onstage",
                    ],
                    "falsely_believes": [
                        "That lethal five-count freeze was Julian's deliberate directorial adjustment after reading Nadia's profile",
                    ],
                    "hides": [
                        "Signed extension escrow sheet tucked in his coat ready for Saturday 1:15 PM",
                    ],
                    "must_not_know": [
                        "That the five-count pause was actually a live onstage breakdown between two alienated actors",
                    ],
                    "nested_tom": [
                        "Lindholm believes Julian will happily cut Rafael's billing down tomorrow in exchange for $150,000 and six months on Broadway",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He broke the sill early and Simone froze him dead onstage in front of five hundred cheering people",
                    ],
                    "falsely_believes": [
                        "Simone sided with Julian's ruthless perfectionism to put him back in his place",
                    ],
                    "hides": [
                        "Stinging regret the second blackout hit—realizing combat felt loud and empty compared to Thursday's silence",
                    ],
                    "must_not_know": [
                        "That Lindholm is preparing to demand his billing demotion tomorrow at 1:15 PM",
                    ],
                    "nested_tom": [
                        "Rafael believes nobody in this building has his back anymore",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Rafael stepped early onto her mark and she used the pact's forfeit clause to lock him motionless",
                        "The applause broke three seconds too early because the crowd felt adrenaline instead of awe",
                    ],
                    "falsely_believes": [
                        "Julian is probably beaming in the booth listening to five hundred people cheer",
                    ],
                    "hides": [
                        "Hollow exhaustion walking off into the wings realizing how lonely cold precision feels compared to Thursday night",
                    ],
                    "must_not_know": [
                        "That Julian rejected Lindholm's lobby vitrine demand and predicted Rafael's pain from the booth",
                    ],
                    "nested_tom": [
                        "Simone believes Martha and Lindholm are about to crown Julian king of 44th Street tomorrow",
                    ],
                },
            },
            "cause_and_effect": "Nadia's online profile fractured the green room in Beat 37 -> Because of that, Rafael breaks the Three-Count Pact early onstage and Simone retaliates with a five-count freeze that fools five hundred cheering patrons and delights Lindholm -> Irreversible consequence: Authentic ensemble flow fractures into hollow applauded combat just as Martha and Lindholm summon Julian for Saturday 1:15 PM contracts.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Forgets her lines or storms offstage mid-scene.",
                    "original_chosen_reaction": "Honors the literal wording of the logged pact with chilling professionalism—punishing Rafael's early step by freezing him for five glacial counts before landing the closing line like steel.",
                    "new_light_reframe": "Shows how a technically brilliant performance can earn thunderous applause while being spiritually hollowed out.",
                    "voice_fingerprint_check": "Unflinching craft turned lethal onstage.",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Celebrates the loud applause and congratulates Julian.",
                    "original_chosen_reaction": "Calls out the exact hollowness beneath the cheering ('paid two hundred dollars a seat to watch a knife fight and applauded because they thought it was music') before delivering Martha's Saturday contract summons.",
                    "new_light_reframe": "Sharpens the unspoken contrast between hollow status spectacle and real artistic connection.",
                    "voice_fingerprint_check": "Dry booth candor ('watch a knife fight and applauded because they thought it was music').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total collapse of any remaining illusion that status, applause, or myth can substitute for real connection and unforced creative flow.",
                    "whole_life_pressure": "The brown prop envelope holding the retired brass lighter sits heavy against his chest pocket.",
                    "sensory_perceptions": {
                        "sight": "Five hundred cheering patrons; Daniel snapping his notebook shut in row seven; Arthur Lindholm smiling wide in row four.",
                        "hearing": "Loud, brittle applause lacking Thursday's five-second awe; Claire's quiet verdict beside his shoulder.",
                        "touch_and_kinesthetics": "Cool painted steel of the booth ledge beneath his idle fingers.",
                        "smell": "Warm lighting dimmers and stale house velvet.",
                        "taste": "Dry dust.",
                    },
                    "triggered_memories": ["Last night's five unbroken seconds of stunned silence after the phone chime—and realizing what he threw away for one clever quote."],
                    "emotions": {
                        "surface_emotion": "grave_lucid_stillness",
                        "hidden_underlying_emotion": "unmistakable_clarity_about_what_he_must_refuse_tomorrow",
                    },
                    "needs": ["Meet Martha and Arthur Lindholm at 1:15 PM Saturday and see the exact terms they want to buy him with"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Stage manager's sharp ear hearing the exact difference between real awe and loud excitement.",
                    "whole_life_pressure": "Must reset the rain cue gain before Saturday matinee call.",
                    "sensory_perceptions": {
                        "sight": "Curtain call bows looking stiff by six inches of extra distance between Simone and Rafael.",
                        "hearing": "Roaring house ovation muffled through booth glass.",
                        "touch_and_kinesthetics": "Phone warming beside her cue script with Martha's curt text.",
                        "smell": "Warm electronics.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Hearing five full seconds of stunned silence twenty-four hours ago."],
                    "emotions": {
                        "surface_emotion": "sober_frank_precision",
                        "hidden_underlying_emotion": "quiet_respect_that_julian_refused_the_lobby_case",
                    },
                    "needs": ["Close out Friday night clean and warn Julian plainly before Saturday's contract sit-down"],
                    "intentions": "Call curtain down, clear the deck, and prep Saturday matinee.",
                    "internal_monologue": "He refused the lobby case without blinking. Good. Now let us see what he says when Arthur Lindholm waves real money onstage tomorrow at one-fifteen.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated producer focus seeing Lindholm completely sold on the show's heat.",
                    "whole_life_pressure": "Legal team must have the six-month extension rider printed cleanly by 11:00 AM Saturday.",
                    "sensory_perceptions": {
                        "sight": "Standing crowd filling every aisle.",
                        "hearing": "Arthur Lindholm whispering 'Print the rider, Martha, Tuesday freeze' into her ear.",
                        "touch_and_kinesthetics": "Crisp touch of Lindholm's gloved hand on her chair back.",
                        "smell": "Expensive cologne and velvet.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Signing her biggest six-month Broadway extension in 2016."],
                    "emotions": {
                        "surface_emotion": "electric_commercial_certainty",
                        "hidden_underlying_emotion": "mild_caution_about_demoting_rafael_billing",
                    },
                    "needs": ["Get Julian's ink on Lindholm's extension rider before Tuesday's Critics' Preview freeze"],
                    "intentions": "Send Claire the 1:15 PM Saturday summons and finalize Lindholm's contract terms overnight.",
                    "internal_monologue": "Arthur wants the 'Architect of Silence' campaign locked before Tuesday, the brass lighter in the lobby vitrine, and solo-lead billing for Simone. Steep ask—good thing a hundred-fifty-thousand-dollar bonus speaks louder than pride.",
                    "offscreen_activity": "Confirms Saturday's 1:15 PM contract meeting with Arthur Lindholm in row four and instructs her general manager to print the extension rider overnight.",
                },
            ],
        },
        "screenplay_beat": {"script": script38},
        "player_handoff": {
            "active_dilemma": "Rafael broke the Three-Count Pact early and Simone retaliated with an icy five-count freeze that fooled five hundred cheering patrons while horrifying Daniel and Claire—and Martha and Arthur Lindholm just summoned you alone onstage tomorrow at 1:15 PM with contracts.",
            "prompt": "Fast-forward fifteen hours and twenty-three minutes to Saturday at 1:15 PM under harsh work-lights on the empty St. Mark mainstage—how do you face Martha Rosen and Arthur Lindholm's contract offer?",
        },
    }

    # =========================================================================
    # BEAT 39: Sat Nov 14, 2026 - 13:15:00Z (+15 hours 23 minutes, Time Skip #4)
    # Empty St. Mark Mainstage before Saturday Matinee!
    # Martha & Arthur Lindholm offer $150K bonus + 6-month extension bound to
    # NEW TRIGGER #2: trg_lindholm_extension_rider (Myth-or-Pullback Rider)!
    # Julian refuses to trade Rafael or put the lighter under glass!
    # =========================================================================
    p39 = (
        "I fast-forward fifteen hours and twenty-three minutes to Saturday afternoon at 1:15 PM on the "
        "empty St. Mark mainstage under stark daytime fluorescents, forty-five minutes before Saturday "
        "matinee curtain. Walking down the center aisle to Claire's deserted tech table where Arthur "
        "Lindholm stands beside Martha Rosen with a sleek navy contract binder already opened flat on the "
        "console, I keep my coat buttoned and do not pick up the gold pen waiting beside the signature line: "
        '"Save the champagne pitch, Arthur. Claire told me you want my retired brass lighter under lobby '
        'glass, and Martha told me you brought contracts. Put every single condition on the table aloud right '
        'now, including whatever Peter Halvorsen told you over lunch at the St. Regis on Thursday."'
    )
    script39 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "Harsh overhead fluorescents flatten the empty wooden porch set. At row ten's tech console, Arthur Lindholm stands neatly beside Martha Rosen over an open navy leather contract folder and a heavy gold pen. Julian stops on the aisle side without touching the pen.",
        "",
        "JULIAN",
        "Save the champagne pitch, Arthur. Claire told me you want my retired brass lighter under lobby glass, and Martha told me you brought contracts. Put every single condition on the table aloud right now, including whatever Peter Halvorsen told you over lunch at the St. Regis on Thursday.",
        "",
        "Arthur Lindholm lets out a soft, amused breath, smoothing one tailored cuff with unhurried finance-floor polish.",
        "",
        "LINDHOLM",
        "Sharp ear, Julian. Peter Halvorsen is an old friend from Chicago who warned me your brilliance comes from dangerous edge. After watching your actress freeze a full house for five glacial seconds last night, I happen to agree with him.",
        "Here is my exact offer, zero fog. My syndicate has one point eight million dollars sitting in escrow for a six-month Broadway extension through May, plus a one-hundred-fifty-thousand-dollar signing bonus wired directly to you Monday morning.",
        f"""Three plain commercial terms attached before Tuesday's Critics' Preview freeze: first, you lean cleanly into Nadia Osei's Architect of Silence brand for Sunday's press cycle; second, that famous tarnished brass lighter goes into a velvet lobby vitrine tomorrow afternoon; third, we adjust key art and above-the-title billing to showcase Julian Kaczmarek and Simone alone while moving Rafael cleanly down to featured cast. {sc("N", "rule_or_effect", "trg_lindholm_extension_rider", 100, {"name": "Lindholm's Myth-or-Pullback Rider", "activation_status": "active", "condition": "Arthur Lindholm holds $1.8M in six-month extension escrow plus a $150,000 director bonus; unless Julian signs the Architect of Silence publicity rider (lobby brass-lighter display, solo-lead billing demoting Rafael, and full silence on Halvorsen/Equity) before Tuesday's Critics' Preview freeze, Lindholm pulls extension escrow and Martha reopens transfer talks with Peter Halvorsen from Chicago.", "exceptions": ["Voided if the entire ensemble signs a unified Guild/Equity solidarity stand backed by verified box office above 98 percent capacity through Sunday evening"], "hard_invariants": ["Lindholm values mythic ticket-pricing leverage strictly over artistic integrity; Halvorsen is already booked on standby to fly in if Julian declines"], "intensity_driver": "48-hour financial ultimatum colliding directly with Julian's attempt to earn back genuine ensemble parity", "cooldown_or_timer_hours": 48.0, "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"]}, "Arthur Lindholm laid down a binding 48-hour $1.8M Myth-or-Pullback extension rider ahead of Tuesday's Critics' Preview freeze", trigger_id="trg_lindholm_extension_rider", targets=["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"])}""",
        "",
        "MARTHA",
        "Sign it before matinee curtain, Julian, and you walk into Critics' Week untouchable. You are not breaking a single Equity clause, Rafael still collects full Broadway scale, and you secure six months of work for forty union crew members.",
        "Refuse before Tuesday's freeze, and Arthur pulls escrow while I call Peter Halvorsen back from Chicago to run a clean commercial transfer without you.",
        "",
        "Lindholm nudges the heavy gold pen two inches closer across the navy folder, smiling politely.",
        "",
        "LINDHOLM",
        f"""Think like a grown-up, Julian. You already gave Nadia Osei that marvelous vestibule speech yesterday morning. Why pretend now that you do not enjoy owning the room? {sc("M", "person_or_agent", "npc_lindholm", 50, {"emotional": "suave_evaluating_reserve -> confident_transactional_leverage", "social_relational": "delivered_formal_48h_escrow_ultimatum_to_julian"}, "Arthur Lindholm pressed his $150K bonus and Tuesday Halvorsen ultimatum assuming Julian's ego would accept")}""",
        f"""Forty-eight hours until Tuesday freeze. Enjoy your matinee, and try not to let sentiment cost you a career-defining run. {sc("M", "person_or_agent", "pc_julian", 50, {"knowledge_gained": "Learned Lindholm's $1.8M extension rider explicitly requires demoting Rafael's billing, exhibiting the brass lighter, and embracing the Svengali myth before Tuesday or Halvorsen returns"}, "Julian learned the exact financial and billing terms of Lindholm's 48-hour ultimatum")}""",
    ])

    beat39 = {
        "turn_metadata": {
            "beat_id": 39,
            "scene_title": "One Point Eight Million in Velvet",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-14T13:15:00Z",
            "in_world_day_label": "Saturday, Nov 14, 2026 | 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 23 minutes",
            "calendar_check": "Advances monotonically +15h 23m from Friday 21:52:00Z Preview Night 2 to Saturday 2026-11-14T13:15:00Z (45 minutes before Saturday matinee).",
            "why_cut_here": "Plants the second major complex conditional trigger (trg_lindholm_extension_rider), weaponizes Julian's own Beat 35 vestibule speech against him ('Why pretend now that you do not enjoy owning the room?'), puts Rafael's billing and Halvorsen's return squarely on a 48-hour Tuesday countdown, and sharpens the core thematic crucible between hollow ego-hedonism/money and real craft/connection.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lindholm and Martha want Julian's signature locking the 'Architect of Silence' brand and demoting Rafael; Julian wants to discover every card in their hand without selling out the ensemble.",
                    "what_if_they_fail": "If Julian signs, he locks in $150,000 and six months while destroying Simone, Rafael, and Daniel forever; if he refuses without an ensemble counterweight, Lindholm pulls $1.8M Tuesday and Martha recalls Halvorsen.",
                    "why_now": "48 hours remain before Tuesday's Critics' Preview freeze.",
                },
                "value_charge_flip": "moral_crucible: private_shame -> 1.8m_institutional_temptation",
                "active_opposition_and_clock": "48-hour Tuesday Critics' Preview freeze backed by $1.8M escrow pullback and Peter Halvorsen waiting on standby in Chicago.",
                "someone_behaves_badly": "Arthur Lindholm smoothly uses Julian's own stolen vestibule quote as proof that Julian secretly enjoys dominating rooms and should cash in by demoting Rafael.",
            },
            "core_problem": "IS: Lindholm is offering Julian a $150,000 bonus, six months on Broadway, and security for forty crew members in exchange for leaning into the exact Svengali myth that poisoned his company—and throwing Rafael under the bus. SHOULD: Authentic creative flow and adult parity cannot survive inside a velvet display case.",
            "pressure_and_dilemma": "Two genuinely costly horns: sign and betray Rafael, Simone, and everything real for $150K and six months of hollow applause; or refuse and face losing the show Tuesday to Peter Halvorsen with a cast that currently doesn't trust Julian enough to stand beside him.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Remains locked in strict formality—Julian cannot even privately brief Simone offstage without breaking her boundary again.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Protects Daniel's script from Halvorsen, yet cannot stop Lindholm from pulling extension escrow unless the company unites.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Lindholm misread Friday's broken five-count freeze as Julian's genius—fueling his desire to buy the Svengali myth.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Its violation in Beat 35 handed Lindholm the exact press ammunition he now uses to demand Rafael's demotion.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Newly planted 48-hour investor ultimatum colliding directly with Rafael's dignity, Simone's trust, and Daniel's Guild solidarity.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "He just delivered a $1.8M extension / $150K bonus ultimatum expiring at Tuesday's Critics' Preview freeze",
                        "Peter Halvorsen's office is already claiming two Sunday matinee house seats under Lindholm's investor comps",
                    ],
                    "falsely_believes": [
                        "Julian will calculate the money over the weekend and sign Monday morning",
                    ],
                    "hides": [
                        "That he already quietly offered Peter Halvorsen two row-six investor comps for Sunday's 3:00 PM matinee as a live reminder",
                    ],
                    "must_not_know": [
                        "That Julian intends to lay the entire secret rider bare in front of Simone, Rafael, Daniel, and Claire right after matinee",
                    ],
                    "nested_tom": [
                        "Lindholm believes Rafael and Simone will never find out about the billing demotion until the new poster proofs are already printed",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Lindholm's $1.8M escrow is strictly conditional on Julian signing the Myth-or-Pullback Rider by Tuesday",
                        "Forty union crew jobs hang on locking the six-month extension",
                    ],
                    "falsely_believes": [
                        "Julian will see the practical Broadway math once his bruised pride cools after matinee",
                    ],
                    "hides": [
                        "Uncomfortable twinge over demoting Rafael after his brilliant First Preview—overridden by hard financial necessity",
                    ],
                    "must_not_know": [
                        "That Lindholm already gave Peter Halvorsen two row-six investor comps for Sunday matinee without telling her",
                    ],
                    "nested_tom": [
                        "Martha believes Julian still craves a six-month Broadway coronation above everything else",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Saturday matinee half-hour call starts in fifteen minutes",
                    ],
                    "falsely_believes": [
                        "Julian is backstage meeting Martha right now to celebrate the Times bump and plan Sunday's press",
                    ],
                    "hides": [
                        "Dread walking into a matinee with Rafael barely speaking to her in the wings",
                    ],
                    "must_not_know": [
                        "Lindholm's $150K bonus offer, the demand to demote Rafael, or Halvorsen's Tuesday standby threat",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will take whatever glossy bonus Martha waves in front of him",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Saturday matinee begins in 45 minutes and Simone has not spoken to him since last night's five-count freeze",
                    ],
                    "falsely_believes": [
                        "He is already effectively sidelined from the show's marketing",
                    ],
                    "hides": [
                        "Quiet ache wishing he had never stepped across that sill early last night",
                    ],
                    "must_not_know": [
                        "Arthur Lindholm just formally demanded demoting him off above-the-title billing",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian is upstairs right now trading him away for press heat",
                    ],
                },
            },
            "cause_and_effect": "Friday's broken five-count freeze fooled the crowd and delighted Lindholm in Beat 38 -> Because of that, Arthur Lindholm and Martha corner Julian before Saturday matinee with a 48-hour $1.8M Myth-or-Pullback Rider demanding the lobby lighter display, Svengali press compliance, and Rafael's billing demotion under threat of recalling Halvorsen -> Irreversible consequence: Julian faces an impossible choice between cashing in on a hollow lie or exposing the entire rider to a company that no longer trusts him.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Twirls a mustache and threatens Julian loudly like a cartoon villain.",
                    "original_chosen_reaction": "Speaks like a serene Manhattan syndicate chairman framing exploitation as 'plain commercial terms' and gently mocking Julian with his own vestibule quote.",
                    "new_light_reframe": "Makes the temptation genuinely seductive and realistic—holding a mirror up to Julian's worst self.",
                    "voice_fingerprint_check": "Velvet finance-world elegance ('zero fog', 'one point eight million dollars sitting in escrow', 'Think like a grown-up').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gleefully celebrates hurting Rafael.",
                    "original_chosen_reaction": "Frames signing cleanly around protecting forty union crew jobs and keeping Rafael at full Broadway scale, making the compromise dangerously rational.",
                    "new_light_reframe": "Gives the Faustian bargain genuine utilitarian weight instead of cheap evil.",
                    "voice_fingerprint_check": "Pragmatic producer arithmetic ('full Broadway scale', 'forty union crew members').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing his own vestibule quote reflected back through Arthur Lindholm's velvet cynicism burns away the last shred of romantic illusion about his old persona.",
                    "whole_life_pressure": "Saturday matinee call starts in fifteen minutes; the company is sitting downstairs totally blind to Tuesday's blade.",
                    "sensory_perceptions": {
                        "sight": "Heavy gold pen resting on cream contract paper; Martha's steady, calculating gaze.",
                        "hearing": "Fluorescent tubes buzzing faintly overhead across five hundred empty seats.",
                        "touch_and_kinesthetics": "Buttoned wool coat keeping both hands clear of the tech desk.",
                        "smell": "Cold auditorium dust and Lindholm's cedar cologne.",
                        "taste": "Bitter clarity.",
                    },
                    "triggered_memories": ["How cleanly Simone laughed under the ghost light Wednesday night when he put the lighter down with empty hands."],
                    "emotions": {
                        "surface_emotion": "icy_unmoved_clarity",
                        "hidden_underlying_emotion": "fierce_resolve_to_burn_the_svengali_myth_cleanly",
                    },
                    "needs": ["Get through Saturday matinee, then put every word of Lindholm's rider on the green room table before the entire company"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Deep corporate conviction that every artist eventually takes the check.",
                    "whole_life_pressure": "Private car waiting outside on 44th Street to take him to a 2:30 PM Upper East Side lunch.",
                    "sensory_perceptions": {
                        "sight": "Julian standing wholly still without reaching for the pen.",
                        "hearing": "Distant stagehand footsteps crossing behind the curtain.",
                        "touch_and_kinesthetics": "Cool gold pen cap tapping once against leather.",
                        "smell": "Dust and clean wool.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Closing three lucrative Broadway transfers over twenty years using the exact same escrow leverage."],
                    "emotions": {
                        "surface_emotion": "polished_amused_assurance",
                        "hidden_underlying_emotion": "mild_interest_in_whether_julian_fights_back",
                    },
                    "needs": ["Leave Julian staring at the 48-hour clock and make his 2:30 PM lunch"],
                    "intentions": "Collect his folder after matinee call, leave the unsigned rider copy on Martha's desk, and let Halvorsen's Sunday comps do the rest.",
                    "internal_monologue": "He did not touch the pen, which means pride is still talking. Give him twenty-four hours and a glimpse of Peter sitting in row six tomorrow afternoon; he will sign Monday morning.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Tension between real admiration for Julian's craft and hard survival math over $1.8 million.",
                    "whole_life_pressure": "Must confirm Sunday matinee house comps with the box office before 2:00 PM curtain.",
                    "sensory_perceptions": {
                        "sight": "Julian's flat eyes resting on Lindholm's gold pen without a flicker of greed.",
                        "hearing": "Claire's assistant calling fifteen minutes over the backstage intercom.",
                        "touch_and_kinesthetics": "Stiff leather spine of the contract binder cool under her fingers.",
                        "smell": "Dry paper and winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Watching Julian refuse to blink during Wednesday's Equity inspection."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_resolve",
                        "hidden_underlying_emotion": "quiet_suspicion_that_julian_is_about_to_blow_up_arthur_plan",
                    },
                    "needs": ["Keep Lindholm calm while giving Julian room to weigh Tuesday's deadline"],
                    "intentions": "Walk Lindholm out to his car and check box-office comps before matinee curtain.",
                    "internal_monologue": "He did not blink at a hundred and fifty thousand dollars. Oh hell—Julian Kaczmarek is not going to sign quietly, is he?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Journalistic unease reviewing her own tape from Friday morning—noticing how fast Simone froze and how abruptly Rafael spoke up.",
                    "whole_life_pressure": "Sunday Arts editor wants a brief 400-word follow-up sidebar on the St. Mark ticket frenzy.",
                    "sensory_perceptions": {
                        "sight": "Waveform of Julian's two sharp knuckle-taps visible right before his vestibule quote on her laptop audio screen.",
                        "hearing": "The two crisp wood taps replaying clearly through her headphones.",
                        "touch_and_kinesthetics": "Fingertips paused above her email draft window.",
                        "smell": "Roast coffee in her Brooklyn kitchen.",
                        "taste": "Oat milk latte.",
                    },
                    "triggered_memories": ["Simone's dead-cold voice saying 'loves the sound of his own architecture'."],
                    "emotions": {
                        "surface_emotion": "sharp_investigative_curiosity",
                        "hidden_underlying_emotion": "suspicion_that_she_missed_the_deeper_story_behind_the_freeze",
                    },
                    "needs": ["Request a brief Sunday on-the-record follow-up with the company before closing her print edition"],
                    "intentions": "Send Claire and Julian's press contact a Sunday follow-up request at 4:30 PM.",
                    "internal_monologue": "Listen to those two knuckle-taps on the tape right before Simone turned to ice. Everybody on 44th Street thinks I wrote a love letter to a genius. Let us see what they say on the record Sunday.",
                    "offscreen_activity": "Replays her Friday lounge recording in Brooklyn, notices Julian's knuckle-taps clearly on the waveform, and prepares a formal Sunday follow-up interview request.",
                },
            ],
        },
        "screenplay_beat": {"script": script39},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm and Martha Rosen just dropped a 48-hour $1.8M Myth-or-Pullback Rider demanding you promote the Svengali myth, display the brass lighter in the lobby, and demote Rafael's billing before Tuesday—or Lindholm pulls escrow and Peter Halvorsen returns.",
            "prompt": "Jump forward three hours and fifty-five minutes to 5:10 PM in the backstage green room immediately after a tense Saturday matinee—Simone, Rafael, Daniel, and Claire are packing up. How do you put everything on the table?",
        },
    }

    # =========================================================================
    # BEAT 40: Sat Nov 14, 2026 - 17:10:00Z (+3 hours 55 minutes)
    # St. Mark Green Room after Saturday Matinee — ACT II CRUCIBLE & CLIFFHANGER!
    # Julian lays bare Lindholm's rider & owns his Times betrayal with zero tricks;
    # Simone refuses cheap forgiveness (keeps formality locked!); Claire brings
    # Nadia Osei's Sunday follow-up email + Halvorsen's Sunday row-six comps!
    # =========================================================================
    p40 = (
        "I jump forward three hours and fifty-five minutes to Saturday at 5:10 PM in the quiet backstage "
        "green room right after a tight, joyless matinee. Stepping cleanly inside while Simone, Rafael, "
        "and Daniel pack their coats and Claire hangs her headset on the hook, I set the sealed brown prop "
        "envelope containing the tarnished brass lighter flat onto the wooden table beside the unsigned "
        "copy of Lindholm's rider without trying to soften a single edge or look for sympathy: "
        '"Sixty seconds, zero metaphors, zero excuses. I stole something private from Simone in that lounge '
        'yesterday for my own vanity and left Rafael erased in the Times. Four hours ago Arthur Lindholm '
        'offered me a hundred-fifty-thousand-dollar bonus with a Tuesday deadline: display that lighter '
        'under lobby glass, play the Architect of Silence, and demote Rafael off above-the-title billing, '
        'or Lindholm pulls one point eight million and Martha recalls Peter Halvorsen. I am not signing it. '
        'If you want me gone Tuesday, say the word. If you want to break Lindholm\'s rider together on your '
        'terms, tell me what proof you need in the next forty-eight hours."'
    )
    script40 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - LATE AFTERNOON",
        "",
        "Gray dusk filters through the wired transom. Simone zips her tote by the mirror; Rafael slings his backpack; Daniel caps his red pen. Julian sets the sealed brown prop envelope beside a folded navy rider sheet squarely on the table.",
        "",
        "JULIAN",
        "Sixty seconds, zero metaphors, zero excuses. I stole something private from Simone in that lounge yesterday for my own vanity and left Rafael erased in the Times. Four hours ago Arthur Lindholm offered me a hundred-fifty-thousand-dollar bonus with a Tuesday deadline: display that lighter under lobby glass, play the Architect of Silence, and demote Rafael off above-the-title billing, or Lindholm pulls one point eight million and Martha recalls Peter Halvorsen. I am not signing it. If you want me gone Tuesday, say the word. If you want to break Lindholm's rider together on your terms, tell me what proof you need in the next forty-eight hours.",
        "",
        "Rafael stops cold beside the door, backpack strap slipping an inch down his coat sleeve as his gaze drops onto the navy contract sheet.",
        "",
        "RAFAEL",
        f"""Demote me off above-the-title billing. While offering you a hundred and fifty grand to put a lighter in a glass case. {sc("M", "person_or_agent", "npc_rafael", 50, {"knowledge_gained": "Learned Arthur Lindholm offered Julian $150K to demote Rafael's billing and display the brass lighter, and Julian refused and exposed the rider openly", "emotional": "raw_stung_isolation -> grim_startled_resolve"}, "Rafael learned Julian exposed Lindholm's secret billing-demotion bribe openly to the whole company")}""",
        "Do not expect a hug, Julian. You still burned us yesterday. You want proof? Put my equal billing in writing before Tuesday and burn that velvet lobby case in daylight.",
        "",
        "Daniel steps slowly over to the table, lifting the corner of the navy rider with two dry fingers.",
        "",
        "DANIEL",
        "Look at paragraph seven: Lindholm's escrow clause voids automatically if the entire company signs a unified Guild and Equity stand while box office holds above ninety-eight percent through Sunday.",
        f"""Which means you cannot fix this with a clever monologue, Julian. You only survive Tuesday if every person in this room chooses freely to stand beside you again. {sc("M", "person_or_agent", "npc_daniel", 50, {"knowledge_gained": "Discovered the exact escape clause in Lindholm's rider requiring unified Guild/Equity company solidarity backed by 98%+ Sunday box office", "emotional": "stern_conditional_watchfulness -> sharp_unsentimental_scrutiny"}, "Daniel read Lindholm's rider escape clause and framed Tuesday as an earned test of Julian's real change")}""",
        "",
        "Simone stands completely still beside the mirror, looking straight at Julian for the first time since Friday morning. Her voice stays quiet, clear, and wholly unyielding.",
        "",
        "SIMONE",
        f"""You do not buy back Grove Street with one honest speech, Julian. My offstage boundary stays locked through opening night, zero exceptions. {sc("M", "person_or_agent", "npc_simone", 50, {"knowledge_gained": "Learned Julian refused a $150K bonus to protect Rafael's billing and exposed Lindholm's Tuesday Halvorsen ultimatum honestly", "emotional": "razor_combative_dominance -> guarded_unforgiving_clarity"}, "Simone refused cheap personal forgiveness while registering Julian's refusal of Lindholm's bribe")}""",
        "I am not giving Peter Halvorsen this porch either. Forty-eight hours, zero tricks. Show us who you are when your own neck is on the block.",
        "",
        "Footsteps hurry down the brick hall. Claire steps cleanly through the doorway holding a printed box-office sheet and her glowing phone.",
        "",
        "CLAIRE",
        f"""Then your forty-eight-hour test just moved up to tomorrow afternoon. {sc("M", "person_or_agent", "npc_claire", 50, {"knowledge_gained": "Received Nadia Osei's Sunday follow-up request and discovered Peter Halvorsen's office claimed two row-six Sunday matinee comps under Lindholm's allocation", "emotional": "sober_frank_precision -> crisp_battle_readiness"}, "Claire delivered two escalating Sunday shocks from Nadia Osei and the box office")}""",
        "Nadia Osei just emailed asking for a Sunday follow-up on the record after replaying Friday's lounge tape. And box office just flagged two house comps claimed five minutes ago in row six for tomorrow's three o'clock matinee under Arthur Lindholm's investor allocation. Name on the envelope: Peter Halvorsen.",
    ])

    beat40 = {
        "turn_metadata": {
            "beat_id": 40,
            "scene_title": "Row Six Under Lindholm's Name",
            "location_id": "green_room",
            "in_world_timestamp": "2026-11-14T17:10:00Z",
            "in_world_day_label": "Saturday, Nov 14, 2026 | 5:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h 55m from Saturday 13:15:00Z mainstage rider ambush across Saturday matinee to 17:10:00Z green room.",
            "why_cut_here": "Delivers an earned, unvarnished Act II crucible—Julian rejects Lindholm's $150K bribe and exposes everything openly, Simone refuses cheap instant forgiveness (keeping trg_offstage_parity_vow locked!), Daniel spots the unified-solidarity escape clause in Lindholm's rider, and Claire drops the explosive Act II cliffhanger (Nadia Osei replaying Friday's knuckle-tap tape + Peter Halvorsen sitting in row six Sunday under Lindholm's investor comps).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to expose Lindholm's bribe cleanly and let the company decide his fate freely; Simone wants hard-won action over rhetoric; Rafael wants equal billing protected; Lindholm and Halvorsen want to break Julian's nerve by Sunday matinee.",
                    "what_if_they_fail": "If the ensemble cannot rebuild genuine unforced solidarity by Tuesday, Lindholm pulls $1.8M and Peter Halvorsen steps directly out of row six onto St. Mark's porch.",
                    "why_now": "48 hours remain before Tuesday's Critics' Preview freeze, and both Nadia Osei and Peter Halvorsen converge on Sunday's 3:00 PM matinee.",
                },
                "value_charge_flip": "company_alignment: fractured_hostility -> unforgiving_yet_mobilized_crucible",
                "active_opposition_and_clock": "48-hour Tuesday freeze on trg_lindholm_extension_rider; Nadia Osei's Sunday follow-up request; Peter Halvorsen claiming two row-six investor comps for Sunday's 3:00 PM matinee.",
                "someone_behaves_badly": "Simone refuses to grant Julian a single inch of personal warmth despite his refusal of $150,000, reminding him coldly that Grove Street cannot be bought back with one speech.",
            },
            "core_problem": "IS: Julian has finally dropped every manipulative shield and turned down $150,000 to protect his cast, yet real trust cannot be flipped back on like a switch—and tomorrow both Nadia Osei's tape replay and Peter Halvorsen's row-six return arrive simultaneously. SHOULD: Earning back free people's trust must cost everything and prove itself under public fire.",
            "pressure_and_dilemma": "To trigger paragraph seven's solidarity escape clause in Lindholm's rider, Julian must earn back the genuine, uncoerced alignment of Simone, Rafael, and Daniel while facing Nadia Osei's knuckle-tap follow-up and Peter Halvorsen watching live from row six.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone explicitly affirms the offstage formality lock holds through opening night—zero cheap reconciliation.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Now directly linked by Daniel to Lindholm's paragraph-seven unified Guild/Equity solidarity escape clause.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Must heal from Friday's knife fight before Sunday 3:00 PM matinee under Halvorsen's live row-six gaze.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei's Sunday follow-up offers Julian a brutal public arena to retract his Svengali framing at personal ego cost.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Fully exposed to the company; Daniel identifies the exact 98% box-office + unified Guild/Equity solidarity escape clause.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian refused a $150,000 bonus and six-month guarantee rather than demote Rafael or display the brass lighter",
                        "Nadia Osei replayed Friday's lounge tape and wants a Sunday follow-up",
                        "Peter Halvorsen claimed two row-six investor comps for Sunday's 3:00 PM matinee under Lindholm's name",
                    ],
                    "falsely_believes": [
                        "Nadia Osei is probably only chasing another sensational quote to sell Sunday papers",
                    ],
                    "hides": [
                        "Tiny, fiercely guarded flicker of recognition that Julian put Rafael's billing ahead of $150,000—still refusing to let her heart drop its guard",
                    ],
                    "must_not_know": [
                        "That Nadia Osei specifically heard Julian's two crisp knuckle-taps on the audio waveform",
                    ],
                    "nested_tom": [
                        "Simone believes tomorrow's Sunday follow-up with Nadia will prove once and for all whether Julian can swallow his pride publicly",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Arthur Lindholm tried to pay Julian $150,000 to demote him off above-the-title billing, and Julian exposed the rider outright",
                        "Peter Halvorsen is flying right back into row six tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "Martha Rosen personally signed off on Halvorsen's Sunday matinee comps",
                    ],
                    "hides": [
                        "Quiet shame over breaking the porch sill early last night giving way to fierce readiness to fight Lindholm",
                    ],
                    "must_not_know": [
                        "That Lindholm gave Halvorsen those row-six seats without even warning Martha",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone is still keeping Julian on a short rope, which makes him trust the room slightly more",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Paragraph seven of Lindholm's rider voids the Myth-or-Pullback conditions if the entire company signs a unified Guild/Equity stand with Sunday box office above 98%",
                        "Nadia Osei wants a Sunday follow-up and Halvorsen will sit in row six tomorrow at 3:00 PM",
                    ],
                    "falsely_believes": [
                        "Julian has a realistic shot at clearing Tuesday if he retracts the Svengali myth publicly and restores ensemble trust",
                    ],
                    "hides": [
                        "Grudging respect that Julian laid Lindholm's $150K bribe face-up without spinning a single angle",
                    ],
                    "must_not_know": [
                        "What Julian will actually confess if he sits back down with Nadia Osei Sunday",
                    ],
                    "nested_tom": [
                        "Daniel believes Peter Halvorsen sitting in row six tomorrow is meant to spook Rafael and Simone into another onstage crack",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Box office is currently tracking at 100% capacity for Saturday night and Sunday matinee",
                        "Nadia Osei wants a Sunday on-the-record follow-up after replaying Friday's tape",
                        "Peter Halvorsen claimed two row-six seats under Arthur Lindholm's comps for Sunday at 3:00 PM",
                    ],
                    "falsely_believes": [
                        "Martha knows Halvorsen is coming back tomorrow",
                    ],
                    "hides": [
                        "Sharp protective loyalty seeing Julian lay the brown lighter envelope and the rider openly on the table",
                    ],
                    "must_not_know": [
                        "Whether Martha will side with Lindholm or turn on him when she discovers Halvorsen's Sunday seats",
                    ],
                    "nested_tom": [
                        "Claire believes Sunday afternoon is going to decide the entire Broadway future of St. Mark",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Saturday matinee played to a full house with thunderous applause",
                        "Julian has 48 hours to weigh Lindholm's extension rider",
                    ],
                    "falsely_believes": [
                        "Julian is sitting alone in his office weighing the $150,000 bonus right now",
                    ],
                    "hides": [
                        "Uneasy awareness that Arthur Lindholm is steering far harder than usual",
                    ],
                    "must_not_know": [
                        "That Julian already exposed Lindholm's secret rider to the entire cast OR that Lindholm handed Halvorsen two row-six seats for Sunday without telling her",
                    ],
                    "nested_tom": [
                        "Martha believes Sunday will be a smooth sold-out march toward Monday's signature",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Arthur Lindholm reserved two row-six investor comps in his name for Sunday's 3:00 PM matinee and told him Friday night's five-count freeze proved the cast is tightening like wire",
                    ],
                    "falsely_believes": [
                        "Seeing him walk down the St. Mark center aisle Sunday afternoon will push Julian back into defensive panic or force him to sign Lindholm's rider",
                    ],
                    "hides": [
                        "Genuine curiosity over whether Julian Kaczmarek actually found a way to survive his own brilliance",
                    ],
                    "must_not_know": [
                        "That Julian already refused Lindholm's $150K bribe and exposed paragraph seven's solidarity clause to Daniel, Rafael, and Simone",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian's cast is fractured beyond repair after Nadia Osei's Friday profile",
                    ],
                },
            },
            "cause_and_effect": "Arthur Lindholm delivered the 48-hour $1.8M Myth-or-Pullback Rider in Beat 39 -> Because of that, Julian drops every manipulative defense and lays both the brass lighter envelope and the unsigned rider openly before Simone, Rafael, Daniel, and Claire -> Irreversible consequence: Simone refuses cheap forgiveness while demanding real proof, Daniel uncovers paragraph seven's unified-solidarity escape clause, and Claire reveals both Nadia Osei's Sunday tape-replay follow-up and Peter Halvorsen's row-six return for Sunday's 3:00 PM matinee.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Softens immediately and forgives Julian because he turned down $150,000.",
                    "original_chosen_reaction": "Holds her offstage formality lock dead firm ('You do not buy back Grove Street with one honest speech'), refusing to let one grand gesture erase Friday's breach while challenging him to prove himself with his own neck on the block.",
                    "new_light_reframe": "Protects the emotional cost of Act II so Act III has to earn every inch of redemption honestly.",
                    "voice_fingerprint_check": "Unsparing adult clarity ('You do not buy back Grove Street with one honest speech', 'Show us who you are when your own neck is on the block').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Rips up the contract dramatically.",
                    "original_chosen_reaction": "Reads paragraph seven like a sharp contract lawyer, finds the exact 98% box-office + unified Guild/Equity solidarity escape hatch, and hands the moral test cleanly back to Julian.",
                    "new_light_reframe": "Turns Act III into a thrilling institutional AND emotional puzzle where Julian can only win if free people choose him freely.",
                    "voice_fingerprint_check": "Precise textual lawyerly rhythm ('Look at paragraph seven', 'chooses freely to stand beside you again').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Strangely steady peace beneath the pressure—for the first time in his career, standing completely exposed without a single hidden move feels cleaner than any trap he ever built.",
                    "whole_life_pressure": "Saturday evening show opens in two hours and fifty minutes; Sunday's twin storm arrives in less than twenty-two hours.",
                    "sensory_perceptions": {
                        "sight": "Simone meeting his eyes directly for the first time since Friday morning; brown lighter envelope resting beside Lindholm's navy contract.",
                        "hearing": "Claire reading Peter Halvorsen's name aloud off the box-office comp sheet.",
                        "touch_and_kinesthetics": "Empty hands resting lightly at his sides in the cool green room air.",
                        "smell": "Cold dusk draft through the transom and faint stage greasepaint.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Simone's words Wednesday night under the ghost light: 'Are you ready to walk into that light without a single trick left up your sleeve?'"],
                    "emotions": {
                        "surface_emotion": "unflinching_stripped_resolve",
                        "hidden_underlying_emotion": "fierce_clarity_facing_act_three_crucible",
                    },
                    "needs": ["Decide how to meet Nadia Osei's Sunday follow-up, protect Rafael's billing in writing, and unite the company before Peter Halvorsen takes row six at 3:00 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Self-protective boundary holding firm against a flicker of fierce respect for Julian turning down $150,000 without theatrics.",
                    "whole_life_pressure": "Saturday night half-hour arrives in just over two hours; needs real food before then.",
                    "sensory_perceptions": {
                        "sight": "Unsigned navy rider sitting open beside the sealed brown envelope; Rafael's shoulders unknotting half an inch.",
                        "hearing": "Peter Halvorsen's name landing hard in the quiet room.",
                        "touch_and_kinesthetics": "Canvas tote handle warm beneath her fingers.",
                        "smell": "Dusk air and clean cotton.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Walking out of the mezzanine corridor Friday swearing she would watch actions, never speeches."],
                    "emotions": {
                        "surface_emotion": "unyielding_clear_eyed_guard",
                        "hidden_underlying_emotion": "fierce_determination_not_to_surrender_the_porch_to_halvorsen",
                    },
                    "needs": ["Hold her personal boundary firm while watching whether Julian dismantles the Svengali myth publicly tomorrow"],
                    "intentions": "Get dinner between shows, speak honestly to Rafael before evening curtain, and watch what Julian does with Nadia Osei Sunday.",
                    "internal_monologue": "He turned down a hundred and fifty thousand dollars and put the lighter envelope on the table in front of Rafael. Fine. That buys you forty-eight hours of my attention, Julian, not Grove Street.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief at knowing Julian refused to sell his billing competing with lingering caution.",
                    "whole_life_pressure": "Needs to eat before the 8:00 PM Saturday evening performance and make peace with Simone on the porch sill.",
                    "sensory_perceptions": {
                        "sight": "His own name listed under 'featured cast demotion' on Lindholm's open page.",
                        "hearing": "Claire naming Peter Halvorsen in row six tomorrow afternoon.",
                        "touch_and_kinesthetics": "Heavy backpack strap settling back onto his shoulder.",
                        "smell": "Old carpet and cool hallway breeze.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing toe-to-toe with Simone Thursday night while five hundred strangers forgot to breathe."],
                    "emotions": {
                        "surface_emotion": "blunt_wary_grit",
                        "hidden_underlying_emotion": "renewed_hunger_to_reclaim_thursday_porch_flow",
                    },
                    "needs": ["See equal billing protected in ink and repair his onstage breath with Simone before Halvorsen sits in row six tomorrow"],
                    "intentions": "Catch Simone in the alley between shows to own his early step on Friday night, and hold Julian strictly to written billing parity.",
                    "internal_monologue": "Lindholm offered him a hundred and fifty grand to erase me and Julian threw it on the table in front of everybody. Still does not erase Friday morning—but I am sure as hell not letting Peter Halvorsen watch us bleed in row six tomorrow.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Strategist playwright mind snapping instantly onto paragraph seven's solidarity escape clause.",
                    "whole_life_pressure": "Dramatists Guild counsel keeps weekend emergency voicemail open for Broadway contract disputes.",
                    "sensory_perceptions": {
                        "sight": "Paragraph seven's crisp black print under the green room bulb; Claire's box-office comp sheet.",
                        "hearing": "The quiet click of reality settling back across all four artists.",
                        "touch_and_kinesthetics": "Smooth paper edge of Lindholm's rider between two fingers.",
                        "smell": "Dusty plaster and ink.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Monday night in the 44th Street diner when Julian helped him build the Comma Firewall out of Article Eight."],
                    "emotions": {
                        "surface_emotion": "dry_formidable_focus",
                        "hidden_underlying_emotion": "quiet_respect_that_julian_refused_to_bluff_or_beg",
                    },
                    "needs": ["Draft a unified Guild/Equity solidarity letter ready to sign if Julian earns it tomorrow"],
                    "intentions": "Photograph paragraph seven on his phone and watch how Julian handles Nadia Osei's tape replay Sunday.",
                    "internal_monologue": "Ninety-eight percent box office plus a unified company stand voids Arthur Lindholm's whole rider clean. And Nadia Osei wants a Sunday follow-up. Put your own ego on the altar tomorrow, Kaczmarek, and watch what happens.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp operational readiness bracing for a high-stakes Sunday showdown.",
                    "whole_life_pressure": "Saturday 8:00 PM house opens in two hours and twenty minutes.",
                    "sensory_perceptions": {
                        "sight": "Four tense, fiercely intelligent faces turning toward her comp sheet simultaneously.",
                        "hearing": "Silence holding taut across the green room.",
                        "touch_and_kinesthetics": "Warm phone vibrating gently in her palm.",
                        "smell": "Cool corridor stone and gaffer tape.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Watching Greg Okafor clear St. Mark clean on Wednesday after Halvorsen scraped his chair."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_readiness",
                        "hidden_underlying_emotion": "quiet_hope_this_company_finds_its_way_back_together",
                    },
                    "needs": ["Keep Saturday night smooth and prep Sunday's call sheet cleanly for both Nadia Osei and Halvorsen's row-six return"],
                    "intentions": "Keep the brown lighter envelope locked safely in stage management custody until Tuesday settles.",
                    "internal_monologue": "Nadia Osei replaying Friday's tape and Peter Halvorsen sitting in row six under Arthur Lindholm's name. Act Three starts tomorrow at noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Commercial vigilance totally blind to Lindholm's secret Sunday comp move.",
                    "whole_life_pressure": "Reviewing Saturday evening's 100% sold-out gross projection from her 45th Street office.",
                    "sensory_perceptions": {
                        "sight": "Bright gross ledger glowing across her desktop monitor.",
                        "hearing": "Soft hum of office air vents.",
                        "touch_and_kinesthetics": "Cool porcelain espresso saucer beneath her wrist.",
                        "smell": "Fresh espresso and wool.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Arthur Lindholm casually saying he handled his own Sunday house comps directly with box office."],
                    "emotions": {
                        "surface_emotion": "confident_weekend_control",
                        "hidden_underlying_emotion": "nagging_instinct_that_julian_was_too_quiet_at_one_fifteen",
                    },
                    "needs": ["Get Julian's signed rider back by Monday morning before Critics' Preview freeze"],
                    "intentions": "Stop by the St. Mark lobby briefly before Saturday's 8:00 PM show to gauge Julian's mood.",
                    "internal_monologue": "One hundred percent capacity tonight and tomorrow. Once Julian sleeps on a hundred and fifty thousand dollars, reason always wins.",
                    "offscreen_activity": "Reviews 100% weekend gross projections in her 45th Street office, unaware Julian just exposed Lindholm's rider to the cast or that Lindholm comped Peter Halvorsen into row six for Sunday matinee.",
                },
            ],
        },
        "screenplay_beat": {"script": script40},
        "player_handoff": {
            "active_dilemma": "You rejected Lindholm's $150K bribe and exposed his Tuesday Myth-or-Pullback Rider openly; Simone keeps her offstage boundary locked while demanding real proof, Daniel found paragraph seven's unified-solidarity escape hatch, Nadia Osei wants a Sunday follow-up after replaying Friday's tape, and Peter Halvorsen just claimed two row-six investor comps for Sunday's 3:00 PM matinee.",
            "prompt": "Entering Act III with 48 hours until Tuesday's Critics' Preview freeze, how do you meet Nadia Osei's Sunday follow-up and Peter Halvorsen's return to row six?",
        },
    }

    return [
        (p37, beat37),
        (p38, beat38),
        (p39, beat39),
        (p40, beat40),
    ]


def build_chunk_04_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return all 12 sequential (player_input, beat_json) pairs for Chunk 4 (Beats 29-40)."""
    return build_chunk_04_part_a() + build_chunk_04_part_b() + build_chunk_04_part_c()


def main() -> None:
    engine = ensure_chunk_03_checkpoint()
    beats = build_chunk_04_beats()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 4, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(f"Building Chunk 4 (Beats 29-40) for {engine.title} from checkpoint beat_count={engine.beat_count}...")
    for offset, (player_input, beat_json) in enumerate(beats, start=29):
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

    assert engine.beat_count == 40, f"Expected 40 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Before Thursday's First Preview, Claire seals Julian's retired brass lighter while Julian and "
        "Simone lock Martha into the Four-Chair Press Compact (trg_ensemble_press_parity). At 8:00 PM "
        "curtain, trg_martha_probation_leash expires cleanly even as Claire reveals Peter Halvorsen "
        "delayed his Chicago flight to brief lead investor Arthur Lindholm and tip NYT writer Nadia Osei. "
        "Simone and Rafael hold live Cue Forty-Two through a row-four phone chime, sparking a standing "
        "ovation and an unmasked night off 44th Street. Friday at Nadia's four-chair table, Julian's "
        "strategist reflex recycles Simone's private Boston vestibule truth with a knuckle-tap cue, "
        "shattering trg_offstage_parity_vow into strict formality, fueling Nadia's viral Architect of "
        "Silence profile, and cracking Friday's porch silence. Saturday, Lindholm drops a 48-hour $1.8M "
        "Myth-or-Pullback Rider (trg_lindholm_extension_rider) demoting Rafael; Julian refuses and exposes "
        "it openly as Nadia seeks a Sunday follow-up and Halvorsen claims row-six comps."
    )
    engine.arc_summaries.append({
        "chunk_index": 4,
        "beat_range": "29-40",
        "time_span": "2026-11-12T18:45:00Z -> 2026-11-14T17:10:00Z (46h 25m across 4 strategic time-skips)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=5,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_05_handoff.md",
    )

    chunk4_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_04_beats": len(beats),
        "chunk_04_errors": total_errors,
        "chunk_04_warnings": total_warnings,
        "chunk_04_visible_words": chunk4_words,
        "chunk_04_avg_dialogue_ratio": round(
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
        "chunk_04_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 04 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
