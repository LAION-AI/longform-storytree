#!/usr/bin/env python3
"""Build Chunk 2 (Beats 9-16) for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 1 checkpoint (beat_count == 8,
running build_chunk_01.py first if needed), validates every beat with
validate_beat() (asserting 0 errors, 0 warnings, 350-500 visible words, and
~80% dialogue discipline), folds all inline W/M/N state changes and conditional
triggers, and exports:
  - world_state.json (16 cumulative beats)
  - beats.jsonl (16 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 16 beats)
  - benchmark_qa.jsonl
  - chunk_03_handoff.md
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
CHUNK1_SCRIPT = OUT_DIR / "build_chunk_01.py"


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


def ensure_chunk_01_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-8 Chunk 1 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 8:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 1 checkpoint (Beats 1-8) first...")
        subprocess.run([sys.executable, str(CHUNK1_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 8, f"Expected Chunk 1 checkpoint at beat_count==8, got {engine.beat_count}"
    return engine


def build_chunk_02_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 8 sequential (player_input, beat_json) pairs for Chunk 2 (Beats 9-16)."""

    # =========================================================================
    # BEAT 9: Fri Nov 6, 2026 - 10:12:15 UTC (+75 seconds)
    # Pays off Simone's reciprocal lighter click + Martha & Greg arriving!
    # =========================================================================
    p9 = (
        "With seventy-five seconds left before the freight doors open, I do not touch the lighter in my coat "
        "and do not lower my voice to hide from Daniel. Looking straight at Simone across the yellow script, I say: "
        '"Monday afternoon Martha Rosen gave me seventy-two hours to make Act Two bleed, or Peter Halvorsen '
        'replaces me before Monday tech. You do not owe me a rescue, Simone; just give Martha the honest version '
        'of those yellow pages when she sits down."'
    )
    script9 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Julian leaves both hands flat on the yellow script pages, coat pocket untouched, facing Simone across the director's table.",
        "",
        "JULIAN",
        f'Monday afternoon Martha Rosen gave me seventy-two hours to make Act Two bleed, or Peter Halvorsen replaces me before Monday tech. You do not owe me a rescue, Simone; just give Martha the honest version of those yellow pages when she sits down. {sc("M", "person_or_agent", "npc_simone", 50, {"knowledge_gained": "Learned Martha Rosen gave Julian a 72-hour firing ultimatum naming Peter Halvorsen as replacement", "emotional": "unguarded_equal_resolve -> sharp_unsentimental_clarity"}, "Julian answered her reciprocal lighter cue with the unvarnished truth")}',
        "",
        "Simone holds still for two full seconds. The dry half-smile leaves her mouth entirely.",
        "",
        "SIMONE",
        "Peter Halvorsen. God help us all. He directs grief like a perfume commercial.",
        "So Wednesday night was not just your usual brass-knuckle vanity, Julian. You were staring down the trapdoor the whole time.",
        "Thank you for not dressing it up. And stop looking relieved; I am still furious you waited until the elevator bell to say it.",
        "",
        "Behind her, Daniel lets his folded umbrella bump against a chair leg.",
        "",
        "DANIEL",
        f'Wait a minute. Martha threatened to bring Halvorsen onto my premiere Monday morning without telling the playwright? {sc("M", "person_or_agent", "npc_daniel", 50, {"knowledge_gained": "Learned Martha secretly threatened to replace Julian with Peter Halvorsen before Monday tech", "emotional": "shaken_grudging_unease -> blindsided_wary_anger"}, "Overheard Julian reveal Martha Rosen 72-hour ultimatum aloud")}',
        "Halvorsen cut forty percent of my last workshop at Playwrights Horizons to fit a subway ad quote.",
        "",
        "RAFAEL",
        f'Great. Nobody told the actors either, naturally. {sc("M", "person_or_agent", "npc_rafael", 25, {"knowledge_gained": "Learned Martha threatened to bring in Peter Halvorsen to replace Julian"}, "Overheard Julian reveal the Monday ultimatum")}',
        "Look, Simone, if Halvorsen walks in Monday, he puts me back on the upstage couch holding a teacup. Let us burn the floor down right now.",
        "",
        "Heavy steel freight doors rattle back down the hall. Two sets of brisk heels cross the concrete vestibule.",
        "",
        "CLAIRE",
        "Morning, everybody. Work-lights are at full, Equity log is on the desk, and we are ready on page fifty-eight.",
        "",
        "Claire pushes open the loft door ahead of MARTHA ROSEN (51, charcoal overcoat, alligator folio) and GREG OKAFOR (44, tailored tweed jacket, yellow union clipboard).",
        "",
        "MARTHA",
        f'Save the hospitality, Claire. Ten-thirteen, Julian, and nobody is on spike tape yet. {sc("W", "person_or_agent", "npc_martha", 50, {"location": "rehearsal_stage", "age": 51, "role": "lead_producer", "emotional": "clipped_financial_command"}, "Martha Rosen entered the rehearsal loft early with Equity deputy Greg Okafor")}',
        "Before we run a single line of Act Two, Greg has ten minutes of union business nobody in this room gets to dodge.",
        "",
        "GREG",
        f'Good morning, company. Greg Okafor, Actors Equity deputy. {sc("W", "person_or_agent", "npc_greg", 50, {"location": "rehearsal_stage", "age": 44, "role": "equity_deputy", "emotional": "calm_procedural_gravitas"}, "Greg Okafor entered to conduct the formal union audit")}',
        f'Let us keep this orderly and on the record. Julian, Daniel, please take two chairs near the table; Simone and Rafael, you are free to stay or step into the green room while we review Wednesday night and Tuesday audio. {sc("N", "rule_or_effect", "trg_lighter_candor", 25, {"activation_status": "active", "intensity_level": "blocked_by_equity_rep_presence"}, "Greg Okafor physical presence activates the explicit union-rep exception blocking trg_lighter_candor", trigger_id="trg_lighter_candor", targets=["npc_simone"])}',
        "",
        "Daniel freezes half a step from row four, eyes snapping from Greg's clipboard up to Claire's expressionless face.",
        "",
        "SIMONE",
        "I am staying right here, Greg. If my name is sitting in your folder, I want to hear who put it there.",
    ])

    beat9 = {
        "turn_metadata": {
            "beat_id": 9,
            "scene_title": "Seventy-Five Seconds Before Brass Doors",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T10:12:15Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "75 seconds",
            "calendar_check": "Advances monotonically +75s from 2026-11-06T10:11:00Z (Friday morning) to 10:12:15Z; Martha Rosen and Greg Okafor arrive off the freight elevator.",
            "why_cut_here": "Pays off Simone's reciprocal candor demand immediately, detonates Martha's Halvorsen threat in Daniel's ears, and cuts right when Greg Okafor names 'Tuesday audio' in front of a blindsided Daniel.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal" if False else "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants unvarnished truth from Julian; Martha wants fast institutional control; Greg wants both parties' union violations cleanly on record.",
                    "what_if_they_fail": "Julian loses Simone's trust right before the audit, or Martha uses the inquiry to hand Monday tech to Peter Halvorsen.",
                    "why_now": "Seventy-five seconds before the elevator opens is the final window for Julian to honor Simone's reciprocal click before Equity freezes the room.",
                },
                "value_charge_flip": "julian_candor_credibility: contested -> earned_at_high_exposure",
                "active_opposition_and_clock": "Martha Rosen and Greg Okafor physically occupying the loft with formal union paperwork and a replacement director named aloud.",
                "someone_behaves_badly": "Martha cuts off Claire's greeting coldly and immediately puts Julian on trial in front of his cast before a line is read.",
            },
            "core_problem": "IS: Julian's survival panic and Daniel's covert recording are both exposed inside ninety seconds. SHOULD: Martha expects tidy obedience and Daniel expected to be the sole prosecutor in the room.",
            "pressure_and_dilemma": "Nobody can leave the room while Equity opens the ledger. Simone refuses the green-room exit because walking away means letting Martha and Daniel narrate her own agency.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Julian honored Simone's Beat 8 reciprocal click without touching the brass lighter; the moment Greg Okafor enters the loft, the explicit union-rep scope exception blocks trg_lighter_candor cleanly.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "The formal 24-hour Equity inquiry is now live in the room, and Claire's procedural report of Daniel's unconsented Tuesday audio is about to boomerang onto Daniel himself.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Martha gave Julian a 72-hour ultimatum naming Peter Halvorsen as replacement before Monday tech",
                        "Greg Okafor specifically mentioned reviewing Tuesday audio alongside Wednesday night",
                    ],
                    "falsely_believes": [
                        "Martha already has Halvorsen's contract signed and sitting inside her leather folio",
                    ],
                    "hides": [
                        "She has decided to turn down the streaming deal permanently at lunch if Act Two lands today",
                    ],
                    "must_not_know": [
                        "Exact details of Greg Okafor's planned dual warning until he states them",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel just realized firing Julian would hand his script to a director he hates even more",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Martha threatened to replace Julian with Peter Halvorsen without consulting Daniel",
                        "Greg Okafor knows about Daniel's Tuesday audio recording",
                    ],
                    "falsely_believes": [
                        "Julian tipped off Greg Okafor about Tuesday's audio to smear Daniel before the audit",
                    ],
                    "hides": [
                        "Real panic over Peter Halvorsen touching his text and over an Equity recording sanction",
                    ],
                    "must_not_know": [
                        "Claire was the one who dutifully flagged Tuesday's recording under union protocol",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire might have sided with Julian behind his back",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Julian revealed Martha's Halvorsen threat to the cast right before the doors opened",
                        "Greg Okafor is holding both Daniel's complaint and Claire's union audio log",
                    ],
                    "falsely_believes": [
                        "Martha will wait until after Greg finishes before deciding whether to watch Act Two",
                    ],
                    "hides": [
                        "Quiet relief that Simone chose to stay in the room rather than leaving Julian alone with Martha",
                    ],
                    "must_not_know": [
                        "Simone's intention to reject the streaming offer at lunch",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel thinks Julian leaked the audio violation, when it was actually standard stage-manager procedure",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Peter Halvorsen is Martha's backup director",
                        "Greg Okafor is reviewing both Wednesday night and Tuesday audio",
                    ],
                    "falsely_believes": [
                        "His own verbatim quote to Martha's lawyer might still get him singled out as a snitch by Simone",
                    ],
                    "hides": [
                        "Genuine dread of being sidelined under Halvorsen after tasting real Act Two heat",
                    ],
                    "must_not_know": [
                        "That Simone already decided to keep her focus on this play over the streaming pilot",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone knows he told Martha's lawyer the literal truth rather than exaggerating",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Daniel submitted an Equity complaint with Tuesday audio and Rafael confirmed the 11:08 PM corridor wager",
                        "Monday tech load-in costs two hundred forty thousand dollars whether Act Two works or not",
                    ],
                    "falsely_believes": [
                        "Julian is still hiding her Monday ultimatum from the cast and playwright",
                    ],
                    "hides": [
                        "She has already put Peter Halvorsen on soft hold in Chicago but has not signed his fee rider yet",
                    ],
                    "must_not_know": [
                        "Julian just told Simone, Daniel, and Rafael about Halvorsen seventy seconds ago",
                    ],
                    "nested_tom": [
                        "Martha believes Julian assumes she will fire him purely on Equity optics, when she actually cares most about whether Act Two sells tickets",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "Rafael's verified statement about 11:08 PM in the corridor",
                        "Claire's procedural notation that Daniel recorded Tuesday rehearsal without written cast consent",
                    ],
                    "falsely_believes": [
                        "Simone may have felt pressured to keep Julian's lighter rather than choosing freely",
                    ],
                    "hides": [
                        "He dislikes producers using Equity inquiries as convenient cover to swap directors mid-rehearsal",
                    ],
                    "must_not_know": [
                        "Martha's private 72-hour firing ultimatum",
                    ],
                    "nested_tom": [
                        "Greg believes Daniel has not yet read Actors' Equity Rule 54 on unauthorized rehearsal recordings",
                    ],
                },
            },
            "cause_and_effect": "Simone inverted the brass-lighter cue in Beat 8 -> Because of that, Julian tells her the unvarnished truth about Martha's Peter Halvorsen ultimatum aloud before the elevator opens -> Irreversible consequence: Daniel and Rafael learn Martha's backup plan just as Martha and Greg Okafor walk in and put Tuesday's audio on the table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melts with sympathy and promises to protect Julian from Martha.",
                    "original_chosen_reaction": "Mocks Halvorsen's glossy style, acknowledges Julian's honesty without forgiving the delay, and refuses to leave the room while Greg reads her name.",
                    "new_light_reframe": "Proves her loyalty is to her own adult dignity and the work, never blind devotion.",
                    "voice_fingerprint_check": "Acid wit and concrete theater references ('perfume commercial', 'trapdoor').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Screams 'You're fired!' on entry.",
                    "original_chosen_reaction": "Checks the clock, ignores niceties, and lets Greg run union hygiene first so she keeps total legal leverage.",
                    "new_light_reframe": "Establishes Martha as a cold Broadway financier who treats emotion as overhead.",
                    "voice_fingerprint_check": "Brisk, time-is-money executive economy ('Save the hospitality', 'Ten-thirteen').",
                },
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Acts like a one-sided bureaucrat gunning only for Julian.",
                    "original_chosen_reaction": "Addresses both Wednesday night and Tuesday audio in the exact same calm sentence, treating every party equally under the contract.",
                    "new_light_reframe": "Signals that institutional rules cut both ways.",
                    "voice_fingerprint_check": "Measured, formal union-deputy clarity ('on the record', 'free to stay or step').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Stripping off his own secrecy felt physically lighter than expected, sharpening his focus rather than weakening his stance.",
                    "whole_life_pressure": "His coat pocket holds the returned brass lighter he cannot touch while Equity sits in the room.",
                    "sensory_perceptions": {
                        "sight": "Martha's charcoal coat crossing the threshold; Greg's yellow clipboard; Simone standing squarely beside the table.",
                        "hearing": "The heavy freight gate clanging shut down the corridor; Daniel's umbrella knocking a folding chair.",
                        "touch_and_kinesthetics": "Cool paper edge of the yellow script under his fingertips.",
                        "smell": "Rainwater, expensive cedar-amber perfume from Martha, damp wool.",
                        "taste": "Black coffee gone cold on his tongue.",
                    },
                    "triggered_memories": ["His first major regional closing notice pinned to a callboard at twenty-seven."],
                    "emotions": {
                        "surface_emotion": "steady_exposed_composure",
                        "hidden_underlying_emotion": "taut_reckoning",
                    },
                    "needs": ["Survive the Equity review cleanly without throwing Simone or Daniel under the bus", "Get Martha to watch the yellow cut pages"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "trg_lighter_candor is now formally blocked by Greg Okafor's presence, yet Julian's voluntary candor left her unexpectedly steady and fiercely protective of the play.",
                    "whole_life_pressure": "Her agent's streaming offer still expires at 5 PM unless she kills it at lunch.",
                    "sensory_perceptions": {
                        "sight": "Martha's polished leather folio; Daniel going pale at the mention of Peter Halvorsen.",
                        "hearing": "Greg's quiet baritone naming Tuesday audio.",
                        "touch_and_kinesthetics": "Cold floor draft across her ankles; weight settled evenly on both heels.",
                        "smell": "Martha's dry-cleaned wool and rain from the stairwell.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Auditioning for Peter Halvorsen three winters ago when he asked her to cry 'more symmetrically' for the balcony."],
                    "emotions": {
                        "surface_emotion": "cool_unmovable_dignity",
                        "hidden_underlying_emotion": "startled_respect_that_julian_did_not_flinch",
                    },
                    "needs": ["Stay in the room as an adult witness", "Keep Halvorsen miles away from Act Two"],
                    "intentions": "Watch how Julian handles Greg and Daniel without letting anyone turn her into a victim prop.",
                    "internal_monologue": "Halvorsen. No wonder Julian looked like a man walking a wire all week. He actually gave me the straight answer instead of spinning it, and look at Daniel's face now that Greg brought up the tape. I am not budging an inch off this floor.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Dual shock: his righteous prosecutor narrative just hit two walls at once (Halvorsen's name and Greg knowing about Tuesday's audio).",
                    "whole_life_pressure": "His sister's mortgage notary appointment is still less than two hours away at noon.",
                    "sensory_perceptions": {
                        "sight": "Greg's yellow union pad; Claire keeping her eyes squarely on her call sheet.",
                        "hearing": "Rafael muttering about Halvorsen putting him on an upstage couch.",
                        "touch_and_kinesthetics": "Wet umbrella handle slipping slightly in his palm.",
                        "smell": "Wet concrete and bleach from the hallway.",
                        "taste": "Stale mint.",
                    },
                    "triggered_memories": ["Peter Halvorsen cheerfully slashing his favorite third-act monologue at Playwrights Horizons while eating a salad."],
                    "emotions": {
                        "surface_emotion": "stiff_defensive_shock",
                        "hidden_underlying_emotion": "acute_alarm_over_both_halvorsen_and_rule_54",
                    },
                    "needs": ["Protect his play from Halvorsen without folding on his principles"],
                    "intentions": "Wait to hear what Greg actually has on the Tuesday audio before committing another word.",
                    "internal_monologue": "Peter Halvorsen? Martha lined up Halvorsen behind my back and never even picked up the phone? And how the hell does Greg Okafor know about my voice memo unless Claire logged it? Careful, Daniel. Do not dig a deeper hole.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Impatience sharpened by a $9.4 million capitalization sheet and soft advance ticket sales.",
                    "whole_life_pressure": "Two lead investors expect a noon call confirming the show locks tech on Monday without delay.",
                    "sensory_perceptions": {
                        "sight": "Unusually taut triangle between Julian, Simone, and Daniel; white uncut pages abandoned on a folding chair.",
                        "hearing": "The sudden drop in volume the second her heels cleared the doorway.",
                        "touch_and_kinesthetics": "Heavy leather clasp of her folio digging into her palm.",
                        "smell": "Cheap loft coffee and floor wax.",
                        "taste": "Dry espresso from her car thermos.",
                    },
                    "triggered_memories": ["A 2019 musical that bled $1.8 million because she trusted a director's charm two weeks too long."],
                    "emotions": {
                        "surface_emotion": "impatient_command",
                        "hidden_underlying_emotion": "calculating_curiosity_about_why_simone_is_defending_her_ground",
                    },
                    "needs": ["Clear union liability cleanly in ten minutes", "See whether Act Two actually plays before paying Halvorsen's flight"],
                    "intentions": "Let Greg establish clean legal walls, then demand an immediate cold run of Act Two.",
                    "internal_monologue": "Something happened in here two minutes before we got off the lift. Daniel looks like he swallowed a nail and Simone is standing guard like she owns the lease. Fine. Let Greg scrub the union ledger first, then show me whether I have a Broadway play.",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Trained union neutrality tuned to separate real workplace coercion from backstage artistic warfare.",
                    "whole_life_pressure": "Two other Broadway tech audits on his afternoon calendar on 45th Street.",
                    "sensory_perceptions": {
                        "sight": "Work-lights at full compliance; Simone holding her ground calmly rather than shrinking away.",
                        "hearing": "Clear, steady cadence in Simone's voice when she insists on staying.",
                        "touch_and_kinesthetics": "Brass clip of his union board resting against his forearm.",
                        "smell": "Dust, wool, and black coffee.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Three prior Broadway grievances where producers weaponized union complaints to avoid paying severance."],
                    "emotions": {
                        "surface_emotion": "even_procedural_calm",
                        "hidden_underlying_emotion": "professional_skepticism_of_everyone_except_claire",
                    },
                    "needs": ["Verify cast consent directly and issue clean, impartial findings for both the corridor conduct and the unauthorized audio"],
                    "intentions": "Keep the inquiry disciplined, check Claire's logs, and put both Julian and Daniel on formal notice if warranted.",
                    "internal_monologue": "Interesting. The lead actress wants to stay in the room and looks completely composed, while the playwright froze solid at the words 'Tuesday audio.' Let us walk through the paper trail slowly and let the facts speak.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Self-preservation mixed with fierce hunger to finally run the cut pages in front of the person who signs the checks.",
                    "whole_life_pressure": "November rent check still waiting on his weekly Equity paycheck clearing Monday.",
                    "sensory_perceptions": {
                        "sight": "Martha's charcoal coat scanning the room; Simone planted near the table.",
                        "hearing": "Greg inviting actors to step out if they wish.",
                        "touch_and_kinesthetics": "Yellow script rolled tight in his left hand.",
                        "smell": "Rain and stage dust.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Watching a director get replaced mid-previews on an off-Broadway run and seeing his own track cut to four minutes."],
                    "emotions": {
                        "surface_emotion": "alert_ready_edge",
                        "hidden_underlying_emotion": "anxious_determination_to_keep_julian_and_the_yellow_pages",
                    },
                    "needs": ["Survive the union audit without burning bridges with either Simone or Martha"],
                    "intentions": "Stay near the proscenium arch and back Simone's choice to stay in the room.",
                    "internal_monologue": "If Halvorsen takes over Monday, my best scene dies on the table. I already told Martha's lawyer the literal truth yesterday, so I have nothing left to hide. Let Greg finish so we can run this scene.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Textbook stage-manager neutrality protecting the company's legal record without playing favorites.",
                    "whole_life_pressure": "Her cat's vet clinic texted confirming tomorrow's blood-panel pickup.",
                    "sensory_perceptions": {
                        "sight": "Daniel glaring toward her desk; Greg setting his clipboard down cleanly.",
                        "hearing": "Simone claiming her place in the room.",
                        "touch_and_kinesthetics": "Laminated Equity logbook square beneath her left palm.",
                        "smell": "Paper, marker ink, damp coats.",
                        "taste": "Lukewarm coffee.",
                    },
                    "triggered_memories": ["Passing her first Broadway Equity deputy inspection unscathed because every timestamp matched to the minute."],
                    "emotions": {
                        "surface_emotion": "imperturbable_readiness",
                        "hidden_underlying_emotion": "dry_satisfaction_that_her_logs_are_airtight",
                    },
                    "needs": ["Hand Greg clean, verifiable documentation and move the company onto the floor by 10:25"],
                    "intentions": "Stand beside her desk with the open logbook and let Greg ask the questions.",
                    "internal_monologue": "Daniel can glare at my desk all morning; Rule 54 is printed in bold on the callboard right above his coat hook. My timestamps are spotless. Now let us see if Julian plays this smart.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script9},
        "player_handoff": {
            "active_dilemma": "Martha Rosen and Equity deputy Greg Okafor have opened the formal audit in front of the full company, and Greg has named both Wednesday's corridor wager and Daniel's unauthorized Tuesday audio while Simone refuses to leave the floor.",
            "prompt": "How do you play the audit in front of Martha and Greg?",
        },
    }

    # =========================================================================
    # BEAT 10: Fri Nov 6, 2026 - 10:21:00 UTC (+8m 45s)
    # Audit reversal: Greg hits BOTH Julian and Daniel; trg_daniel_equity_clock
    # expires; NEW TRIGGER #1 trg_martha_probation_leash planted!
    # =========================================================================
    p10 = (
        "I do not argue over Rafael's statement or ask Simone to rescue me. I pull out a chair beside Claire's "
        "open logbook, keep my voice level, and say: "
        '"Rafael quoted me accurately, Greg; eleven-oh-eight was past sign-off and my mistake, so put my written '
        'warning on the sheet. Then let Daniel play his forty-second Tuesday clip for Martha right now so everyone '
        'hears the rehearsal note alongside Equity Rule 54, and after that we run the yellow pages cold."'
    )
    script10 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Julian pulls out a folding chair beside Claire's open logbook, resting his forearms cleanly on the table.",
        "",
        "JULIAN",
        "Rafael quoted me accurately, Greg; eleven-oh-eight was past sign-off and my mistake, so put my written warning on the sheet. Then let Daniel play his forty-second Tuesday clip for Martha right now so everyone hears the rehearsal note alongside Equity Rule 54, and after that we run the yellow pages cold.",
        "",
        "Greg Okafor pauses with his pen hovering over his yellow pad, looking once at Julian, then steadily across at Daniel.",
        "",
        "GREG",
        "Thank you for saving us twenty minutes of creative memory, Julian. A director initiating a personal rehearsal wager off the clock in front of cast members is a formal workplace boundary violation.",
        f'That goes down as a written Equity notice effective today, with zero closed-door sessions permitted until opening. {sc("N", "rule_or_effect", "trg_daniel_equity_clock", 75, {"activation_status": "active -> expired", "intensity_level": "discharged_into_formal_dual_citations"}, "Equity deputy Greg Okafor formally concluded the 24-hour inquiry clock with written citations", trigger_id="trg_daniel_equity_clock", targets=["npc_daniel", "npc_claire"])}',
        "Now, Daniel. Claire logged your remark Wednesday night about holding Tuesday rehearsal audio. Did you obtain written Equity consent from Simone and Rafael before hitting record?",
        "",
        "Daniel sets his wet umbrella carefully against the radiator before turning back, face tight but level.",
        "",
        "DANIEL",
        "No. I hit voice memo in my coat pocket because I believed my lead actress was being cornered off-book.",
        f'If that earns me a union citation alongside his, fine, write it up. I will delete the file in front of your eyes right now, Greg, provided nobody pretends Tuesday did not happen. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "blindsided_wary_anger -> stark_accountable_grit", "social_relational": "accepted_rule_54_citation_without_bluffing"}, "Daniel owned the unauthorized recording openly under Equity Rule 54")}',
        "",
        "SIMONE",
        "Tuesday was a bad room, Daniel, and Wednesday past eleven was messy, Julian. Neither of you needed to treat me like courtroom exhibit plaster.",
        "Greg, for your union sheet: I asked Julian to cut those three Act Two pages Monday myself, I kept his lighter by choice, and I handed it back ten minutes ago with zero tricks left in this room.",
        "",
        "Greg makes two neat checkmarks on his pad and closes the metal clip with a quiet snap.",
        "",
        "GREG",
        f'Both citations stand on file. Daniel deletes the audio before I leave the floor; Julian stays strictly inside open-room protocol. {sc("M", "person_or_agent", "npc_greg", 25, {"emotional": "calm_procedural_gravitas -> satisfied_impartial_closure", "knowledge_gained": "Confirmed directly from Simone that she requested the page cuts and holds full agency"}, "Completed impartial dual audit on the rehearsal floor")}',
        "",
        "Martha steps smoothly past Greg's shoulder, snapping her leather folio open and setting a crisp fountain pen beside Julian's elbow.",
        "",
        "MARTHA",
        "Lovely civics lesson, everybody. Now listen to the person signing the theater lease.",
        f"""Julian, you are on formal Open-Door Probation until first preview curtain: one unlogged private rehearsal exercise, one whisper game on company property, or one more Equity flag from Claire or Greg, and Peter Halvorsen steps onto Monday tech without a phone call. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 75, {"name": "Martha's Open-Door Probation Leash", "activation_status": "active", "condition": "Until first preview curtain, any unlogged private rehearsal contact, psychological game on company property, or Equity violation flagged by Claire or Greg automatically replaces Julian with Peter Halvorsen.", "exceptions": ["Voluntary adult social contact strictly off theater property and outside union hours, provided zero coercion or rehearsal compulsion occurs"], "hard_invariants": ["Martha cares about commercial brilliance above morality, so she enforces the leash only when union optics or box-office stability are threatened"], "intensity_driver": "Tightens with every technical hitch or cast rumor during tech week", "cooldown_or_timer_hours": 72.0, "targets": ["pc_julian", "npc_claire", "npc_martha"]}, "Martha Rosen imposed formal Open-Door Probation backed by Peter Halvorsen replacement", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}""",
        "You have four minutes to clear the furniture. Show me these famous yellow pages under full work-lights at ten-twenty-five, or save yourself the cab fare Monday.",
    ])

    beat10 = {
        "turn_metadata": {
            "beat_id": 10,
            "scene_title": "Exhibit A in Row Four",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T10:21:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:21 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes 45 seconds",
            "calendar_check": "Advances monotonically +525s from 10:12:15Z to 10:21:00Z; all seven figures remain in the rehearsal loft.",
            "why_cut_here": "Pays off Daniel's covert audio and the 24-hour Equity inquiry with dual citations, plants Martha's new 72-hour Open-Door Probation Leash, and cuts directly onto the four-minute countdown to a cold, fluorescent Act Two run.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants the audit cleared fast so the play can speak; Greg wants clean dual compliance; Martha wants ironclad leverage and immediate proof Act Two works.",
                    "what_if_they_fail": "If Julian bluffs, Greg escalates to suspension; if Act Two falls flat at 10:25 AM, Martha puts Peter Halvorsen on a plane.",
                    "why_now": "Both union violations just hit the table simultaneously, leaving Julian zero room for tricks.",
                },
                "value_charge_flip": "institutional_survival: critical -> provisional_probation",
                "active_opposition_and_clock": "Martha's new Open-Door Probation Leash + 4 minutes until 10:25 AM cold run under full fluorescent work-lights.",
                "someone_behaves_badly": "Martha dismisses the entire union process as a 'lovely civics lesson' right in front of the Equity deputy while holding Halvorsen over Julian's head.",
            },
            "core_problem": "IS: Both Julian and Daniel take formal union hits, stripping away every backstage weapon. SHOULD: Martha insists art justify itself under fluorescent lights in four minutes flat.",
            "pressure_and_dilemma": "Julian cannot use his brass lighter, dimmers, or private cues—every crutch is now legally lethal under Martha's probation leash. He has to trust pure craft and Simone's and Rafael's unadorned choices.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Greg Okafor remains on the floor; brass lighter stays untouched in Julian's coat.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "expired_explicitly",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "The 24-hour inquiry clock has resolved into dual formal citations for Julian (corridor boundary) and Daniel (Rule 54 recording).",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Newly planted 72-hour leash: any unlogged private rehearsal game on company property triggers automatic replacement by Peter Halvorsen.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian accepted his written Equity warning without deflecting or asking her to cover for him",
                        "Daniel admitted his unauthorized Tuesday recording and agreed to delete it",
                        "Martha placed Julian on formal Open-Door Probation backed by Peter Halvorsen",
                    ],
                    "falsely_believes": [
                        "Martha has already decided against Julian unless the 10:25 run is overwhelming",
                    ],
                    "hides": [
                        "A sharp, unexpected surge of adrenaline at running Act Two completely naked under full work-lights",
                    ],
                    "must_not_know": [
                        "That Martha has not yet signed Halvorsen's flight or fee rider",
                    ],
                    "nested_tom": [
                        "Simone believes Martha thinks Julian only gets results through private parlor tricks",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Claire logged his Tuesday remark under standard Equity procedure, not out of personal bias",
                        "Julian did not gloat or beg; both men now carry written citations",
                        "Martha gave Julian four minutes to prove the yellow cut pages work cold",
                    ],
                    "falsely_believes": [
                        "Without Julian's dimmers and whispers, the yellow cut pages might still collapse under bright fluorescent glare",
                    ],
                    "hides": [
                        "Grudging respect for how cleanly Julian took the warning without trying to spin Rafael's statement",
                    ],
                    "must_not_know": [
                        "Whether Simone will add anything unscripted during the 10:25 run",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha will cut Julian loose the second the scene feels thin",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Simone publicly confirmed she requested the three-page cut herself",
                        "Greg issued clean dual warnings that neutralize union shutdown risk if Julian obeys probation",
                    ],
                    "falsely_believes": [
                        "Julian only disclosed Halvorsen's name after she entered—she missed his 10:12 disclosure to the cast",
                    ],
                    "hides": [
                        "She actually prefers Julian's artistic edge over Halvorsen's safe staging if Act Two delivers genuine heat right now",
                    ],
                    "must_not_know": [
                        "That Simone already knows about Halvorsen and loathes his directing style",
                    ],
                    "nested_tom": [
                        "Martha believes Julian thinks she is bluffing unless she names Halvorsen aloud in front of the company",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "Both Julian and Daniel owned their respective union violations on the record",
                        "Simone confirmed her agency clearly in front of the room",
                    ],
                    "falsely_believes": [
                        "The room's tension is strictly professional theater friction now that the lighter is off the floor",
                    ],
                    "hides": [
                        "Mild irritation at Martha calling his union audit a 'civics lesson'",
                    ],
                    "must_not_know": [
                        "The unspoken personal pull building between Julian and Simone",
                    ],
                    "nested_tom": [
                        "Greg believes Claire will enforce the open-door probation to the letter",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Martha's Open-Door Probation puts Claire in the position of key compliance monitor through first preview",
                        "Act Two yellow pages run cold at 10:25 AM under full fluorescents",
                    ],
                    "falsely_believes": [
                        "Daniel might still try to lobby Martha afterward if the run has even one rough pause",
                    ],
                    "hides": [
                        "Quiet relief that Julian took the citation like an adult instead of burning down the room",
                    ],
                    "must_not_know": [
                        "What Simone plans to tell her agent at lunch",
                    ],
                    "nested_tom": [
                        "Claire believes Greg respected how cleanly she balanced both union logs",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian did not blame Rafael for quoting the hallway wager accurately",
                        "Everything rides on the 10:25 AM cold run under full lights",
                    ],
                    "falsely_believes": [
                        "Julian might still resent him quietly for talking to Martha's associate",
                    ],
                    "hides": [
                        "Fierce gratitude that Julian did not turn the room against him in front of Equity",
                    ],
                    "must_not_know": [
                        "Simone's private plans after rehearsal",
                    ],
                    "nested_tom": [
                        "Rafael believes Martha is looking for any excuse to blame the cast if the scene stalls",
                    ],
                },
            },
            "cause_and_effect": "Julian owns the 11:08 PM citation openly and puts Daniel's Tuesday clip beside Rule 54 -> Because of that, Greg issues impartial dual citations and closes the 24-hour inquiry clock cleanly -> Irreversible consequence: Martha imposes a formal 72-hour Open-Door Probation Leash backed by Peter Halvorsen and demands a cold Act Two run in four minutes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Denies making the recording or storms out screaming about hypocrisy.",
                    "original_chosen_reaction": "Admits breaking Rule 54 on the spot and agrees to delete the file in front of Greg without backing down from his ethical concern.",
                    "new_light_reframe": "Elevates Daniel into a genuinely principled rival rather than a petty villain.",
                    "voice_fingerprint_check": "Plain, blunt moral backbone ('write it up', 'provided nobody pretends Tuesday did not happen').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a tearful speech praising Julian's genius.",
                    "original_chosen_reaction": "Calls out both men equally for turning her into 'courtroom exhibit plaster' while putting her own artistic authorship cleanly onto Greg's record.",
                    "new_light_reframe": "Maintains Simone as the sharpest center of gravity in the building.",
                    "voice_fingerprint_check": "Tactile, unsentimental imagery ('courtroom exhibit plaster', 'zero tricks left').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Waits politely for Greg to dismiss everyone before speaking.",
                    "original_chosen_reaction": "Turns the union outcome immediately into a tight commercial probation contract with a four-minute countdown.",
                    "new_light_reframe": "Clarifies that Martha's leash is the new governing constraint for tech week.",
                    "voice_fingerprint_check": "Dry, cutting Broadway financier cadence ('Lovely civics lesson', 'save yourself the cab fare').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Taking the written warning cleanly stripped away half the defensive tension he carried since Monday; now only the actual play matters.",
                    "whole_life_pressure": "Martha's fountain pen sitting beside his elbow feels like an unsigned termination slip.",
                    "sensory_perceptions": {
                        "sight": "Greg closing his clipboard; Daniel setting his umbrella against the radiator; Martha snapping her folio open.",
                        "hearing": "The crisp click of Martha's pen cap; chairs scraping back along taped Marley.",
                        "touch_and_kinesthetics": "Cool laminated wood of the director's table under his forearms.",
                        "smell": "Floor polish, cedar perfume, stale drip coffee.",
                        "taste": "Dry metallic edge.",
                    },
                    "triggered_memories": ["Directing in a bare church basement in Chicago with two work-lamps and zero budget—when the work felt cleanest."],
                    "emotions": {
                        "surface_emotion": "cool_stripped_down_focus",
                        "hidden_underlying_emotion": "quiet_exhilaration_at_having_only_craft_left",
                    },
                    "needs": ["Give Simone and Rafael one clean, honest craft anchor before 10:25 AM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative readiness: every psychological game is dead, and for the first time in three weeks she feels completely in command of the floor.",
                    "whole_life_pressure": "Her throat feels dry from the morning tension; she reaches into her pocket for a plain mint.",
                    "sensory_perceptions": {
                        "sight": "Julian taking his hit without flinching; Daniel owning his tape without whining.",
                        "hearing": "Martha setting a four-minute clock.",
                        "touch_and_kinesthetics": "Cool paper of the yellow script squared in both hands.",
                        "smell": "Dust warmed by overhead fluorescents.",
                        "taste": "Clean peppermint.",
                    },
                    "triggered_memories": ["Her conservatory showcase when the lighting board died mid-act and she finished under house work-lights to a standing silence."],
                    "emotions": {
                        "surface_emotion": "commanding_collected_edge",
                        "hidden_underlying_emotion": "fierce_hunger_to_make_martha_regret_ever_calling_halvorsen",
                    },
                    "needs": ["Hit Act Two at 10:25 AM with zero glossy polish and zero parlor props"],
                    "intentions": "Walk straight to center spike tape and pull Rafael into the cleanest run of their lives.",
                    "internal_monologue": "He did not blame Rafael, did not beg me, and did not spin Greg. Fine. Martha wants to see the yellow pages under bare fluorescent tubes? Let us give her a morning she cannot put in a spreadsheet.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Bruised pride offset by genuine respect that nobody lied in the room.",
                    "whole_life_pressure": "Checks his watch silently: 10:21 AM—less than ninety minutes before his sister's notary window.",
                    "sensory_perceptions": {
                        "sight": "His own phone sitting heavy on his thigh waiting to be wiped in front of Greg.",
                        "hearing": "Claire clearing two folding chairs off the center mark.",
                        "touch_and_kinesthetics": "Cold glass screen under his thumb.",
                        "smell": "Wet nylon umbrella drying near the radiator.",
                        "taste": "Bitter dry air.",
                    },
                    "triggered_memories": ["His father telling him never to deny a rule you broke on purpose."],
                    "emotions": {
                        "surface_emotion": "sober_squared_jaw" if False else "sober_unsentimental_resolve",
                        "hidden_underlying_emotion": "nervous_hope_that_act_two_actually_holds_under_bright_lights",
                    },
                    "needs": ["Delete the audio cleanly in front of Greg", "Watch the yellow cut pages honestly without ego blindness"],
                    "intentions": "Show Greg the deleted file, sit in row four, and listen to every syllable with fresh ears.",
                    "internal_monologue": "Fair enough. I broke Rule 54 and I owned it. Now nobody in this loft has a hidden card left up their sleeve. Sit down, Daniel, and listen to whether your own play survives without those three pages.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran producer's instinct smelling genuine electricity in a room that should have shattered.",
                    "whole_life_pressure": "Must text her general manager by 11:00 AM whether to book Halvorsen's afternoon flight or hold.",
                    "sensory_perceptions": {
                        "sight": "Simone and Rafael stepping onto spike tape without waiting to be coaxed.",
                        "hearing": "Quiet efficiency as Claire resets the floor.",
                        "touch_and_kinesthetics": "Chilled metal folding chair in row four.",
                        "smell": "Sharp ink and stale loft coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Watching a young unknown tear through a bare rehearsal room on 42nd Street twenty years ago and immediately knowing she had a hit."],
                    "emotions": {
                        "surface_emotion": "icy_appraising_skepticism",
                        "hidden_underlying_emotion": "guarded_anticipation",
                    },
                    "needs": ["Judge Act Two strictly on live dramatic force under brutal work-lights"],
                    "intentions": "Take row four beside Greg and watch Julian's single pre-run note like a hawk.",
                    "internal_monologue": "Neither Julian nor Daniel folded, and Simone just claimed the floor like a veteran star. Interesting. Four minutes, Julian. No tricks, no mood lighting. Show me whether you are a real director or a parlor act.",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet professional satisfaction at a clean, balanced resolution.",
                    "whole_life_pressure": "Needs to witness Daniel deleting Tuesday's file before taking a seat for the ten-minute observation.",
                    "sensory_perceptions": {
                        "sight": "Daniel already unlocking his phone screen to show the voice-memo trash folder.",
                        "hearing": "Chairs sliding cleanly to the wings.",
                        "touch_and_kinesthetics": "Smooth brass clipboard resting on his knee.",
                        "smell": "Dust and damp tweed.",
                        "taste": "Plain air.",
                    },
                    "triggered_memories": ["An ugly union grievance five years ago that dragged on six weeks because nobody admitted fault on day one."],
                    "emotions": {
                        "surface_emotion": "steady_impartial_attention",
                        "hidden_underlying_emotion": "quiet_respect_for_how_cleanly_the_room_stabilized",
                    },
                    "needs": ["Verify audio deletion and observe the 10:25 run for union compliance"],
                    "intentions": "Confirm Daniel's deletion, sit beside Martha in row four, and observe quietly.",
                    "internal_monologue": "Both men owned their mistake in under sixty seconds. Rare on Broadway. I will watch Daniel wipe the file, sit through ten minutes of Act Two to verify open-room conduct, and get over to 45th Street on time.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Relief that Julian didn't paint him as a traitor turns straight into focused actor's hunger.",
                    "whole_life_pressure": "His first Broadway principal opening hangs on the next ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Simone setting her yellow script down on the prop stool and shaking out her wrists.",
                        "hearing": "Martha taking row four.",
                        "touch_and_kinesthetics": "Taped Marley solid beneath his boots.",
                        "smell": "Stage dust and lemon mint.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["His final callback for this show when he nailed the silence between two lines and felt the casting room lean forward."],
                    "emotions": {
                        "surface_emotion": "lean_focused_hunger",
                        "hidden_underlying_emotion": "fierce_gratitude_for_a_clean_shot",
                    },
                    "needs": ["Match Simone's honesty under full lights without forcing a single beat"],
                    "intentions": "Take his stage-right mark and wait for Julian's single cue.",
                    "internal_monologue": "Julian stood up and said I quoted him straight. Zero payback, zero cheap guilt. Now give me one clean direction, boss, and let us show Martha Rosen why she does not need Chicago.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure operational calm: the crisis just narrowed down to ten minutes of live theater.",
                    "whole_life_pressure": "Needs to keep the morning schedule intact so cast lunch breaks on time at 12:15.",
                    "sensory_perceptions": {
                        "sight": "Daniel showing Greg his deleted voice-memo screen.",
                        "hearing": "The quiet hush settling over the loft.",
                        "touch_and_kinesthetics": "Stopwatch cool in her right hand.",
                        "smell": "Warm overhead ballast humming.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["Every great preview week that started after a brutal morning clear-out."],
                    "emotions": {
                        "surface_emotion": "crisp_stage_manager_efficiency",
                        "hidden_underlying_emotion": "genuine_hope_the_scene_flies",
                    },
                    "needs": ["Call places at 10:25 sharp and log a spotless Equity run"],
                    "intentions": "Clear the props, confirm Greg's sign-off on the deleted file, and hold for Julian's note.",
                    "internal_monologue": "Audio wiped, logs signed, Martha seated. Nobody is hiding behind a door or a lighter anymore. Four minutes to ten-twenty-five. Give them something real, Julian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script10},
        "player_handoff": {
            "active_dilemma": "Greg has closed the inquiry with dual citations, and Martha has placed you on formal 72-hour Open-Door Probation backed by Peter Halvorsen, giving you four minutes to run the Act Two yellow cut pages cold under full fluorescent lights.",
            "prompt": "What single craft note do you give Simone and Rafael before calling places?",
        },
    }

    # =========================================================================
    # BEAT 11: Fri Nov 6, 2026 - 10:34:00 UTC (+13 minutes)
    # Cold fluorescent run of Act Two yellow pages: pure authentic flow!
    # =========================================================================
    p11 = (
        "At 10:25 AM I take a chair in row four beside Martha and Greg with my hands folded in plain sight and "
        "no lighter, no dimmers, and no whispered sidebars. Across the open floor I give Simone and Rafael one "
        "plain craft cue: "
        '"No games, no dimmers, no debt in the wings. Play the cut pages like the person across from you is '
        'the only witness in the room who cannot be bought."'
    )
    script11 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Harsh overhead fluorescents flatten every shadow on the taped floor. Julian sits quietly in row four beside Martha and Greg, hands folded in plain view.",
        "",
        "JULIAN",
        "No games, no dimmers, no debt in the wings. Play the cut pages like the person across from you is the only witness in the room who cannot be bought.",
        "",
        "Claire clicks her stopwatch. Simone steps onto center tape, breathing steady. Nine minutes later, they reach page sixty-four.",
        "",
        "Rafael enters from stage right clean on the beat, stopping two full feet shy of crowding Simone's space.",
        "",
        "RAFAEL",
        "You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
        "",
        "Simone does not blink, does not reach for melodrama. Her voice drops clean and dry into the bright room.",
        "",
        "SIMONE",
        f'No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. {sc("M", "person_or_agent", "npc_simone", 50, {"artistic_flow": "authentic_unscripted_flow -> peak_unassisted_command", "emotional": "sharp_unsentimental_clarity -> incandescent_grounded_presence"}, "Hit peak creative flow under harsh fluorescent work-lights with zero psychological props")}',
        "Keep your coat on. Stay out of the hallway. If you cross that sill, I am going to start lying to you again just to make you comfortable.",
        "",
        "Rafael holds her gaze without rushing the silence, shoulders square, letting the last line hang across the bare Marley.",
        "",
        "RAFAEL",
        f'Then stop making me comfortable. Tell me whose house this is when the door shuts. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "sharp_ambivalent_respect -> electric_unforced_command", "social_relational": "earned_equal_stage_standing_with_simone"}, "Matched Simone beat-for-beat under full lights without forcing tricks")}',
        "",
        "Claire does not call cut for six full seconds. Nobody in row four shifts a shoe. Martha Rosen slowly closes her alligator folio over her lap.",
        "",
        "MARTHA",
        f'All right. Call ten, Claire. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "clipped_financial_command -> stunned_guarded_conviction", "social_relational": "granted_julian_conditional_stay_through_tech"}, "Act Two yellow cut pages landed with undeniable live force under full work-lights")}',
        "You bought yourself Monday tech, Julian. Do not mistake that for a pardon; my probation stays bolted to the wall until first preview curtain.",
        "",
        "In row four, Daniel stares down at his yellow pages for three beats, red pen motionless between his fingers.",
        "",
        "DANIEL",
        f'Goddamn it. Keep the yellow cut, Martha. {sc("M", "person_or_agent", "npc_daniel", 75, {"cognitive_beliefs": "Conceded the cut Act Two plays stronger than his restored exposition", "emotional": "stark_accountable_grit -> humbled_fierce_craft_clarity", "social_relational": "grudging_artistic_truce_over_text"}, "Watched the cut scene catch undeniable fire under flat fluorescent light")}',
        "Put four words back on page sixty-five, keep Rafael's porch-light line from Wednesday, and leave the other three pages dead.",
        "",
        "Greg Okafor rises smoothly, tucking his union clipboard under his arm.",
        "",
        "GREG",
        f'Morning observation logged clean, Claire. Zero boundary issues on the floor. {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "formal_audit_live -> probationary_compliance", "external_stance": "clean_friday_run_logged_monday_recheck_pending"}, "Greg Okafor logged clean open-room compliance following the Act Two run")}',
        "Julian, Daniel, both written notices reach your inboxes by noon. My office checks back during tech week. Good work up there, Simone, Rafael.",
        "",
        "Martha stands, adjusting her coat collar as she walks past Julian's chair.",
        "",
        "MARTHA",
        "Keep your hands on the craft and out of the gossip columns, Julian. I will see you on the mainstage Monday morning.",
    ])

    beat11 = {
        "turn_metadata": {
            "beat_id": 11,
            "scene_title": "Yellow Pages, Cold Lights",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T10:34:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:34 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13m from 10:21:00Z to 10:34:00Z (4m prep + 9m cold Act Two run + immediate verdicts).",
            "why_cut_here": "Delivers the authentic-flow payoff under brutal fluorescent light with zero manipulation, flips Daniel on the text itself, secures Julian's Monday tech stay under Martha's probation, and exits Martha and Greg cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Simone, and Rafael want to prove Act Two burns on pure truth without tricks; Martha wants proof worth $9.4 million; Daniel wants to know whether his play actually improved.",
                    "what_if_they_fail": "Halvorsen flies in today and tears the production apart before Monday tech.",
                    "why_now": "Martha and Greg are sitting in row four under full work-lights right now.",
                },
                "value_charge_flip": "craft_vs_manipulation: disputed -> authentic_craft_vindicated_under_probation",
                "active_opposition_and_clock": "Martha's probation remains bolted to the wall until first preview, and Greg's Equity office checks back during tech week.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Stripped of every cue, dimmer, and parlor game, the cut scene plays even truer than Wednesday night. SHOULD: Julian must now confront the quiet truth that real partnership beat his control games.",
            "pressure_and_dilemma": "Julian wins Monday tech, but the cost is permanent visibility: Martha's leash stays active, and Daniel is now a live artistic partner who will hold Julian to the text.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Blocked throughout by Greg Okafor's presence; Simone proved she can reach total unmasked stillness without any brass trigger.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Passed its first compliance check cleanly; Martha explicitly keeps the 72-hour leash active through first preview curtain.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "She hit her sharpest performance of the run under bare fluorescents with zero tricks",
                        "Daniel conceded the yellow cut pages aloud in front of Martha",
                        "Julian kept Monday tech under strict probation",
                    ],
                    "falsely_believes": [
                        "Peter Halvorsen is completely off the table now that Martha saw Act Two",
                    ],
                    "hides": [
                        "She is going to call her agent the second lunch breaks and kill the streaming pilot permanently",
                        "She wants to see Julian tonight off theater property where neither of them is performing for row four",
                    ],
                    "must_not_know": [
                        "Martha still intends to keep Halvorsen quietly reachable if tech week wobbles",
                    ],
                    "nested_tom": [
                        "Simone believes Julian just felt the difference between pulling a string and watching two equals fly",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "The yellow cut plus Wednesday's porch-light line turned Act Two into the sharpest writing of his career",
                        "His Rule 54 citation lands in his inbox by noon",
                    ],
                    "falsely_believes": [
                        "Julian's personal tension with Simone is purely rehearsal adrenaline that will cool down once tech begins",
                    ],
                    "hides": [
                        "Deep pride in the scene mixed with stubborn determination to keep watching Julian's conduct closely",
                    ],
                    "must_not_know": [
                        "Simone's intention to see Julian off company property tonight",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha respected his honesty when he conceded the yellow cut on the spot",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Daniel officially adopted his improvised porch-light line into the Broadway script",
                        "Martha and Greg both registered his presence as an equal co-lead",
                    ],
                    "falsely_believes": [
                        "The creative partnership in the room is strictly a three-way craft alliance now",
                    ],
                    "hides": [
                        "A sharp, protective pride over earning his spot on page sixty-four honestly",
                    ],
                    "must_not_know": [
                        "The private gravity pulling Simone toward Julian off the clock",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone finally sees him as an equal scene partner rather than an understudy prop",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Greg logged a spotless compliance observation and Martha cleared Monday tech load-in",
                        "Martha's probation remains live through first preview",
                    ],
                    "falsely_believes": [
                        "The biggest threat left is routine tech-week fatigue",
                    ],
                    "hides": [
                        "Genuine thrill at watching that six-second silence land under ugly work-lights",
                    ],
                    "must_not_know": [
                        "What will unfold off theater property tonight",
                    ],
                    "nested_tom": [
                        "Claire believes Martha was genuinely rattled by how good that nine-minute run was",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Act Two has unmistakable Tony-caliber voltage when Julian stays out of his own way",
                        "Daniel backed the yellow cut pages publicly",
                    ],
                    "falsely_believes": [
                        "Keeping Julian on a strict leash will prevent any offstage complications before previews",
                    ],
                    "hides": [
                        "She is keeping Peter Halvorsen on quiet standby in Chicago through Tuesday just in case Julian slips",
                    ],
                    "must_not_know": [
                        "Simone's upcoming private visit to Julian's loft tonight",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will stay strictly inside safe lines now that he tasted how well straight craft worked",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "The Friday run was completely compliant and both citations are filed",
                    ],
                    "falsely_believes": [
                        "His Monday tech check will be routine paperwork",
                    ],
                    "hides": [
                        "Appreciation for how well Simone and Rafael handled the floor",
                    ],
                    "must_not_know": [
                        "Martha's quiet standby hold on Peter Halvorsen",
                    ],
                    "nested_tom": [
                        "Greg believes Claire will flag any drift immediately",
                    ],
                },
            },
            "cause_and_effect": "Julian strips away every prop and gives one clean craft cue from row four -> Because of that, Simone and Rafael achieve peak unassisted creative flow under bright fluorescents -> Irreversible consequence: Daniel concedes the yellow cut and incorporates Rafael's porch-light line, Greg logs clean compliance, and Martha clears Monday tech while keeping her probation leash bolted live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hugs Julian and apologizes for doubting his genius.",
                    "original_chosen_reaction": "Swears under his breath, concedes the cut cleanly on craft grounds, and specifies the exact four words he wants back on page sixty-five.",
                    "new_light_reframe": "Shows a real playwright who serves the work above his ego without turning soft.",
                    "voice_fingerprint_check": "Surgical writer's specificity ('Put four words back on page sixty-five', 'leave the other three pages dead').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Applauds warmly and tears up the probation notice.",
                    "original_chosen_reaction": "Closes her folio calmly, grants Monday tech, and explicitly reminds Julian the probation stays bolted to the wall.",
                    "new_light_reframe": "Keeps institutional opposition sharp and realistic.",
                    "voice_fingerprint_check": "Dry, unsentimental producer realism ('Do not mistake that for a pardon', 'out of the gossip columns').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Looks over at Julian beaming for approval after the scene.",
                    "original_chosen_reaction": "Plays straight through the silence with Rafael, earning the floor entirely on her own terms without a single glance toward row four.",
                    "new_light_reframe": "Demonstrates authentic creative flow beating manipulative conditioning.",
                    "voice_fingerprint_check": "Clean, devastating restraint ('start lying to you again just to make you comfortable').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unfamiliar, sobering quiet inside him: the finest six seconds of theater he has directed all year happened with his brass lighter locked inside his coat.",
                    "whole_life_pressure": "Monday mainstage tech load-in starts in less than seventy-two hours.",
                    "sensory_perceptions": {
                        "sight": "Bare fluorescent glare across Simone's steady posture; Martha closing her leather folio; Daniel tapping his red pen against page sixty-five.",
                        "hearing": "Six seconds of absolute loft silence before Martha calls ten.",
                        "touch_and_kinesthetics": "Warmth of his own folded palms resting on his knee.",
                        "smell": "Stage dust and faint lemon lozenge drifting off the floor.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Sitting in the back row of the Royal Court at twenty-two, realizing theater works best when the director disappears."],
                    "emotions": {
                        "surface_emotion": "quiet_unreadable_stillness",
                        "hidden_underlying_emotion": "deep_unsettled_clarity",
                    },
                    "needs": ["Consolidate the text with Daniel without losing momentum before Monday load-in"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unguarded flow settling into calm post-scene clarity: no conditioning cue fired, and she has never felt more awake onstage.",
                    "whole_life_pressure": "Must make the lunch phone call to her agent before the 5 PM streaming deadline.",
                    "sensory_perceptions": {
                        "sight": "Rafael grinning breathless two feet away; Martha rising in row four.",
                        "hearing": "Daniel swearing softly and keeping the yellow cut.",
                        "touch_and_kinesthetics": "Heat easing off her shoulders; heels planted firmly on white tape.",
                        "smell": "Fluorescent ozone and stage dust.",
                        "taste": "Faint peppermint.",
                    },
                    "triggered_memories": ["The rare night at twenty-four when a scene carried her instead of her carrying the scene."],
                    "emotions": {
                        "surface_emotion": "composed_radiant_calm",
                        "hidden_underlying_emotion": "certainty_about_staying_and_curiosity_about_julian_off_the_clock",
                    },
                    "needs": ["Catch her breath, kill the streaming deal at lunch, and test what exists between her and Julian once the theater doors close"],
                    "intentions": "Touch Rafael's shoulder in real respect and head toward the green room for water.",
                    "internal_monologue": "No lighter, no dimmers, no parlor rules. Just the floor and the truth. That is why I said no to Los Angeles. Now let us see who Julian Kaczmarek is when nobody is holding a stopwatch.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Relief and humbled craft joy overriding bruised pride.",
                    "whole_life_pressure": "Checks his watch: 10:34 AM—he can finish his four-word edit before leaving for his sister's noon notary.",
                    "sensory_perceptions": {
                        "sight": "Yellow cut pages suddenly reading leaner and fiercer in his lap.",
                        "hearing": "Greg confirming clean compliance.",
                        "touch_and_kinesthetics": "Red pen turning neatly between his index and middle fingers.",
                        "smell": "Old folding-chair vinyl and coffee.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["The very first draft of Act Two he wrote in a Brooklyn diner two winters ago before he over-explained the ending."],
                    "emotions": {
                        "surface_emotion": "gruff_honest_concession",
                        "hidden_underlying_emotion": "exhilarated_relief_that_the_play_lives",
                    },
                    "needs": ["Write the four restored words onto the master script before lunch break"],
                    "intentions": "Stay behind after the ten-minute break to clean up page sixty-five with Claire.",
                    "internal_monologue": "Hate admitting it, especially with a Rule 54 citation hitting my email at noon, but Simone was dead right. Those three pages were a safety net. With Rafael's porch-light line and four words back on sixty-five, Act Two actually cuts.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative high: Daniel just wrote his improvised line into a Broadway play.",
                    "whole_life_pressure": "Starving—he skipped breakfast to get here at nine.",
                    "sensory_perceptions": {
                        "sight": "Simone nodding once at him with real professional parity; Martha stepping toward the exit.",
                        "hearing": "Greg praising both actors cleanly.",
                        "touch_and_kinesthetics": "Steady pulse easing down in his wrists.",
                        "smell": "Stage dust and cold hallway air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Calling his mother in Queens when he booked his first Equity understudy track."],
                    "emotions": {
                        "surface_emotion": "loose_earned_grin",
                        "hidden_underlying_emotion": "deep_pride_and_protective_ambition",
                    },
                    "needs": ["Grab dumplings on Ninth Avenue at lunch and lock that exact rhythm into muscle memory"],
                    "intentions": "Invite Simone to celebratory lunch at 12:15 once they wrap blocking.",
                    "internal_monologue": "Daniel kept my line. In ink. Under full fluorescents, right in front of Martha Rosen. Nobody is putting me back on an upstage couch now.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Commercial adrenaline tempered by veteran caution.",
                    "whole_life_pressure": "Must make her noon investor call from the town car downstairs.",
                    "sensory_perceptions": {
                        "sight": "Julian staying calm and quiet in row four instead of crowing.",
                        "hearing": "The freight elevator arriving down the hall.",
                        "touch_and_kinesthetics": "Smooth alligator folio tucked firmly under her arm.",
                        "smell": "Cold November rain near the vestibule.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Closing night at the Booth Theatre when a risky director paid off ten to one."],
                    "emotions": {
                        "surface_emotion": "cool_businesslike_warning",
                        "hidden_underlying_emotion": "sharp_quiet_thrill_that_she_may_have_a_hit",
                    },
                    "needs": ["Tell investors Monday tech proceeds on schedule while keeping Halvorsen quietly reachable through Tuesday"],
                    "intentions": "Exit with Greg, call her investors, and keep tabs on Claire's daily reports.",
                    "internal_monologue": "Six seconds of dead silence under fluorescent tubes. You cannot fake that with a lighting plot. Keep the leash tight on Julian through previews and we might actually recoup by spring.",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet professional pleasure at leaving a healthier room than he walked into.",
                    "whole_life_pressure": "Fifteen-minute walk to his 11:00 AM tech check on 45th Street.",
                    "sensory_perceptions": {
                        "sight": "Claire filing her clean morning timestamp sheet.",
                        "hearing": "Martha's heels clicking out ahead of him.",
                        "touch_and_kinesthetics": "Clipboard secure under his arm.",
                        "smell": "Rain and tweed.",
                        "taste": "Plain air.",
                    },
                    "triggered_memories": ["His early years as an Equity stage manager before moving into deputy enforcement."],
                    "emotions": {
                        "surface_emotion": "courteous_professional_closure",
                        "hidden_underlying_emotion": "cautious_optimism",
                    },
                    "needs": ["Send both formal notices by noon and schedule a surprise tech-week check"],
                    "intentions": "Ride down with Martha and log the Friday observation cleanly.",
                    "internal_monologue": "Clean run, zero coercion, real craft. Still putting a Wednesday tech check on my calendar because directors like Julian rarely stay cured after one good morning.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Deep breath of relief finally reaching her ribs.",
                    "whole_life_pressure": "Needs to photocopy page sixty-five as soon as Daniel pencils his four words.",
                    "sensory_perceptions": {
                        "sight": "The elevator doors closing behind Martha and Greg.",
                        "hearing": "Ten-minute break chatter warming the loft again.",
                        "touch_and_kinesthetics": "Stopwatch warm in her palm.",
                        "smell": "Fresh coffee brewing in the green room.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Opening night bows when a show everyone tried to kill finally locks."],
                    "emotions": {
                        "surface_emotion": "brisk_steady_relief",
                        "hidden_underlying_emotion": "fierce_affection_for_this_company",
                    },
                    "needs": ["Keep afternoon dry blocking smooth and enforce the 12:15 lunch break cleanly"],
                    "intentions": "Grab Daniel's four-word revision and prep the Monday load-in packet.",
                    "internal_monologue": "We live to see Monday tech. Now keep everybody fed, hydrated, and off the probation wire for the next seven days.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script11},
        "player_handoff": {
            "active_dilemma": "Act Two landed cold under full fluorescents, Daniel conceded the yellow cut, and Martha cleared Monday tech while keeping her Open-Door Probation bolted live; now the morning breaks toward lunch.",
            "prompt": "How do you handle Daniel and the room during the midday break?",
        },
    }

    # =========================================================================
    # BEAT 12: Fri Nov 6, 2026 - 12:18:00 UTC (+1h 44m to lunch break)
    # Uneasy craft truce with Daniel + Simone's streaming sacrifice revealed +
    # Simone quietly plants tonight's off-property signal!
    # =========================================================================
    p12 = (
        "When Claire calls lunch break at 12:15 PM, I catch Daniel alone by the stage-manager callboard while he "
        "pencils his four restored words onto the master script. I set a fresh black coffee beside his elbow "
        "without mentioning the union emails and say: "
        '"Show me the four words, Daniel. You deleted the tape and took your hit without blinking; tell me '
        'what those four words cost the sister on page sixty-five."'
    )
    script12 = "\n".join([
        "INT. ST. MARK REPERTORY - BACKSTAGE CORRIDOR - DAY",
        "",
        "Lunch break empties the loft. Daniel leans over Claire's callboard desk, penciling neatly onto a yellow master sheet as Julian sets a fresh paper coffee cup beside his elbow.",
        "",
        "JULIAN",
        "Show me the four words, Daniel. You deleted the tape and took your hit without blinking; tell me what those four words cost the sister on page sixty-five.",
        "",
        "Daniel finishes the last letter before looking up, tapping the margin with the flat of his red pencil.",
        "",
        "DANIEL",
        "Right after she tells him to stay out of the hallway: 'You knew I would.' Four words.",
        f'Not an explanation. An indictment that she was already practicing how to lose him before he even packed. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "humbled_fierce_craft_clarity -> guarded_respectful_candor", "social_relational": "working_craft_truce_with_hard_ethical_warning"}, "Shared his four-word rewrite honestly with Julian at the callboard")}',
        "And thanks for the coffee, Julian, though do not mistake me conceding three bad pages for me suddenly trusting your religion.",
        "",
        "He caps his pencil and lowers his voice a half-step as Claire walks past carrying a stack of Monday mainstage cue sheets.",
        "",
        "DANIEL",
        "Greg's notice hit my inbox at eleven-fifty-eight. Fine, I earned it. Here is my free advice while we are still speaking like adults.",
        "I walked past the fire stairs ten minutes ago and heard Simone tell her agent to pass on the Vermont-house streaming pilot for good.",
        f'She bet her entire winter on what happened under those fluorescents this morning. If you pull one clever game between now and Thursday preview to test whether you can still make her jump, Martha will not even have to call Chicago. {sc("M", "person_or_agent", "pc_julian", 25, {"knowledge_gained": "Learned from Daniel that Simone officially rejected the streaming pilot at lunch"}, "Daniel warned Julian after overhearing Simone call her agent on the stairwell")}',
        "",
        "Claire pauses beside the callboard, sliding Daniel's revised page into a clear sleeve without breaking stride.",
        "",
        "CLAIRE",
        "Monday mainstage call is nine sharp, gentlemen. Lighting focus runs till five, first full Act Two tech dress at seven-thirty.",
        "Also, Rafael asked me to tell you he is heading down to Ninth Avenue for dumplings and expects Daniel's four words typed cleanly by two.",
        "",
        "The green-room door swings open ten feet down the brick hall. Simone steps out buttoning her wool coat, canvas tote slung over one shoulder.",
        "",
        "SIMONE",
        "Relax, Daniel. I heard you through the open stairwell; my mother hates shoveling Vermont snow anyway.",
        "Claire, I am meeting Rafael on Ninth for thirty minutes and coming straight back for two o'clock dry blocking.",
        "",
        "She slows for half a beat opposite Julian, eyes cool and completely clear in the flat corridor light.",
        "",
        "SIMONE",
        f'And Julian. Check your phone after ten tonight. Off company property, off union hours, no rehearsal notes. {sc("M", "person_or_agent", "npc_simone", 50, {"social_relational": "initiated_voluntary_off_clock_meeting_on_equal_terms", "emotional": "incandescent_grounded_presence -> poised_deliberate_invitation"}, "Simone deliberately invited Julian off theater property on her own adult terms")}',
        "Just tell me whether you own a bottle of rye that does not taste like lighter fluid.",
    ])

    beat12 = {
        "turn_metadata": {
            "beat_id": 12,
            "scene_title": "Four Words and a Freight Receipt",
            "location_id": "backstage_corridor",
            "in_world_timestamp": "2026-11-06T12:18:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 12:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 44 minutes",
            "calendar_check": "Advances monotonically +104m from 10:34:00Z to 12:18:00Z (Friday lunch break); location updates accurately to backstage_corridor.",
            "why_cut_here": "Forges an unsentimental craft truce with Daniel, reveals Simone's irreversible career choice on the streaming pilot, and cuts cleanly on Simone's cool, unmistakable off-clock invitation.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Daniel's genuine craft alignment; Daniel wants Julian to respect what Simone just risked; Simone wants to meet Julian outside the theater without roles or props.",
                    "what_if_they_fail": "If Julian treats Simone's sacrifice as a trophy, Daniel breaks the truce and Simone walks away emotionally.",
                    "why_now": "Lunch break right after both union citations hit their inboxes and ten minutes after Simone killed her streaming deal.",
                },
                "value_charge_flip": "stakes_personal_cost: professional_survival -> irreversible_human_investment",
                "active_opposition_and_clock": "Daniel's sharp ethical boundary + Monday 9 AM mainstage load-in + Martha's live probation leash.",
                "someone_behaves_badly": "Daniel refuses easy warmth and delivers a blunt warning right at the callboard while Simone gently skewers him for eavesdropping on the fire stairs.",
            },
            "core_problem": "IS: Simone just walked away from financial security for authentic creative work, and she is stepping off the stage toward Julian on her own terms. SHOULD: Julian has always hidden behind director's leverage; tonight strips the director's chair away.",
            "pressure_and_dilemma": "Meeting Simone off company property tonight is technically allowed under Martha's probation exception, yet emotionally and professionally dangerous if either slips back into games or lets tech-week politics bleed in.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Greg Okafor has departed so the union-rep exception lifts, yet Julian keeps the lighter untouched and Simone invokes it only as dry irony ('lighter fluid').",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Simone explicitly invokes the off-company-property, off-union-hours exception, keeping tonight legally clean while raising personal stakes.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "She officially rejected the streaming series at 12:08 PM",
                        "Daniel overheard part of her stairwell phone call",
                        "She explicitly set the terms for tonight: off company property, off union hours, zero rehearsal notes",
                    ],
                    "falsely_believes": [
                        "Claire did not register the subtext of her invitation over the sound of the cue-sheet binder",
                    ],
                    "hides": [
                        "A quiet, sharp thrill at stepping into Julian's apartment on equal footing rather than waiting to be summoned",
                    ],
                    "must_not_know": [
                        "Whether Claire noticed the charge in her voice",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel thinks she is merely meeting Julian to argue over Act Two, when she actually means to strip away the rehearsal wall completely",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Simone turned down the streaming deal permanently",
                        "His four-word edit ('You knew I would.') makes page sixty-five lethal",
                        "Simone just invited Julian to check his phone after ten tonight off company property",
                    ],
                    "falsely_believes": [
                        "Simone is asking Julian for a late-night drink mostly to test whether he keeps his word offstage",
                    ],
                    "hides": [
                        "Sharp unease hearing Simone set a post-ten-PM rendezvous right after he warned Julian",
                    ],
                    "must_not_know": [
                        "How deep the mutual attraction between Simone and Julian already runs",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire is pretending not to hear Simone's line so she doesn't have to log anything off-clock",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Daniel's four-word revision is locked for Monday's tech script",
                        "Simone just told Julian to check his phone after ten tonight off company property",
                    ],
                    "falsely_believes": [
                        "As long as they keep it strictly off company property and out of rehearsal hours, Martha's probation stays untouched",
                    ],
                    "hides": [
                        "A quiet stage-manager prayer that nobody in this cast lets personal fire spill onto Monday's tech table",
                    ],
                    "must_not_know": [
                        "That Martha kept Peter Halvorsen on soft standby in Chicago",
                    ],
                    "nested_tom": [
                        "Claire believes Rafael has no idea Simone plans to see Julian tonight",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Simone is meeting him on Ninth Avenue for celebratory dumplings at 12:20",
                        "Daniel's four-word revision is coming into the two o'clock dry blocking",
                    ],
                    "falsely_believes": [
                        "Simone's afternoon and evening belong purely to rehearsing and resting before Monday tech",
                    ],
                    "hides": [
                        "Quiet curiosity about whether Simone's fierce mood today means she finally feels safe in this production",
                    ],
                    "must_not_know": [
                        "Simone's post-10 PM invitation to Julian",
                        "That Simone turned down the streaming pilot permanently",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel and Julian are back to a grudging working ceasefire",
                    ],
                },
            },
            "cause_and_effect": "Julian approaches Daniel on pure craft without gloating over Rule 54 -> Because of that, Daniel shares his four-word rewrite and warns Julian about Simone sacrificing her streaming deal -> Irreversible consequence: Simone steps into the corridor and deliberately initiates a voluntary off-clock meeting tonight in front of both Daniel and Claire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Turns into Julian's loyal best friend overnight.",
                    "original_chosen_reaction": "Shares a brilliant four-word rewrite while keeping a sharp ethical edge and warning Julian directly about what Simone just gave up.",
                    "new_light_reframe": "Preserves real dramatic tension and makes Daniel's craft respect feel genuinely earned.",
                    "voice_fingerprint_check": "Crisp literary precision ('An indictment', 'trusting your religion', 'call Chicago').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Whispers shyly in a corner or sends a coy secret note.",
                    "original_chosen_reaction": "Delivers her off-clock invitation cleanly in bright corridor light with dry wit about 'lighter fluid', owning her choice without hiding.",
                    "new_light_reframe": "Signals full adult agency and flips the old secrecy pattern completely.",
                    "voice_fingerprint_check": "Dry, amused, unmistakable Simone ('shoveling Vermont snow', 'taste like lighter fluid').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Scolds Simone about workplace romance.",
                    "original_chosen_reaction": "Stays strictly inside schedule and cue-sheet logistics, protecting professional boundaries by refusing to police off-hour adult lives.",
                    "new_light_reframe": "Reinforces Claire's crisp realism.",
                    "voice_fingerprint_check": "Pure stage-manager timetable speech ('nine sharp', 'Lighting focus runs till five').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Simone's cool, unhidden invitation cuts straight through his usual strategic detachment.",
                    "whole_life_pressure": "Afternoon dry blocking resumes at 2:00 PM sharp before the weekend.",
                    "sensory_perceptions": {
                        "sight": "Daniel's neat pencil handwriting on yellow paper; Simone buttoning her wool coat ten feet down the brick hall.",
                        "hearing": "The hum of the corridor radiator; Claire's plastic cue-sheet sleeve rustling.",
                        "touch_and_kinesthetics": "Warm steam rising off Daniel's untouched paper coffee cup.",
                        "smell": "Fresh roast coffee, copier toner, damp wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["The empty oak table in his Hell's Kitchen loft where he usually sits alone marking lighting cues past midnight."],
                    "emotions": {
                        "surface_emotion": "composed_alert_stillness",
                        "hidden_underlying_emotion": "charged_anticipation_mixed_with_real_vulnerability",
                    },
                    "needs": ["Decide how he meets Simone tonight when neither the lighter nor the director's chair is allowed in the room"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Relief over his sister's notary errand (he already signed by courier at 11:45) frees his mind back onto the play, though Simone's line sets his radar humming.",
                    "whole_life_pressure": "Needs to email the typed four-word insert to Claire before two o'clock.",
                    "sensory_perceptions": {
                        "sight": "Simone holding Julian's gaze cleanly for two seconds before heading for the stairs.",
                        "hearing": "Her dry 'lighter fluid' jab.",
                        "touch_and_kinesthetics": "Warm paper coffee cup finally lifting into his palm.",
                        "smell": "Dark roast coffee and damp brick.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Watching two brilliant collaborators ruin a production on West 47th Street because they mistook intensity for intimacy."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_restraint",
                        "hidden_underlying_emotion": "uneasy_protective_concern_for_the_show",
                    },
                    "needs": ["Lock the final Act Two script pages before Monday load-in without playing chaperone to two consenting adults"],
                    "intentions": "Sip his coffee, head to his table to type the insert, and hope Julian actually heard his warning.",
                    "internal_monologue": "Off company property, off union hours. She said it right in front of Claire like a legal disclaimer. She is twenty-eight and sharper than both of us, Daniel; you said your piece. Now type those four words and let them carry their own fire.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Killing the streaming deal lifted a three-week weight off her chest, leaving her clear-eyed and unafraid of what she wants.",
                    "whole_life_pressure": "Actually hungry—hasn't eaten since seven AM toast.",
                    "sensory_perceptions": {
                        "sight": "Julian steady beside the callboard; Daniel blinking slightly at her parting shot.",
                        "hearing": "The stairwell door clicking behind her boot heel.",
                        "touch_and_kinesthetics": "Heavy wool buttons fastening clean under her fingers.",
                        "smell": "Coffee and cold street air drifting up the shaft.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["The sharp clarity of turning down her first safe television contract at twenty-three and never regretting it."],
                    "emotions": {
                        "surface_emotion": "amused_unhurried_command",
                        "hidden_underlying_emotion": "electric_curiosity_about_julian_without_his_armor",
                    },
                    "needs": ["Eat dumplings with Rafael, finish two o'clock blocking cleanly, and meet Julian tonight with zero props"],
                    "intentions": "Head down to Ninth Avenue and text Julian tonight once the loft is quiet.",
                    "internal_monologue": "No sneaking notes under doors. I said it out loud, off the clock, on my terms. Tonight we find out whether Julian Kaczmarek actually knows how to sit across a table when he is not directing the scene.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned stage-manager discretion: heard every word, logged zero personal gossip.",
                    "whole_life_pressure": "Needs to pick up printer toner and cat medication on her way home at six.",
                    "sensory_perceptions": {
                        "sight": "Clear plastic sleeve sliding over Daniel's crisp yellow page.",
                        "hearing": "Simone's boots receding down the concrete steps.",
                        "touch_and_kinesthetics": "Heavy three-ring production binder balanced on her hip.",
                        "smell": "Toner and coffee.",
                        "taste": "Nothing notable.",
                    },
                    "triggered_memories": ["Three Broadway romances that survived opening night because everybody kept them off the tech table—and two that didn't."],
                    "emotions": {
                        "surface_emotion": "businesslike_indifference",
                        "hidden_underlying_emotion": "quiet_wry_vigilance",
                    },
                    "needs": ["Get Monday's cue packet printed before 5:00 PM"],
                    "intentions": "Head back to the booth copier and leave Daniel with his coffee.",
                    "internal_monologue": "Not on company property, not on union hours, not in my logbook. Just please, both of you, leave the fireworks in Hell's Kitchen before nine AM Monday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, earned adrenaline from morning rehearsal settling into easy appetite.",
                    "whole_life_pressure": "Checking his phone to make sure his landlord acknowledged the rent transfer notice.",
                    "sensory_perceptions": {
                        "sight": "Steaming window of the Ninth Avenue dumpling shop two blocks south.",
                        "hearing": "Midday avenue traffic and hissing radiators inside the small storefront.",
                        "touch_and_kinesthetics": "Warm paper bag of scallions and vinegar packets in his hand.",
                        "smell": "Seared pork dumplings and ginger.",
                        "taste": "Hot jasmine tea.",
                    },
                    "triggered_memories": ["Eating six-dollar dumplings after his first off-Broadway showcase."],
                    "emotions": {
                        "surface_emotion": "easy_celebratory_warmth",
                        "hidden_underlying_emotion": "quiet_hope_this_company_holds_together",
                    },
                    "needs": ["Grab a corner table before the lunch rush and split a plate with Simone"],
                    "intentions": "Order two plates of pork-and-chive dumplings and wait for Simone to walk down the block.",
                    "internal_monologue": "First good Friday in a month. Grab the corner table, eat something hot, and nail two o'clock blocking.",
                    "offscreen_activity": "Rafael claims a two-top booth at the Ninth Avenue dumpling spot and orders two plates of pan-fried dumplings and hot tea while waiting for Simone.",
                },
            ],
        },
        "screenplay_beat": {"script": script12},
        "player_handoff": {
            "active_dilemma": "Daniel has handed you a four-word rewrite and a blunt warning about Simone sacrificing her streaming deal, while Simone just invited you to check your phone after ten tonight off company property.",
            "prompt": "How do you play Friday night when Simone texts after ten?",
        },
    }

    # =========================================================================
    # BEAT 13: Fri Nov 6, 2026 - 23:40:00 UTC (+11h 22m STRATEGIC TIME-SKIP!)
    # Hell's Kitchen loft: 50% NON-GRAPHIC LITERARY SENSUAL SUBTEXT +
    # NEW TRIGGER #2 trg_offstage_parity_vow planted!
    # =========================================================================
    p13 = (
        "I fast-forward eleven hours to 11:40 PM Friday night in my Hell's Kitchen loft after Simone texts "
        "from the rain outside. I buzz her up, pour two fingers of rye, and set the brass lighter dead center "
        "on the oak table between our glasses, unclicked. Standing two steps back from the table as she steps "
        "off the elevator landing, I say: "
        '"Off the clock, off St. Mark property, no rehearsal notes. If you came up these stairs to settle a score, '
        'take the first swing; if you came for something else, tell me straight before anyone touches a glass."'
    )
    script13 = "\n".join([
        "INT. JULIAN'S LOFT - HELL'S KITCHEN - NIGHT",
        "",
        "November rain streaks tall industrial windows. Two glasses of amber rye flank the closed brass lighter dead center on the oak dining table. Simone steps across the threshold, slipping her damp wool coat onto a chair back.",
        "",
        "JULIAN",
        "Off the clock, off St. Mark property, no rehearsal notes. If you came up these stairs to settle a score, take the first swing; if you came for something else, tell me straight before anyone touches a glass.",
        "",
        "Simone pauses beside the oak table, eyes dropping once to the brass lighter between the glasses before rising slowly to Julian's face.",
        "",
        "SIMONE",
        "Look at you. Even in your own kitchen at eleven-forty at night, you set the blocking before I get my scarf off.",
        "Good rye, at least. And if I wanted to settle a score, Julian, I would have left that piece of brass on Claire's desk yesterday and watched Martha eat you alive.",
        "",
        "She lifts one glass, takes a slow sip without breaking gaze, and sets it down half an inch closer to his side of the wood.",
        "",
        "SIMONE",
        "Here is why I came up four flights in the rain. This morning under those ugly overhead tubes, you did not pull a single wire, and it was the cleanest ten minutes of work I have touched in five years.",
        "Which leaves me with one problem I could not solve over dumplings with Rafael. I cannot tell whether you actually like the quiet when nobody is performing, or whether you only feel alive when someone is dancing on your mark.",
        "",
        "She walks slowly around the corner of the oak table, stopping an arm's length from Julian's chest. Two fingertips slide the unclicked brass lighter three inches aside across the grain.",
        "",
        "SIMONE",
        f'So before either of us pretends tonight is an accident, take my rule instead of yours. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 75, {"name": "The Offstage Parity Rule", "activation_status": "active", "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.", "exceptions": ["Emergency company crises requiring urgent stage-management coordination"], "hard_invariants": ["Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"], "intensity_driver": "Deepens with honest mutual vulnerability and clashes sharply with public tech-week scrutiny", "cooldown_or_timer_hours": 24.0, "targets": ["npc_simone", "pc_julian"]}, "Simone established the Offstage Parity Rule while sliding the unclicked lighter aside", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}',
        "Inside this apartment, you do not touch that lighter, you do not quote the play, and you do not narrate my motives like a director behind glass. One parlor trick and I put my coat back on and see you Monday at nine.",
        "",
        "She steps inside the last foot of space between them, close enough that rain-chilled wool brushes his sleeve, her knuckles grazing the lapel of his shirt without pulling.",
        "",
        "SIMONE",
        f'Still standing there measuring the distance, Julian? {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "poised_deliberate_invitation -> charged_unguarded_presence", "social_relational": "stepped_inside_personal_threshold_on_strict_parity"}, "Simone closed the distance completely after laying down the Offstage Parity Rule")}',
        "No script, no booth mic, nobody in row four. Tell me what you want right now without hiding behind the play.",
    ])

    beat13 = {
        "turn_metadata": {
            "beat_id": 13,
            "scene_title": "After Equity Hours",
            "location_id": "julian_hells_kitchen_loft",
            "in_world_timestamp": "2026-11-06T23:40:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 11:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 22 minutes",
            "calendar_check": "Strategic time-skip +11h22m from Friday 12:18 PM to Friday 11:40 PM (2026-11-06T23:40:00Z); location accurately updates to julian_hells_kitchen_loft.",
            "why_cut_here": "Delivers the 50% non-graphic literary sensual subtext beat with razor parity: Simone calls out Julian's staging reflex, pushes the brass lighter aside unclicked, plants trg_offstage_parity_vow, and cuts on the exact charged threshold before Julian answers.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to step out from behind his director's armor and meet her as an unscripted equal; Julian wants genuine connection without losing his sharp footing.",
                    "what_if_they_fail": "If Julian slips into a clever game or dodges behind craft language, Simone puts her coat back on and locks him behind professional ice for good.",
                    "why_now": "Late Friday night off company property is the narrow window between surviving Martha's audit and Monday mainstage tech.",
                },
                "value_charge_flip": "intimacy_axis: guarded_strategic_duel -> unmasked_adult_threshold",
                "active_opposition_and_clock": "Julian's own engrained habit of controlling rooms + Martha's live probation leash hovering outside this apartment + Monday tech less than sixty hours away.",
                "someone_behaves_badly": "Simone skewers Julian's habit of staging even his own kitchen table before stepping right inside his guard.",
            },
            "core_problem": "IS: Even when trying to be open, Julian instinctively stages the lighter dead center like a chess piece. SHOULD: Real human intimacy cannot survive one person treating the other like an instrument.",
            "pressure_and_dilemma": "Simone hands Julian a stark adult choice: surrender the comfortable armor of psychological choreography for real, unguarded reciprocity—or hide behind cleverness and lose her tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Lighter sits unclicked on the oak table and Simone physically slides it three inches aside, directly colliding with and subordinating it to her new trg_offstage_parity_vow.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "blocked_by_exception",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Explicit off-property, off-union-hours voluntary adult exception applies tonight, though any leak into Monday tech would still ignite Martha's suspicion.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Newly planted rule governing all private off-theater contact: forbids invoking cues, the lighter, or craft games to dodge personal candor.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian set the lighter unclicked on the oak table and stayed two steps back to let her set the pace",
                        "She just laid down the Offstage Parity Rule and closed the distance completely",
                    ],
                    "falsely_believes": [
                        "Julian might still hesitate for half a beat out of habit before dropping his cleverness",
                    ],
                    "hides": [
                        "How fiercely she wants him to meet her without a single defensive line",
                    ],
                    "must_not_know": [
                        "That Daniel is currently emailing Martha a revised Act Two cue sheet for Monday tech",
                    ],
                    "nested_tom": [
                        "Simone believes Julian realizes she pushed the brass lighter aside so neither of them can ever blame tonight on a rehearsal trick",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Afternoon dry blocking ran clean with his four-word page sixty-five insert",
                    ],
                    "falsely_believes": [
                        "Simone and Julian might just be grabbing one late drink near Ninth Avenue",
                    ],
                    "hides": [
                        "He is staying up late typing Monday's finalized Act Two cue sheet to send Martha and Claire",
                    ],
                    "must_not_know": [
                        "That Simone is inside Julian's Hell's Kitchen loft right now",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha will be impressed by how fast he integrated Wednesday's porch-light line",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Afternoon dry blocking felt electric and Simone seemed unusually quiet and decisive at six o'clock wrap",
                    ],
                    "falsely_believes": [
                        "Simone went straight home to rest her voice before Monday tech",
                    ],
                    "hides": [
                        "Restless pride scrolling his phone in Washington Heights waiting for Claire's Monday call sheet",
                    ],
                    "must_not_know": [
                        "Simone is in Julian's apartment right now",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel is still slightly territorial about the porch-light line",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Friday wrapped cleanly at 6:00 PM with zero Equity incidents",
                    ],
                    "falsely_believes": [
                        "Everyone is sleeping before Monday tech week",
                    ],
                    "hides": [
                        "Exhaustion after picking up her cat's vet meds in Astoria",
                    ],
                    "must_not_know": [
                        "What is happening inside Julian's loft at 11:40 PM",
                    ],
                    "nested_tom": [
                        "Claire believes Martha will stay quiet until Monday morning load-in",
                    ],
                },
            },
            "cause_and_effect": "Simone delivers her off-clock invitation at lunch and Julian lets her set the threshold in his loft -> Because of that, Simone calls out his staging reflex, pushes the brass lighter aside, and binds both of them to the Offstage Parity Rule -> Irreversible consequence: the director/actress power wall drops completely, forcing Julian to answer as an unarmored man.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Throws herself into his arms immediately or delivers a breathless monologue about being unable to resist him.",
                    "original_chosen_reaction": "Dryly teases his instinct to stage even his kitchen table, tastes the rye, slides the lighter aside untouched, and sets an explicit parity contract before stepping inside his space.",
                    "new_light_reframe": "Makes the sensual subtext infinitely sharper because both adults are fully lucid and equal.",
                    "voice_fingerprint_check": "Wry, physical, incisive ('set the blocking before I get my scarf off', 'dancing on your mark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Every intellectual chess opening just evaporated; standing this close to someone who refuses to be managed feels more disarming than Martha's threat ever did.",
                    "whole_life_pressure": "His phone sits face-down across the room on silent for the first time all month.",
                    "sensory_perceptions": {
                        "sight": "Rain glittering down tall loft panes; amber rye catching warm lamp glow; Simone's steady gaze inches away.",
                        "hearing": "Rain tapping against steel window mullions; the faint scrape of brass sliding three inches across oak.",
                        "touch_and_kinesthetics": "Cool rain-damp wool grazing his sleeve; the light brush of her knuckles against his shirt lapel.",
                        "smell": "Wet November wool, cedar, warm rye whiskey.",
                        "taste": "Clean air, faint trace of rye aroma.",
                    },
                    "triggered_memories": ["Realizing in his late twenties how easy it was to make rooms admire him—and how empty those rooms felt once everyone left."],
                    "emotions": {
                        "surface_emotion": "steady_arrested_attention",
                        "hidden_underlying_emotion": "raw_unfamiliar_wanting_without_leverage",
                    },
                    "needs": ["Answer Simone straight without reaching for a single clever deflection"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "trg_offstage_parity_vow just locked in: she feels zero trace of the old conditioning loop, only sharp, deliberate adult gravity.",
                    "whole_life_pressure": "Left her phone in her coat pocket on vibrate so her agent's follow-up emails stay out of sight.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark shirt collar inches from her chin; the tarnished lighter pushed cleanly out of the center of the table.",
                        "hearing": "Steady rain on glass; the slow, even rhythm of Julian's breathing.",
                        "touch_and_kinesthetics": "Warmth radiating through his linen sleeve beneath her damp wool cuff; soft cotton of his lapel against her knuckles.",
                        "smell": "Warm rye, old loft timber, faint vetiver soap on his collar.",
                        "taste": "Peaty heat of the rye lingering on her palate.",
                    },
                    "triggered_memories": ["The quiet realization at lunch that she was no longer auditioning for anyone's permission."],
                    "emotions": {
                        "surface_emotion": "composed_smoldering_candor",
                        "hidden_underlying_emotion": "fierce_hope_he_meets_her_here_without_blinking",
                    },
                    "needs": ["Hear one completely unvarnished answer from Julian before closing the last inch"],
                    "intentions": "Hold her ground inches from his collar and wait to see whether he drops the director completely.",
                    "internal_monologue": "No brass click, no row four, no clever exits. I pushed the lighter out of the center and stepped right up to him. Do not give me a speech, Julian. Just tell me the truth.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Creative momentum keeping him awake past eleven to polish the Monday tech script.",
                    "whole_life_pressure": "Radiator clanking in his Brooklyn walk-up while he checks page numbers.",
                    "sensory_perceptions": {
                        "sight": "Bright laptop screen showing Act Two page sixty-four and sixty-five.",
                        "hearing": "Rain against his fire escape.",
                        "touch_and_kinesthetics": "Warm keyboard under his fingertips.",
                        "smell": "Chamomile tea and radiator heat.",
                        "taste": "Mild honey tea.",
                    },
                    "triggered_memories": ["First time a cast made his dialogue sound better than he heard it in his head."],
                    "emotions": {
                        "surface_emotion": "focused_late_night_satisfaction",
                        "hidden_underlying_emotion": "quiet_hope_monday_tech_goes_smoothly",
                    },
                    "needs": ["Send the clean revised Act Two cue sheet to Martha, Claire, and the cast before bed"],
                    "intentions": "Attach the finalized PDF incorporating Rafael's porch-light line and hit send around 1:30 AM.",
                    "internal_monologue": "Page sixty-five finally sings. Get this cleanly into Martha's inbox tonight so nobody asks questions Monday morning.",
                    "offscreen_activity": "Daniel finalizes the revised Act Two script and cue sheet integrating Rafael's porch-light line and prepares to email it to Martha, Claire, and the company.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Wired post-rehearsal energy making sleep impossible.",
                    "whole_life_pressure": "Reviewing his blocking notes on a cramped bed in Washington Heights.",
                    "sensory_perceptions": {
                        "sight": "Yellow script propped against his knees under a clip-on reading lamp.",
                        "hearing": "A-train rumble and rain on the airshaft.",
                        "touch_and_kinesthetics": "Cramped mattress springs.",
                        "smell": "Laundry soap and rain.",
                        "taste": "Tap water.",
                    },
                    "triggered_memories": ["Seeing Simone's sudden composure at 12:15 before dumplings."],
                    "emotions": {
                        "surface_emotion": "restless_driven_focus",
                        "hidden_underlying_emotion": "acute_sensitivity_to_staying_central_in_act_two",
                    },
                    "needs": ["Lock down every beat of Act Two before Monday lighting tech"],
                    "intentions": "Stay up marking pauses and check his email when Daniel's revised cue sheet arrives.",
                    "internal_monologue": "Monday we hit the mainstage. No mistakes, no hesitation.",
                    "offscreen_activity": "Rafael drills Act Two cues awake in Washington Heights with his phone beside his pillow.",
                },
            ],
        },
        "screenplay_beat": {"script": script13},
        "player_handoff": {
            "active_dilemma": "Simone has pushed the brass lighter aside, laid down the Offstage Parity Rule, and stepped inches from your collar demanding one unscripted answer with zero tricks.",
            "prompt": "How do you answer her, and how do you meet the aftermath once the night settles?",
        },
    }

    # =========================================================================
    # BEAT 14: Sat Nov 7, 2026 - 02:15:00 UTC (+2h 35m CRISP HBO FADE-TO-BLACK!)
    # 50% crisp HBO fade-to-black straight to 2:15 AM psychological aftermath +
    # Rafael's 2:14 AM text pulling Monday tech right back into the loft!
    # =========================================================================
    p14 = (
        "I do not touch the lighter and do not reach for a clever line; I answer her straight, close the last "
        "inch on equal terms, and let the night unfold off-script. Then I cut cleanly to 2:15 AM in the quiet "
        "loft after the rain breaks, sitting by the tall window with two glasses of cold water while Simone "
        "pulls on her wool sweater beside the sill, and ask quietly: "
        '"When we walk onto the mainstage Monday morning under Martha\'s microscope, do we act like tonight '
        'happened in another city, or do we let the room see that neither of us is blinking anymore?"'
    )
    script14 = "\n".join([
        "INT. JULIAN'S LOFT - HELL'S KITCHEN - NIGHT",
        "",
        "FADE IN.",
        "",
        "2:15 AM. Rain has thinned to wet sheen on tall factory glass. A single table lamp glows low across the oak table where the brass lighter still sits pushed to the far edge, untouched.",
        "",
        "Beside the radiator sill, Simone pulls her charcoal wool sweater down over her shoulders, wrapping both palms around a glass of cold tap water.",
        "",
        "JULIAN",
        "When we walk onto the mainstage Monday morning under Martha's microscope, do we act like tonight happened in another city, or do we let the room see that neither of us is blinking anymore?",
        "",
        "Simone leans one shoulder against the cool brick frame, looking across at Julian with dry, unhurried amusement.",
        "",
        "SIMONE",
        f'Listen to you, still trying to cast Monday morning at two-fifteen. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "charged_unguarded_presence -> grounded_warm_lucidity", "social_relational": "authentic_adult_parity_established_off_script"}, "Aftermath of unscripted consensual night deepened honest parity without losing her sharp edge")}',
        "Neither, Julian. We do not sneak around like guilty interns, and we sure as hell do not turn this apartment into backstage theater for Martha or Rafael to dissect.",
        "I am twenty-eight years old. You are thirty-four. What happens inside your front door off union hours does not belong on Claire's call sheet.",
        "",
        "She takes a slow swallow of water, eyes softening half a degree without losing a scrap of clarity.",
        "",
        "SIMONE",
        "Though I will give you one honest note you did not ask for. For the first time in three weeks, you did not try to win the room once tonight.",
        "Keep that man around when the lights get hot Monday. I actually like him.",
        "",
        "Across the room, Simone's phone buzzes once against the oak table, screen blooming pale white beside the empty rye glasses.",
        "",
        "Simone walks over in wool socks, tilts the screen toward the lamp, and lets out a short, sharp laugh.",
        "",
        "SIMONE",
        f'Speaking of Monday. Rafael is still awake at two-fourteen in the morning. {sc("M", "person_or_agent", "npc_simone", 25, {"knowledge_gained": "Learned via Rafael text that Daniel emailed Martha a revised Act Two cue sheet restoring the porch-light line"}, "Read Rafael late-night message on the oak table")}',
        "He says Daniel just emailed Martha and Claire a finalized Act Two cue sheet putting Rafael's porch-light line in bold on page sixty-four, plus four new words on sixty-five.",
        "",
        "She glances down at the glowing message again, brow knitting cleanly.",
        "",
        "SIMONE",
        f'Wait. Read his second line: he wants to know if Daniel ran the timing change past me before sending it to Martha, because he thinks the new cue cuts two beats off his entrance cross. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "active", "intensity_level": "tested_by_live_tech_intrusion"}, "Monday tech politics intruded at 2:15 AM without either partner slipping back into rehearsal games", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}',
        "Rafael is already coiled tight for Monday tech, Julian. He smells a mainstage spotlight and he is watching every inch of that floor.",
        "",
        "She clicks her screen dark and lays the phone face-down beside the untouched brass lighter.",
        "",
        "SIMONE",
        "Not tonight. He gets an answer at ten tomorrow morning. Right now the rain stopped and the loft is quiet. Leave Monday on the table.",
    ])

    beat14 = {
        "turn_metadata": {
            "beat_id": 14,
            "scene_title": "Two-Fifteen in Hell's Kitchen",
            "location_id": "julian_hells_kitchen_loft",
            "in_world_timestamp": "2026-11-07T02:15:00Z",
            "in_world_day_label": "Saturday, Nov 07, 2026 | 2:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m across midnight from Friday 2026-11-06T23:40:00Z to Saturday 2026-11-07T02:15:00Z; spatial layout (oak table, pushed lighter, rain-streaked windows) preserved cleanly.",
            "why_cut_here": "Executes the crisp 50% HBO fade-to-black cleanly into grounded 2:15 AM psychological aftermath, confirms authentic parity over manipulation, and plants Rafael's late-night anxiety about Monday's cue timing as the fuse for tech week.",
            "dramaturgy_pulse": {
                "beat_function": "denouement" if False else "contrast_breath" if False else "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to know where their shared line sits before Monday's spotlight hits; Simone wants real private parity kept separate from Broadway politics; Rafael (offscreen via text) wants assurance he isn't being edged out of Monday's cue timing.",
                    "what_if_they_fail": "If they turn private intimacy into either shame or public performance, Martha's probation leash snaps shut during tech.",
                    "why_now": "2:15 AM quiet aftermath immediately collides with Daniel's 2:00 AM cue-sheet email and Rafael's 2:14 AM text.",
                },
                "value_charge_flip": "julian_self_control: manipulative_armor -> rare_unarmored_reciprocity",
                "active_opposition_and_clock": "Rafael's rising tech-week territorial nerves + Daniel's cue-sheet revision + Martha's live probation leash waiting Monday at 9 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Julian discovers real stillness and mutual pleasure without orchestrating anyone, right as the outside machinery of Broadway tech week pings onto the oak table. SHOULD: Both want to protect what just happened without letting Rafael's ambition or Martha's surveillance poison Monday.",
            "pressure_and_dilemma": "They have one quiet weekend before walking under mainstage spotlights where every glance between director and lead actress is read by a suspicious producer and a hungry co-star.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "The brass lighter stayed pushed to the far edge of the oak table all night, proving Julian honored the Offstage Parity Rule.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "blocked_by_exception",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Strictly off theater property and off union hours; remains armed and waiting for Monday 9 AM load-in.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Held cleanly through the night; Simone puts her phone face-down rather than letting Monday tech hijack their private space.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian met her completely off-script without touching the lighter or slipping into director games",
                        "Daniel emailed Martha and Claire a finalized Act Two cue sheet putting Rafael's porch-light line in bold",
                        "Rafael is awake at 2:14 AM worrying his entrance cross just lost two beats",
                    ],
                    "falsely_believes": [
                        "Rafael's text is strictly about cue timing rather than suspicion about her and Julian",
                    ],
                    "hides": [
                        "Genuine, quiet relief at how completely unguarded Julian felt when he stopped trying to win the room",
                    ],
                    "must_not_know": [
                        "That Martha has already asked Peter Halvorsen to keep Tuesday afternoon open in Chicago",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael thinks Daniel altered the timing behind his back to favor her monologue",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Daniel's 2:05 AM email updated page sixty-four and sixty-five with a tight cue transition",
                        "Simone did not reply immediately to his 2:14 AM text",
                    ],
                    "falsely_believes": [
                        "Simone is simply asleep with her phone on silent",
                    ],
                    "hides": [
                        "Growing edge over losing even two beats of stage focus once mainstage lighting starts",
                    ],
                    "must_not_know": [
                        "That Simone read his text in Julian's Hell's Kitchen loft",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel and Julian might adjust the porch-light timing Monday without consulting him first",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "He emailed the clean Act Two cue sheet to Martha, Claire, and the cast at 2:05 AM",
                    ],
                    "falsely_believes": [
                        "Everyone will appreciate having clean pages before Monday load-in",
                    ],
                    "hides": [
                        "Mild insomnia before his first Broadway mainstage tech week",
                    ],
                    "must_not_know": [
                        "That Simone stayed at Julian's loft Friday night",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha will read the email Saturday morning and relax about Act Two",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Daniel's revised Act Two cue sheet just landed in her inbox (unread until morning)",
                    ],
                    "falsely_believes": [
                        "Julian is spending the weekend alone marking lighting cues",
                    ],
                    "hides": [
                        "She plans to sit in row six for Monday night's full Act Two tech dress personally",
                    ],
                    "must_not_know": [
                        "Anything that occurred in Julian's loft Friday night",
                    ],
                    "nested_tom": [
                        "Martha believes her probation leash has completely neutralized any offstage drama",
                    ],
                },
            },
            "cause_and_effect": "Julian answers Simone cleanly without tricks and honors the Offstage Parity Rule -> Because of that, the fade-to-black aftermath deepens genuine adult trust rather than power games -> Irreversible consequence: both are truly aligned right as Rafael's 2:14 AM text reveals Monday tech cue friction already brewing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Whispers breathless declarations of eternal love or panics immediately about getting caught by Martha.",
                    "original_chosen_reaction": "Teases him gently for trying to choreograph Monday at 2:15 AM, gives him one razor-honest compliment about dropping his need to win rooms, then sets Rafael's late-night text face-down until morning.",
                    "new_light_reframe": "Grounds the romance in adult sanity, warmth, and clear boundaries.",
                    "voice_fingerprint_check": "Crisp, witty, unsentimental warmth ('guilty interns', 'Keep that man around', 'Leave Monday on the table').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, unguarded quiet in his chest—the first time in years he feels no urge to rehearse the next three moves ahead.",
                    "whole_life_pressure": "Monday 9:00 AM mainstage lighting focus looms sixty-six hours away.",
                    "sensory_perceptions": {
                        "sight": "Wet streetlamp reflection streaking across factory glass; Simone's charcoal sweater against the brick sill; her phone screen blinking dark.",
                        "hearing": "Slow radiator tick; distant Ninth Avenue cab hiss.",
                        "touch_and_kinesthetics": "Cool glass sweating faintly against his palm; crisp chill near the windowpanes.",
                        "smell": "Cold rain air, wool, faint rye lingering on the table.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["A quiet Sunday morning in Warsaw visiting his grandfather's carpentry shop where nobody needed to prove anything."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_presence",
                        "hidden_underlying_emotion": "unfamiliar_peace_braced_against_monday",
                    },
                    "needs": ["Protect what just became real without dropping his guard against tech-week pressure Monday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, lucid contentment paired with sharp professional radar for Rafael's anxious timing text.",
                    "whole_life_pressure": "Needs real sleep before Saturday voice rest and Monday's twelve-hour mainstage call.",
                    "sensory_perceptions": {
                        "sight": "The untouched brass lighter sitting at the edge of the oak grain; Julian's relaxed posture by the sill.",
                        "hearing": "One sharp phone buzz breaking the stillness, then quiet again once she flips it dark.",
                        "touch_and_kinesthetics": "Soft wool against her collarbones; cool hardwood floor beneath her socks.",
                        "smell": "Clean rain air and warm timber.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Waking up before a good opening week knowing she did not have to shrink herself for anyone."],
                    "emotions": {
                        "surface_emotion": "warm_dry_composure",
                        "hidden_underlying_emotion": "genuine_quiet_affection_and_protective_clarity",
                    },
                    "needs": ["Keep tonight unspoiled by tech-week noise and answer Rafael calmly in the morning"],
                    "intentions": "Leave the phone face-down and return to the window sill beside Julian.",
                    "internal_monologue": "He actually stayed off-script all night. Not a single cue, not a single test. Rafael can wait until ten in the morning for his two beats; right now I am keeping this quiet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive insomnia spiked by reading Daniel's revised cue sheet alone at 2 AM.",
                    "whole_life_pressure": "Staring at his phone waiting for the three typing dots from Simone that do not come.",
                    "sensory_perceptions": {
                        "sight": "Harsh blue phone glow in a dark bedroom.",
                        "hearing": "Distant siren on Broadway.",
                        "touch_and_kinesthetics": "Thumb hovering over his lock button.",
                        "smell": "Stale bedroom air.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Getting blindsided by a cut entrance cue during tech week on his first regional job."],
                    "emotions": {
                        "surface_emotion": "prickly_restless_focus",
                        "hidden_underlying_emotion": "fear_of_losing_hard_won_ground_during_tech",
                    },
                    "needs": ["Confirm his entrance timing isn't being trimmed before Monday night dress"],
                    "intentions": "Set his alarm and keep his eyes wide open Monday morning to see how Julian and Simone play the room.",
                    "internal_monologue": "No reply. Probably asleep. Still, cutting two beats off my porch cross without asking me smells like someone rearranging the furniture. We will see Monday.",
                    "offscreen_activity": "Rafael re-reads Daniel's revised cue sheet twice, marks his entrance beats heavily in green highlighter, and finally sets his phone down annoyed.",
                },
            ],
        },
        "screenplay_beat": {"script": script14},
        "player_handoff": {
            "active_dilemma": "The quiet aftermath in Hell's Kitchen feels genuinely unscripted, yet Rafael's 2:14 AM text warns that Daniel's revised Act Two cue timing is already winding him tight for Monday night's mainstage tech dress.",
            "prompt": "How do you jump into Monday night's full Act Two tech dress on the St. Mark mainstage?",
        },
    }

    # =========================================================================
    # BEAT 15: Mon Nov 9, 2026 - 19:45:00 UTC (+65h 30m STRATEGIC TIME-SKIP #2!)
    # Mainstage Tech Dress under Amber Nine: Rafael snaps publicly about
    # "off the clock" right in front of Martha Rosen -> triggers probation crisis!
    # =========================================================================
    p15 = (
        "I fast-forward sixty-five hours to Monday night at 7:45 PM during the first full Act Two lighting tech "
        "dress on the St. Mark mainstage, with Martha watching from row six and Claire calling cues beside me at "
        "the tech table. When Rafael hesitates half a beat on Daniel's newly incorporated porch-light line while "
        "Martha scribbles hard in her notebook, I lean into the tech-table god-mic, hands visible, and call: "
        '"Hold on Cue Forty-Two. Rafael, you are waiting for Simone to grant permission before you cross the '
        'threshold. Do not wait for grace; take the space like you actually believe she turned the porch light '
        'off to break your neck."'
    )
    script15 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "Amber Nine washes the finished porch set in steep architectural shadow. Behind the row-ten tech table, Claire's headset mic glows green as Julian leans to the desk speaker, both hands flat beside the cue monitor.",
        "",
        "JULIAN (OVER MIC)",
        "Hold on Cue Forty-Two. Rafael, you are waiting for Simone to grant permission before you cross the threshold. Do not wait for grace; take the space like you actually believe she turned the porch light off to break your neck.",
        "",
        "Onstage, work-lamps snap up half-intensity. Rafael stops two paces from the wooden porch sill, squinting straight past the footlights toward the tech table.",
        "",
        "RAFAEL",
        "Hold on. You want me to take the space? Daniel's Saturday email shaved two full beats off my cross before Lighting even locked Cue Forty-Two.",
        f'Funny how easy it is to lecture me about timing when you and Simone walked in at nine this morning finishing each other\'s coffee orders like you already rehearsed the scene off the clock. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "electric_unforced_command -> stung_defiant_friction", "social_relational": "publicly_challenged_julian_and_simone_on_mainstage"}, "Rafael snapped under tech-week timing pressure after noticing quiet shorthand between Julian and Simone all day")}',
        "",
        "Dead quiet drops across the five-hundred-seat house. Four rows ahead of the tech table, Martha Rosen's fountain pen halts dead across her yellow pad.",
        "",
        "MARTHA",
        f'Excuse me. Did my co-lead just say off the clock? {sc("N", "rule_or_effect", "trg_martha_probation_leash", 75, {"activation_status": "active -> firing", "intensity_level": "public_tech_table_suspicion_ignited"}, "Rafael loud mainstage remark about rehearsing off the clock triggered Martha Rosen Open-Door Probation alarm", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}',
        "Claire, hold the lighting board right where it sits. Nobody touches a dimmer until somebody explains why I am hearing that phrase four days before first preview.",
        "",
        "CLAIRE (OVER HEADSET)",
        f'Holding on Cue Forty-Two, deck stand by. Martha, for the log, nobody unlocked the rehearsal loft over the weekend; building security sent me the clean keycard sheet at eight-thirty this morning. {sc("M", "person_or_agent", "npc_claire", 25, {"emotional": "weary_professional_frankness -> sharp_protective_precision"}, "Claire calmly placed the clean weekend keycard record onto the room floor")}',
        "",
        "Daniel climbs out of row seven, gripping his rolled script, eyes flicking sharply between Rafael onstage and Martha standing up in row six.",
        "",
        "DANIEL",
        f'Rafael, knock it off. I cut two beats on page sixty-four Saturday morning because the cross dragged, not because anybody held a secret rehearsal without you. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "guarded_respectful_candor -> alarmed_protective_frustration", "knowledge_gained": "Realized Rafael picked up on subtle personal shorthand between Julian and Simone"}, "Daniel stepped in to own the Saturday timing cut before Martha blew up tech")}',
        "You wanted the porch-light line in ink; I put it in ink. Do not throw kerosene into row six because a spotlight made you nervous.",
        "",
        "On the apron, Simone steps out of Amber Nine into the raw work-light, face ice-clear as she turns directly toward Rafael.",
        "",
        "SIMONE",
        f'Say the rest of it out loud, Rafael. You did not drop Cue Forty-Two because of two missing counts, and we both know it. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "grounded_warm_lucidity -> razor_public_defiance", "social_relational": "refused_to_flinch_under_public_scrutiny"}, "Simone confronted Rafael directly onstage rather than shrinking before Martha")}',
        "",
        "Martha turns slowly down the center aisle toward the tech table, stopping ten feet from Julian's chair.",
        "",
        "MARTHA",
        f'Never mind the keycard sheet, Claire. Julian, look me in the eye in front of this house. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "stunned_guarded_conviction -> cold_prosecutorial_suspicion"}, "Martha marched toward the tech table suspecting Julian breached probation over the weekend")}',
        "Did you violate my probation this weekend, yes or no?",
    ])

    beat15 = {
        "turn_metadata": {
            "beat_id": 15,
            "scene_title": "Tech Table Under Amber Nine",
            "location_id": "st_mark_mainstage",
            "in_world_timestamp": "2026-11-09T19:45:00Z",
            "in_world_day_label": "Monday, Nov 09, 2026 | 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "65 hours 30 minutes",
            "calendar_check": "Strategic time-skip +65h30m from Saturday 2026-11-07T02:15:00Z to Monday 2026-11-09T19:45:00Z (Monday night tech dress); location accurately updates to st_mark_mainstage.",
            "why_cut_here": "Pays off Rafael's 2:14 AM anxiety and ten hours of sharp mainstage observation in one brutal public eruption ('off the clock'), firing Martha's Open-Door Probation Leash right in the middle of Cue Forty-Two.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Rafael to take Cue Forty-Two fiercely; Rafael wants respect and suspects he's being sidelined by a closed duo; Martha wants immediate proof Julian did not violate probation.",
                    "what_if_they_fail": "Martha pulls the trigger on Peter Halvorsen tonight in front of the entire tech crew.",
                    "why_now": "Four days before first preview, during the first full lighting dress with Martha sitting four rows ahead of the tech table.",
                },
                "value_charge_flip": "tech_week_stability: focused -> publicly_detonated",
                "active_opposition_and_clock": "Martha marching up the center aisle with trg_martha_probation_leash firing + Rafael's bruised pride + 4 days to first preview.",
                "someone_behaves_badly": "Rafael publicly weaponizes an observant, petty jab about Julian and Simone's morning shorthand right in front of the producer to cover his own missed cue.",
            },
            "core_problem": "IS: Rafael read the quiet, relaxed parity between Julian and Simone all day and misread it as an off-the-clock rehearsal alliance shutting him out; Martha hears 'off the clock' as a direct breach of probation. SHOULD: Julian must defend both the clean legal truth and Simone's adult dignity without lying or turning manipulative.",
            "pressure_and_dilemma": "Denying everything sheepishly violates Simone's dignity and looks guilty to Martha; blowing up at Rafael fractures Act Two four days before first preview.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Untouched since Friday; Julian's hands remain cleanly visible on the tech desk.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Rafael's loud phrase 'rehearsed the scene off the clock' ignites Martha's probation trigger in front of the whole house despite Claire's clean security keycard log.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Public tech-table fire tests whether Julian holds honest adult parity without hiding behind tricks or throwing Simone under the bus.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Daniel trimmed two beats on page sixty-four Saturday",
                        "Julian and Simone walked into 9 AM call with effortless, quiet shorthand he never saw last week",
                        "His own comment just brought Martha Rosen straight out of row six",
                    ],
                    "falsely_believes": [
                        "Julian and Simone actually spent the weekend reworking Act Two timing privately behind his back",
                    ],
                    "hides": [
                        "Immediate flash of hot regret seeing how hard Martha latched onto 'off the clock,' mixed with stubborn refusal to grovel",
                    ],
                    "must_not_know": [
                        "That Julian and Simone strictly obeyed trg_offstage_parity_vow and never ran a single line over the weekend",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone thinks he just tried to sabotage Julian out of petty jealousy",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Building security logs confirm the St. Mark loft stayed locked all weekend",
                        "Rafael just publicly accused Julian and Simone of acting like they spent the weekend together off the clock",
                    ],
                    "falsely_believes": [
                        "Julian either ran secret private coaching at his apartment or crossed a romantic boundary that compromises his lead actress four days before previews",
                    ],
                    "hides": [
                        "Peter Halvorsen is already booked on a 2:10 PM Chicago flight tomorrow afternoon on standby",
                    ],
                    "must_not_know": [
                        "The exact terms of Simone's Offstage Parity Rule",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will try to lawyer his way around 'off company property' rather than answer straight",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Neither she nor Julian ran a single rehearsal line all weekend",
                        "Rafael snapped out of bruised insecurity over the Saturday cue cut and their easy morning rhythm",
                        "Martha is ten feet from Julian looking for a kill shot",
                    ],
                    "falsely_believes": [
                        "Martha has no concrete backup plan ready in the next twenty-four hours",
                    ],
                    "hides": [
                        "Blazing anger at Rafael for handing Martha ammunition when she backed his spot on Friday",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen is already scheduled to fly in from Chicago tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will refuse to lie or shrink in front of row six",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "He made the Saturday two-beat cut entirely himself without Julian or Simone",
                        "Simone invited Julian off-clock Friday at lunch, so Rafael actually smelled real smoke even if he misread it as secret rehearsal",
                    ],
                    "falsely_believes": [
                        "Martha only suspects an unauthorized weekend rehearsal, not a full personal relationship",
                    ],
                    "hides": [
                        "Sharp frustration that his own Friday warning is now exploding four days before previews",
                    ],
                    "must_not_know": [
                        "That Martha already booked Halvorsen's Tuesday flight from Chicago",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire is trying to shield the production cleanly with the keycard log",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "The St. Mark building keycard logs are 100% clean over the weekend",
                        "Greg Okafor's Equity office just emailed her headset tablet two minutes ago scheduling a surprise Wednesday 6 PM readiness inspection",
                    ],
                    "falsely_believes": [
                        "If Julian answers cleanly right now, Martha will calm down and let them finish Cue Forty-Two",
                    ],
                    "hides": [
                        "The incoming Greg Okafor Wednesday inspection email she hasn't announced yet while Martha is mid-tirade",
                    ],
                    "must_not_know": [
                        "That Halvorsen is flying in tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Claire believes Rafael instantly realized he threw a lit match onto gasoline",
                    ],
                },
            },
            "cause_and_effect": "Rafael nurses his 2:14 AM timing anxiety through ten hours of mainstage tech and observes effortless shorthand between Julian and Simone -> Because of that, he snaps publicly about 'rehearsing off the clock' when Julian calls a hold on Cue Forty-Two -> Irreversible consequence: Martha Rosen halts the lighting board and fires the Open-Door Probation audit right in the center aisle.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Whines meekly or bursts into tears over the timing cut.",
                    "original_chosen_reaction": "Fires back with razor, observational pride about their morning coffee shorthand—grounded strictly in what he actually witnessed—accidentally tripping Martha's probation wire.",
                    "new_light_reframe": "Maintains strict Fog of War while creating explosive, organic Broadway drama.",
                    "voice_fingerprint_check": "Quick, stinging, street-smart actor cadence ('shaved two full beats', 'finishing each other's coffee orders').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Piles onto Julian gleefully alongside Martha.",
                    "original_chosen_reaction": "Steps straight into the crossfire to own his Saturday cue cut and rebuke Rafael for throwing kerosene into row six.",
                    "new_light_reframe": "Pays off Daniel's earned Chunk 2 arc—he protects the play fiercely now.",
                    "voice_fingerprint_check": "Blunt playwright authority ('I put it in ink', 'throw kerosene into row six').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Freezes silently while Martha yells.",
                    "original_chosen_reaction": "Holds the lighting board calmly and drops the verified building keycard log onto the floor in one crisp sentence.",
                    "new_light_reframe": "Shows her quiet loyalty to clean facts and keeping the show alive.",
                    "voice_fingerprint_check": "Exact headset discipline ('Holding on Cue Forty-Two, deck stand by', 'clean keycard sheet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant combat clarity: the old Julian would have manipulated Rafael's guilt; the man standing at the tech table knows only direct truth holds the room.",
                    "whole_life_pressure": "Twenty union stagehands and lighting techs are sitting silent in the dark waiting on his next thirty seconds.",
                    "sensory_perceptions": {
                        "sight": "Amber Nine washing the finished wooden porch; Martha advancing up the carpeted aisle; Simone stepping into the raw work-light.",
                        "hearing": "The low hum of fifty theatrical dimmers; Martha's heels stopping on the center runner.",
                        "touch_and_kinesthetics": "Cool aluminum edge of the tech-table console under his palms.",
                        "smell": "Warm gel lamps, fresh pine lumber from the porch set, dust.",
                        "taste": "Bitter evening espresso.",
                    },
                    "triggered_memories": ["Simone's voice at 2:15 AM: 'We do not sneak around like guilty interns, and we sure as hell do not turn this apartment into backstage theater.'"],
                    "emotions": {
                        "surface_emotion": "ice_calm_command",
                        "hidden_underlying_emotion": "fierce_resolve_not_to_flinch_or_play_tricks",
                    },
                    "needs": ["Shut down the probation allegation truthfully without selling out Simone or breaking Rafael"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline spike crashing straight into cold realization that Martha heard a completely different crime than he meant.",
                    "whole_life_pressure": "Sweat cooling under his heavy woolen Act Two costume coat.",
                    "sensory_perceptions": {
                        "sight": "Simone turning on him with flat, lethal eyes; Martha's silhouette stalking toward the tech table.",
                        "hearing": "Daniel ripping into him from row seven.",
                        "touch_and_kinesthetics": "Stiff new stage boots gripping painted deck wood.",
                        "smell": "Fresh theatrical paint and hot tungsten lamps.",
                        "taste": "Salt and dry air.",
                    },
                    "triggered_memories": ["Swearing Friday morning he would never let insecurity push him back onto the sidelines."],
                    "emotions": {
                        "surface_emotion": "bristling_cornered_pride",
                        "hidden_underlying_emotion": "hot_shame_mixed_with_stubborn_fear_of_being_sidelined",
                    },
                    "needs": ["Hold his dignity onstage without lying about why he lost his rhythm"],
                    "intentions": "Stand his ground on the porch deck and meet Simone's eyes without blinking.",
                    "internal_monologue": "Damn it, I did not mean to hand Martha a loaded gun. I just watched them trade two quiet looks all morning and felt the floor tilt back toward a two-person club. Too late to swallow it now.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Zero patience left for artistic ego risking a $9.4 million Broadway opening.",
                    "whole_life_pressure": "Halvorsen's airline confirmation is sitting in her inbox ready for tomorrow at 2:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Julian standing straight at the tech table; twenty crew members listening from the dark.",
                        "hearing": "Claire citing the keycard sheet like a defense attorney.",
                        "touch_and_kinesthetics": "Cold brass rail of row ten near her knuckles.",
                        "smell": "Warm lighting dimmers and old theater plush.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Two Broadway disasters where directors slept with their leads mid-tech and turned opening week into a bloodbath."],
                    "emotions": {
                        "surface_emotion": "cold_razor_authority",
                        "hidden_underlying_emotion": "furious_frustration_that_julian_might_actually_force_her_to_use_halvorsen",
                    },
                    "needs": ["Force a clean yes-or-no answer out of Julian right now and reassert absolute producer control"],
                    "intentions": "Press Julian in front of the full room and drop the Halvorsen bomb if she smells even an ounce of evasion.",
                    "internal_monologue": "Keycard sheet means nothing if he brought her back to his loft. Four days to first preview and my co-lead is already blowing up cues over their morning coffee shorthand. Answer me straight, Julian.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective heat surging clean and sharp: nobody is putting her private life on trial in front of a lighting crew.",
                    "whole_life_pressure": "Costume collar buttoned tight under hot stage lamps.",
                    "sensory_perceptions": {
                        "sight": "Martha's back marching toward Julian; Rafael braced two yards to her right.",
                        "hearing": "Martha demanding a yes or no across the aisle.",
                        "touch_and_kinesthetics": "Warmth of the apron footlights against her shins.",
                        "smell": "Pine sawdust and theatrical haze.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing firm at 10:12 Friday when Greg offered her the green room and she refused to hide."],
                    "emotions": {
                        "surface_emotion": "fierce_collected_steel",
                        "hidden_underlying_emotion": "deep_steadiness_trusting_julian_to_hold_the_line",
                    },
                    "needs": ["Keep Rafael from hiding behind cheap hints and shut Martha down if she tries to police her private Friday night"],
                    "intentions": "Step straight to the edge of the apron the second Julian speaks.",
                    "internal_monologue": "Hold your line, Julian. Do not duck, do not spin. And Rafael is about to learn the difference between an acting note and poisoning a house.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce instinct to shield his play from blowing up ninety-six hours before paying audiences arrive.",
                    "whole_life_pressure": "Two hours behind on press-kit bio edits Martha's office demanded tonight.",
                    "sensory_perceptions": {
                        "sight": "Martha looming beside row ten; Rafael rigid onstage.",
                        "hearing": "Quiet murmur from the lighting booth upstairs.",
                        "touch_and_kinesthetics": "Rolled script tight against his thigh.",
                        "smell": "Dust and warm velvet.",
                        "taste": "Stale peppermint.",
                    },
                    "triggered_memories": ["His own Friday warning at the callboard: 'If you pull one clever game between now and Thursday preview...'"],
                    "emotions": {
                        "surface_emotion": "sharp_impatient_focus",
                        "hidden_underlying_emotion": "dread_that_halvorsen_is_walking_through_the_stage_door_after_all",
                    },
                    "needs": ["Keep Martha from firing Julian mid-tech over a misfired cue"],
                    "intentions": "Stay at the end of row seven ready to back the integrity of the rehearsal process.",
                    "internal_monologue": "Damn it, Julian, I told you Friday. Even if you broke zero union rules, smoke in a Broadway house burns just as fast as fire.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure crisis-control professionalism while sitting on Greg Okafor's fresh email.",
                    "whole_life_pressure": "Three minutes until the scheduled 8:00 PM crew meal penalty clock starts ticking.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's new subject line glowing on her tablet corner: 'Wednesday 6:00 PM Readiness Inspection.'",
                        "hearing": "Crew headsets whispering quietly in her left ear.",
                        "touch_and_kinesthetics": "Warm headset band across her crown.",
                        "smell": "Warm electronics and coffee.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Holding a frantic Broadway tech together with nothing but a stopwatch and three calm sentences."],
                    "emotions": {
                        "surface_emotion": "cool_unflappable_command",
                        "hidden_underlying_emotion": "acute_urgency_to_deliver_gregs_email_before_martha_explodes",
                    },
                    "needs": ["Keep the crew from hitting meal penalty and brief Martha and Julian on Greg's Wednesday inspection"],
                    "intentions": "Wait for Julian's direct answer to Martha, then put Greg's Wednesday notice on the table cleanly.",
                    "internal_monologue": "Hold the board, hold the crew, and brace everyone for Greg's Wednesday 6 PM surprise check. Breathe, Claire.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script15},
        "player_handoff": {
            "active_dilemma": "Rafael just dropped 'off the clock' into a five-hundred-seat house mid-tech, firing Martha's Open-Door Probation Leash right in front of the crew as Martha demands a yes-or-no answer ten feet from your tech table.",
            "prompt": "How do you answer Martha and confront Rafael before the room fractures?",
        },
    }

    # =========================================================================
    # BEAT 16: Mon Nov 9, 2026 - 19:52:00 UTC (+7 minutes — CHUNK 2 CLIFFHANGER!)
    # Clean truth in the aisle, Simone claims her adult autonomy publicly,
    # Rafael confesses his real fear, Claire drops Greg's Wednesday inspection,
    # and Martha reveals Peter Halvorsen flies in tomorrow afternoon!
    # =========================================================================
    p16 = (
        "I switch off the tech-table god-mic, step cleanly out into the center aisle under full house "
        "work-lights so Martha, Claire, Daniel, Rafael, and Simone all hear every syllable, and say: "
        '"Let us kill the rumor in thirty seconds, Martha. Simone and I did not run a single page off the '
        'clock this weekend. If Rafael wants to test whether he belongs on that porch mark with her, he can '
        'test it on Cue Forty-Two right now instead of pitching gossip to row six."'
    )
    script16 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "Julian flips the desk mic dark and steps cleanly into the center aisle under full house work-lights.",
        "",
        "JULIAN",
        "Let us kill the rumor in thirty seconds, Martha. Simone and I did not run a single page off the clock this weekend. If Rafael wants to test whether he belongs on that porch mark with her, he can test it on Cue Forty-Two right now instead of pitching gossip to row six.",
        "",
        "Martha stops two feet shy of Julian, eyes sharp and unblinking.",
        "",
        "MARTHA",
        "Cute phrasing, Julian. You did not run a single page. Fine.",
        "Now answer the half you skipped. Did you turn my lead actress into a private weekend complication ninety-six hours before first preview?",
        "",
        "Before Julian can draw breath, boots strike solid wood onstage. Simone walks straight to the edge of the apron, staring down into the center aisle without yielding an inch.",
        "",
        "SIMONE",
        f'Stop talking about me in the third person like a fragile chandelier, Martha. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "razor_public_defiance -> incandescent_unapologetic_autonomy", "social_relational": "claimed_public_adult_independence_before_producer_and_company"}, "Simone openly shut down Martha attempt to police her private off-clock adult life")}',
        "My Friday night off union property does not belong in your folio, and nobody coached me a single syllable. If I miss a mark Thursday night, fire me. Until then, keep your eyes on the stage.",
        "",
        "She pivots cleanly toward Rafael beside the porch doorframe, voice dropping cold and exact.",
        "",
        "SIMONE",
        "And you. You stood next to me under bare fluorescents Friday and earned every line you speak. Do not cheapen yourself by throwing poison into the aisle because you panicked over two counts.",
        "",
        "Rafael stares back at her for three hard seconds. His shoulders drop half an inch, voice coming out lower, stripped of bravado.",
        "",
        "RAFAEL",
        f'Fine. You want the ugly version, Simone? Take it. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "stung_defiant_friction -> raw_stripped_honesty", "social_relational": "confessed_fear_of_being_sidelined_without_faking_apology"}, "Rafael dropped his defensive jab and spoke the honest fear behind his missed cue")}',
        "I watched the two of you trade one look at nine o'clock call and thought I was right back to being the coat rack holding the door open for your duet. That was on me. Reset Cue Forty-Two, Claire.",
        "",
        "Claire removes one ear of her headset, tapping the glowing screen on her tech desk.",
        "",
        "CLAIRE",
        f'Before we reset anything, everybody needs two facts on the table. First, crew meal penalty hits in eight minutes. {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "probationary_compliance -> wednesday_surprise_inspection_live", "external_stance": "equity_readiness_inspection_wednesday_1800"}, "Claire announced Greg Okafor surprise Wednesday 6 PM Equity readiness inspection")}',
        "Second, Greg Okafor's office just emailed two minutes ago. Actors Equity is running an unannounced First-Preview Eve Readiness Inspection right here Wednesday at six sharp.",
        "",
        "Martha Rosen lets a slow, humorless breath slip through her nose. She looks once at Simone on the apron, once at Daniel standing frozen in row seven, and straight back into Julian's face.",
        "",
        "MARTHA",
        f'Good timing, Claire. Because I already booked Peter Halvorsen on the two-ten flight out of Chicago tomorrow afternoon to consult on tech transitions. {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "cold_prosecutorial_suspicion -> ruthless_contingency_command", "social_relational": "deployed_halvorsen_as_live_on_site_threat"}, "Martha revealed Peter Halvorsen arrives tomorrow afternoon ahead of Greg Wednesday inspection")}',
        f'You keep your chair as long as this room stays spotless through Greg\'s inspection Wednesday night, Julian. One more flare-up, onstage or off, and Halvorsen sits behind that tech desk Thursday morning. Break for meal, Claire; we run Act Two clean at nine. {sc("N", "rule_or_effect", "trg_martha_probation_leash", 50, {"activation_status": "active", "intensity_level": "halvorsen_arriving_tuesday_1410_and_equity_wednesday_1800"}, "Martha escalated Open-Door Probation with Halvorsen physically arriving Tuesday afternoon", trigger_id="trg_martha_probation_leash", targets=["pc_julian", "npc_claire", "npc_martha"])}',
    ])

    beat16 = {
        "turn_metadata": {
            "beat_id": 16,
            "scene_title": "The Tech-Table Audit",
            "location_id": "st_mark_mainstage",
            "in_world_timestamp": "2026-11-09T19:52:00Z",
            "in_world_day_label": "Monday, Nov 09, 2026 | 7:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from 19:45:00Z to 19:52:00Z (Monday night tech dress, 8 minutes before 8:00 PM crew meal penalty); spatial continuity matches mainstage.",
            "why_cut_here": "Delivers a crackling Chunk 2 cliffhanger: Julian holds clean truth without tricks, Simone claims full public adult autonomy, Rafael confesses his real fear honestly, Claire drops Greg Okafor's Wednesday 6 PM Equity inspection, and Martha drops the nuclear reveal that Peter Halvorsen lands from Chicago tomorrow afternoon.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to shut down gossip and get back to Cue Forty-Two; Simone wants Martha out of her private life and Rafael back on his craft; Martha wants absolute control before $9.4 million opens Thursday.",
                    "what_if_they_fail": "Peter Halvorsen literally walks into the St. Mark tomorrow afternoon and takes Julian's chair before Thursday's first preview.",
                    "why_now": "Eight minutes before crew meal break, with Greg's Wednesday 6 PM inspection and Halvorsen's Tuesday 2:10 PM flight converging simultaneously.",
                },
                "value_charge_flip": "julian_control_of_tech_week: hanging_by_thread -> shadow_director_physically_inbound",
                "active_opposition_and_clock": "Peter Halvorsen landing Tuesday at 2:10 PM + Greg Okafor's Equity Readiness Inspection Wednesday at 6:00 PM + First Preview Thursday night + 9:00 PM Act Two clean run tonight.",
                "someone_behaves_badly": "Martha reveals she already booked Peter Halvorsen's flight behind both Julian's and Daniel's backs and calls him a 'tech transition consultant' in front of the entire company.",
            },
            "core_problem": "IS: Julian and Simone stood firm on pure adult honesty without a single parlor game, yet Martha's institutional machinery escalates anyway by importing a live replacement director onto the premises. SHOULD: Julian must now navigate a live shadow director, an Equity inspection, and a freshly raw co-star without relapsing into manipulative games.",
            "pressure_and_dilemma": "If Julian lets Halvorsen rattle him into reaching back for brass-lighter games or defensive control, he breaks both Martha's probation and Simone's Offstage Parity Rule; if he stays too passive, Halvorsen quietly absorbs the tech table by Wednesday night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "active_latent",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Remains dormant and untouched in Julian's coat; Simone's public fire came 100% from her own adult choice.",
                },
                {
                    "trigger_id": "trg_martha_probation_leash",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Escalates to maximum tension: Martha keeps Julian in the chair tonight only under the literal shadow of Peter Halvorsen landing Tuesday 2:10 PM and Greg Okafor inspecting Wednesday 6:00 PM.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian passed the public pressure test cleanly without dodging behind craft or denying Simone's agency, strengthening their parity even as external peril spikes.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian did not lie, shrink, or throw her under the bus when Martha pressed him",
                        "Rafael admitted his real fear of feeling sidelined like a coat rack",
                        "Greg Okafor is inspecting Wednesday at 6:00 PM and Peter Halvorsen flies in tomorrow at 2:10 PM",
                    ],
                    "falsely_believes": [
                        "Martha only booked Halvorsen after Rafael's outburst tonight, rather than keeping him on standby since Friday",
                    ],
                    "hides": [
                        "Fierce pride in how cleanly both she and Julian stood in the work-lights, paired with razor anger at Martha bringing Halvorsen into the building",
                    ],
                    "must_not_know": [
                        "What private note Martha plans to give Peter Halvorsen when his cab reaches 44th Street tomorrow",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel is furious enough about Halvorsen arriving tomorrow to finally become Julian's fiercest ally in the house",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Simone refused to excuse his jab yet acknowledged he earned his place Friday",
                        "His outburst brought Martha's threat into the open: Peter Halvorsen lands tomorrow afternoon and Equity inspects Wednesday",
                    ],
                    "falsely_believes": [
                        "Martha booked Halvorsen purely because of his Cue Forty-Two remark",
                    ],
                    "hides": [
                        "Deep, sober guilt that his jealousy may have just invited the exact director who would cut his Act Two spine",
                    ],
                    "must_not_know": [
                        "That Martha put Halvorsen on standby Friday morning before she even saw Act Two",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian has every reason to freeze him out at nine o'clock unless Rafael proves himself on the floor tonight",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Peter Halvorsen is landing from Chicago tomorrow at 2:10 PM to 'consult' on his premiere without his consent",
                        "Greg Okafor arrives Wednesday at 6:00 PM for a readiness inspection",
                        "Simone and Julian openly refused to hide or lie in the aisle",
                    ],
                    "falsely_believes": [
                        "Martha legally can let Halvorsen rewrite stage blocking without touching Daniel's dialogue under Dramatists Guild rules",
                    ],
                    "hides": [
                        "Cold, incandescent fury at Martha Rosen for inviting Peter Halvorsen anywhere near his play",
                    ],
                    "must_not_know": [
                        "Whether Halvorsen has already been sent a copy of the yellow cut pages",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian is the only person in New York who can make Act Two untouchable enough tonight at nine to humiliate Martha's backup plan",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Simone is fiercely independent and will not be intimidated by producer pressure",
                        "Rafael owned his jealousy cleanly rather than filing a new union grievance",
                        "Greg Okafor inspects Wednesday at 6:00 PM and Halvorsen lands tomorrow at 2:10 PM",
                    ],
                    "falsely_believes": [
                        "Putting Halvorsen physically in the back row Tuesday afternoon will force Julian and the cast into airtight commercial discipline",
                    ],
                    "hides": [
                        "Quiet unease at the sheer steel in Simone's voice when she told Martha to keep her eyes on the stage",
                    ],
                    "must_not_know": [
                        "That Daniel is already mentally drafting a Dramatists Guild objection if Halvorsen touches one comma",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will now focus purely on surviving Wednesday's inspection rather than risking another off-script move",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Meal break runs 7:52 PM to 9:00 PM sharp, followed by a high-stakes clean Act Two run",
                        "Peter Halvorsen arrives Tuesday afternoon and Greg Okafor inspects Wednesday at 6:00 PM",
                    ],
                    "falsely_believes": [
                        "The next sixty-eight minutes of meal break will let tempers cool cleanly",
                    ],
                    "hides": [
                        "Quiet dread at managing a tech table with two rival directors in the same auditorium tomorrow",
                    ],
                    "must_not_know": [
                        "What Daniel intends to say to Julian during the meal break",
                    ],
                    "nested_tom": [
                        "Claire believes Rafael genuinely wants to make good on the floor at nine o'clock",
                    ],
                },
            },
            "cause_and_effect": "Julian answers cleanly in the center aisle without tricks -> Because of that, Simone claims full public adult autonomy and Rafael drops his bravado to admit his real fear -> Irreversible consequence: Claire announces Greg Okafor's surprise Wednesday 6 PM Equity inspection, and Martha reveals Peter Halvorsen flies in from Chicago tomorrow at 2:10 PM to shadow the tech table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Stays silent backstage letting Julian defend her honor.",
                    "original_chosen_reaction": "Walks straight to the apron edge, forbids Martha from talking about her like a 'fragile chandelier,' and calls Rafael back to his own craft pride.",
                    "new_light_reframe": "Cements Simone as a towering Broadway lead who refuses to be managed by either director or producer.",
                    "voice_fingerprint_check": "Blazing, crisp stage command ('fragile chandelier', 'fire me', 'throwing poison into the aisle').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Doubles down into a cartoon villain or collapses into weeping apologies.",
                    "original_chosen_reaction": "Owns the ugly truth in three bare sentences—he panicked about turning back into a 'coat rack'—and calls for Cue Forty-Two to be reset.",
                    "new_light_reframe": "Turns a potential melodrama derailment into raw, playable dramatic fuel for Act Two.",
                    "voice_fingerprint_check": "Blunt, unpolished actor candor ('You want the ugly version', 'Reset Cue Forty-Two').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Backs down humbly when Simone stands up to her.",
                    "original_chosen_reaction": "Absorbs Simone's fire without blinking and calmly drops the pre-booked Peter Halvorsen flight onto the floor right on top of Greg's Wednesday inspection.",
                    "new_light_reframe": "Raises Chunk 3's stakes into a true pressure cooker.",
                    "voice_fingerprint_check": "Shark-calm logistical menace ('two-ten flight out of Chicago', 'consult on tech transitions', 'Break for meal, Claire').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "No panic, only razor exhilaration: Martha just put her shadow director on a plane, Equity arrives Wednesday, and for the first time the entire company—Simone, Daniel, even a chastened Rafael—stands on real ground.",
                    "whole_life_pressure": "Sixty-eight minutes until the 9:00 PM clean Act Two tech run in front of Martha.",
                    "sensory_perceptions": {
                        "sight": "Martha turning back toward the lobby doors; Simone steady at the apron lip; Daniel standing rigid in row seven.",
                        "hearing": "Crew headsets clicking off for meal break; house work-lights humming overhead.",
                        "touch_and_kinesthetics": "Warmth lingering in his chest despite the cool auditorium air.",
                        "smell": "Stage lumber, hot lamps, faint coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["The brass lighter still sitting cold and unused inside his coat pocket."],
                    "emotions": {
                        "surface_emotion": "razor_quiet_command",
                        "hidden_underlying_emotion": "fierce_gratitude_and_tactical_readiness",
                    },
                    "needs": ["Use the 68-minute meal break to unify Rafael and Daniel before 9:00 PM and plan how to neutralize Halvorsen tomorrow without violating probation or parity"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, blazing steadiness—Julian stood in the aisle and didn't play a single trick, and now Martha brought Halvorsen to the door.",
                    "whole_life_pressure": "Needs a hot meal and twenty minutes off her heels before 9:00 PM run-through.",
                    "sensory_perceptions": {
                        "sight": "Julian standing unbowed in the center aisle; Rafael stepping quietly toward the wing stairs.",
                        "hearing": "Martha calling meal break like she owns the clock.",
                        "touch_and_kinesthetics": "Wood apron edge solid beneath her toes.",
                        "smell": "Theatrical paint and dust.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Swearing to herself Friday morning that Halvorsen would never direct a frame of her Act Two."],
                    "emotions": {
                        "surface_emotion": "cool_unyielding_fire",
                        "hidden_underlying_emotion": "fierce_partnership_with_julian",
                    },
                    "needs": ["Hold her ground with Julian during meal break and crush the 9:00 PM Act Two run so clean Martha looks foolish tomorrow"],
                    "intentions": "Step down the apron stairs toward the house aisle once Martha clears the lobby doors.",
                    "internal_monologue": "Halvorsen at two-ten tomorrow and Greg Okafor Wednesday at six. Fine. Bring the whole circus. We did not blink in the aisle, Rafael finally told the truth, and at nine o'clock we are going to pin Act Two to the back wall.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Humbled, sharp focus replacing bruised paranoia.",
                    "whole_life_pressure": "Stomach knotting—he has sixty minutes to eat something and reset his head before 9:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Daniel glaring toward the lobby doors after Martha; Julian steady in the center aisle.",
                        "hearing": "Stagehands dropping tool belts for meal break.",
                        "touch_and_kinesthetics": "Heavy wool costume coat feeling suddenly suffocating; he unbuttons the collar.",
                        "smell": "Sweat, wool, pine.",
                        "taste": "Bitter dry mouth.",
                    },
                    "triggered_memories": ["Julian defending his verbatim honesty Friday morning without a shred of spite."],
                    "emotions": {
                        "surface_emotion": "sober_squared_focus",
                        "hidden_underlying_emotion": "fierce_determination_to_make_amends_onstage_at_nine",
                    },
                    "needs": ["Clear the air with Julian and Simone in two honest sentences and nail Cue Forty-Two at nine"],
                    "intentions": "Walk down the stage-right steps toward the aisle rather than hiding in the dressing room.",
                    "internal_monologue": "Halvorsen lands tomorrow afternoon because I opened my mouth in front of row six. No excuses. Go look Julian in the eye, eat a sandwich, and give them the porch cross of my life at nine.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Every last remnant of hostility toward Julian just pivoted straight onto Martha Rosen.",
                    "whole_life_pressure": "Has to call his Dramatists Guild rep during the meal break to verify his approval rights over replacement directors.",
                    "sensory_perceptions": {
                        "sight": "Martha's charcoal coat disappearing through the auditorium double doors.",
                        "hearing": "Claire logging the 7:52 PM meal call cleanly.",
                        "touch_and_kinesthetics": "Rolled script gripped tight enough to crease the cover.",
                        "smell": "Dust and warm theater plush.",
                        "taste": "Sharp peppermint.",
                    },
                    "triggered_memories": ["Peter Halvorsen taking a red marker to his third act in Chicago without asking permission."],
                    "emotions": {
                        "surface_emotion": "cold_dangerous_calm",
                        "hidden_underlying_emotion": "total_protective_resolve_over_his_play",
                    },
                    "needs": ["Talk to Julian right now before meal break scatters everyone and prepare a Dramatists Guild firewall against Halvorsen"],
                    "intentions": "Step up to Julian in the center aisle the second Martha's doors click shut.",
                    "internal_monologue": "Tech transition consultant. Right. Peter Halvorsen does not get within twenty feet of my yellow pages while I still hold Guild approval. Julian and I are about to have a very short, very useful dinner.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cool satisfaction that she retook the psychological high ground in front of the entire company.",
                    "whole_life_pressure": "Needs to text Halvorsen confirming his car service from LaGuardia tomorrow at 2:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Empty velvet lobby beyond the heavy oak auditorium doors.",
                        "hearing": "Quiet murmur rising behind her as the doors swing shut.",
                        "touch_and_kinesthetics": "Warm phone vibrating softly in her overcoat pocket.",
                        "smell": "Polished lobby brass and cold avenue air.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Every tough producer move she ever made that hurt feelings on Tuesday and won Tonys in June."],
                    "emotions": {
                        "surface_emotion": "unruffled_executive_command",
                        "hidden_underlying_emotion": "sharp_curiosity_to_see_whether_this_pressure_forges_or_breaks_julian",
                    },
                    "needs": ["Grab a quiet dinner down the block and return at 8:55 PM sharp for the clean Act Two run"],
                    "intentions": "Confirm Halvorsen's car, let Julian sweat for sixty-eight minutes, and judge 9:00 PM without mercy.",
                    "internal_monologue": "Simone has fire, I will give her that. Now let us see if Julian Kaczmarek can hold a five-hundred-seat house together with Halvorsen landing tomorrow and Greg Okafor walking in Wednesday.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure veteran steadiness keeping the clock clean amid four colliding egos.",
                    "whole_life_pressure": "Needs to scarf down half a turkey sandwich at the tech desk while updating Cue Forty-Two notes.",
                    "sensory_perceptions": {
                        "sight": "Green LED clock reading 19:52; Daniel already moving toward Julian in the aisle.",
                        "hearing": "Stagehands filing briskly out the stage door for dinner.",
                        "touch_and_kinesthetics": "Headset sliding off her ears onto the console.",
                        "smell": "Warm electronics and dust.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["The wildest tech week of her career in 2022—which turned into a three-year sold-out run."],
                    "emotions": {
                        "surface_emotion": "dry_practical_focus",
                        "hidden_underlying_emotion": "quiet_admiration_that_nobody_lied_in_that_aisle",
                    },
                    "needs": ["Reset Cue Forty-Two cleanly with Lighting by 8:50 PM and prep spotless logs for Greg Okafor Wednesday"],
                    "intentions": "Let Julian, Simone, Daniel, and Rafael sort out the meal break while she confirms lighting focus.",
                    "internal_monologue": "Halvorsen tomorrow, Equity Wednesday, first preview Thursday. At least nobody is faking polite anymore. Eight-fifty sharp, people.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script16},
        "player_handoff": {
            "active_dilemma": "You held the line in the center aisle without tricks, Simone claimed her public autonomy, and Rafael owned his fear; now Martha has revealed Peter Halvorsen lands from Chicago tomorrow at 2:10 PM, Greg Okafor inspects Wednesday at 6:00 PM, and you have a 68-minute meal break before running Act Two clean at 9:00 PM.",
            "prompt": "How do you spend the 68-minute meal break with Daniel, Rafael, and Simone before the 9:00 PM run?",
        },
    }

    return [
        (p9, beat9),
        (p10, beat10),
        (p11, beat11),
        (p12, beat12),
        (p13, beat13),
        (p14, beat14),
        (p15, beat15),
        (p16, beat16),
    ]


def main() -> None:
    engine = ensure_chunk_01_checkpoint()
    beats = build_chunk_02_beats()

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(f"Building Chunk 2 (Beats 9-16) for {engine.title} from checkpoint beat_count={engine.beat_count}...")
    for offset, (player_input, beat_json) in enumerate(beats, start=9):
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

    assert engine.beat_count == 16, f"Expected 16 cumulative beats, got {engine.beat_count}"

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=3,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_03_handoff.md",
    )

    chunk2_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_02_beats": len(beats),
        "chunk_02_errors": total_errors,
        "chunk_02_warnings": total_warnings,
        "chunk_02_visible_words": chunk2_words,
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "chunk_02_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 02 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
