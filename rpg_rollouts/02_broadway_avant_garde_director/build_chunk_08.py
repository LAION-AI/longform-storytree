#!/usr/bin/env python3
"""Build Chunk 8 (Beats 81-96, Season 2 Act II: Sloane Square & Winter Quarters)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 7 checkpoint (beat_count == 80,
running build_chunk_07.py first if needed), advances 16 sequential HBO-grade beats
(Beats 81-96) with monotonic ISO timestamps, validates every beat via validate_beat()
asserting 0 errors, 0 warnings, 350-500 visible words, and >=80% dialogue discipline,
folds all inline W/M/N state changes and conditional triggers, plants 2 intricate
Season 2 Act II triggers (trg_winter_quarters_no_ghosts_protocol and
trg_january_bridge_cure_compact), collides active triggers live, weaves Season 1->2
distant callbacks, delivers 2 earned consensual adult intimacy + dawn aftermath pairs,
culminates in a costly Season 2 Midpoint Reversal at Beat 96, appends a ~140-word
Chunk 8 chronicle summary to engine.arc_summaries, and exports:
  - world_state.json (96 cumulative beats)
  - beats.jsonl (96 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 96 beats, zero em-dashes)
  - benchmark_qa.jsonl (multi-hop, trigger-collision, and Season 1->2 distant-callback QA)
  - chunk_09_handoff.md (handoff pack for Beats 97-112)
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
CHUNK7_SCRIPT = OUT_DIR / "build_chunk_07.py"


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


def ensure_chunk_07_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-80 Chunk 7 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 80:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 7 checkpoint (Beats 1-80) first...")
        subprocess.run([sys.executable, str(CHUNK7_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 80, f"Expected Chunk 7 checkpoint at beat_count==80, got {engine.beat_count}"
    return engine


def build_chunk_08_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 81-84: Answering Hannah Doyle, Nadia's Zero-Embargo Rehearsal, Grove Street Parity & Intimacy #1, Dawn Aftermath."""

    # =========================================================================
    # BEAT 81: Wed Dec 16, 2026 - 17:22:00Z (+7 minutes)
    # St. Mark Mezzanine Lounge. Direct payoff of Beat 80's cliffhanger.
    # Julian answers Hannah Doyle's London text cleanly without varnish;
    # Tessa locks Monday 2:30 PM on Royal Court's empty downstairs stage;
    # Daniel hands over the stamped 22-page Winter Quarters packet.
    # =========================================================================
    p81 = (
        "Seven minutes after reading Hannah Doyle's blinking ultimatum aloud across St. Mark's mezzanine walnut table, "
        "I type six plain words straight into the reply line without asking Martha for talking points or softening "
        "a single syllable, hit send, and lay the lit screen face-up beside Daniel's twenty-two yellow pages of "
        "Winter Quarters so Tessa, Martha, Daniel, and Simone see the exact answer together: "
        '"Sent: Yes. Monday, alone, your terms. No producer, no publicist, no pre-written apologies. Tessa, book '
        'Sloane Square downstairs for Monday at two-thirty London time and tell Gareth Price at Equity UK the '
        'doors stay unlocked the second we finish Scene One. Daniel, print me a clean bound copy of those '
        'twenty-two pages without a single margin note so Hannah hears your text, not my framing. Martha, I am '
        'right here for Nadia Osei tomorrow afternoon, and Saturday night belongs to Grove Street before I board '
        'Sunday."'
    )
    script81 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "Snow clicks steadily against tall arched glass. Julian lays his phone face-up beside Daniel's yellow manuscript pages as a crisp blue delivery stamp appears under his six-word reply.",
        "",
        "JULIAN",
        f"""Sent: Yes. Monday, alone, your terms. No producer, no publicist, no pre-written apologies. Tessa, book Sloane Square downstairs for Monday at two-thirty London time and tell Gareth Price at Equity UK the doors stay unlocked the second we finish Scene One. Daniel, print me a clean bound copy of those twenty-two pages without a single margin note so Hannah hears your text, not my framing. Martha, I am right here for Nadia Osei tomorrow afternoon, and Saturday night belongs to Grove Street before I board Sunday. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "razor_focused -> unadorned_transatlantic_commitment", "knowledge_gained": "Accepted Hannah Doyle's solo Monday 2:30 PM empty-stage reading of Winter Quarters in Sloane Square with zero producer or press insulation"}, "Julian accepted Hannah Doyle's solo Monday empty-stage ultimatum openly before Tessa, Martha, Daniel, and Simone")}""",
        "",
        "Tessa Byrne lets out one brisk, satisfied exhale, tapping her own phone screen as Hannah's immediate two-word confirmation chimes across the wood.",
        "",
        "TESSA",
        f"""Hannah just replied 'Two-thirty downstairs. Bring pencils, not lawyers.' I will call my board chair from the cab to Midtown and put Equity UK deputy Gareth Price on notice for Monday five o'clock. {sc("M", "person_or_agent", "npc_tessa", 25, {"emotional": "audacious_institutional_gambit -> crisp_operational_command", "knowledge_gained": "Confirmed Hannah Doyle locked Monday 2:30 PM downstairs at Royal Court with Equity UK deputy Gareth Price notified for 5 PM board review"}, "Tessa locked Royal Court's Monday afternoon empty-stage reading and 5 PM board chair briefing")}""",
        "One fair warning before I fly back Friday morning, Julian: Alistair Finch thinks Clause Fourteen bought him six quiet months. The moment he smells Winter Quarters moving onto Sloane Square's slate, he will stop being charming.",
        "",
        "Daniel squares the twenty-two yellow pages briskly and taps the Dramatists Guild date stamp on the top corner.",
        "",
        "DANIEL",
        f"""Let Alistair read every legal clause he owns on The Glass Porch. Winter Quarters started on two yellow sheets on Row Four Seat One twenty-four days ago, long after Arthur Lindholm tore up his London check. You will have a clean, unmarked copy in your bag before Thursday matinee. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "fierce_visionary_clarity -> steady_protective_authorship"}, "Daniel affirmed Winter Quarters' clean post-Lindholm Dramatists Guild provenance")}""",
        "",
        "Martha closes Arthur Lindholm's heavy Season One binder with a sharp snap, sliding it completely off the walnut table.",
        "",
        "MARTHA",
        "Fine. Go win London with Daniel's new ink while I hold Forty-Fourth Street above ninety-two percent. Just do not underestimate Nadia Osei walking in here at one-thirty tomorrow afternoon; if Naomi wobbles once on tape, Alistair gets his headline back before your plane leaves JFK.",
        "",
        "Simone reaches across the table to pick up her wool scarf, her dark eyes steady and wry on Julian.",
        "",
        "SIMONE",
        "Naomi will not wobble tomorrow, Martha, and neither will Rafael. As for Saturday night on Grove Street, Julian, keep your boarding pass in your coat pocket and leave London outside my front door.",
        "",
        "Tessa pulls her navy coat straight over her shoulders and nods once toward the stairs.",
        "",
        "TESSA",
        "Monday at two-thirty in Sloane Square, Julian. Do not keep Hannah waiting.",
    ])

    beat81 = {
        "turn_metadata": {
            "beat_id": 81,
            "scene_title": "Six Words to Sloane Square",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-16T17:22:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 | 5:22 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Beat 80 (Wednesday Dec 16 17:15:00Z) inside St. Mark's mezzanine lounge.",
            "why_cut_here": "Pays off Beat 80's live cursor cliffhanger immediately: Julian commits cleanly to Monday's solo London reckoning on Hannah's terms, Tessa introduces Equity UK deputy Gareth Price for Monday's 5 PM board track, Daniel anchors Winter Quarters' Beat 64 Guild provenance, and Simone draws a crisp Offstage Parity boundary for Saturday night.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to lock Hannah's Monday reading cleanly without lawyer armor; Tessa wants Royal Court's Monday board schedule airtight before Finch hears; Martha wants Thursday's NYT rehearsal protected.",
                    "what_if_they_fail": "Hesitation loses Hannah Doyle and hands Spring 2027 London completely to Alistair Finch's Duke of York's run.",
                    "why_now": "Hannah's text has been waiting seven minutes live on Julian's phone.",
                },
                "value_charge_flip": "transatlantic_leap: hesitant_threshold -> committed_point_of_no_return",
                "active_opposition_and_clock": "Thursday 1:30 PM Nadia Osei open rehearsal + Monday 2:30 PM London empty-stage test + Alistair Finch's incoming retaliation.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Committing to Monday's solo London reading puts Julian across an ocean from St. Mark's winter floor and Simone's Montreal prep. SHOULD: Re-entering London requires facing 2023's ghost completely unarmed.",
            "pressure_and_dilemma": "Flying alone without Martha or press strips Julian of every institutional shield right before Nadia Osei's Thursday test and Finch's inevitable London counterstrike.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone explicitly claims Saturday night on Grove Street as London-free adult ground before Sunday's flight.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Locks the Season 2 Act II split: Martha/Naomi/Rafael hold 92% on 44th Street while Julian and Daniel pivot London to Winter Quarters.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Faces tomorrow's 1:30 PM zero-embargo New York Times open rehearsal with Nadia Osei.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Advances directly into Monday's 2:30 PM empty-stage reading and 5:00 PM Equity UK deputy Gareth Price board review.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Julian accepted Hannah's Monday 2:30 PM solo empty-stage reading without producer or press insulation",
                        "Hannah confirmed immediately: 'Two-thirty downstairs. Bring pencils, not lawyers'",
                        "Daniel's 22 pages of Winter Quarters carry a post-Lindholm Dramatists Guild date stamp",
                    ],
                    "falsely_believes": [
                        "Alistair Finch cannot touch Winter Quarters legally because Clause 14 covers only The Glass Porch",
                    ],
                    "hides": [
                        "Quiet concern over two conservative Royal Court board trustees who still dine with Alistair Finch in Mayfair",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Zurich syndicate is already scanning Royal Court's private spring co-production guarantee fund",
                    ],
                    "nested_tom": [
                        "Tessa believes Hannah would never lock Monday 2:30 PM unless she genuinely intends to test whether Julian has changed",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian asked for a completely unmarked bound copy of Winter Quarters so Hannah reads his text unframed",
                        "Tessa is briefing Royal Court's chair tonight for a Monday 5 PM board track",
                    ],
                    "falsely_believes": [
                        "Clause 14 has zero legal reach onto Winter Quarters and Finch will simply complain to the press",
                    ],
                    "hides": [
                        "Fierce creative adrenaline realizing Hannah Doyle is about to speak his brand-new Scene One aloud on Sloane Square's floor",
                    ],
                    "must_not_know": [
                        "That Finch's London solicitors are already preparing a derivative-work cease-and-desist letter targeting his Brooklyn drafts",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian's refusal to pencil director notes onto the script proves he learned the real lesson of November",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Julian flies solo to London Sunday night for Monday's 2:30 PM reading with Hannah Doyle",
                        "Saturday night on Grove Street is reserved strictly off-clock before Heathrow",
                    ],
                    "falsely_believes": [
                        "Her Montreal snow-location schedule will stay cleanly in early March",
                    ],
                    "hides": [
                        "A quiet flicker of curiosity about what Hannah Doyle will look like standing across an empty London stage from Julian",
                    ],
                    "must_not_know": [
                        "That Katrin Lindstrom's Montreal line producer is about to ask for a 3-day January snow-test week",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will keep his word and leave his London logistics outside Grove Street Saturday night",
                    ],
                },
            },
            "cause_and_effect": "Hannah Doyle issued her Beat 80 empty-stage ultimatum -> Because of that, Julian sends six plain words accepting her terms without producer or press shields -> Irreversible consequence: Monday 2:30 PM in Sloane Square is locked on Royal Court's calendar, putting Gareth Price and the board on notice.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa",
                    "obvious_cliche_reaction": "Celebrates triumphantly that Finch is defeated.",
                    "original_chosen_reaction": "Books Monday 2:30 PM and warns crisply that Alistair Finch will stop being charming the moment he smells Winter Quarters.",
                    "new_light_reframe": "Establishes grounded London institutional stakes and foreshadows Finch's sharp counterstrike.",
                    "voice_fingerprint_check": "Dry, unsentimental British artistic-director cadence ('Bring pencils, not lawyers').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Offers a tearful airport-style pep talk.",
                    "original_chosen_reaction": "Defends Naomi calmly to Martha, then claims Saturday night at Grove Street cleanly without a shred of clinginess.",
                    "new_light_reframe": "Reinforces adult parity and sets up Beat 83's grounded emotional closeness.",
                    "voice_fingerprint_check": "Crisp, grounded West Village restraint ('leave London outside my front door').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean adrenaline steadied by deliberate refusal to rehearse defensive speeches before Monday.",
                    "whole_life_pressure": "Needs to book a Sunday night Heathrow flight while keeping Thursday's NYT rehearsal spotless.",
                    "sensory_perceptions": {
                        "sight": "Blue delivery tick glowing under his six-word reply beside yellow rag pages.",
                        "hearing": "The sharp snap of Martha closing Arthur Lindholm's Season One binder.",
                        "touch_and_kinesthetics": "Warm walnut rim under his fingertips; ordinary brass key resting quiet in his pocket.",
                        "smell": "Coffee, damp wool coats, old binder glue.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in Ninth Avenue rain listening to Hannah Doyle refuse cheap forgiveness."],
                    "emotions": {
                        "surface_emotion": "steady_unvarnished_commitment",
                        "hidden_underlying_emotion": "sharp_quiet_nerve_facing_donmar_ghosts_alone",
                    },
                    "needs": ["Keep Thursday's open rehearsal honest and fly Sunday with zero illusions"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional agility balancing artistic risk against conservative London trustees.",
                    "whole_life_pressure": "Cab waiting outside on 44th Street in slush; overnight Heathrow flight Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Hannah's brisk six-word reply lighting her phone screen.",
                        "hearing": "Snow tapping against St. Mark's tall arched glass.",
                        "touch_and_kinesthetics": "Heavy navy wool collar pulled snug against her neck.",
                        "smell": "Wet pavement drifting up the lobby stairs.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Watching Royal Court survive a hostile West End commercial squeeze in 2018 by premiering an unknown play overnight."],
                    "emotions": {
                        "surface_emotion": "brisk_tactical_satisfaction",
                        "hidden_underlying_emotion": "alert_watchfulness_over_her_own_board_chair_and_finch",
                    },
                    "needs": ["Lock Sloane Square downstairs Monday and brief Gareth Price cleanly"],
                    "intentions": "Call her board chair from the cab and prepare London for Monday afternoon.",
                    "internal_monologue": "Julian did not ask for a single caveat or lawyer clause. If Hannah walks off that floor Monday smiling, Finch's Duke of York's launch is going to look like museum theater.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective authorial steadiness grounded in Dramatists Guild paperwork.",
                    "whole_life_pressure": "Needs to reach his Brooklyn copy shop before 7 PM to print a clean bound script for Julian.",
                    "sensory_perceptions": {
                        "sight": "Red Guild date stamp crisp in the top right corner of page one.",
                        "hearing": "Tessa naming Gareth Price at Equity UK.",
                        "touch_and_kinesthetics": "Stiff rag paper edges tapped even on walnut.",
                        "smell": "Fresh toner and roasted coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Sitting at Row Four Seat One in Beat 64 scribbling the first two yellow sheets of Winter Quarters under the ghost light."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_pride",
                        "hidden_underlying_emotion": "quiet_awe_that_hannah_doyle_wants_his_text_naked",
                    },
                    "needs": ["Hand Julian an unmarked bound copy before Thursday matinee"],
                    "intentions": "Print two clean copies tonight and stay sharp for Nadia Osei tomorrow.",
                    "internal_monologue": "No director notes in the margins. Just ink, punctuation, and Hannah Doyle's voice on bare wood. That is the only way a new play deserves to start.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Combative producer stamina keeping one eye permanently on Week Five box-office decimals.",
                    "whole_life_pressure": "Evening box office scans open in two hours while subway delays still slow midtown traffic.",
                    "sensory_perceptions": {
                        "sight": "Clause 14's heavy binder shoved clear of the table.",
                        "hearing": "Simone backing Naomi Delgado without a tremor.",
                        "touch_and_kinesthetics": "Heavy binder cardboard cool against her palms.",
                        "smell": "Old office paper and wet cashmere.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Calling her lender in 2016 during an ice storm praying Sunday matinee would hold."],
                    "emotions": {
                        "surface_emotion": "brisk_unsentimental_grit",
                        "hidden_underlying_emotion": "fierce_hope_that_nadia_tomorrow_turns_naomi_into_a_winter_draw",
                    },
                    "needs": ["Make Thursday's 1:30 PM NYT open rehearsal land cleanly without spin"],
                    "intentions": "Run evening house numbers and welcome Nadia Osei tomorrow at full strength.",
                    "internal_monologue": "If Nadia writes honestly about Naomi Delgado holding a blizzard house, my January advance jumps three points overnight. Keep your nerve until Sunday, Rosen.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear adult steadiness guarding Grove Street's warmth from turning into a war room.",
                    "whole_life_pressure": "Evening call in ninety minutes; needs thirty minutes of vocal steam before half-hour.",
                    "sensory_perceptions": {
                        "sight": "Julian's calm fingers lifting off his phone screen.",
                        "hearing": "Martha snapping Lindholm's binder shut.",
                        "touch_and_kinesthetics": "Soft knit scarf gathered neatly in her hand.",
                        "smell": "Honey lemon tea and winter snow.",
                        "taste": "Warm honey.",
                    },
                    "triggered_memories": ["Setting the Offstage Parity Rule in Beat 13 so neither of them would hide behind schedules again."],
                    "emotions": {
                        "surface_emotion": "grounded_wry_clarity",
                        "hidden_underlying_emotion": "deep_pride_watching_julian_answer_hannah_without_a_single_shield",
                    },
                    "needs": ["Protect her voice for tonight's show and keep Saturday night wholly theirs"],
                    "intentions": "Head downstairs to steam her cords before half-hour call.",
                    "internal_monologue": "Six plain words and zero stagecraft. Saturday night he leaves London in his coat pocket, and Sunday he goes to settle 2023 once and for all.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp investigative focus locking down her Thursday morning New York Times print deadline.",
                    "whole_life_pressure": "Her culture desk editor wants Alistair Finch's comment deadline closed by 8 PM EST tonight.",
                    "sensory_perceptions": {
                        "sight": "Her drafted headline quoting Alistair Finch's $300K freight-elevator offer glowing on her desk monitor.",
                        "hearing": "Eighth Avenue newsroom phones buzzing softly through winter dusk.",
                        "touch_and_kinesthetics": "Warm ceramic mug beside her spiral reporter pad.",
                        "smell": "Newsroom coffee and rain-damp coats.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Sitting in St. Mark's mezzanine yesterday listening to Daniel calmly drop the $300K figure onto her live recorder."],
                    "emotions": {
                        "surface_emotion": "razor_editorial_precision",
                        "hidden_underlying_emotion": "genuine_curiosity_to_watch_naomi_delgado_work_tomorrow",
                    },
                    "needs": ["File the Finch/Zurich audit dispatch cleanly for Thursday breakfast tables before visiting St. Mark at 1:30 PM"],
                    "intentions": "Give Alistair Finch's London publicist one final thirty-minute comment window, then lock the story for print.",
                    "internal_monologue": "Finch's PR office just sent back 'no comment on private commercial conversations.' That will read wonderfully over Mayfair croissants at eight AM London time.",
                    "offscreen_activity": "Locks her New York Times Thursday dispatch exposing Arthur Lindholm's 9:01 AM Zurich gross leak and Alistair Finch's $300K freight-elevator offer for overnight web and print publication.",
                },
            ],
        },
        "screenplay_beat": {"script": script81},
        "player_handoff": {
            "active_dilemma": "Monday's solo London reading with Hannah Doyle is locked; tomorrow afternoon Nadia Osei arrives at St. Mark with zero embargo to watch Naomi Delgado run Act Two while her NYT dispatch hits London.",
            "prompt": "Jump ahead twenty-five hours and thirteen minutes to Thursday afternoon, Dec 17, at 1:35 PM on St. Mark's mainstage for Nadia Osei's zero-embargo New York Times open rehearsal.",
        },
    }

    # =========================================================================
    # BEAT 82: Thu Dec 17, 2026 - 18:35:00Z (1:35 PM EST, +1d 1h 13m)
    # St. Mark Mainstage. Nadia Osei's zero-embargo open rehearsal!
    # Distant Season 1 callbacks: Beat 1 worn white spike tape, Beat 4 freight
    # elevator shelf (now front-page NYT!), Beat 35 Nadia interview contrast.
    # Naomi Delgado & Rafael run their original diagonal doorframe block live;
    # Nadia confirms her morning NYT piece rattled London trustees AND warns
    # Martha off-mic that Zurich isn't taking the hit lying down.
    # =========================================================================
    p82 = (
        "I jump ahead twenty-five hours and thirteen minutes to Thursday afternoon, December 17, at 1:35 PM inside "
        "St. Mark's bright work-lit auditorium where New York Times reporter Nadia Osei sits alone in Row Four "
        "with her silver recorder resting openly beside a folded copy of this morning's Times exposing Alistair "
        "Finch's freight-elevator offer. Staying completely hands-off at the rear rail beside Martha and Claire "
        "under the Standby Sovereignty Clause as Naomi Delgado hits Beat One's worn white spike tape, snaps across "
        "Rafael's frostier diagonal doorframe block without copying one syllable of Simone, and brings Nadia cleanly "
        "to her feet with her notebook open, I walk calmly down the center aisle only after Claire calls break and "
        "face Nadia with zero spin: "
        '"You asked for live proof instead of director speeches, Nadia, and you just watched Naomi Delgado and '
        'Rafael build that silence without a single word from Row Ten. Print whatever you saw with your own eyes, '
        'including the fact that your morning dispatch about our freight-elevator shelf already landed on London '
        'breakfast tables six hours ago. Tell us straight what Alistair Finch and Zurich sent back to your desk '
        'before you walked through our doors."'
    )
    script82 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - AFTERNOON",
        "",
        "Work-lights shine clean over scuffed white spike tape. Naomi Delgado pivots sharp off the painted doorframe, cutting Rafael's diagonal dead cold; Claire clicks her stopwatch shut while Nadia Osei closes her spiral pad from Row Four.",
        "",
        "CLAIRE",
        "Hold there, good work. Ten-minute union break, everybody. Zero notes from Row Ten logged on the sheet, Naomi.",
        "",
        "Rafael exhales a dry, energized laugh onstage, tapping his forearm briefly against Naomi's coat sleeve before jogging toward the water cooler.",
        "",
        "RAFAEL",
        "Tell the New York Times she still nearly took my kneecap off on that doorway turn, Claire. Worth every inch of it.",
        "",
        "NAOMI",
        f"""Write down that Martin finally stopped waiting for a polite apology before moving his boots, Nadia. Five days ago he still wanted Simone's porch rhythm; today we have our own room. {sc("M", "person_or_agent", "npc_naomi", 25, {"emotional": "deep_quiet_sovereign_pride -> seasoned_broadway_assurance", "social_relational": "cemented_public_press_credibility_opposite_rafael_under_zero_embargo"}, "Naomi Delgado delivered an original, uncoerced Act Two diagonal block before Nadia Osei with zero director interference")}""",
        "",
        "Julian walks calmly down the carpeted aisle from the rear rail, stopping two rows clear of Nadia with both hands open at his sides.",
        "",
        "JULIAN",
        "You asked for live proof instead of director speeches, Nadia, and you just watched Naomi Delgado and Rafael build that silence without a single word from Row Ten. Print whatever you saw with your own eyes, including the fact that your morning dispatch about our freight-elevator shelf already landed on London breakfast tables six hours ago. Tell us straight what Alistair Finch and Zurich sent back to your desk before you walked through our doors.",
        "",
        "Nadia taps her pen lightly against the folded newspaper on her knee, smiling thinly with unsentimental journalist relish.",
        "",
        "NADIA",
        f"""First, Julian, credit where it belongs: five weeks ago beside that walnut table you tried to cue Simone with a knuckle-tap to protect your myth. Today you stood sixty feet away and let Naomi Delgado eat the air alive. That goes into Sunday's Arts piece verbatim, no varnish. {sc("M", "person_or_agent", "npc_nadia", 50, {"emotional": "electrified_investigative_respect -> sharp_verified_conviction", "knowledge_gained": "Witnessed Naomi Delgado and Rafael command Act Two live under zero embargo with Julian wholly hands-off, verifying St. Mark's sovereign ensemble craft"}, "Nadia Osei confirmed firsthand that St. Mark's standby runs free of Svengali conditioning while contrasting Julian's Beat 35 relapse")}""",
        "Second, since you asked straight: my morning story quoting Alistair's three-hundred-thousand-dollar freight-elevator offer cost him two polite charity trustees in Mayfair before lunch. Finch's office hung up on my London stringer twice, and Arthur Lindholm's Zurich lawyer sent a two-sentence email saying 'contractual remedies regarding derivative intellectual property and domestic lender compliance remain under active review.'",
        "",
        "Martha steps down beside Row Four, her face tightening instantly at the exact phrasing.",
        "",
        "MARTHA",
        f"""'Domestic lender compliance'? Arthur is still feeding my ninety-two percent winter numbers straight into London gossip, and what on earth does he mean by derivative intellectual property? {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "fierce_unsentimental_resolve -> sharp_strategic_vigilance", "knowledge_gained": "Learned Lindholm's Zurich counsel threatened review of 'derivative intellectual property and domestic lender compliance' following Nadia's NYT dispatch"}, "Martha caught Lindholm's coded dual threat targeting both Winter Quarters and St. Mark's bridge lender")}""",
        "",
        "NADIA",
        "It means you humiliated two very rich men over breakfast, Martha. Enjoy Naomi's rave on Sunday, because Monday morning in London is not going to be polite.",
    ])

    beat82 = {
        "turn_metadata": {
            "beat_id": 82,
            "scene_title": "Daylight on the White Spike Tape",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-12-17T18:35:00Z",
            "in_world_day_label": "Thursday, Dec 17, 2026 | 1:35 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 1 hour 13 minutes",
            "calendar_check": "Advances monotonically +1d 1h 13m from Wednesday Dec 16 17:22:00Z to Thursday Dec 17 18:35:00Z (1:35 PM EST) open rehearsal.",
            "why_cut_here": "Pays off Nadia Osei's Beat 76 zero-embargo invitation AND her morning Times exposé simultaneously: weaves sharp Season 1 callbacks (Beat 1 white spike tape, Beat 4 freight elevator, Beat 35 knuckle-tap contrast), validates Naomi Delgado publicly before Sunday's Arts piece, and foreshadows Lindholm/Finch's exact dual counterstrike ('derivative intellectual property and domestic lender compliance').",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Martha want Nadia's unbiased eyewitness confirmation of Naomi Delgado; Nadia wants the unvarnished truth on Broadway craft and the London commercial war.",
                    "what_if_they_fail": "If Naomi falters under scrutiny, St. Mark loses its winter press lifeline; even succeeding provokes Zurich and Mayfair to escalate legal and lender pressure.",
                    "why_now": "1:35 PM Thursday, six hours after Nadia's NYT dispatch humiliated Alistair Finch in London.",
                },
                "value_charge_flip": "press_vindication: earned_triumph -> sharpened_retaliation_warning",
                "active_opposition_and_clock": "Zurich legal review ('derivative intellectual property and domestic lender compliance') + Monday 2:30 PM London reading.",
                "someone_behaves_badly": "Alistair Finch's London office hangs up twice on Nadia's stringer while Zurich lawyers fire a frosty veiled threat over derivative IP and lender compliance.",
            },
            "core_problem": "IS: Winning the press daylight war with Naomi's genuine craft directly angers Lindholm and Finch into weaponizing harder legal and financial levers. SHOULD: Openness must hold steady even when truth provokes dirtier retaliation.",
            "pressure_and_dilemma": "Sunday's glowing Arts feature will bolster Naomi Delgado's winter box-office draw, yet Lindholm's coded phrase signals an imminent ambush on both Daniel's new play and Martha's bridge lender.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Passes Nadia Osei's zero-embargo live inspection cleanly with zero Row Ten notes logged by Claire.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Zurich's dual threat hits both halves of the compact simultaneously: domestic lender compliance (92% floor) and derivative IP (London).",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Finch's loss of two Mayfair charity trustees after Nadia's dispatch raises his desperation ahead of Monday's Royal Court reading.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Quiet on theater property while Saturday night at Grove Street approaches.",
                },
            ],
            "who_knows_what": {
                "npc_nadia": {
                    "knows": [
                        "Naomi Delgado and Rafael built an original, sovereign diagonal doorframe scene with Julian completely hands-off",
                        "Her morning NYT dispatch exposing Finch's $300K freight-elevator offer cost Finch two Mayfair charity trustees",
                        "Lindholm's Zurich counsel cited 'derivative intellectual property and domestic lender compliance' in reply",
                    ],
                    "falsely_believes": [
                        "Julian is flying to London purely to contest Clause 14 on The Glass Porch rather than read Winter Quarters alone with Hannah Doyle",
                    ],
                    "hides": [
                        "Crisp admiration for how cleanly Julian outgrew his Beat 35 press-room reflex",
                    ],
                    "must_not_know": [
                        "That Royal Court's actual Monday target is a world premiere of Winter Quarters starring Hannah Doyle",
                    ],
                    "nested_tom": [
                        "Nadia believes Lindholm's Zurich lawyer chose those exact two phrases as a direct shot across Martha's bow",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "She nailed Act Two's diagonal turn live before the New York Times with zero director intervention",
                        "Nadia plans to feature her sovereign standby craft in Sunday's Arts section",
                    ],
                    "falsely_believes": [
                        "Sunday's positive NYT feature will settle Martha's winter nerves cleanly for the rest of January",
                    ],
                    "hides": [
                        "Quiet exhilaration realizing her Chicago storefront discipline just stood up under Broadway's brightest spotlight",
                    ],
                    "must_not_know": [
                        "That Martha's bridge lender is about to face a mid-January snow squeeze anyway",
                    ],
                    "nested_tom": [
                        "Naomi believes Rafael genuinely prefers fighting her sharper doorway turn to sleepwalking through autopilot",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Nadia is publishing a genuine rave of Naomi Delgado in Sunday's Times",
                        "Lindholm's Zurich lawyer explicitly flagged 'derivative intellectual property and domestic lender compliance'",
                    ],
                    "falsely_believes": [
                        "Lindholm's lender compliance comment is mostly hot air so long as Week Five closes cleanly above 92%",
                    ],
                    "hides": [
                        "Sharp cold alarm over the phrase 'derivative intellectual property' right as Julian packs Daniel's Winter Quarters draft for London",
                    ],
                    "must_not_know": [
                        "That Finch's London solicitors are already drafting a Sunday cease-and-desist letter to Daniel's agent",
                    ],
                    "nested_tom": [
                        "Martha believes Arthur Lindholm is furious enough after breakfast to burn cash purely to bruise St. Mark",
                    ],
                },
            },
            "cause_and_effect": "Julian opened Naomi's rehearsal to Nadia with zero embargo in Beat 76 while Daniel put Finch's $300K freight-elevator offer on tape -> Because of that, Nadia's Thursday morning dispatch bruises Finch in London and Naomi earns Sunday's Times rave onstage -> Irreversible consequence: Zurich lawyers retaliate with a coded threat targeting both Winter Quarters' IP and St. Mark's bridge lender.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia",
                    "obvious_cliche_reaction": "Becomes Julian's glowing PR ally and promises to destroy Alistair Finch.",
                    "original_chosen_reaction": "Explicitly contrasts Julian's Beat 35 knuckle-tap relapse against today's hands-off discipline, reports Finch's bruised trustees dryly, and delivers Zurich's icy two-sentence legal warning without taking sides.",
                    "new_light_reframe": "Preserves Nadia's unsentimental reporter edge while advancing the plot organically.",
                    "voice_fingerprint_check": "Dry newspaper-column precision ('That goes into Sunday's Arts piece verbatim, no varnish').",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Thanks Julian humbly for giving her a chance.",
                    "original_chosen_reaction": "Ribs Rafael dryly in front of the Times reporter and claims ownership of her doorway turn as an equal peer.",
                    "new_light_reframe": "Proves trg_standby_sovereignty_clause has forged genuine company authority.",
                    "voice_fingerprint_check": "Crisp, unsentimental Chicago stage banter ('today we have our own room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride watching Naomi and Rafael hold the room paired with instant strategic focus on Zurich's two legal phrases.",
                    "whole_life_pressure": "Three days until Heathrow; needs to brief Daniel on Zurich's 'derivative intellectual property' warning without spooking London.",
                    "sensory_perceptions": {
                        "sight": "Folded New York Times resting on Nadia's lap beside her blinking silver recorder.",
                        "hearing": "Rafael's easy laugh drifting back from the backstage cooler.",
                        "touch_and_kinesthetics": "Worn auditorium carpet steady beneath his boots.",
                        "smell": "Stage dust, warm tungsten work-lights, fresh newsprint.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Hearing Nadia replay his Beat 35 knuckle-tap waveform across the walnut table a month ago."],
                    "emotions": {
                        "surface_emotion": "calm_unflinching_openness",
                        "hidden_underlying_emotion": "sharp_strategic_readiness_hearing_zurich_move_first",
                    },
                    "needs": ["Warn Daniel about the derivative-IP phrase and honor Saturday night off-clock with Simone"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Journalistic satisfaction seeing a rare public-accountability story hold up under live daylight.",
                    "whole_life_pressure": "Sunday Arts filing deadline tomorrow at 4 PM; London stringer wants a follow-up quote Monday.",
                    "sensory_perceptions": {
                        "sight": "Scuffed white spike tape gleaming under harsh afternoon work-lights.",
                        "hearing": "Claire logging 'zero notes from Row Ten' aloud into the union sheet.",
                        "touch_and_kinesthetics": "Cool metal pen barrel resting against her thumb.",
                        "smell": "Fresh ink and heated theater wood.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Walking out of St. Mark after Beat 43 wondering if Julian Kaczmarek's reform would last past Opening Night."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_scrutiny",
                        "hidden_underlying_emotion": "sharp_journalistic_thrill_watching_a_real_transatlantic_chess_match_unfold",
                    },
                    "needs": ["Verify Naomi's craft cleanly and track Zurich's next commercial swing"],
                    "intentions": "Collect two quick quotes from Claire and Rafael, then file Sunday's Arts piece.",
                    "internal_monologue": "Nobody faked that silence on the doorframe. Julian actually let go of the steering wheel. Now let us see what happens when Arthur Lindholm's lawyers hit London Monday.",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded kinetic buzz from nailing her diagonal rhythm cleanly with Rafael under press scrutiny.",
                    "whole_life_pressure": "Needs to call her younger sister in Chicago tonight after evening standby check-in.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei's pen moving briskly across her spiral pad in Row Four.",
                        "hearing": "Rafael joking cleanly beside the wing curtains.",
                        "touch_and_kinesthetics": "Warm wool cuff brushing her wrist; steady pulse in her palms.",
                        "smell": "Painted pine sill and dry winter air.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Playing ninety-seat Chicago basements in January sleet wondering if anyone east of Ohio cared about precision."],
                    "emotions": {
                        "surface_emotion": "dry_unflappable_command",
                        "hidden_underlying_emotion": "deep_earned_joy_holding_broadway_on_her_own_terms",
                    },
                    "needs": ["Keep building effortless tempo trust with Rafael ahead of January"],
                    "intentions": "Drink water during the ten-minute break and run Scene Four once before clearing the deck.",
                    "internal_monologue": "Zero notes from Row Ten, and Rafael actually laughed when I beat him to the sill. Print whatever you want, New York Times.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Instant legal-financial radar snapping onto Zurich's exact wording.",
                    "whole_life_pressure": "Her bridge lender's weekly Monday-morning check looms four days out.",
                    "sensory_perceptions": {
                        "sight": "Nadia's sharp unblinking eyes looking up from Row Four.",
                        "hearing": "The exact phrase 'domestic lender compliance' echoing off the empty balcony.",
                        "touch_and_kinesthetics": "Folded gross sheet stiff inside her blazer pocket.",
                        "smell": "Fresh newsprint and floor polish.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Reading Arthur Lindholm's Season One binder yesterday and wishing she had hired tougher counsel in 2025."],
                    "emotions": {
                        "surface_emotion": "brisk_combat_focus",
                        "hidden_underlying_emotion": "cold_worry_that_lindholm_is_ringing_her_lender_directly",
                    },
                    "needs": ["Call St. Mark's entertainment counsel immediately about Zurich's derivative-IP jab"],
                    "intentions": "Walk upstairs the minute Nadia exits and get Daniel's Guild paperwork copied twice.",
                    "internal_monologue": "Sunday's Times piece on Naomi is gold for January tickets, thank God. Still, Arthur never uses the phrase 'lender compliance' by accident.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Stung commercial pride hardening rapidly into cold, surgical retaliation.",
                    "whole_life_pressure": "Two charity trustees just withdrew from The Harbour Lease's gala committee after reading Nadia's morning NYT story.",
                    "sensory_perceptions": {
                        "sight": "The New York Times freight-elevator paragraph printed crisp on his Mayfair desk.",
                        "hearing": "Arthur Lindholm's calm, clipped Swiss accent humming over his encrypted landline.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen turning slowly between his fingers.",
                        "smell": "Earl Grey and damp London wool.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Standing beside St. Mark's steel freight-elevator shelf last Friday assuming $300,000 would close Daniel cleanly."],
                    "emotions": {
                        "surface_emotion": "glacial_composed_precision",
                        "hidden_underlying_emotion": "cold_fury_at_being_publicly_shamed_in_print_by_an_american_director",
                    },
                    "needs": ["Hit Royal Court with a Clause 14 derivative-work warning while Lindholm probes Sloane Square's private co-production guarantee"],
                    "intentions": "Approve his solicitors' weekend letter to Daniel's London agent and schedule a quiet Monday evening intercept near Sloane Square.",
                    "internal_monologue": "Very clever, Julian, turning a private hallway chat into Manhattan gossip. Let us see how your Royal Court trustees react when High Court solicitors question Daniel's new script and Arthur looks into their spring guarantee fund.",
                    "offscreen_activity": "Confers with Arthur Lindholm in Zurich from Mayfair after losing two gala trustees to Nadia's NYT story, approving a weekend derivative-IP warning letter while quietly auditing Royal Court's private co-production backers.",
                },
            ],
        },
        "screenplay_beat": {"script": script82},
        "player_handoff": {
            "active_dilemma": "Nadia's live eyewitness validation locks a strong Sunday Times feature for Naomi, yet Lindholm's Zurich counsel just telegraphed a dual strike on Winter Quarters and St. Mark's lender right before Julian flies to London.",
            "prompt": "Jump ahead two days to Saturday evening, Dec 19, at 6:40 PM inside Simone's Grove Street walk-up for your promised London-free night together before Sunday's flight.",
        },
    }

    # =========================================================================
    # BEAT 83: Sat Dec 19, 2026 - 23:40:00Z (6:40 PM EST, +2d 5h 5m)
    # Simone's Grove Street Walk-Up. Promised Saturday night before Julian's
    # Sunday night solo flight to London.
    # Honors trg_offstage_parity_vow -> EARNED CONSENSUAL ADULT INTIMACY #1:
    # 50% literary non-graphic soft-erotic prose (lips, warm neck, collarbone,
    # waist, breath, closeness, emotional parity) + 50% crisp HBO FADE TO BLACK.
    # Zero "bare [body part]", zero graphic pornography, zero stock clichés.
    # =========================================================================
    p83 = (
        "I jump ahead two days and five hours past Friday's smooth sold-out performances to Saturday evening, "
        "December 19, at 6:40 PM inside Simone's warm lamplit Grove Street living room on our dark evening between "
        "shows and my Sunday Heathrow flight. Setting my silenced phone face-down inside my winter coat pocket "
        "by the front latch just as Simone asked, I cross to the window where winter sleet streaks the glass, "
        "answer her direct question about facing Hannah Doyle alone on Monday without reaching for a single piece "
        "of director armor, and step close enough to read every flicker of quiet warmth in her eyes: "
        '"You asked for the unvarnished version with zero stagecraft, so here it is: walking onto an empty London '
        'stage opposite Hannah Doyle on Monday genuinely scares me, because she is the one person alive who knows '
        'exactly how cruel my old ego could be and owes me nothing. I am not flying to Sloane Square to prove I '
        'am brilliant or to run from March in Montreal. I am going so the man who comes back through this front '
        'door with your spare key has no locked rooms left behind him. Tell me straight what is sitting behind '
        'your eyes tonight before I touch you."'
    )
    script83 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "Amber lamp glow warms brick walls while sleet taps softly against dark West Village panes. Julian drops his silenced phone inside his coat pocket by the latch and crosses to Simone beside the low oak table.",
        "",
        "JULIAN",
        "You asked for the unvarnished version with zero stagecraft, so here it is: walking onto an empty London stage opposite Hannah Doyle on Monday genuinely scares me, because she is the one person alive who knows exactly how cruel my old ego could be and owes me nothing. I am not flying to Sloane Square to prove I am brilliant or to run from March in Montreal. I am going so the man who comes back through this front door with your spare key has no locked rooms left behind him. Tell me straight what is sitting behind your eyes tonight before I touch you.",
        "",
        "Simone sets her half-finished wine glass down without rushing, stepping one deliberate inch closer until the warmth between them fills the hush.",
        "",
        "SIMONE",
        f"""Three honest things, Julian, since neither of us is hiding behind flight grids tonight. First, Katrin Lindstrom's line producer emailed at noon hinting Montreal might want me three days early in January for real exterior snow tests, and I already dread telling Martha. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "clear_eyed_transatlantic_courage -> deeply_unguarded_sensual_closeness", "knowledge_gained": "Received an early noon email from Katrin Lindstrom's Montreal line producer hinting at a possible 3-day January snow-location test", "social_relational": "matched_julian_unarmed_candor_under_offstage_parity_before_london_departure"}, "Simone met Julian's unmasked candor with complete honesty about Montreal and her own vulnerability before Heathrow")}""",
        "Second, watching you admit out loud that Hannah scares you does more for my trust than twenty speeches about how reformed you are. Third, I am not afraid of Hannah Doyle stealing you in London; I am only afraid of two stubborn people letting an ocean turn us polite on the telephone.",
        "",
        "She lifts one steady hand to the warm side of his neck, her thumb brushing quietly along his jawline as her mouth softens into a slow, unguarded smile.",
        "",
        "SIMONE",
        f"""Do not get polite with me across five time zones, Julian. Come here while we still have tonight. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "peak_unarmed_parity_and_consensual_closeness_before_transatlantic_split"}, "Both Julian and Simone honored trg_offstage_parity_vow with complete unarmed truth, deepening consensual adult closeness before London", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Simone closes the last breath of distance, her lips meeting his unhurriedly with warm, certain pressure. Julian's hands settle steady against her waist as she exhales softly against his mouth, tilting her head to let his kisses trace slow and warm beneath her ear and down along her collarbone.",
        "",
        "SIMONE",
        "Stay right there. No clocks, no London, no Montreal until morning.",
        "",
        "Her fingers slip easily beneath his collar, pulling him close against the steady heat of her shoulder as they move together out of the lamplight toward the dark bedroom doorway, quiet breath mingling in the hush.",
        "",
        "FADE TO BLACK.",
    ])

    beat83 = {
        "turn_metadata": {
            "beat_id": 83,
            "scene_title": "Before the Five Time Zones",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-12-19T23:40:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 | 6:40 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 5 hours 5 minutes",
            "calendar_check": "Advances monotonically +2d 5h 5m from Thursday Dec 17 18:35:00Z to Saturday Dec 19 23:40:00Z (6:40 PM EST) at Grove Street.",
            "why_cut_here": "Delivers earned consensual adult intimacy #1 (50% warm, literary, non-graphic soft-erotic prose + 50% crisp HBO fade-to-black) strictly rooted in emotional parity under trg_offstage_parity_vow, while organically foreshadowing Katrin Lindstrom's 3-day January Montreal snow-test collision for Beat 88.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone each want total unmasked truth from the other before five time zones separate them tomorrow night.",
                    "what_if_they_fail": "Leaving unspoken dread or flight-grid armor between them turns London and Montreal into quiet estrangement.",
                    "why_now": "Last unhurried night together on Grove Street before Julian's solo Sunday Heathrow flight.",
                },
                "value_charge_flip": "transatlantic_dread: guarded_anticipation -> deeply_earned_intimate_parity",
                "active_opposition_and_clock": "Sunday Heathrow flight + Katrin Lindstrom's looming January Montreal snow-test request + Monday 2:30 PM London reckoning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow an ocean separates them right as London's 2023 ghosts and Montreal's winter shoot begin pulling in opposite directions. SHOULD: Authentic adult love stays unguarded and honest rather than turning polite across distance.",
            "pressure_and_dilemma": "Closeness right before separation deepens the real personal stake of both cities—making Beat 88's transatlantic friction far sharper when pressure hits.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires at full earned warmth: Julian leaves his phone silenced in his coat pocket and admits fear cleanly; Simone reciprocates with Montreal candor and names the real threat of polite distance.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Simone's mention of a possible 3-day January Montreal snow test quietly loads a live collision with Martha's 92% winter floor.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Quiet offstage; Naomi Delgado's Sunday NYT Arts profile publishes tomorrow morning.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Countdown to Monday 2:30 PM on Sloane Square's empty downstairs stage.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian openly admitted that facing Hannah Doyle alone Monday scares him because she knows his 2023 worst self",
                        "Katrin Lindstrom's line producer emailed hinting at a possible 3-day January exterior snow test in Montreal",
                    ],
                    "falsely_believes": [
                        "Katrin's January snow-test hint is still tentative and may slide into February",
                    ],
                    "hides": [
                        "Quiet ache knowing how empty Grove Street's kitchen will feel Monday morning",
                    ],
                    "must_not_know": [
                        "That Finch's London solicitors are dispatching a Clause 14 derivative-work warning to Daniel's agent tonight",
                    ],
                    "nested_tom": [
                        "Simone believes Julian's willingness to name his fear without armor proves their parity can survive five time zones",
                    ],
                },
            },
            "cause_and_effect": "Simone claimed Saturday night on Grove Street as London-free ground in Beat 81 -> Because of that, Julian silences his phone and names his fear of Monday's London reckoning cleanly, earning Simone's reciprocal Montreal candor and deep unmasked consensual intimacy -> Irreversible consequence: both enter the transatlantic split fully invested, raising the personal cost of every London and NYC collision ahead.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Expresses jealous insecurity over Julian spending January with Hannah Doyle.",
                    "original_chosen_reaction": "Names explicitly that she does not fear Hannah stealing him—she fears two stubborn adults letting an ocean turn them polite on the phone.",
                    "new_light_reframe": "Elevates adult intimacy past soap-opera jealousy into genuine prestige-drama emotional truth.",
                    "voice_fingerprint_check": "Unvarnished, grounded adult poise ('Do not get polite with me across five time zones, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total absence of performance or tactical guard; rare grounded stillness holding genuine belonging over applause.",
                    "whole_life_pressure": "Packed wool carry-on waiting by his apartment door for tomorrow's evening JFK flight.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight curving warm along Simone's cheek and shoulder.",
                        "hearing": "Winter sleet tapping soft glass over unhurried shared breath.",
                        "touch_and_kinesthetics": "Warmth of Simone's palm steady against his neck; her waist warm beneath his hands.",
                        "smell": "Cedarwood soap, rain-cooled air, faint red wine.",
                        "taste": "Warm lips and wine.",
                    },
                    "triggered_memories": ["Holding her ordinary brass house key on white spike tape when Season One closed."],
                    "emotions": {
                        "surface_emotion": "unguarded_steady_warmth",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_a_room_where_he_needs_zero_armor",
                    },
                    "needs": ["Be completely present tonight without clocks or rehearsal rooms"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded sensual certainty unlocked by Julian's total lack of evasiveness.",
                    "whole_life_pressure": "Sunday matinee tomorrow at 2 PM; Montreal line producer awaiting her January availability reply by Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Julian's unshielded gaze across two inches of warm lamplight.",
                        "hearing": "Soft winter sleet along Grove Street and the quiet catch of his exhale against her collarbone.",
                        "touch_and_kinesthetics": "Heat of his lips along her neck; steady weight of his hands at her waist.",
                        "smell": "Wool coat rain, warm skin, cedar.",
                        "taste": "Dry red wine.",
                    },
                    "triggered_memories": ["Walking across her own threshold with him after Opening Night knowing neither was performing."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_desire",
                        "hidden_underlying_emotion": "fierce_quiet_resolve_to_keep_their_candor_alive_across_an_ocean",
                    },
                    "needs": ["Hold tonight wholly unhurried before Sunday separates their clocks"],
                    "intentions": "Draw Julian out of the lamplight into the bedroom with zero clocks between them.",
                    "internal_monologue": "No lighter, no flight charts, no charming deflections. Just a man honest enough to say Monday scares him and steady enough to stay right here in my hands.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective authorial annoyance scanning a late-evening email forwarded from his London literary agent.",
                    "whole_life_pressure": "Sunday morning Brooklyn coffee date with his sister already scheduled at nine.",
                    "sensory_perceptions": {
                        "sight": "A crisp PDF on Mayfair solicitors' letterhead asserting Clause 14 derivative-work review over Winter Quarters.",
                        "hearing": "Brooklyn radiator hissing steadily behind his writing desk.",
                        "touch_and_kinesthetics": "Hard plastic mouse edge cool beneath his palm.",
                        "smell": "Cold roast coffee and lined notebook paper.",
                        "taste": "Stale tea.",
                    },
                    "triggered_memories": ["Pulling his dated Brooklyn drafts and Dramatists Guild comma rider out to stop Peter Halvorsen in Beat 17."],
                    "emotions": {
                        "surface_emotion": "dry_unsurprised_irritation",
                        "hidden_underlying_emotion": "cold_competitive_resolve_to_bury_finch_under_guild_ink",
                    },
                    "needs": ["Text Julian first thing Sunday morning without ruining his Saturday night"],
                    "intentions": "Photograph his dated Brooklyn notebook pages tonight and message Julian at 7:15 AM Sunday.",
                    "internal_monologue": "Alistair Finch thinks a scary Mayfair letterhead makes twenty-two pages written after November 22 'derivative.' Wait until he sees my dated Guild receipts tomorrow.",
                    "offscreen_activity": "Receives a Clause 14 derivative-work warning letter from Alistair Finch's London solicitors via his UK agent and quietly holds it until 7:15 AM Sunday so Julian keeps Saturday night uninterrupted.",
                },
            ],
        },
        "screenplay_beat": {"script": script83},
        "player_handoff": {
            "active_dilemma": "Night fades cleanly on unmasked adult closeness at Grove Street; tomorrow morning Julian packs for Heathrow right as Daniel's urgent Sunday warning about Finch's derivative-work letter arrives.",
            "prompt": "Cut twelve hours and thirty-five minutes past the fade-to-black to Sunday morning, Dec 20, at 7:15 AM in Simone's Grove Street kitchen for the morning aftermath before Heathrow.",
        },
    }

    # =========================================================================
    # BEAT 84: Sun Dec 20, 2026 - 12:15:00Z (7:15 AM EST, +12h 35m)
    # Simone's Grove Street Kitchen — Crisp HBO Dawn Aftermath cutting directly
    # from Beat 83's FADE TO BLACK!
    # Season 1 callback: plain stitched black notebook replacing Beat 1's brass
    # lighter (now vaulted in Equity File 44-B) beside Beat 64's ordinary house key.
    # Daniel's 7:15 AM text breaks news of Finch's Clause 14 derivative-work letter
    # right as Nadia Osei's glowing Sunday Arts feature on Naomi Delgado drops!
    # =========================================================================
    p84 = (
        "I cut twelve hours and thirty-five minutes past the fade-to-black to Sunday morning, December 20, at "
        "7:15 AM inside Simone's bright winter-lit Grove Street kitchen, pouring two steaming mugs of black coffee "
        "beside my packed single wool travel bag and Daniel's unmarked bound copy of Winter Quarters. Picking up "
        "the plain black stitched notebook Simone just set beside my passport while both our phones buzz cleanly "
        "on the oak counter with Sunday's glowing New York Times Arts feature on Naomi Delgado AND Daniel's urgent "
        "seven-fifteen AM message warning that Alistair Finch's London solicitors just sent a Clause Fourteen "
        "derivative-work letter to his UK agent, I slide the stitched notebook straight into my coat pocket over "
        "her spare key and meet Simone's sharp morning eyes calmly: "
        '"Thank you for this notebook, Simone; a plain spine and blank pages feel a world better in my pocket '
        'than anything vaulted inside Equity File Forty-Four-B. Read Daniel\'s message cleanly: Alistair Finch '
        'did not wait for Monday. His solicitors just fired a Clause Fourteen derivative-work letter at Daniel\'s '
        'London agent to spook Royal Court\'s insurer before Hannah and I even read page one. I am texting Daniel '
        'to send his dated Brooklyn notebook scans straight to Tessa\'s counsel before I board tonight, and I am '
        'taking Sunday\'s Times rave for Naomi straight onto that plane with me."'
    )
    script84 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - MORNING",
        "",
        "FADE IN.",
        "",
        "7:15 AM. Pale winter sun slants across the oak counter over two steaming coffee mugs, a packed wool carry-on, and a plain black stitched notebook Simone set neatly beside Julian's passport. Both phones buzz once together.",
        "",
        "SIMONE",
        "Morning, traveler. Open Nadia's Sunday Arts link first before your blood pressure climbs: 'A Broadway Standby Who Refuses to Echo: Naomi Delgado Reclaims St. Mark's Porch.' Martha is probably framing the front page right now.",
        "And open Daniel's text second, because Alistair Finch apparently spent Saturday night drafting Mayfair letterhead.",
        "",
        "JULIAN",
        f"""Thank you for this notebook, Simone; a plain spine and blank pages feel a world better in my pocket than anything vaulted inside Equity File Forty-Four-B. Read Daniel's message cleanly: Alistair Finch did not wait for Monday. His solicitors just fired a Clause Fourteen derivative-work letter at Daniel's London agent to spook Royal Court's insurer before Hannah and I even read page one. I am texting Daniel to send his dated Brooklyn notebook scans straight to Tessa's counsel before I board tonight, and I am taking Sunday's Times rave for Naomi straight onto that plane with me. {sc("W", "object", "obj_stitched_notebook", 25, {"ownership_possession": "gifted_by_simone_to_julian", "spatial_location": "julian_wool_coat_pocket", "physical_condition": "blank_plain_stitched_pages", "association": "unarmed_craft_counterweight_to_vaulted_brass_lighter"}, "Simone gifted Julian a plain blank stitched notebook before Heathrow, replacing Season 1's vaulted brass lighter with unadorned listening")}""",
        "",
        "Simone leans lightly against the warm counter edge in her dark wool robe, wrapping both palms around her steaming mug with lucid morning amusement.",
        "",
        "SIMONE",
        f"""You noticed I left the first page blank on purpose. No cues, no lucky talismans, just ink when Hannah Doyle tells you something sharp tomorrow afternoon. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "deeply_unguarded_sensual_closeness -> lucid_grounded_dawn_resolve", "knowledge_gained": "Read Nadia Osei's glowing Sunday NYT feature on Naomi Delgado and Daniel's 7:15 AM alert about Finch's Clause 14 derivative-work letter"}, "Simone processed Sunday's twin press victory and Finch's Mayfair legal ambush calmly at dawn")}""",
        "Notice how nervous Finch sounds, Julian. A man who truly holds an airtight legal lock does not send a weekend threat claiming a brand-new play is derivative before reading page two. He is trying to scare Royal Court's board before five o'clock Monday.",
        "",
        "Julian's phone vibrates sharply with a crisp reply from Daniel reading 'Guild timestamped scans already in Tessa's inbox. Beat 64 Row Four yellow sheets dated Nov 22 post-Lindholm exit. Fly clean.' Simone reads it sideways and smiles once.",
        "",
        "SIMONE",
        f"""Daniel kept every receipt, just like November. Go through JFK light, call me Tuesday morning my time after Monday's room settles, and remember last night's rule: do not turn polite on me over the Atlantic. {sc("W", "group_or_faction", "grp_production_equity", 25, {"external_stance": "nyt_rave_boosts_naomi_while_finch_serves_derivative_ip_warning_on_winter_quarters"}, "Nadia's Sunday Times praise bolstered St. Mark's standby draw right as Finch escalated legal pressure on Winter Quarters")}""",
        "",
        "She reaches across the narrow strip of sunlight, resting her warm palm briefly against his chest over the plain notebook before stepping back to lift her coffee.",
        "",
        "SIMONE",
        "Eat toast before you leave. Monday afternoon in Sloane Square is going to ask for everything you have.",
    ])

    beat84 = {
        "turn_metadata": {
            "beat_id": 84,
            "scene_title": "Blank Notebook, Mayfair Letterhead",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-12-20T12:15:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 | 7:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes",
            "calendar_check": "Advances monotonically +12h 35m across Beat 83's FADE TO BLACK from Saturday Dec 19 23:40:00Z to Sunday Dec 20 12:15:00Z (7:15 AM EST).",
            "why_cut_here": "Delivers the crisp HBO dawn aftermath immediately after Beat 83's fade-to-black: pairs Simone's plain stitched notebook (distant callback to Equity File 44-B and Beat 64's house key) with Sunday's NYT rave for Naomi Delgado AND Finch's weekend Clause 14 derivative-work warning, launching Julian cleanly onto the plane to London.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Daniel want Tessa's solicitors armed with Beat 64's Guild timestamps before Monday's board vote; Simone wants Julian walking into London unadorned and honest.",
                    "what_if_they_fail": "Unanswered Mayfair letterhead could spook Royal Court's insurer before Hannah even reads Scene One.",
                    "why_now": "7:15 AM Sunday, hours before Julian's evening flight to Heathrow and 31 hours before Monday 2:30 PM in Sloane Square.",
                },
                "value_charge_flip": "dawn_calm: luminous_stillness -> sharpened_legal_countdown",
                "active_opposition_and_clock": "Finch's Clause 14 derivative-work threat + Monday 2:30 PM empty-stage reading + Monday 5 PM Royal Court board vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Finch is trying to spook Royal Court's board with a weekend derivative-work threat right as Nadia's Times feature lifts Naomi in New York. SHOULD: Documentary Guild truth and unadorned craft must outlast commercial intimidation.",
            "pressure_and_dilemma": "Julian flies out alone carrying both a major Broadway press tailwind and a live High Court legal smear—knowing Finch's letter may only be the opening move.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Aftermath honors full parity: Simone gifts a plain blank notebook (anti-talisman) and reminds Julian not to turn polite across five time zones.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Nadia's Sunday Times rave strengthens St. Mark's 92% winter floor while Finch attacks Winter Quarters' London launch.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Nadia's glowing Times headline ('Refuses to Echo') cements Naomi Delgado's sovereign Broadway identity.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Daniel's Beat 64 Dramatists Guild scans arm Tessa's counsel ahead of Monday's 5 PM board vote.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Nadia Osei's Sunday NYT Arts feature praised Naomi Delgado's original Broadway command",
                        "Finch's London solicitors sent Daniel's UK agent a Clause 14 derivative-work warning on Winter Quarters",
                        "Daniel already sent Beat 64's dated Guild scans to Tessa's counsel",
                    ],
                    "falsely_believes": [
                        "Daniel's dated Guild receipts will kill Finch's London counterattack cleanly by Tuesday",
                    ],
                    "hides": [
                        "Warm quiet steadiness watching Julian slip her plain stitched notebook right over her spare house key",
                    ],
                    "must_not_know": [
                        "That Finch's Clause 14 derivative-work letter is actually a smokescreen while Arthur Lindholm probes Royal Court's spring guarantee fund",
                    ],
                    "nested_tom": [
                        "Simone believes Finch's weekend rush proves Julian and Daniel rattled his Mayfair confidence",
                    ],
                },
            },
            "cause_and_effect": "Daniel received Finch's weekend derivative-work letter offscreen in Beat 83 and held it until 7:15 AM Sunday -> Because of that, Julian wakes from Grove Street's dawn aftermath into both Nadia's Sunday rave for Naomi and Finch's legal ambush, dispatching Beat 64's Guild scans to Tessa before Heathrow -> Irreversible consequence: Julian enters Sloane Square armed with plain ink and Guild dates, unaware Finch is already preparing a deeper board-level ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics about Finch's legal threat and begs Julian to bring Martha's lawyer to London.",
                    "original_chosen_reaction": "Reads Finch's rushed weekend timing accurately as proof of nerves, hands Julian a plain blank notebook with zero superstitions, and tells him calmly to eat toast before flying.",
                    "new_light_reframe": "Grounds dawn aftermath in lived domestic warmth and crisp adult intelligence.",
                    "voice_fingerprint_check": "Dry, intimate West Village rhythm ('Eat toast before you leave').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded post-intimacy calm sharpening immediately into clear-eyed readiness for London.",
                    "whole_life_pressure": "Evening BA flight from JFK to Heathrow; needs to drop by St. Mark briefly at noon to wish Naomi and Rafael well before leaving.",
                    "sensory_perceptions": {
                        "sight": "Bright winter light across the oak counter; plain stitched black notebook sliding smoothly into his wool coat.",
                        "hearing": "Two crisp phone chimes landing almost in unison.",
                        "touch_and_kinesthetics": "Warm ceramic mug in one hand; Simone's steady palm lingering lightly over his pocket.",
                        "smell": "Fresh black coffee and toasted sourdough.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Surrendering the brass lighter permanently into Greg Okafor's File 44-B evidence envelope in Season One."],
                    "emotions": {
                        "surface_emotion": "composed_clear_readiness",
                        "hidden_underlying_emotion": "deep_anchored_warmth_carrying_her_notebook_instead_of_any_prop",
                    },
                    "needs": ["Board Heathrow tonight unarmed and meet Hannah Doyle squarely on Sloane Square's floor Monday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear morning poise balancing genuine tenderness with fierce pride in her own upcoming matinee.",
                    "whole_life_pressure": "Sunday matinee half-hour call at 1:30 PM; Montreal line producer still waiting on January snow-test dates.",
                    "sensory_perceptions": {
                        "sight": "Julian's packed single wool bag sitting neat beside her radiator.",
                        "hearing": "Daniel's brisk confirmation ping arriving on Julian's phone.",
                        "touch_and_kinesthetics": "Warm linen sleeve of Julian's shirt beneath her palm.",
                        "smell": "Brewed coffee and cold winter air off the window sash.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Reading Nadia's morning fact-check at this exact table five days ago while Julian prioritized her Montreal page first."],
                    "emotions": {
                        "surface_emotion": "lucid_wry_warmth",
                        "hidden_underlying_emotion": "quiet_certainty_that_julian_is_walking_into_london_whole",
                    },
                    "needs": ["Send Julian off fed and clear-headed, then step onstage for Sunday matinee"],
                    "intentions": "Toast sourdough, read Nadia's full column over breakfast, and let Julian catch Heathrow clean.",
                    "internal_monologue": "A plain stitched notebook instead of brass metal, and Nadia calling Naomi Delgado unrepeatable in Sunday's Times. Go face Sloane Square clean, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Taut, focused solitude preparing Royal Court's empty downstairs stage for Monday 2:30 PM.",
                    "whole_life_pressure": "Her Dublin sister is flying into Gatwick Tuesday for Christmas; Hannah wants Monday's decision clean before family arrives.",
                    "sensory_perceptions": {
                        "sight": "Daniel's Scene One printed on crisp white A4 paper with zero pencil marks on her Islington kitchen table.",
                        "hearing": "Sunday afternoon rain tapping London brick.",
                        "touch_and_kinesthetics": "Cold tea mug held steady between both palms.",
                        "smell": "Damp winter pavement and black tea.",
                        "taste": "Strong Irish breakfast tea.",
                    },
                    "triggered_memories": ["Standing under Donmar's harsh work lamp in October 2023 listening to Julian tell her to 'break cleaner on the comma.'"],
                    "emotions": {
                        "surface_emotion": "cool_exacting_restraint",
                        "hidden_underlying_emotion": "sharp_unadmitted_hunger_to_act_daniel_scene_one_if_julian_actually_passes_her_test",
                    },
                    "needs": ["Draft her exact non-negotiable No-Ghosts Covenant clauses before Monday 2:30 PM"],
                    "intentions": "Set two wooden chairs on Royal Court's empty stage tomorrow afternoon and test whether Julian reaches for a director cue when she intentionally baits him.",
                    "internal_monologue": "He said yes in six words without Martha or press. Tomorrow at two-thirty I will stop dead on page four, hand him an opening to play Svengali again, and watch what his hands do.",
                    "offscreen_activity": "Drafts her strict No-Ghosts rehearsal clauses in Islington and plans an intentional cold-read trap on page four of Winter Quarters to test Julian live on Royal Court's empty stage Monday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": script84},
        "player_handoff": {
            "active_dilemma": "Sunday's Times rave lifts Naomi while Finch fires a Clause 14 derivative-work warning; Julian flies solo to London overnight to meet Hannah Doyle alone on Sloane Square's empty downstairs stage.",
            "prompt": "Jump ahead twenty-six hours and fifteen minutes across the Atlantic to Monday afternoon, Dec 21, at 2:30 PM GMT on Royal Court's empty downstairs stage in Sloane Square with Hannah Doyle.",
        },
    }

    return [(p81, beat81), (p82, beat82), (p83, beat83), (p84, beat84)]


def build_chunk_08_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 85-88: Sloane Square Empty Stage & No-Ghosts Covenant, Royal Court Boardroom & Gareth Price, Alistair Finch Confrontation, Transatlantic Parity Friction."""

    # =========================================================================
    # BEAT 85: Mon Dec 21, 2026 - 14:30:00Z (2:30 PM GMT, +1d 2h 15m)
    # London — Royal Court Downstairs Empty Stage.
    # Julian arrives alone (no Martha, no press). Hannah Doyle tests him live
    # on Scene One of Winter Quarters, intentionally baiting his 2023 Donmar
    # Svengali instinct on page four. Julian refuses the trap cleanly, and
    # Hannah plants NEW COMPLEX TRIGGER #1: trg_winter_quarters_no_ghosts_protocol.
    # =========================================================================
    p85 = (
        "I jump ahead twenty-six hours and fifteen minutes across the Atlantic to Monday afternoon, December 21, at "
        "2:30 PM GMT on Royal Court's bare black downstairs stage in Sloane Square, setting my rain-damp wool coat "
        "on the front apron without Martha, without press, and without touching a single chair Hannah Doyle placed "
        "under the lone overhead work lamp. When Hannah reads four devastating pages of Daniel's Winter Quarters "
        "aloud opposite me, stops dead on the final line of Scene One, and intentionally baits my old Donmar habit "
        "by demanding I tell her which personal scar to open so the comma bleeds cleanly, I lay Simone's plain "
        "blank stitched notebook flat on my knee, keep both hands open, and refuse the trap outright: "
        '"I am not going to tell you where to bleed on page four, Hannah, and I am never touching your biography '
        'in a rehearsal room again. In October twenty-twenty-three I broke your trust because I preferred control '
        'to listening, and you owe me zero absolution for that year. On page four, Daniel\'s woman is not asking '
        'for pity; she is deciding whether to lock her brother out of the probate house before the snow melts. '
        'You decide where the breath lands. Tell me your exact conditions for walking onto this floor in January, '
        'and put them in ink right now."'
    )
    script85 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - AFTERNOON",
        "",
        "London winter rain hums faintly beyond brick walls. Under one bare work lamp, two plain wooden chairs face each other across black boards. Hannah Doyle lowers page four of Winter Quarters sharply onto her knee, fixing Julian with unblinking scrutiny.",
        "",
        "HANNAH",
        "Stop right there, Julian. Page four, top of the break. Go on, direct me the way you did at the Donmar three Octobers ago. Tell me I am protecting myself on the comma. Tell me what private wreck from Dublin I ought to drag onto these boards so the line bleeds cleaner for Sloane Square.",
        "",
        "Julian sets the plain black stitched notebook open on his knee, blank pages facing up, both palms resting flat on his thighs.",
        "",
        "JULIAN",
        "I am not going to tell you where to bleed on page four, Hannah, and I am never touching your biography in a rehearsal room again. In October twenty-twenty-three I broke your trust because I preferred control to listening, and you owe me zero absolution for that year. On page four, Daniel's woman is not asking for pity; she is deciding whether to lock her brother out of the probate house before the snow melts. You decide where the breath lands. Tell me your exact conditions for walking onto this floor in January, and put them in ink right now.",
        "",
        "Silence settles across the empty tiered seats. Hannah studies his empty hands and blank notebook for two cool beats before pulling a folded sheet from her cardigan pocket and setting it squarely between their shoes.",
        "",
        "HANNAH",
        f"""Good. Because if you had given me one syllable of rhythmic coaching right then, you would have been back on the Piccadilly Line to Heathrow by three o'clock. Do not mistake this for forgiveness, Julian; we are not friends, and Daniel's Scene One is the only reason I am sitting under this lamp. {sc("M", "person_or_agent", "npc_hannah", 50, {"location": "royal_court_downstairs", "emotional": "stark_earned_acknowledgment -> exacting_guarded_consent", "knowledge_gained": "Tested Julian live on page four of Winter Quarters and confirmed he refused her deliberate Donmar Svengali bait"}, "Hannah Doyle verified Julian refused to mine her biography or dictate her cadence during their solo Sloane Square cold read")}""",
        "Read my No-Ghosts Covenant aloud before we walk upstairs to Tessa and Equity UK deputy Gareth Price at five. First: I hold unilateral call-stop veto over any rehearsal note touching an actor's personal biography or off-script emotional mining. Second: every text cut requires simultaneous sign-off by Daniel under Guild rules and Gareth Price on open daily minutes. Third: zero private off-floor rehearsals and zero press-embargo favors between you and me.",
        "",
        "Julian lifts the folded page cleanly without blinking as Hannah rises from her wooden chair, buttoning her dark wool coat.",
        "",
        "HANNAH",
        f"""Break one line of that covenant in January and my starring contract voids on the spot, Equity UK releases File Forty-Four-B and your Donmar memo straight to the London press, and I walk out in broad daylight. Still want to sign it at five o'clock, Julian? {sc("N", "rule_or_effect", "trg_winter_quarters_no_ghosts_protocol", 75, {"name": "The Sloane Square Cold-Read & No-Ghosts Covenant", "activation_status": "active", "condition": "Governs all London Winter Quarters rehearsals under trg_royal_court_open_minutes: Hannah Doyle holds unilateral call-stop floor veto over any directorial note invoking personal biography, emotional extraction, or coercive cadence cues; every textual cut requires simultaneous written sign-off by Daniel and Equity UK deputy Gareth Price logged on open daily call-sheet minutes; zero private off-floor sessions or press favors between Julian and cast. Violating any clause triggers immediate verbatim public logging, voids Hannah's starring contract upon breach refusal, and authorizes public release of Exhibit A File 44-B and Julian's 2023 Donmar memo to London press.", "exceptions": ["Actor-initiated written medical or union welfare consultation with Equity UK deputy Gareth Price present", "Emergency stage safety stops called by Royal Court stage management"], "hard_invariants": ["Bars Svengali biographical mining permanently in London without granting Julian cheap absolution for 2023 Donmar; turns every rehearsal slip into a documented public accountability test"], "intensity_driver": "hannah_doyle_solo_empty_stage_ratification_terms", "cooldown_or_timer_hours": 168.0}, "Hannah Doyle planted the binding No-Ghosts Covenant after Julian passed her solo Sloane Square empty-stage test", trigger_id="trg_winter_quarters_no_ghosts_protocol", targets=["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"])}""",
        "",
        "Across the silent empty house, rain drumming on the roof fills the pause before five o'clock.",
    ])

    beat85 = {
        "turn_metadata": {
            "beat_id": 85,
            "scene_title": "Two Chairs on Sloane Square",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2026-12-21T14:30:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 | 2:30 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 2h 15m across overnight JFK->Heathrow flight from Sunday Dec 20 12:15:00Z to Monday Dec 21 14:30:00Z (2:30 PM GMT London).",
            "why_cut_here": "Pays off Beat 80's central London crucible directly: Julian faces Hannah Doyle alone on Sloane Square's empty stage, refuses her deliberate 2023 Donmar Svengali bait cleanly without seeking cheap forgiveness, and receives New Complex Trigger #1 (trg_winter_quarters_no_ghosts_protocol) setting up Beat 90's explosive live collision.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants concrete proof Julian will not resurrect 2023 Donmar habits and wants binding institutional teeth before starring; Julian wants her genuine creative partnership on Winter Quarters without fake absolution.",
                    "what_if_they_fail": "One Svengali cadence cue ends Royal Court's Spring 2027 play on the spot and sends Julian back to Heathrow empty-handed.",
                    "why_now": "2:30 PM Monday in London, two and a half hours before Royal Court's 5 PM board review.",
                },
                "value_charge_flip": "hannah_test: adversarial_skepticism -> binding_guarded_compact",
                "active_opposition_and_clock": "2023 Donmar scar + Hannah's unilateral veto covenant + 5:00 PM Royal Court board vote.",
                "someone_behaves_badly": "Hannah deliberately lays a cold, stinging trap on page four, daring Julian to extract her private Dublin wounds in front of an empty house before admitting she tested him.",
            },
            "core_problem": "IS: Three years after Donmar, words alone cannot prove Julian outgrew director-as-puppet-master ego. SHOULD: Real accountability welcomes hard external guardrails owned by the actor.",
            "pressure_and_dilemma": "Signing Hannah's No-Ghosts Covenant strips Julian of every private rehearsal refuge and turns any future slip into an official Equity UK record—yet refusing kills Daniel's world premiere today.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Interlocks directly with newly planted trg_winter_quarters_no_ghosts_protocol ahead of Monday's 5 PM board ratification.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Fulfills the actor-ratified London accountability pillar strictly on Hannah Doyle's terms.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Holding steady in New York after Nadia Osei's Sunday Times feature boosted Naomi Delgado's week.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian carries Simone's plain stitched notebook onto Sloane Square's stage instead of any psychological prop.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian refused her deliberate page-four Donmar bait without flinching or begging for forgiveness",
                        "Julian arrived alone with zero producers, zero press, and a plain blank stitched notebook",
                        "She laid down the binding No-Ghosts Covenant for 5 PM ratification before Tessa and Gareth Price",
                    ],
                    "falsely_believes": [
                        "Having Gareth Price log every rehearsal note into Royal Court's board packet keeps the room completely safe from outside press leaks",
                    ],
                    "hides": [
                        "Sharp creative electricity—Daniel's Scene One felt unmistakably alive coming off her tongue in this empty room",
                    ],
                    "must_not_know": [
                        "That a Royal Court board trustee dining with Alistair Finch will eventually leak Gareth Price's internal open-minutes log in Beat 96",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian will sign her No-Ghosts Covenant at five o'clock because he finally respects hard teeth over flattery",
                    ],
                },
            },
            "cause_and_effect": "Julian flew alone to London unarmed in Beat 84 -> Because of that, Hannah Doyle runs a live page-four Donmar trap on Sloane Square's empty boards, watches Julian refuse Svengali control cleanly, and lays down trg_winter_quarters_no_ghosts_protocol -> Irreversible consequence: Winter Quarters advances to Royal Court's 5 PM board vote under the strictest actor-veto accountability pact in London.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Weeps softly after Julian apologizes for 2023 and embraces him as a forgiven friend.",
                    "original_chosen_reaction": "Baits him coldly with Donmar phrasing, confirms his hands stayed empty, states bluntly they are not friends, and drops a razor-sharp written covenant onto the floor between their shoes.",
                    "new_light_reframe": "Protects zero-cheap-absolution integrity while making Hannah an unforgettable prestige-TV peer.",
                    "voice_fingerprint_check": "Crisp, unsentimental Dublin-in-London bite ('you would have been back on the Piccadilly Line to Heathrow by three o'clock').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep jet-lagged clarity sharpening every instinct away from control toward pure textual listening.",
                    "whole_life_pressure": "Slept three hours on the Heathrow flight; rain chill still clinging to his coat sleeves.",
                    "sensory_perceptions": {
                        "sight": "One stark overhead work lamp illuminating Hannah's folded covenant page on scuffed black boards.",
                        "hearing": "London winter rain pattering steadily above the empty Sloane Square auditorium.",
                        "touch_and_kinesthetics": "Plain stitched notebook warm against his knee; crisp folded A4 paper lifted between fingers.",
                        "smell": "Old London theater plaster, damp wool, cold rain.",
                        "taste": "Bitter airline coffee.",
                    },
                    "triggered_memories": ["Standing under a single work lamp at the Donmar Warehouse three years ago watching Hannah walk out without turning back."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_respect",
                        "hidden_underlying_emotion": "fierce_quiet_relief_that_he_did_not_flinch_when_she_tested_him",
                    },
                    "needs": ["Sign Hannah's No-Ghosts Covenant cleanly before Tessa and Gareth Price at 5 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective armor forged in 2023 colliding with genuine artistic excitement over Daniel's probate scene.",
                    "whole_life_pressure": "Her sister's Dublin flight lands at Gatwick tomorrow afternoon; still needs groceries in Islington tonight.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands resting calm beside a completely blank stitched notebook.",
                        "hearing": "Julian naming the exact October 2023 breach without softening one word.",
                        "touch_and_kinesthetics": "Heavy wool coat buttons fastening crisply under her thumb.",
                        "smell": "Cold rain, wooden stage dust, sharp wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Swearing to herself on the Northern Line in 2023 that she would never again surrender a rehearsal room to a director's vanity."],
                    "emotions": {
                        "surface_emotion": "razor_unsentimental_command",
                        "hidden_underlying_emotion": "startled_respect_that_he_actually_passed_her_page_four_test",
                    },
                    "needs": ["Lock her No-Ghosts Covenant into Royal Court's permanent Equity UK record at 5 PM"],
                    "intentions": "Walk upstairs to Tessa's boardroom and watch Julian put his signature beneath Gareth Price's stamp.",
                    "internal_monologue": "He did not touch my breath, did not beg for friendship, and saw straight to the probate house keys on page four. Fine. Put it in Equity ink at five o'clock and we see what January brings.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical British trade-union discipline verifying every clause of Greg Okafor's File 44-B letter.",
                    "whole_life_pressure": "Two West End pantomime overtime grievances still sitting in his Euston inbox before Christmas break.",
                    "sensory_perceptions": {
                        "sight": "Actors' Equity US embossed seal on Exhibit A File 44-B sitting cleanly in Royal Court's board folder.",
                        "hearing": "Tessa Byrne's kettle boiling briskly down the Sloane Square corridor.",
                        "touch_and_kinesthetics": "Stiff red Equity UK binder tabs under his thumb.",
                        "smell": "Instant coffee and wet Chelsea pavement.",
                        "taste": "Strong builder's tea.",
                    },
                    "triggered_memories": ["Reviewing Hannah Doyle's 2023 informal Donmar welfare note three years ago when no formal charter existed."],
                    "emotions": {
                        "surface_emotion": "dry_procedural_watchfulness",
                        "hidden_underlying_emotion": "genuine_professional_interest_in_exporting_open_rehearsal_minutes_across_london",
                    },
                    "needs": ["Witness Hannah's covenant and Julian's signature cleanly at 5 PM"],
                    "intentions": "Review Daniel's Guild scans with Tessa before inviting Julian and Hannah into the boardroom.",
                    "internal_monologue": "Greg Okafor in New York did proper union work on File 44-B. If Kaczmarek signs Hannah's No-Ghosts terms with zero lawyer edits, Royal Court sets a precedent half the West End will hate.",
                    "offscreen_activity": "Arrives early at Royal Court's upstairs boardroom with Equity UK stamp seals, verifying Exhibit A File 44-B and Julian's 2023 Donmar memo beside Tessa Byrne ahead of 5 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script85},
        "player_handoff": {
            "active_dilemma": "Julian passed Hannah's solo page-four Donmar trap without flinching, and Hannah just laid down her binding No-Ghosts Covenant for 5 PM ratification before Tessa Byrne and Equity UK deputy Gareth Price.",
            "prompt": "Step forward two hours and forty minutes to 5:10 PM GMT upstairs in Royal Court's Sloane Square boardroom with Tessa Byrne, Hannah Doyle, and Equity UK deputy Gareth Price.",
        },
    }

    # =========================================================================
    # BEAT 86: Mon Dec 21, 2026 - 17:10:00Z (5:10 PM GMT, +2h 40m)
    # London — Royal Court Boardroom, Sloane Square.
    # Tessa Byrne, Equity UK Deputy Gareth Price (45), and Hannah Doyle ratify
    # Winter Quarters for Spring 2027 downstairs under trg_royal_court_open_minutes
    # + trg_winter_quarters_no_ghosts_protocol, sealing File 44-B and Julian's
    # 2023 Donmar memo. Immediately afterward, Tessa's chair relays Alistair
    # Finch's formal High Court Clause 14 derivative-work warning to Royal Court's insurer!
    # =========================================================================
    p86 = (
        "I step forward two hours and forty minutes to Monday evening, December 21, at 5:10 PM GMT inside Royal "
        "Court's narrow upstairs boardroom overlooking Sloane Square's winter lights, where Tessa Byrne, Hannah "
        "Doyle, and Equity UK deputy Gareth Price sit beside the open dossier holding Actors' Equity Exhibit A "
        "File Forty-Four-B and my signed October twenty-twenty-three Donmar disclosure memorandum. Signing my full "
        "name cleanly beneath Hannah's No-Ghosts Covenant without asking Gareth to soften a single line, I slide "
        "the stamped packet across the baize table right as Tessa's phone lights up with an urgent message from "
        "her board chair regarding Alistair Finch's solicitors: "
        '"Signed as written, Gareth, with zero lawyer edits and zero private clauses. Log Exhibit A File '
        'Forty-Four-B and my Donmar disclosure straight into Royal Court\'s permanent record so every actor who '
        'walks onto that floor on January fourth reads the full history before page one. Now tell us straight '
        'what your board chair just sent you, Tessa, because I already know Alistair Finch did not sit on his '
        'hands after losing two Mayfair trustees over breakfast Thursday."'
    )
    script86 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - UPSTAIRS BOARDROOM - EVENING",
        "",
        "Sloane Square bus lights blur through rain-streaked sash glass. Julian signs cleanly beneath Hannah Doyle's No-Ghosts Covenant and slides the stamped packet across dark oak to Equity UK deputy Gareth Price, forty-five, broad-shouldered in a tweed jacket.",
        "",
        "JULIAN",
        "Signed as written, Gareth, with zero lawyer edits and zero private clauses. Log Exhibit A File Forty-Four-B and my Donmar disclosure straight into Royal Court's permanent record so every actor who walks onto that floor on January fourth reads the full history before page one. Now tell us straight what your board chair just sent you, Tessa, because I already know Alistair Finch did not sit on his hands after losing two Mayfair trustees over breakfast Thursday.",
        "",
        "Gareth Price stamps the corner with crisp red Equity UK ink, nodding once without sentimentality toward Hannah and Julian.",
        "",
        "GARETH",
        f"""Counter-stamped at five-eleven PM. Exhibit A File Forty-Four-B from Greg Okafor in New York, your signed Donmar memorandum, our Open-Minutes Charter, and Hannah's No-Ghosts Covenant are now binding union record for Spring twenty-twenty-seven. Every rehearsal note goes onto the open daily sheet, Julian; no back-corridor whispers, no exceptions. {sc("M", "person_or_agent", "npc_gareth", 50, {"location": "royal_court_boardroom", "age": 45, "role": "equity_uk_deputy", "emotional": "crisp_unsentimental_union_authority", "knowledge_gained": "Counter-stamped Julian's unmodified signature under trg_royal_court_open_minutes and trg_winter_quarters_no_ghosts_protocol alongside File 44-B"}, "Equity UK deputy Gareth Price formally ratified Royal Court's Open-Minutes Charter and Hannah Doyle's No-Ghosts Covenant")}""",
        "",
        "Hannah folds her signed carbon copy cleanly into her leather tote, watching Tessa's face sharpen over her glowing phone.",
        "",
        "HANNAH",
        "Well, Tessa? You have my name on the spring contract and Gareth's red ink dry on the table. Why does our chair sound like somebody set fire to the tea trolley?",
        "",
        "Tessa lays her phone flat on the oak table, reading aloud with brisk, clipped London precision.",
        "",
        "TESSA",
        f"""First, the good news: our board chair just ratified Winter Quarters downstairs for Spring twenty-twenty-seven with January fourth table work locked, contingent on clean production insurance. {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "royal_court_ratified_winter_quarters_spring_2027_under_finch_ip_challenge"}, "Royal Court formally ratified Winter Quarters for Spring 2027 even as Finch served a derivative-work notice to the theater's insurer")}""",
        f"""Second, ten minutes ago Alistair Finch's High Court solicitors copied both our chair and our production insurer on a formal notice alleging Daniel's Winter Quarters is a derivative work built out of Clause Fourteen development sessions for The Glass Porch. Our chair wants Daniel's dated Brooklyn notebooks physically verified in London by January fourth, or the insurer stalls our opening guarantee. {sc("M", "person_or_agent", "npc_tessa", 25, {"emotional": "crisp_operational_command -> sharp_embattled_resolve", "knowledge_gained": "Learned Finch's solicitors copied Royal Court's board chair and production insurer with a Clause 14 derivative-work challenge targeting Winter Quarters' insurance clearance"}, "Tessa received her chair's urgent warning about Finch's derivative-work filing to Royal Court's insurer")}""",
        "",
        "GARETH",
        "Bloody clever commercial nuisance, Tessa. They do not need to win in High Court; they only need two nervous underwriters to wobble over Christmas week.",
        "",
        "HANNAH",
        "Daniel kept every dated page from Row Four Seat One, did he not? Tell him to bring his Brooklyn notebooks straight onto the Heathrow plane January third. Oh, and Julian, your concierge just rang reception downstairs: Alistair Finch is sitting in the hotel lounge across the square waiting to buy you a drink.",
    ])

    beat86 = {
        "turn_metadata": {
            "beat_id": 86,
            "scene_title": "Red Equity Ink & High Court Smoke",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2026-12-21T17:10:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 | 5:10 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from Monday Dec 21 14:30:00Z downstairs stage to 17:10:00Z upstairs boardroom.",
            "why_cut_here": "Seals the Season 2 Act II institutional triumph (Royal Court ratifies Winter Quarters under Gareth Price's red Equity UK stamp) while snapping straight into Finch's escalated counterstrike (copying Royal Court's insurer on Clause 14 derivative-work claims) AND announcing Finch is waiting in person across Sloane Square right now.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa, Hannah, and Gareth want Winter Quarters locked cleanly under union accountability; Finch wants Royal Court's underwriters to stall production insurance over Christmas.",
                    "what_if_they_fail": "If underwriters freeze Royal Court's insurance guarantee, January 4 table work collapses before page one.",
                    "why_now": "5:10 PM Monday—ten minutes after ratification, Finch's solicitors hit the insurer AND Finch sits waiting across Sloane Square.",
                },
                "value_charge_flip": "royal_court_ratification: signed_triumph -> underwriter_squeeze",
                "active_opposition_and_clock": "January 4 underwriter verification deadline + Alistair Finch waiting live across Sloane Square.",
                "someone_behaves_badly": "Alistair Finch bypasses normal courtesy to copy Royal Court's third-party production insurer directly on an unverified derivative-work smear.",
            },
            "core_problem": "IS: Royal Court ratified Winter Quarters on pure artistic and ethical merits, yet commercial insurers hate High Court threats regardless of merit. SHOULD: Documentary Guild truth must neutralize legal smoke before London's trustees blink.",
            "pressure_and_dilemma": "Ignoring Finch lets him whisper freely to Royal Court's trustees over Christmas; meeting him face-to-face across Sloane Square walks straight into whatever second knife Arthur Lindholm armed him with.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Formally counter-stamped by Equity UK deputy Gareth Price alongside Exhibit A File 44-B and Julian's 2023 Donmar memo.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Signed cleanly by Julian and Hannah with zero lawyer edits, binding January 4 table work.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Secures the Royal Court world premiere slot even as Finch escalates legal warfare against it.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Quiet in New York while St. Mark's post-holiday January advance quietly tightens offscreen.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Scheduled transatlantic video check-in with Simone tomorrow morning EST.",
                },
            ],
            "who_knows_what": {
                "npc_gareth": {
                    "knows": [
                        "Julian signed Hannah's No-Ghosts Covenant and Royal Court's Open-Minutes Charter unmodified",
                        "Exhibit A File 44-B and Julian's 2023 Donmar disclosure sit permanently in Royal Court's board dossier",
                        "Finch copied Royal Court's production insurer on a Clause 14 derivative-work challenge",
                    ],
                    "falsely_believes": [
                        "Every trustee on Royal Court's board respects union confidentiality around internal open-minutes logs",
                    ],
                    "hides": [
                        "Dry admiration seeing an American director sign hard Equity UK terms without bringing a single barrister",
                    ],
                    "must_not_know": [
                        "That one trustee on Tessa's own board still shares confidential memos with Alistair Finch",
                    ],
                    "nested_tom": [
                        "Gareth believes Daniel's dated Brooklyn notebooks will shut down Finch's insurer scare quickly on January 4",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Board ratified Winter Quarters downstairs for Spring 2027 subject to clean production insurance",
                        "Finch's solicitors served Royal Court's insurer and chair with a Clause 14 derivative-work notice",
                        "Alistair Finch is sitting in Julian's hotel lounge across Sloane Square right now",
                    ],
                    "falsely_believes": [
                        "Finch's primary weapon is the Clause 14 insurer threat rather than buying out Royal Court's private co-production guarantee fund",
                    ],
                    "hides": [
                        "Sharp unease that her board chair forwarded Finch's solicitors' letter within ten minutes of ratification",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Zurich syndicate is quietly approaching Royal Court's private spring guarantee backers",
                    ],
                    "nested_tom": [
                        "Tessa believes Alistair is waiting across the square to try intimidating Julian personally now that ratification passed",
                    ],
                },
            },
            "cause_and_effect": "Hannah handed Julian her No-Ghosts Covenant in Beat 85 -> Because of that, Julian signs unmodified before Gareth Price and Tessa ratifies Winter Quarters, prompting Finch's solicitors to hit Royal Court's insurer and Finch to wait across Sloane Square -> Irreversible consequence: London's spring slate is officially live under Equity UK law, setting up a direct face-to-face collision with Alistair Finch tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gareth",
                    "obvious_cliche_reaction": "Gives a rousing moral speech about union solidarity.",
                    "original_chosen_reaction": "Stamps the packet with red ink, diagnoses Finch's underwriter tactic in one blunt sentence, and treats accountability as dry everyday union paperwork.",
                    "new_light_reframe": "Grounds Royal Court's institutional reality with authentic British trade-union dry wit.",
                    "voice_fingerprint_check": "Crisp UK union deputy phrasing ('Bloody clever commercial nuisance, Tessa').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean steadiness after signing without armor, instantly alert at hearing Alistair Finch is sitting across Sloane Square.",
                    "whole_life_pressure": "Jet lag pressing behind his eyes; promised Simone he would call tomorrow morning EST once Monday settled.",
                    "sensory_perceptions": {
                        "sight": "Bright red Equity UK stamp drying cleanly over his dark ink signature.",
                        "hearing": "Sloane Square buses sighing through rain outside the sash window.",
                        "touch_and_kinesthetics": "Heavy oak boardroom table solid beneath his elbow.",
                        "smell": "Stamp ink, damp tweed, strong black tea.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing beside St. Mark's steel freight-elevator shelf two weeks ago when Alistair Finch first smiled and offered $300K."],
                    "emotions": {
                        "surface_emotion": "cool_unruffled_focus",
                        "hidden_underlying_emotion": "sharp_curiosity_about_why_finch_came_in_person_after_losing_trustees",
                    },
                    "needs": ["Meet Alistair Finch in daylight/public without letting him dictate terms and discover what second angle Zurich is running"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran union skepticism softening slightly into real respect after Julian signed zero-edit terms.",
                    "whole_life_pressure": "Needs the 6:15 PM train back out of Victoria Station before commuter delays worsen.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's crisp US Equity seal resting neatly beside his own UK stamp.",
                        "hearing": "Tessa reading Finch's High Court wording aloud.",
                        "touch_and_kinesthetics": "Smooth wooden rubber-stamp handle set back in his briefcase.",
                        "smell": "Ink pad and damp wool.",
                        "taste": "Lukewarm tea.",
                    },
                    "triggered_memories": ["Watching two West End producers bury an Equity deputy's complaints under underwriter scares in 2021."],
                    "emotions": {
                        "surface_emotion": "blunt_procedural_calm",
                        "hidden_underlying_emotion": "quiet_determination_to_keep_sloane_square_open_minutes_airtight",
                    },
                    "needs": ["File the signed charter at Equity UK headquarters tomorrow morning before Christmas closure"],
                    "intentions": "Pack the counter-stamped originals into his briefcase and shake Julian's hand once briskly.",
                    "internal_monologue": "Zero lawyer edits and a clean Donmar disclosure in his own hand. If Alistair Finch wants to bully this production, he is going to run straight into Equity UK first.",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce institutional grit colliding with sharp awareness of how fragile theater board politics get during winter funding gaps.",
                    "whole_life_pressure": "Royal Court's spring co-production budget still needs £380,000 in final private guarantee sign-off by mid-January.",
                    "sensory_perceptions": {
                        "sight": "Her board chair's terse email glaring bright white on her phone screen.",
                        "hearing": "Gareth accurately naming the underwriter wobble tactic.",
                        "touch_and_kinesthetics": "Cool glass screen resting under her thumb.",
                        "smell": "Wet London air and boardroom tea.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Defending Royal Court's downstairs programming against nervous private donors three springs ago."],
                    "emotions": {
                        "surface_emotion": "razor_executive_control",
                        "hidden_underlying_emotion": "real_concern_over_which_trustees_are_listening_to_finch",
                    },
                    "needs": ["Get Daniel's physical notebooks to Royal Court's underwriters by January 4 and keep Julian cool tonight"],
                    "intentions": "Walk Julian to the street door and remind him not to hand Finch a single unrecorded phrase.",
                    "internal_monologue": "Ratification is ours, Hannah is signed, and Gareth's stamp is dry. Now keep the underwriters calm until January fourth and watch every trustee who drinks in Mayfair.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Cool satisfaction seeing her covenant counter-stamped into permanent Equity record.",
                    "whole_life_pressure": "Dinner with an old Dublin friend in Chelsea at 7 PM.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady handwriting below her own name.",
                        "hearing": "Reception's message about Alistair Finch waiting across the square.",
                        "touch_and_kinesthetics": "Stiff leather tote strap settled cleanly on her shoulder.",
                        "smell": "Rain and old theater timber.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Watching commercial West End producers treat actors like disposable furniture whenever High Court lawyers wrote letters."],
                    "emotions": {
                        "surface_emotion": "dry_wry_watchfulness",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_already_forming_around_daniel_new_play",
                    },
                    "needs": ["Leave Julian to handle Finch in public without crossing into private director-actor chumminess"],
                    "intentions": "Hand Tessa her January 4 schedule sheet and exit into Sloane Square rain cleanly.",
                    "internal_monologue": "Alistair Finch sitting across the square means Nadia Osei's Times story drew real blood. Good. Let Julian handle him in full public view.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial Mayfair poise masking genuine anger over losing two charity trustees to Nadia Osei's print dispatch.",
                    "whole_life_pressure": "Arthur Lindholm just forwarded St. Mark's latest Paragraph 7 January advance printout (91.8%) from Zurich twenty minutes ago.",
                    "sensory_perceptions": {
                        "sight": "Amber hotel bar sconces reflecting off his untouched scotch tumbler across Sloane Square.",
                        "hearing": "Soft jazz piano and wet umbrellas folding at the lobby threshold.",
                        "touch_and_kinesthetics": "Crisp folded Zurich advance sheet tucked neatly inside his cashmere breast pocket.",
                        "smell": "Peat scotch, polished mahogany, winter rain.",
                        "taste": "Single malt.",
                    },
                    "triggered_memories": ["Arthur Lindholm saying calmly on the phone an hour ago: 'Let him celebrate Royal Court's empty chairs while Martha's January floor drops under ninety-two.'"],
                    "emotions": {
                        "surface_emotion": "velvet_predatory_civility",
                        "hidden_underlying_emotion": "cold_relish_holding_two_knives_while_julian_only_sees_one",
                    },
                    "needs": ["Rattle Julian tonight with St. Mark's 91.8% January advance while keeping Lindholm's real move on Royal Court's guarantee fund completely hidden"],
                    "intentions": "Offer Julian a civil drink, mock the Clause 14 underwriter squeeze, and drop the 91.8% Zurich number cleanly across the table.",
                    "internal_monologue": "Let Julian and Daniel spend Christmas waving Brooklyn notebooks at Royal Court's insurer. By the time he notices St. Mark bleeding toward ninety-one-point-eight in January, Arthur and I will already own the room behind Tessa's chair.",
                    "offscreen_activity": "Waits calmly in Julian's Sloane Square hotel lounge holding Arthur Lindholm's freshly forwarded 91.8% St. Mark January advance figure while concealing Lindholm's quiet approach to Royal Court's £380,000 spring guarantee backers.",
                },
            ],
        },
        "screenplay_beat": {"script": script86},
        "player_handoff": {
            "active_dilemma": "Royal Court just ratified Winter Quarters under Gareth Price's Equity UK stamp, Finch's solicitors copied the theater's insurer on a Clause 14 derivative-work warning, and Alistair Finch himself is waiting across Sloane Square.",
            "prompt": "Jump ahead three hours and thirty-five minutes to 8:45 PM GMT in the Sloane Square hotel lounge to face Alistair Finch in plain view.",
        },
    }

    # =========================================================================
    # BEAT 87: Mon Dec 21, 2026 - 20:45:00Z (8:45 PM GMT, +3h 35m)
    # London — Sloane Square Hotel Lounge.
    # Face-to-face confrontation with Alistair Finch! No cartoonish villainy:
    # razor-sharp West End commercial warfare. Finch waves the Clause 14
    # underwriter squeeze as distraction AND drops Arthur Lindholm's real knife:
    # Zurich's Paragraph 7 domestic feed shows St. Mark's post-holiday January
    # advance slipping to 91.8% right as Simone's Montreal calendar tightens!
    # =========================================================================
    p87 = (
        "I jump ahead three hours and thirty-five minutes past a quiet dinner alone over Daniel's pages to Monday "
        "night, December 21, at 8:45 PM GMT inside the wood-paneled lounge of my Sloane Square hotel, taking the "
        "chair directly opposite Alistair Finch in full sight of the bar staff without ordering a drink on his tab. "
        "When Finch smiles coldly over his untouched scotch, congratulates me on costing him two Mayfair charity "
        "trustees via Nadia Osei's freight-elevator dispatch, and lays down both his High Court Clause Fourteen "
        "insurer notice AND a crisp Zurich printout claiming St. Mark's post-holiday January advance just dipped "
        "to ninety-one-point-eight percent, I leave his paper untouched on the mahogany and answer him dead level: "
        '"Save the velvet manners, Alistair; you only sit in a damp Sloane Square lounge at nine o\'clock when '
        'your Duke of York\'s launch just lost oxygen. Daniel\'s dated Dramatists Guild notebooks bury your '
        'derivative-work circus the morning Royal Court\'s underwriters open them, and waving Arthur Lindholm\'s '
        'stolen Paragraph Seven advance sheet across a London bar only proves you two are terrified of facing '
        'Hannah Doyle onstage in April. Keep running your solicitors\' meter while Naomi Delgado and Rafael hold '
        'Forty-Fourth Street above ninety-two percent without a single dime of Zurich money."'
    )
    script87 = "\n".join([
        "INT. SLOANE SQUARE HOTEL LOUNGE - NIGHT",
        "",
        "Low brass lamps gleam over dark mahogany. Alistair Finch sits immaculate in charcoal wool beside an untouched scotch tumbler, sliding one crisp Zurich ledger sheet an inch across the table toward Julian.",
        "",
        "ALISTAIR",
        "First, my reluctant compliments on Nadia Osei's Thursday column, Julian. Turning a civil hallway conversation into a New York Times morality play cost my charity gala two very timid Mayfair trustees before lunch. Quite athletic.",
        "Second, enjoy your red Equity stamp upstairs tonight. My solicitors do not need to win a High Court copyright trial over Winter Quarters; they only need Royal Court's production underwriters to ask uncomfortable questions over Christmas. And while you play missionary in Chelsea, look at what Arthur's bound Paragraph Seven accounting feed transmitted from New York forty minutes ago: post-holiday January advance at St. Mark just slipped to ninety-one-point-eight percent.",
        "",
        "Julian does not touch the paper, resting both elbows calmly on the polished mahogany edge.",
        "",
        "JULIAN",
        "Save the velvet manners, Alistair; you only sit in a damp Sloane Square lounge at nine o'clock when your Duke of York's launch just lost oxygen. Daniel's dated Dramatists Guild notebooks bury your derivative-work circus the morning Royal Court's underwriters open them, and waving Arthur Lindholm's stolen Paragraph Seven advance sheet across a London bar only proves you two are terrified of facing Hannah Doyle onstage in April. Keep running your solicitors' meter while Naomi Delgado and Rafael hold Forty-Fourth Street above ninety-two percent without a single dime of Zurich money.",
        "",
        "Alistair sets two fingertips neatly on his scotch glass, his expression cooling into dry, unhurried amusement.",
        "",
        "ALISTAIR",
        f"""Ninety-one-point-eight percent is not a whisper, Julian; it is Martha Rosen's bridge lender default line minus two-tenths of a point, with January snow still ahead and Simone's Montreal film producers already rattling her calendar. {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "sloane_square_hotel_lounge", "emotional": "sharp_pragmatic_pressure -> glacial_tactical_precision", "knowledge_gained": "Confirmed Julian ratified Royal Court's open-minutes charter with Gareth Price and intends to counter Clause 14 via Daniel's dated Guild notebooks"}, "Alistair Finch confronted Julian in Sloane Square with Zurich's 91.8% January Broadway advance while disguising his deeper board strategy")}""",
        f"""You built such a noble, transparent little house across two oceans, Julian. Every note logged in public, every penny stretched to the decimal. Let us see what happens when two cities demand your body in the same week, and when you find out how much a London charity board really loves open minutes once private money gets nervous. {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "post_holiday_january_advance_dipping_to_91_8pct_below_92pct_floor"}, "Zurich's Paragraph 7 accounting feed revealed St. Mark's post-holiday January advance dipped to 91.8%, 0.2 points under Martha's bridge lender floor")}""",
        "",
        "Alistair folds the Zurich printout cleanly back into his breast pocket, drops a twenty-pound note beside his untouched glass, and rises smoothly.",
        "",
        "ALISTAIR",
        "Merry Christmas, Julian. Call Martha before breakfast, and do ask Simone whether Montreal has changed her January dates yet.",
    ])

    beat87 = {
        "turn_metadata": {
            "beat_id": 87,
            "scene_title": "Ninety-One Point Eight in Chelsea",
            "location_id": "sloane_square_hotel_lounge",
            "in_world_timestamp": "2026-12-21T20:45:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 | 8:45 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h 35m from Monday Dec 21 17:10:00Z boardroom to 20:45:00Z Sloane Square hotel lounge.",
            "why_cut_here": "Delivers a crisp prestige-TV antagonist confrontation: Finch weaponizes real Broadway math (91.8% January advance from Lindholm's bound Paragraph 7 feed) AND drops subtle foreshadowing of Beat 96's board-funding/open-minutes ambush while planting the exact seed that pushes Julian into Beat 88's transatlantic friction with Simone.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants to fracture Julian's focus across two cities and bait him into overreacting in New York; Julian wants to hold calm leverage without feeding Finch a single slip.",
                    "what_if_they_fail": "If Julian lets Finch's 91.8% shock pull him back into controlling crisis-triage mode, he damages trg_offstage_parity_vow with Simone tomorrow morning.",
                    "why_now": "8:45 PM Monday, forty minutes after Lindholm's Zurich feed clocked St. Mark's January advance at 91.8%.",
                },
                "value_charge_flip": "dual_front_confidence: steadied_by_ratification -> pinched_by_91_8pct_january_bleed",
                "active_opposition_and_clock": "91.8% January advance (-0.2 below lender default) + Finch's Clause 14 insurer squeeze + covert board pressure.",
                "someone_behaves_badly": "Alistair Finch gleefully dangles Martha's leaked 91.8% winter advance and Simone's Montreal rumors across a hotel table to poison Julian's sleep.",
            },
            "core_problem": "IS: Transparency and lean domestic financing leave zero financial fat when winter advance dips two-tenths beneath Martha's lender line. SHOULD: Holding two cities requires trusting ensemble peers without slipping back into anxious control.",
            "pressure_and_dilemma": "Finch's 91.8% figure is mathematically real—forcing Julian to choose tomorrow morning between honoring Simone's independent Montreal calendar or panicking over Martha's floor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Post-holiday January advance at 91.8% threatens the >=92% Broadway half of the compact right as Royal Court ratifies London.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Finch drops a chilling hint about how Royal Court trustees react to open minutes once private money gets nervous.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Now live and binding on January 4 table work; Finch knows Julian has zero closed-door margin left.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Dipping to 91.8% advance directly threatens Martha's unilateral recast trigger if January showcase week drops below 92%.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Finch's parting jab about Simone's Montreal January dates primes tomorrow morning's live transatlantic collision.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "St. Mark's post-holiday January advance dipped to 91.8% on Arthur Lindholm's Paragraph 7 accounting feed",
                        "Royal Court ratified Winter Quarters under Gareth Price's Equity UK stamp and Hannah Doyle's covenant",
                        "Daniel intends to clear underwriters via dated Brooklyn notebooks on January 4",
                    ],
                    "falsely_believes": [
                        "Julian will crack under dual-city stress and abandon either Martha's winter floor or Hannah's strict London rules",
                    ],
                    "hides": [
                        "That Arthur Lindholm's Zurich arts-trust syndicate is quietly moving to acquire Royal Court's £380,000 spring co-production guarantee fund behind Tessa Byrne's back",
                    ],
                    "must_not_know": [
                        "That Julian will later forge a personal royalty-forfeiture cure compact to rescue St. Mark in Beat 94",
                    ],
                    "nested_tom": [
                        "Alistair believes dropping 91.8% plus Simone's Montreal rumor tonight will make Julian overplay his hand on tomorrow's transatlantic call",
                    ],
                },
            },
            "cause_and_effect": "Nadia's NYT dispatch bruised Finch's Mayfair trustees and Royal Court ratified Winter Quarters in Beat 86 -> Because of that, Finch confronts Julian in Sloane Square with Lindholm's 91.8% January Broadway advance and plants doubt over Simone's Montreal dates -> Irreversible consequence: Julian carries sharpened dual-city anxiety straight into Tuesday's transatlantic call with Simone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Threatens Julian melodramatically with vague ruin.",
                    "original_chosen_reaction": "Pays £20 for an untouched scotch, cites an exact two-tenths decimal shortfall from Zurich's Paragraph 7 feed, and exits politely wishing Julian Merry Christmas.",
                    "new_light_reframe": "Makes Finch feel terrifyingly real—a polite West End operator fighting with balance sheets and timing.",
                    "voice_fingerprint_check": "Velvet Mayfair irony ('Quite athletic', 'Merry Christmas, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old strategist adrenaline quietly flaring beneath calm composure at hearing 91.8% paired with Simone's Montreal schedule.",
                    "whole_life_pressure": "Bone-deep jet lag at 9 PM London time after a twelve-hour day of high-wire stakes.",
                    "sensory_perceptions": {
                        "sight": "Twenty-pound note resting flat beside an untouched amber scotch glass.",
                        "hearing": "Finch's smooth leather heels crossing quietly out through the hotel vestibule.",
                        "touch_and_kinesthetics": "Polished mahogany edge cool under his forearms.",
                        "smell": "Peat scotch, rain-damp cashmere, wood polish.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Martha saying in Beat 65 that her domestic bridge lender triggers default at 91.9%, not 92.0%."],
                    "emotions": {
                        "surface_emotion": "cool_unyielding_poise",
                        "hidden_underlying_emotion": "sharp_sleepless_anxiety_over_january_math_pulling_him_back_toward_triage_control",
                    },
                    "needs": ["Verify 91.8% with Martha without letting crisis reflex corrupt tomorrow's call with Simone"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, disciplined enjoyment watching his surgical timing land behind Julian's calm eyes.",
                    "whole_life_pressure": "Private dinner at Brooks's Club in twenty minutes with one conservative Royal Court board trustee.",
                    "sensory_perceptions": {
                        "sight": "Julian's knuckles staying motionless on mahogany while his eyes register the exact decimal ninety-one-point-eight.",
                        "hearing": "Soft jazz piano fading behind the heavy glass lounge door.",
                        "touch_and_kinesthetics": "Crisp Zurich ledger folded warm inside his cashmere breast pocket.",
                        "smell": "Cold December drizzle along Sloane Street.",
                        "taste": "Dry winter night air.",
                    },
                    "triggered_memories": ["Watching overextended transatlantic directors collapse in February when they tried to run two hit rooms at once."],
                    "emotions": {
                        "surface_emotion": "urbane_effortless_amusement",
                        "hidden_underlying_emotion": "sharp_surgical_focus_heading_straight_to_his_royal_court_trustee_dinner",
                    },
                    "needs": ["Quietly cultivate his Royal Court board source tonight while Lindholm negotiates the £380K spring guarantee fund"],
                    "intentions": "Step into his waiting black cab and dine with his Royal Court board contact at Brooks's.",
                    "internal_monologue": "He held his face still, I will give him that. Still, ninety-one-point-eight hit home. Now let us go have claret with a Sloane Square trustee who already dislikes open rehearsal minutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Tense professional excitement mixed with honest dread over telling Julian and Martha tomorrow.",
                    "whole_life_pressure": "Katrin Lindstrom's Montreal production office just confirmed mandatory exterior snow-location camera tests locked for January 11 through 13.",
                    "sensory_perceptions": {
                        "sight": "Montreal flight confirmation PDF glowing bright on her laptop beside her Grove Street kitchen mug.",
                        "hearing": "West Village radiator ticking softly through afternoon chill.",
                        "touch_and_kinesthetics": "Warm wool sweater sleeves pulled tight over her wrists.",
                        "smell": "Chamomile tea and cold glass.",
                        "taste": "Warm honey.",
                    },
                    "triggered_memories": ["Making Julian promise Saturday night that five time zones would never turn them polite or evasive."],
                    "emotions": {
                        "surface_emotion": "clear_braced_honesty",
                        "hidden_underlying_emotion": "real_hope_that_julian_will_hear_her_career_milestone_before_panicking_over_martha_ledger",
                    },
                    "needs": ["Tell Julian first thing tomorrow morning EST about January 11-13 Montreal tests cleanly before calling Martha"],
                    "intentions": "Wait for Julian's 8:30 AM Tuesday video call and put January 11-13 straight on the table.",
                    "internal_monologue": "Katrin moved exterior snow tests right onto January eleventh through thirteenth because Quebec weather will not wait for Broadway. I am telling Julian first tomorrow morning, straight up, no apologizing.",
                    "offscreen_activity": "Receives final confirmation from Katrin Lindstrom's Montreal line producer locking her mandatory 3-day exterior snow-location test for January 11-13, preparing to tell Julian candidly on Tuesday morning's video call.",
                },
            ],
        },
        "screenplay_beat": {"script": script87},
        "player_handoff": {
            "active_dilemma": "Finch just dropped Zurich's real 91.8% January St. Mark advance across the table and hinted at Simone's Montreal calendar; tomorrow morning EST Julian faces Simone on transatlantic video.",
            "prompt": "Jump ahead sixteen hours and forty-five minutes to Tuesday afternoon London / Tuesday morning NYC (1:30 PM GMT / 8:30 AM EST, Dec 22) for your transatlantic video call with Simone.",
        },
    }

    # =========================================================================
    # BEAT 88: Tue Dec 22, 2026 - 13:30:00Z (1:30 PM GMT London / 8:30 AM EST NYC, +16h 45m)
    # London Hotel Desk <-> Simone's Grove Street Walk-Up (Transatlantic Video).
    # LIVE MULTI-TRIGGER COLLISION: trg_offstage_parity_vow x trg_london_open_door_compact
    # x trg_standby_sovereignty_clause!
    # Genuine adult friction (someone_behaves_badly): Rattled by Finch's 91.8%
    # warning, Julian slips into crisis-triage reflex when Simone tells him Katrin
    # Lindstrom locked Jan 11-13 Montreal snow tests, asking her to ask her agent
    # to slide five days! Simone refuses to be managed over a screen, calls him
    # out cleanly without melodrama, and cuts the call early under Offstage Parity.
    # =========================================================================
    p88 = (
        "I jump ahead sixteen hours and forty-five minutes past a restless night checking Martha's winter numbers "
        "to Tuesday at 1:30 PM London time (8:30 AM New York time), December 22, opening my laptop at my Sloane "
        "Square hotel desk for our promised video call with Simone standing in her winter coat at Grove Street "
        "before her Montreal wardrobe fitting. Still wired from Alistair Finch waving ninety-one-point-eight "
        "percent across my table last night, the instant Simone tells me Katrin Lindstrom just locked a mandatory "
        "three-day Montreal exterior snow test for January eleventh through thirteenth, my old crisis-triage reflex "
        "cuts clean across her news before I catch myself: "
        '"Wait, stop, January eleventh through thirteenth? Simone, Martha just confirmed Arthur\'s ninety-one-point-eight '
        'percent advance dip hits that exact post-holiday trough, and I am stuck in Sloane Square table work with '
        'Hannah and Daniel that entire week. Call your agent before you walk into wardrobe and ask Katrin if '
        'Quebec snow tests can slide five days past our January lender audit; we cannot hand Martha\'s bridge '
        'officer a ninety-one-percent headline while I am across the ocean."'
    )
    script88 = "\n".join([
        "INT. SLOANE SQUARE HOTEL ROOM - AFTERNOON (LONDON) / GROVE STREET - MORNING (NYC)",
        "",
        "Gray Chelsea daylight frames Julian's open laptop. Across the screen, Simone stands in her dark winter coat by her Grove Street counter holding a travel mug, her bright morning expression cooling instantly into crisp stillness.",
        "",
        "SIMONE",
        "First, I am glad Royal Court ratified Winter Quarters yesterday, Julian. Really. Second, I told you before calling Martha because you asked for zero surprises: Katrin Lindstrom locked exterior snow-location camera tests in Montreal for January eleventh through thirteenth. Three days, contractually covered under my negotiated film leave.",
        "",
        "JULIAN",
        "Wait, stop, January eleventh through thirteenth? Simone, Martha just confirmed Arthur's ninety-one-point-eight percent advance dip hits that exact post-holiday trough, and I am stuck in Sloane Square table work with Hannah and Daniel that entire week. Call your agent before you walk into wardrobe and ask Katrin if Quebec snow tests can slide five days past our January lender audit; we cannot hand Martha's bridge officer a ninety-one-percent headline while I am across the ocean.",
        "",
        "Simone sets her travel mug down beside her laptop camera with quiet, unmistakable finality. She does not raise her voice.",
        "",
        "SIMONE",
        f"""Listen to the sentence that just came out of your mouth, Julian. You did not ask how my wardrobe fitting is going, you did not ask why Katrin needs real January light in Quebec, and you went straight to managing my agent across five time zones to shield Martha's ledger while you keep your exact January fourth London dates untouched. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "lucid_grounded_dawn_resolve -> sharp_wounded_dignity", "social_relational": "enforced_offstage_parity_boundary_against_julian_transatlantic_triage_reflex"}, "Simone caught Julian slipping into crisis-triage management over her January 11-13 Montreal film leave and refused to be scheduled like an asset")}""",
        "Naomi Delgado just crushed a snowstorm matinee in front of Tessa Byrne and earned a Sunday New York Times feature. Under our Standby Sovereignty Clause, Naomi covers January eleventh through thirteenth without me begging a film director to delay an entire Quebec crew.",
        "",
        "Across the grainy transatlantic connection, Simone pulls her scarf neat around her collar, her dark eyes steady and honest.",
        "",
        "SIMONE",
        f"""You let Alistair Finch rattle you last night, and you tried to pass that rattle straight onto my calendar. Remember our Offstage Parity Rule, Julian? I am not going to fight with you over a laptop screen when you are talking like a producer instead of the man who sat on my floor Saturday night. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "transatlantic_triage_slip_caught_triggering_cold_call_cut"}, "Julian's crisis-triage demand collided with trg_offstage_parity_vow, prompting Simone to end the transatlantic call cleanly before director-instrument games escalated", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "I am going to my fitting now. Call me back when you have remembered I am your equal, not your insurance policy for Martha's winter floor.",
        "",
        "The video window clicks cleanly to dark gray, leaving Julian alone at the hotel desk with rain tapping Chelsea glass.",
    ])

    beat88 = {
        "turn_metadata": {
            "beat_id": 88,
            "scene_title": "Five Time Zones of Triage",
            "location_id": "sloane_square_hotel_room",
            "in_world_timestamp": "2026-12-22T13:30:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 1:30 PM GMT (8:30 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 45 minutes",
            "calendar_check": "Advances monotonically +16h 45m from Monday Dec 21 20:45:00Z lounge to Tuesday Dec 22 13:30:00Z (1:30 PM GMT London / 8:30 AM EST NYC).",
            "why_cut_here": "Delivers raw, grounded adult friction (zero melodramatic jealousy!) colliding trg_offstage_parity_vow x trg_london_open_door_compact x trg_standby_sovereignty_clause live: rattled by Finch's 91.8% warning, Julian accidentally prioritizes his untouched January 4 London dates while asking Simone to move her contracted Montreal film test—earning a devastating, clean call cut that hurts precisely because Simone is 100% right.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Simone to cushion St. Mark's 91.8% January trough; Simone wants her career treated with exact parity alongside Julian's London dates.",
                    "what_if_they_fail": "Letting Finch's financial stress turn Julian back into a scheduler breaks the trust they rebuilt in Grove Street.",
                    "why_now": "Tuesday 8:30 AM EST, minutes before Simone's Montreal wardrobe fitting and 13 days before January 4 London table work.",
                },
                "value_charge_flip": "transatlantic_parity: deeply_warm -> bruised_honest_distance",
                "active_opposition_and_clock": "Jan 11-13 Montreal exterior snow tests colliding straight into St. Mark's 91.8% January advance trough + Jan 4 London rehearsals.",
                "someone_behaves_badly": "Julian lets Finch's 91.8% scare hijack his morning call, cutting across Simone's Montreal news to ask her agent to move her film shoot while keeping his own London schedule untouched.",
            },
            "core_problem": "IS: Under genuine dual-city financial pressure, Julian's old managerial reflex surfaced automatically against the woman he loves. SHOULD: Adult parity means trusting Naomi Delgado's standby sovereignty rather than asking Simone to shrink her career.",
            "pressure_and_dilemma": "Now Julian faces January 4 London rehearsals carrying bruised distance across the Atlantic—knowing he cannot repair Grove Street with charming apologies over Wi-Fi, only with real action.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires sharply: Simone catches Julian's managerial slip and cuts the call cleanly rather than descending into bitter bickering.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Explicit non-coercion pledge for Simone's Montreal leave collides head-on with St. Mark's 91.8% winter advance dip.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Simone cites Naomi Delgado's Sunday Times triumph directly as proof St. Mark does not need to chain its lead actress to Broadway.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Julian's January 4 Sloane Square start date remains locked even as NYC pulls harder.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Awaits Day One London table work January 4.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Royal Court ratified Winter Quarters yesterday under Hannah Doyle and Equity UK",
                        "Alistair Finch rattled Julian last night with St. Mark's 91.8% January advance dip",
                        "Julian instinctively tried to ask her agent to delay her Jan 11-13 Montreal snow test while leaving his own London dates untouched",
                    ],
                    "falsely_believes": [
                        "Martha will accept Naomi Delgado covering Jan 11-13 smoothly once she cools down",
                    ],
                    "hides": [
                        "Sharp sting realizing how fast an ocean and one bad box-office decimal nearly dragged back Julian's old managerial voice",
                    ],
                    "must_not_know": [
                        "That Martha's bridge lender is about to issue a formal 7-day Cure Notice in early January",
                    ],
                    "nested_tom": [
                        "Simone believes cutting the call clean without screaming is the only way Julian hears his own reflex clearly",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch rattled Julian with Zurich's 91.8% advance and a Montreal jab in Beat 87 -> Because of that, Julian reacts with managerial triage when Simone announces her Jan 11-13 Montreal snow test -> Irreversible consequence: Simone enforces trg_offstage_parity_vow and ends the call cold, leaving real adult tension unresolved as January 4 London rehearsals begin.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Accuses Julian of being obsessed with Hannah Doyle in London and slams the laptop shut in tears.",
                    "original_chosen_reaction": "Names the exact asymmetry calmly (his Jan 4 London dates stayed untouched while he tried to move her Quebec crew), cites Naomi's earned sovereignty, and ends the call with quiet adult dignity.",
                    "new_light_reframe": "Delivers razor-sharp prestige-TV relationship friction rooted in real career parity rather than soap-opera jealousy.",
                    "voice_fingerprint_check": "Surgical, calm adult boundary ('I am your equal, not your insurance policy for Martha's winter floor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant stark shame hitting two seconds after the call disconnects, recognizing every word Simone said was dead accurate.",
                    "whole_life_pressure": "Flight back to New York for Christmas week tonight or staying to prep Royal Court casting with Tessa before January 4.",
                    "sensory_perceptions": {
                        "sight": "Blank dark-gray laptop screen reflecting his own tired face against gray Chelsea sky.",
                        "hearing": "The soft click of an ended transatlantic call followed by rain on the sill.",
                        "touch_and_kinesthetics": "Plain stitched notebook sitting untouched beside his mouse.",
                        "smell": "Cold hotel coffee and damp wool.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Simone saying Saturday night on Grove Street: 'Do not get polite with me across five time zones.'"],
                    "emotions": {
                        "surface_emotion": "stung_sober_stillness",
                        "hidden_underlying_emotion": "acute_remorse_seeing_alistair_finch_got_under_his_skin_enough_to_touch_grove_street",
                    },
                    "needs": ["Own his slip to Simone without excuses and never touch her Montreal contract again"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective self-respect holding firm against any urge to soften her boundary just to comfort Julian.",
                    "whole_life_pressure": "Subway train to SoHo wardrobe fitting leaves in twelve minutes; needs to text Martha cleanly about Jan 11-13 after fitting.",
                    "sensory_perceptions": {
                        "sight": "Dark closed laptop lid resting beside her stainless travel mug.",
                        "hearing": "Grove Street radiator ticking in the quiet kitchen.",
                        "touch_and_kinesthetics": "Warm wool scarf tucked cleanly under her chin.",
                        "smell": "Coffee and cold street air.",
                        "taste": "Plain roast.",
                    },
                    "triggered_memories": ["Walking out of Beat 35's press room when Julian forgot her parity under outside pressure."],
                    "emotions": {
                        "surface_emotion": "cool_unshaken_resolve",
                        "hidden_underlying_emotion": "sharp_ache_hoping_he_catches_himself_faster_this_time_than_in_november",
                    },
                    "needs": ["Protect her Montreal shoot cleanly and let Julian sit with his own reflex"],
                    "intentions": "Grab her tote bag, head to her SoHo wardrobe fitting, and wait for Julian to step back onto equal ground.",
                    "internal_monologue": "I am not yelling across five time zones, and I am not letting Alistair Finch move my film shoot through Julian's mouth. You are better than that reflex, Julian. Prove it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical playwright satisfaction packing his original dated Brooklyn notebooks in protective sleeves for January 3 Heathrow departure.",
                    "whole_life_pressure": "Finished Act Two draft of Winter Quarters up to page 58 overnight; wants two quiet holiday days with his sister before London.",
                    "sensory_perceptions": {
                        "sight": "Three spiral notebooks dated November 22 through December 16 aligned neat beside his passport.",
                        "hearing": "Brooklyn subway rumble vibrating softly through his floorboards.",
                        "touch_and_kinesthetics": "Thick paperboard notebook covers solid under his fingertips.",
                        "smell": "Fresh ink and radiator warmth.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Pulling out his stamped Dramatists Guild timing rider in Beat 17 to stop Peter Halvorsen cold."],
                    "emotions": {
                        "surface_emotion": "dry_prepared_calm",
                        "hidden_underlying_emotion": "fierce_excitement_for_january_fourth_london_table_work",
                    },
                    "needs": ["Deliver physical proof of Winter Quarters' dates to Royal Court's underwriters on January 4"],
                    "intentions": "Finish polishing Act Two Scene One before flying to Heathrow January 3.",
                    "internal_monologue": "Alistair Finch wants physical Brooklyn notebooks in London by January fourth? Wait until his solicitors read my November twenty-second Guild receipt.",
                    "offscreen_activity": "Packs his original dated Brooklyn draft notebooks and Dramatists Guild provenance receipts for his January 3 flight to London while pushing Winter Quarters cleanly into Act Two.",
                },
            ],
        },
        "screenplay_beat": {"script": script88},
        "player_handoff": {
            "active_dilemma": "Julian let Finch's 91.8% warning trigger an old managerial reflex over Simone's Jan 11-13 Montreal snow test, fracturing their transatlantic call right before January 4 London rehearsals open.",
            "prompt": "Jump ahead twelve days and twenty-one hours into the New Year to Monday morning, Jan 4, 2027, at 10:30 AM GMT inside Royal Court's downstairs rehearsal room for Day One of Winter Quarters table work.",
        },
    }

    return [(p85, beat85), (p86, beat86), (p87, beat87), (p88, beat88)]


def build_chunk_08_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 89-92: Day One London Table Work & Callum Reid, Live No-Ghosts/Open-Minutes Trigger Collision, 91.4% Broadway Cure Notice, Grove Street Repair & Intimacy #2."""

    # =========================================================================
    # BEAT 89: Mon Jan 4, 2027 - 10:30:00Z (10:30 AM GMT, +12d 21h)
    # London — Royal Court Downstairs Rehearsal Room. Day One of Winter Quarters!
    # Distant Season 1 callbacks: Beat 17 Dramatists Guild Comma Firewall &
    # Beat 64 two yellow pages on Row Four Seat One defeat Finch's Clause 14
    # derivative-work smear cleanly before Royal Court's underwriters.
    # Gareth Price enforces trg_royal_court_open_minutes live by reading
    # Exhibit A File 44-B & Julian's 2023 Donmar memo aloud to Hannah Doyle
    # and British co-star Callum Reid (32).
    # =========================================================================
    p89 = (
        "I jump ahead twelve days and twenty-one hours into the New Year to Monday morning, January 4, 2027, at "
        "10:30 AM GMT inside Royal Court's bright high-windowed downstairs rehearsal room for Day One of Winter "
        "Quarters table work. Sitting calmly across the trestle tables beside Daniel's three dated Brooklyn "
        "notebooks as Tessa confirms Royal Court's underwriters just threw out Alistair Finch's Clause Fourteen "
        "derivative-work notice completely, and as Equity UK deputy Gareth Price finishes reading Exhibit A File "
        "Forty-Four-B and my October twenty-twenty-three Donmar disclosure aloud verbatim to Hannah Doyle and "
        "thirty-two-year-old British co-star Callum Reid, I meet Callum's sharp, skeptical stare across the coffee "
        "thermos without flinching or apologizing for the daylight: "
        '"Read every word of Gareth\'s sheet twice, Callum, because I asked for it on the table before anyone '
        'spoke page one. Three years ago I crossed a line at the Donmar chasing control instead of craft; last '
        'month I locked the old brass lighter into Actors\' Equity File Forty-Four-B permanently and signed '
        'Hannah\'s No-Ghosts Covenant unmodified. If you catch me reaching for a cheap rhythm cue on this floor, '
        'stop the room and put my name in Gareth\'s daily minutes. Now let us open Daniel\'s unencumbered pages '
        'and earn our keep."'
    )
    script89 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - REHEARSAL ROOM - MORNING",
        "",
        "Pale January light pours across wooden trestle tables lined with unmarked scripts, tea mugs, and Daniel's three spiral Brooklyn notebooks. Equity UK deputy Gareth Price closes the crimson Exhibit A binder cleanly before Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, and Julian.",
        "",
        "TESSA",
        f"""First item for the daily sheet before page one, Gareth: our underwriters physically inspected Daniel's dated November twenty-second Brooklyn notebooks and Guild receipts at nine AM. Alistair Finch's Clause Fourteen derivative-work objection is officially dead, and Spring twenty-twenty-seven production insurance is bound. {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "royal_court_underwriters_cleared_winter_quarters_defeating_finch_clause_14_claim"}, "Daniel's dated Beat 64 Brooklyn notebooks and Guild receipts defeated Alistair Finch's Clause 14 derivative-work challenge before Royal Court's underwriters")}""",
        "",
        "GARETH",
        "Logged at ten-thirty-one AM. Exhibit A File Forty-Four-B and Julian Kaczmarek's signed October twenty-twenty-three Donmar disclosure have now been read verbatim to the full acting company under Royal Court's Open-Minutes Charter. Floor is open for any actor's question before table work.",
        "",
        "Callum Reid, thirty-two, lean in a dark knit sweater with sharp Glaswegian-London poise, taps his pencil twice against the disclosure sheet without looking away from Julian.",
        "",
        "CALLUM",
        f"""Blunt question, Julian, since open minutes apparently mean we skip polite small talk. You buried a brass lighter in New York, signed Hannah's veto, and let Gareth read your worst London week to a room of strangers. Fine. When week two gets ugly and my scene with Hannah drags, do you actually stay quiet, or do you start hunting for shortcuts? {sc("M", "person_or_agent", "npc_callum", 50, {"location": "royal_court_rehearsal_room", "age": 32, "role": "winter_quarters_co_star", "emotional": "sharp_unsentimental_scrutiny", "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes"}, "British co-star Callum Reid challenged Julian directly after hearing the unvarnished 2023 Donmar disclosure on Day One")}""",
        "",
        "JULIAN",
        "Read every word of Gareth's sheet twice, Callum, because I asked for it on the table before anyone spoke page one. Three years ago I crossed a line at the Donmar chasing control instead of craft; last month I locked the old brass lighter into Actors' Equity File Forty-Four-B permanently and signed Hannah's No-Ghosts Covenant unmodified. If you catch me reaching for a cheap rhythm cue on this floor, stop the room and put my name in Gareth's daily minutes. Now let us open Daniel's unencumbered pages and earn our keep.",
        "",
        "Daniel slides his worn Brooklyn notebook gently back into his canvas bag, flashing one dry sideways glance at Callum.",
        "",
        "DANIEL",
        "Take it from the playwright who tried to get him fired in November, Callum: he means it, and if he forgets, Hannah's veto hits harder than my Dramatists Guild comma firewall ever did.",
        "",
        "Hannah opens page one of Winter Quarters flat onto the wood, her eyes razor-cool and focused.",
        "",
        "HANNAH",
        f"""Enough biography for one morning. Scene One, probate kitchen, winter rain outside. Read it straight, Callum; Julian, keep your plain notebook open and your hands off our commas. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 50, {"activation_status": "firing", "intensity_level": "day_one_live_enforcement_with_file_44b_read_aloud_to_full_cast"}, "Day One London table work opened under live trg_royal_court_open_minutes enforcement with full cast transparency and underwriter clearance", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Callum grins once thinly, lifts page one, and the room drops immediately into clean, electric work.",
    ])

    beat89 = {
        "turn_metadata": {
            "beat_id": 89,
            "scene_title": "Day One, Exhibit A Aloud",
            "location_id": "royal_court_rehearsal_room",
            "in_world_timestamp": "2027-01-04T10:30:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 10:30 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "12 days 21 hours",
            "calendar_check": "Advances monotonically +12d 21h across holidays from Tuesday Dec 22 13:30:00Z to Monday Jan 4, 2027 10:30:00Z Day One London table work.",
            "why_cut_here": "Launches January 2027 London rehearsals with two major payoffs: Daniel's Beat 64/Beat 17 Guild notebooks officially defeat Finch's Clause 14 derivative-work smear before Royal Court's underwriters, and Gareth Price enforces trg_royal_court_open_minutes verbatim in front of sharp newcomer Callum Reid (32)—priming Beat 90's live veto collision.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants genuine Day One craft trust from an understandably skeptical London company; Callum wants to know whether Julian's reform survives real rehearsal friction.",
                    "what_if_they_fail": "If the London cast suspects open minutes are PR theater, Winter Quarters dies on the table before previews.",
                    "why_now": "10:30 AM Monday January 4—first minute of London rehearsal right after underwriter clearance.",
                },
                "value_charge_flip": "london_rehearsal_room: legal_cloud -> crisp_scrutinized_start",
                "active_opposition_and_clock": "Callum Reid's sharp actor skepticism + Hannah's live veto + silent post-holiday Broadway snow pressure building offscreen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning underwriter clearance opens the rehearsal door, yet living actors still judge a director by deeds under stress rather than signed memos. SHOULD: Earned trust starts by welcoming scrutiny in broad daylight.",
            "pressure_and_dilemma": "Opening Day One cleanly feels like victory—which blinds Tessa, Daniel, and Julian to the reality that Finch's Clause 14 objection was only a distraction from Zurich's real financial play.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Enforced verbatim on Day One by Equity UK deputy Gareth Price reading File 44-B and the 2023 Donmar memo aloud.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Active across the entire rehearsal floor as Hannah and Callum begin Scene One.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "London half launches cleanly while St. Mark braces for January's freezing post-holiday week.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Active in New York one week ahead of Simone's Jan 11-13 Montreal snow test.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Still carrying quiet unresolved bruises from Beat 88's Dec 22 transatlantic triage slip.",
                },
            ],
            "who_knows_what": {
                "npc_callum": {
                    "knows": [
                        "Julian's October 2023 Donmar breach and permanent vaulting of the brass lighter in File 44-B",
                        "Hannah Doyle holds unilateral floor veto and Gareth Price logs every rehearsal note openly",
                        "Daniel himself once tried to get Julian fired before choosing to write Winter Quarters with him",
                    ],
                    "falsely_believes": [
                        "Julian has fully cured every instinctive directorial control reflex already",
                    ],
                    "hides": [
                        "Quiet hunger for a career-defining Royal Court downstairs lead opposite Hannah Doyle",
                    ],
                    "must_not_know": [
                        "That Julian is about to slip into an old cadence reflex tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Callum believes Daniel's dry endorsement carries far more weight than any director apology",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Royal Court's underwriters accepted Daniel's dated Brooklyn notebooks and rejected Finch's Clause 14 objection",
                        "Day One table work launched cleanly under Equity UK deputy Gareth Price",
                    ],
                    "falsely_believes": [
                        "Defeating Finch's Clause 14 underwriter objection means Royal Court's Spring 2027 funding slot is now safe",
                    ],
                    "hides": [
                        "Mild puzzlement that Alistair Finch's solicitors did not fight harder once the underwriters asked for Daniel's notebooks",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Zurich arts syndicate is quietly closing a buyout of Royal Court's £380,000 spring co-production guarantee fund",
                    ],
                    "nested_tom": [
                        "Tessa believes Alistair Finch simply overplayed a weak legal hand and blinked",
                    ],
                },
            },
            "cause_and_effect": "Daniel packed his dated Beat 64 Brooklyn notebooks for January 3 Heathrow departure -> Because of that, Royal Court's underwriters reject Finch's Clause 14 claim and Day One table work opens cleanly with Gareth reading File 44-B aloud to Callum Reid -> Irreversible consequence: Winter Quarters enters active London rehearsal under total open-minutes transparency, setting up tomorrow's live test of Julian's actual reflexes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_callum",
                    "obvious_cliche_reaction": "Either fawns over Julian's Broadway reputation or storms out indignantly upon hearing about 2023.",
                    "original_chosen_reaction": "Asks a blunt, practical working-actor question about what happens when week two drags and scenes get ugly.",
                    "new_light_reframe": "Grounds the London ensemble in lived professional craft rather than moralizing speeches.",
                    "voice_fingerprint_check": "Crisp working British stage candor ('when week two gets ugly and my scene with Hannah drags').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean creative exhilaration hearing Winter Quarters come alive, shadowed quietly by unresolved distance with Simone since Dec 22.",
                    "whole_life_pressure": "Drafted and deleted two long texts to Simone over New Year's because he knows real repair needs face-to-face truth, not Wi-Fi speeches.",
                    "sensory_perceptions": {
                        "sight": "Bright winter light across unmarked white scripts and Gareth's open daily minutes ledger.",
                        "hearing": "Callum's pencil tapping twice against the disclosure sheet.",
                        "touch_and_kinesthetics": "Plain stitched notebook resting open beside his coffee mug.",
                        "smell": "Fresh tea, rain-damp London brick, printed script paper.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing in St. Mark's bright fluorescent work-light in November watching Daniel finally back the cut."],
                    "emotions": {
                        "surface_emotion": "steady_open_readiness",
                        "hidden_underlying_emotion": "sharp_quiet_resolve_to_earn_this_room_one_honest_hour_at_a_time",
                    },
                    "needs": ["Listen deeply on Day One without micromanaging Hannah or Callum's text"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective craft instincts weighing whether Julian is genuinely transparent or merely slick.",
                    "whole_life_pressure": "His flat's boiler broke in Brixton last night; cold shower left him blunt and wide awake.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping both hands flat beside a plain black notebook while Gareth reads 2023 aloud.",
                        "hearing": "Daniel's dry, unsentimental endorsement from across the trestle table.",
                        "touch_and_kinesthetics": "Warm porcelain tea mug steady in his left hand.",
                        "smell": "Strong black tea and damp London radiators.",
                        "taste": "Builder's tea.",
                    },
                    "triggered_memories": ["Working under a bullying West End revival director two winters ago who smiled in front of producers and hissed in the wings."],
                    "emotions": {
                        "surface_emotion": "wry_blunt_skepticism",
                        "hidden_underlying_emotion": "growing_professional_curiosity_seeing_daniel_and_hannah_both_hold_their_ground",
                    },
                    "needs": ["Find the true spine of his probate-house confrontation with Hannah"],
                    "intentions": "Read Scene One clean and watch how Julian behaves the first time a beat stalls.",
                    "internal_monologue": "Any director can look saintly on Monday morning. Let us see what happens tomorrow afternoon when a scene actually fights back.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce creative focus sharpened by total institutional security under her signed covenant.",
                    "whole_life_pressure": "Still adjusting to winter rehearsal hours after a quiet Christmas week with her sister.",
                    "sensory_perceptions": {
                        "sight": "Clean black ink of Daniel's probate-kitchen dialogue resting flat on bare wood.",
                        "hearing": "Callum's crisp, unsentimental voice challenging Julian right out of the gate.",
                        "touch_and_kinesthetics": "Pencil poised lightly beside page one.",
                        "smell": "Printed paper and Earl Grey.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Standing alone under a single work lamp two weeks ago deciding whether to trust this script enough to risk her voice."],
                    "emotions": {
                        "surface_emotion": "cool_commanding_focus",
                        "hidden_underlying_emotion": "deep_satisfaction_hearing_callum_refuse_to_play_deferential",
                    },
                    "needs": ["Dive straight into Scene One and keep the room strictly about the play"],
                    "intentions": "Set the artistic temperature of the room immediately by launching page one clean.",
                    "internal_monologue": "Good lad, Callum. Keep him honest from minute one. Now let us hear Daniel's words out loud.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic satisfaction watching his Brooklyn pages survive Mayfair lawyers and come alive in Sloane Square.",
                    "whole_life_pressure": "Living out of a small Pimlico flat rental for three weeks while staying glued to St. Mark's winter news.",
                    "sensory_perceptions": {
                        "sight": "His three battered spiral notebooks tucked neatly back inside his canvas bag.",
                        "hearing": "Tessa confirming production insurance is bound.",
                        "touch_and_kinesthetics": "Warm thermos cup resting near his elbow.",
                        "smell": "London winter rain and old floorboards.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Writing those first two yellow pages on Row Four Seat One after Opening Week."],
                    "emotions": {
                        "surface_emotion": "dry_wry_ease",
                        "hidden_underlying_emotion": "quiet_pride_watching_his_guild_receipts_flatten_finch_first_swing",
                    },
                    "needs": ["Listen closely to Hannah and Callum's first read to sharpen Act Two cuts"],
                    "intentions": "Keep his pen hovering lightly over his margin pad as Scene One begins.",
                    "internal_monologue": "Clause Fourteen dead before eleven AM, and Hannah Doyle about to speak page one. Let us hear what this play actually weighs.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Mounting cold dread watching Week Seven's post-holiday Monday morning advance numbers crawl in freezing New York sleet.",
                    "whole_life_pressure": "Bridge loan officer David Kowalski requested an unscheduled 2 PM Tuesday review call after StageWire published a snide 'Director Abandons 44th Street' blind item.",
                    "sensory_perceptions": {
                        "sight": "91.6% glowing red on St. Mark's box-office monitor beside an icy window.",
                        "hearing": "Freezing rain clattering against Midtown traffic outside.",
                        "touch_and_kinesthetics": "Cold espresso cup gripped tight in her right palm.",
                        "smell": "Wet pavement and stale office air.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing her halved-royalty bridge loan knowing January snow would be the true killer."],
                    "emotions": {
                        "surface_emotion": "taut_combat_urgency",
                        "hidden_underlying_emotion": "sharp_fear_that_a_lender_cure_notice_is_seventy_two_hours_away",
                    },
                    "needs": ["Keep Week Seven from sliding beneath 92% before Kowalski issues a formal Cure Notice"],
                    "intentions": "Hold her nerve through Wednesday's matinee while tracking every single box-office scan hourly.",
                    "internal_monologue": "StageWire just ran a nasty little piece claiming Julian abandoned Broadway for Chelsea, and Freezing Rain dropped Tuesday advance to ninety-one-point-six. Hold on, Naomi. Hold on, Rafael.",
                    "offscreen_activity": "Monitors St. Mark's post-holiday box-office screen sliding toward 91.6% amid a freezing New York ice storm and a malicious StageWire item claiming Julian abandoned Broadway.",
                },
            ],
        },
        "screenplay_beat": {"script": script89},
        "player_handoff": {
            "active_dilemma": "Day One London table work opened cleanly with underwriters cleared and Exhibit A read aloud; tomorrow afternoon Scene Two floor work puts Julian's actual reflexes under live heat.",
            "prompt": "Jump ahead twenty-nine hours and ten minutes to Tuesday afternoon, Jan 5, at 3:40 PM GMT on Royal Court's rehearsal floor during Scene Two work with Hannah Doyle, Callum Reid, Daniel, and Gareth Price.",
        },
    }

    # =========================================================================
    # BEAT 90: Tue Jan 5, 2027 - 15:40:00Z (3:40 PM GMT, +1d 5h 10m)
    # London — Royal Court Rehearsal Floor.
    # LIVE MULTI-TRIGGER COLLISION: trg_winter_quarters_no_ghosts_protocol x
    # trg_royal_court_open_minutes!
    # Genuine human imperfection (someone_behaves_badly): Caught up in electric
    # Scene Two heat, Julian accidentally slips into a 2023 physical cadence cue
    # ("Hold your blink across that comma so the break hurts"). Hannah immediately
    # invokes her No-Ghosts floor veto in front of Callum, Daniel, and Gareth Price,
    # forcing Gareth to log Julian's exact slip verbatim on the Open Daily Minutes
    # sheet AND making Julian sign it before the cast! Julian owns it completely
    # without ego defense—winning Callum's respect while unknowingly signing the
    # exact official document a Royal Court board mole will leak in Beat 96!
    # =========================================================================
    p90 = (
        "I jump ahead twenty-nine hours and ten minutes past an electric first morning of floor blocking to "
        "Tuesday afternoon, January 5, at 3:40 PM GMT in Royal Court's rehearsal room as Hannah Doyle and Callum "
        "Reid drive straight into the raw father-probate clash of Scene Two. Caught up in the exact second Hannah "
        "halts beside the wooden table, my old twenty-twenty-three Donmar reflex slips straight out of my mouth "
        "half a heartbeat before I catch it ('Hold your blink across that comma so the break hurts when he turns'), "
        "and the instant Hannah freezes, drops her script onto the chair, and calls an official No-Ghosts floor "
        "stop before Callum, Daniel, and Equity UK deputy Gareth Price, I do not argue, do not minimize the "
        "sentence, and step straight to Gareth's open daily minutes table holding out my hand for his pen: "
        '"Stop right there, everybody, and do not soften a syllable of what I just said. Gareth, write down the '
        'exact line I let slip: I told Hannah to hold her blink across the comma so the break hurts. That was '
        'my old Donmar cadence reflex stepping across her authorship, and Hannah was one hundred percent right to '
        'pull the cord in front of Callum. Log Entry Zero-Two-B under the Open-Minutes Charter right now, hand me '
        'your pen so I countersign my own breach in front of the cast, and then let Hannah and Callum find the '
        'silence on their own feet."'
    )
    script90 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - REHEARSAL ROOM - AFTERNOON",
        "",
        "Afternoon rain streaks tall rehearsal glass. Mid-scene across the taped probate table, Hannah Doyle stops dead cold, lays her script flat on a wooden chair, and lifts one crisp hand straight toward Equity UK deputy Gareth Price.",
        "",
        "HANNAH",
        f"""Stop the floor, Gareth. Right there at three-forty PM. Under Clause One of my No-Ghosts Covenant, log that exact direction verbatim on today's open minutes sheet. 'Hold your blink across that comma so the break hurts.' Three years ago at the Donmar you started with commas and blinks before you started excavating my family, Julian. Not one inch of that lives in this room. {sc("N", "rule_or_effect", "trg_winter_quarters_no_ghosts_protocol", 75, {"activation_status": "firing", "intensity_level": "live_actor_veto_invoked_on_julian_cadence_slip"}, "Hannah Doyle invoked her unilateral No-Ghosts floor veto live in front of Callum Reid, Daniel, and Gareth Price after Julian slipped into a physical blink-cadence cue", trigger_id="trg_winter_quarters_no_ghosts_protocol", targets=["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"])}""",
        "",
        "Callum Reid lowers his script slowly beside the taped doorway, watching Julian in stark, unblinking silence while Daniel stays completely still by the trestle edge.",
        "",
        "JULIAN",
        "Stop right there, everybody, and do not soften a syllable of what I just said. Gareth, write down the exact line I let slip: I told Hannah to hold her blink across the comma so the break hurts. That was my old Donmar cadence reflex stepping across her authorship, and Hannah was one hundred percent right to pull the cord in front of Callum. Log Entry Zero-Two-B under the Open-Minutes Charter right now, hand me your pen so I countersign my own breach in front of the cast, and then let Hannah and Callum find the silence on their own feet.",
        "",
        "Gareth Price writes briskly in black ink across the official Royal Court Daily Minutes ledger, turns the page cleanly, and hands Julian his pen without a flicker of theatrics.",
        "",
        "GARETH",
        f"""Entry Zero-Two-B logged verbatim at three-forty-one PM: 'Director slipped into physical blink-cadence instruction; Actor Veto invoked; Director accepted breach unmodified and withdrew note.' Sign beside my initials, Julian. Copy goes into the daily board packet at six o'clock as required by the charter. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 75, {"activation_status": "firing", "intensity_level": "entry_02b_verbatim_breach_logged_and_countersigned_for_board_packet"}, "Gareth Price logged Julian's verbatim cadence slip as Entry 02-B on Royal Court's Open Daily Minutes sheet for the 6 PM board packet", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Julian signs cleanly beside Gareth's red stamp and steps back behind the taped floor line with empty hands. Callum lets out one short, startled laugh of genuine respect.",
        "",
        "CALLUM",
        f"""Bloody hell. I have worked with six London directors who would have blamed the playwright, the lighting, or the actor's nerves before signing their own slip on union paper. Fair play, Julian. {sc("M", "person_or_agent", "npc_callum", 50, {"emotional": "sharp_unsentimental_scrutiny -> earned_collaborative_trust", "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip"}, "Callum Reid dropped his Day One skepticism upon witnessing Julian own and countersign his logged slip without ego defense")}""",
        "",
        "Hannah glances briefly at Julian's dry signature on Gareth's sheet, her cool composure yielding one inch to stark, unsentimental recognition before she picks her script back up.",
        "",
        "HANNAH",
        f"""You did not flinch, and you did not make me apologize for using my veto. That actually counts, Julian. Now step back to the wall, Daniel cut that comma if you want it cleaner, and let Callum and me run the probate turn properly. {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "exacting_guarded_consent -> fierce_respectful_alliance", "knowledge_gained": "Witnessed Julian accept her live No-Ghosts veto and countersign Entry 02-B verbatim on Gareth Price's Open Daily Minutes sheet"}, "Hannah registered genuine proof of Julian's growth when he countersigned Entry 02-B cleanly without defending his ego")}""",
    ])

    beat90 = {
        "turn_metadata": {
            "beat_id": 90,
            "scene_title": "Entry Zero-Two-B in Black Ink",
            "location_id": "royal_court_rehearsal_room",
            "in_world_timestamp": "2027-01-05T15:40:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 | 3:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d 5h 10m from Monday Jan 4 10:30:00Z to Tuesday Jan 5 15:40:00Z on Royal Court's rehearsal floor.",
            "why_cut_here": "Executes the centerpiece live multi-trigger collision of Act II (trg_winter_quarters_no_ghosts_protocol x trg_royal_court_open_minutes): Julian genuinely slips into an old habit (zero saintly perfection!), Hannah pulls the veto cord cleanly, Julian countersigns Entry 02-B without defending his ego—winning Callum and Hannah's real trust while unknowingly generating the exact board-packet document that a Royal Court mole will leak to Alistair Finch in Beat 96!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants instant enforcement of her No-Ghosts boundary; Julian wants to prove his reform holds when his actual reflex gets caught in front of the whole cast.",
                    "what_if_they_fail": "Arguing or minimizing his slip immediately triggers Hannah's contract void and exposes Julian's reform as hollow.",
                    "why_now": "3:40 PM Tuesday—exact moment Julian's 2023 cadence habit slips aloud mid-scene.",
                },
                "value_charge_flip": "london_cast_trust: skeptical_probation -> earned_solidarity_with_loaded_paper_trail",
                "active_opposition_and_clock": "Julian's own ingrained 2023 reflex + 6:00 PM board packet transmission carrying Entry 02-B straight toward an unseen trustee mole.",
                "someone_behaves_badly": "Julian slips mid-scene into an old Donmar physical control note ('hold your blink across that comma so the break hurts'), forcing an abrupt public floor stop.",
            },
            "core_problem": "IS: Years of Svengali conditioning do not vanish effortlessly; under creative heat, Julian slipped back into telling an actor how to blink. SHOULD: Authentic accountability means owning a real mistake transparently on union record rather than pretending perfection.",
            "pressure_and_dilemma": "Signing Entry 02-B heals the rehearsal room completely—yet placing his signed admission verbatim into Royal Court's 6 PM board packet hands a hostile trustee exact ammunition.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Fires live: Hannah exercises Clause One unilateral floor veto on Julian's blink-cadence slip; Julian accepts unmodified.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Collides directly with No-Ghosts Veto: Gareth logs Entry 02-B verbatim and routes it into the 6 PM Royal Court board packet.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Proves transparent accountability works onstage in London even as a board leak quietly threatens it.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Meanwhile in New York, freezing sleet pushes Martha's Week Seven advance closer to default.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian's willingness to tell Simone about Entry 02-B unvarnished will become a key trust test in Beat 92.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian slipped into a 2023 blink-cadence note mid-scene",
                        "When she invoked Clause One veto, Julian refused to soften a word and countersigned Entry 02-B publicly before Callum",
                        "Entry 02-B goes straight into Royal Court's 6 PM board packet",
                    ],
                    "falsely_believes": [
                        "Royal Court's board will treat Entry 02-B as proof the Open-Minutes Charter is working cleanly",
                    ],
                    "hides": [
                        "Startled emotional relief—seeing him sign his own mistake without sulking finally proved the man from 2023 is genuinely changing",
                    ],
                    "must_not_know": [
                        "That a conservative board trustee is about to photocopy Entry 02-B out of the 6 PM board packet and hand it straight to Alistair Finch",
                    ],
                    "nested_tom": [
                        "Hannah believes Callum Reid just became fully invested in Winter Quarters after watching Julian own the floor stop",
                    ],
                },
                "npc_callum": {
                    "knows": [
                        "Julian slipped into a physical cadence note, got called out by Hannah, and signed his own union breach without blaming anyone",
                    ],
                    "falsely_believes": [
                        "Entry 02-B stays strictly an internal Equity UK and Royal Court rehearsal safeguard",
                    ],
                    "hides": [
                        "Genuine artistic excitement now that he trusts the room completely",
                    ],
                    "must_not_know": [
                        "That Entry 02-B will hit the London Sunday press out of context next week",
                    ],
                    "nested_tom": [
                        "Callum believes Hannah just unlocked the exact creative fire Scene Two needed",
                    ],
                },
            },
            "cause_and_effect": "Callum asked on Day One whether Julian would revert under real rehearsal heat -> Because of that, when Julian genuinely slips on a Scene Two blink cue, Hannah pulls her No-Ghosts veto and Julian countersigns Gareth's verbatim Entry 02-B -> Irreversible consequence: the London cast locks into real creative solidarity while Entry 02-B enters the 6 PM board packet straight into an unseen mole's hands.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Storms out of the rehearsal room crying that Julian never changed.",
                    "original_chosen_reaction": "Calls a crisp procedural stop, logs Entry 02-B calmly through Gareth Price, notes dryly that Julian's clean signature actually counts, and goes straight back to work on Scene Two.",
                    "new_light_reframe": "Turns institutional accountability into thrilling live drama rather than soap-opera meltdown.",
                    "voice_fingerprint_check": "Unsentimental, razor-steady stage authority ('You did not make me apologize for using my veto. That actually counts').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp heat of instant embarrassment transforming cleanly into steady pride that he did not hide behind status when caught.",
                    "whole_life_pressure": "Three missed pings from Martha Rosen sitting silent inside his coat pocket across the room.",
                    "sensory_perceptions": {
                        "sight": "Black ink of Gareth's verbatim quote drying beside his own steady signature.",
                        "hearing": "Callum's startled Glaswegian-London laugh breaking the hush.",
                        "touch_and_kinesthetics": "Cool ballpoint pen handed back to Gareth; bare wooden wall steady behind his shoulders.",
                        "smell": "Rain-damp rehearsal floorboards and ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Publicly confessing his Beat 35 knuckle-tap vanity on Nadia Osei's live New York Times tape."],
                    "emotions": {
                        "surface_emotion": "sober_unflinching_accountability",
                        "hidden_underlying_emotion": "quiet_exhilaration_seeing_real_trust_ignite_in_callum_and_hannah_eyes",
                    },
                    "needs": ["Step back cleanly and let Hannah and Callum own Scene Two"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Three years of guarded hyper-vigilance finally dropping one real notch after seeing her veto honored without resentment.",
                    "whole_life_pressure": "Needs to pick up cold medicine at Boots on King's Road before closing.",
                    "sensory_perceptions": {
                        "sight": "Julian stepping back behind the taped line with empty hands after signing Entry 02-B.",
                        "hearing": "Gareth clicking his pen shut cleanly.",
                        "touch_and_kinesthetics": "Crisp script pages lifting easily back into her palm.",
                        "smell": "Printed rag paper and cold glass.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["October 2023 Donmar when questioning Julian's cadence cue turned the entire room icy for a week."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_focus",
                        "hidden_underlying_emotion": "deep_surprised_relief_that_this_room_truly_belongs_to_the_craft",
                    },
                    "needs": ["Channel this clean electric tension directly into Scene Two with Callum"],
                    "intentions": "Run the probate turn again immediately while the air is razor sharp.",
                    "internal_monologue": "He caught himself, signed it in ink, and did not play the martyr for half a second. Alright, Julian. Now we actually have a play.",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet trade-union satisfaction watching an open-minutes protocol function exactly as intended.",
                    "whole_life_pressure": "Must upload today's scanned daily sheet to Royal Court's trustee portal before 6 PM.",
                    "sensory_perceptions": {
                        "sight": "Entry 02-B crisp and legible beneath both Julian's signature and his red Equity stamp.",
                        "hearing": "Callum laughing softly with newfound ease across the floor.",
                        "touch_and_kinesthetics": "Heavy ledger spine smooth under his palm.",
                        "smell": "Stamp ink and rain.",
                        "taste": "Builder's tea.",
                    },
                    "triggered_memories": ["Countless silent West End rooms where bad notes festered for months because nobody wrote them down."],
                    "emotions": {
                        "surface_emotion": "brisk_procedural_steadiness",
                        "hidden_underlying_emotion": "genuine_pride_watching_equity_transparency_heal_a_room_in_sixty_seconds",
                    },
                    "needs": ["Upload the 6 PM daily packet cleanly to the Royal Court board portal"],
                    "intentions": "Log the time Scene Two resumes and email today's packet at 6 PM sharp.",
                    "internal_monologue": "That right there is why you write everything down in daylight. One minute of honest ink just saved three weeks of poison.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold patient calculation waiting for his Brooks's Club trustee contact to forward Royal Court's weekly board packets.",
                    "whole_life_pressure": "Arthur Lindholm confirmed from Zurich this morning that their arts-trust syndicate holds enough liquidity to buy Royal Court's £380,000 private spring co-production guarantee fund outright by Friday.",
                    "sensory_perceptions": {
                        "sight": "Confidential Zurich wire confirmation glowing quietly on his Mayfair monitor.",
                        "hearing": "London winter rain pattering against St. Martin's Lane glass.",
                        "touch_and_kinesthetics": "Warm porcelain teacup balanced cleanly on its saucer.",
                        "smell": "Bergamot tea and polished leather.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["His Royal Court trustee friend remarking at Brooks's Club: 'If Kaczmarek logs even one slip on those silly open minutes, send it straight to me.'"],
                    "emotions": {
                        "surface_emotion": "serene_patient_poise",
                        "hidden_underlying_emotion": "icy_triumph_preparing_to_pair_a_funding_buyout_with_a_board_leak",
                    },
                    "needs": ["Receive Royal Court's internal daily minutes packet once Julian makes any logged mistake while Lindholm closes the £380K guarantee buyout"],
                    "intentions": "Review The Harbour Lease press proofs and wait patiently for his trustee's evening email.",
                    "internal_monologue": "Enjoy winning your little copyright test, Tessa. By next week Arthur owns your spring guarantee fund, and the moment Julian puts one honest flaw onto those open minutes, Sunday's papers will eat him alive.",
                    "offscreen_activity": "Coordinates Arthur Lindholm's covert £380,000 Zurich acquisition of Royal Court's private spring co-production guarantee fund while waiting for his board-level trustee contact to forward Entry 02-B out of tonight's 6 PM packet.",
                },
            ],
        },
        "screenplay_beat": {"script": script90},
        "player_handoff": {
            "active_dilemma": "Julian owned and countersigned Entry 02-B verbatim, unlocking genuine trust with Hannah and Callum—even as the 6 PM board packet enters an unseen mole's reach and urgent New York calls pile up on Julian's phone.",
            "prompt": "Jump ahead two days and three hours forty minutes to Thursday evening London / afternoon NYC (7:20 PM GMT / 2:20 PM EST, Jan 7) in Royal Court's corridor for Martha Rosen's emergency call over St. Mark's 7-day lender Cure Notice.",
        },
    }

    # =========================================================================
    # BEAT 91: Thu Jan 7, 2027 - 19:20:00Z (7:20 PM GMT London / 2:20 PM EST NYC, +2d 3h 40m)
    # London — Royal Court Corridor (Transatlantic Speaker Call with Martha & Claire
    # in NYC, witnessed by Tessa Byrne and Hannah Doyle at the doorway).
    # Broadway Crisis hits hard: January ice storm + Lindholm/Finch's planted
    # StageWire hit piece ("Director Abandons 44th Street") drops Week Seven
    # advance to 91.4% (-0.6 below lender floor!), triggering bridge officer
    # David Kowalski's formal 7-day Cure Notice expiring Sunday Jan 10 curtain!
    # Martha demands Julian either fly home or beg Simone to cancel Jan 11-13
    # Montreal tests. Julian refuses to touch Simone's contract and secures a
    # surgical 36-hour Friday-to-Sunday window from Tessa and Hannah!
    # =========================================================================
    p91 = (
        "I jump ahead two days and three hours forty minutes past two scorching days of Scene Two breakthroughs "
        "to Thursday evening, January 7, at 7:20 PM GMT (2:20 PM New York time) in Royal Court's quiet corridor "
        "just outside the rehearsal door, putting Martha Rosen and Claire on speaker right in front of Tessa "
        "Byrne and Hannah Doyle so London hears every number in broad daylight. When Martha snaps that freezing "
        "ice and a malicious StageWire syndicate piece claiming I abandoned Broadway just dropped Week Seven "
        "advance to ninety-one-point-four percent, triggering lender David Kowalski's formal Cure Notice expiring "
        "Sunday evening, and demands I call Simone's agent to cancel her January eleventh Montreal snow test OR "
        "let Martha invoke her standby recast hammer, I refuse outright to touch Simone's film contract and lock "
        "a surgical thirty-six-hour transatlantic turn right in front of both cities: "
        '"Nobody is calling Simone\'s agent, Martha, and nobody is touching her January eleventh Montreal flight '
        'or Naomi Delgado\'s standby chair. I already made that mistake once across five time zones and I am not '
        'making it twice. Tessa, Hannah, listen straight: if I take tomorrow morning\'s Heathrow flight after '
        'ten AM warmups, stand beside Martha, Rafael, Naomi, and Claire through Sunday afternoon\'s Cure Matinee, '
        'and fly overnight Sunday straight back into Monday\'s ten-thirty London call without missing one single '
        'rehearsal hour, Daniel and Gareth hold Saturday\'s table clean. Give me thirty-six hours to save '
        'Forty-Fourth Street without breaking either compact."'
    )
    script91 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - CORRIDOR - EVENING",
        "",
        "Julian holds his phone flat on speaker beside a brick pillar as Tessa Byrne and Hannah Doyle listen unblinking from the open rehearsal doorway. Martha Rosen's sharp New York voice cuts briskly through transatlantic static.",
        "",
        "MARTHA (V.O.)",
        f"""Ninety-one-point-four percent, Julian! Freezing rain on Forty-Fourth Street plus that dirty StageWire syndicate piece claiming you abandoned Broadway for Chelsea just dropped Week Seven six-tenths below my bridge line! David Kowalski served a formal Cure Notice at one PM: we close Sunday at ninety-two-point-zero or better, or my loan defaults! Call Simone's agent right now and beg Katrin to delay Montreal forty-eight hours, or I am exercising my standby recast override and dumping forty-percent flash codes tonight! {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "week_7_advance_91_4pct_formal_lender_cure_notice_expiring_sun_jan_10", "alert_level": "formal_bridge_lender_cure_notice_72h_countdown"}, "Ice storm and StageWire hit piece pushed St. Mark Week Seven advance to 91.4%, triggering lender David Kowalski's formal Cure Notice")}""",
        "",
        "CLAIRE (V.O.)",
        "Martha, breathe. Naomi Delgado and Rafael already told you face-to-face they will walk off any flash-code fire sale that turns our lobby into bargain-bin theater, and Simone's Montreal flight is contractually protected.",
        "",
        "JULIAN",
        "Nobody is calling Simone's agent, Martha, and nobody is touching her January eleventh Montreal flight or Naomi Delgado's standby chair. I already made that mistake once across five time zones and I am not making it twice. Tessa, Hannah, listen straight: if I take tomorrow morning's Heathrow flight after ten AM warmups, stand beside Martha, Rafael, Naomi, and Claire through Sunday afternoon's Cure Matinee, and fly overnight Sunday straight back into Monday's ten-thirty London call without missing one single rehearsal hour, Daniel and Gareth hold Saturday's table clean. Give me thirty-six hours to save Forty-Fourth Street without breaking either compact.",
        "",
        "Tessa checks her slim wristwatch once, glancing sideways at Hannah Doyle with crisp, unsentimental realism.",
        "",
        "TESSA",
        f"""You can have Friday afternoon through Sunday night, Julian, strictly because Daniel and Gareth Price are already scheduled for Saturday script cuts with Hannah and Callum anyway. Be back on this floor Monday at ten-thirty sharp, or my board chair will notice the empty chair before noon. {sc("M", "person_or_agent", "npc_tessa", 25, {"emotional": "sharp_embattled_resolve -> taut_transatlantic_vigilance", "knowledge_gained": "Granted Julian a strict 36-hour Friday-to-Sunday emergency NYC flight to defeat St. Mark's 91.4% Cure Notice while Daniel and Gareth cover Saturday London work"}, "Tessa authorized Julian's 36-hour NYC emergency flight while warning him her board chair is watching closely")}""",
        "",
        "HANNAH",
        "Go hold your Broadway line, Julian, and do not touch Simone's Montreal shoot to do it. Tell Martha from me that panic flash codes smell like blood to Arthur Lindholm. Monday ten-thirty sharp.",
        "",
        "MARTHA (V.O.)",
        f"""Fine! Get on the morning plane, Julian, because Kowalski's clock stops Sunday at five-ten PM sharp, and I am out of miracles on Forty-Fourth Street! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "sharp_strategic_vigilance -> cornered_lender_cure_crisis", "knowledge_gained": "Received formal Cure Notice from bridge lender David Kowalski requiring >=92.0% Week Seven close by Sunday Jan 10 at 5:10 PM"}, "Martha faced a live 72-hour Cure Notice deadline threatening St. Mark's domestic bridge loan")}""",
    ])

    beat91 = {
        "turn_metadata": {
            "beat_id": 91,
            "scene_title": "The Ninety-One Point Four Cure Notice",
            "location_id": "royal_court_corridor",
            "in_world_timestamp": "2027-01-07T19:20:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 | 7:20 PM GMT (2:20 PM EST)",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 40 minutes",
            "calendar_check": "Advances monotonically +2d 3h 40m from Tuesday Jan 5 15:40:00Z to Thursday Jan 7 19:20:00Z (7:20 PM GMT / 2:20 PM EST).",
            "why_cut_here": "Triggers the full dual-front crunch: St. Mark drops to 91.4% under ice and Lindholm's StageWire hit piece, triggering David Kowalski's 72-hour Cure Notice; Julian explicitly learns from Beat 88 by refusing to touch Simone's Montreal flight in front of both London and NYC, and secures a grueling 36-hour emergency turnaround—which also leaves London unguarded for 48 hours right as Lindholm's board ambush closes in!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants emergency rescue before Sunday 5:10 PM lender default; Julian wants 36 hours from Tessa and Hannah without abandoning London or sacrificing Simone's Montreal shoot.",
                    "what_if_they_fail": "Defaulting below 92.0% Sunday hands St. Mark to bridge lender default OR forces discount-dumping that destroys the production's integrity.",
                    "why_now": "7:20 PM Thursday GMT—70 hours left until Sunday Jan 10 closing curtain Cure deadline.",
                },
                "value_charge_flip": "dual_front_stability: fragile_momentum -> live_72h_broadway_cure_emergency",
                "active_opposition_and_clock": "David Kowalski's Sunday 5:10 PM Cure Notice (91.4% vs 92.0%) + Martha's flash-code panic + Monday 10:30 AM London recall.",
                "someone_behaves_badly": "Cornered by Kowalski's Cure Notice, Martha tries to pressure Julian into begging Simone to delay Montreal and threatens 40% flash-code dumping plus her standby recast override.",
            },
            "core_problem": "IS: Two cities just demanded Julian's physical presence inside the exact same 72-hour window while Martha edges toward panic shortcuts. SHOULD: Leadership absorbs physical exhaustion rather than breaking promises to actors.",
            "pressure_and_dilemma": "Flying 36 hours to save St. Mark repairs Julian's integrity toward Simone and Naomi—yet stepping out of London for a weekend gives Alistair Finch and his Royal Court board mole a clean 48-hour runway.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "91.4% Cure Notice puts the Broadway 92% floor on immediate life support while protecting Simone's non-coerced Montreal leave.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Martha threatens her unilateral recast override and flash codes; Claire reports Naomi and Rafael refusing bargain-bin dumping.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian explicitly corrects his Beat 88 slip publicly—refusing to touch Simone's Jan 11 Montreal flight even under a live Cure Notice.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Tessa warns her board chair is watching Julian's empty chair closely while Daniel and Gareth cover Saturday.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah backs Julian's 36-hour flight cleanly on condition he returns Monday 10:30 AM sharp.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Week Seven advance sits at 91.4% under ice and StageWire smears",
                        "Bridge officer David Kowalski served a formal Cure Notice expiring Sunday Jan 10 at 5:10 PM",
                        "Julian refused to touch Simone's Montreal flight and is flying home Friday morning to hold the line with Naomi and Rafael",
                    ],
                    "falsely_believes": [
                        "Flash discount codes might still be the fastest mechanical fix if Saturday looks thin",
                    ],
                    "hides": [
                        "Real exhaustion after personally guaranteeing her halved-royalty winter bridge",
                    ],
                    "must_not_know": [
                        "That Julian is about to put his own Broadway director royalties on the table Saturday to kill flash codes permanently",
                    ],
                    "nested_tom": [
                        "Martha believes Arthur Lindholm fed StageWire the 'abandoned Broadway' smear deliberately to trigger Kowalski's Cure Notice",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "St. Mark is facing a 72-hour 91.4% Cure Notice in New York",
                        "Julian is taking a 36-hour Friday-to-Sunday turnaround flight so London misses zero rehearsal hours",
                    ],
                    "falsely_believes": [
                        "Her board chair's chilly tone this week is purely routine winter budget caution",
                    ],
                    "hides": [
                        "Quiet unease because her board chair requested an unexpected Tuesday afternoon private meeting with Royal Court's finance committee",
                    ],
                    "must_not_know": [
                        "That a board trustee already leaked Gareth's Entry 02-B sheet to Alistair Finch yesterday",
                    ],
                    "nested_tom": [
                        "Tessa believes Julian proving he will not abandon Broadway actually strengthens his credibility with London",
                    ],
                },
            },
            "cause_and_effect": "Ice storms and Lindholm's StageWire hit piece pushed St. Mark to 91.4% -> Because of that, bridge lender David Kowalski serves a 72-hour Cure Notice expiring Sunday at 5:10 PM -> Irreversible consequence: Julian refuses to sacrifice Simone's Montreal shoot and takes a grueling 36-hour flight to NYC—opening both a face-to-face Grove Street repair tomorrow night and an unguarded 48-hour window in London.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Resents Julian flying back to New York mid-rehearsal and threatens to quit.",
                    "original_chosen_reaction": "Backs his 36-hour flight cleanly, warns Martha dryly that flash codes smell like blood to Lindholm, and holds him strictly to Monday 10:30 AM.",
                    "new_light_reframe": "Shows Beat 90's Entry 02-B accountability forged a real, unsentimental peer alliance between Hannah and Julian.",
                    "voice_fingerprint_check": "Sharp tactical Dublin-London edge ('panic flash codes smell like blood to Arthur Lindholm').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Razor physical resolve overriding transatlantic fatigue, determined to prove to Simone in person that Beat 88 will never repeat.",
                    "whole_life_pressure": "Needs to pack overnight for a 10:30 AM Friday Heathrow departure after morning warmups.",
                    "sensory_perceptions": {
                        "sight": "Red call timer ticking steadily on his phone screen beside rain-streaked corridor glass.",
                        "hearing": "Martha's tight urgent voice crackling over speaker beside Claire's calm counterweight.",
                        "touch_and_kinesthetics": "Cold painted brick steady behind his elbow.",
                        "smell": "London rain and corridor tea.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Hearing Simone click the Dec 22 video screen dark after he let Alistair Finch rattle him."],
                    "emotions": {
                        "surface_emotion": "decisive_unshakeable_command",
                        "hidden_underlying_emotion": "fierce_urgency_to_stand_face_to_face_with_simone_tomorrow_night_and_hold_both_cities_cleanly",
                    },
                    "needs": ["Fly home Friday morning, repair Grove Street honestly, and defeat Kowalski's Cure Notice without flash codes"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic artistic-director discipline balancing loyalty to Julian's dual crunch against quiet awareness of board pressure.",
                    "whole_life_pressure": "Finance committee asked to review Royal Court's £380K spring co-production guarantee paperwork early next week.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping his phone on speaker so London hears every word openly instead of whispering behind closed doors.",
                        "hearing": "Martha's sharp panic over 91.4%.",
                        "touch_and_kinesthetics": "Slim leather watch strap cool at her wrist.",
                        "smell": "Warm wool and corridor dust.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Watching commercial West End hits crumble when producers panicked and dumped cheap discount tickets."],
                    "emotions": {
                        "surface_emotion": "crisp_measured_support",
                        "hidden_underlying_emotion": "nagging_instinct_that_next_tuesday_board_review_holds_an_unseen_storm",
                    },
                    "needs": ["Keep Saturday's table cuts humming with Daniel, Hannah, Callum, and Gareth while Julian flies"],
                    "intentions": "Confirm Monday 10:30 AM sharp and prepare her own finance notes for next week.",
                    "internal_monologue": "He put Martha straight on speaker in front of us rather than sneaking off to Heathrow. Good. Just get back Monday morning before my chair starts asking awkward questions.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental respect noticing Julian immediately defended Simone's Montreal shoot without hesitation.",
                    "whole_life_pressure": "Act Two read-through with Daniel and Callum locked for Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Julian's unblinking posture facing both cities at once.",
                        "hearing": "Claire confirming Naomi Delgado refused bargain-bin flash codes.",
                        "touch_and_kinesthetics": "Warm knit sleeve folded over her forearm in the doorway.",
                        "smell": "Old London timber and damp air.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Julian refusing to defend his ego on Entry 02-B two days ago."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_backing",
                        "hidden_underlying_emotion": "quiet_admiration_watching_him_refuse_to_sacrifice_simone_calendar_for_broadway_math",
                    },
                    "needs": ["Keep Saturday's London table sharp with Daniel and Callum"],
                    "intentions": "Send Julian off with clear Monday expectations and stay focused on Act Two.",
                    "internal_monologue": "He did not hesitate half a second before defending Simone's film dates in front of a panicked producer. Fine. Go win Sunday matinee, Julian, and bring that exact spine back Monday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, watchful steadiness reading Claire's brief text telling her Julian just shut down Martha's attempt to touch her Montreal flight and is flying home tomorrow.",
                    "whole_life_pressure": "Packing heavy winter woolens for Sunday morning's 9:15 AM LaGuardia flight to Montreal.",
                    "sensory_perceptions": {
                        "sight": "Claire's terse backstage text glowing warm on her nightstand beside her packed Montreal parka.",
                        "hearing": "Midtown sleet tapping softly against Grove Street windows.",
                        "touch_and_kinesthetics": "Heavy wool sweater folded neatly between her hands.",
                        "smell": "Cedar closet wood and ginger tea.",
                        "taste": "Warm ginger.",
                    },
                    "triggered_memories": ["Clicking the Dec 22 laptop screen dark and wondering if Julian would truly hear what she meant."],
                    "emotions": {
                        "surface_emotion": "quiet_clear_eyed_focus",
                        "hidden_underlying_emotion": "warm_startled_relief_learning_he_flew_back_without_asking_her_to_yield_one_day",
                    },
                    "needs": ["Meet Julian face-to-face tomorrow night on Grove Street and hear the whole unvarnished truth about London"],
                    "intentions": "Text Julian one clean line telling him Grove Street's door is open Friday evening when he lands.",
                    "internal_monologue": "Claire says he shut Martha down flat on speaker in front of London and is getting on a morning plane anyway. Alright, Julian. Come through my door tomorrow night and tell me everything straight.",
                    "offscreen_activity": "Learns via Claire's backstage message that Julian flatly refused Martha's plea to touch her Montreal flight and sends Julian one calm text opening Grove Street for Friday evening straight from JFK.",
                },
            ],
        },
        "screenplay_beat": {"script": script91},
        "player_handoff": {
            "active_dilemma": "St. Mark faces a 72-hour Cure Notice at 91.4%; Julian refused to touch Simone's Montreal shoot, locked a 36-hour flight home, and received Simone's quiet green light for Grove Street tomorrow night.",
            "prompt": "Jump ahead twenty-eight hours and ten minutes across the Atlantic to Friday evening, Jan 8, at 6:30 PM EST (23:30Z) inside Simone's Grove Street walk-up for your brief transatlantic overlap before Montreal and Sunday's Cure Matinee.",
        },
    }

    # =========================================================================
    # BEAT 92: Fri Jan 8, 2027 - 23:30:00Z (Fri Jan 8, 6:30 PM EST NYC, +1d 4h 10m)
    # NYC — Simone's Grove Street Walk-Up.
    # Brief 36-hour transatlantic overlap before Simone flies to Montreal Sunday
    # morning and Julian flies back to London Sunday night!
    # First: Honest adult repair of Beat 88's Dec 22 friction + unvarnished
    # confession of Beat 90's Entry 02-B slip with Hannah Doyle (zero armor!).
    # Second: EARNED CONSENSUAL ADULT INTIMACY #2:
    # 50% warm, literary, non-graphic soft-erotic prose (lips, warm neck,
    # collarbone, waist, hands, unhurried breath in winter lamplight) +
    # 50% crisp HBO FADE TO BLACK cutting directly into Beat 93's morning aftermath!
    # =========================================================================
    p92 = (
        "I jump ahead twenty-eight hours and ten minutes across the Atlantic straight from Heathrow and Friday "
        "afternoon JFK sleet to Friday evening, January 8, at 6:30 PM EST inside Simone's warm Grove Street "
        "living room, setting my damp travel bag beside her packed Montreal parka near the radiator without "
        "reaching for a single piece of charm or haste. Before crossing the narrow oak floorboards to touch her, "
        "I look straight into her clear, watchful eyes to settle December twenty-second and every honest hour "
        "of London clean on the table: "
        '"First, December twenty-second was dead wrong, Simone. Alistair Finch waved ninety-one-point-eight '
        'across a Chelsea bar and I let my old scheduler reflex try to move your Montreal crew while leaving my '
        'own London calendar untouched. You were right to cut the screen, and I told Martha on speaker yesterday '
        'nobody is touching one hour of your Quebec shoot. Second, since you deserve the whole truth about '
        'London with zero polish: Tuesday afternoon I slipped mid-scene and told Hannah Doyle to hold her blink '
        'across a comma, she pulled her No-Ghosts veto in front of the cast, and I countersigned my own mistake '
        'on Gareth Price\'s open minutes. It stung like hell, it made the room real, and walking back through '
        'this door is the only place I have wanted to be all week."'
    )
    script92 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "Winter sleet blurs West Village streetlamps outside. Julian sets his wet wool bag beside Simone's packed Montreal parka near the hissing radiator and stops three feet clear of her in warm lamplight.",
        "",
        "JULIAN",
        "First, December twenty-second was dead wrong, Simone. Alistair Finch waved ninety-one-point-eight across a Chelsea bar and I let my old scheduler reflex try to move your Montreal crew while leaving my own London calendar untouched. You were right to cut the screen, and I told Martha on speaker yesterday nobody is touching one hour of your Quebec shoot. Second, since you deserve the whole truth about London with zero polish: Tuesday afternoon I slipped mid-scene and told Hannah Doyle to hold her blink across a comma, she pulled her No-Ghosts veto in front of the cast, and I countersigned my own mistake on Gareth Price's open minutes. It stung like hell, it made the room real, and walking back through this door is the only place I have wanted to be all week.",
        "",
        "Simone listens without interrupting, her dark eyes reading every plain word before a slow, deep exhale softens the line of her shoulders.",
        "",
        "SIMONE",
        f"""You did not hide December twenty-second behind an apology speech, and you did not hide Tuesday's London slip behind a hero story. Claire told me you shut Martha down flat on speaker yesterday, and hearing you own Gareth's open-minutes log straight out of your mouth tells me everything I needed to know about working beside Hannah Doyle. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "sharp_wounded_dignity -> deeply_healed_sensual_trust", "knowledge_gained": "Learned Julian owned his Dec 22 triage error cleanly and countersigned Beat 90's Entry 02-B slip aloud in London without hiding it from her", "social_relational": "fully_repaired_transatlantic_parity_during_36h_overlap"}, "Julian's unvarnished candor about both Dec 22 and Beat 90's Entry 02-B fully restored adult parity at Grove Street")}""",
        "And notice what I am not asking you tonight, Julian: I am not asking how you are going to fix Kowalski's Cure Notice tomorrow morning, because Saturday belongs to Forty-Fourth Street and Sunday belongs to two different airplanes. Tonight belongs right here.",
        "",
        "She crosses the three remaining feet without hurry, slipping her warm hands cleanly inside his open wool coat to rest steady against his ribs as she lifts her face to his.",
        "",
        "SIMONE",
        f"""Thirty-six hours across an ocean, and you still smell like London rain. Come here and stop talking for five minutes. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "healed_transatlantic_parity_and_unguarded_consensual_intimacy"}, "Complete unarmed truth repaired Beat 88's transatlantic bruise cleanly under trg_offstage_parity_vow", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Their mouths meet warm and unhurried in the quiet room, her lips parting easily beneath his as Julian's coat slips silently onto the chair behind him. His palms trace slowly along the warm curve of her waist and up across her shoulder blades while his mouth moves unhurriedly along her jawline to the pulse warm beneath her collarbone.",
        "",
        "SIMONE",
        "Stay close. No five time zones tonight.",
        "",
        "Her fingers lace through the back of his hair, drawing his warmth flush against her breath as the low lamp throws long shadows across the bedroom threshold and the door swings softly shut behind them.",
        "",
        "FADE TO BLACK.",
    ])

    beat92 = {
        "turn_metadata": {
            "beat_id": 92,
            "scene_title": "Thirty-Six Hours Without Armor",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-01-08T23:30:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 | 6:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d 4h 10m across Friday Heathrow->JFK flight from Thursday Jan 7 19:20:00Z to Friday Jan 8 23:30:00Z (6:30 PM EST).",
            "why_cut_here": "Pays off Beat 88's transatlantic friction with genuine adult depth (Julian confesses BOTH his Dec 22 scheduler reflex AND Beat 90's Entry 02-B slip with zero polish), then earns Consensual Adult Intimacy #2 (50% warm, sensory, non-graphic soft-erotic prose + 50% crisp HBO fade-to-black) cutting cleanly into Beat 93's sharp Saturday morning reckoning!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants honest repair with Simone without hiding his Beat 90 London slip; Simone wants proof their parity survived five time zones and genuine adult presence before two separate Sunday flights.",
                    "what_if_they_fail": "Leaving Beat 88's bruise or London's Entry 02-B unspoken turns Sunday's departure into quiet emotional fracture.",
                    "why_now": "Friday 6:30 PM EST—their sole unhurried night together inside Julian's 36-hour turnaround before Montreal and London.",
                },
                "value_charge_flip": "transatlantic_bond: bruised_distance -> deeply_healed_unmasked_intimacy",
                "active_opposition_and_clock": "Sunday 9:15 AM Montreal flight + Sunday 5:10 PM St. Mark Cure deadline + Sunday night Heathrow return.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Two exhausting careers across an ocean nearly corroded their honesty three weeks ago. SHOULD: Real belonging heals through unvarnished admission rather than smooth flattery.",
            "pressure_and_dilemma": "Rebuilding total trust right before Sunday separates them again raises the emotional stakes sky-high heading into Beat 94's Cure Compact and Beat 96's London Midpoint Reversal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Heals Beat 88's fracture completely through total unarmed candor (owning both Dec 22 and Entry 02-B) before consensual intimacy.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Suspended outside the Grove Street threshold tonight; Saturday morning immediately activates the 92% Broadway defense.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael face Martha's flash-code temptation early tomorrow morning.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Julian voluntarily discloses Entry 02-B's exact truth to Simone—unaware Alistair Finch already holds a leaked photocopy in London.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Daniel and Gareth hold Saturday's London floor cleanly while Julian takes his 36-hour NYC turn.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian owned his Dec 22 managerial slip cleanly and refused Martha's plea to touch her Montreal flight",
                        "Julian slipped on a Scene Two blink cue in London Tuesday, honored Hannah's No-Ghosts veto, and countersigned Entry 02-B on Gareth Price's open minutes",
                    ],
                    "falsely_believes": [
                        "Entry 02-B settled London's rehearsal room safely for good",
                    ],
                    "hides": [
                        "Deep, fierce happiness realizing Julian chose total candor over trying to look impressive in front of her",
                    ],
                    "must_not_know": [
                        "That Martha is about to try pushing 40% flash discount codes behind Naomi's back tomorrow morning",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will stand rock-steady beside Naomi and Rafael tomorrow without blinking at Kowalski's Cure Notice",
                    ],
                },
            },
            "cause_and_effect": "Julian defended Simone's Montreal shoot on speaker in Beat 91 and flew straight from Heathrow -> Because of that, he enters Grove Street unarmed, owns both Dec 22 and London's Entry 02-B honestly, and heals their adult parity into deeply earned consensual closeness -> Irreversible consequence: both enter tomorrow's Broadway Cure showdown and Sunday's split flights completely aligned.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Interrogates Julian anxiously about Hannah Doyle or melts instantly the moment he arrives at the door.",
                    "original_chosen_reaction": "Weighs both his Dec 22 admission and his unforced disclosure of Beat 90's Entry 02-B calmly, refuses to let Broadway logistics colonize tonight, and closes the distance wholly on equal adult terms.",
                    "new_light_reframe": "Anchors consensual intimacy squarely in hard-won mutual respect and emotional parity.",
                    "voice_fingerprint_check": "Grounded, warm, unsentimental adult cadence ('Thirty-six hours across an ocean, and you still smell like London rain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale of exhaustion giving way completely to warm, unguarded presence.",
                    "whole_life_pressure": "Saturday morning St. Mark Cure showdown in fourteen hours; Heathrow return flight Sunday night.",
                    "sensory_perceptions": {
                        "sight": "Warm lamp glow curving along Simone's collarbone and shoulder beside her packed Montreal parka.",
                        "hearing": "Winter sleet soft on dark panes over their quiet mingling breath.",
                        "touch_and_kinesthetics": "Heat of Simone's palms sliding steady inside his open wool coat; soft curve of her waist beneath his hands.",
                        "smell": "Cedar soap, warm skin, damp winter wool.",
                        "taste": "Warm lips.",
                    },
                    "triggered_memories": ["Standing silently in his Chelsea hotel room Dec 22 staring at the dark laptop screen wishing he could take back three sentences."],
                    "emotions": {
                        "surface_emotion": "unguarded_warm_stillness",
                        "hidden_underlying_emotion": "profound_relief_holding_genuine_belonging_with_zero_secrets_left_between_them",
                    },
                    "needs": ["Hold tonight completely present before Saturday's Cure battle begins"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete dissolution of December's bruise replaced by fierce, quiet sensual warmth.",
                    "whole_life_pressure": "Two Saturday St. Mark performances tomorrow before flying out of LaGuardia Sunday morning at 9:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Julian's heavy wool coat slipping silently onto the chair behind him.",
                        "hearing": "The low radiator hiss fading beneath his unhurried breath against her neck.",
                        "touch_and_kinesthetics": "Warmth of his mouth tracing slow below her jaw; his steady shoulders beneath her fingers.",
                        "smell": "Cold London rain fading into warm skin and cedar.",
                        "taste": "Warm lips and salt.",
                    },
                    "triggered_memories": ["Her Saturday night Dec 19 promise that five time zones would never turn them polite."],
                    "emotions": {
                        "surface_emotion": "warm_certain_desire",
                        "hidden_underlying_emotion": "deep_unshakeable_certainty_that_she_chose_a_man_capable_of_real_truth",
                    },
                    "needs": ["Claim tonight wholly unhurried before two airplanes pull them apart Sunday"],
                    "intentions": "Draw Julian smoothly past the bedroom threshold with zero clocks or producers in the room.",
                    "internal_monologue": "He did not even wait for me to ask about London; he laid Entry Zero-Two-B straight in my lap before touching my coat. No five time zones tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective defiance after Martha left a late-evening voicemail floating a 40% flash discount code for Sunday matinee.",
                    "whole_life_pressure": "Stepping in for Simone starting Sunday matinee through Wednesday's entire Montreal snow-test run.",
                    "sensory_perceptions": {
                        "sight": "Martha's panicked 7 PM email draft for a 'Winter Flash 40' promo code glowing on her phone screen in Washington Heights.",
                        "hearing": "Rafael's brisk voice on her kitchen speaker backing her refusal flat-out.",
                        "touch_and_kinesthetics": "Warm mug of peppermint tea steady on her kitchen table.",
                        "smell": "Peppermint and radiator heat.",
                        "taste": "Hot mint tea.",
                    },
                    "triggered_memories": ["Signing trg_standby_sovereignty_clause promising never to turn St. Mark into bargain-bin theater."],
                    "emotions": {
                        "surface_emotion": "razor_unsentimental_resolve",
                        "hidden_underlying_emotion": "fierce_loyalty_to_the_company_refusing_to_let_martha_panic_cheapen_their_porch",
                    },
                    "needs": ["Call Julian and Simone first thing Saturday morning with Rafael before Martha hits send on the flash code"],
                    "intentions": "Ring Julian at 8:15 AM sharp tomorrow morning alongside Rafael to block Martha's 40% promo stunt.",
                    "internal_monologue": "Forty percent off flash codes on Sunday matinee? That tells every broker on Broadway we are bleeding. Rafael and I will call Julian at eight-fifteen tomorrow morning and stop Martha cold.",
                    "offscreen_activity": "Receives Martha's late-night draft for a 40% Sunday flash discount code, confers immediately with Rafael, and sets an 8:15 AM Saturday morning call to Julian and Simone to block it.",
                },
            ],
        },
        "screenplay_beat": {"script": script92},
        "player_handoff": {
            "active_dilemma": "Grove Street fades cleanly on fully healed adult closeness; tomorrow morning Naomi Delgado and Rafael call early to stop Martha's panicked 40% flash-code scheme before Sunday's Cure deadline.",
            "prompt": "Cut thirteen hours and forty-five minutes past the fade-to-black to Saturday morning, Jan 9, at 8:15 AM EST (13:15Z) in Simone's Grove Street kitchen for the morning aftermath and Naomi's urgent call.",
        },
    }

    return [(p89, beat89), (p90, beat90), (p91, beat91), (p92, beat92)]


def build_chunk_08_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 93-96: Grove Street Dawn Aftermath, January Bridge Cure Compact, 92.8% Cure Victory, Costly Season 2 Midpoint Reversal in London."""

    # =========================================================================
    # BEAT 93: Sat Jan 9, 2027 - 13:15:00Z (Sat Jan 9, 8:15 AM EST, +13h 45m)
    # NYC — Simone's Grove Street Kitchen. Crisp HBO Morning Aftermath cutting
    # directly from Beat 92's FADE TO BLACK!
    # Naomi Delgado & Rafael call on speaker: Martha tried to launch a 40%
    # "Winter Flash 40" discount blast AND emailed Simone's agent behind their
    # backs begging for a 48-hour Montreal delay! Julian backs Naomi & Simone
    # cleanly and summons Greg Okafor (Season 1 Equity callback) for a noon showdown.
    # =========================================================================
    p93 = (
        "I cut thirteen hours and forty-five minutes past the fade-to-black to Saturday morning, January 9, at "
        "8:15 AM EST inside Simone's bright winter-lit Grove Street kitchen, setting two stoneware mugs of hot "
        "black coffee beside her packed Montreal parka and rolling suitcase as my phone rings on the oak counter "
        "with Naomi Delgado and Rafael calling together on speaker from St. Mark's stage door. Listening calmly "
        "as Naomi reveals Martha drafted a panicked forty-percent flash discount code overnight AND quietly "
        "emailed Simone's agent asking to push Montreal forty-eight hours without telling anyone, I meet Simone's "
        "sharp morning gaze across the sunlit table and speak dead steady into the speaker: "
        '"Hold every marketing button down until twelve-thirty, Naomi, and thank you and Rafael for calling '
        'straight instead of letting Martha turn Forty-Fourth Street into a fire sale. Simone is boarding her '
        'nine-fifteen AM LaGuardia flight to Montreal tomorrow morning with zero agent interference, and not one '
        'forty-percent code is touching our box office. Tell Martha and Claire to meet us in St. Mark\'s '
        'mezzanine at twelve-thirty sharp before matinee, and I am calling Actors\' Equity deputy Greg Okafor '
        'myself right now to witness a binding January Cure Compact that puts my own royalties on the hook '
        'instead of your contracts."'
    )
    script93 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - MORNING",
        "",
        "FADE IN.",
        "",
        "8:15 AM. Pale January sunlight crosses the oak kitchen table over two steaming coffee mugs and Simone's packed Montreal suitcase by the radiator. On speakerphone between them, Naomi Delgado's crisp voice cuts clean beside Rafael.",
        "",
        "NAOMI (V.O.)",
        f"""Sorry to interrupt your one calm morning in New York, Julian, Simone, but Martha panicked overnight. She loaded a forty-percent 'Winter Flash Forty' discount blast scheduled to send at ten AM, and Rafael just caught her assistant copying Simone's agent on an email begging Katrin Lindstrom for a forty-eight-hour Montreal delay. {sc("M", "person_or_agent", "npc_naomi", 25, {"emotional": "seasoned_broadway_assurance -> fierce_protective_clarity", "knowledge_gained": "Discovered Martha staged a 40% flash discount blast and quietly emailed Simone's agent seeking a 48-hour Montreal delay"}, "Naomi Delgado exposed Martha's overnight flash-code scheme and backchannel email to Simone's agent")}""",
        "",
        "RAFAEL (V.O.)",
        "We told Martha straight that forty-percent dumping violates the whole spirit of our Standby Sovereignty Clause and screams weakness to Arthur Lindholm. She said nobody else is signing David Kowalski's Cure Notice tomorrow at five-ten.",
        "",
        "Simone wraps both hands around her warm mug, her dark eyes steady and wry across the morning sunlight toward Julian.",
        "",
        "SIMONE",
        "My agent knows nobody touches my Quebec flight without my signature, Naomi, so breathe easy on that half. Still, Martha trying to go behind our backs at eight AM means Kowalski's clock has her genuinely scared.",
        "",
        "JULIAN",
        "Hold every marketing button down until twelve-thirty, Naomi, and thank you and Rafael for calling straight instead of letting Martha turn Forty-Fourth Street into a fire sale. Simone is boarding her nine-fifteen AM LaGuardia flight to Montreal tomorrow morning with zero agent interference, and not one forty-percent code is touching our box office. Tell Martha and Claire to meet us in St. Mark's mezzanine at twelve-thirty sharp before matinee, and I am calling Actors' Equity deputy Greg Okafor myself right now to witness a binding January Cure Compact that puts my own royalties on the hook instead of your contracts.",
        "",
        "A startled, sharp laugh bursts cleanly out of Rafael over the speaker.",
        "",
        "RAFAEL (V.O.)",
        f"""Your own Broadway director royalties against Kowalski's shortfall? Now that shuts Martha's flash-code blast down in ten seconds flat. Twelve-thirty in the mezzanine, Julian; Naomi and I will bring Claire's advance log. {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "steady_all_in_grit -> galvanized_unshakeable_solidarity", "knowledge_gained": "Learned Julian intends to stake his own Broadway director royalties under Greg Okafor's witness to stop Martha's flash codes and protect Simone's Montreal flight"}, "Rafael rallied behind Julian's plan to put personal financial skin on the table instead of actors' contracts")}""",
        "",
        "The line clicks off cleanly. Simone tilts her head once, brushing her fingertips briefly across the back of Julian's wrist beside his steaming mug.",
        "",
        "SIMONE",
        "Look at you putting your own checkbook under Martha's nose instead of touching my flight or Naomi's billing. Drink your coffee; let us go save Forty-Fourth Street properly at twelve-thirty.",
    ])

    beat93 = {
        "turn_metadata": {
            "beat_id": 93,
            "scene_title": "Coffee & Flash Codes at Dawn",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-01-09T13:15:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 | 8:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h 45m across Beat 92's FADE TO BLACK from Friday Jan 8 23:30:00Z to Saturday Jan 9 13:15:00Z (8:15 AM EST).",
            "why_cut_here": "Cuts cleanly from Beat 92's consensual fade-to-black into crisp HBO morning aftermath: Martha's overnight backchannel panic (40% flash codes + emailing Simone's agent behind everyone's backs) triggers Julian's decisive commitment to stake his own Broadway royalties before Actors' Equity deputy Greg Okafor at noon.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi and Rafael want Julian to halt Martha's 10 AM flash-code blast; Julian wants to protect Simone's Montreal flight and Naomi's billing by putting his own royalties on the line.",
                    "what_if_they_fail": "Launching a 40% fire sale at 10 AM ruins St. Mark's prestige pricing and hands Lindholm proof of Broadway collapse.",
                    "why_now": "8:15 AM Saturday—105 minutes before Martha's scheduled 10 AM flash-code email blast.",
                },
                "value_charge_flip": "morning_calm: warm_aftermath -> focused_ensemble_mobilization",
                "active_opposition_and_clock": "10:00 AM scheduled flash-code blast + Sunday 5:10 PM Kowalski Cure Notice.",
                "someone_behaves_badly": "Behind everyone's backs overnight, Martha loaded a 40% flash-code blast and had her assistant email Simone's agent requesting a 48-hour Montreal delay.",
            },
            "core_problem": "IS: Fear of personal loan default pushed Martha back toward backroom manipulation and bargain-bin discounting. SHOULD: A leader absorbs financial risk personally rather than passing panic onto actors.",
            "pressure_and_dilemma": "Putting Julian's own Broadway director royalties through March on the line risks real personal loss if snow keeps Sunday below 92%—yet it is the only clean coin that disarms Martha's panic without bullying anyone.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Dawn aftermath proves total alignment: Simone watches Julian protect her Montreal flight with his own checkbook instead of words.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi and Rafael invoke the spirit of standby sovereignty to block Martha's 40% discount fire sale.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Protects non-coercion on Simone's Montreal leave while preparing Beat 94's formal Cure Compact.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Meanwhile across the Atlantic, Alistair Finch holds his leaked copy of Entry 02-B preparing Monday/Tuesday's London ambush.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Daniel and Gareth are running clean Saturday script cuts in London while Julian handles St. Mark.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Martha staged a 40% flash discount blast for 10 AM and emailed her agent asking to delay Montreal 48 hours",
                        "Julian immediately blocked both and offered to put his own Broadway director royalties through March on the hook under Greg Okafor's witness",
                    ],
                    "falsely_believes": [
                        "Once Sunday's Cure Notice clears cleanly, both New York and London will have breathing room through February",
                    ],
                    "hides": [
                        "Deep quiet joy watching Julian defend her freedom without blinking when real money is on the line",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Zurich syndicate just closed on Royal Court's £380,000 spring guarantee fund in London",
                    ],
                    "nested_tom": [
                        "Simone believes Martha will immediately drop the flash-code panic once Julian puts real skin in the Cure Compact",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "Julian backed her and Rafael instantly, killed the 40% blast, and summoned Greg Okafor for 12:30 PM",
                    ],
                    "falsely_believes": [
                        "Sunday's matinee is purely about crossing 92.0% for Martha's domestic lender",
                    ],
                    "hides": [
                        "Fierce pride realizing she is about to carry St. Mark's entire Cure deadline onstage tomorrow afternoon",
                    ],
                    "must_not_know": [
                        "What storm is gathering behind Royal Court's boardroom doors in London",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian staking his own royalties proves he truly trusts her and Rafael to fill the house honestly",
                    ],
                },
            },
            "cause_and_effect": "Martha panicked under Kowalski's Cure Notice overnight and queued a 40% flash blast plus an email to Simone's agent -> Because of that, Naomi and Rafael call Grove Street at 8:15 AM and Julian commits his own Broadway royalties before Greg Okafor at 12:30 PM -> Irreversible consequence: sets up Beat 94's binding January Cure Compact with personal stakes on the table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Explodes furiously at Martha over the backchannel email to her agent.",
                    "original_chosen_reaction": "Stays completely cool knowing her agent cannot move her without her signature, reads Martha's panic with dry compassion, and smiles quietly watching Julian step up with his own checkbook.",
                    "new_light_reframe": "Shows Simone's sovereign confidence and deep mutual respect right before Montreal.",
                    "voice_fingerprint_check": "Grounded, clear-eyed restraint ('Drink your coffee; let us go save Forty-Fourth Street properly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean, grounded decisiveness after a deeply restful night—zero panic, ready to back words with personal royalties.",
                    "whole_life_pressure": "Needs to call Greg Okafor by 9 AM and review Saturday matinee numbers with Claire before 12:30.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight cutting across Simone's packed Montreal suitcase and steaming stoneware mugs.",
                        "hearing": "Rafael's bright startled laugh crackling over speakerphone.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle in his left hand; Simone's brief warm touch against his wrist.",
                        "smell": "Fresh dark roast coffee and cold window glass.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing before Greg Okafor in Season One Beat 42 deeding the brass lighter into File 44-B when real stakes required real surrender."],
                    "emotions": {
                        "surface_emotion": "calm_decisive_clarity",
                        "hidden_underlying_emotion": "deep_steadiness_knowing_he_just_proved_dec_22_is_truly_dead_and_buried",
                    },
                    "needs": ["Sign the binding January Cure Compact at 12:30 PM cleanly and kill Martha's flash-code blast permanently"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant grounded calm after last night's full repair, sharpening cleanly for Saturday's two final Broadway shows before Montreal.",
                    "whole_life_pressure": "Needs to double-check her passport and Montreal location call sheet before heading to 44th Street.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady eyes locking hers across bright morning oak.",
                        "hearing": "Naomi Delgado laying out Martha's overnight stunt without a shred of drama.",
                        "touch_and_kinesthetics": "Warm wool robe sleeves; smooth stoneware mug under her palms.",
                        "smell": "Coffee and cedar.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Asking Julian on Beat 64's white spike tape whether he could hold truth without a stage prop."],
                    "emotions": {
                        "surface_emotion": "wry_grounded_warmth",
                        "hidden_underlying_emotion": "fierce_pride_watching_the_whole_company_refuse_cheap_fear",
                    },
                    "needs": ["Stand beside Naomi, Rafael, and Julian at 12:30 PM and give St. Mark two unforgettable Saturday shows before flying Sunday"],
                    "intentions": "Finish coffee, pack her dressing-room bag, and walk up to 44th Street beside Julian.",
                    "internal_monologue": "Not one word of panic, not one tug on my coat sleeve. He just put his own Broadway royalties straight onto Martha's desk so Naomi keeps her pride and I keep my plane.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Saturday morning readiness as his phone rings while reading the paper in Brooklyn beside his wife Denise.",
                    "whole_life_pressure": "Promised Denise he would help clear their icy Brooklyn brownstone stoop before noon.",
                    "sensory_perceptions": {
                        "sight": "Julian Kaczmarek's caller ID flashing unexpectedly on a Saturday morning.",
                        "hearing": "Coffee percolating in his kitchen.",
                        "touch_and_kinesthetics": "Warm folded newspaper under his left forearm.",
                        "smell": "Bacon, coffee, cold Brooklyn air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Witnessing Julian's Equal-Billing & Zero-Relic Covenant in Beat 42."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_curiosity",
                        "hidden_underlying_emotion": "quiet_respect_when_a_director_calls_equity_voluntarily_instead_of_ducking_them",
                    },
                    "needs": ["Hear what St. Mark needs witnessed at 12:30 PM and make sure actors' contracts stay spotless"],
                    "intentions": "Answer Julian's call, grab his winter coat and union seal, and catch the subway to 44th Street by noon.",
                    "internal_monologue": "Julian calling me at eight-thirty on a Saturday morning means Martha Rosen is panicking again and he wants Equity ink on the table to stop her. Better grab my coat.",
                    "offscreen_activity": "Answers Julian's 8:30 AM call in Brooklyn, grabs his Actors' Equity deputy seal, and heads into Midtown to witness St. Mark's 12:30 PM Cure Compact.",
                },
            ],
        },
        "screenplay_beat": {"script": script93},
        "player_handoff": {
            "active_dilemma": "Naomi and Rafael halted Martha's panicked 40% flash-code blast; at 12:30 PM the entire company and Equity Deputy Greg Okafor meet in St. Mark's mezzanine to lock a binding January Cure Compact.",
            "prompt": "Step forward four hours and fifteen minutes to Saturday at 12:30 PM EST in St. Mark's mezzanine lounge with Martha, Naomi, Rafael, Claire, Simone, and Actors' Equity deputy Greg Okafor.",
        },
    }

    # =========================================================================
    # BEAT 94: Sat Jan 9, 2027 - 17:30:00Z (Sat Jan 9, 12:30 PM EST, +4h 15m)
    # NYC — St. Mark Mezzanine Lounge.
    # Season 1 callback: Equity Deputy Greg Okafor witnessing St. Mark's walnut
    # table once again!
    # Julian kills Martha's 40% flash-code panic and backchannel Montreal push,
    # planting NEW COMPLEX TRIGGER #2: trg_january_bridge_cure_compact — staking
    # 100% of his Broadway director royalties through March against Kowalski's
    # 92.0% Cure Notice while permanently retiring Martha's recast hammer if
    # Naomi Delgado and Rafael hold >=92.0% cleanly tomorrow!
    # =========================================================================
    p94 = (
        "I step forward four hours and fifteen minutes to Saturday at 12:30 PM EST around St. Mark's walnut "
        "mezzanine table with Martha Rosen, Naomi Delgado, Rafael, Claire, Simone, and Actors' Equity deputy Greg "
        "Okafor seated cleanly beside the printed Cure Notice from bridge officer David Kowalski. Setting my "
        "handwritten royalty pledge directly over Martha's killed forty-percent flash-code printout, I meet "
        "Martha's razor-taut stare without raising my voice and lay down the binding January Cure Compact: "
        '"Delete that forty-percent blast permanently, Martha, and send Simone\'s agent a two-line retraction '
        'right now before Greg stamps this page. Here is our January Ninety-Two Percent Cure Compact: zero '
        'discount dumping, zero encroachment on Simone\'s Montreal shoot, full marquee billing on Naomi Delgado '
        'and Rafael for tomorrow\'s Cure Matinee, plus a twenty-minute open post-show talk on Daniel\'s text with '
        'Nadia Osei\'s Times column posted straight at the box office. If Week Seven closes below ninety-two-point-zero '
        'tomorrow at five-ten PM, I personally forfeit one hundred percent of my Broadway director royalties '
        'through March to cover your lender shortfall. If Naomi and Rafael clear ninety-two percent cleanly, '
        'Kowalski\'s Cure Notice dies and your unilateral recast hammer under our Standby Sovereignty Clause '
        'retires forever. Sign it, Martha."'
    )
    script94 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "Winter glare fills the mezzanine. Around the walnut table sit Martha Rosen, Naomi Delgado, Rafael, Claire, Simone, and Equity deputy Greg Okafor. Julian sets a single signed sheet directly atop Martha's discarded flash-code proof.",
        "",
        "JULIAN",
        "Delete that forty-percent blast permanently, Martha, and send Simone's agent a two-line retraction right now before Greg stamps this page. Here is our January Ninety-Two Percent Cure Compact: zero discount dumping, zero encroachment on Simone's Montreal shoot, full marquee billing on Naomi Delgado and Rafael for tomorrow's Cure Matinee, plus a twenty-minute open post-show talk on Daniel's text with Nadia Osei's Times column posted straight at the box office. If Week Seven closes below ninety-two-point-zero tomorrow at five-ten PM, I personally forfeit one hundred percent of my Broadway director royalties through March to cover your lender shortfall. If Naomi and Rafael clear ninety-two percent cleanly, Kowalski's Cure Notice dies and your unilateral recast hammer under our Standby Sovereignty Clause retires forever. Sign it, Martha.",
        "",
        "Martha stares hard at Julian's handwritten royalty assignment for two sharp beats, her stiff defensive posture breaking into a blunt, incredulous laugh.",
        "",
        "MARTHA",
        f"""You are actually putting your entire Q1 Broadway director stream in escrow to keep me from pushing a forty-percent button? Fine. I was out of line emailing Simone's agent at midnight, Simone, and I will retract it in two minutes. Kowalski told me one hour ago we need ninety-three-point-six across today and tomorrow to clear ninety-two-point-zero for the week. Give me that signed royalty backstop, Julian, and I retire my recast hammer forever the second we cross the line. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "cornered_lender_cure_crisis -> galvanized_accountable_grit", "knowledge_gained": "Accepted Julian's binding January Cure Compact staking his Q1 Broadway director royalties against Kowalski's Cure Notice"}, "Martha owned her overnight backchannel misstep and accepted Julian's binding January Cure Compact")}""",
        "",
        "Greg Okafor pulls his fountain pen neatly from his breast pocket, scanning Julian's clauses with dry union approval.",
        "",
        "GREG",
        f"""Exceptions logged clean in Equity ink: municipal MTA severe-weather shutdowns certified by Claire's prompt-book or documented medical vocal emergency suspend default penalties automatically. Zero actor contract rollbacks, zero off-book coercion, full billing for Naomi Delgado. Witnessed and stamped at twelve-thirty-six PM, Julian. {sc("N", "rule_or_effect", "trg_january_bridge_cure_compact", 75, {"name": "The January 92% Cure & Dual-Front Covenant", "activation_status": "active", "condition": "Locks St. Mark's 72-hour lender Cure Window (through Sunday Jan 10 closing curtain + Jan 11-13 Naomi Delgado Montreal-leave run) with zero secret discount dumping, zero encroachment on Simone's Montreal film leave, full marquee billing for Naomi Delgado and Rafael, and an open post-show craft Q&A. If Week Seven closes >=92.0% cleanly, lender David Kowalski's Cure Notice clears and Martha permanently retires her trg_standby_sovereignty_clause unilateral recast hammer; if Week Seven closes <92.0%, Julian personally forfeits 100% of his Broadway director royalties through March to cover the bridge shortfall and Martha assumes sole spring scheduling control.", "exceptions": ["Severe-weather municipal MTA transit shutdowns certified by Actors' Equity and Claire's stage-management log", "Documented medical vocal emergency"], "hard_invariants": ["Forbids transferring Broadway bridge-loan risk onto actors' union contracts, standby sovereignty, or Simone's Montreal freedom; binds Julian's own financial stake directly to ensemble solvency"], "intensity_driver": "kowalski_cure_deadline_93_6pct_weekend_target_with_personal_royalty_escrow", "cooldown_or_timer_hours": 72.0}, "Julian, Martha, Naomi, Rafael, Claire, Simone, and Greg Okafor ratified the binding January 92% Cure Compact staking Julian's Broadway royalties", trigger_id="trg_january_bridge_cure_compact", targets=["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"])}""",
        "",
        "Naomi Delgado signs cleanly beside Martha's name, lifting a sharp, quiet grin straight toward Rafael.",
        "",
        "NAOMI",
        "Ninety-three-point-six across Saturday and Sunday with Nadia's column taped to the lobby glass? Keep your royalties in your own bank account, Julian. Rafael and I are not letting Kowalski touch a dime.",
        "",
        "CLAIRE",
        "Martha's flash-code campaign deleted at twelve-thirty-eight PM. Half-hour call for Simone's Saturday matinee in fifty-two minutes, everybody. Let us go sell out Forty-Fourth Street the honest way.",
    ])

    beat94 = {
        "turn_metadata": {
            "beat_id": 94,
            "scene_title": "Royalties on the Walnut Table",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2027-01-09T17:30:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 | 12:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Saturday Jan 9 13:15:00Z kitchen to 17:30:00Z St. Mark mezzanine walnut table.",
            "why_cut_here": "Plants New Complex Trigger #2 (trg_january_bridge_cure_compact) with explicit conditions, exceptions, and hard invariants under Greg Okafor's Season 1 callback witness: kills Martha's 40% flash codes and Montreal interference cleanly while putting Julian's real Q1 royalties on the hook for tomorrow's 5:10 PM Cure showdown.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Martha to kill flash codes and retire her recast hammer permanently; Martha wants hard financial backstop against Kowalski's default; Naomi and Rafael want full marquee dignity to win tomorrow honestly.",
                    "what_if_they_fail": "Missing 93.6% across the weekend costs Julian his Q1 Broadway royalties and triggers lender default panic.",
                    "why_now": "12:30 PM Saturday—28 hours and 40 minutes before Kowalski's Sunday 5:10 PM Cure Notice expires.",
                },
                "value_charge_flip": "broadway_cure_battle: fractured_panic -> unified_high_stakes_wager",
                "active_opposition_and_clock": "Sunday Jan 10 5:10 PM Cure Notice (needs 93.6% weekend average to lift Week Seven above 92.0%).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: St. Mark needs 93.6% across freezing Saturday and Sunday shows to clear Kowalski's 92.0% weekly floor after StageWire's smear. SHOULD: Real ensemble solidarity puts personal skin in the game instead of cheapening the art.",
            "pressure_and_dilemma": "Everything rides cleanly on live audience response to Simone's final pre-Montreal Saturday shows and Naomi Delgado's marquee Sunday Cure Matinee.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Interlocks with newly planted trg_january_bridge_cure_compact: passing 92.0% Sunday permanently retires Martha's unilateral recast hammer.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Defends both the 92% winter floor and Simone's non-coerced Montreal leave cleanly in union ink.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Martha retracts her midnight email to Simone's agent openly in front of the company.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "London awaits Julian's Monday 10:30 AM return while Finch prepares his Sunday Times leak of Entry 02-B.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Daniel and Gareth finish clean Saturday cuts with Hannah and Callum in Sloane Square.",
                },
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": [
                        "Julian staked 100% of his Q1 Broadway director royalties to stop Martha's 40% flash codes and protect Simone's Montreal shoot",
                        "Martha agreed to permanently retire her standby recast hammer if Week Seven closes >=92.0% tomorrow",
                    ],
                    "falsely_believes": [
                        "His UK counterpart Gareth Price is having a calm, orderly January table week in London",
                    ],
                    "hides": [
                        "Warm, unsentimental admiration for how completely Julian outgrew Season One's cage",
                    ],
                    "must_not_know": [
                        "That Gareth Price's Beat 90 Entry 02-B open-minutes sheet has already been leaked out of Royal Court's board packet",
                    ],
                    "nested_tom": [
                        "Greg believes St. Mark's ensemble unity will easily push tomorrow's Sunday matinee past 93.6%",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Julian backed his opposition to flash codes with 100% of his Q1 Broadway royalties in Equity-witnessed ink",
                        "St. Mark needs 93.6% across Saturday and Sunday to close Week Seven at >=92.0% and kill Kowalski's Cure Notice",
                    ],
                    "falsely_believes": [
                        "Beating Kowalski's Cure Notice tomorrow means Arthur Lindholm is finally out of winter ammunition",
                    ],
                    "hides": [
                        "Deep unexpected relief—having Julian put real money beside her halved royalty finally stopped her feeling alone on the wire",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's real January kill-shot just landed on Royal Court's £380,000 spring guarantee fund in London",
                    ],
                    "nested_tom": [
                        "Martha believes Naomi Delgado and Rafael have genuine crowd magnetism now that Nadia's Times piece is taped to the lobby glass",
                    ],
                },
            },
            "cause_and_effect": "Naomi and Rafael exposed Martha's overnight flash codes at 8:15 AM -> Because of that, Julian brings Greg Okafor to St. Mark's walnut table and plants trg_january_bridge_cure_compact staking his own Q1 royalties against Kowalski's Cure Notice -> Irreversible consequence: St. Mark rallies completely behind Simone's Saturday shows and Naomi's Sunday Cure Matinee.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Refuses stubbornly until humiliated into submission.",
                    "original_chosen_reaction": "Laughs incredulously at Julian putting his own Q1 royalties in escrow, owns her midnight email to Simone bluntly in one sentence, and commits cleanly to retiring her recast hammer if they hit 93.6%.",
                    "new_light_reframe": "Honors Martha's seasoned Broadway pragmatism—she respects real financial skin over lectures.",
                    "voice_fingerprint_check": "Exact decimal producer math ('ninety-three-point-six across today and tomorrow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total grounded conviction watching real stakes replace cheap theater games.",
                    "whole_life_pressure": "28 hours until Kowalski's deadline and 32 hours until his overnight return flight to Heathrow.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's crisp union stamp drying beside his handwritten royalty pledge on the walnut table.",
                        "hearing": "Naomi Delgado laughing confidently as she signs beside Martha.",
                        "touch_and_kinesthetics": "Warm pen cap clicked back cleanly onto his fountain pen.",
                        "smell": "Mezzanine coffee and winter wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing at this exact walnut table with Greg Okafor on November 15 signing the Equal-Billing Covenant."],
                    "emotions": {
                        "surface_emotion": "steady_commanding_ease",
                        "hidden_underlying_emotion": "fierce_belonging_seeing_the_entire_company_locked_arm_in_arm",
                    },
                    "needs": ["Watch Simone's Saturday shows shine and stand hands-off at the rear rail for Naomi's Sunday Cure Matinee"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Heavy winter isolation lifting abruptly now that Julian put real financial skin beside hers.",
                    "whole_life_pressure": "Must email Kowalski by 1:15 PM confirming zero discount dumping and live weekend box-office pace.",
                    "sensory_perceptions": {
                        "sight": "Her discarded 'Winter Flash 40' proof buried under Julian's clean royalty pledge.",
                        "hearing": "Claire confirming the flash blast is deleted cleanly.",
                        "touch_and_kinesthetics": "Stiff paper edge signed cleanly with her fountain pen.",
                        "smell": "Fresh printer toner and strong roast.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Halving her own producing royalty back in November so Arthur Lindholm couldn't break St. Mark."],
                    "emotions": {
                        "surface_emotion": "brisk_combat_resolve",
                        "hidden_underlying_emotion": "unexpected_gratitude_not_holding_the_winter_wire_alone_anymore",
                    },
                    "needs": ["Retract the email to Simone's agent immediately and tape Nadia's Times column squarely onto the box-office glass"],
                    "intentions": "Send the retraction right now and run downstairs to greet early Saturday matinee buyers personally.",
                    "internal_monologue": "He actually put his own Q1 royalties into Equity escrow. Alright, Julian. Let us shove ninety-three-point-six straight down David Kowalski's throat.",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Dry veteran pride witnessing an authentic union-backed compact with zero coercion.",
                    "whole_life_pressure": "Still has to shovel the icy front steps back in Brooklyn before dark.",
                    "sensory_perceptions": {
                        "sight": "Six clean signatures arrayed down a single crisp page of walnut-table ink.",
                        "hearing": "Naomi telling Julian dryly to keep his royalties in his own bank account.",
                        "touch_and_kinesthetics": "Heavy Equity stamp settling snug back inside his leather coat pocket.",
                        "smell": "Stamp ink and lemon wood polish.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Locking File 44-B into Equity's vault back in Season One wondering if Julian's change would stick."],
                    "emotions": {
                        "surface_emotion": "dry_procedural_satisfaction",
                        "hidden_underlying_emotion": "genuine_warmth_seeing_broadway_done_right_in_broad_daylight",
                    },
                    "needs": ["File the Cure Compact copy Monday morning and watch Sunday's final count"],
                    "intentions": "Shake Martha's and Julian's hands briskly and head back to Brooklyn before sleet freezes.",
                    "internal_monologue": "A director risking his own checkbook so a standby keeps her marquee and a lead keeps her film flight. That is worth a Saturday subway ride in January.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden cold alarm reading a terse Saturday afternoon email from Royal Court's board chair demanding an emergency Tuesday finance session.",
                    "whole_life_pressure": "Her board chair refused to answer her follow-up phone call twice this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Two chilly lines from her board chair mentioning 'urgent £380,000 spring guarantee reassignment and compliance review' glowing on her London phone.",
                        "hearing": "Chelsea winter rain tapping against her study window.",
                        "touch_and_kinesthetics": "Cold brass pen barrel resting motionless on her desk.",
                        "smell": "Damp winter wool and Earl Grey.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Alistair Finch's velvet smile in November when he told her charity boards always blink before money."],
                    "emotions": {
                        "surface_emotion": "razor_alert_stillness",
                        "hidden_underlying_emotion": "cold_dread_suspecting_arthur_lindholm_just_went_around_her_chair_to_the_money",
                    },
                    "needs": ["Find out what happened to Royal Court's £380K spring guarantee fund before Julian lands back Monday morning"],
                    "intentions": "Call her finance director at home immediately to audit who just bought out their private spring guarantee pool.",
                    "internal_monologue": "Reassignment of our three-hundred-eighty-thousand-pound spring guarantee AND a compliance review on the exact weekend Julian flew to New York? Something very dirty just happened behind my back.",
                    "offscreen_activity": "Receives an ominous Saturday evening board-chair email citing 'urgent £380,000 spring guarantee reassignment and compliance review' and urgently calls Royal Court's finance director to uncover who moved behind her back.",
                },
            ],
        },
        "screenplay_beat": {"script": script94},
        "player_handoff": {
            "active_dilemma": "Julian staked his Q1 Broadway royalties in Equity ink under trg_january_bridge_cure_compact; tomorrow afternoon Simone flies to Montreal while Naomi Delgado and Rafael carry the live Cure Matinee against Kowalski's 5:10 PM deadline.",
            "prompt": "Jump ahead twenty-eight hours and forty minutes to Sunday afternoon, Jan 10, at 5:10 PM EST at St. Mark's rear auditorium and box-office terminal as Naomi Delgado's Cure Matinee hits Cue Forty-Two and David Kowalski's Cure clock expires.",
        },
    }

    # =========================================================================
    # BEAT 95: Sun Jan 10, 2027 - 22:10:00Z (Sun Jan 10, 5:10 PM EST, +1d 4h 40m)
    # NYC — St. Mark Rear Auditorium & Lobby Box-Office Terminal!
    # CURE DEADLINE SHOWDOWN!
    # Simone is already in Montreal (warm text from Gate C4/Montréal arrival);
    # Naomi Delgado and Rafael bring a roaring Sunday matinee house to its feet
    # on Cue Forty-Two with zero discount codes! At 5:10 PM sharp, Martha reads
    # David Kowalski's final audited Week Seven count aloud: 92.8%!
    # Cure Notice DEFEATED! Martha retires her recast hammer permanently under
    # trg_january_bridge_cure_compact, and Julian heads straight to JFK for his
    # overnight Heathrow return believing both cities are finally secure...
    # =========================================================================
    p95 = (
        "I jump ahead twenty-eight hours and forty minutes past two roaring Saturday performances and Simone's "
        "clean nine-fifteen AM departure for Montreal to Sunday afternoon, January 10, at 5:10 PM EST inside St. "
        "Mark's brass-railed lobby outside the glass box-office terminal right as thunderous curtain applause "
        "fades from Naomi Delgado and Rafael's sold-out Cure Matinee and David Kowalski's five-ten PM lender "
        "clock hits zero. Watching Martha refresh the audited Week Seven ledger beside Claire, Rafael, and Naomi "
        "with my wool carry-on already resting beside my boots for tonight's Heathrow red-eye, I read Simone's "
        "warm arrival text from snow-dusted Montreal aloud once cleanly as ninety-two-point-eight percent locks "
        "green on Martha's monitor: "
        '"Ninety-two-point-eight percent audited clean with zero flash codes, zero touched contracts, and Simone '
        'already landed safely in Montreal texting that she knew Naomi and Rafael would blow the roof off Sunday '
        'matinee. David Kowalski\'s Cure Notice is dead, Martha, your recast hammer under our Standby Sovereignty '
        'Clause is officially retired, and my Q1 royalties stay right where they belong. Naomi, Rafael, Claire, '
        'hold Forty-Fourth Street through Montreal snow; my cab to JFK leaves in ten minutes so I hit Sloane '
        'Square Monday at ten-thirty sharp without breaking a single promise to either city."'
    )
    script95 = "\n".join([
        "INT. ST. MARK REPERTORY - LOBBY & BOX OFFICE - LATE AFTERNOON",
        "",
        "5:10 PM. Patrons stream out into crisp twilight buzzing over Naomi Delgado's framed New York Times review taped beside the glass. Behind the brass box-office grille, Martha Rosen refreshes David Kowalski's live lender terminal as a crisp green 92.8% locks across the screen.",
        "",
        "MARTHA",
        f"""Ninety-six-point-two today on Naomi's marquee matinee! Ninety-two-point-eight percent audited Week Seven close, eight-tenths clear of default with zero discount codes! Kowalski's compliance receipt just flipped green at five-ten sharp! {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "week_7_closed_92_8pct_cure_notice_defeated_cleanly_zero_discounts", "alert_level": "cure_notice_cleared_q1_default_watch_waived"}, "Naomi Delgado and Rafael's 96.2% Sunday matinee lifted Week Seven to 92.8%, defeating lender David Kowalski's Cure Notice cleanly without discount codes")}""",
        f"""And a deal is a deal in front of witnesses: my unilateral standby recast hammer is officially dead and buried, Naomi. This porch belongs to you and Rafael through Simone's Montreal run and beyond. {sc("N", "rule_or_effect", "trg_january_bridge_cure_compact", 75, {"activation_status": "firing", "intensity_level": "cure_notice_defeated_at_92_8pct_recast_hammer_retired_permanently"}, "Week Seven closed at 92.8% cleanly, defeating Kowalski's Cure Notice, protecting Julian's Q1 royalties, and permanently retiring Martha's recast hammer", trigger_id="trg_january_bridge_cure_compact", targets=["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"])}""",
        "",
        "Rafael still wears his stage shirt under an open wool coat, grinning wide as he claps Naomi's shoulder beside Claire's glowing clipboard.",
        "",
        "RAFAEL",
        "Tell Arthur Lindholm in Zurich that ninety-six-point-two in January slush sends its warm regards. You should have heard that balcony on Cue Forty-Two, Martha: dead silent for four full seconds until Naomi stepped off the doorframe. Oh, and Naomi, four dozen people are already lining up down the aisle for our post-show text Q&A.",
        "",
        "NAOMI",
        f"""Not one apology slip, not one bargain code, and zero refunds. Ten years of Chicago storefronts taught me audiences can smell honest heat through six inches of snow. Go catch your Heathrow red-eye cleanly, Julian; Forty-Fourth Street is locked solid while Simone shoots in Quebec. {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "fierce_protective_clarity -> radiant_unshakeable_command", "social_relational": "permanently_retired_martha_recast_hammer_via_96_2pct_cure_matinee_triumph"}, "Naomi Delgado carried Sunday's Cure Matinee at 96.2%, permanently securing her Broadway sovereignty")}""",
        "",
        "Julian lifts his lit phone briefly beside his packed wool carry-on, reading Simone's clean Montreal arrival note aloud with quiet steadiness.",
        "",
        "JULIAN",
        "Ninety-two-point-eight percent audited clean with zero flash codes, zero touched contracts, and Simone already landed safely in Montreal texting that she knew Naomi and Rafael would blow the roof off Sunday matinee. David Kowalski's Cure Notice is dead, Martha, your recast hammer under our Standby Sovereignty Clause is officially retired, and my Q1 royalties stay right where they belong. Naomi, Rafael, Claire, hold Forty-Fourth Street through Montreal snow; my cab to JFK leaves in ten minutes so I hit Sloane Square Monday at ten-thirty sharp without breaking a single promise to either city.",
        "",
        "CLAIRE",
        "Cab is idling at the marquee awning, Julian, and Equity deputy Greg Okafor just texted congratulations from Brooklyn. Fly safe, tell Daniel his Broadway house just held ninety-two-point-eight without blinking, and watch your back in London.",
    ])

    beat95 = {
        "turn_metadata": {
            "beat_id": 95,
            "scene_title": "Ninety-Two Point Eight at Five-Ten",
            "location_id": "st_mark_lobby",
            "in_world_timestamp": "2027-01-10T22:10:00Z",
            "in_world_day_label": "Sunday, Jan 10, 2027 | 5:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 40 minutes",
            "calendar_check": "Advances monotonically +1d 4h 40m from Saturday Jan 9 17:30:00Z mezzanine to Sunday Jan 10 22:10:00Z (5:10 PM EST) lobby box-office deadline.",
            "why_cut_here": "Delivers a genuinely earned, cathartic Broadway triumph—Naomi Delgado and Rafael hit 96.2% Sunday to lift Week Seven to 92.8%, defeating Kowalski's Cure Notice without discount codes or touching Simone's Montreal flight and permanently retiring Martha's recast hammer—building maximum false-security height right before Beat 96's devastating London Midpoint Reversal!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire St. Mark company wants to cross 92.0% cleanly before Kowalski's 5:10 PM default clock expires without surrendering integrity or Simone's Montreal leave.",
                    "what_if_they_fail": "Default watch triggers and Julian forfeits Q1 Broadway royalties.",
                    "why_now": "5:10 PM Sunday—exact moment Kowalski's Cure Notice closes.",
                },
                "value_charge_flip": "broadway_survival: lender_cure_crisis -> earned_sovereign_victory",
                "active_opposition_and_clock": "Kowalski's 5:10 PM Cure deadline (defeated!) + JFK red-eye to make Monday 10:30 AM Sloane Square call.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: St. Mark stood united without panic shortcuts and conquered January's hardest financial test honestly. SHOULD: Earned domestic triumph still cannot guard against a covert ambush already sprung across an ocean.",
            "pressure_and_dilemma": "Julian boards his Heathrow red-eye feeling the dual front finally held—completely blind to what Arthur Lindholm and a Royal Court board mole executed during his 36-hour absence.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Resolves Cure deadline triumphantly at 92.8%; permanently retires Martha's recast hammer while remaining active across Naomi's Jan 11-13 Montreal-leave run.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Vindicated completely: Naomi Delgado's 96.2% marquee matinee removes Martha's unilateral recast hammer permanently.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Broadway half now holds rock-solid while the London half is about to detonate on Tuesday afternoon.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone lands safely in Montreal with zero interference and cheers Naomi and Julian cleanly via text.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Unknown to New York, Gareth's Entry 02-B sheet is already sitting on a London Sunday Times editor's desk.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Julian catches the Sunday night red-eye to hit Monday 10:30 AM sharp without missing an hour.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Naomi Delgado's Sunday matinee hit 96.2%, closing Week Seven at 92.8% cleanly with zero discount codes",
                        "David Kowalski's Cure Notice cleared green at 5:10 PM and her standby recast hammer is permanently retired",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm's winter squeeze just broke permanently across both cities",
                    ],
                    "hides": [
                        "Pure, dizzy exhilaration realizing her halved-royalty gamble just survived January's ugliest week intact",
                    ],
                    "must_not_know": [
                        "That Lindholm's Zurich syndicate just bought Royal Court's £380,000 spring guarantee fund in London",
                    ],
                    "nested_tom": [
                        "Martha believes Julian is flying back to London tonight with unstoppable momentum",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "She carried Sunday's marquee Cure Matinee at 96.2% and permanently retired Martha's recast hammer",
                        "Simone texted from Montreal celebrating her and Rafael cleanly",
                    ],
                    "falsely_believes": [
                        "Her biggest remaining winter challenge is simply holding Monday through Wednesday cleanly while Simone shoots snow tests",
                    ],
                    "hides": [
                        "Quiet awe standing in a Broadway lobby where patrons are lining up down the aisle to hear her talk about craft",
                    ],
                    "must_not_know": [
                        "That Julian is about to walk into a 72-hour firing ultimatum in Sloane Square Tuesday afternoon",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian's Q1 royalty pledge permanently bonded St. Mark into an unbreakable company",
                    ],
                },
            },
            "cause_and_effect": "Julian, Martha, Naomi, Rafael, Simone, and Greg Okafor locked trg_january_bridge_cure_compact in Beat 94 -> Because of that, Naomi Delgado and Rafael draw 96.2% Sunday without discount codes, closing Week Seven at 92.8% and defeating Kowalski's Cure Notice -> Irreversible consequence: Broadway is locked safe through Montreal, sending Julian back across the Atlantic straight into Beat 96's blindside London ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Weeps gratefully and hugs Julian.",
                    "original_chosen_reaction": "Reads the exact 96.2% / 92.8% decimals aloud like a prizefighter, retires her recast hammer bluntly on the spot, and lets Naomi and Rafael take the lobby Q&A.",
                    "new_light_reframe": "Keeps Martha unsentimental, sharp, and wholly earned.",
                    "voice_fingerprint_check": "Crisp Broadway box-office triumph ('Ninety-six-point-two today on Naomi's marquee matinee!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, pure creative and human joy watching his ensemble win honestly without a single trick or shortcut.",
                    "whole_life_pressure": "Yellow cab idling outside in slush; overnight Heathrow flight lands 7:15 AM GMT just in time for 10:30 AM Sloane Square call.",
                    "sensory_perceptions": {
                        "sight": "Crisp green 92.8% glowing on the box-office monitor beside Naomi's radiant grin.",
                        "hearing": "Patrons chatting briskly down the orchestra aisle lining up for Naomi and Rafael's Q&A.",
                        "touch_and_kinesthetics": "Heavy wool carry-on handle solid in his hand; Simone's warm text lighting his palm.",
                        "smell": "Cold Forty-Fourth Street winter air rushing through swinging lobby doors.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing at Beat 65's mezzanine table watching sleet threaten to break St. Mark's winter bridge."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_pride",
                        "hidden_underlying_emotion": "quiet_certainty_that_earned_craft_just_beat_fear_on_broadway",
                    },
                    "needs": ["Catch the Heathrow red-eye and return to Sloane Square Monday at 10:30 AM sharp"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled artistic pride—knowing she earned Broadway sovereignty on pure skill and integrity.",
                    "whole_life_pressure": "Post-show Q&A starts in four minutes; Monday night show tomorrow without Simone in town.",
                    "sensory_perceptions": {
                        "sight": "Her own New York Times feature framed squarely on the lobby glass behind Martha's smiling face.",
                        "hearing": "Rafael joking cleanly beside Claire's clipboard.",
                        "touch_and_kinesthetics": "Warm wool cuff pulled down over her wrist after an exhausting Act Two.",
                        "smell": "Cold twilight air and lobby coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Standing on Beat 1's worn white spike tape a month ago refusing to imitate Simone's cadence."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_triumph",
                        "hidden_underlying_emotion": "deep_belonging_realizing_st_mark_is_now_her_true_home_stage",
                    },
                    "needs": ["Lead a sharp, honest post-show Q&A with Rafael and carry Monday through Wednesday cleanly"],
                    "intentions": "Walk back down the center aisle beside Rafael to talk craft with four dozen winter patrons.",
                    "internal_monologue": "Ninety-six-point-two on my name, zero discount codes, and Martha buried the recast hammer in front of everybody. Let us go talk about Daniel's play.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Enormous adrenal release after six weeks on a knife-edge 92% winter wire.",
                    "whole_life_pressure": "Needs to forward Kowalski's green compliance stamp to her accountant before dinner.",
                    "sensory_perceptions": {
                        "sight": "Green 92.8% blinking calm on her terminal screen.",
                        "hearing": "Forty-Fourth Street twilight traffic humming beyond the glass.",
                        "touch_and_kinesthetics": "Warm brass box-office counter cool under her resting palms.",
                        "smell": "Old Broadway carpet and crisp snow air.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Losing her winter show in 2016—and finally breaking that ghost tonight."],
                    "emotions": {
                        "surface_emotion": "fierce_exhilarated_relief",
                        "hidden_underlying_emotion": "profound_respect_for_julian_naomi_and_rafael_proving_integrity_sells_tickets",
                    },
                    "needs": ["Celebrate cleanly tonight and keep January humming while Julian finishes London"],
                    "intentions": "Watch Julian catch his cab and sit in Row Four for Naomi and Rafael's post-show Q&A.",
                    "internal_monologue": "Ninety-two-point-eight with zero discounts. Enjoy your Sunday dinner in Zurich, Arthur Lindholm.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial, wholly unruffled strategic patience sipping mineral water in his Zurich study after reading St. Mark's 92.8% close.",
                    "whole_life_pressure": "Signed the final £380,000 Zurich arts-trust acquisition of Royal Court's spring co-production guarantee fund yesterday morning.",
                    "sensory_perceptions": {
                        "sight": "Both St. Mark's 92.8% Broadway tally AND Alistair Finch's forwarded photocopy of Gareth Price's Entry 02-B open-minutes sheet resting side by side on his Zurich desk.",
                        "hearing": "Quiet snow settling over Lake Zurich outside double-glazed panes.",
                        "touch_and_kinesthetics": "Heavy silver pen resting neat beside the Royal Court guarantee assignment.",
                        "smell": "Clean Swiss winter air and fine paper.",
                        "taste": "Cold mineral water.",
                    },
                    "triggered_memories": ["Telling Martha Rosen calmly on November 18 that winter is very long."],
                    "emotions": {
                        "surface_emotion": "glacial_unhurried_precision",
                        "hidden_underlying_emotion": "cold_satisfaction_turning_julian_own_open_minutes_against_him_while_owning_royal_court_guarantee",
                    },
                    "needs": ["Trigger Royal Court's 72-hour board ultimatum Tuesday afternoon via Finch and their trustee contact"],
                    "intentions": "Confirm wire clearance to London Monday morning so Royal Court's board chair serves Tessa Byrne her 72-hour removal ultimatum Tuesday afternoon.",
                    "internal_monologue": "Bravo, Martha, ninety-two-point-eight on Broadway. Now let us see how Julian Kaczmarek enjoys learning that Clause Fourteen was merely theater while my Zurich trust bought Royal Court's spring guarantee and his own signed Entry Zero-Two-B hits the London press.",
                    "offscreen_activity": "Finalizes his Zurich arts-trust buyout of Royal Court's £380,000 spring co-production guarantee fund and clears Alistair Finch to trigger Royal Court's Tuesday 72-hour ultimatum using the leaked photocopy of Entry 02-B.",
                },
            ],
        },
        "screenplay_beat": {"script": script95},
        "player_handoff": {
            "active_dilemma": "St. Mark defeated Kowalski's Cure Notice at 92.8% cleanly, Simone landed safely in Montreal, and Julian catches the Sunday night red-eye back to London—unaware a devastating board ambush awaits in Sloane Square.",
            "prompt": "Jump ahead forty-two hours and thirty minutes across the Atlantic to Tuesday afternoon, Jan 12, at 4:40 PM GMT on Royal Court's downstairs stage for the costly Season 2 Midpoint Reversal.",
        },
    }

    # =========================================================================
    # BEAT 96: Tue Jan 12, 2027 - 16:40:00Z (Tue Jan 12, 4:40 PM GMT, +1d 18h 30m)
    # London — Royal Court Downstairs Stage.
    # SEASON 2 MIDPOINT REVERSAL & HIGH-STAKES CLIFFHANGER (CHUNK 08 CLOSER)!
    # Back in Sloane Square riding real creative fire with Daniel, Hannah Doyle,
    # Callum Reid, and Gareth Price after hitting Monday 10:30 AM sharp, Tessa
    # Byrne walks onto the boards grim-faced with TWO devastating blows sprung
    # during Julian's 36-hour NYC turnaround:
    #   1) Clause 14 was a feint: Arthur Lindholm's Zurich arts-trust syndicate
    #      quietly bought out Royal Court's £380,000 spring co-production guarantee!
    #   2) A hostile mole on Royal Court's OWN board photocopied Gareth Price's
    #      verbatim Beat 90 Entry 02-B open-minutes sheet and handed it straight
    #      to Alistair Finch & London press ("Same Director, Same Cage")!
    # Tessa's board chair just issued a 72-HOUR ULTIMATUM: remove Julian from
    # Winter Quarters and install a "safe" British house director to keep the
    # £380,000 spring slot, OR lose the premiere entirely to The Harbour Lease!
    # Hannah Doyle steps squarely between Julian and Tessa holding the leaked
    # Entry 02-B sheet: zero lawyers, zero spin — unmask Sloane Square's board
    # mole and break Lindholm's £380K choke-hold in 72 hours, OR Julian steps
    # off Daniel's play voluntarily so Winter Quarters lives without him!
    # =========================================================================
    p96 = (
        "I jump ahead forty-two hours and thirty minutes past hitting Monday's ten-thirty AM Sloane Square call "
        "sharp off the Heathrow red-eye to Tuesday afternoon, January 12, at 4:40 PM GMT on Royal Court's warm "
        "downstairs rehearsal floor right as Hannah Doyle and Callum Reid finish a blistering Act One run-through "
        "beside Daniel and Equity UK deputy Gareth Price. When Tessa Byrne walks swiftly down the dark center "
        "aisle grim-faced carrying two heavy envelopes and breaks the room dead cold by revealing that Clause "
        "Fourteen was a smokescreen while Arthur Lindholm's Zurich trust quietly bought out Royal Court's "
        "three-hundred-eighty-thousand-pound spring guarantee AND a mole inside Royal Court's own board leaked "
        "Gareth's confidential Entry Zero-Two-B open-minutes sheet straight to Alistair Finch and the London "
        "press, triggering a seventy-two-hour board ultimatum to fire me from Winter Quarters or lose the spring "
        "slot to The Harbour Lease, I do not reach for lawyers or panic, step calmly onto the boards facing Tessa, "
        "Gareth, Daniel, Callum, and Hannah, and ask the only two questions that matter: "
        '"Lay both pages flat under the lamp, Tessa. Gareth logged Entry Zero-Two-B strictly inside Royal Court\'s '
        'six PM trustee portal last Tuesday, so somebody on your own board handed Alistair Finch our internal '
        'union minutes while I was saving Broadway. Arthur Lindholm bought three hundred eighty thousand pounds '
        'of your spring guarantee to kill Daniel\'s play for The Harbour Lease. Tell me straight, Hannah, Daniel, '
        'Tessa: we have seventy-two hours before Friday at five. Do we unmask that board mole in broad daylight, '
        'or do you want me off Winter Quarters right now so this play lives without my name on it?"'
    )
    script96 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - LATE AFTERNOON",
        "",
        "Tessa Byrne climbs the wooden stage steps pale and taut, laying two sheets onto the taped probate table beneath the work lamp: a Zurich arts-trust guarantee notice and a Sunday Times press proof printing Gareth Price's Entry 02-B under 'Same Director, Same Cage.'",
        "",
        "TESSA",
        f"""Clause Fourteen was theatre, Julian. While you flew to New York Friday to save Broadway, Arthur Lindholm's Zurich syndicate quietly bought our private three-hundred-eighty-thousand-pound spring guarantee fund outright. An hour ago a Sunday Times editor rang quoting Gareth's Entry Zero-Two-B verbatim, leaked straight out of our board portal to Alistair Finch. {sc("W", "group_or_faction", "grp_production_equity", 100, {"external_stance": "lindholm_zurich_trust_acquired_royal_court_380k_guarantee_and_leaked_entry_02b_72h_ultimatum", "alert_level": "season_2_midpoint_72h_board_ultimatum_fire_julian_or_lose_spring_slot"}, "Lindholm's Zurich syndicate acquired Royal Court's £380K spring guarantee while a board mole leaked Entry 02-B to Finch and London press, triggering a 72-hour ultimatum")}""",
        f"""My board chair just gave me seventy-two hours until Friday at five PM: fire you from Winter Quarters and install a safe house director to keep the guarantee intact, or lose our spring downstairs slot straight to Finch at the Duke of York's. {sc("M", "person_or_agent", "npc_tessa", 75, {"emotional": "taut_transatlantic_vigilance -> devastated_embattled_crisis", "knowledge_gained": "Learned Lindholm's Zurich trust bought Royal Court's £380K spring guarantee and a board mole leaked Entry 02-B to Finch, triggering a 72-hour ultimatum to fire Julian"}, "Tessa Byrne was blind-sided by a covert £380K guarantee buyout and internal board leak giving her 72 hours to fire Julian or lose Spring 2027")}""",
        "",
        "Gareth Price lifts the leaked press proof sharply, his weathered face hardening into cold union fury beside Daniel and Callum.",
        "",
        "GARETH",
        f"""That photocopy carries the exact trustee-portal watermark from last Tuesday at six PM! Some coward on Royal Court's own board weaponized an honest Equity UK minutes log to smear an actor-ratified room! {sc("M", "person_or_agent", "npc_gareth", 75, {"emotional": "crisp_unsentimental_union_authority -> cold_protective_fury", "knowledge_gained": "Identified the Royal Court trustee-portal watermark proving an internal board mole leaked Entry 02-B to Alistair Finch"}, "Gareth Price spotted the trustee-portal watermark proving a Royal Court board insider leaked Entry 02-B")}""",
        "",
        "JULIAN",
        "Lay both pages flat under the lamp, Tessa. Gareth logged Entry Zero-Two-B strictly inside Royal Court's six PM trustee portal last Tuesday, so somebody on your own board handed Alistair Finch our internal union minutes while I was saving Broadway. Arthur Lindholm bought three hundred eighty thousand pounds of your spring guarantee to kill Daniel's play for The Harbour Lease. Tell me straight, Hannah, Daniel, Tessa: we have seventy-two hours before Friday at five. Do we unmask that board mole in broad daylight, or do you want me off Winter Quarters right now so this play lives without my name on it?",
        "",
        "Daniel steps flat beside the table, resting one steady hand on Callum's shoulder without blinking.",
        "",
        "DANIEL",
        "If Royal Court fires my director over a stolen union page while Lindholm holds the checkbook, I pull my Dramatists Guild rights to Winter Quarters at five-oh-one PM Friday.",
        "",
        "Hannah Doyle steps squarely between Julian and Tessa under the work lamp, gripping the leaked Entry 02-B sheet with fierce clarity.",
        "",
        "HANNAH",
        f"""Read my terms carefully, because seventy-two hours starts right now. Someone on Sloane Square's board sold our rehearsal room to Alistair Finch and Arthur Lindholm. If you fight this with press spin or lawyer tricks, Julian, I walk. You have seventy-two hours with Gareth and me to pull that trustee's name into daylight and break Lindholm's choke-hold clean, or you step off this stage Friday at five yourself so Daniel's play lives without your pride. Your move, Julian. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 100, {"activation_status": "firing", "intensity_level": "midpoint_reversal_entry_02b_board_mole_leak_72h_firing_ultimatum"}, "Weaponization of Entry 02-B via a board mole collided trg_royal_court_open_minutes with Lindholm's £380K buyout into an irreversible 72-hour Season 2 Midpoint Reversal", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
    ])

    beat96 = {
        "turn_metadata": {
            "beat_id": 96,
            "scene_title": "The Watermark & Seventy-Two Hours",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-01-12T16:40:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 4:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 18 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 18h 30m from Sunday Jan 10 22:10:00Z NYC lobby across Heathrow red-eye and Monday rehearsal to Tuesday Jan 12 16:40:00Z London downstairs stage; Season 2 Act II closes cleanly at Beat 96.",
            "why_cut_here": "Delivers a devastating, costly, completely grounded Season 2 Midpoint Reversal locking irreversible stakes for Chunk 09 (Beats 97-112): Clause 14 is exposed as a brilliant distraction while Arthur Lindholm's Zurich trust bought Royal Court's £380,000 spring guarantee AND a mole on Royal Court's own board leaked Gareth Price's watermarked Beat 90 Entry 02-B open-minutes sheet straight to Finch and London press—colliding every active trigger into a live 72-hour ultimatum where Julian must unmask the board mole cleanly without Svengali tactics OR step off Winter Quarters himself!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Royal Court's compromised board wants Julian fired within 72 hours to keep Lindholm's £380K guarantee; Lindholm and Finch want Winter Quarters dead or neutered; Hannah and Gareth want the board mole unmasked cleanly without lawyers or press spin.",
                    "what_if_they_fail": "Julian is removed from Winter Quarters Friday at 5 PM, Daniel pulls his Guild rights killing the Royal Court premiere, and Alistair Finch captures Spring 2027 London unopposed.",
                    "why_now": "4:40 PM Tuesday GMT—exact moment Tessa's chair triggers the 72-hour Friday 5 PM firing ultimatum while Simone is snowbound in Montreal and Martha is holding Broadway solo.",
                },
                "value_charge_flip": "season_2_midpoint: dual_city_victory -> devastating_board_betrayal_and_72h_survival_ultimatum",
                "active_opposition_and_clock": "72-hour Friday 5:00 PM board ultimatum + Lindholm's £380,000 Zurich guarantee choke-hold + London Sunday Times press proof + unseen Royal Court board mole + Simone in Montreal.",
                "someone_behaves_badly": "An unseen Royal Court board trustee betrayed confidential Equity UK open minutes (Entry 02-B) directly to Alistair Finch and the London Sunday Times to force Julian's ouster.",
            },
            "core_problem": "IS: Julian's own highest act of transparent accountability (signing Beat 90's Entry 02-B in good faith) was just stolen from an encrypted board portal and weaponized alongside a £380,000 Zurich buyout to destroy him. SHOULD: True reform must survive even when transparency itself is turned into a weapon—without reverting to Svengali manipulation or sacrificing Daniel's play to director ego.",
            "pressure_and_dilemma": "Julian cannot use dirty spin or backroom blackmail without triggering Hannah's immediate walkout under trg_winter_quarters_no_ghosts_protocol; yet failing to unmask the board mole and replace/break Lindholm's £380,000 choke-hold inside 72 hours costs him London, Daniel's premiere, or his own chair.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Catastrophic Midpoint inversion: Gareth's watermarked Entry 02-B open-minutes sheet was leaked out of the 6 PM board portal directly to Finch and the London Sunday Times.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah enforces her hard line live: if Julian fights back with press spin or lawyer tricks, she walks; he has 72 hours to unmask the mole cleanly with her and Gareth or step off Winter Quarters.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Arthur Lindholm's Zurich trust directly hijacked Royal Court's £380,000 spring guarantee fund to crush the London half of the compact.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Holds Broadway cleanly while Naomi Delgado leads St. Mark's Jan 11-13 run solo during Simone's Montreal snow test—leaving Martha unable to spare capital for London.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Broadway stays safe under Naomi and Rafael while London burns.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is on snowy Montreal exterior camera tests (five time zones away) and must be told straight without hiding behind hero silence.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Arthur Lindholm's Zurich arts syndicate quietly acquired Royal Court's £380,000 spring co-production guarantee fund",
                        "A watermarked photocopy of Gareth Price's Beat 90 Entry 02-B leaked out of Royal Court's 6 PM trustee portal to Alistair Finch and the London Sunday Times",
                        "Her board chair gave her 72 hours (until Friday Jan 15 at 5 PM) to remove Julian or lose Spring 2027",
                        "Daniel swore to pull Dramatists Guild rights at 5:01 PM if Julian is fired over a stolen union log",
                    ],
                    "falsely_believes": [
                        "Only one single junior trustee could have downloaded the 6 PM board packet improperly",
                    ],
                    "hides": [
                        "Cold fury realizing her own board chair's Brooks's Club circle may be deeper inside Finch's pocket than she ever suspected",
                    ],
                    "must_not_know": [
                        "The exact identity of the board mole until Chunk 09's 72-hour portal audit and Brooks's Club trail unfold",
                    ],
                    "nested_tom": [
                        "Tessa believes Gareth Price's discovery of the trustee-portal watermark gives them one real forensic spear to fight back in Chunk 09",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Someone on Royal Court's own board leaked Gareth's internal Entry 02-B log to smear Julian and break Winter Quarters",
                        "Lindholm's Zurich trust bought Royal Court's £380,000 spring guarantee fund",
                        "She placed a stark 72-hour ultimatum squarely on Julian: unmask the mole cleanly alongside her and Gareth without spin, or step off Friday at 5 PM",
                    ],
                    "falsely_believes": [
                        "Exposing the board mole will automatically force Royal Court's chair to reject Lindholm's £380,000 leverage",
                    ],
                    "hides": [
                        "Fierce unexpected protective anger—nobody steals her own union floor veto and twists it into Alistair Finch's tabloid club",
                    ],
                    "must_not_know": [
                        "How Nadia Osei in New York and Robert Gallagher in London might respond once Gareth's Equity UK watermark trail surfaces in Chunk 09",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian asking openly whether to step off Daniel's play proved he finally values the work above his own ego",
                    ],
                },
                "npc_gareth": {
                    "knows": [
                        "The leaked press proof carries the exact encrypted 6 PM trustee-portal watermark from Tuesday Jan 5",
                        "Equity UK's open-minutes process was actively sabotaged from inside Royal Court's boardroom",
                    ],
                    "falsely_believes": [
                        "Royal Court's IT portal logs will immediately hand over the leaker's name without board resistance",
                    ],
                    "hides": [
                        "Blazing trade-union indignation—sabotaging an Equity UK minutes log crosses an unforgivable institutional line",
                    ],
                    "must_not_know": [
                        "Whether Alistair Finch also leaked copies to West End insurers before Friday",
                    ],
                    "nested_tom": [
                        "Gareth believes Equity UK and Actors' Equity US (Greg Okafor) will back Sloane Square hard once the trustee watermark is documented",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Lindholm bought Royal Court's £380K spring guarantee and someone on the board leaked Entry 02-B",
                        "He committed publicly to pulling his Dramatists Guild rights to Winter Quarters at 5:01 PM Friday if Julian is fired under coercion",
                    ],
                    "falsely_believes": [
                        "Pulling Guild rights gives them enough leverage alone to freeze Finch's move",
                    ],
                    "hides": [
                        "Cold quiet fear realizing his best new play in five years is seventy-two hours from going dark",
                    ],
                    "must_not_know": [
                        "What alternative UK or transatlantic financing bridge could replace £380,000 in 72 hours",
                    ],
                    "nested_tom": [
                        "Daniel believes Hannah Doyle just stepped fully onto their side of the trench even while holding Julian to the hardest standard imaginable",
                    ],
                },
            },
            "cause_and_effect": "Julian signed Beat 90's honest Entry 02-B into Royal Court's 6 PM trustee portal and flew 36 hours to save St. Mark's 92.8% Cure Notice -> Because of that, Arthur Lindholm's Zurich trust buys out Royal Court's £380,000 spring guarantee while a board mole leaks watermarked Entry 02-B straight to Alistair Finch and the London Sunday Times -> Irreversible consequence: Season 2 hits its devastating Midpoint Reversal with a 72-hour Friday 5 PM ultimatum launching Chunk 09 (Beats 97-112).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Turns instantly against Julian believing the Sunday Times smear, OR softens into unconditional blind defense.",
                    "original_chosen_reaction": "Sees straight through the board mole's theft of her own union veto, joins Gareth and Julian in a 72-hour hunt to expose the trustee cleanly—while still forbidding spin and requiring Julian to step off Friday if they fail so Daniel's play lives.",
                    "new_light_reframe": "Locks the sharpest, highest-cost prestige-TV Midpoint Reversal possible: alliance forged without erasing accountability.",
                    "voice_fingerprint_check": "Unsentimental, razor-edged London theatrical steel ('Your move, Julian').",
                },
                {
                    "character_id": "npc_gareth",
                    "obvious_cliche_reaction": "Panics about bad press for Equity UK.",
                    "original_chosen_reaction": "Spots the exact 6 PM trustee-portal watermark immediately and burns with quiet, forensic trade-union fury.",
                    "new_light_reframe": "Hands Chunk 09 a concrete, grounded investigative spearhead rather than vague melodrama.",
                    "voice_fingerprint_check": "Crisp UK union deputy grit ('That photocopy carries the exact trustee-portal watermark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold clarity cutting straight past shock—recognizing that Arthur Lindholm just turned his own proudest act of honesty into a gallows.",
                    "whole_life_pressure": "72 hours on the clock; Simone is five hours behind on exterior snow tests in Montreal; Martha just survived her own Cure Notice with zero spare cash.",
                    "sensory_perceptions": {
                        "sight": "His own signed Entry 02-B staring back under the bold Sunday Times proof headline 'Same Director, Same Cage' beside a £380,000 Zurich guarantee notice.",
                        "hearing": "Rain hammering Sloane Square roof tiles over dead silence after Hannah's 'Your move, Julian.'",
                        "touch_and_kinesthetics": "Plain stitched notebook cool inside his coat pocket; taped probate table solid under his hand.",
                        "smell": "Cold London stone, fresh press-proof toner, damp wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Alistair Finch smiling over an untouched scotch glass three weeks ago saying 'Let us see how much a London charity board loves open minutes once private money gets nervous.'"],
                    "emotions": {
                        "surface_emotion": "razor_unblinking_composure",
                        "hidden_underlying_emotion": "fierce_combustible_clarity_knowing_this_72h_crucible_decides_everything_he_built",
                    },
                    "needs": ["Unmask the Royal Court board mole via the 6 PM watermark, break Lindholm's £380K funding trap without spin, and tell Simone straight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing protective fury that someone stole her own Equity UK No-Ghosts veto log and sold it to Alistair Finch.",
                    "whole_life_pressure": "Sunday Times goes to lock Friday night; every hour counts before print runs.",
                    "sensory_perceptions": {
                        "sight": "The crisp photocopy of Entry 02-B crumpled slightly between her steady fingers beneath the overhead work lamp.",
                        "hearing": "Daniel swearing without hesitation to pull his Guild rights at 5:01 PM.",
                        "touch_and_kinesthetics": "Stiff paper edge warm in her grip; bare boards solid under her boots.",
                        "smell": "Old London theater dust and rain.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Watching Julian sign Entry 02-B without flinching seven days ago so this rehearsal room could finally be clean."],
                    "emotions": {
                        "surface_emotion": "incandescent_controlled_steel",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_mayfair_money_turn_her_union_guardrail_into_a_smear_weapon",
                    },
                    "needs": ["Track the 6 PM trustee-portal watermark with Gareth and Julian before Friday 5 PM without letting Julian slip into dirty tactics"],
                    "intentions": "Hold Julian's eyes dead level under the work lamp as the 72-hour clock starts ticking.",
                    "internal_monologue": "That was MY veto on Entry Zero-Two-B, and he signed it like a grown man. Nobody on Sloane Square's board gets to hand my union sheet to Alistair Finch and call it actor welfare. Seventy-two hours, Julian.",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, betrayed anger at her own board chair paired with fierce artistic-director refusal to fold easily.",
                    "whole_life_pressure": "Finance committee convenes Friday at 5 PM sharp; she needs either a clean £380,000 co-financing replacement or an exposed trustee scandal that voids Lindholm's leverage.",
                    "sensory_perceptions": {
                        "sight": "Two devastating pages spread starkly across the taped probate table.",
                        "hearing": "Gareth spotting the exact 6 PM portal watermark instantly.",
                        "touch_and_kinesthetics": "Cold fingertips pressed flat against the edge of the wooden table.",
                        "smell": "Wet Chelsea wool and newsprint proof ink.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Ignoring her own gut instinct in Beat 86 when her board chair forwarded Finch's Clause 14 letter within ten minutes."],
                    "emotions": {
                        "surface_emotion": "grim_embattled_command",
                        "hidden_underlying_emotion": "deep_guilt_that_the_betrayal_came_from_inside_her_own_boardroom",
                    },
                    "needs": ["Pull portal access logs immediately with Gareth without tipping off her board chair too early"],
                    "intentions": "Wait for Julian's exact opening move in the 72-hour hunt.",
                    "internal_monologue": "One of my own trustees downloaded Tuesday's six PM packet and handed it straight to Alistair Finch. And Daniel will pull Winter Quarters if I cave. Seventy-two hours to clean house or lose everything.",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, sharp institutional indignation—violating union confidentiality around an open-minutes log is an attack on every actor in London.",
                    "whole_life_pressure": "Needs Equity UK legal counsel on speaker tonight to lock portal audit access before the board IT chair wipes logs.",
                    "sensory_perceptions": {
                        "sight": "Tiny digital watermark code printed cleanly in the bottom right margin of the leaked press proof.",
                        "hearing": "Hannah laying down her 72-hour pact cleanly.",
                        "touch_and_kinesthetics": "Stiff proof sheet held flat between thumb and forefinger.",
                        "smell": "Toner ink and damp tweed.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Counter-stamping Julian's unmodified signature in red ink three weeks ago believing Sloane Square had finally built a clean room."],
                    "emotions": {
                        "surface_emotion": "cold_forensic_resolve",
                        "hidden_underlying_emotion": "fierce_union_loyalty_to_hannah_and_the_integrity_of_open_minutes",
                    },
                    "needs": ["Subpoena or audit Royal Court's 6 PM portal download timestamp before anyone scrubs it"],
                    "intentions": "Stand squarely behind Hannah and Julian to trace that watermark back to the exact trustee.",
                    "internal_monologue": "They left the six PM trustee watermark right on the corner of the photocopy. Amateur greed. Give me twenty-four hours and Equity UK legal will have that trustee's name cold.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp creative flow stepping off a freezing Old Montreal snow-location camera test completely unaware London just detonated.",
                    "whole_life_pressure": "11:40 AM EST in Montreal; Katrin Lindstrom just praised her second exterior take and called a forty-minute warm-up lunch.",
                    "sensory_perceptions": {
                        "sight": "Bright Quebec snow swirling outside her warm basecamp trailer window.",
                        "hearing": "French crew banter echoing softly down the snowy cobblestone street.",
                        "touch_and_kinesthetics": "Heavy parka zipper pulled down over warm wool sweater; chilled fingers wrapping a hot paper coffee cup.",
                        "smell": "Pine cold, diesel generator warmth, hot espresso.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Texting Julian from LaGuardia Gate C4 Sunday morning glad both cities had finally caught their breath."],
                    "emotions": {
                        "surface_emotion": "exhilarated_focused_warmth",
                        "hidden_underlying_emotion": "quiet_expectation_for_julian_evening_voice_note_from_london",
                    },
                    "needs": ["Warm up before afternoon exterior lighting and check in with Julian tonight"],
                    "intentions": "Send Julian a quick cheerful snow-set photo from Montreal right before his world blows wide open.",
                    "internal_monologue": "Katrin loved take two in real snow, Naomi is crushing forty-fourth street, and Julian is back onstage in Chelsea. For once, both oceans feel steady.",
                    "offscreen_activity": "Steps off a triumphant morning snow-location camera test in Old Montreal completely unaware that Arthur Lindholm and a Royal Court board mole just triggered a 72-hour firing ultimatum against Julian in London.",
                },
            ],
        },
        "screenplay_beat": {"script": script96},
        "player_handoff": {
            "active_dilemma": "SEASON 2 MIDPOINT REVERSAL (BEAT 96): Clause 14 was a smokescreen! While Julian saved Broadway at 92.8%, Arthur Lindholm's Zurich trust bought out Royal Court's £380,000 spring guarantee AND a board mole leaked Gareth Price's watermarked Beat 90 Entry 02-B open-minutes sheet straight to Alistair Finch and the London Sunday Times—giving Julian 72 hours (Friday 5 PM) under Hannah Doyle's stark ultimatum to unmask the mole cleanly and break Lindholm's choke-hold without spin, OR step off Winter Quarters himself.",
            "prompt": "Launch Chunk 09 (Beats 97-112: Season 2 Act III — The 72-Hour Watermark Hunt) by choosing Julian's opening move on Sloane Square's boards with Gareth Price, Hannah Doyle, Daniel, Callum Reid, and Tessa Byrne—and deciding how to break the news honestly to Simone in Montreal.",
        },
    }

    return [(p93, beat93), (p94, beat94), (p95, beat95), (p96, beat96)]


def build_chunk_08_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_08_part_a()
        + build_chunk_08_part_b()
        + build_chunk_08_part_c()
        + build_chunk_08_part_d()
    )


def append_curated_chunk_08_qa(qa_path: Path) -> int:
    """Append high-signal Season 1->2 distant-callback, trigger-collision, and Midpoint Reversal QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "obj_stitched_notebook",
            "evidence_beats": [1, 42, 64, 84, 85],
            "question": "Trace the three-stage prop evolution from Season 1's brass lighter (Beats 1 and 42) through Beat 64's Grove Street spare house key to Simone's plain stitched blank notebook in Season 2 Act II (Beats 84-85).",
            "ground_truth": {
                "stage_1_and_2": "Julian used a brass lighter to force candor on white spike tape in Beat 1, then permanently vaulted it into Actors' Equity File 44-B in Beat 42; Simone inverted that mark in Beat 64 by placing her ordinary Grove Street house key into his empty palm.",
                "stage_3_beats_84_85": "On dawn aftermath before flying solo to London (Beat 84), Simone gifted Julian a plain black stitched blank notebook ('no cues, no lucky talismans, just ink'); Julian placed that blank notebook flat on his knee on Royal Court's empty downstairs stage in Beat 85 while refusing Hannah Doyle's deliberate Donmar Svengali trap.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_daniel",
            "evidence_beats": [17, 64, 81, 84, 86, 89],
            "question": "How did Daniel's Season 1 Beat 17 Dramatists Guild discipline and Beat 64 Row Four Seat One yellow pages defeat Alistair Finch's Clause 14 derivative-work legal ambush in Season 2 Act II (Beats 84, 86, 89)?",
            "ground_truth": {
                "ambush": "Following Nadia Osei's Thursday Times piece exposing Finch's $300K freight-elevator bribe (Beat 82), Finch's High Court solicitors served Royal Court's board chair and production insurer with a Clause 14 derivative-work notice targeting Winter Quarters (Beats 84 and 86).",
                "defeat_beat_89": "Daniel flew to London January 3 carrying his three original dated Brooklyn notebooks and Dramatists Guild timestamped provenance receipts starting November 22 on Row Four Seat One (post-Lindholm exit), causing Royal Court's underwriters to kill Finch's Clause 14 objection and bind Spring 2027 insurance on Day One (Beat 89).",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_nadia",
            "evidence_beats": [4, 35, 43, 70, 76, 82],
            "question": "Trace how Beat 4's freight-elevator corridor and Beat 35's Nadia Osei relapse contrasted directly with Season 2 Act II's Thursday open rehearsal (Beat 82).",
            "ground_truth": {
                "season_1_baseline": "In Beat 4 Julian left his lighter on the freight-elevator shelf; in Beat 35 he panicked under Nadia's scrutiny and used a knuckle-tap cue to recycle Simone's private Grove Street confession.",
                "season_2_payoff_beat_82": "In Beat 82 Nadia explicitly contrasted Beat 35 against Julian standing sixty feet hands-off while Naomi Delgado and Rafael owned Beat 1's worn white spike tape, confirmed her morning NYT piece exposing Finch's $300K freight-elevator offer cost Finch two Mayfair charity trustees, and relayed Zurich's coded warning on 'derivative intellectual property and domestic lender compliance.'",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_winter_quarters_no_ghosts_protocol",
            "evidence_beats": [85, 86, 89, 90, 96],
            "question": "Detail the exact terms, exceptions, hard invariants, and live collisions of trg_winter_quarters_no_ghosts_protocol across Beats 85-96.",
            "ground_truth": {
                "planted_beat_85_ratified_86": "Planted by Hannah Doyle after Julian passed her solo empty-stage Donmar trap (Beat 85) and counter-stamped by Equity UK deputy Gareth Price (Beat 86): grants Hannah unilateral call-stop floor veto over biographical mining or coercive cadence cues, requires dual Daniel + Gareth sign-off on cuts logged in open daily minutes, bars private off-floor rehearsals, and carries automatic contract void + public File 44-B/Donmar release on refusal.",
                "collisions_beats_90_and_96": "Collided live with trg_royal_court_open_minutes in Beat 90 when Julian slipped into a blink-cadence cue mid-scene; Hannah pulled the veto cord and Julian countersigned Entry 02-B verbatim—which was subsequently leaked out of Royal Court's 6 PM trustee portal to trigger Beat 96's 72-hour Midpoint Reversal where Hannah forbade spin or lawyer tricks.",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_january_bridge_cure_compact",
            "evidence_beats": [91, 93, 94, 95],
            "question": "What exact financial stakes, exceptions, and permanent outcomes governed trg_january_bridge_cure_compact across Beats 94-95?",
            "ground_truth": {
                "terms_beat_94": "Witnessed by Actors' Equity deputy Greg Okafor after Martha attempted a 40% flash-code blast and emailed Simone's agent behind everyone's backs (Beat 93): banned discount dumping and Montreal interference, placed Naomi Delgado and Rafael on full marquee billing with an open post-show Q&A, staked 100% of Julian's Q1 Broadway director royalties against Kowalski's Cure Notice shortfall, and bound Martha to retire her standby recast hammer permanently upon clearing 92.0%.",
                "outcome_beat_95": "Naomi Delgado and Rafael drew 96.2% on Sunday's Cure Matinee, lifting Week Seven to 92.8% cleanly at 5:10 PM, clearing Kowalski's Cure Notice, saving Julian's Q1 royalties, and permanently retiring Martha's unilateral recast hammer.",
            },
        },
        {
            "category": "multi_trigger_collision_and_midpoint_irony",
            "target_entity": "trg_royal_court_open_minutes",
            "evidence_beats": [86, 89, 90, 91, 96],
            "question": "Explain the devastating causal chain connecting Julian's Beat 90 honest countersignature of Entry 02-B and his Beat 91-95 36-hour NYC emergency flight to Beat 96's Season 2 Midpoint Reversal.",
            "ground_truth": {
                "entry_02b_and_portal_leak": "In Beat 90 Julian honored Hannah's No-Ghosts veto by countersigning Entry 02-B ('Director slipped into physical blink-cadence instruction') verbatim on Gareth Price's open minutes, which uploaded to Royal Court's 6 PM trustee portal carrying a digital watermark.",
                "covert_double_ambush_beat_96": "While Julian flew 36 hours to New York to beat Kowalski's 91.4% Cure Notice (Beats 91-95), Arthur Lindholm's Zurich arts syndicate quietly bought out Royal Court's £380,000 spring co-production guarantee fund AND a hostile trustee mole photocopied watermarked Entry 02-B straight to Alistair Finch and the London Sunday Times ('Same Director, Same Cage'), producing Tessa's 72-hour firing ultimatum and Hannah's stark Midpoint Reversal.",
            },
        },
        {
            "category": "adult_intimacy_and_transatlantic_parity_arc",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [83, 84, 87, 88, 91, 92, 93],
            "question": "Trace the full arc of trg_offstage_parity_vow across Chunk 08, from Beat 83-84's Grove Street intimacy and dawn aftermath through Beat 88's transatlantic triage fracture to Beat 91-93's earned repair.",
            "ground_truth": {
                "intimacy_1_and_fracture": "After Beat 83-84's unmasked consensual intimacy and plain stitched notebook gift before Heathrow, Alistair Finch rattled Julian in Chelsea with Zurich's 91.8% January Broadway advance (Beat 87); on Tuesday's video call (Beat 88), Julian reflexively asked Simone's agent to slide her Jan 11-13 Montreal snow test while leaving his London dates untouched, prompting Simone to invoke Offstage Parity and cut the call clean.",
                "repair_and_intimacy_2": "Julian refused Martha's demand to touch Simone's Montreal shoot on speaker in front of London (Beat 91), flew 36 hours home to own BOTH Dec 22 and Beat 90's Entry 02-B slip with zero polish (Beat 92 consensual closeness + fade-to-black), and woke in Beat 93 to stake his own Q1 Broadway royalties so Simone boarded her Montreal flight undisturbed.",
            },
        },
        {
            "category": "fog_of_war_and_dramatic_irony",
            "target_entity": "npc_lindholm",
            "evidence_beats": [82, 86, 87, 89, 90, 95, 96],
            "question": "How did Arthur Lindholm and Alistair Finch use Clause 14 as a smokescreen across Beats 82-96 while executing their actual Season 2 Midpoint strike from Zurich and Mayfair?",
            "ground_truth": {
                "decoy": "Finch's solicitors served a weak Clause 14 derivative-work notice to Royal Court's underwriters (Beat 86) that Daniel easily defeated with dated Brooklyn notebooks on Day One (Beat 89), lulling Tessa and Daniel into believing London's spring slot was secure.",
                "real_strike": "Simultaneously, Finch cultivated a Royal Court board trustee at Brooks's Club (Beats 87 and 90) to obtain watermarked Entry 02-B while Lindholm's Zurich arts syndicate quietly acquired Royal Court's £380,000 private spring co-production guarantee fund outright—detonating both simultaneously in Beat 96 right after Julian beat Lindholm's Broadway squeeze at 92.8%.",
            },
        },
        {
            "category": "multi_hop_character_arc",
            "target_entity": "npc_hannah",
            "evidence_beats": [80, 85, 86, 89, 90, 91, 96],
            "question": "Trace Hannah Doyle's unsentimental Season 2 Act II evolution from her Beat 80 solo text ultimatum through Beat 90's live veto to her Beat 96 Midpoint Reversal challenge.",
            "ground_truth": {
                "test_and_covenant": "Baited Julian coldly on page four of Winter Quarters on Sloane Square's empty stage (Beat 85), confirmed he refused Donmar conditioning, and planted trg_winter_quarters_no_ghosts_protocol under Gareth Price's Equity UK stamp (Beat 86).",
                "veto_and_midpoint_alliance": "Invoked Clause One floor veto live on Julian's Beat 90 blink slip, respected his unmodified Entry 02-B countersignature, backed his 36-hour NYC Cure flight (Beat 91), and in Beat 96 stood fiercely against the board mole who stole her union veto—giving Julian 72 hours to expose the leaker cleanly without spin or step off Winter Quarters himself.",
            },
        },
        {
            "category": "season_2_midpoint_reversal_cliffhanger",
            "target_entity": "pc_julian",
            "evidence_beats": [90, 95, 96],
            "question": "What exact six-trigger landscape and irreversible 72-hour ultimatum close Chunk 08 at Beat 96, launching Chunk 09 (Beats 97-112)?",
            "ground_truth": {
                "six_active_triggers": [
                    "trg_offstage_parity_vow",
                    "trg_london_open_door_compact",
                    "trg_standby_sovereignty_clause",
                    "trg_royal_court_open_minutes",
                    "trg_winter_quarters_no_ghosts_protocol",
                    "trg_january_bridge_cure_compact",
                ],
                "midpoint_cliffhanger": "With Broadway stabilized at 92.8% under Naomi Delgado and Simone on snowy Montreal camera tests, Royal Court's board chair gave Tessa 72 hours (until Friday Jan 15 at 5 PM) to fire Julian over the leaked Entry 02-B press proof or lose Lindholm's acquired £380,000 spring guarantee; Daniel vowed to pull Guild rights at 5:01 PM, Gareth spotted the 6 PM trustee-portal watermark, and Hannah demanded Julian unmask the mole cleanly with them in 72 hours without spin or step off Winter Quarters voluntarily.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_09_handoff_brief(handoff_path: Path) -> None:
    """Append Season 2 Act III Handoff Brief (Chunk 09: Beats 97-112) summarizing settled Act II state and Beat 96 Midpoint Reversal."""
    extra = """
---

## 3. Season 2 Act III Launchpad Brief (Chunk 09: Beats 97-112 — The 72-Hour Watermark Hunt)

### Season 2 Act II Settled Ledger (Beats 81-96 — Closed & Irreversible)
1. **Nadia Osei & Broadway Cure Triumph (92.8%):** On Thursday Dec 17 (Beat 82), **Nadia Osei** watched **Naomi Delgado** and **Rafael** command Beat 1's worn white spike tape live with Julian completely hands-off, publishing a glowing Sunday Times profile right after her Thursday dispatch exposing **Alistair Finch's $300K freight-elevator bribe** cost Finch two Mayfair charity trustees. When January ice and a Lindholm-planted StageWire smear dropped Week Seven advance to **91.4%**, triggering bridge officer **David Kowalski's 7-day Cure Notice** (Beat 91) and prompting **Martha Rosen** to queue 40% flash codes plus a midnight backchannel email to Simone's agent (Beat 93), Julian flew 36 hours home from London, summoned **Actors' Equity Deputy Greg Okafor**, and ratified **`trg_january_bridge_cure_compact`** (Beat 94) staking **100% of his Q1 Broadway director royalties** against default. On Sunday Jan 10 (Beat 95), while **Simone** landed safely in Montreal for her Jan 11-13 exterior snow tests, Naomi Delgado and Rafael drew **96.2%**, closing Week Seven cleanly at **92.8%**, defeating Kowalski's Cure Notice, and **permanently retiring Martha's unilateral standby recast hammer**.
2. **Transatlantic Parity & Two Grove Street Milestones:** After unmasked consensual closeness on Dec 19 and Simone's plain stitched blank notebook gift at dawn (Beats 83-84 — anti-talisman callback to Equity File 44-B), Finch rattled Julian in Chelsea with Zurich's 91.8% advance (Beat 87), triggering a real adult fracture on Dec 22 (Beat 88) when Julian reflexively asked Simone to slide her Jan 11-13 Montreal shoot. Julian corrected himself publicly on speaker before both cities (Beat 91), flew home to confess BOTH Dec 22 and his Beat 90 London slip with zero polish (Beat 92 consensual closeness + fade-to-black), and backed her flight with his own Q1 royalties (Beats 93-94).
3. **Sloane Square Empty Stage, No-Ghosts Covenant & Entry 02-B:** Alone on Royal Court's empty downstairs stage Dec 21 (Beat 85), Julian refused **Hannah Doyle's** deliberate page-four Donmar Svengali bait; Hannah planted **`trg_winter_quarters_no_ghosts_protocol`**, counter-stamped unmodified by **Equity UK Deputy Gareth Price (45)** alongside Exhibit A File 44-B and Julian's 2023 Donmar memo (Beat 86). On Day One Jan 4 (Beat 89), **Daniel's** dated Beat 64 Brooklyn notebooks defeated Finch's Clause 14 derivative-work challenge before Royal Court's underwriters as British co-star **Callum Reid (32)** challenged Julian directly. On Tuesday Jan 5 (Beat 90), Julian genuinely slipped into a blink-cadence note mid-scene; Hannah invoked Clause One floor veto live and Julian countersigned **Entry 02-B** verbatim on Gareth's Open Daily Minutes sheet — winning Callum and Hannah's real trust while uploading Entry 02-B into Royal Court's 6 PM trustee portal.
4. **THE SEASON 2 MIDPOINT REVERSAL (Beat 96 — Tue Jan 12, 4:40 PM GMT):** Clause 14 was a smokescreen! During Julian's 36-hour NYC Cure turnaround, **Arthur Lindholm's Zurich arts syndicate** quietly bought out Royal Court's **£380,000 spring co-production guarantee fund** outright, AND a hostile mole inside Royal Court's own board photocopied Gareth's **watermarked Entry 02-B** out of the 6 PM trustee portal straight to Alistair Finch and the London Sunday Times (*"Same Director, Same Cage"*). Tessa's board chair issued a **72-hour ultimatum (expiring Friday Jan 15 at 5:00 PM GMT)**: fire Julian to keep the £380,000 guarantee, or lose Spring 2027 to *The Harbour Lease*. **Daniel** vowed to pull Dramatists Guild rights at 5:01 PM if Julian is fired; **Gareth Price** spotted the **6 PM trustee-portal watermark**; and **Hannah Doyle** stepped under the work lamp giving Julian 72 hours to unmask Sloane Square's board mole and break Lindholm's £380,000 choke-hold cleanly without spin or lawyer tricks — OR step off *Winter Quarters* voluntarily Friday at 5:00 PM so Daniel's play lives without him!

### Active Triggers Entering Chunk 09 (6 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Healed completely in Beat 92; now tested immediately as Julian must tell snowbound Montreal Simone straight about London's 72-hour ambush without hiding behind hero silence.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Broadway floor secured at 92.8%; London half under direct £380,000 Zurich funding siege.
3. **`trg_standby_sovereignty_clause` (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha):** Martha's unilateral recast hammer permanently retired; Naomi Delgado leads St. Mark cleanly through Simone's Jan 11-13 snow tests.
4. **`trg_royal_court_open_minutes` (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm):** Weaponized via Beat 90's watermarked Entry 02-B board-portal leak; forensic watermark audit becomes Chunk 09's primary spearhead.
5. **`trg_winter_quarters_no_ghosts_protocol` (`active` — Julian, Hannah, Daniel, Tessa, Gareth, Callum):** Forbids press spin or dirty lawyer tricks during the 72-hour hunt; Hannah holds Julian squarely to Friday 5:00 PM accountability.
6. **`trg_january_bridge_cure_compact` (`active` — Julian, Martha, Naomi, Rafael, Simone, Claire, Greg):** Kowalski's Cure Notice defeated cleanly at 92.8%; remains active across Naomi's Jan 11-13 Montreal-test week.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_07_checkpoint()
    beats = build_chunk_08_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 8, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 8 Season 2 Act II (Beats 81-96) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=81):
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

    assert engine.beat_count == 96, f"Expected 96 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Julian answers Hannah Doyle cleanly without lawyer shields as Nadia Osei's Thursday Times expose of "
        "Alistair Finch's $300K freight-elevator bribe costs Finch two Mayfair trustees while Naomi Delgado "
        "conquers Beat 1's white spike tape under zero embargo. After Grove Street's unmasked farewell and "
        "Simone's blank stitched notebook gift, Julian flies solo to Sloane Square, refuses Hannah's deliberate "
        "Donmar bait, and signs trg_winter_quarters_no_ghosts_protocol under Equity UK deputy Gareth Price. "
        "Rattled by Finch's 91.8% Broadway warning, Julian slips on Simone's January Montreal test before "
        "Daniel's Beat 64 notebooks kill Finch's Clause 14 smear and Julian countersigns his Beat 90 blink slip "
        "(Entry 02-B) before Hannah and Callum Reid. When St. Mark hits a 91.4% lender Cure Notice, Julian "
        "flies 36 hours home, heals Grove Street, stakes Q1 royalties under trg_january_bridge_cure_compact, "
        "and watches Naomi hit 92.8%, only to return to London's devastating Midpoint Reversal as Lindholm "
        "buys Royal Court's £380K guarantee and a board mole leaks watermarked Entry 02-B into a 72-hour ultimatum."
    )
    engine.arc_summaries.append({
        "chunk_index": 8,
        "beat_range": "81-96",
        "time_span": "2026-12-16T17:22:00Z -> 2027-01-12T16:40:00Z (26d 23h 18m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_08_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=9,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_09_handoff.md",
    )
    append_chunk_09_handoff_brief(handoff_path)

    chunk8_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_08_beats": len(beats),
        "chunk_08_errors": total_errors,
        "chunk_08_warnings": total_warnings,
        "chunk_08_visible_words": chunk8_words,
        "chunk_08_avg_dialogue_ratio": round(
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
        "chunk_08_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 08 (SEASON 2 ACT II) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
