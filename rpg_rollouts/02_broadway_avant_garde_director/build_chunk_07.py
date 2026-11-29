#!/usr/bin/env python3
"""Build Chunk 7 (Beats 65-80, Season 2 Act I: The Winter Floor & Royal Court Charter)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 6 checkpoint (beat_count == 64,
running build_chunk_06.py first if needed), advances 16 sequential HBO-grade beats
(Beats 65-80) with monotonic ISO timestamps, validates every beat via validate_beat()
asserting 0 errors, 0 warnings, 350-500 visible words, and >=80% dialogue discipline,
folds all inline W/M/N state changes and conditional triggers, plants 2 intricate
Season 2 triggers (trg_standby_sovereignty_clause and trg_royal_court_open_minutes),
appends a ~140-word Chunk 7 chronicle summary to engine.arc_summaries, and exports:
  - world_state.json (80 cumulative beats)
  - beats.jsonl (80 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 80 beats, zero em-dashes)
  - benchmark_qa.jsonl (300+ multi-hop, trigger, and Season 1->2 distant-callback QA items)
  - chunk_08_handoff.md (handoff pack for Beats 81-96)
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
CHUNK6_SCRIPT = OUT_DIR / "build_chunk_06.py"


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


def ensure_chunk_06_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-64 Chunk 6 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 64:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 6 checkpoint (Beats 1-64) first...")
        subprocess.run([sys.executable, str(CHUNK6_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 64, f"Expected Chunk 6 checkpoint at beat_count==64, got {engine.beat_count}"
    return engine


def build_chunk_07_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 65-68: Winter Box-Office Dip, Tuesday Standby Callback, Standby Sovereignty Clause, Royal Court Wire."""

    # =========================================================================
    # BEAT 65: Sun Dec 6, 2026 - 19:40:00Z (+13 days 22 hours 25 minutes)
    # St. Mark Mezzanine Lounge, two weeks after Opening Week closed.
    # Week Three sleet drops weekly capacity to 93.4%, just 1.4 points above
    # Martha's 92.0% domestic bridge floor; Alistair Finch books the Duke of York's
    # for Arthur Lindholm's rival West End play The Harbour Lease; Daniel brings
    # eighteen fresh yellow pages of Winter Quarters and Tessa Byrne's Wednesday call.
    # =========================================================================
    p65 = (
        "I fast-forward nearly two weeks past Thanksgiving to Sunday evening, December 6, at 7:40 PM in St. Mark's "
        "mezzanine lounge as freezing sleet taps against the Forty-Fourth Street windows after Week Three's closing "
        "matinee. Sitting across the walnut table from Martha Rosen, Daniel, and Claire while Martha slides the "
        "weekly gross ledger across the wood beside a clipped London trade notice about Arthur Lindholm's rival West "
        "End transfer, I keep my voice steady and look straight at the ninety-three-point-four percent column: "
        '"Nobody is pretending December sleet feels like Opening Week, Martha. Ninety-three-point-four percent is '
        'still one-point-four points clear of your lender floor without a single discount code, and Arthur planting '
        'a trade item through Alistair Finch only proves our spring London charter rattled his Mayfair partners. '
        'Save your temper for Tuesday morning callbacks: we have four Equity standbys left on Claire\'s sheet, and '
        'one of them has to carry that porch beside Rafael when Simone flies to Montreal."'
    )
    script65 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - NIGHT",
        "",
        "December sleet clicks against tall arched glass. On the walnut table, Martha Rosen slides a printed Week Three box-office sheet beside a clipped London StageWire notice while Daniel stacks eighteen yellow manuscript pages neat near Claire's clipboard.",
        "",
        "MARTHA",
        f"""Ninety-nine-point-four percent in November bought us two weeks of headlines, Julian. Week Three just closed at ninety-three-point-four in freezing rain, and Tuesday midweek advance sits at ninety-two-point-eight. My bridge lender triggers default at ninety-one-point-nine, not ninety-two-point-zero, and I already cut my own royalty in half to keep the lights on. {sc("W", "group_or_faction", "grp_production_equity", 25, {"resources": "week_3_capacity_93_4pct_near_92pct_bridge_floor"}, "Week Three December sleet narrowed St. Mark's box-office cushion to 1.4 points above Martha's lender floor")}""",
        "Meanwhile Arthur Lindholm's West End partner Alistair Finch just booked the Duke of York's for a spring drama called The Harbour Lease and fed London press a cute quote wondering how an austere Broadway hit survives once Simone leaves for Montreal.",
        "",
        "JULIAN",
        "Nobody is pretending December sleet feels like Opening Week, Martha. Ninety-three-point-four percent is still one-point-four points clear of your lender floor without a single discount code, and Arthur planting a trade item through Alistair Finch only proves our spring London charter rattled his Mayfair partners. Save your temper for Tuesday morning callbacks: we have four Equity standbys left on Claire's sheet, and one of them has to carry that porch beside Rafael when Simone flies to Montreal.",
        "",
        "Martha drops her fountain pen sharply onto Daniel's stack of fresh yellow pages.",
        "",
        "MARTHA",
        f"""And maybe Daniel could stop writing eighteen pages of a brand-new play during business hours until we survive January! You two keep glancing across the Atlantic at Royal Court while my collateral is sitting on Forty-Fourth Street in the snow! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "wry_accountable_resolve -> taut_winter_edge"}, "Winter box-office narrowing and Finch's London trade swipe triggered Martha's sharp producer anxiety")}""",
        "",
        "Daniel lifts Martha's pen calmly off his yellow manuscript and hands it back handle-first.",
        "",
        "DANIEL",
        f"""Easy, Martha. Those two pages I left on Row Four Seat One two weeks ago grew into eighteen pages of Winter Quarters on my own nights, not St. Mark's clock. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "deep_settled_creative_kinship -> dry_focused_resolve", "knowledge_gained": "Expanded Beat 64's two yellow pages into an 18-page Act One draft of Winter Quarters while confirming Wednesday's Royal Court video call with Tessa Byrne"}, "Daniel defended his new play draft while confirming Tessa Byrne's Wednesday London conference")}""",
        "And Tessa Byrne just confirmed Wednesday two PM London wire with Hannah Doyle sitting beside her in Sloane Square. If Finch thinks he has London sewn up by February, he has never argued with Tessa Byrne.",
        "",
        "Claire flips her steel clipboard open, tapping four crisp Equity resumes without looking up.",
        "",
        "CLAIRE",
        f"""Four final standby callbacks Tuesday at ten AM sharp, all Equity vetted. Three clean technicians who studied Simone's vocal rhythm off the balcony, plus one Chicago veteran named Naomi Delgado who told my assistant she refuses to watch the show before reading with Rafael. {sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "Scheduled four final Equity standby callbacks for Tuesday 10 AM including Chicago stage veteran Naomi Delgado"}, "Claire laid out Tuesday's standby finalists, flagging Naomi Delgado's refusal to imitate Simone")}""",
        "Rafael already asked to run Act Two cold with all four. Simone said she is sitting in Row Four with Daniel and keeping her mouth shut until we ask.",
        "",
        "MARTHA",
        "An actress who refuses to watch our hit before auditioning for it? Wonderful. Just bring me somebody who keeps January above ninety-two percent without starting a civil war onstage, Julian.",
    ])

    beat65 = {
        "turn_metadata": {
            "beat_id": 65,
            "scene_title": "Two Weeks Later: 93.4% in Freezing Rain",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-06T19:40:00Z",
            "in_world_day_label": "Sunday, Dec 6, 2026 | 7:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "13 days 22 hours 25 minutes",
            "calendar_check": "Advances monotonically +13d 22h 25m from Sunday Nov 22 21:15:00Z (Beat 64) to Sunday Dec 6 19:40:00Z (Week Three close); calendar verified.",
            "why_cut_here": "Opens Season 2 Act I right in the cold winter reality: Opening Week's 99.4% euphoria has narrowed to 93.4%, Lindholm's partner Alistair Finch has taken a West End theater and planted press doubt, Daniel's Beat 64 yellow pages have grown to 18 pages, and Claire introduces the wild-card standby finalist Naomi Delgado.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian and Daniel to prioritize January Broadway survival over London ambitions; Julian and Daniel want to secure both the standby floor and the Royal Court opening.",
                    "what_if_they_fail": "Dropping beneath 92.0% weekly capacity breaches Martha's domestic bridge loan while Alistair Finch claims spring London unopposed.",
                    "why_now": "Week Three just closed at 93.4% in winter sleet, 38 hours before final Equity standby callbacks.",
                },
                "value_charge_flip": "post_opening_cushion: comfortable -> razor_thin_1_4_points",
                "active_opposition_and_clock": "92.0% winter bridge default line + Alistair Finch's Duke of York's West End spring launch + Tuesday 10 AM callbacks.",
                "someone_behaves_badly": "Martha drops her fountain pen sharply onto Daniel's new yellow pages and snaps at him for writing a second play while her Broadway collateral faces January snow.",
            },
            "core_problem": "IS: Winter reality leaves St. Mark 1.4 points above default while Lindholm's ally attacks their momentum in London. SHOULD: The company must hold domestic solvency without retreating into fear or safe imitations.",
            "pressure_and_dilemma": "Hiring a compliant Simone imitator feels safer for Martha's ledger, yet could dull Act Two's live charge; pursuing Royal Court stretches Julian and Daniel across two cities during winter's tightest weeks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both halves squeeze simultaneously: Week Three capacity fell to 93.4% toward the 92% floor while Tessa Byrne and Hannah Doyle set Wednesday's Royal Court call opposite Finch's Duke of York's booking.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Quiet offstage at Grove Street while Simone prepares for Tuesday callbacks and late-March Montreal film prep.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Week Three closed at 93.4% capacity and midweek advance is 92.8% against her 92.0% lender floor",
                        "Alistair Finch booked the Duke of York's Theatre for Arthur Lindholm's rival spring play The Harbour Lease",
                        "Four Equity standby finalists including Naomi Delgado read Tuesday at 10 AM",
                    ],
                    "falsely_believes": [
                        "One of the three balcony-watching standby finalists will give her a safe, low-friction copy of Simone",
                    ],
                    "hides": [
                        "Genuine sleepless dread over personally guaranteeing her halved-royalty bridge note",
                    ],
                    "must_not_know": [
                        "That Alistair Finch plans to fly to Manhattan personally later this week",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel's new yellow pages mean his head is already halfway to Sloane Square",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His two yellow pages from Beat 64 have grown into an 18-page Act One draft of Winter Quarters",
                        "Tessa Byrne and Hannah Doyle confirmed Wednesday 2 PM for their Royal Court video conference",
                    ],
                    "falsely_believes": [
                        "Royal Court only wants to discuss transferring The Glass Porch, not his new draft",
                    ],
                    "hides": [
                        "Quiet excitement that Winter Quarters is writing faster than anything he drafted in five years",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm still holds a buried UK right-of-first-refusal tail on The Glass Porch",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha is barking at his draft mainly because Tuesday's winter box-office sheet scared her",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Naomi Delgado refused comp tickets so she could audition cold opposite Rafael without copying Simone's phrasing",
                        "Simone volunteered to sit silently in Row Four during Tuesday callbacks",
                    ],
                    "falsely_believes": [
                        "Tuesday morning callbacks will finish cleanly by noon with minimal friction",
                    ],
                    "hides": [
                        "Dry professional curiosity about an Equity standby bold enough to turn down free balcony seats",
                    ],
                    "must_not_know": [
                        "How sharply Rafael will bristle when Naomi breaks his ingrained porch rhythm",
                    ],
                    "nested_tom": [
                        "Claire believes Julian will instantly respect Naomi Delgado's refusal to play a copycat",
                    ],
                },
            },
            "cause_and_effect": "Season 1 closed with Martha's 92% bridge floor, Lindholm's rival West End stake, and Daniel's two yellow pages -> Because of that, Week Three sleet drops capacity to 93.4% right as Alistair Finch books the Duke of York's and Claire flags maverick standby Naomi Delgado -> Irreversible consequence: Tuesday's standby callback becomes an immediate survival test for St. Mark's spring floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gives an inspiring speech about believing in the ensemble through winter.",
                    "original_chosen_reaction": "Drops her pen straight onto Daniel's new play pages and snaps about collateral sitting in the snow while they gaze at London.",
                    "new_light_reframe": "Grounds Season 2 immediately in hard commercial math and authentic producer nerves.",
                    "voice_fingerprint_check": "Exact decimal percentages and lender default covenants ('ninety-one-point-nine, not ninety-two-point-zero').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Argues loudly with Martha over artistic freedom.",
                    "original_chosen_reaction": "Calmly lifts Martha's pen off his pages and hands it back handle-first before announcing Wednesday's Royal Court call.",
                    "new_light_reframe": "Shows Daniel's Season 2 maturity and dry authority without losing his edge.",
                    "voice_fingerprint_check": "Spare, wry playwright phrasing ('on my own nights, not St. Mark's clock').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet tactical steadiness feeling the ordinary brass Grove Street house key cool against his trouser pocket instead of a lighter.",
                    "whole_life_pressure": "Two weeks of living without crisis adrenaline now tested by winter attendance math and transatlantic scheduling.",
                    "sensory_perceptions": {
                        "sight": "Sleet streaking dark Forty-Fourth Street glass; eighteen fresh yellow sheets stacked beside Martha's gross ledger.",
                        "hearing": "The sharp click of Martha's pen hitting paper and sleet ticking on the sill.",
                        "touch_and_kinesthetics": "Warm walnut edge under his forearms; ordinary brass house key resting quiet in his pocket.",
                        "smell": "Wet wool coats, fresh toner ink, bitter mezzanine coffee.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Daniel laying two single yellow pages on Row Four Seat One two weeks ago under the ghost light."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_focus",
                        "hidden_underlying_emotion": "sharp_curiosity_about_naomi_delgado_and_london",
                    },
                    "needs": ["Keep Martha steady through Tuesday callbacks while preparing honestly for Wednesday's London wire"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Hyper-alert cash-flow stress flaring into sharpness whenever anyone treats January as already won.",
                    "whole_life_pressure": "Her bridge lender requested a weekly Monday-morning capacity feed starting December 7.",
                    "sensory_perceptions": {
                        "sight": "Red ink circling 93.4% on her weekly box-office printout.",
                        "hearing": "Daniel's measured voice citing Tessa Byrne from across the walnut table.",
                        "touch_and_kinesthetics": "Cold metal pen returned neatly to her palm.",
                        "smell": "Stale afternoon espresso and damp cashmere.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Closing a critically acclaimed winter drama in 2016 three weeks short of recoupment after one February blizzard."],
                    "emotions": {
                        "surface_emotion": "brisk_snappish_urgency",
                        "hidden_underlying_emotion": "real_fear_that_her_halved_royalty_gamble_could_still_bleed_out",
                    },
                    "needs": ["Lock a box-office-proof standby Tuesday morning and hold January above 92%"],
                    "intentions": "Push Julian toward a dependable standby who will not unsettle Rafael or midweek sales.",
                    "internal_monologue": "Opening Week rave reviews do not heat a theater in January sleet. If this Chicago woman walks in Tuesday wanting to reinvent Act Two, I am going to scream.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective authorial pride mixed with genuine loyalty to Martha's winter gamble.",
                    "whole_life_pressure": "His Dramatists Guild publisher wants final front-matter bio copy for The Glass Porch by Friday.",
                    "sensory_perceptions": {
                        "sight": "Martha's fountain pen resting squarely across his yellow title line, Winter Quarters.",
                        "hearing": "Sleet tapping steadily against the mezzanine glass.",
                        "touch_and_kinesthetics": "Crisp dry rag paper edges aligned beneath his thumb.",
                        "smell": "Paper stock and cold street air drifting up from the stairwell.",
                        "taste": "Lukewarm black tea.",
                    },
                    "triggered_memories": ["Sitting in Row Four five weeks ago ready to walk out of St. Mark forever."],
                    "emotions": {
                        "surface_emotion": "dry_unflappable_restraint",
                        "hidden_underlying_emotion": "fierce_excitement_for_winter_quarters_and_sloane_square",
                    },
                    "needs": ["Protect his new work while helping St. Mark choose a real actress Tuesday"],
                    "intentions": "Keep Wednesday's Royal Court call firmly on the calendar without letting Martha spiral.",
                    "internal_monologue": "Martha is terrified of ninety-one-point-nine, and honestly I cannot blame her. Still, hiring a Simone karaoke act for Tuesday would kill this play faster than snow.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical stage-manager precision tracking both union call rules and room temperature.",
                    "whole_life_pressure": "Two backstage deck crew members called out with winter flu, forcing overtime reshuffling.",
                    "sensory_perceptions": {
                        "sight": "Four crisp 8x10 headshots paper-clipped neatly to her stainless clipboard.",
                        "hearing": "Martha's low exasperated sigh over Naomi Delgado's refusal to watch the show.",
                        "touch_and_kinesthetics": "Cool metal clipboard rim balanced on her knee.",
                        "smell": "Clean lemon floor polish from the lobby stairs.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Checking Equity sign-in sheets on a snowy Chicago regional run years ago and noticing who walked in calmest."],
                    "emotions": {
                        "surface_emotion": "crisp_procedural_neutrality",
                        "hidden_underlying_emotion": "quiet_amusement_and_respect_for_naomi_delgado_boldness",
                    },
                    "needs": ["Run Tuesday's 10 AM callback on the dot under clean Equity protocol"],
                    "intentions": "Hand out the callback sides cleanly and let the floor decide.",
                    "internal_monologue": "Three of these four actresses already know every sigh Simone takes in Act Two. Delgado asked only for Daniel's stamped Guild script. Tuesday morning is going to wake everybody up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, grounded warmth balancing live Broadway performance stamina with approaching Montreal prep.",
                    "whole_life_pressure": "Katrin Lindstrom's Montreal line producer emailed wardrobe measurements due next Monday.",
                    "sensory_perceptions": {
                        "sight": "Rain-slicked West Village cobblestones glowing outside her Grove Street window.",
                        "hearing": "The kettle clicking off softly on her kitchen stove.",
                        "touch_and_kinesthetics": "Warm wool socks against old floorboards.",
                        "smell": "Ginger tea and cedar.",
                        "taste": "Steeped ginger.",
                    },
                    "triggered_memories": ["Dropping her ordinary brass spare key into Julian's open palm two weeks ago on center mark."],
                    "emotions": {
                        "surface_emotion": "settled_warm_clarity",
                        "hidden_underlying_emotion": "quiet_curiosity_about_who_will_step_onto_her_porch_in_march",
                    },
                    "needs": ["Rest her voice after Sunday's matinee and meet Julian off-clock tonight"],
                    "intentions": "Wait for Julian at Grove Street without turning dinner into a box-office briefing.",
                    "internal_monologue": "Let Martha count percentages upstairs. Tuesday morning I will sit in Row Four and see who actually owns Daniel's silence.",
                    "offscreen_activity": "Steeps ginger tea at Grove Street and reviews Montreal wardrobe dates while leaving Julian's mug ready on the counter.",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp commercial pragmatism looking past Arthur Lindholm's vendetta straight toward profitable West End talent.",
                    "whole_life_pressure": "Duke of York's spring marketing proofs lock in ten days.",
                    "sensory_perceptions": {
                        "sight": "Flight confirmation for JFK Thursday morning glowing on his Mayfair desk monitor.",
                        "hearing": "London winter rain tapping against St. Martin's Lane glass.",
                        "touch_and_kinesthetics": "Crisp linen cuff against a leather contract binder.",
                        "smell": "Earl Grey and damp London stone.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Watching two stubborn London producers lose a hit playwright in 2019 over wounded pride."],
                    "emotions": {
                        "surface_emotion": "unhurried_commercial_poise",
                        "hidden_underlying_emotion": "calculating_interest_in_poaching_julian_and_daniel_cleanly",
                    },
                    "needs": ["Verify St. Mark's live box-office heat in person before making a quiet offer"],
                    "intentions": "Fly to New York quietly Thursday and buy a third-row seat to The Glass Porch under his assistant's name.",
                    "internal_monologue": "Arthur wants revenge; I want the best director and playwright in New York inside a West End house without union theater slowing us down.",
                    "offscreen_activity": "Books a Thursday morning British Airways flight to JFK and instructs his New York assistant to buy a single third-row seat for Thursday night's performance at St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script65},
        "player_handoff": {
            "active_dilemma": "Week Three dipped to 93.4% in winter sleet right as Alistair Finch booked the Duke of York's; Tuesday morning's final Equity standby callback includes Naomi Delgado, who refused to watch Simone's performance.",
            "prompt": "Jump ahead thirty-eight hours and thirty-five minutes to Tuesday morning at 10:15 AM on St. Mark's mainstage for Naomi Delgado's live standby callback opposite Rafael.",
        },
    }

    # =========================================================================
    # BEAT 66: Tue Dec 8, 2026 - 10:15:00Z (+1 day 14 hours 35 minutes)
    # St. Mark Mainstage, Tuesday Final Equity Standby Callback.
    # Direct Season 1 Beat 1 callback: worn white spike tape center mark.
    # Naomi Delgado (31) reads Act Two opposite Rafael, refuses to copy Simone's
    # cadence, breaks Rafael's ingrained breath rhythm, and sparks live craft fire!
    # =========================================================================
    p66 = (
        "I jump ahead thirty-eight hours and thirty-five minutes past Monday's quiet dark day to Tuesday morning, "
        "December 8, at 10:15 AM in Row Four of St. Mark's bright work-lit auditorium beside Simone, Daniel, and "
        "Martha after three polished finalists read safe echoes of Simone's phrasing. As thirty-one-year-old Chicago "
        "veteran Naomi Delgado steps cleanly onto our worn white spike tape opposite Rafael, delivers Act Two's "
        "porch confrontation drier and half a beat faster than Rafael expects, and triggers a sharp territorial "
        "snap from Rafael onstage, I stay seated in Row Four with empty pockets without feeding a single line "
        "reading and call evenly up to the apron: "
        '"Hold your ground, both of you, and do not apologize for breaking the groove. Rafael, you asked to read '
        'cold because you wanted a partner, not an echo track; Naomi, stay right on that worn white spike tape '
        'where Simone stood five weeks ago and tell us straight why you cut that breath before the porch line '
        'instead of letting it hang."'
    )
    script66 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Flat work-lights illuminate the painted porch sill and worn white spike tape at center mark. Naomi Delgado, thirty-one, dark wool coat folded neat over a folding chair, stands toe-to-toe with Rafael while Julian, Simone, Daniel, and Martha watch from Row Four.",
        "",
        "NAOMI",
        "Keep the keys in your coat, Martin. You never meant to drive north before sunrise.",
        "",
        "Rafael blinks half a second late, his usual three-count rhythm snapped short, and drops his script pages cleanly against his thigh.",
        "",
        "RAFAEL",
        f"""Hold up, Claire. Stop the clock. You stepped straight across my breath count before the porch threshold, Naomi. That beat sits three seconds wide in the prompt-book so the house hears the door lock. {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "fierce_generous_leadership -> bristling_territorial_jolt"}, "Naomi Delgado's drier, faster timing broke Rafael's ingrained porch cadence onstage")}""",
        "",
        "Naomi holds her exact stance on the faded white spike tape, script lowered calmly beside her hip, eyes crisp and amused.",
        "",
        "NAOMI",
        f"""Your breath count belongs to Simone, Rafael, not to Daniel's punctuation. Look at page sixty-one. There is a period after sunrise, not a fermata, and if I wait three seconds staring at your boots I am asking permission to leave my own kitchen. {sc("M", "person_or_agent", "npc_naomi", 50, {"location": "rehearsal_stage", "age": 31, "role": "equity_standby_finalist", "emotional": "cool_unflinching_craft_steel", "social_relational": "challenged_rafael_rhythm_without_flinching_or_imitating_simone"}, "Naomi Delgado stood her ground on the white spike tape, defending her independent read of Daniel's text")}""",
        "",
        "Martha leans sharply toward Julian in Row Four, whispering tight enough for Daniel to hear.",
        "",
        "MARTHA",
        "She just argued with our above-the-title co-lead three minutes into a callback. Tell her to take the standard blocking, Julian.",
        "",
        "Julian remains seated in Row Four with both hands resting open on the velvet seatback ahead of him.",
        "",
        "JULIAN",
        "Hold your ground, both of you, and do not apologize for breaking the groove. Rafael, you asked to read cold because you wanted a partner, not an echo track; Naomi, stay right on that worn white spike tape where Simone stood five weeks ago and tell us straight why you cut that breath before the porch line instead of letting it hang.",
        "",
        "Naomi glances down briefly at the scuffed white spike tape beneath her boots, then lifts clear, razor-sharp eyes to Row Four.",
        "",
        "NAOMI",
        "Because if she slows down there, she is still hoping Martin begs her to stay. When I say it dry and clean, Martin has to choose whether to block the doorway before his pride catches up. Play the silence after he moves, not before.",
        "",
        "Beside Julian, Simone leans forward with sudden bright stillness, resting her chin lightly on her knuckles.",
        "",
        "SIMONE",
        f"""Well. Listen to that, Rafael. She just found the exact knife under page sixty-one without watching me once. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "serene_luminous_sovereignty -> startled_electric_respect", "knowledge_gained": "Witnessed Naomi Delgado unlock an original, razor-edged timing choice on Act Two without copying Simone"}, "Simone recognized genuine sovereign craft in Naomi Delgado's audition clash with Rafael")}""",
        "",
        "Rafael stares at Naomi for two taut beats, then lets out one short, grudging laugh and raises his script pages back up.",
        "",
        "RAFAEL",
        "Alright, Chicago. Take it from the coat rack again. Do not expect me to stay polite if you run me into the sill.",
        "",
        "CLAIRE",
        "Clock rolling from sixty-one. Quiet in Row Four, Martha. Let them run.",
    ])

    beat66 = {
        "turn_metadata": {
            "beat_id": 66,
            "scene_title": "White Spike Tape, New Cadence",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-12-08T10:15:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 14 hours 35 minutes",
            "calendar_check": "Advances monotonically +1d 14h 35m across Monday dark day from Sunday Dec 6 19:40:00Z to Tuesday Dec 8 10:15:00Z mainstage callback.",
            "why_cut_here": "Delivers a sharp Season 1 Beat 1 callback on the worn white spike tape: Naomi Delgado refuses to imitate Simone, jolts Rafael into genuine territorial friction onstage, refuses to fold, and wins Simone's startled respect while testing Julian's non-Svengali discipline.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi Delgado wants to earn the standby role on her own artistic voice; Rafael wants his hard-won Act Two timing respected; Martha wants safe zero-friction compliance.",
                    "what_if_they_fail": "If Julian dictates Simone's cadence from Row Four, he reverts to Svengali puppeteering; if Rafael shuts Naomi out, St. Mark settles for a lifeless copycat in March.",
                    "why_now": "Final standby finalist on Tuesday morning's Equity clock before callbacks close.",
                },
                "value_charge_flip": "standby_audition: polite_imitation -> live_artistic_collision",
                "active_opposition_and_clock": "Rafael's territorial craft pride + Martha's box-office panic + Equity callback clock.",
                "someone_behaves_badly": "Rafael stops the audition cold onstage and snaps at Naomi Delgado for cutting across his established Cue Forty-Two breath count.",
            },
            "core_problem": "IS: Three polite standbys copied Simone safely while Naomi Delgado breaks the groove and provokes Rafael. SHOULD: Real ensemble theater survives casting changes through living peers, not carbon copies.",
            "pressure_and_dilemma": "Hiring Naomi risks real rehearsal friction and scares Martha's 92% winter nerves, while hiring an imitator hollows out the very honesty that won Robert Gallagher's rave.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Directly executes the ensemble-vetted Equity standby clause designed to honor Simone's Montreal leave without non-competes.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone sits in Row Four beside Julian as an equal peer, delighted rather than threatened by Naomi's fierce originality.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "Julian did not dictate a line reading and asked her directly for the logic of her cut",
                        "Simone respected her read openly from Row Four while Martha bristled",
                        "Rafael dropped his annoyance into competitive curiosity and asked to run page 61 again",
                    ],
                    "falsely_believes": [
                        "Julian might still try to force her into Simone's blocking once the contract is signed",
                    ],
                    "hides": [
                        "Real hunger for a Broadway standby chair that treats her as an actor rather than an understudy mannequin",
                    ],
                    "must_not_know": [
                        "The exact 92.0% lender covenant squeezing Martha's domestic bridge loan",
                    ],
                    "nested_tom": [
                        "Naomi believes Simone is genuinely rooting for a sharp peer rather than a flattering echo",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Naomi broke his autopilot cleanly without disrespecting Daniel's actual punctuation",
                        "Simone agreed with Naomi's reading from Row Four",
                    ],
                    "falsely_believes": [
                        "Adjusting to Naomi's sharper tempo will take only a couple of afternoon put-ins",
                    ],
                    "hides": [
                        "Brief wounded pride melting rapidly into genuine craft adrenaline",
                    ],
                    "must_not_know": [
                        "How soon Montreal schedule shifts will push Naomi's live debut forward",
                    ],
                    "nested_tom": [
                        "Rafael believes Naomi Delgado would keep him sharper through winter than any safe imitator",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Naomi Delgado unlocked a sharper, frostier angle on page 61 without copying a single inflection",
                        "Julian kept both hands off the floor and let the actors collide cleanly",
                    ],
                    "falsely_believes": [
                        "Martha will come around once she sees Naomi run the scene a second time",
                    ],
                    "hides": [
                        "Deep relief knowing the play she bled for will stay fiercely alive during her six weeks in Montreal",
                    ],
                    "must_not_know": [
                        "That Katrin Lindstrom is about to move Montreal camera tests up by ten days",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael is already half-convinced despite barking at Naomi two minutes ago",
                    ],
                },
            },
            "cause_and_effect": "Claire flagged Naomi Delgado's refusal to watch Simone's performance in Beat 65 -> Because of that, Naomi steps onto Beat 1's worn white spike tape and snaps Rafael's ingrained porch timing cold -> Irreversible consequence: the audition splits cleanly between Martha's fear of risk and the company's hunger for living craft.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Smiles warmly and welcomes Naomi's bold new choice immediately.",
                    "original_chosen_reaction": "Calls stop onstage, snaps over his breath count, then grudgingly laughs and challenges her to run it again without expecting politeness.",
                    "new_light_reframe": "Honors Rafael's real pride as an above-the-title co-lead while keeping his core artistic generosity alive.",
                    "voice_fingerprint_check": "Direct physical actor cadence ('Alright, Chicago. Do not expect me to stay polite if you run me into the sill').",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Apologizes nervously and offers to slow down to match the prompt-book.",
                    "original_chosen_reaction": "Points calmly to Daniel's actual period on page 61 and argues that delaying turns the character into someone begging permission.",
                    "new_light_reframe": "Establishes Naomi immediately as an intellectual equal to Julian, Daniel, and Simone.",
                    "voice_fingerprint_check": "Crisp, unsentimental Chicago stage precision ('There is a period after sunrise, not a fermata').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old directorial thrill sparked not by controlling the floor, but by watching two sovereign actors strike genuine flint on Beat 1's exact tape.",
                    "whole_life_pressure": "Martha's tight whisper at his elbow reminding him every artistic gamble carries a 92% winter bill.",
                    "sensory_perceptions": {
                        "sight": "Scuffed white spike tape beneath Naomi's black leather boots under flat work-lights.",
                        "hearing": "Rafael's dry laugh cutting through auditorium silence.",
                        "touch_and_kinesthetics": "Soft worn velvet of Row Three seatback steady beneath his palms.",
                        "smell": "Dusty theater velvet and winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on that exact white tape November 4 clicking brass just to break Simone's polish."],
                    "emotions": {
                        "surface_emotion": "calm_attentive_stillness",
                        "hidden_underlying_emotion": "electric_gratitude_seeing_craft_without_tricks",
                    },
                    "needs": ["Watch take two cleanly and hear everyone's blunt verdict afterward"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp self-possession honed across ten years of Chicago storefront and Off-Broadway rooms.",
                    "whole_life_pressure": "Her sublease in Astoria renews January 15; she turned down a six-month Boston regional offer to gamble on this callback.",
                    "sensory_perceptions": {
                        "sight": "Faded white spike tape flaking slightly along the dark floorboards; Simone leaning forward in Row Four.",
                        "hearing": "Claire calling clock rolling from the stage-right table.",
                        "touch_and_kinesthetics": "Crisp paper pages steady in her left hand; boots planted square.",
                        "smell": "Stage rosin and old radiator heat.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Walking out of a commercial Broadway understudy rehearsal in 2022 after an associate director timed her sighs with a stopwatch."],
                    "emotions": {
                        "surface_emotion": "cool_unbothered_focus",
                        "hidden_underlying_emotion": "sharp_adrenaline_realizing_this_room_actually_listens",
                    },
                    "needs": ["Hold her own ground on take two and prove she can anchor Act Two's silence"],
                    "intentions": "Meet Rafael's heat head-on from the coat rack without flinching half an inch.",
                    "internal_monologue": "He did not fold, and neither did the director. And the lead actress actually grinned when I cut her pause. Good. Let us see what he brings on take two.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Protective muscle memory from twenty-two performances opposite Simone suddenly jolted awake.",
                    "whole_life_pressure": "His mother wants to know if he can visit Newark Sunday evening after matinee.",
                    "sensory_perceptions": {
                        "sight": "Naomi standing square and motionless three feet closer than Simone usually takes the line.",
                        "hearing": "Simone's warm laugh echoing cleanly up from Row Four.",
                        "touch_and_kinesthetics": "Slight heat in his neck cooling into focused alertness.",
                        "smell": "Old painted clapboard and faint wool soap.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Running Act Two in Beat 11 under these exact harsh fluorescent lights when Simone first broke open."],
                    "emotions": {
                        "surface_emotion": "grudging_competitive_spark",
                        "hidden_underlying_emotion": "startled_relief_that_he_wont_spend_six_weeks_playing_opposite_a_ghost",
                    },
                    "needs": ["Test whether Naomi can catch his counter-beat when he stops pulling punches"],
                    "intentions": "Push back harder on take two and test her silence after he blocks the door.",
                    "internal_monologue": "Damn it, Simone is right. I was sliding into autopilot on that entrance. Let us see if Chicago holds her footing when I actually close the door.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Generous artistic clarity free of star jealousy because her own sovereignty is completely secure.",
                    "whole_life_pressure": "Her Montreal agent wants final approval on her March 20 flight hold by Friday.",
                    "sensory_perceptions": {
                        "sight": "Naomi's dark eyes locked squarely on Rafael across the painted porch sill.",
                        "hearing": "Martha's tight restless rustle two seats away.",
                        "touch_and_kinesthetics": "Cool brass armrest beneath her elbow.",
                        "smell": "Old theater plush and rain-damp coats.",
                        "taste": "Lemon tea.",
                    },
                    "triggered_memories": ["Standing on that same white tape five weeks ago daring Julian to treat her as an equal."],
                    "emotions": {
                        "surface_emotion": "bright_engaged_delight",
                        "hidden_underlying_emotion": "quiet_pride_seeing_julian_refuse_to_puppet_another_actress",
                    },
                    "needs": ["Make sure Martha does not scare the room into picking a bland clone"],
                    "intentions": "Watch take two closely and back Naomi openly in the green room if she lands the silence.",
                    "internal_monologue": "Look at Julian's hands resting open on the seatback. Five weeks ago he would have walked onstage to show her how to say it. Now he lets her fight Rafael herself.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Measured unsentimental vigilance preparing for tomorrow's Sloane Square conference.",
                    "whole_life_pressure": "Finishing voiceover pickups in Soho before meeting Tessa Byrne at Royal Court.",
                    "sensory_perceptions": {
                        "sight": "Her marked draft of the open-minutes rehearsal charter spread beside a cold espresso in Chelsea.",
                        "hearing": "Buses humming damply along Sloane Square outside.",
                        "touch_and_kinesthetics": "Heavy fountain pen underlining Clause Four on paper.",
                        "smell": "Rainwater and roasted coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Walking out of the Donmar loft in 2023 swearing no young actor would sit through private closed-door conditioning again."],
                    "emotions": {
                        "surface_emotion": "cool_methodical_determination",
                        "hidden_underlying_emotion": "cautious_hope_that_this_charter_sets_a_real_london_precedent",
                    },
                    "needs": ["Finalize every open-minutes safeguard before Wednesday's 2 PM New York call"],
                    "intentions": "Add a mandatory Equity verification exhibit for File 44-B to tomorrow's agenda with Tessa Byrne.",
                    "internal_monologue": "Alistair Finch already took two Royal Court trustees to lunch at the Ivy. Tomorrow we put Julian's past on the table in ink before Alistair can whisper it.",
                    "offscreen_activity": "Meets Tessa Byrne in Chelsea to finalize Clause Four of the Royal Court open-minutes charter and adds Actors' Equity File 44-B verification as Exhibit A.",
                },
            ],
        },
        "screenplay_beat": {"script": script66},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado just electrified Act Two's callback by challenging Rafael's cadence head-on, delighting Simone while alarming Martha's 92% winter nerves.",
            "prompt": "Step forward sixty-five minutes to 11:20 AM in St. Mark's green room to settle the standby choice with Martha, Rafael, Simone, Daniel, Claire, and Naomi—and lock the Standby Sovereignty Clause.",
        },
    }

    # =========================================================================
    # BEAT 67: Tue Dec 8, 2026 - 11:20:00Z (+1 hour 5 minutes)
    # St. Mark Green Room, immediately post-callbacks.
    # Plants NEW TRIGGER #1: trg_standby_sovereignty_clause!
    # Martha wants safe finalist #2; Simone & Rafael back Naomi; Julian locks
    # the Standby Sovereignty & Tempo Protocol (no Row Ten micromanagement,
    # Guild text locked, January preview matinee bound to Martha's 92.0% floor).
    # =========================================================================
    p67 = (
        "I step forward sixty-five minutes past an electric second take to Tuesday at 11:20 AM inside St. Mark's "
        "green room with Martha, Rafael, Simone, Daniel, Claire, and Naomi Delgado waiting just across the threshold "
        "once Martha argues hard for finalist number two's polished imitation of Simone. Inviting Naomi directly into "
        "the room so nobody writes her contract terms behind closed doors, I lay down a clean, binding craft compact "
        "for Claire to log beside Martha's winter ledger: "
        '"Hire a carbon copy and every ticket buyer in January will feel the glass between them and the porch, '
        'Martha. Naomi takes the Equity standby chair under a formal Standby Sovereignty Clause logged by Claire: '
        'she owns her own breath timing and subtext in put-ins and her scheduled January preview showcase matinee '
        'with zero Row Ten line-feeding from me, bound strictly to Daniel\'s Guild text and Rafael\'s three-count '
        'threshold. And to protect your domestic bridge cleanly, if our January showcase week drops below ninety-two '
        'percent capacity or if I slip back into directive micromanagement onstage, Martha keeps full authority to '
        'recast before March. Look me in the eye, Naomi: are those fair terms?"'
    )
    script67 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - LATE MORNING",
        "",
        "Martha taps finalist number two's headshot against the table while Rafael leans against the brick beside Simone and Daniel. Julian opens the hallway door cleanly, gesturing Naomi Delgado inside as Claire uncorks her black log pen.",
        "",
        "MARTHA",
        "Candidate two copied Simone's Act Two pitch down to the half-second, Julian. Zero surprises for Tuesday subscribers, zero chance Rafael trips in March, and zero headache on my ninety-two-percent bridge covenant.",
        "",
        "SIMONE",
        "Candidate two also sounded like a polite museum guide reciting my work, Martha. Hire a copy and Robert Gallagher's readers smell a placeholder from Row Twelve. Naomi shook Rafael awake in ninety seconds.",
        "",
        "RAFAEL",
        "She is going to drive me half-crazy in put-ins, Martha, and I still want her across that porch from me. The second take felt like opening week again.",
        "",
        "JULIAN",
        f"""Hire a carbon copy and every ticket buyer in January will feel the glass between them and the porch, Martha. Naomi takes the Equity standby chair under a formal Standby Sovereignty Clause logged by Claire: she owns her own breath timing and subtext in put-ins and her scheduled January preview showcase matinee with zero Row Ten line-feeding from me, bound strictly to Daniel's Guild text and Rafael's three-count threshold. And to protect your domestic bridge cleanly, if our January showcase week drops below ninety-two percent capacity or if I slip back into directive micromanagement onstage, Martha keeps full authority to recast before March. Look me in the eye, Naomi: are those fair terms? {sc("N", "rule_or_effect", "trg_standby_sovereignty_clause", 75, {"name": "The Standby Sovereignty & Tempo Protocol", "activation_status": "active", "condition": "Grants Equity standby Naomi Delgado full artistic authorship of her own breath timing and subtext during St. Mark put-in rehearsals and her scheduled January preview showcase matinee with zero Row Ten micromanagement from Julian, bound strictly to Daniel's Guild text and Rafael's three-count porch threshold; if January showcase week drops below 92.0% capacity OR Julian slips into directive micromanagement during put-ins, Martha regains unilateral authority to recast before Simone's March Montreal leave.", "exceptions": ["Medical vocal emergencies", "Claire's safety-stop booth calls", "Unanimous written adjustment signed by Rafael, Naomi, Simone, and Daniel"], "hard_invariants": ["Forbids treating a standby actress as a carbon-copy puppet while holding St. Mark's lean 92% winter floor strictly accountable to live audience response"], "intensity_driver": "standby_craft_autonomy_vs_92pct_winter_bridge_floor", "cooldown_or_timer_hours": 168.0}, "Julian locked the Standby Sovereignty Clause openly in front of the full company and Naomi Delgado", trigger_id="trg_standby_sovereignty_clause", targets=["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"])}""",
        "",
        "Naomi reads every face around the green room slowly, landing last on Martha's sharp stare, then offers one dry, grounded nod.",
        "",
        "NAOMI",
        f"""Zero stopwatch coaching, full ownership of my timing, and a live ninety-two-percent scoreboard I can see in daylight instead of whispers behind my back? I can live with honest math, Martha. Just make sure you put my actual name on the lobby board when I go on, not an apology slip. {sc("M", "person_or_agent", "npc_naomi", 50, {"role": "st_mark_equity_standby", "emotional": "cool_unflinching_craft_steel -> sharp_committed_pride", "social_relational": "accepted_st_mark_standby_chair_under_sovereignty_clause", "knowledge_gained": "Learned Martha's 92.0% winter capacity floor directly and accepted accountability under the Standby Sovereignty Clause"}, "Naomi Delgado accepted St. Mark's Equity standby contract on transparent adult terms")}""",
        "",
        "Martha studies Naomi for three quiet seconds, then pulls her fountain pen and signs the bottom of Claire's Equity offer memo with one brisk stroke.",
        "",
        "MARTHA",
        f"""Done. Put-ins start Thursday at one-thirty PM, Naomi. Prove Simone right and keep my theater above ninety-two percent, and I will print your name in two-inch letters myself. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "taut_winter_edge -> grudging_pragmatic_respect"}, "Martha signed Naomi Delgado's Equity standby offer under the 92% accountability safeguard")}""",
        "",
        "DANIEL",
        "Welcome to Forty-Fourth Street, Naomi. Never change a comma on page sixty-one and we will get along beautifully.",
        "",
        "CLAIRE",
        "Standby Sovereignty Clause logged at eleven-twenty-four AM. Equity contract routes to Greg Okafor's desk before lunch.",
    ])

    beat67 = {
        "turn_metadata": {
            "beat_id": 67,
            "scene_title": "The Standby Sovereignty Clause",
            "location_id": "green_room",
            "in_world_timestamp": "2026-12-08T11:20:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h 5m from Tuesday Dec 8 10:15:00Z mainstage callback to Tuesday Dec 8 11:20:00Z green room.",
            "why_cut_here": "Plants Season 2's first new intricate conditional trigger (trg_standby_sovereignty_clause), reconciling Simone and Rafael's craft insistence with Martha's genuine 92% winter survival math while bringing Naomi Delgado directly into the room as an adult equal.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Simone, and Rafael want Martha to hire Naomi Delgado; Martha wants hard financial protection for her 92% bridge; Naomi wants full craft autonomy without backroom strings.",
                    "what_if_they_fail": "Hiring candidate two hollows out the play; hiring Naomi without a clear safeguard leaves Martha exposed to winter default or triggers covert interference.",
                    "why_now": "Equity callback offers must go out before noon Tuesday so put-ins start Thursday.",
                },
                "value_charge_flip": "standby_contract: producer_vs_ensemble_deadlock -> signed_accountable_covenant",
                "active_opposition_and_clock": "92.0% January winter bridge covenant + Martha's unilateral recast clause + Thursday 1:30 PM put-in start.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Martha fears artistic unpredictability will dip winter gross below 92%; Naomi refuses to act as a marionette. SHOULD: Craft autonomy and box-office accountability must stand together in daylight.",
            "pressure_and_dilemma": "Julian explicitly binds himself too: if he slips into directive Row Ten micromanagement during put-ins, Martha regains unilateral recast authority.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Completes the casting step of St. Mark's open-door standby commitment without infringing Simone's Montreal film leave.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Reinforced indirectly as Julian protects Naomi's autonomy openly without star-hierarchy games.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Newly planted and active; binds Julian's hands-off discipline, Naomi's breath sovereignty, Daniel's Guild text, and Martha's 92.0% winter floor.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "She is officially St. Mark's Equity standby under the Standby Sovereignty Clause starting Thursday 1:30 PM",
                        "Martha's 92.0% winter floor and Julian's anti-micromanagement clause are both logged openly",
                    ],
                    "falsely_believes": [
                        "She has a full three months until late March before stepping onto the porch before a paying Broadway house",
                    ],
                    "hides": [
                        "Quiet fierce thrill that she did not have to shrink herself to land a Broadway contract",
                    ],
                    "must_not_know": [
                        "That a December nor'easter and vocal fatigue will put her onstage three weeks early",
                    ],
                    "nested_tom": [
                        "Naomi believes Martha respects blunt math far more than flattery",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Naomi Delgado accepted clear 92% accountability without blinking",
                        "Rafael and Simone are both genuinely energized by the choice",
                    ],
                    "falsely_believes": [
                        "Naomi's first live paying audience won't arrive until late January's scheduled showcase matinee",
                    ],
                    "hides": [
                        "Grudging admiration for Naomi's refusal to accept an apology slip on the lobby board",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm still receives St. Mark's weekly gross percentages under Paragraph 7 accounting",
                    ],
                    "nested_tom": [
                        "Martha believes putting Julian's restraint into the clause keeps him honest during put-ins",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Naomi is officially his standby partner starting Thursday afternoon",
                        "He has to stay sharp without dictating Simone's old grooves to her",
                    ],
                    "falsely_believes": [
                        "Thursday's first put-in will click as easily as today's second audition take",
                    ],
                    "hides": [
                        "Genuine excitement that Act Two feels dangerous again",
                    ],
                    "must_not_know": [
                        "How hard recalibrating blocking geometry with two totally different partners will test his stamina",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone is genuinely relieved to hand her porch over to an equal",
                    ],
                },
            },
            "cause_and_effect": "Naomi Delgado's electric callback divided Martha's caution from the cast's craft instincts in Beat 66 -> Because of that, Julian invites Naomi directly into the room and locks trg_standby_sovereignty_clause balancing full breath autonomy with Martha's 92% bridge floor -> Irreversible consequence: Naomi signs on as St. Mark's Equity standby with put-ins starting Thursday at 1:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Thanks everyone profusely and promises to live up to Simone's legacy.",
                    "original_chosen_reaction": "Accepts the 92% scoreboard cleanly and immediately demands her actual name on the lobby board instead of an apology slip.",
                    "new_light_reframe": "Turns a standby hiring into an adult peer negotiation with instant mutual respect.",
                    "voice_fingerprint_check": "Unsentimental working-actor pride ('honest math', 'not an apology slip').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Grumbles resentfully and gets overruled by Julian.",
                    "original_chosen_reaction": "Sizes Naomi up for three seconds, signs decisively, and promises two-inch letters if Naomi holds 92%.",
                    "new_light_reframe": "Shows Martha respects backbone once financial accountability is written down in ink.",
                    "voice_fingerprint_check": "Crisp Broadway commercial directness ('print your name in two-inch letters myself').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unhurried satisfaction seeing a conditional rule built to protect freedom rather than compel compliance.",
                    "whole_life_pressure": "Tomorrow at 2 PM brings Tessa Byrne and Hannah Doyle on the London wire.",
                    "sensory_perceptions": {
                        "sight": "Martha's crisp dark ink drying at the foot of Claire's Equity memo.",
                        "hearing": "Daniel's dry joke about page sixty-one commas.",
                        "touch_and_kinesthetics": "Warm brick wall at his shoulder, relaxed posture.",
                        "smell": "Coffee and crisp copy paper.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Logging the Three-Count Porch Threshold Pact aloud in Beat 18 and watching the room come alive."],
                    "emotions": {
                        "surface_emotion": "grounded_decisive_calm",
                        "hidden_underlying_emotion": "quiet_pride_in_his_ensemble_maturity",
                    },
                    "needs": ["Prepare cleanly with Daniel for tomorrow's Royal Court conference"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Calm working-actor vigilance checking every clause for hidden deference traps.",
                    "whole_life_pressure": "She needs to call her Boston regional casting agent by 1 PM to decline the tour cleanly.",
                    "sensory_perceptions": {
                        "sight": "Claire sliding the signed Equity offer sheet cleanly across the green-room table.",
                        "hearing": "Martha's blunt promise of two-inch lobby letters.",
                        "touch_and_kinesthetics": "Solid wood chair back under her palm.",
                        "smell": "Fresh ink and faint lemon tea from Simone's mug.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing outside Chicago's Steppenwolf stage door at twenty-four waiting for her first union card."],
                    "emotions": {
                        "surface_emotion": "dry_composed_readiness",
                        "hidden_underlying_emotion": "fierce_quiet_joy_at_earning_a_real_seat_at_the_table",
                    },
                    "needs": ["Study Daniel's Guild run script cold before Thursday 1:30 PM put-in"],
                    "intentions": "Take the stamped script copy from Claire and prepare to meet Rafael on equal footing Thursday.",
                    "internal_monologue": "No whispering, no apology slips, and the director put his own leash into the contract too. Now I just have to earn ninety-two percent on my feet.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Practical Broadway instinct pivoting from resistance to full execution once her floor is protected.",
                    "whole_life_pressure": "Tuesday evening curtain is eight hours away and snow-slush rush tickets need pushing.",
                    "sensory_perceptions": {
                        "sight": "Naomi meeting her stare without dropping her chin an inch.",
                        "hearing": "Claire logging the exact 11:24 AM timestamp.",
                        "touch_and_kinesthetics": "Warm pen cap snapping shut neatly.",
                        "smell": "Paper and coffee.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Hiring an unknown understudy in 2011 who ended up saving an entire winter season."],
                    "emotions": {
                        "surface_emotion": "brisk_businesslike_resolve",
                        "hidden_underlying_emotion": "guarded_hope_that_naomi_really_is_lightning_in_a_bottle",
                    },
                    "needs": ["Watch Thursday's put-in closely and manage Wednesday's Royal Court call"],
                    "intentions": "Send Greg Okafor's office the clean Equity filing and check afternoon box-office sales.",
                    "internal_monologue": "At least she has a spine. If she holds Rafael's fire in January without losing my Tuesday matinee ladies, Julian just bought us our spring.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm unburdened relief knowing she can honor Montreal without leaving Rafael adrift.",
                    "whole_life_pressure": "Evening vocal warm-up and call at 7 PM.",
                    "sensory_perceptions": {
                        "sight": "Naomi folding the Equity memo neatly into her wool coat pocket.",
                        "hearing": "Rafael's easy laugh beside the brick wall.",
                        "touch_and_kinesthetics": "Warm ceramic mug between her fingers.",
                        "smell": "Chamomile tea and stage pine.",
                        "taste": "Honey.",
                    },
                    "triggered_memories": ["Reading Martha's six-month non-compete two weeks ago and refusing to be caged."],
                    "emotions": {
                        "surface_emotion": "warm_generous_satisfaction",
                        "hidden_underlying_emotion": "quiet_awareness_that_sharing_her_role_with_an_equal_feels_strangely_liberating",
                    },
                    "needs": ["Keep St. Mark glowing through December while preparing cleanly for Montreal"],
                    "intentions": "Step out for lunch and let Naomi and Rafael own Thursday's put-in without hovering.",
                    "internal_monologue": "She is not a shadow and she is not a threat. She is an actress who belongs on that porch. Thank God we fought Martha on Saturday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Steady union diligence overseeing clean Broadway filings.",
                    "whole_life_pressure": "Two off-Broadway grievance hearings before 4 PM.",
                    "sensory_perceptions": {
                        "sight": "Claire's 11:30 AM Equity standby filing arriving cleanly in his West 46th Street inbox.",
                        "hearing": "Union hallway phones ringing.",
                        "touch_and_kinesthetics": "Sturdy metal filing key resting beside File 44-B's ledger index.",
                        "smell": "Office toner and radiator dust.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Sitting in Row Six with Denise on Opening Night watching Julian keep every promise."],
                    "emotions": {
                        "surface_emotion": "crisp_professional_approval",
                        "hidden_underlying_emotion": "quiet_respect_for_st_mark_open_standby_rider",
                    },
                    "needs": ["Certify Naomi Delgado's standby rider cleanly"],
                    "intentions": "Sign off on the Equity rider and note File 44-B remains archived untouched.",
                    "internal_monologue": "A Broadway director writing an anti-micromanagement clause against himself into an Equity standby rider. Never thought I would stamp one of those.",
                    "offscreen_activity": "Receives Claire's Equity standby rider for Naomi Delgado at Actors' Equity headquarters and begins processing standard certification.",
                },
            ],
        },
        "screenplay_beat": {"script": script67},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado is locked as St. Mark's standby under trg_standby_sovereignty_clause, with put-ins beginning Thursday; tomorrow afternoon brings Tessa Byrne and Hannah Doyle live from Sloane Square.",
            "prompt": "Fast-forward twenty-six hours and forty minutes to Wednesday at 2:00 PM in St. Mark's mezzanine lounge for the transatlantic Royal Court conference with Tessa Byrne and Hannah Doyle.",
        },
    }

    # =========================================================================
    # BEAT 68: Wed Dec 9, 2026 - 14:00:00Z (+1 day 2 hours 40 minutes)
    # St. Mark Mezzanine Lounge, transatlantic video conference with London.
    # Introduces Tessa Byrne (46, Royal Court) onscreen alongside Hannah Doyle.
    # Hannah still refuses cheap absolution for 2023 London, demands official
    # Equity File 44-B verification (Beat 42 callback!) + open-minutes charter,
    # and warns Alistair Finch already dined with two Royal Court trustees!
    # =========================================================================
    p68 = (
        "I jump ahead twenty-six hours and forty minutes to Wednesday afternoon, December 9, at 2:00 PM around the "
        "walnut table in St. Mark's mezzanine lounge beside Daniel and Martha as Daniel's laptop connects live to "
        "Sloane Square in London, framing Royal Court artistic director Tessa Byrne beside Hannah Doyle in a sunlit "
        "brick office. When Hannah makes clear that November's rave does not erase London twenty-twenty-three and "
        "Tessa warns that Alistair Finch already dined with two Royal Court trustees to pitch his rival West End "
        "transfer as the clean alternative, I meet Hannah's unblinking gaze straight through the camera without "
        "defensiveness or flattery: "
        '"I am not asking Royal Court to sweep twenty-twenty-three under the carpet, Hannah, and I am not asking '
        'you to vouch for my character. Send over your open-minutes rehearsal charter today: zero closed-door actor '
        'sessions, every note logged on daily company minutes, and I will ask Greg Okafor personally for a certified '
        'Actors\' Equity copy of File Forty-Four-B to attach as Exhibit A for your board. Put the whole record in '
        'daylight before Alistair Finch finishes his next lunch with your trustees."'
    )
    script68 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "Afternoon light crosses the walnut table. On Daniel's wide laptop screen, Tessa Byrne, forty-six, silver-streaked hair pinned back crisp over a dark navy knit, sits beside Hannah Doyle inside Royal Court's Sloane Square office.",
        "",
        "TESSA (ON SCREEN)",
        f"""Let us skip the transatlantic compliments, Julian and Daniel. I read Gallagher's review, I read Daniel's Guild script, and I want The Glass Porch on our downstairs stage next spring. Even better, Daniel, your agent whispered you already have eighteen fresh yellow pages of something new called Winter Quarters. {sc("M", "person_or_agent", "npc_tessa", 50, {"location": "royal_court_london", "age": 46, "role": "royal_court_artistic_director", "emotional": "crisp_unsentimental_command", "knowledge_gained": "Opened formal Spring 2027 Royal Court transfer negotiations with Julian, Daniel, and Martha while flagging Daniel's 18 pages of Winter Quarters"}, "Tessa Byrne opened Sloane Square negotiations briskly, signaling interest in both The Glass Porch and Winter Quarters")}""",
        "Here is our real clock: my board votes on spring slots in ten days. Last Thursday Alistair Finch took two of my trustees to lunch at the Ivy, pushing Arthur Lindholm's play The Harbour Lease as the hassle-free West End alternative while asking polite questions about your 2023 Donmar walkout.",
        "",
        "Hannah Doyle leans slightly into frame, expression cool, direct, and utterly unsoftened.",
        "",
        "HANNAH (ON SCREEN)",
        f"""Which brings us to my chair, Julian. I told Robert Gallagher the truth in New York because Simone earned that stage, not because we are friends now. You still cost me a year of my voice in twenty-twenty-three, and I will not put my signature on a Royal Court transfer unless the rules sit in permanent ink before your plane lands at Heathrow. {sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "clear_settled_dignity -> exacting_institutional_rigor", "social_relational": "refused_cheap_absolution_while_demanding_binding_london_charter"}, "Hannah Doyle held firm against cheap absolution while dictating hard institutional prerequisites for London")}""",
        "",
        "JULIAN",
        "I am not asking Royal Court to sweep twenty-twenty-three under the carpet, Hannah, and I am not asking you to vouch for my character. Send over your open-minutes rehearsal charter today: zero closed-door actor sessions, every note logged on daily company minutes, and I will ask Greg Okafor personally for a certified Actors' Equity copy of File Forty-Four-B to attach as Exhibit A for your board. Put the whole record in daylight before Alistair Finch finishes his next lunch with your trustees.",
        "",
        "Tessa Byrne lets out one dry, startled bark of British approval, glancing sideways at Hannah.",
        "",
        "TESSA (ON SCREEN)",
        "Well. Alistair predicted you would demand a quiet non-disparagement letter and blame the press. Putting File Forty-Four-B straight into the board packet cuts his lunch gossip off at the knees.",
        "",
        "HANNAH (ON SCREEN)",
        "Good. Then add a signed two-page Donmar disclosure memorandum in your own hand, Julian, with zero lawyer varnish. Send it with Equity's stamp by Saturday morning so Tessa can circulate it before Finch books another table.",
        "",
        "MARTHA",
        "Wait one minute, Tessa. We hold a ninety-two-percent winter floor in New York right now and Simone flies to Montreal in late March. If Julian signs this London charter Saturday, how soon does your board expect him across the ocean?",
        "",
        "TESSA (ON SCREEN)",
        "Board ratification sits Monday the twenty-first, Martha. If Finch keeps lobbying my trustees, I may need Julian in London for four days right before Christmas. Decide cleanly whether you want Sloane Square or Mayfair, because Alistair is not sitting idle.",
    ])

    beat68 = {
        "turn_metadata": {
            "beat_id": 68,
            "scene_title": "Sloane Square on the Wire",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-09T14:00:00Z",
            "in_world_day_label": "Wednesday, Dec 9, 2026 | 2:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 40 minutes",
            "calendar_check": "Advances monotonically +1d 2h 40m from Tuesday Dec 8 11:20:00Z green room to Wednesday Dec 9 14:00:00Z mezzanine transatlantic call.",
            "why_cut_here": "Introduces Tessa Byrne live, reaffirms Hannah Doyle's zero-cheap-absolution stance, invokes Season 1 Beat 42's File 44-B Equity receipt as Exhibit A, and puts a hard 10-day board vote and pre-Christmas London trip directly onto the calendar opposite Alistair Finch's trustee lobbying.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa Byrne wants Julian and Daniel's London work under an unassailable board packet; Hannah wants documented accountability without absolving 2023; Martha wants London not to cannibalize St. Mark's winter floor.",
                    "what_if_they_fail": "Alistair Finch's trustee whisper campaign freezes Royal Court's board vote and hands Spring 2027 London completely to Arthur Lindholm's syndicate.",
                    "why_now": "Royal Court's board votes in ten days and Finch already dined with two trustees.",
                },
                "value_charge_flip": "royal_court_invitation: warm_prospect -> 10_day_institutional_gauntlet",
                "active_opposition_and_clock": "Alistair Finch lobbying Royal Court trustees + 10-day board vote + Saturday morning Exhibit A deadline + potential Dec 21 London flight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Finch is weaponizing Julian's real 2023 London history privately with Royal Court trustees while St. Mark's winter calendar leaves zero slack. SHOULD: Transparency in daylight must defeat Mayfair backroom lobbying without wrecking New York.",
            "pressure_and_dilemma": "Attaching File 44-B and a blunt 2023 Donmar confession strips away Julian's last shred of mystique forever, AND Tessa's Monday Dec 21 London board summons threatens to slice straight through Julian and Simone's holiday parity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Enters active formal negotiation with Tessa Byrne and Hannah Doyle against Finch's Ivy lunch lobbying.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Martha cites her 92% winter floor as tension builds toward tomorrow's first put-in rehearsal with Naomi Delgado.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Tessa's potential Dec 21 London trip plants the first direct calendar collision with Julian and Simone's personal solstice week.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Julian voluntarily offered Actors' Equity's certified File 44-B archive letter and an unvarnished 2023 Donmar memo",
                        "Alistair Finch already lobbied two Royal Court trustees at the Ivy last Thursday",
                        "Daniel has eighteen fresh yellow pages of a new play called Winter Quarters",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm has no remaining legal claim over UK stage rights to The Glass Porch",
                    ],
                    "hides": [
                        "Growing conviction she should fly to New York unannounced next week to witness Julian's room firsthand before Monday's vote",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is flying to Manhattan tomorrow morning to pitch Julian directly in the service corridor",
                    ],
                    "nested_tom": [
                        "Tessa believes Hannah Doyle was genuinely surprised by Julian offering File 44-B without lawyer spin",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Julian refused to ask for personal absolution and agreed to put 2023 London in permanent ink for the board",
                        "Saturday morning is the deadline for Equity File 44-B and the signed Donmar disclosure memo",
                    ],
                    "falsely_believes": [
                        "Julian will never consider returning to London with her onstage rather than merely as charter observer",
                    ],
                    "hides": [
                        "Quiet respect for a man who finally stopped negotiating around his own scar",
                    ],
                    "must_not_know": [
                        "What Daniel's eighteen yellow pages of Winter Quarters are actually about",
                    ],
                    "nested_tom": [
                        "Hannah believes Finch misjudged Julian by assuming he would hide behind a non-disparagement letter",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Tessa Byrne may need Julian in London for four days starting Monday Dec 21",
                        "Alistair Finch is actively lobbying Royal Court trustees against St. Mark",
                    ],
                    "falsely_believes": [
                        "Finch's battle stays strictly inside London boardrooms",
                    ],
                    "hides": [
                        "Sharp resentment at the thought of Julian flying to Heathrow right before Christmas while midweek advance sits at 92.8%",
                    ],
                    "must_not_know": [
                        "That Finch is landing at JFK tomorrow morning",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel's agent leaked Winter Quarters to Tessa Byrne intentionally to widen London leverage",
                    ],
                },
            },
            "cause_and_effect": "Daniel confirmed Wednesday's London wire in Beat 65 -> Because of that, Tessa Byrne and Hannah Doyle lay down the 10-day board clock, expose Finch's Ivy trustee lunch, and demand File 44-B plus an unvarnished 2023 Donmar memo by Saturday -> Irreversible consequence: Julian commits to total public accountability in London while facing a potential pre-Christmas flight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Softens warmly now that Julian proved himself in New York.",
                    "original_chosen_reaction": "States bluntly that they are not friends, 2023 still cost her a year of her voice, and demands his own unvarnished two-page confession by Saturday.",
                    "new_light_reframe": "Preserves Season 1's moral weight completely; past harm stays real even alongside real growth.",
                    "voice_fingerprint_check": "Cool, unforgiving Dublin/London precision ('zero lawyer varnish').",
                },
                {
                    "character_id": "npc_tessa",
                    "obvious_cliche_reaction": "Acts like a starry-eyed British fan praising Broadway genius.",
                    "original_chosen_reaction": "Skips compliments, reveals Finch's Ivy lunch immediately, and treats File 44-B as surgical board ammunition.",
                    "new_light_reframe": "Makes Royal Court feel like an authentic, unsentimental institutional powerhouse.",
                    "voice_fingerprint_check": "Brisk London artistic-director wit ('cuts his lunch gossip off at the knees').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steadiness realizing owning 2023 in ink feels lighter than hiding behind mystique ever did.",
                    "whole_life_pressure": "Tomorrow brings Naomi Delgado's first real put-in on the porch AND asking Greg Okafor for File 44-B's certified stamp.",
                    "sensory_perceptions": {
                        "sight": "Hannah's clear, unsoftened face beside Tessa Byrne on Daniel's glowing laptop screen.",
                        "hearing": "Slight transatlantic audio crispness carrying Tessa's London cadence across the walnut table.",
                        "touch_and_kinesthetics": "Flat cool table grain under his fingertips.",
                        "smell": "Dry radiator warmth and roasted coffee.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Sliding Greg Okafor's original File 44-B receipt across a Ninth Avenue saucer for Hannah three weeks ago."],
                    "emotions": {
                        "surface_emotion": "composed_unvarnished_candor",
                        "hidden_underlying_emotion": "sharp_awareness_that_december_21_in_london_will_test_grove_street",
                    },
                    "needs": ["Secure File 44-B verification from Greg Okafor and hold Thursday's put-in completely hands-off"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned institutional radar scanning for whether Julian's candor holds when nobody is applauding.",
                    "whole_life_pressure": "Royal Court's Arts Council grant review sits on her desk right behind the laptop.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting utterly still on screen beside a visibly tense Broadway producer.",
                        "hearing": "Martha's sharp question about December 21 schedules.",
                        "touch_and_kinesthetics": "Warm china teacup beside her right elbow.",
                        "smell": "Damp Sloane Square brick and tea.",
                        "taste": "Strong Yorkshire tea.",
                    },
                    "triggered_memories": ["Fighting two Mayfair board members in 2021 to keep an uncompromising playwright downstairs."],
                    "emotions": {
                        "surface_emotion": "brisk_institutional_clarity",
                        "hidden_underlying_emotion": "keen_respect_paired_with_wanting_to_see_st_mark_live_with_her_own_eyes",
                    },
                    "needs": ["Receive Julian's unvarnished memo and Equity exhibit by Saturday morning"],
                    "intentions": "Send the Open-Minutes Charter text tonight and quietly check next week's flights to JFK.",
                    "internal_monologue": "He did not blink once when Hannah named 2023. If that rehearsal room in New York matches his nerve, Finch is going to regret booking lunch at the Ivy.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable self-respect refusing to let London turn her scar into either Finch's weapon or Julian's redemption arc.",
                    "whole_life_pressure": "Rehearsals for a BBC radio play start Monday morning in Portland Place.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands resting visible on the walnut table across an ocean.",
                        "hearing": "Julian naming File Forty-Four-B voluntarily before she even asked for it.",
                        "touch_and_kinesthetics": "Cool paper edge of her printed charter draft beneath her fingers.",
                        "smell": "Old Sloane Square wood paneling.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Paying for her own yellow cab outside St. Mark rather than sitting in Arthur Lindholm's idling town car."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_resolve",
                        "hidden_underlying_emotion": "quiet_certainty_that_open_minutes_will_actually_protect_the_next_cast",
                    },
                    "needs": ["Hold Julian strictly to ink rather than verbal promises"],
                    "intentions": "Review every word of his Saturday disclosure memo personally before Monday's board packet closes.",
                    "internal_monologue": "He offered File Forty-Four-B before I even brought it up. Good. Still, ink first, Julian. Always ink first.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp creative focus noting Tessa Byrne caught wind of Winter Quarters already.",
                    "whole_life_pressure": "His sister asked him to dinner tonight in Brooklyn.",
                    "sensory_perceptions": {
                        "sight": "Martha's tight sideways glance when Tessa mentioned Winter Quarters.",
                        "hearing": "Tessa's crisp British voice naming his new title cleanly.",
                        "touch_and_kinesthetics": "Warm laptop rim near his palm.",
                        "smell": "Mezzanine walnut polish and coffee.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Placing two yellow pages onto Row Four Seat One purely to see if Julian still wanted to build honest theater."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_poise",
                        "hidden_underlying_emotion": "deep_satisfaction_seeing_julian_stand_unarmed_before_hannah",
                    },
                    "needs": ["Keep St. Mark stable while preparing for Saturday's charter signing"],
                    "intentions": "Back Julian's File 44-B disclosure and stay sharp for tomorrow's first put-in with Naomi.",
                    "internal_monologue": "Look at how fast Tessa's ear picked up Winter Quarters. Better keep those eighteen pages locked tight until Martha gets through January.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Laser-sharp rehearsal prep dissecting Daniel's Guild script line by line.",
                    "whole_life_pressure": "Just declined the Boston regional tour politely by phone, burning her safety net cleanly.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter marks mapping Rafael's cues across her Astoria kitchen table.",
                        "hearing": "The N train rumbling two avenues over.",
                        "touch_and_kinesthetics": "Sharp pencil tapping neatly against her margin notes.",
                        "smell": "Black tea and toasted rye.",
                        "taste": "Rye bread.",
                    },
                    "triggered_memories": ["Rafael telling her not to expect politeness if she ran him into the sill."],
                    "emotions": {
                        "surface_emotion": "methodical_focused_drive",
                        "hidden_underlying_emotion": "fierce_determination_to_make_thursday_put_in_unforgettable",
                    },
                    "needs": ["Arrive off-book on Act Two tomorrow at 1:30 PM"],
                    "intentions": "Map a diagonal counter-move past the porch sill that protects Daniel's three-count silence on her own rhythm.",
                    "internal_monologue": "Boston is declined. No net left. Tomorrow at one-thirty I show Rafael and Martha what happens when the porch stops feeling polite.",
                    "offscreen_activity": "Declines the Boston regional tour and drills Act Two off-book at her Astoria kitchen table ahead of Thursday's 1:30 PM put-in.",
                },
            ],
        },
        "screenplay_beat": {"script": script68},
        "player_handoff": {
            "active_dilemma": "Tessa Byrne and Hannah Doyle set a Saturday morning deadline for Equity File 44-B and an unvarnished 2023 Donmar memo ahead of a 10-day Royal Court board vote opposite Alistair Finch's trustee lobbying.",
            "prompt": "Step forward twenty-three hours and thirty minutes to Thursday at 1:30 PM on St. Mark's mainstage for Naomi Delgado's first official put-in rehearsal opposite Rafael.",
        },
    }

    return [(p65, beat65), (p66, beat66), (p67, beat67), (p68, beat68)]


def build_chunk_07_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 69-72: Put-In Friction, Alistair Finch at the Freight Elevator, Company Transparency & Montreal Compression, Royal Court Open-Minutes Charter."""

    # =========================================================================
    # BEAT 69: Thu Dec 10, 2026 - 13:30:00Z (+23 hours 30 minutes)
    # St. Mark Mainstage, First Official Put-In Rehearsal (Naomi & Rafael).
    # First live stress test of trg_standby_sovereignty_clause!
    # Naomi pushes two steps further upstage; Rafael catches the beat late and
    # the pause goes flat; Martha whispers from Row Six demanding Julian feed
    # Simone's blocking; Naomi calls out Martha's whisper cleanly; Julian holds
    # hands off Row Ten and lets Naomi & Rafael forge a razor diagonal counter-block.
    # =========================================================================
    p69 = (
        "I jump ahead twenty-three hours and thirty minutes to Thursday afternoon, December 10, at 1:30 PM inside "
        "St. Mark's bright work-lit auditorium during Naomi Delgado's first official put-in rehearsal opposite Rafael, "
        "with Daniel and Claire tracking the Guild prompt-book and Martha seated nervously two rows behind me clutching "
        "a fresh ninety-two-point-seven percent winter advance sheet. When Naomi takes the Act Two turn two steps "
        "deeper upstage than Simone's usual track, throwing Rafael half a beat off so the porch silence lands dead "
        "flat and Martha whispers tightly for me to walk up and hand Naomi Simone's blocking marks, I keep my seat "
        "under the Standby Sovereignty Clause and answer loudly enough for the stage to hear: "
        '"If I walk up onto that porch and chalk Simone\'s footprints around Naomi\'s boots, Martha, your own clause '
        'lets you tear up her contract before three o\'clock. Leave the floor alone. Naomi, Rafael, you both heard '
        'that pause go hollow; solve the diagonal geometry between the two of you right now while Claire holds the '
        'Guild three-count clean."'
    )
    script69 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - AFTERNOON",
        "",
        "Harsh overhead work-lights flatten the painted porch. Naomi steps two paces deeper upstage past the coat rack, leaving Rafael reaching late toward the sill so Act Two's pause falls dead and empty. From Row Six, Martha leans forward sharply over Julian's shoulder.",
        "",
        "MARTHA",
        f"""Midweek advance just slipped to ninety-two-point-seven percent, Julian, and that pause just died flat on the boards. Walk up there and give her Simone's exact blocking marks before we waste an afternoon. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "grudging_pragmatic_respect -> anxious_backseat_meddling"}, "Martha tried to pressure Julian into overriding Naomi's blocking autonomy during a rough first put-in")}""",
        "",
        "Up onstage, Naomi drops out of stance smoothly, turning clear dark eyes straight toward Row Six.",
        "",
        "NAOMI",
        f"""If you have a blocking note for my boots, Martha, say it loud enough to reach the apron instead of whispering over the director's collar. You signed a sovereignty clause Tuesday; did the ink dry or not? {sc("M", "person_or_agent", "npc_naomi", 25, {"emotional": "sharp_committed_pride -> cool_unblinking_challenge"}, "Naomi openly confronted Martha's whispered interference from onstage")}""",
        "",
        "Julian keeps both forearms resting cleanly on the empty seatback in Row Four without standing.",
        "",
        "JULIAN",
        "If I walk up onto that porch and chalk Simone's footprints around Naomi's boots, Martha, your own clause lets you tear up her contract before three o'clock. Leave the floor alone. Naomi, Rafael, you both heard that pause go hollow; solve the diagonal geometry between the two of you right now while Claire holds the Guild three-count clean.",
        "",
        "Rafael exhales once, wiping a damp palm lightly across his jeans, studying the extra four feet of painted pine between himself and Naomi.",
        "",
        "RAFAEL",
        f"""Fair point, Martha, stay out of the kitchen. Listen, Naomi, when you pull two steps deeper upstage, I lose your eyes behind the porch post and my cue drops dead. I do not want Simone's marks, I need your sightline before I touch the latch. {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "bristling_territorial_jolt -> gritty_collaborative_strain", "social_relational": "negotiated_original_diagonal_blocking_directly_with_naomi"}, "Rafael owned the missed sightline candidly and worked out new stage geometry directly with Naomi")}""",
        "",
        "NAOMI",
        "Then stop turning your shoulder downstage toward the window like you do with Simone. Cut two feet left along the diagonal toward the rail, lock my shoulder against the doorframe, and watch what happens to Daniel's three-count.",
        "",
        "Daniel lifts his head cleanly from Row Four, red pen tucked safely away.",
        "",
        "DANIEL",
        "Run that diagonal once, Rafael. If you trap her against the doorframe on count one, the frost in that silence doubles without touching a single word of my text.",
        "",
        "CLAIRE",
        f"""Resetting to page sixty-one, diagonal rail mark noted in pencil. And Martha, please keep Row Six quiet during Equity put-in time. Standby clock rolling. {sc("N", "rule_or_effect", "trg_standby_sovereignty_clause", 25, {"activation_status": "firing", "intensity_level": "first_live_put_in_friction_passed_without_directorial_override"}, "Julian held strict hands-off discipline under trg_standby_sovereignty_clause while Rafael and Naomi forged new stage geometry", trigger_id="trg_standby_sovereignty_clause", targets=["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"])}""",
        "",
        "MARTHA",
        "Fine. Show me the frost, Rafael. I am sitting on my hands.",
    ])

    beat69 = {
        "turn_metadata": {
            "beat_id": 69,
            "scene_title": "First Put-In on the Porch",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-12-10T13:30:00Z",
            "in_world_day_label": "Thursday, Dec 10, 2026 | 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 30 minutes",
            "calendar_check": "Advances monotonically +23h 30m from Wednesday Dec 9 14:00:00Z mezzanine call to Thursday Dec 10 13:30:00Z mainstage put-in.",
            "why_cut_here": "Puts trg_standby_sovereignty_clause through genuine rehearsal messiness: Naomi's first experiment actually fails flat before it works, Martha slips into backseat meddling, Naomi calls her out directly, and Julian refuses to rescue the scene from Row Ten so the two actors invent a brand-new diagonal sightline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to override Naomi's blocking immediately; Naomi wants Martha out of her ear and honest partnership from Rafael; Rafael wants a live sightline that actually works.",
                    "what_if_they_fail": "If Julian steps onstage to chalk Simone's marks, trg_standby_sovereignty_clause breaks and Martha gains recast leverage while Naomi's craft dies; if the diagonal fails, January's 92% floor weakens.",
                    "why_now": "First official Equity put-in as winter advance edges down to 92.7%.",
                },
                "value_charge_flip": "put_in_chemistry: flat_stumble -> razor_new_diagonal_discovery",
                "active_opposition_and_clock": "92.7% winter advance dip + Martha's anxiety + Equity put-in clock.",
                "someone_behaves_badly": "Martha whispers over Julian's shoulder during an Equity put-in demanding he force Simone's footprints onto Naomi, and Naomi sharply calls Martha out across the footlights.",
            },
            "core_problem": "IS: Real artistic discovery looks messy and flat before it clicks, terrifying a producer sitting 0.7% above lender default. SHOULD: Actors must be allowed to break old geometry and discover living rhythm themselves.",
            "pressure_and_dilemma": "Even as the diagonal works brilliantly, Rafael now has to carry two completely different physical geometries in his body for the same role—exhausting his stamina right as winter deepens.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Tested directly when Martha urges directorial intervention; Julian explicitly cites the anti-micromanagement clause and holds hands off.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Winter advance at 92.7% sharpens the domestic bridge side while Saturday's Royal Court exhibit deadline approaches.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone stayed away deliberately from Thursday put-in to give Naomi sovereign room.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "Julian honored her sovereignty clause publicly right in front of Martha",
                        "Rafael dropped defensiveness and committed to building a fresh diagonal sightline with her",
                    ],
                    "falsely_believes": [
                        "Martha will stop worrying once the diagonal clicks cleanly in rehearsal",
                    ],
                    "hides": [
                        "Brief hot sting when the first take landed flat, instantly channeled into sharper spatial logic",
                    ],
                    "must_not_know": [
                        "That Alistair Finch just landed at JFK and holds a third-row ticket for tonight's show",
                    ],
                    "nested_tom": [
                        "Naomi believes Daniel actually prefers the colder frost of her diagonal trap against the doorframe",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Playing Simone's warm stillness at night and Naomi's frostier diagonal in afternoon put-ins takes serious mental discipline",
                        "Naomi respects direct craft bluntness with zero sugarcoating",
                    ],
                    "falsely_believes": [
                        "He has plenty of weeks to separate both rhythms cleanly before late March",
                    ],
                    "hides": [
                        "Real physical fatigue creeping into his knees from eight shows plus afternoon put-ins",
                    ],
                    "must_not_know": [
                        "That Simone's Montreal camera tests are about to shift ten days earlier",
                    ],
                    "nested_tom": [
                        "Rafael believes Martha is one bad snowstorm away from panicking over her 92% line",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Midweek advance slipped to 92.7%",
                        "Naomi and Rafael are forging an original doorframe diagonal that Daniel likes",
                    ],
                    "falsely_believes": [
                        "Her biggest threat this week is December weather rather than an in-person West End poacher",
                    ],
                    "hides": [
                        "Slight embarrassment getting dressed down by both Naomi and Claire in front of her own cast",
                    ],
                    "must_not_know": [
                        "That Alistair Finch will sit in Row Three tonight under his assistant's name",
                    ],
                    "nested_tom": [
                        "Martha believes Julian actually meant every word of his anti-micromanagement clause",
                    ],
                },
            },
            "cause_and_effect": "Naomi signed under trg_standby_sovereignty_clause in Beat 67 -> Because of that, Thursday's first put-in stumbles flat before Julian refuses Martha's plea to chalk Simone's marks -> Irreversible consequence: Naomi and Rafael invent an original, frostier doorframe diagonal while proving Julian's hands-off discipline holds under live friction.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Gets intimidated by the producer and asks Julian what he wants.",
                    "original_chosen_reaction": "Turns straight toward Row Six and tells Martha to speak loud enough for the apron if she has a note for her boots.",
                    "new_light_reframe": "Proves Naomi refuses second-class understudy treatment from anyone, including the financier.",
                    "voice_fingerprint_check": "Blunt stage-veteran steel ('did the ink dry or not?').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Sides with Martha against the newcomer.",
                    "original_chosen_reaction": "Tells Martha to stay out of the kitchen, then gives Naomi one honest mechanical sightline problem to solve together.",
                    "new_light_reframe": "Elevates Rafael as a true Broadway leader who solves craft problems cleanly rather than protecting ego.",
                    "voice_fingerprint_check": "Physical stage pragmatism ('I lose your eyes behind the porch post').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old reflexive itch to fix the flat pause in ten seconds cleanly noticed and left untouched.",
                    "whole_life_pressure": "Greg Okafor promised File 44-B's certified verification letter by Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Naomi standing square beside the wooden doorframe; Rafael shifting two feet left along the painted boards.",
                        "hearing": "Claire's pencil scratching the new diagonal mark into her master prompt-book.",
                        "touch_and_kinesthetics": "Dry velvet armrest steady under his hands.",
                        "smell": "Stage pine dust and warm overhead lamps.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Unplugging his god-mic in Row Ten and discovering what happened when the cast owned the air."],
                    "emotions": {
                        "surface_emotion": "unruffled_watchful_restraint",
                        "hidden_underlying_emotion": "deep_satisfaction_hearing_daniel_endorse_the_new_diagonal",
                    },
                    "needs": ["Watch the diagonal take land clean and draft his honest 2023 Donmar memo tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Razor alertness converting her brief irritation at Martha into laser focus on the doorframe sightline.",
                    "whole_life_pressure": "Subway signal delays on the N line nearly made her ten minutes late; still shaking off winter cold.",
                    "sensory_perceptions": {
                        "sight": "Rafael's dark eyes locking onto her shoulder cleanly along the new diagonal.",
                        "hearing": "Martha conceding with a crisp 'I am sitting on my hands.'",
                        "touch_and_kinesthetics": "Cool painted doorframe solid behind her right shoulder blade.",
                        "smell": "Fresh paint and old canvas flats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Reworking an entire Act Three block in a freezing Chicago basement two hours before previews."],
                    "emotions": {
                        "surface_emotion": "cool_focused_intensity",
                        "hidden_underlying_emotion": "fierce_gratitude_that_julian_never_once_rescued_her",
                    },
                    "needs": ["Make the doorframe diagonal crackle so loudly Martha stops counting percentages"],
                    "intentions": "Hold her breath completely still on count one and let the silence freeze the room.",
                    "internal_monologue": "He actually stayed in his seat. And Rafael gave me the exact real problem instead of ego. Now watch this diagonal work.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Deep muscle fatigue from eight shows weekly rubbing against genuine artistic hunger.",
                    "whole_life_pressure": "Needs forty minutes of ice on his left knee before tonight's 8 PM curtain.",
                    "sensory_perceptions": {
                        "sight": "The sharp new angle across the porch rail framing Naomi clean against dark wood.",
                        "hearing": "Daniel's quiet approval from Row Four.",
                        "touch_and_kinesthetics": "Dull winter ache behind his left kneecap as he shifts his weight.",
                        "smell": "Stage rosin and coffee.",
                        "taste": "Salt and dry air.",
                    },
                    "triggered_memories": ["Running Cue Forty-Two opposite Simone when she had a winter rasp and discovering a whole new play inside the silence."],
                    "emotions": {
                        "surface_emotion": "blunt_working_focus",
                        "hidden_underlying_emotion": "respect_for_naomi_steel_mixed_with_quiet_weariness",
                    },
                    "needs": ["Lock the diagonal cleanly in two takes so he can rest before evening call"],
                    "intentions": "Cut hard left to the rail and hold Naomi's gaze straight through Claire's three-count.",
                    "internal_monologue": "Two completely different Act Twos inside one head. Simone is warm rain; Delgado is black ice. My knees are going to remember this winter.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Protective cash-flow alarm slowly yielding to grudging curiosity as Daniel backs the diagonal.",
                    "whole_life_pressure": "Her Monday lender report is four days away and sleet is forecast again next Wednesday.",
                    "sensory_perceptions": {
                        "sight": "Claire tapping her headset firmly toward Row Six.",
                        "hearing": "Daniel praising the colder frost of the new geometry.",
                        "touch_and_kinesthetics": "Folded 92.7% box-office printout crisp in her lap.",
                        "smell": "Old wool and dust.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Learning early in her career that scaring good actors costs more money than trusting them."],
                    "emotions": {
                        "surface_emotion": "wry_chastened_compliance",
                        "hidden_underlying_emotion": "real_nervousness_over_next_week_weather_forecast",
                    },
                    "needs": ["See the diagonal work cleanly and protect every midweek seat"],
                    "intentions": "Keep her mouth shut through the rest of put-in and check evening walk-up sales at box office.",
                    "internal_monologue": "Alright, Claire, alright. I will sit on my hands. Just somebody tell the sky to stop sleeting on Forty-Fourth Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool Mayfair strategic patience enjoying an unannounced Manhattan scouting trip.",
                    "whole_life_pressure": "Arthur Lindholm keeps texting him from Zurich asking if Royal Court's trustees took the bait.",
                    "sensory_perceptions": {
                        "sight": "St. Mark Repertory's understated marquee glowing down West 44th Street from the back of a black car.",
                        "hearing": "Midtown traffic horns muffled through tinted glass.",
                        "touch_and_kinesthetics": "Smooth paper orchestra ticket (Row Three, Seat 104) tucked neatly inside his cashmere coat.",
                        "smell": "Leather upholstery and cold winter air.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Signing an Olivier-winning playwright in a Soho bar twenty minutes before the National Theatre could call back."],
                    "emotions": {
                        "surface_emotion": "urbane_amused_poise",
                        "hidden_underlying_emotion": "sharp_hunger_to_split_julian_and_daniel_away_from_sloane_square",
                    },
                    "needs": ["Watch tonight's performance incognito from Row Three, then intercept Julian cleanly tomorrow afternoon"],
                    "intentions": "Check into the Carlyle, attend tonight's 8 PM show quietly, and meet Julian outside St. Mark's service hallway Friday afternoon.",
                    "internal_monologue": "Let Arthur nurse his grudges in Zurich. Tonight I watch the play with my own eyes; tomorrow afternoon I show Julian Kaczmarek what real West End money looks like without Hannah Doyle's leash.",
                    "offscreen_activity": "Arrives in Manhattan from London, checks into the Carlyle, and secures Row Three Seat 104 for tonight's 8:00 PM performance at St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script69},
        "player_handoff": {
            "active_dilemma": "Naomi and Rafael forged a razor-sharp diagonal counter-block without directorial intervention, yet winter advance sits at 92.7% and an unannounced London visitor is watching tonight from Row Three.",
            "prompt": "Fast-forward twenty-seven hours and fifteen minutes to Friday afternoon at 4:45 PM in St. Mark's metal service corridor beside the freight elevator as Alistair Finch steps calmly out of the shadows.",
        },
    }

    # =========================================================================
    # BEAT 70: Fri Dec 11, 2026 - 16:45:00Z (+1 day 3 hours 15 minutes)
    # St. Mark Service Corridor beside the Freight Elevator!
    # Direct Season 1 Beat 4 callback (11:08 PM metallic freight-elevator corridor).
    # Alistair Finch (54, sleek West End commercial producer) intercepts Julian
    # after watching Thursday's show from Row Three: offers a 750-seat West End
    # transfer + $300K advance for Daniel's Winter Quarters IF Julian drops
    # Hannah Doyle's public open-minutes charter and locks Simone for 12 weeks!
    # =========================================================================
    p70 = (
        "I step forward twenty-seven hours and fifteen minutes past a sharp Thursday night performance to Friday "
        "afternoon, December 11, at 4:45 PM in St. Mark's narrow steel service corridor beside the rattling freight "
        "elevator where I once left a tarnished brass lighter on a metal shelf. Stepping out from afternoon notes with "
        "my wool coat over one arm, I find fifty-four-year-old West End producer Alistair Finch waiting politely in "
        "a dark cashmere trench with a leather portfolio, praising last night's Row Three view before floating a "
        "sleek commercial West End deal plus three hundred thousand dollars for Daniel's new play if I drop Hannah "
        "Doyle's open-minutes charter and lock Simone into twelve London weeks. Resting one hand lightly on the cold "
        "steel elevator frame without hiding a trace of dry recognition, I answer him flatly: "
        '"You picked an ironic hallway for a private side wager, Alistair; five weeks ago I retired the last bad '
        'habit I had right on that metal shelf behind your shoulder. Let me make sure I heard every price tag clean '
        'before I repeat it verbatim upstairs: you want me to ditch Hannah Doyle\'s open-minutes charter, undercut '
        'Tessa Byrne behind closed doors, and box Simone out of her Montreal film for twelve commercial West End '
        'weeks in exchange for three hundred thousand dollars of Arthur Lindholm\'s shadow money. Did I miss a comma?"'
    )
    script70 = "\n".join([
        "INT. ST. MARK REPERTORY - SERVICE CORRIDOR - LATE AFTERNOON",
        "",
        "Fluorescent tubing hums above the dented steel freight elevator. Alistair Finch, fifty-four, crisp gray hair neat above a dark cashmere trench, holds a slim calfskin portfolio beside the metal wall shelf as Julian stops four feet away.",
        "",
        "ALISTAIR",
        f"""Brilliant third-row evening last night, Julian. Arthur told me your actors were running on leftover tricks; Arthur was wrong. That Act Two silence belongs in a seven-hundred-fifty-seat West End house, not a subsidized Sloane Square basement under Hannah Doyle's public tribunal. {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "service_corridor", "age": 54, "role": "west_end_commercial_producer", "emotional": "urbane_amused_poise -> sleek_commercial_seduction", "knowledge_gained": "Watched The Glass Porch live from Row Three Thursday night and confirmed Julian's company operates without tricks"}, "Alistair Finch intercepted Julian beside St. Mark's freight elevator with a high-stakes West End commercial counter-offer")}""",
        "Drop Royal Court's union theater before Monday, deliver Simone for twelve guaranteed London weeks next autumn, and my syndicate writes Daniel a three-hundred-thousand-dollar advance for Winter Quarters tomorrow morning. Zero Arthur Lindholm grudge, pure commercial oxygen for Martha's winter bridge.",
        "",
        "Julian rests his palm calmly against the cool steel doorframe beside the exact metal shelf from November 4.",
        "",
        "JULIAN",
        "You picked an ironic hallway for a private side wager, Alistair; five weeks ago I retired the last bad habit I had right on that metal shelf behind your shoulder. Let me make sure I heard every price tag clean before I repeat it verbatim upstairs: you want me to ditch Hannah Doyle's open-minutes charter, undercut Tessa Byrne behind closed doors, and box Simone out of her Montreal film for twelve commercial West End weeks in exchange for three hundred thousand dollars of Arthur Lindholm's shadow money. Did I miss a comma?",
        "",
        "Alistair smiles with genuine, unhurried Mayfair appreciation, tucking his leather portfolio smoothly beneath his arm.",
        "",
        "ALISTAIR",
        f"""Only one, Julian. I am not asking you to betray anyone; I am handing Martha Rosen solvency and Daniel a career-making advance without putting your 2023 Donmar file into a public Royal Court board packet. {sc("M", "person_or_agent", "npc_alistair", 25, {"emotional": "sleek_commercial_seduction -> sharp_pragmatic_pressure"}, "Alistair Finch framed his offer as painless solvency while subtly highlighting the risk of submitting File 44-B publicly")}""",
        "By all means, repeat every figure upstairs tonight. Ask Martha how three hundred thousand in clean West End option money sounds while December sleet chips at her ninety-two-percent floor. And ask Daniel whether he prefers subsidized virtue or seven hundred fifty seats on St. Martin's Lane.",
        "",
        "The freight elevator rumbles down past the steel grating and stops with a heavy metallic clank. Alistair checks his gold wristwatch lightly.",
        "",
        "ALISTAIR",
        "I fly back to Heathrow Sunday evening, Julian. My card stays valid until Royal Court's board votes, though I should warn you: if Tessa presses forward with The Glass Porch anyway, my solicitors still read Arthur's original development binder very carefully. Good evening.",
    ])

    beat70 = {
        "turn_metadata": {
            "beat_id": 70,
            "scene_title": "The Freight Elevator at Four-Forty-Five",
            "location_id": "service_corridor",
            "in_world_timestamp": "2026-12-11T16:45:00Z",
            "in_world_day_label": "Friday, Dec 11, 2026 | 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 3 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 3h 15m from Thursday Dec 10 13:30:00Z put-in to Friday Dec 11 16:45:00Z service corridor.",
            "why_cut_here": "Introduces Alistair Finch live in a sharp spatial callback to Beat 4's metallic freight-elevator corridor, delivering a realistic, genuinely tempting commercial wedge ($300K for Winter Quarters, West End solvency for Martha, zero public 2023 disclosure) while planting a lethal quiet foreshadowing line about Arthur's original development binder.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants Julian to walk away from Royal Court's open-minutes charter and split St. Mark's loyalty with commercial West End money; Julian wants to surface Finch's real agenda and poison pill cleanly.",
                    "what_if_they_fail": "If Julian hides the offer, he breaks company trust; if he shares it openly, Martha and Daniel still face a genuinely painful temptation between $300K commercial relief and Sloane Square's austere ethics.",
                    "why_now": "Twenty hours before Julian is scheduled to sign Hannah Doyle's Royal Court charter Saturday morning.",
                },
                "value_charge_flip": "london_rivalry: distant_trade_gossip -> face_to_face_temptation_and_legal_hint",
                "active_opposition_and_clock": "Alistair Finch in Manhattan until Sunday + $300K commercial wedge + veiled warning about Arthur Lindholm's original development binder.",
                "someone_behaves_badly": "Alistair Finch bypasses Martha and Tessa entirely to ambush Julian in the service hallway and invites Julian to let $300K fracture his own company upstairs.",
            },
            "core_problem": "IS: Commercial West End money offers instant relief for Martha's 92% stress and Daniel's career, at the price of caging Simone's calendar and burying 2023 accountability. SHOULD: Real craft cannot trade transparency and actor sovereignty for a cleaner payday.",
            "pressure_and_dilemma": "Even if Julian says no, Finch knows repeating the $300K number upstairs will test Martha's frayed winter nerves and Daniel's ambition—AND Finch dropped a quiet legal warning about Arthur's old binder.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Directly assaulted by Alistair Finch's commercial counter-offer attempting to buy Julian out of Hannah Doyle's open charter and re-impose a 12-week lock on Simone.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Finch's demand for 12 guaranteed London weeks from Simone directly threatens her Montreal/Berlin film independence.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Finch invokes Martha's 92% winter floor explicitly to tempt St. Mark away from lean independence.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "The Glass Porch live onstage is genuinely formidable with zero Svengali gimmicks",
                        "Julian intends to repeat his entire $300K offer openly upstairs rather than cutting a secret deal",
                        "Arthur Lindholm's original Season 1 seed-development binder contains an 18-month UK right-of-first-refusal clause on The Glass Porch",
                    ],
                    "falsely_believes": [
                        "Martha's winter bridge panic will force Julian and Daniel to blink once $300K sits on the green-room table",
                    ],
                    "hides": [
                        "That his London solicitors are already drafting the formal UK option challenge on The Glass Porch in case Julian rejects him",
                    ],
                    "must_not_know": [
                        "That Simone's Montreal film tests are moving up ten days, accelerating Naomi's debut",
                    ],
                    "nested_tom": [
                        "Alistair believes Julian's refusal to cut a secret deal actually helps him by putting the $300K temptation directly in front of Martha Rosen",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Friday evening box office is tracking right near 92.9% in light snow",
                    ],
                    "falsely_believes": [
                        "Alistair Finch is still in London negotiating The Harbour Lease",
                    ],
                    "hides": [
                        "Fatigue counting every single ticket scan in the lobby",
                    ],
                    "must_not_know": [
                        "Yet that Finch just offered Julian $300K in the service corridor",
                    ],
                    "nested_tom": [
                        "Martha believes tomorrow's Royal Court signing is the only London card on the table",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch flew quietly to Manhattan and watched Thursday night's show from Row Three -> Because of that, he intercepts Julian beside Beat 4's freight elevator with a $300K West End offer designed to split St. Mark from Hannah Doyle and Tessa Byrne -> Irreversible consequence: Julian refuses any private deal and prepares to put Finch's entire offer and legal hint onto the company table tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Threatens Julian like a melodramatic villain and tells him to keep the meeting secret.",
                    "original_chosen_reaction": "Encourages Julian cheerfully to repeat every figure upstairs to Martha and Daniel, knowing real financial pressure is far more persuasive than threats.",
                    "new_light_reframe": "Makes Alistair Finch genuinely dangerous, intelligent, and adult—a true HBO institutional adversary.",
                    "voice_fingerprint_check": "Velvet Mayfair understatement ('pure commercial oxygen', 'subsidized virtue').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp recognition standing beside the exact steel shelf from Beat 4—feeling zero pull toward old secret hallway games.",
                    "whole_life_pressure": "Evening call is in two hours; Finch's quiet mention of Arthur's original development binder deserves immediate scrutiny with Martha tonight.",
                    "sensory_perceptions": {
                        "sight": "Fluorescent reflection gleaming on the dented steel shelf and Finch's polished calfskin portfolio.",
                        "hearing": "The heavy metallic clank of the freight elevator settling behind the grate.",
                        "touch_and_kinesthetics": "Cold painted steel steady beneath his palm.",
                        "smell": "Machine oil, cold concrete, faint expensive cologne.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Setting his brass lighter onto that exact steel shelf at 11:08 PM on November 4 to dare Simone."],
                    "emotions": {
                        "surface_emotion": "cool_dry_clarity",
                        "hidden_underlying_emotion": "sharp_alertness_at_finch_parting_line_about_arthur_binder",
                    },
                    "needs": ["Put Finch's entire offer openly before Simone, Daniel, Martha, and Rafael after tonight's curtain"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned pleasure testing whether a brilliant artist stays pure once real money enters the room.",
                    "whole_life_pressure": "Dinner with a New York theatrical lawyer at the Grill at 7:30 PM to review Lindholm's UK clause.",
                    "sensory_perceptions": {
                        "sight": "Julian's unbothered stance beside the freight elevator shelf.",
                        "hearing": "The elevator cables creaking faintly overhead.",
                        "touch_and_kinesthetics": "Warm gold watch band snug against his wrist.",
                        "smell": "Cold backstage concrete and damp wool.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Watching three principled young directors take West End advances within a week of swearing they never would."],
                    "emotions": {
                        "surface_emotion": "urbane_effortless_charm",
                        "hidden_underlying_emotion": "quiet_respect_paired_with_ready_legal_escalation",
                    },
                    "needs": ["Let the $300K number work on Martha and Daniel overnight while preparing his Monday legal backup"],
                    "intentions": "Walk cleanly out to 44th Street and dine with his solicitors on Lindholm's binder.",
                    "internal_monologue": "Clever boy. He refused to hide it, which saves me the trouble of calling Martha myself. Let $300,000 sit on her desk beside a 92% winter sheet tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Focused calm preparing for Friday curtain suddenly sharpened by an urgent afternoon email from Montreal.",
                    "whole_life_pressure": "Katrin Lindstrom's line producer just moved Montreal camera tests up ten days due to Quebec snow-location permits.",
                    "sensory_perceptions": {
                        "sight": "Her agent's urgent bold subject line glowing on her dressing-room mirror table.",
                        "hearing": "Rafael knocking lightly down the corridor before half-hour call.",
                        "touch_and_kinesthetics": "Warm wool scarf draped across her shoulders while reading the revised shooting block.",
                        "smell": "Stage makeup soap and warm chamomile.",
                        "taste": "Lemon.",
                    },
                    "triggered_memories": ["Putting her Montreal offer face-up beside Julian's Royal Court card at dawn in Beat 62."],
                    "emotions": {
                        "surface_emotion": "composed_clear_headed_urgency",
                        "hidden_underlying_emotion": "sharp_concern_about_how_ten_lost_days_squeeze_naomi_and_martha",
                    },
                    "needs": ["Deliver a clean Friday night show first, then lay the revised Montreal dates openly on the table after curtain"],
                    "intentions": "Lock the email away until after bows so Friday's performance stays spotless.",
                    "internal_monologue": "Ten days earlier means leaving right after the first week of March instead of late March. Martha is going to lose her breath, and Julian is flying to London soon. Curtain first; truth at eleven.",
                    "offscreen_activity": "Receives revised Montreal shooting dates from her agent moving camera tests ten days earlier into early March, and sets her phone face-down until after Friday's curtain.",
                },
            ],
        },
        "screenplay_beat": {"script": script70},
        "player_handoff": {
            "active_dilemma": "Alistair Finch dared Julian to put a $300K West End commercial offer openly on St. Mark's table while hinting at a legal trap inside Arthur Lindholm's old development binder.",
            "prompt": "Jump ahead six hours and thirty minutes past Friday evening's curtain to 11:15 PM in St. Mark's green room to lay Finch's offer openly before Martha, Daniel, Simone, and Rafael.",
        },
    }

    # =========================================================================
    # BEAT 71: Fri Dec 11, 2026 - 23:15:00Z (+6 hours 30 minutes)
    # St. Mark Green Room after Friday evening curtain (house held 92.9% in snow).
    # Julian lays Alistair Finch's entire $300K freight-elevator pitch openly on
    # the table. Honest friction: Martha feels the genuine pull of solvency,
    # Daniel feels the pull of 750 seats, Simone spots the 12-week poison pill
    # AND drops her own bombshell: Montreal camera tests just moved up 10 days!
    # =========================================================================
    p71 = (
        "I jump forward six hours and thirty minutes past a taut ninety-two-point-nine percent Friday evening "
        "performance to Friday night at 11:15 PM inside St. Mark's warm green room with Simone, Daniel, Martha, "
        "and Rafael gathered around the table after curtain. Setting Alistair Finch's heavy cream business card "
        "face-up beside Martha's box-office sheet so zero backroom deals exist between us, I give the room every "
        "dollar and condition straight before anyone hears a whisper second-hand: "
        '"No backroom cards stay in my coat anymore. Alistair Finch waited beside the freight elevator at four-forty-five '
        'after sitting in Row Three last night. He offered a seven-hundred-fifty-seat West End house plus three hundred '
        'thousand dollars upfront for Daniel\'s Winter Quarters if we drop Hannah Doyle\'s open-minutes charter tomorrow '
        'morning and lock Simone into twelve London weeks next autumn. I already told him where his side wager belongs, '
        'yet every person at this table owns a stake in the math, and he also dropped a quiet line about his solicitors '
        'reading Arthur\'s original development binder. Talk straight."'
    )
    script71 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - NIGHT",
        "",
        "Post-show quiet fills the brick green room. Snow melts off winter coats by the door. Julian sets Alistair Finch's thick cream card face-up beside Martha's 92.9% Friday tally before Simone, Daniel, Martha, and Rafael.",
        "",
        "JULIAN",
        "No backroom cards stay in my coat anymore. Alistair Finch waited beside the freight elevator at four-forty-five after sitting in Row Three last night. He offered a seven-hundred-fifty-seat West End house plus three hundred thousand dollars upfront for Daniel's Winter Quarters if we drop Hannah Doyle's open-minutes charter tomorrow morning and lock Simone into twelve London weeks next autumn. I already told him where his side wager belongs, yet every person at this table owns a stake in the math, and he also dropped a quiet line about his solicitors reading Arthur's original development binder. Talk straight.",
        "",
        "Silence holds for three heavy seconds. Martha stares down at the cream card without touching it, voice unexpectedly raw and candid.",
        "",
        "MARTHA",
        f"""I am not going to lie to look noble, Julian. Three hundred thousand in clean West End option money would let me sleep through January without staring at ninety-two-point-nine percent every night. Still, the second we drop Hannah's charter for Alistair's check, Arthur Lindholm buys back every myth we buried in November. Tear the card up. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "wry_chastened_compliance -> weary_unbought_solidarity", "knowledge_gained": "Learned Alistair Finch offered $300K commercial West End financing and hinted at solicitors reviewing Arthur Lindholm's original development binder"}, "Martha admitted the real financial pull of Finch's $300K offer before rejecting it cleanly")}""",
        "",
        "Daniel taps the cream card once with two fingers, wry and unsentimental.",
        "",
        "DANIEL",
        f"""Seven hundred fifty seats on St. Martin's Lane is a pretty shiny hook, Julian. Except Alistair never read a line of Winter Quarters; he just wants my name off Tessa Byrne's spring slate. I am signing Royal Court's charter tomorrow morning. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "dry_focused_resolve -> sharp_unsentimental_loyalty", "knowledge_gained": "Rejected Alistair Finch's $300K advance for Winter Quarters in favor of signing Royal Court's open-minutes charter"}, "Daniel saw straight through Finch's $300K advance and held firm to Royal Court")}""",
        "",
        "Simone reaches across smoothly and turns Finch's card face-down, her dark eyes steady and serious as she sets her glowing phone beside it.",
        "",
        "SIMONE",
        f"""And notice Alistair's neatest trap: twelve locked autumn weeks in London kills my European festival run and puts a collar right back around my calendar after Martha already tore up the last one. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "settled_warm_clarity -> candid_pressured_resolve", "knowledge_gained": "Confirmed Katrin Lindstrom moved Montreal camera tests up ten days into early March, compressing Naomi Delgado's standby handoff"}, "Simone spotted Finch's calendar trap and placed her accelerated Montreal schedule openly onto the table")}""",
        "Which means I owe everybody here the same honesty right now before we go home. Katrin Lindstrom's line producer emailed at four o'clock: Quebec snow permits moved Montreal camera tests up by ten days into early March. That steals ten rehearsal days straight out of Naomi's handoff window.",
        "",
        "Rafael lets out a low whistle, leaning forward cleanly onto his elbows.",
        "",
        "RAFAEL",
        f"""Ten days earlier means Naomi needs her live preview test matinee moved straight into mid-January right when winter sales are thinnest. Look, I am in, Simone, go shoot your film. Just nobody pretend January is going to be easy. {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "gritty_collaborative_strain -> steady_all_in_grit", "knowledge_gained": "Learned Simone's Montreal departure moved up ten days, accelerating Naomi Delgado's live Broadway test matinee"}, "Rafael absorbed the compressed ten-day handoff without flinching while flagging January's razor-thin margin")}""",
        "",
        "MARTHA",
        "And tomorrow after your London call, Julian, I am pulling Arthur's original development binder out of my safe. Alistair Finch does not mention solicitors by accident.",
    ])

    beat71 = {
        "turn_metadata": {
            "beat_id": 71,
            "scene_title": "Two Cities on One Table",
            "location_id": "green_room",
            "in_world_timestamp": "2026-12-11T23:15:00Z",
            "in_world_day_label": "Friday, Dec 11, 2026 | 11:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 30 minutes",
            "calendar_check": "Advances monotonically +6h 30m from Friday Dec 11 16:45:00Z service corridor past evening curtain to Friday Dec 11 23:15:00Z green room.",
            "why_cut_here": "Pays off Julian's transparent leadership without turning anyone into a cardboard saint: Martha admits $300K would let her sleep, Daniel admits 750 seats looks shiny, they reject Finch cleanly together, AND Simone drops the realistic schedule shock moving Montreal up by 10 days while Martha flags Arthur's old binder.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants total company alignment before Saturday's London signing; Simone wants honest clarity over her moved Montreal dates; Martha wants to check Lindholm's old binder before Finch strikes.",
                    "what_if_they_fail": "Unspoken resentment over $300K or Simone's accelerated March departure fractures the ensemble right when winter hits 92.9%.",
                    "why_now": "Night before Saturday morning's Royal Court Open-Minutes Charter signing.",
                },
                "value_charge_flip": "company_alignment: tested_by_300k_wedge -> forged_tighter_under_compressed_clock",
                "active_opposition_and_clock": "92.9% Friday snow tally + 10-day Montreal acceleration + Arthur Lindholm's unchecked development binder.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Turning down Finch's $300K keeps their integrity intact while leaving them exposed to both a 10-day standby compression AND whatever legal hook sits in Lindholm's old binder. SHOULD: Honest belonging requires facing every cost together without pretending virtue is free.",
            "pressure_and_dilemma": "Moving Naomi's test matinee into mid-January puts Martha's 92% winter bridge directly on a rookie Broadway standby's shoulders right as Julian heads into London charter hearings.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Company unanimously rejects Finch's $300K commercial shortcut and commits to Saturday's open Royal Court charter while honoring Simone's accelerated Montreal schedule.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Simone's 10-day shift compresses Naomi Delgado's prep window directly into January's thinnest sales weeks.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian and Simone match candor for candor openly, refusing either to hide Finch's London trap or soften Montreal's earlier clock.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Finch offered $300K for Winter Quarters and hinted his solicitors are reviewing Arthur Lindholm's original development binder",
                        "Simone's Montreal camera tests moved up ten days into early March",
                        "Friday night held at 92.9% in winter snow",
                    ],
                    "falsely_believes": [
                        "Arthur's Season 1 binder was fully closed when Paragraph 7 settled domestic financing",
                    ],
                    "hides": [
                        "Cold knot in her stomach realizing she needs to read every UK clause in her safe tomorrow",
                    ],
                    "must_not_know": [
                        "Yet that an 18-month UK right-of-first-refusal tail is still legally active on The Glass Porch",
                    ],
                    "nested_tom": [
                        "Martha believes Julian laying Finch's card face-up proved once and for all he is no longer a lone-wolf strategist",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Julian rejected Alistair Finch's attempt to box her into 12 commercial London weeks",
                        "Rafael backed her accelerated Montreal schedule cleanly without guilt-tripping her",
                    ],
                    "falsely_believes": [
                        "Her early March departure is the only scheduling shock hitting St. Mark this month",
                    ],
                    "hides": [
                        "Quiet ache noticing how fast March and London are closing in on her and Julian's quiet Grove Street winter",
                    ],
                    "must_not_know": [
                        "That Wednesday's nor'easter will leave her vocally rasped and put Naomi onstage three weeks early",
                    ],
                    "nested_tom": [
                        "Simone believes Rafael is pushing through real physical fatigue purely out of loyalty to the company",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Alistair Finch offered $300K for Winter Quarters sight-unseen purely to kill Royal Court's spring slate",
                        "Tomorrow morning he and Julian sign Hannah Doyle's open-minutes charter with Tessa Byrne",
                    ],
                    "falsely_believes": [
                        "The Glass Porch transfer to Royal Court is legally clear of Lindholm",
                    ],
                    "hides": [
                        "Sharp awareness that Winter Quarters now carries real commercial heat on both sides of the Atlantic",
                    ],
                    "must_not_know": [
                        "That Winter Quarters is about to become their sole legal escape route past Lindholm's UK option tail",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha respected his honesty far more for admitting 750 seats looked shiny before refusing it",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch pitched $300K beside the freight elevator in Beat 70 -> Because of that, Julian places Finch's card openly before the whole company after Friday curtain, prompting unanimous rejection of the shortcut alongside Simone's ten-day Montreal acceleration -> Irreversible consequence: the company enters Saturday's Royal Court signing united yet squeezed hard on both January standby prep and Lindholm's old binder.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Scoffs instantly that money means nothing compared to art.",
                    "original_chosen_reaction": "Admits bluntly that $300K would let her sleep through January without staring at 92.9%, then still chooses to tear up the card.",
                    "new_light_reframe": "Makes her refusal genuinely costly and heroic rather than cheap saintliness.",
                    "voice_fingerprint_check": "Unsentimental Broadway producer candor ('I am not going to lie to look noble').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Offers to turn down her Montreal film to protect Martha's ledger.",
                    "original_chosen_reaction": "Flips Finch's card face-down, exposes his 12-week collar cleanly, and matches Julian's candor with her own hard ten-day Montreal shift.",
                    "new_light_reframe": "Honors real adult parity where two careers collide without martyrdom.",
                    "voice_fingerprint_check": "Clear-eyed poise ('puts a collar right back around my calendar').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled relief seeing how placing every card face-up in daylight strengthens the room instead of weakening him.",
                    "whole_life_pressure": "Saturday 11:10 AM brings Greg Okafor with File 44-B and the formal Royal Court charter signing.",
                    "sensory_perceptions": {
                        "sight": "Finch's heavy cream card turned face-down beside Simone's lit phone screen on the scarred wooden table.",
                        "hearing": "Snow sleeting lightly outside the backstage vent.",
                        "touch_and_kinesthetics": "Warm wool cuff at his wrist; steady pulse.",
                        "smell": "Wet wool, warm radiator heat, faint greasepaint.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Standing in Beat 40 exposing Lindholm's $150K bribe openly instead of hiding it."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_resolve",
                        "hidden_underlying_emotion": "quiet_gratitude_for_a_company_that_refuses_to_be_bought",
                    },
                    "needs": ["Sign the Royal Court Open-Minutes Charter cleanly Saturday morning and check Lindholm's binder with Martha"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Real financial exhaustion colliding with fierce pride in what this company has become.",
                    "whole_life_pressure": "Safe key sits in her Midtown office desk; she will unlock Lindholm's binder right after Saturday's call.",
                    "sensory_perceptions": {
                        "sight": "92.9% stamped neatly at the top of Friday's box-office wrap.",
                        "hearing": "Rafael's steady 'I am in' cutting straight through her anxiety.",
                        "touch_and_kinesthetics": "Cold metal table edge beneath her palm.",
                        "smell": "Coffee and damp snow.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Halving her own royalty three weeks ago and swearing she would never kneel to Lindholm again."],
                    "emotions": {
                        "surface_emotion": "blunt_weary_solidarity",
                        "hidden_underlying_emotion": "sharp_dread_about_what_finch_solicitors_spotted_in_arthur_binder",
                    },
                    "needs": ["Audit Arthur's old Season 1 development agreement immediately Saturday afternoon"],
                    "intentions": "Back Saturday's London signing while pulling every page of Lindholm's old contract out of her safe.",
                    "internal_monologue": "Three hundred grand would have wiped the sweat off January. And Arthur would have owned our souls by Easter. Check that binder tomorrow, Martha.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady love for Julian reinforced by seeing him refuse Finch's 12-week trap instantly.",
                    "whole_life_pressure": "Two shows tomorrow (Saturday matinee and evening) before Monday's dark day at Grove Street.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands relaxed beside Finch's overturned business card.",
                        "hearing": "Rafael's easy, honest groan about January snow.",
                        "touch_and_kinesthetics": "Warm fingers resting lightly against her phone casing.",
                        "smell": "Chamomile tea and cold night air from the stage door.",
                        "taste": "Honey.",
                    },
                    "triggered_memories": ["Waking up beside Julian in Beat 62 and setting her Montreal email right next to his Royal Court card."],
                    "emotions": {
                        "surface_emotion": "clear_candid_steadiness",
                        "hidden_underlying_emotion": "tender_urgency_to_guard_their_monday_dark_day_on_grove_street",
                    },
                    "needs": ["Navigate early March cleanly with Naomi and hold onto real unscheduled time with Julian Monday night"],
                    "intentions": "Walk out into the snow beside Julian without bringing another spreadsheet into their cab.",
                    "internal_monologue": "Ten days stolen off March, and Alistair already circling London. Thank God Julian did not flinch once in that hallway.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective pride carrying St. Mark's banner alongside Naomi and Simone.",
                    "whole_life_pressure": "Left knee wrapped neatly under his trousers after tonight's curtain.",
                    "sensory_perceptions": {
                        "sight": "Simone's revised March dates glowing across her phone screen.",
                        "hearing": "Daniel's dry, calm voice shutting down $300K without raising his volume.",
                        "touch_and_kinesthetics": "Tight elastic knee sleeve beneath denim.",
                        "smell": "Stage wood and menthol balm.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Watching Julian refuse Arthur Lindholm's $150K billing-demotion bribe in Season 1."],
                    "emotions": {
                        "surface_emotion": "grounded_unflinching_loyalty",
                        "hidden_underlying_emotion": "real_awareness_that_january_now_rests_on_him_and_naomi",
                    },
                    "needs": ["Add two extra put-in sessions with Naomi next week before mid-January"],
                    "intentions": "Text Naomi tonight about moving their rehearsal ramp up cleanly.",
                    "internal_monologue": "Nobody took the easy check tonight. Alright then, Chicago. Looks like you and me get our test matinee a lot sooner than we thought.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic skepticism perked instantly by an unsolicited London publicist email.",
                    "whole_life_pressure": "Her Sunday Arts editor wants a crisp winter Broadway check-in piece by Wednesday noon.",
                    "sensory_perceptions": {
                        "sight": "An invite from Alistair Finch's London PR firm offering an exclusive Monday briefing on The Harbour Lease plus a cryptic tip about St. Mark's December grosses.",
                        "hearing": "Brooklyn radiator clanking quietly beside her desk.",
                        "touch_and_kinesthetics": "Warm laptop keys under her fingertips.",
                        "smell": "Green tea and newsprint.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Watching Arthur Lindholm's empty town car idle outside St. Mark on Critics' Preview night."],
                    "emotions": {
                        "surface_emotion": "dry_investigative_alertness",
                        "hidden_underlying_emotion": "skeptical_curiosity_about_who_is_leaking_st_mark_box_office_numbers",
                    },
                    "needs": ["Verify every winter figure directly with Martha and Julian instead of swallowing Finch's London spin"],
                    "intentions": "Take Finch's London briefing Monday, then email Martha and Julian a fair pre-publication fact-check Tuesday morning.",
                    "internal_monologue": "Alistair Finch wants me to announce his West End star AND slips a whisper that St. Mark is wobbling near ninety-two percent? Interesting. Let us see how Martha Rosen answers a direct question Tuesday.",
                    "offscreen_activity": "Receives a London press pitch from Alistair Finch's firm pairing The Harbour Lease's casting news with an anonymous tip about St. Mark's winter capacity floor.",
                },
            ],
        },
        "screenplay_beat": {"script": script71},
        "player_handoff": {
            "active_dilemma": "The company rejected Alistair Finch's $300K West End shortcut together while Simone's Montreal shoot jumped ten days earlier; tomorrow morning brings Greg Okafor with File 44-B and the Royal Court charter signing.",
            "prompt": "Jump ahead eleven hours and fifty-five minutes to Saturday morning at 11:10 AM in St. Mark's mezzanine lounge to deliver Exhibit A (File 44-B) with Greg Okafor and sign the Sloane Square Open-Minutes Charter with Tessa Byrne and Hannah Doyle.",
        },
    }

    # =========================================================================
    # BEAT 72: Sat Dec 12, 2026 - 11:10:00Z (+11 hours 55 minutes)
    # St. Mark Mezzanine Lounge, Saturday morning transatlantic charter signing.
    # Direct Season 1 Beat 42 callback: Greg Okafor delivers certified Equity
    # File 44-B archive verification!
    # Plants NEW TRIGGER #2: trg_royal_court_open_minutes!
    # Julian signs unvarnished 2023 Donmar memo & Open-Minutes Charter with
    # Daniel, Tessa Byrne, and Hannah Doyle; Tessa warns Finch booked Monday
    # with her board chair AND invited Nadia Osei to cover London casting!
    # =========================================================================
    p72 = (
        "I jump forward eleven hours and fifty-five minutes to Saturday morning, December 12, at 11:10 AM around "
        "the walnut table in St. Mark's mezzanine lounge with Daniel, Martha, and Actors' Equity Deputy Greg Okafor "
        "stopping in briefly before matinee call to hand over the embossed Equity verification letter for File "
        "Forty-Four-B while Tessa Byrne and Hannah Doyle join live from Sloane Square on Daniel's screen. Signing "
        "my unvarnished two-page twenty-twenty-three Donmar disclosure memorandum cleanly in dark ink beside Greg's "
        "certified Equity seal, I hold the packet up toward the London camera and lock our Sloane Square compact on "
        "the record: "
        '"File Forty-Four-B is certified in ink by Greg Okafor right beside me, Hannah, and my twenty-twenty-three '
        'Donmar disclosure carries zero lawyer edits or excuses. Daniel and I are countersigning the Sloane Square '
        'Open-Minutes Charter right now: every London rehearsal note and cut logged on open daily company minutes, '
        'zero private closed-door sessions with actors, full Equity UK and Hannah Doyle observer access, and immediate '
        'forfeiture of our Royal Court option if I ever break protocol. Send that straight to your board chair before '
        'Alistair Finch pours Monday morning coffee."'
    )
    script72 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "Crisp Saturday sun brightens the walnut table. Actors' Equity Deputy Greg Okafor lays an embossed verification letter beside Julian's handwritten two-page memorandum while Tessa Byrne and Hannah Doyle watch live on Daniel's wide laptop screen.",
        "",
        "GREG",
        f"""Certified Actors' Equity verification for Archive File Forty-Four-B, Tessa and Hannah. Confirming Julian Kaczmarek's brass lighter remains permanently sealed in our West Forty-Sixth Street vault under zero-relic covenant, and St. Mark's standby rider cleared my desk clean this week. {sc("M", "person_or_agent", "npc_greg", 25, {"knowledge_gained": "Delivered certified Equity verification of File 44-B for Royal Court's London board packet alongside Naomi Delgado's clean standby certification"}, "Greg Okafor officially verified File 44-B live for Royal Court London")}""",
        "That is my stamp on the record, Julian. Keep earning it across the pond.",
        "",
        "Julian signs the bottom of his two-page Donmar memorandum cleanly, holding both pages and Greg's embossed letter up to the camera.",
        "",
        "JULIAN",
        f"""File Forty-Four-B is certified in ink by Greg Okafor right beside me, Hannah, and my twenty-twenty-three Donmar disclosure carries zero lawyer edits or excuses. Daniel and I are countersigning the Sloane Square Open-Minutes Charter right now: every London rehearsal note and cut logged on open daily company minutes, zero private closed-door sessions with actors, full Equity UK and Hannah Doyle observer access, and immediate forfeiture of our Royal Court option if I ever break protocol. Send that straight to your board chair before Alistair Finch pours Monday morning coffee. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 75, {"name": "The Sloane Square Open-Minutes Charter", "activation_status": "active", "condition": "Binds Julian and Daniel's Royal Court Spring 2027 transfer to an actor-ratified rehearsal charter overseen by Tessa Byrne, Hannah Doyle (independent actors' charter observer), and Equity UK: every London rehearsal note and cut must be logged openly on daily call-sheet minutes accessible to the full cast, zero private one-on-one closed-door sessions with actors, and Julian's signed 2023 Donmar disclosure memorandum plus Equity File 44-B Exhibit A sit in the permanent board record; Alistair Finch and Arthur Lindholm hold a 10-day commercial window to capture London press and the Duke of York's spring slot unless Royal Court countersigns first.", "exceptions": ["Private medical or union welfare consultations requested voluntarily by an actor in writing with an Equity UK deputy present"], "hard_invariants": ["Prevents Julian from buying London prestige via private backroom deals or erasing 2023 history; breaking open-minutes protocol voids Royal Court's option immediately and hands the spring London narrative to Lindholm and Finch"], "intensity_driver": "sloane_square_open_charter_vs_mayfair_commercial_lobby", "cooldown_or_timer_hours": 240.0}, "Julian, Daniel, Tessa Byrne, and Hannah Doyle ratified the Sloane Square Open-Minutes Charter backed by Equity File 44-B", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Daniel signs cleanly beside Julian's name and feeds the packet straight into the tabletop scanner. Across the wire, Hannah scans the arriving PDF silently line by line before lifting clear eyes.",
        "",
        "HANNAH (ON SCREEN)",
        f"""Zero lawyer varnish. You actually wrote down the exact rehearsal date I walked out in October twenty-twenty-three. {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "exacting_institutional_rigor -> stark_earned_acknowledgment", "knowledge_gained": "Verified Julian's unvarnished 2023 Donmar disclosure memorandum and Equity File 44-B Exhibit A live in the Royal Court packet"}, "Hannah Doyle verified Julian's unvarnished 2023 disclosure and countersigned as independent actors' charter observer")}""",
        "My observer signature goes on the charter right now, Tessa. Remember, Julian: ink gets you through the Sloane Square doors. How you treat the first London room decides whether you stay.",
        "",
        "Tessa countersigns on camera with brisk British satisfaction, then her expression sharpens a fraction.",
        "",
        "TESSA (ON SCREEN)",
        f"""Packet received and countersigned. Now here is the ugly half: Alistair Finch just requested a private Monday afternoon meeting with my board chair, and his London press office invited Nadia Osei to cover The Harbour Lease's casting reveal Monday morning. {sc("M", "person_or_agent", "npc_tessa", 25, {"emotional": "crisp_unsentimental_command -> razor_tactical_alertness", "knowledge_gained": "Countersigned the Open-Minutes Charter with Hannah Doyle while flagging Finch's Monday board-chair meeting and Nadia Osei press invite"}, "Tessa Byrne ratified the charter and warned St. Mark of Finch's Monday board and press offensive")}""",
        "Keep St. Mark spotless through Monday's matinee tally, Martha. If Finch smells a winter dip below ninety-two, he will wave it straight under my board chair's nose.",
    ])

    beat72 = {
        "turn_metadata": {
            "beat_id": 72,
            "scene_title": "Exhibit A: File Forty-Four-B",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-12T11:10:00Z",
            "in_world_day_label": "Saturday, Dec 12, 2026 | 11:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 55 minutes",
            "calendar_check": "Advances monotonically +11h 55m from Friday Dec 11 23:15:00Z green room to Saturday Dec 12 11:10:00Z mezzanine charter signing.",
            "why_cut_here": "Pays off Season 1 Beat 42's File 44-B receipt with Greg Okafor live in the room, plants Season 2's second intricate conditional trigger (trg_royal_court_open_minutes), preserves Hannah Doyle's austere unsentimental standard, and locks Tessa's warning about Finch's Monday press/board offensive straight onto St. Mark's 92% winter floor.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Daniel want Royal Court's Open-Minutes Charter countersigned ahead of Finch; Hannah wants unvarnished permanent truth in ink; Tessa wants zero winter vulnerability before Monday's board-chair meeting.",
                    "what_if_they_fail": "Any softening of 2023 loses Hannah's signature; any drop below 92% in New York gives Finch ammunition to sink the Royal Court board vote.",
                    "why_now": "Saturday morning deadline ahead of Alistair Finch's Monday London press reveal and board-chair meeting.",
                },
                "value_charge_flip": "royal_court_charter: contested_draft -> countersigned_weapon_under_monday_siege",
                "active_opposition_and_clock": "Finch's Monday board-chair meeting + Nadia Osei press briefing + 240h (10-day) Sloane Square ratification clock + St. Mark's Sunday box-office close.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Putting 2023 London cleanly in ink wins Hannah and Tessa's signatures, yet links St. Mark's December box-office percentage directly to Royal Court's board vote. SHOULD: Integrity in both cities must survive synchronized commercial pressure.",
            "pressure_and_dilemma": "St. Mark's Broadway winter floor and Royal Court's London board vote are now fused into a single pressure vessel: a bad snow week in Manhattan can kill Sloane Square.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Advances directly into binding written charter ratification across both unions (Actors' Equity US verification + Equity UK observer standard).",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Newly planted and active with 240h clock; locks open daily rehearsal minutes, bans closed-door actor sessions, and binds Exhibit A (File 44-B) into Royal Court's record.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Greg Okafor confirms Naomi Delgado's standby rider cleared Equity cleanly; Tessa warns Finch is hunting any 92% winter dip.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Holds quietly as transatlantic pressure accelerates toward Monday Dec 21 London hearings.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian wrote down the exact October 2023 Donmar walkout date without excuses or lawyer edits",
                        "Greg Okafor verified File 44-B remains permanently vaulted at Actors' Equity",
                        "She formally countersigned the Sloane Square Open-Minutes Charter as actors' observer",
                    ],
                    "falsely_believes": [
                        "Her role in Julian's London return will stay strictly behind an observer desk rather than onstage",
                    ],
                    "hides": [
                        "Rare, quiet steadiness realizing she actually built an institutional guardrail out of her worst London year",
                    ],
                    "must_not_know": [
                        "That Finch's solicitors are preparing a UK right-of-first-refusal challenge on The Glass Porch",
                    ],
                    "nested_tom": [
                        "Hannah believes Tessa Byrne is already planning a quiet personal trip to New York before Monday's board vote",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Julian, Daniel, and Hannah all countersigned the Open-Minutes Charter backed by Equity File 44-B",
                        "Alistair Finch booked Monday afternoon with her board chair and invited Nadia Osei to his London press launch",
                    ],
                    "falsely_believes": [
                        "St. Mark's weekend box office will stay comfortably above 93%",
                    ],
                    "hides": [
                        "That she just booked a quiet economy-plus ticket to JFK for Tuesday night so she can drop in unannounced Wednesday afternoon",
                    ],
                    "must_not_know": [
                        "Yet that Arthur Lindholm still holds a live UK option tail on The Glass Porch",
                    ],
                    "nested_tom": [
                        "Tessa believes seeing Julian's actual room unannounced in New York will give her unbeatable eyewitness weight before her board chair",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "File 44-B verification is now formally attached as Exhibit A to Royal Court's London charter",
                        "St. Mark's Equity standby rider for Naomi Delgado cleared smoothly",
                    ],
                    "falsely_believes": [
                        "His union work with St. Mark is finished cleanly until spring",
                    ],
                    "hides": [
                        "Genuine dry pride seeing a director export real union transparency across the Atlantic",
                    ],
                    "must_not_know": [
                        "About Alistair Finch's freight-elevator bribe attempt yesterday",
                    ],
                    "nested_tom": [
                        "Greg believes Equity UK will welcome Hannah Doyle's open-minutes standard enthusiastically",
                    ],
                },
            },
            "cause_and_effect": "Hannah demanded unvarnished 2023 ink and File 44-B verification by Saturday in Beat 68 -> Because of that, Greg Okafor certifies File 44-B live and Julian, Daniel, Tessa, and Hannah lock trg_royal_court_open_minutes -> Irreversible consequence: Royal Court's open charter is formally armed right as Finch moves against Tessa's board chair and invites Nadia Osei.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Tears up warmly and tells Julian he is finally forgiven.",
                    "original_chosen_reaction": "Notes coolly that he wrote down the exact October 2023 walkout date, signs strictly as observer, and reminds him ink only gets him through the door.",
                    "new_light_reframe": "Maintains HBO moral realism: accountability earns a fair chance, never sentimental erasure.",
                    "voice_fingerprint_check": "Dry, unsentimental precision ('ink gets you through the Sloane Square doors').",
                },
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Stays around to lecture everyone on union ethics.",
                    "original_chosen_reaction": "Delivers the embossed certification in two crisp sentences, wishes Julian well across the pond, and heads straight back to his caseload.",
                    "new_light_reframe": "Keeps Greg authentic as a busy working union deputy rather than a plot chorus.",
                    "voice_fingerprint_check": "Crisp union-office authority ('my stamp on the record').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected calm seeing October 2023 stated plain on paper with zero defense mechanisms left to maintain.",
                    "whole_life_pressure": "Saturday two-show day starts at 2 PM; Sunday evening brings Week Four's winter gross close.",
                    "sensory_perceptions": {
                        "sight": "Greg's raised Equity seal catching crisp morning sun beside Hannah's digital signature arriving on screen.",
                        "hearing": "The whir of the tabletop scanner feeding his signed memorandum.",
                        "touch_and_kinesthetics": "Dry linen bond paper cool beneath his fingers.",
                        "smell": "Fresh scanner toner and bright winter air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Handing his tarnished brass lighter across an oak desk to Greg Okafor in Beat 42."],
                    "emotions": {
                        "surface_emotion": "settled_unarmed_clarity",
                        "hidden_underlying_emotion": "sharp_focus_on_nadia_osei_entering_finch_orbit_monday",
                    },
                    "needs": ["Track Week Four's box office tomorrow and prepare honestly for whatever Nadia asks"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet professional satisfaction seeing transparency scale voluntarily.",
                    "whole_life_pressure": "Denise expects him home in Queens by 2 PM for his nephew's lunch.",
                    "sensory_perceptions": {
                        "sight": "Julian holding the embossed Equity letter up cleanly without flinching.",
                        "hearing": "Hannah Doyle's crisp Dublin accent from the laptop speaker.",
                        "touch_and_kinesthetics": "Heavy wool overcoat buttoned neatly across his chest.",
                        "smell": "Paper and winter frost.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Locking File 44-B double-keyed inside West 46th Street four weeks ago."],
                    "emotions": {
                        "surface_emotion": "grave_dry_approval",
                        "hidden_underlying_emotion": "real_respect_for_how_far_julian_has_walked_past_his_old_self",
                    },
                    "needs": ["Head cleanly out before matinee half-hour crowds the lobby"],
                    "intentions": "Nod once to Martha and Daniel and catch the 7 train home.",
                    "internal_monologue": "He put October twenty-twenty-three in his own hand with zero lawyer grease. Good man. Now let us see London hold up its end.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed steadiness noticing her old knot of anger loosen a fraction without erasing memory.",
                    "whole_life_pressure": "BBC script prep waits on her kitchen table in Islington.",
                    "sensory_perceptions": {
                        "sight": "The crisp PDF of Julian's handwritten disclosure sitting clean on her Sloane Square monitor.",
                        "hearing": "Tessa tapping her pen sharply while warning Martha about Monday's board chair.",
                        "touch_and_kinesthetics": "Warm trackpad under her fingertips as she drops her observer signature onto the charter.",
                        "smell": "Rain-damp London brick and tea.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Walking out of the Donmar loft into October rain three years ago swearing nobody had a record of what happened."],
                    "emotions": {
                        "surface_emotion": "cool_exacting_composure",
                        "hidden_underlying_emotion": "quiet_vindication_putting_permanent_rules_into_london_theater",
                    },
                    "needs": ["Ensure Tessa's board chair reads Exhibit A before Alistair Finch arrives Monday afternoon"],
                    "intentions": "Hand-deliver a printed copy of the signed charter to Tessa's assistant and stay strictly watchful.",
                    "internal_monologue": "October twenty-twenty-three sits in permanent Royal Court minutes now. Nobody gets to pretend it never happened, and nobody gets to use it in the dark either.",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Razor strategic adrenaline enjoying a fair institutional fight against Mayfair money.",
                    "whole_life_pressure": "Packing a light carry-on for a quiet midweek New York trip nobody knows about yet.",
                    "sensory_perceptions": {
                        "sight": "Martha's tense posture beside Julian when Nadia Osei's name landed.",
                        "hearing": "Greg Okafor's grounded baritone verifying File 44-B.",
                        "touch_and_kinesthetics": "Smooth fountain pen rolling neatly across her Sloane Square blotter.",
                        "smell": "Old library books and tea.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beating a commercial syndicate to a landmark Royal Court premiere in 2018 by showing up in person."],
                    "emotions": {
                        "surface_emotion": "brisk_tactical_command",
                        "hidden_underlying_emotion": "deep_determination_to_verify_st_mark_live_on_wednesday",
                    },
                    "needs": ["Get the signed packet onto her board chair's desk by Monday 9 AM London time"],
                    "intentions": "Circulate the ratified charter tonight and fly to JFK Tuesday evening quietly.",
                    "internal_monologue": "Exhibit A is bulletproof. Now if I sit quietly in Row Ten at St. Mark Wednesday afternoon, Alistair's whisper campaign dies on Monday's vote.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial long-game patience watching St. Mark's weekly gross percentage trickle closer to 92.0%.",
                    "whole_life_pressure": "Reviewing quarterly Zurich theater holdings alongside Alistair Finch's Friday evening call.",
                    "sensory_perceptions": {
                        "sight": "Paragraph 7's weekly Broadway escrow accounting feed queued for Monday 9 AM delivery.",
                        "hearing": "Quiet snow brushing his Zurich study glass.",
                        "touch_and_kinesthetics": "Heavy bound Season 1 St. Mark seed-development binder resting open to Clause 14 on his mahogany desk.",
                        "smell": "Aged paper and dry cigar cedar.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Telling Martha Rosen on Opening Week morning that winter snow would test her 92% floor harder than critics ever could."],
                    "emotions": {
                        "surface_emotion": "icy_unhurried_precision",
                        "hidden_underlying_emotion": "cold_satisfaction_holding_clause_14_uk_option_tail_in_reserve",
                    },
                    "needs": ["Pass Monday morning's St. Mark gross sheet cleanly to Finch and authorize London solicitors on Clause 14 if Royal Court moves forward"],
                    "intentions": "Email Clause 14's exact UK right-of-first-refusal citation to Alistair Finch's London solicitors Sunday evening.",
                    "internal_monologue": "Julian turned down three hundred thousand in a service hallway. Admirable. Let us see how admirably Royal Court handles Clause Fourteen once my solicitors put it on Tessa Byrne's desk.",
                    "offscreen_activity": "Opens his bound Season 1 seed-development binder in Zurich to Clause 14 (the 18-month UK right-of-first-refusal tail on The Glass Porch) and prepares to transmit it to Alistair Finch's solicitors.",
                },
            ],
        },
        "screenplay_beat": {"script": script72},
        "player_handoff": {
            "active_dilemma": "The Sloane Square Open-Minutes Charter (trg_royal_court_open_minutes) is ratified with Equity File 44-B attached, yet Finch is meeting Tessa's board chair and briefing Nadia Osei Monday while St. Mark's winter tally closes tomorrow.",
            "prompt": "Fast-forward thirty hours and twenty minutes to Sunday afternoon at 5:30 PM on St. Mark's stage after Week Four's matinee closes at 92.3%—just 0.3 points above Martha's fatal floor.",
        },
    }

    return [(p69, beat69), (p70, beat70), (p71, beat71), (p72, beat72)]


def build_chunk_07_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 73-76: 92.3% Winter Margin & London Flight Squeeze, Grove Street Intimacy (50% Soft-Erotic + Fade-to-Black), Dawn Aftermath & Leak, Nadia Osei Open-Door Reckoning."""

    # =========================================================================
    # BEAT 73: Sun Dec 13, 2026 - 17:30:00Z (+1 day 6 hours 20 minutes)
    # St. Mark Rehearsal Stage / Backstage Apron after Week Four Sunday Matinee.
    # Week Four closes at 92.3% (0.3% above lender default!); Wednesday snow
    # group cancellations project 91.4%; Tessa texts demanding Julian fly to
    # London Monday Dec 21 for a four-day board hearing; Naomi overhears Martha
    # fretting over billing an unannounced standby and confronts her cleanly.
    # =========================================================================
    p73 = (
        "I fast-forward thirty hours and twenty minutes past Week Four's closing Sunday matinee to Sunday afternoon, "
        "December 13, at 5:30 PM on St. Mark's quiet work-lit stage apron as Claire prints Week Four's final tally "
        "at ninety-two-point-three percent, only three-tenths above Martha's lender default line, while two snow-day "
        "group cancellations drop next Wednesday's matinee forecast to ninety-one-point-four percent. Watching Naomi "
        "Delgado step out from the wings right as Martha mutters about hiding a standby's name behind a lobby insert "
        "and my phone buzzes with Tessa Byrne's text summoning me to London on Monday December twenty-first for four "
        "days, I look evenly across Martha, Naomi, Rafael, and Simone without dodging a single cost: "
        '"Nobody hides Naomi behind a lobby asterisk, Martha; audiences smell apology faster than empty seats, and '
        'we announce her January showcase matinee proudly beside Rafael\'s name. And before anybody reads it off my '
        'screen second-hand, Tessa Byrne just texted that Royal Court\'s board chair wants me in London Monday '
        'December twenty-first for four days opposite Alistair Finch. Simone, I know exactly what Monday the '
        'twenty-first takes off our calendar, and we are not pretending that flight does not hurt."'
    )
    script73 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - LATE AFTERNOON",
        "",
        "Post-matinee chill settles across the painted porch. Claire hands Martha Week Four's printed wrap beside Rafael and Simone while Naomi Delgado steps cleanly out from stage-right wings carrying her marked prompt-book.",
        "",
        "CLAIRE",
        f"""Week Four official close: ninety-two-point-three percent, Martha. Three-tenths clear of default, and two New Jersey bus groups just canceled next Wednesday's snow matinee, pulling Wednesday forecast to ninety-one-point-four unless rush picks up. {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "week_4_capacity_92_3pct_wednesday_projected_91_4pct"}, "Week Four closed just 0.3 points above default while snow cancellations pushed Wednesday matinee forecasts below 92%")}""",
        "",
        "MARTHA",
        f"""Ninety-one-point-four on Wednesday means we have zero margin left to gamble in January! When Naomi takes her showcase matinee, we keep the marquee untouched and slip a standard white insert inside the Playbill so subscribers do not ask for refunds! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "weary_unbought_solidarity -> cornered_margin_panic"}, "Dropping within 0.3 points of default triggered Martha to try hiding Naomi's name behind a Playbill insert")}""",
        "",
        "Naomi stops dead on the painted porch step, chin crisp and unblinking.",
        "",
        "NAOMI",
        f"""Tuesday morning you promised two-inch lobby letters if I earned the floor, Martha. Hide me behind a white apology slip and half the orchestra walks in resenting me before I breathe my first line. Back your own cast or put finalist two back on the phone right now. {sc("M", "person_or_agent", "npc_naomi", 25, {"emotional": "cool_focused_intensity -> razor_indignant_challenge"}, "Naomi confronted Martha directly for trying to renege on open billing behind a Playbill insert")}""",
        "",
        "Julian's phone buzzes sharply in his palm with Tessa Byrne's London text. He reads it once in plain view and looks up calmly.",
        "",
        "JULIAN",
        "Nobody hides Naomi behind a lobby asterisk, Martha; audiences smell apology faster than empty seats, and we announce her January showcase matinee proudly beside Rafael's name. And before anybody reads it off my screen second-hand, Tessa Byrne just texted that Royal Court's board chair wants me in London Monday December twenty-first for four days opposite Alistair Finch. Simone, I know exactly what Monday the twenty-first takes off our calendar, and we are not pretending that flight does not hurt.",
        "",
        "Rafael steps smoothly beside Naomi on the porch step, sliding one arm across the clapboard rail.",
        "",
        "RAFAEL",
        "Julian is right, Martha. Put Naomi's name right next to mine on the January showcase board and I will walk into the lobby myself to sell Wednesday snow rush.",
        "",
        "Simone holds Julian's eyes cleanly from the stage-left edge, voice quiet, steady, and totally devoid of cheap drama.",
        "",
        "SIMONE",
        f"""Four days in London starting December twenty-first wipes out our quiet week before New Year's, right before my Montreal dates jump into early March. Go fight for Royal Court, Julian, you earned that seat. Just remember tomorrow is Monday dark day, and when you unlock Grove Street tomorrow night, leave Tessa Byrne and ninety-two-point-three percent on Forty-Fourth Street. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "candid_pressured_resolve -> steady_testing_warmth", "knowledge_gained": "Learned Tessa Byrne summoned Julian to London for four days starting Dec 21, wiping out their quiet holiday week"}, "Simone accepted Julian's Dec 21 London summons without guilt-tripping him while invoking their Monday Grove Street parity")}""",
        "",
        "MARTHA",
        "Alright, Naomi, full announcement on the lobby board. God help us all if Wednesday's storm turns into a real nor'easter.",
    ])

    beat73 = {
        "turn_metadata": {
            "beat_id": 73,
            "scene_title": "The Nine-Twelve Margin",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-12-13T17:30:00Z",
            "in_world_day_label": "Sunday, Dec 13, 2026 | 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 6 hours 20 minutes",
            "calendar_check": "Advances monotonically +1d 6h 20m from Saturday Dec 12 11:10:00Z mezzanine to Sunday Dec 13 17:30:00Z mainstage post-matinee.",
            "why_cut_here": "Brings every active pressure to a knife-edge at once: Week Four finishes 0.3 points above default (92.3%), Wednesday's snow forecast dips below 92% (91.4%), Martha backslides briefly toward hiding Naomi behind a Playbill insert, and Tessa summons Julian to London Dec 21 straight across Julian and Simone's holiday week.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants to hide standby billing to prevent refunds; Naomi demands open billing parity; Julian wants honest alignment across St. Mark, London, and Simone.",
                    "what_if_they_fail": "Hiding Naomi destroys standby trust and violates the spirit of trg_standby_sovereignty_clause; hiding Tessa's Dec 21 text would poison trg_offstage_parity_vow.",
                    "why_now": "Week Four just closed at 92.3% with Wednesday snow forecasts at 91.4% and Tessa's London hearing locked for Dec 21.",
                },
                "value_charge_flip": "winter_buffer: thin -> razor_edge_0_3_points",
                "active_opposition_and_clock": "92.3% close + 91.4% Wednesday snow projection + Monday Dec 21 London board summons.",
                "someone_behaves_badly": "Panicking at 91.4% Wednesday projections, Martha tries to walk back her Tuesday promise and hide Naomi Delgado behind an anonymous Playbill insert.",
            },
            "core_problem": "IS: Three competing clocks (Wednesday's snow forecast, January's accelerated standby showcase, and Dec 21 London hearings) are colliding simultaneously. SHOULD: Transparency and adult parity must hold even when everyone's calendar bleeds.",
            "pressure_and_dilemma": "Julian must fly to London Dec 21 to beat Finch's lobby while leaving Martha and Rafael staring down winter snow—and costing himself and Simone their last unhurried week before early March Montreal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi challenges Martha's Playbill-insert backslide directly; Julian and Rafael hold the line for full public billing alongside Martha's 92% floor.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Tessa's Dec 21 board summons activates transatlantic travel right inside the 10-day commercial clock.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both halves (92% domestic floor at 92.3% and Royal Court Dec 21 hearing) squeeze together.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Collides directly with trg_london_open_door_compact as Dec 21 London erases their solstice week; Simone invokes Monday night at Grove Street explicitly.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian is summoned to London Dec 21 for four days right across their planned quiet week",
                        "Week Four closed at 92.3% and Wednesday snow projections dipped to 91.4%",
                        "Julian backed Naomi Delgado openly against Martha's Playbill insert",
                    ],
                    "falsely_believes": [
                        "Julian will easily drop London spreadsheets at the door tomorrow night on Grove Street",
                    ],
                    "hides": [
                        "Quiet sting realizing how few unhurried nights they have left before London and early March Montreal split them across two continents",
                    ],
                    "must_not_know": [
                        "That Monday morning Arthur Lindholm will forward St. Mark's exact 92.3% gross sheet to Alistair Finch and Nadia Osei",
                    ],
                    "nested_tom": [
                        "Simone believes Julian told her Tessa's text immediately specifically to honor their Grove Street key parity",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "Martha blinked under 91.4% projections, and both Julian and Rafael backed her full lobby billing without flinching",
                    ],
                    "falsely_believes": [
                        "Her first live performance in front of a Broadway crowd is still a month away in mid-January",
                    ],
                    "hides": [
                        "Fierce growing loyalty to Rafael and Julian for backing her public dignity right in front of the producer",
                    ],
                    "must_not_know": [
                        "That Wednesday's snowstorm is about to put her onstage seventy-two hours from now",
                    ],
                    "nested_tom": [
                        "Naomi believes Martha respects people who fight back far more than people who nod politely",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Week Four closed at 92.3% and Wednesday projects 91.4%",
                        "She must honor full public billing for Naomi's showcase",
                    ],
                    "falsely_believes": [
                        "Her Monday morning weekly gross sheet is strictly confidential inside St. Mark accounting and Paragraph 7 escrow",
                    ],
                    "hides": [
                        "Sharp cold panic watching her cushion drop from 99.4% to 93.4% to 92.3% in three weeks",
                    ],
                    "must_not_know": [
                        "That Lindholm's Zurich office receives Paragraph 7's Monday gross report and will hand 92.3% straight to Alistair Finch",
                    ],
                    "nested_tom": [
                        "Martha believes pulling Lindholm's old binder tomorrow morning will clear up Finch's vague legal hint quickly",
                    ],
                },
            },
            "cause_and_effect": "Saturday ratified Royal Court's charter while winter sleet thinned Midtown traffic -> Because of that, Week Four closes at 92.3% with Wednesday projecting 91.4% and Tessa summons Julian to London Dec 21 -> Irreversible consequence: Martha's margin panic collides with Naomi's dignity while transatlantic schedules squeeze Julian and Simone right before Monday dark day.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gets angry and accuses Julian of choosing London over her.",
                    "original_chosen_reaction": "Tells him plainly to go fight for Royal Court because he earned it, then draws one crystal-clear boundary for tomorrow night at Grove Street.",
                    "new_light_reframe": "Shows rare adult emotional maturity while raising the real stakes of Monday night's parity test.",
                    "voice_fingerprint_check": "Grounded, unsentimental warmth ('leave Tessa Byrne and ninety-two-point-three percent on Forty-Fourth Street').",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Feels hurt silently in the wings.",
                    "original_chosen_reaction": "Steps straight onto the porch step and tells Martha to back her cast or put finalist two back on the phone right now.",
                    "new_light_reframe": "Confirms Naomi refuses to shrink even when the theater is 0.3 points above default.",
                    "voice_fingerprint_check": "Blunt working-actress edge ('white apology slip').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Tight mental tug-of-war trying to hold 92.3%, Dec 21 London, and Simone's quiet gaze inside one frame.",
                    "whole_life_pressure": "Tomorrow is Monday dark day—the one quiet night before Tuesday's week-five crunch begins.",
                    "sensory_perceptions": {
                        "sight": "92.3% printed sharp in black ink on Claire's wrap sheet; Simone's steady eyes across the stage apron.",
                        "hearing": "Rafael's easy voice backing Naomi beside the porch rail.",
                        "touch_and_kinesthetics": "Warm phone vibrating once more in his coat pocket before going silent.",
                        "smell": "Cold draft from the loading dock and old pine.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Simone handing him her ordinary Grove Street brass spare key on Beat 64 without a single condition."],
                    "emotions": {
                        "surface_emotion": "steady_accountable_command",
                        "hidden_underlying_emotion": "real_ache_losing_their_holiday_week_to_london_board_politics",
                    },
                    "needs": ["Honor Simone's Grove Street boundary tomorrow night without bringing spreadsheets through the door"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed adult realism balancing fierce pride in Julian's London fight against quiet longing for unhurried time together.",
                    "whole_life_pressure": "Montreal visa biometrics appointment is booked for Wednesday morning before matinee.",
                    "sensory_perceptions": {
                        "sight": "Julian reading Tessa's text openly instead of pocketing his phone.",
                        "hearing": "Martha conceding Naomi's lobby board with a weary sigh.",
                        "touch_and_kinesthetics": "Heavy wool scarf coiled neatly against her throat.",
                        "smell": "Stage rosin and damp snow.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Their unmasked Thursday Opening Night at Grove Street when rain tapped West Village brick."],
                    "emotions": {
                        "surface_emotion": "composed_generous_candor",
                        "hidden_underlying_emotion": "quiet_need_to_know_julian_can_still_be_present_when_two_careers_pull_hard",
                    },
                    "needs": ["Have one completely unscheduled Monday night with Julian free of London and box-office grids"],
                    "intentions": "Test gently tomorrow night whether Julian actually leaves the strategist clipboard outside her hallway.",
                    "internal_monologue": "He told me straight on the stage apron without flinching. Good. Tomorrow night I find out if he can actually put the calendar down when he uses my spare key.",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce working-actor resolve hardened by Martha's brief wobble.",
                    "whole_life_pressure": "She memorized all forty-two Act Two cues over the weekend and wants two extra hours with Rafael Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Rafael sliding beside her on the porch step in full view of Martha.",
                        "hearing": "Julian refusing any lobby asterisk cleanly.",
                        "touch_and_kinesthetics": "Heavy spiral prompt-book snug beneath her left arm.",
                        "smell": "Cold theater dust and pine.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Being listed on a tiny white slip in Chicago three years ago while an audience sighed audibly at curtain."],
                    "emotions": {
                        "surface_emotion": "unflinching_professional_steel",
                        "hidden_underlying_emotion": "deep_real_respect_for_rafael_and_julian_having_her_back",
                    },
                    "needs": ["Sharpen Act One and Act Two cold before mid-January"],
                    "intentions": "Book Tuesday morning diagonal drills with Rafael and Claire.",
                    "internal_monologue": "They did not blink once. Neither Julian nor Rafael. Fine, Martha—when my name goes up on that board, nobody is asking for a refund.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Raw winter cash-flow pressure momentarily outrunning her better instincts before the cast checks her cleanly.",
                    "whole_life_pressure": "National Weather Service just upgraded Wednesday's coastal system to a winter storm watch.",
                    "sensory_perceptions": {
                        "sight": "91.4% highlighted in thin yellow marker on Claire's Wednesday projection line.",
                        "hearing": "Rafael promising to sell snow rush in the lobby himself.",
                        "touch_and_kinesthetics": "Cold clipboard rim resting against her ribs.",
                        "smell": "Old wool and cold backstage cement.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Getting checked by this exact ensemble on Saturday when she tried to slap a non-compete on Simone."],
                    "emotions": {
                        "surface_emotion": "chastened_wry_grit",
                        "hidden_underlying_emotion": "genuine_dread_about_wednesday_coastal_storm",
                    },
                    "needs": ["Keep Wednesday above 92% and audit Lindholm's old Season 1 binder Monday morning"],
                    "intentions": "Unlock her office safe first thing Monday to inspect Arthur Lindholm's old agreement.",
                    "internal_monologue": "Nine-two-point-three. Three-tenths of a point, and a coastal storm sitting off Jersey for Wednesday. Alright, Naomi, you get your big letters. Just pray the subways keep running.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep creative flow hammering through Scene Two of Winter Quarters.",
                    "whole_life_pressure": "His Dramatists Guild agent just called asking if Royal Court wants first refusal on Winter Quarters.",
                    "sensory_perceptions": {
                        "sight": "Twenty-two fresh yellow pages spread cleanly across his Brooklyn kitchen table.",
                        "hearing": "Winter wind rattling his fire-escape slats.",
                        "touch_and_kinesthetics": "Smooth fountain pen moving fast across rag paper.",
                        "smell": "Brewed black tea and cold radiator iron.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Hannah Doyle speaking with razor clarity on Saturday's London wire."],
                    "emotions": {
                        "surface_emotion": "absorbed_quiet_intensity",
                        "hidden_underlying_emotion": "startled_realization_that_the_lead_role_in_winter_quarters_sounds_unmistakably_like_hannah_doyle",
                    },
                    "needs": ["Finish Scene Two tonight while the voice is blazing clean"],
                    "intentions": "Bring the complete first act draft to St. Mark Tuesday afternoon for Julian to read.",
                    "internal_monologue": "Strange. I started writing this woman on two yellow sheets in Row Four, and half her cadence sounds like Dublin steel in a London rainstorm. Keep writing, Daniel.",
                    "offscreen_activity": "Drafts four more yellow pages of Winter Quarters in Brooklyn, realizing its fierce female lead carries Hannah Doyle's exact unsentimental cadence.",
                },
            ],
        },
        "screenplay_beat": {"script": script73},
        "player_handoff": {
            "active_dilemma": "Week Four closed at 92.3% with Wednesday projecting 91.4% and Tessa summoning Julian to London Dec 21 across their holiday week; Monday dark-day night at Grove Street tests trg_offstage_parity_vow directly.",
            "prompt": "Jump ahead twenty-eight hours and forty-five minutes to Monday dark-day night at 10:15 PM at Simone's Grove Street walk-up, unlocking her door for the first time with Beat 64's ordinary brass spare key.",
        },
    }

    # =========================================================================
    # BEAT 74: Mon Dec 14, 2026 - 22:15:00Z (+1 day 4 hours 45 minutes)
    # Simone's Grove Street Walk-Up, Monday dark-day night.
    # Direct Season 1 Beat 64 callback: ordinary brass Grove Street spare key!
    # CONSENSUAL ADULT INTIMACY PART 1: 50% Non-Graphic Soft-Erotic Literary Prose
    # + 50% Crisp HBO Fade-to-Black!
    # trg_offstage_parity_vow fires live: Julian catches himself grid-mapping
    # London Dec 21 vs. March Montreal flights; Simone stops him cleanly;
    # Julian drops all armor and admits real human fear of crossing an ocean
    # away from the one honest room he belongs to.
    # =========================================================================
    p74 = (
        "I step forward twenty-eight hours and forty-five minutes past a grinding Monday of London legal revisions "
        "to Monday night, December 14, at 10:15 PM inside Simone's quiet fourth-floor Grove Street walk-up, turning "
        "the ordinary brass spare key she placed in my palm three weeks ago inside her deadbolt while winter sleet "
        "mists West Village brick outside. Stepping into the warm amber lamplight and catching myself halfway through "
        "laying out Heathrow return flights beside her early-March Montreal camera dates like a production grid, I "
        "stop cold the instant Simone lifts two calm fingers under our Offstage Parity Rule, set my folded flight "
        "itinerary face-down on the kitchen counter out of reach, and speak without a shred of director's armor: "
        '"You caught me dead to rights, Simone. I walked through your door with a brass house key and immediately '
        'started blocking December twenty-first against Montreal like Claire\'s callboard. Here is the plain truth '
        'without a single schedule grid hiding it: flying across an ocean right before you leave for Quebec scares '
        'me more than Arthur Lindholm ever did. I have zero interest in caging your calendar; for the first '
        'time in my adult life belonging inside one honest room with you matters more to me than winning London."'
    )
    script74 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "One amber reading lamp warms tall West Village glass beaded with freezing mist. Julian slips Simone's ordinary brass spare key back into his coat pocket and sets his folded Heathrow flight sheet face-down across the oak counter as Simone watches calmly from the doorway in a soft cream knit.",
        "",
        "SIMONE",
        f"""Stop right there, Julian. Three minutes past my deadbolt and you are already cross-referencing Heathrow arrivals against Quebec snow permits like a rehearsal grid. Look at the brass key in your pocket; I did not hand you a stage manager's clipboard on white spike tape. Drop the calendar and answer me straight under our rule. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "transatlantic_calendar_reflex_caught_and_disarmed_cleanly"}, "Simone invoked trg_offstage_parity_vow to halt Julian's reflexive schedule-grid defense at Grove Street", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Julian slides the folded itinerary smoothly away across the counter, meeting her dark unguarded eyes with quiet candor.",
        "",
        "JULIAN",
        "You caught me dead to rights, Simone. I walked through your door with a brass house key and immediately started blocking December twenty-first against Montreal like Claire's callboard. Here is the plain truth without a single schedule grid hiding it: flying across an ocean right before you leave for Quebec scares me more than Arthur Lindholm ever did. I have zero interest in caging your calendar; for the first time in my adult life belonging inside one honest room with you matters more to me than winning London.",
        "",
        "Simone's posture softens completely. She crosses the warm floorboards unhurriedly until her palms rest light and warm along both sides of his face.",
        "",
        "SIMONE",
        f"""There you are. That is the man I gave my spare key to, not the strategist measuring two time zones on paper. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "steady_testing_warmth -> deeply_unmasked_intimate_parity", "social_relational": "deepened_transatlantic_trust_through_unarmed_candor"}, "Julian's unmasked admission disarmed every distance between them under trg_offstage_parity_vow")}""",
        "And if we are trading honest truths tonight, London and Montreal scare me too, Julian. Two real careers pulling across cold water, zero crisis gluing us in place, only what we choose when the lamps go low. Now let the sleet stay outside the glass and come closer.",
        "",
        "She tilts her face up as his mouth meets hers in a slow, unhurried kiss rich with quiet warmth and steady breath. His palms glide down the soft knit at her waist, drawing her flush against his chest while her fingertips curl gently through the dark hair at his nape. Warm lips trace slowly along the flushed curve of her jaw down to the heated hollow of her neck and smooth collarbone as she leans into his touch with a soft, unguarded exhale.",
        "",
        "SIMONE",
        "No hurry, Julian. No London clocks, no ninety-two-percent sheets, just your hands warm against my skin and the radiator humming. Stay right here with me tonight.",
        "",
        "Warm fingers ease the soft cream knit gently off one heated shoulder as she kisses him again slow and deep, guiding him unhurriedly out of the amber lamplight into the quiet bedroom.",
        "",
        "FADE TO BLACK.",
    ])

    beat74 = {
        "turn_metadata": {
            "beat_id": 74,
            "scene_title": "The Grove Street Key, Tested",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-12-14T22:15:00Z",
            "in_world_day_label": "Monday, Dec 14, 2026 | 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 4h 45m from Sunday Dec 13 17:30:00Z mainstage to Monday Dec 14 22:15:00Z Grove Street walk-up.",
            "why_cut_here": "Pays off Beat 64's Grove Street spare house key under real Season 2 strain: Julian slips briefly into his strategist reflex mapping transatlantic grids, Simone stops him cleanly under trg_offstage_parity_vow, and Julian chooses authentic belonging over control—delivering an unhurried consensual adult intimacy beat (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black).",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to drop his transatlantic schedule armor and meet her honestly as an equal; Julian wants genuine connection without trying to control March or December.",
                    "what_if_they_fail": "If Julian hides behind London/Montreal logistics, trg_offstage_parity_vow snaps back into defensive distance before two oceans even separate them.",
                    "why_now": "Monday dark day—their last unhurried evening together before Tuesday's press storm and next week's London summons.",
                },
                "value_charge_flip": "transatlantic_strain: logistic_armor -> unmasked_adult_belonging",
                "active_opposition_and_clock": "Approaching Dec 21 London flight + early-March Montreal film shoot + off-screen Finch/Lindholm Monday leak ticking toward dawn.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Competing transatlantic careers tempt Julian back into treating love like a scheduling problem he can solve on paper. SHOULD: Authentic adult parity demands naming fear plainly without reaching for control.",
            "pressure_and_dilemma": "Even as they choose each other freely in the amber quiet, dawn brings real institutional fire from London and Manhattan.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires directly as Simone stops Julian's schedule-grid dodge; Julian honors the rule completely without tricks or ego defense.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Held outside the Grove Street threshold tonight while colliding directly with their personal holiday week.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Dormant on Monday dark day ahead of Tuesday afternoon put-in drills.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Offscreen in London, Finch meets Tessa's board chair and briefs Nadia Osei while Julian stays unarmed at Grove Street.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted plainly that transatlantic distance scares him because belonging with her matters more than winning London",
                        "She admitted openly that London and Montreal scare her too",
                    ],
                    "falsely_believes": [
                        "Tuesday morning will start with quiet coffee and reading her Montreal script page before evening call",
                    ],
                    "hides": [
                        "Deep quiet joy feeling zero trace of Julian's old director armor inside her apartment",
                    ],
                    "must_not_know": [
                        "That Nadia Osei just finished interviewing Alistair Finch and is drafting a 7:15 AM fact-check email citing St. Mark's leaked 92.3% gross",
                    ],
                    "nested_tom": [
                        "Simone believes naming their fear openly tonight makes crossing an ocean infinitely survivable",
                    ],
                },
            },
            "cause_and_effect": "Tessa's Dec 21 London summons collided with Simone's early-March Montreal shoot in Beat 73 -> Because of that, Julian arrives on Monday dark day reflexively mapping flights until Simone invokes trg_offstage_parity_vow, stripping away every defense -> Irreversible consequence: both claim unmasked adult belonging before Tuesday dawn drops Finch's press ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Pretends she is totally fearless about distance or gives a melodramatic ultimatum.",
                    "original_chosen_reaction": "Stops his flight-grid reflex gently under their rule, then matches his vulnerability by admitting London and Montreal scare her too before pulling him close.",
                    "new_light_reframe": "Makes adult sensuality an extension of genuine psychological honesty rather than escape.",
                    "voice_fingerprint_check": "Quiet, razor-clear West Village intimacy ('I did not hand you a stage manager's clipboard on white spike tape').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant physical exhale the second he drops the flight itinerary and stops managing tomorrow.",
                    "whole_life_pressure": "Heathrow flight hold expires Wednesday afternoon; London legal proofs wait in his bag by the door.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight softening West Village glass; Simone's warm dark eyes inches away.",
                        "hearing": "Cast-iron radiator humming steady beneath freezing rain outside.",
                        "touch_and_kinesthetics": "Warm palms resting along his jaw; soft cream knit yielding beneath his hands.",
                        "smell": "Cedar soap, warm skin, rain-cold brick outside the sash.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Using the brass house key she placed in his empty palm under St. Mark's ghost light."],
                    "emotions": {
                        "surface_emotion": "unguarded_present_tenderness",
                        "hidden_underlying_emotion": "deep_settled_wonder_that_honest_belonging_needs_zero_control",
                    },
                    "needs": ["Stay wholly present inside this room until morning"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical warmth answering Julian's immediate surrender of every schedule trick.",
                    "whole_life_pressure": "One printed scene from Katrin Lindstrom's Montreal script sits folded on her kitchen table for morning coffee.",
                    "sensory_perceptions": {
                        "sight": "The folded Heathrow flight sheet turned cleanly face-down out of reach across the oak counter.",
                        "hearing": "The low hum of her radiator and Julian's steady breath against her neck.",
                        "touch_and_kinesthetics": "Warm lips gliding gently along her neck and smooth collarbone; his steady palms at her waist.",
                        "smell": "Cold December wool fading into skin warmth and faint cedar.",
                        "taste": "Clean warmth.",
                    },
                    "triggered_memories": ["Standing on white spike tape on Beat 64 choosing an ordinary house key over every Svengali myth."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_desire",
                        "hidden_underlying_emotion": "serene_certainty_that_she_is_loved_without_being_possessed",
                    },
                    "needs": ["Hold onto this unhurried closeness before Tuesday morning restarts both cities"],
                    "intentions": "Guide him quietly into the bedroom and wake up beside him over coffee and her Montreal script page.",
                    "internal_monologue": "He put the flight sheet face-down the second I asked. No pride, no parry, just the truth. Tonight belongs only to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic radar spotting Arthur Lindholm's fingerprints all over Alistair Finch's Monday press briefing.",
                    "whole_life_pressure": "Filing deadline for Wednesday's Arts print edition sits at Tuesday 5 PM.",
                    "sensory_perceptions": {
                        "sight": "Two screens open in her Brooklyn study: Finch's Harbour Lease press release and an anonymous PDF showing St. Mark's exact 92.3% Week Four gross.",
                        "hearing": "Quiet midnight radiator hiss.",
                        "touch_and_kinesthetics": "Warm laptop edge resting on her lap.",
                        "smell": "Cold peppermint tea.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Julian confessing his own vanity on live tape in Beat 43 instead of spinning her."],
                    "emotions": {
                        "surface_emotion": "crisp_skeptical_focus",
                        "hidden_underlying_emotion": "determined_fairness_to_give_julian_and_martha_a_clean_tuesday_morning_right_of_reply",
                    },
                    "needs": ["Send a clear 7:15 AM fact-check email to Julian and Martha before printing a word about 92.3%"],
                    "intentions": "Queue her Tuesday 7:15 AM fact-check email citing Finch's West End casting, the leaked 92.3% gross, and the claim Julian is shopping Daniel's next play to London.",
                    "internal_monologue": "Funny how Alistair Finch knows St. Mark's exact decimal percentage twelve hours after Sunday matinee. Still, ninety-two-point-three is real math. Let us hear Martha and Julian explain it at noon.",
                    "offscreen_activity": "Finishes verifying Alistair Finch's Monday London press briefing and queues a sharp 7:15 AM Tuesday fact-check email to Julian and Martha citing St. Mark's leaked 92.3% capacity.",
                },
            ],
        },
        "screenplay_beat": {"script": script74},
        "player_handoff": {
            "active_dilemma": "After an unmasked Monday night on Grove Street honoring trg_offstage_parity_vow, dawn arrives alongside Nadia Osei's 7:15 AM fact-check exposing a leaked 92.3% box-office sheet.",
            "prompt": "Cut nine hours and five minutes past the fade-to-black to Tuesday morning at 7:20 AM in Simone's sunlit Grove Street kitchen for the psychological aftermath and Nadia's arriving fact-check.",
        },
    }

    # =========================================================================
    # BEAT 75: Tue Dec 15, 2026 - 07:20:00Z (+9 hours 5 minutes)
    # Simone's Grove Street Walk-Up, Dawn Aftermath (FADE IN).
    # CONSENSUAL ADULT INTIMACY PART 2: Crisp HBO Fade-In Psychological Reckoning!
    # Simone shares one printed page from Katrin Lindstrom's Montreal script
    # purely as peer-to-peer reader; then Nadia Osei's 7:15 AM fact-check drops:
    # Finch announced his West End star AND leaked St. Mark's exact 92.3% dip +
    # accused Julian of quietly shopping Daniel's new play to London!
    # =========================================================================
    p75 = (
        "I cut nine hours and five minutes past the fade-to-black to Tuesday morning, December 15, at 7:20 AM inside "
        "Simone's bright winter-lit Grove Street kitchen, pouring two stoneware mugs of hot black coffee while pale "
        "December sunlight crosses the oak table beside a single printed scene from Katrin Lindstrom's Montreal film "
        "script that Simone slid over for my honest peer reaction. Right as both our phones light up on the wood "
        "with Nadia Osei's seven-fifteen AM pre-publication fact-check citing Alistair Finch's West End casting "
        "reveal alongside St. Mark's exact leaked ninety-two-point-three percent gross and a claim that I am quietly "
        "shopping Daniel's new play to London before Broadway stabilizes, I read Nadia's email once cleanly without "
        "flinching and meet Simone's razor-sharp morning eyes across the mugs: "
        '"First, your Montreal scene page is devastating precisely because Katrin never lets her character ask for '
        'pity; do not let anybody soften that final line in Quebec. Second, read Nadia\'s second paragraph cleanly: '
        'only three places on earth had ninety-two-point-three percent yesterday morning, and one of them is Arthur '
        'Lindholm\'s bound Paragraph Seven accounting feed in Zurich. I am texting Martha, Daniel, and Claire right '
        'now to invite Nadia Osei straight into St. Mark\'s mezzanine at twelve-thirty today, no ducking, no lawyer '
        'statements, straight daylight."'
    )
    script75 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - MORNING",
        "",
        "FADE IN.",
        "",
        "7:20 AM. Pale December sun slants across the oak kitchen table over two steaming mugs and one printed Montreal script page. Simone sits curled in a dark wool robe, hair loose over her shoulder, sliding her lit phone cleanly beside Julian's mug.",
        "",
        "SIMONE",
        "Morning after the calmest night we have had in a month, and Nadia Osei beats our coffee maker by five minutes. Alistair Finch just announced an Olivier winner for The Harbour Lease at the Duke of York's, and somehow Nadia has our exact ninety-two-point-three percent Sunday decimal plus an anonymous London quote claiming you are shopping Daniel's next play overseas while St. Mark wobbles.",
        "",
        "JULIAN",
        "First, your Montreal scene page is devastating precisely because Katrin never lets her character ask for pity; do not let anybody soften that final line in Quebec. Second, read Nadia's second paragraph cleanly: only three places on earth had ninety-two-point-three percent yesterday morning, and one of them is Arthur Lindholm's bound Paragraph Seven accounting feed in Zurich. I am texting Martha, Daniel, and Claire right now to invite Nadia Osei straight into St. Mark's mezzanine at twelve-thirty today, no ducking, no lawyer statements, straight daylight.",
        "",
        "Simone wraps both hands around her warm mug, letting out a quiet, sharp laugh of pure recognition.",
        "",
        "SIMONE",
        f"""Look at you answering my Montreal page first before touching Arthur Lindholm's press ambush. Five weeks ago you would have spent twenty minutes pacing my kitchen drafting a counter-leak before noticing my coffee was cold. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "deeply_unmasked_intimate_parity -> lucid_grounded_partnership", "knowledge_gained": "Read Nadia Osei's 7:15 AM fact-check exposing the leaked 92.3% gross and Finch's claim Julian is abandoning Broadway for London"}, "Simone registered Julian's calm peer-level priority and immediate transparent response to Finch's press leak")}""",
        "And notice how smart Finch's timing is, Julian. He did not lie about ninety-two-point-three percent, and he did not lie about Winter Quarters existing. He just stitched two real facts together right before Nadia asks what happens to St. Mark when I fly to Montreal.",
        "",
        "Julian's phone buzzes sharply on the oak table with an immediate reply from Martha reading 'Checked audit log. Paragraph 7 feed hit Zurich 9:01 AM Monday. I will murder Arthur. Bring Nadia at 12:30.' Simone reads it sideways and shakes her head once.",
        "",
        "SIMONE",
        "Martha is already awake and breathing fire. Remember one thing at twelve-thirty, Julian: Nadia does not buy speeches anymore, only live proof. If she asks whether St. Mark can survive my six weeks in Quebec, do not argue with her. Let her watch Naomi Delgado work.",
        "",
        "She reaches across the warm wood, brushing her fingertips lightly over the back of his hand once before lifting her mug.",
        "",
        "SIMONE",
        "Drink your coffee while it is hot. Two cities are wide awake now.",
    ])

    beat75 = {
        "turn_metadata": {
            "beat_id": 75,
            "scene_title": "Dawn Ledger on Grove Street",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2026-12-15T07:20:00Z",
            "in_world_day_label": "Tuesday, Dec 15, 2026 | 7:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 5 minutes",
            "calendar_check": "Advances monotonically +9h 5m past Beat 74's fade-to-black from Monday Dec 14 22:15:00Z to Tuesday Dec 15 07:20:00Z Grove Street kitchen.",
            "why_cut_here": "Delivers the crisp HBO fade-in psychological aftermath: Julian honors Simone's Montreal script page as an equal reader before answering Finch's surgical press ambush, Martha confirms Lindholm's 9:01 AM Paragraph 7 audit feed leak, and Simone hands Julian the exact bold transparent play for Nadia Osei at 12:30 PM.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Osei wants on-the-record verification of 92.3% and Winter Quarters before Wednesday print; Julian and Simone want to neutralize Finch's spin with undeniable live truth.",
                    "what_if_they_fail": "Ducking Nadia lets Finch's 'wobbling Broadway hit abandoned for London' narrative print unchallenged right before Royal Court's board vote.",
                    "why_now": "Nadia's 7:15 AM fact-check deadline hits Tuesday afternoon.",
                },
                "value_charge_flip": "morning_peace: unguarded_warmth -> sharp_transatlantic_press_crisis",
                "active_opposition_and_clock": "Nadia Osei's Wednesday print deadline + Lindholm's leaked 92.3% audit number + Finch's Harbour Lease West End casting headline.",
                "someone_behaves_badly": "Offscreen, Arthur Lindholm weaponized his legally bound Paragraph 7 weekly escrow statement by forwarding St. Mark's exact 92.3% figure from Zurich straight to Alistair Finch and Nadia Osei.",
            },
            "core_problem": "IS: Finch stitched two true facts (92.3% winter dip and Daniel's Winter Quarters draft) into a lethal press narrative right before Royal Court votes. SHOULD: Live craft in daylight must answer accurate numbers without spin or denial.",
            "pressure_and_dilemma": "Inviting Nadia Osei to watch Naomi Delgado work stakes St. Mark's public credibility directly on a rookie Broadway standby before she is scheduled to debut.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Shines in aftermath: Julian answers Simone's Montreal scene page first as a true equal peer before touching crisis management.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Finch's press strike directly targets Royal Court's 10-day commercial window by painting St. Mark as unstable.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "The 92% winter floor leak collides directly with Simone's upcoming Montreal leave in Nadia's fact-check.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Simone points directly to Naomi Delgado's sovereign work as the only honest answer to Nadia's skepticism.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Arthur Lindholm's 9:01 AM Monday Paragraph 7 audit feed leaked 92.3% straight to Finch and Nadia",
                        "Julian prioritized her Montreal film page genuinely before touching Finch's press ambush",
                        "Nadia Osei is coming to St. Mark's mezzanine at 12:30 PM today",
                    ],
                    "falsely_believes": [
                        "Naomi Delgado will meet Nadia only at a scheduled Thursday open put-in rehearsal",
                    ],
                    "hides": [
                        "Deep quiet peace noticing how completely Julian's center of gravity has shifted from ego to real craft and partnership",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne boards an evening flight from Heathrow tonight to visit St. Mark unannounced tomorrow",
                    ],
                    "nested_tom": [
                        "Simone believes Nadia Osei's natural journalist skepticism will actually respect an open-door invitation far more than a press release",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Her audit log proves Paragraph 7's 92.3% weekly sheet reached Lindholm's Zurich office at 9:01 AM Monday",
                        "Nadia Osei is invited to the mezzanine at 12:30 PM",
                    ],
                    "falsely_believes": [
                        "The leak is Lindholm's primary move against Royal Court this week",
                    ],
                    "hides": [
                        "Blazing quiet anger paired with grim realization she still has not finished reading Clause 14 of Lindholm's old binder",
                    ],
                    "must_not_know": [
                        "That Finch's London solicitors are already preparing the formal UK right-of-first-refusal filing",
                    ],
                    "nested_tom": [
                        "Martha believes exposing Lindholm's audit leak cleanly to Nadia will make Alistair Finch look petty rather than triumphant",
                    ],
                },
            },
            "cause_and_effect": "Lindholm passed Monday's 9:01 AM Paragraph 7 gross report straight to Alistair Finch -> Because of that, Nadia Osei emails a 7:15 AM fact-check hitting Grove Street at dawn -> Irreversible consequence: Julian and Martha invite Nadia directly into St. Mark's mezzanine at 12:30 PM to answer numbers with daylight and live craft.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics about Nadia writing a bad article and tells Julian to deny everything.",
                    "original_chosen_reaction": "Points out crisply that Finch did not lie about either fact, only stitched them together, and tells Julian to let Nadia watch Naomi Delgado work instead of giving speeches.",
                    "new_light_reframe": "Shows Simone's sharp strategic intelligence paired seamlessly with post-intimacy warmth.",
                    "voice_fingerprint_check": "Dry, affectionate clarity ('Nadia does not buy speeches anymore, only live proof').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Remarkable inner steadiness waking up unmasked—feeling zero panic even as Finch's press trap lands across breakfast.",
                    "whole_life_pressure": "12:30 PM mezzanine meeting with Nadia Osei, Martha, Daniel, and Claire.",
                    "sensory_perceptions": {
                        "sight": "Pale winter sunlight gilding Simone's tousled hair and the white Montreal script page beside two stoneware mugs.",
                        "hearing": "Martha's brisk incoming text buzz against solid oak.",
                        "touch_and_kinesthetics": "Brief warm brush of Simone's fingertips across the back of his hand.",
                        "smell": "Fresh black coffee and cold West Village daylight.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Reading Nadia's 7:35 AM fact-check at a kitchen counter five weeks ago right before he panicked and relapsed—choosing total daylight this time."],
                    "emotions": {
                        "surface_emotion": "lucid_unhurried_resolve",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_starting_a_fight_from_genuine_peace",
                    },
                    "needs": ["Meet Nadia cleanly at 12:30 PM with zero spin and offer open-door proof of Naomi Delgado's craft"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm lingering closeness sharpening smoothly into clear-eyed tactical partnership.",
                    "whole_life_pressure": "Morning vocal warm-up and tomorrow's early Montreal visa biometrics check in Midtown.",
                    "sensory_perceptions": {
                        "sight": "Julian's calm eyes moving cleanly from her Montreal script page to Nadia's email without a trace of old Svengali hustle.",
                        "hearing": "Distant West Village delivery trucks rolling across damp cobbles.",
                        "touch_and_kinesthetics": "Warm stoneware mug cozy between both hands.",
                        "smell": "Roasted coffee and cedar soap.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Morning after Opening Night in Beat 62 laying their two cards side by side on this exact counter."],
                    "emotions": {
                        "surface_emotion": "warm_razor_poise",
                        "hidden_underlying_emotion": "fierce_pride_in_both_julian_and_naomi_delgado",
                    },
                    "needs": ["Save her voice for tonight's show while backing Julian and Naomi cleanly"],
                    "intentions": "Finish breakfast unhurriedly and text Naomi a warm heads-up before noon.",
                    "internal_monologue": "Last time Nadia sent a seven AM fact-check, he lost his nerve at ten-forty-five. Look at him this morning. He read my Montreal page first and invited Nadia straight into the room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional resolve after Alistair Finch spent forty minutes poisoning her board chair's coffee yesterday.",
                    "whole_life_pressure": "Her Heathrow evening flight to JFK boards at 6:30 PM London time; she told only Hannah Doyle she is flying over.",
                    "sensory_perceptions": {
                        "sight": "Her packed black cabin roller standing neat beside her Sloane Square office door.",
                        "hearing": "London traffic murmuring below her window.",
                        "touch_and_kinesthetics": "Crisp boarding pass tucked into her navy coat pocket.",
                        "smell": "Wool and damp rain.",
                        "taste": "Strong Yorkshire tea.",
                    },
                    "triggered_memories": ["Watching her board chair frown faintly yesterday when Alistair whispered St. Mark's capacity dropped near ninety-two percent."],
                    "emotions": {
                        "surface_emotion": "brisk_unsentimental_determination",
                        "hidden_underlying_emotion": "keen_anticipation_to_see_st_mark_unannounced_tomorrow_afternoon",
                    },
                    "needs": ["Arrive quietly in New York tonight and buy a single Row Ten Wednesday matinee seat at the box office"],
                    "intentions": "Fly to New York unannounced and verify St. Mark's ensemble reality with her own eyes before Monday's board vote.",
                    "internal_monologue": "Alistair waved St. Mark's winter numbers right under my chairman's nose yesterday. Fine. Tomorrow afternoon I sit quietly in Row Ten on Forty-Fourth Street and see the truth myself.",
                    "offscreen_activity": "Finishes packing her carry-on in Sloane Square and heads for Heathrow to fly unannounced to New York for Wednesday's matinee at St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script75},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm leaked St. Mark's 92.3% Paragraph 7 gross to Alistair Finch and Nadia Osei; Nadia is walking into St. Mark's mezzanine at 12:30 PM looking for live facts rather than spin.",
            "prompt": "Jump ahead five hours and ten minutes to Tuesday at 12:30 PM in St. Mark's mezzanine lounge to meet Nadia Osei face-to-face beside Martha, Daniel, and Claire.",
        },
    }

    # =========================================================================
    # BEAT 76: Tue Dec 15, 2026 - 12:30:00Z (+5 hours 10 minutes)
    # St. Mark Mezzanine Lounge, Tuesday noon with Nadia Osei, Martha, Daniel, Claire.
    # Martha exposes Lindholm's 9:01 AM Monday Paragraph 7 audit feed leak;
    # Daniel puts the ratified Royal Court Open-Minutes Charter & File 44-B
    # cleanly on Nadia's desk; when Nadia asks skeptically how 92.3% survives
    # Simone's Montreal leave, Julian opens Thursday's full Naomi Delgado put-in
    # run to Nadia live with zero embargo!
    # =========================================================================
    p76 = (
        "I jump ahead five hours and ten minutes to Tuesday noon, December 15, at 12:30 PM around the walnut table in "
        "St. Mark's mezzanine lounge with Martha, Daniel, Claire, and New York Times reporter Nadia Osei sitting with "
        "her digital recorder already green between us. Letting Martha place Monday's nine-oh-one AM Paragraph Seven "
        "Zurich accounting timestamp openly beside Daniel's signed Royal Court Open-Minutes Charter, I answer Nadia's "
        "skeptical question about how a ninety-two-point-three percent winter run survives Simone's six-week Montreal "
        "film leave without spinning a single decimal: "
        '"Ninety-two-point-three percent in December sleet is an honest fact, Nadia, even if Arthur Lindholm leaked '
        'it out of his bound domestic escrow feed twelve hours after matinee to help Alistair Finch launch a West End '
        'rival. Daniel is not abandoning Broadway; his new pages sit right here beside a Royal Court charter built on '
        'Actors\' Equity File Forty-Four-B and Hannah Doyle\'s oversight. And since you do not buy director speeches '
        'anymore, come back Thursday at one-thirty PM and watch our Equity standby Naomi Delgado run Act Two live '
        'opposite Rafael with zero embargo and zero spin. Print whatever you see with your own eyes."'
    )
    script76 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "Gray winter daylight fills the mezzanine. Nadia Osei's silver digital recorder blinks steadily on the walnut table between Martha's printed Paragraph 7 audit log and Daniel's stamped Royal Court Open-Minutes Charter.",
        "",
        "MARTHA",
        f"""Put the audit timestamp right into your notebook, Nadia. Nine-oh-one AM Monday, my bound Paragraph Seven weekly gross sheet transmitted automatically to Arthur Lindholm's Zurich office. Three hours later Alistair Finch's London publicist quotes ninety-two-point-three percent to you word for word. That is not a Broadway collapse; that is a sore former investor trying to rattle my domestic bridge. {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "chastened_wry_grit -> incandescent_controlled_fury", "knowledge_gained": "Exposed Arthur Lindholm's 9:01 AM Monday Paragraph 7 escrow feed as the exact source of Finch's 92.3% press leak to Nadia Osei"}, "Martha laid the Paragraph 7 Zurich audit timestamp directly onto the record before Nadia Osei")}""",
        "",
        "Nadia taps her pen cap once against her spiral pad, sharp, dry, and wholly unbought.",
        "",
        "NADIA",
        f"""Arthur leaking a number is a neat sidebar, Martha, and I will check Zurich for comment. Still, ninety-two-point-three percent three-tenths above a lender default line is still a real Broadway risk, especially with Simone leaving for Montreal in early March and Daniel drafting a brand-new play while Royal Court circles. Give me facts, Julian, not indignation. {sc("M", "person_or_agent", "npc_nadia", 25, {"emotional": "crisp_closing_clarity -> sharp_unsentimental_scrutiny", "knowledge_gained": "Verified Lindholm's Zurich audit feed leaked 92.3% while pressing Julian on whether St. Mark can survive Simone's March leave"}, "Nadia Osei accepted the audit trail while holding Julian strictly to St. Mark's real winter math")}""",
        "",
        "JULIAN",
        "Ninety-two-point-three percent in December sleet is an honest fact, Nadia, even if Arthur Lindholm leaked it out of his bound domestic escrow feed twelve hours after matinee to help Alistair Finch launch a West End rival. Daniel is not abandoning Broadway; his new pages sit right here beside a Royal Court charter built on Actors' Equity File Forty-Four-B and Hannah Doyle's oversight. And since you do not buy director speeches anymore, come back Thursday at one-thirty PM and watch our Equity standby Naomi Delgado run Act Two live opposite Rafael with zero embargo and zero spin. Print whatever you see with your own eyes.",
        "",
        "Daniel slides the signed Royal Court Open-Minutes Charter smoothly across the walnut grain toward Nadia's elbow.",
        "",
        "DANIEL",
        "Read Clause Four while you are at it, Nadia. Alistair Finch offered me three hundred thousand dollars beside our freight elevator Friday to kill that charter and lock Simone into twelve London weeks. We turned him down in public.",
        "",
        "Nadia pauses half a beat, her dark eyes brightening with startled journalistic focus as she clicks her pen open.",
        "",
        "NADIA",
        f"""Three hundred thousand beside the freight elevator to kill Hannah Doyle's charter? Now that is a real New York Times story, Daniel. {sc("M", "person_or_agent", "npc_nadia", 50, {"emotional": "sharp_unsentimental_scrutiny -> electrified_investigative_respect", "knowledge_gained": "Learned on the record that Alistair Finch offered Daniel $300K beside the freight elevator to kill Royal Court's open-minutes charter, and accepted an open invitation to watch Naomi Delgado's Thursday put-in"}, "Nadia Osei locked onto Finch's $300K freight-elevator offer and accepted Julian's open-door rehearsal gamble")}""",
        "And I accept Thursday at one-thirty, Julian. Zero embargo. If Naomi Delgado holds that porch, Finch's London whisper campaign evaporates overnight. If she wobbles, I print that too.",
        "",
        "CLAIRE",
        "Fair trade, Nadia. Though looking at the barometer outside Forty-Fourth Street, we have to get through tomorrow's nor'easter matinee first.",
    ])

    beat76 = {
        "turn_metadata": {
            "beat_id": 76,
            "scene_title": "The Audit Leak & Nadia's Tape",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-15T12:30:00Z",
            "in_world_day_label": "Tuesday, Dec 15, 2026 | 12:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h 10m from Tuesday Dec 15 07:20:00Z Grove Street kitchen to Tuesday Dec 15 12:30:00Z mezzanine lounge.",
            "why_cut_here": "Turns Alistair Finch's press ambush on its head without cheap magic: Martha documents Lindholm's 9:01 AM Zurich leak, Daniel puts Finch's $300K freight-elevator bribe cleanly on the record, Nadia holds firm on real winter math, and Julian stakes everything on inviting Nadia to watch Naomi Delgado live—right as Claire flags tomorrow's incoming nor'easter.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia wants unvarnished verification of St. Mark's solvency and London plans; Julian, Martha, and Daniel want Finch's smear reframed through verifiable receipts and live standby craft.",
                    "what_if_they_fail": "If Nadia prints Finch's 'wobbling Broadway hit' frame unchallenged, midweek advance collapses below 92%; if Naomi wobbles live, Nadia prints that too.",
                    "why_now": "Tuesday noon ahead of Nadia's Wednesday print deadline and tomorrow's incoming coastal nor'easter.",
                },
                "value_charge_flip": "press_narrative: finch_whisper_ambush -> open_door_craft_wager",
                "active_opposition_and_clock": "Nadia's zero-embargo scrutiny + incoming Wednesday nor'easter + Finch's West End solicitors.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even with Lindholm's leak exposed, 92.3% remains an unforgiving physical fact heading into a winter storm. SHOULD: Opening the doors completely to skeptical press beats backroom spin only if the craft onstage genuinely delivers.",
            "pressure_and_dilemma": "Julian just put Naomi Delgado's performance under zero-embargo New York Times eyes—and Claire's parting glance at the barometer warns tomorrow's storm hits even sooner.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Daniel hands Clause Four and File 44-B openly to Nadia Osei while putting Finch's $300K freight-elevator effort to kill the charter on live tape.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Stakes rise dramatically as Julian opens Naomi's Thursday put-in run to Nadia Osei with zero embargo.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "92.3% domestic solvency and Royal Court's open charter now stand openly before the New York Times.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Honored quietly—Julian followed Simone's dawn insight directly rather than trying to talk past Nadia.",
                },
            ],
            "who_knows_what": {
                "npc_nadia": {
                    "knows": [
                        "Lindholm's 9:01 AM Monday Zurich audit feed leaked 92.3% directly into Finch's London PR push",
                        "Finch offered Daniel $300K beside the freight elevator Friday to kill Hannah Doyle's Royal Court open-minutes charter",
                        "Julian invited her with zero embargo to watch Equity standby Naomi Delgado run Act Two Thursday at 1:30 PM",
                    ],
                    "falsely_believes": [
                        "Naomi Delgado's first high-stakes run will happen behind closed rehearsal doors Thursday afternoon",
                    ],
                    "hides": [
                        "Crisp investigative relish realizing Finch just handed her a far bigger transatlantic story than a simple casting note",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne is landing at JFK tonight to see tomorrow's Wednesday snowstorm matinee unannounced",
                    ],
                    "nested_tom": [
                        "Nadia believes Julian's willingness to open Naomi's rehearsal without an embargo proves he genuinely trusts his ensemble",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Nadia took Lindholm's 9:01 AM audit leak and Finch's $300K bribe seriously on tape",
                        "Tomorrow's nor'easter threatens Wednesday matinee attendance sharply",
                    ],
                    "falsely_believes": [
                        "Simone will be vocally healthy enough to carry both Wednesday shows through the storm",
                    ],
                    "hides": [
                        "Real adrenaline noticing Nadia's recorder pivoted straight back onto Alistair Finch",
                    ],
                    "must_not_know": [
                        "Yet what Clause 14 of Arthur's old binder actually contains—her lawyer is still pulling the archive box",
                    ],
                    "nested_tom": [
                        "Martha believes Nadia calling Zurich for comment will make Arthur Lindholm furious tonight",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Finch's $300K freight-elevator pitch is now on live Times tape alongside Royal Court's open-minutes charter",
                    ],
                    "falsely_believes": [
                        "Exposing Finch's bribe in the Times will clear the road for Royal Court's board vote Monday",
                    ],
                    "hides": [
                        "Quiet pleasure watching Nadia's eyes light up when he dropped the $300K quote calmly",
                    ],
                    "must_not_know": [
                        "That Finch's solicitors are filing a formal UK right-of-first-refusal notice on The Glass Porch in London tomorrow morning",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian has finally mastered fighting institutional ambushes purely with daylight",
                    ],
                },
            },
            "cause_and_effect": "Nadia's 7:15 AM fact-check arrived from Finch's leak in Beat 75 -> Because of that, Julian, Martha, and Daniel meet Nadia openly in the mezzanine, documenting Lindholm's 9:01 AM audit leak, putting Finch's $300K bribe on tape, and inviting Nadia with zero embargo to watch Naomi Delgado -> Irreversible consequence: the press narrative pivots sharply back onto Finch right before Wednesday's coastal nor'easter strikes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia",
                    "obvious_cliche_reaction": "Instantly becomes an admiring ally praising Julian's nobility.",
                    "original_chosen_reaction": "Remains unsentimental about 92.3% math and warns Julian straight that if Naomi wobbles Thursday, she prints that too.",
                    "new_light_reframe": "Keeps Nadia authentic as an independent New York Times arts reporter with real teeth.",
                    "voice_fingerprint_check": "Dry newsroom rigor ('Give me facts, Julian, not indignation. If she wobbles, I print that too').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear calm contrasting sharply with his Beat 35 panic at this exact walnut table five weeks ago.",
                    "whole_life_pressure": "Coastal nor'easter sleet already thickening against 44th Street windows ahead of tomorrow's two-show Wednesday.",
                    "sensory_perceptions": {
                        "sight": "Nadia's blinking red recorder dot resting cleanly beside Daniel's signed Royal Court charter.",
                        "hearing": "Claire mentioning the dropping barometer outside.",
                        "touch_and_kinesthetics": "Open relaxed palms flat along the walnut edge.",
                        "smell": "Fresh print paper and damp radiator wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Sitting at this exact table in Beat 35 double-tapping walnut out of panic—now holding complete calm in daylight."],
                    "emotions": {
                        "surface_emotion": "composed_open_handed_candor",
                        "hidden_underlying_emotion": "sharp_weather_awareness_looking_toward_wednesday_matinee",
                    },
                    "needs": ["Brief Naomi cleanly on Thursday's open run and brace for tomorrow's nor'easter"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Razor journalistic satisfaction spotting real institutional drama underneath polished West End PR.",
                    "whole_life_pressure": "Needs to email Zurich and Alistair Finch's London publicist for comment before 4 PM.",
                    "sensory_perceptions": {
                        "sight": "9:01 AM Zurich transmission timestamp printed clean on Martha's accounting log.",
                        "hearing": "Daniel calmly putting $300,000 beside a freight elevator onto her tape.",
                        "touch_and_kinesthetics": "Smooth spiral pad balanced firmly on her left palm.",
                        "smell": "Mezzanine walnut and wet winter air.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Standing on the marble landing in Beat 54 watching Hannah Doyle dismantle Lindholm's intermission ambush."],
                    "emotions": {
                        "surface_emotion": "cool_skeptical_professionalism",
                        "hidden_underlying_emotion": "electrified_anticipation_for_both_finch_comment_and_naomi_delgado",
                    },
                    "needs": ["Call Finch's publicist for comment on the $300K freight-elevator meeting and return Thursday at 1:30 PM"],
                    "intentions": "Stop her recorder cleanly, thank Martha and Claire, and start dialing London before 2 PM.",
                    "internal_monologue": "Alistair Finch offered three hundred grand beside a freight elevator to kill Hannah Doyle's open charter, then leaked a Paragraph Seven accounting feed? Let us hear London explain that before five o'clock.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Broadway survivor heat stoked by exposing Lindholm's Zurich timestamp cleanly.",
                    "whole_life_pressure": "Her corporate lawyer finally located St. Mark's Season 1 seed-development archive box and is delivering it tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Nadia jotting down the 9:01 AM timestamp verbatim.",
                        "hearing": "Claire checking the barometer forecast for tomorrow.",
                        "touch_and_kinesthetics": "Warm crisp edge of the Paragraph 7 audit sheet.",
                        "smell": "Coffee and toner.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Arthur Lindholm smiling icily on Opening Week morning promising winter snow would do the work for him."],
                    "emotions": {
                        "surface_emotion": "sharp_vindicated_grit",
                        "hidden_underlying_emotion": "persistent_worry_over_wednesday_storm_attendance",
                    },
                    "needs": ["Get Wednesday's matinee above 92% through snow and read that archive binder tomorrow"],
                    "intentions": "Push emergency local walk-up outreach tonight and meet her lawyer's courier tomorrow afternoon.",
                    "internal_monologue": "Enjoy explaining nine-oh-one AM Zurich to the New York Times, Arthur. Now somebody please make this storm stall out over Pennsylvania.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Practical stage-manager vigilance already calculating transit delays for crew and cast tomorrow.",
                    "whole_life_pressure": "Drafting an early storm-call advisory for Equity crew and standbys tonight.",
                    "sensory_perceptions": {
                        "sight": "Heavy iron-gray clouds lowering steadily past the mezzanine glass.",
                        "hearing": "Nadia clicking her pen shut with crisp finality.",
                        "touch_and_kinesthetics": "Cool clipboard tucked smoothly under her elbow.",
                        "smell": "Cold draft from the lobby stairwell.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Running a two-show blizzard Wednesday off-Broadway where two subway lines flooded before half-hour."],
                    "emotions": {
                        "surface_emotion": "calm_methodical_readiness",
                        "hidden_underlying_emotion": "quiet_instinct_telling_her_to_have_naomi_delgado_on_early_call_tomorrow",
                    },
                    "needs": ["Keep Naomi Delgado fully alerted and on-site early for tomorrow's snow matinee just in case"],
                    "intentions": "Text Naomi Delgado directly to arrive ninety minutes early tomorrow in case the storm hits anyone's voice or train.",
                    "internal_monologue": "Barometer dropping like a brick, Simone running to a morning visa appointment in sleet before a two-show Wednesday. Better call Naomi in early tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Laser-sharp readiness drilling her diagonal doorframe movement alone in her Astoria living room.",
                    "whole_life_pressure": "Just got Simone's warm text hinting Nadia Osei may watch Thursday's put-in.",
                    "sensory_perceptions": {
                        "sight": "Masking tape marking a makeshift porch sill across her scuffed apartment rug.",
                        "hearing": "Freezing rain beginning to hiss against Queens windows.",
                        "touch_and_kinesthetics": "Warm wool socks sliding precisely onto her diagonal rail mark.",
                        "smell": "Hot ginger tea.",
                        "taste": "Ginger and lemon.",
                    },
                    "triggered_memories": ["Standing on St. Mark's worn white spike tape last Tuesday refusing to shrink."],
                    "emotions": {
                        "surface_emotion": "cool_focused_poise",
                        "hidden_underlying_emotion": "thrilled_readiness_for_a_real_stage_test",
                    },
                    "needs": ["Stay off-book, rested, and ready for any call Claire sends tomorrow"],
                    "intentions": "Pack her stage boots and marked prompt-book tonight so she can reach 44th Street early through tomorrow's storm.",
                    "internal_monologue": "New York Times watching Thursday at one-thirty. And Claire just texted asking me to report ninety minutes early before tomorrow's snow matinee. Pack the boots tonight, Naomi.",
                    "offscreen_activity": "Receives Claire's early storm-call text, runs her Act Two diagonal blocking off-book on masking tape in Astoria, and packs her stage boots for Wednesday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": script76},
        "player_handoff": {
            "active_dilemma": "Nadia Osei pivoted straight onto Alistair Finch's $300K freight-elevator offer and accepted Julian's open invitation for Thursday's put-in, while Claire eyes an incoming coastal nor'easter threatening Wednesday's matinee.",
            "prompt": "Jump ahead twenty-four hours and forty-five minutes to Wednesday afternoon at 1:15 PM inside St. Mark's green room as a fierce December nor'easter slams Midtown and puts Naomi Delgado's standby sovereignty to an immediate emergency test.",
        },
    }

    return [(p73, beat73), (p74, beat74), (p75, beat75), (p76, beat76)]


def build_chunk_07_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 77-80: Nor'easter Matinee Crisis, Live Standby Triumph & Tessa's Surprise Arrival, Clause 14 Blockade, Season 2 Act I Cliffhanger."""

    # =========================================================================
    # BEAT 77: Wed Dec 16, 2026 - 13:15:00Z (+1 day 0 hours 45 minutes)
    # St. Mark Green Room, 45 minutes before Wednesday nor'easter matinee.
    # December nor'easter hits Midtown; matinee attendance sits at 90.9%
    # (risking Week Five average below 92.0% if canceled); Simone arrives
    # soaked from morning Montreal visa biometrics with acute vocal fatigue;
    # Simone hands Wednesday matinee to Naomi Delgado right now; Martha balks
    # sharply before Rafael, Naomi, and Julian hold the Standby Sovereignty line.
    # =========================================================================
    p77 = (
        "I jump ahead twenty-four hours and forty-five minutes to Wednesday afternoon, December 16, at 1:15 PM "
        "inside St. Mark's bustling green room forty-five minutes before matinee curtain while a howling December "
        "nor'easter piles wet snow along Forty-Fourth Street and subway delays drop house count to ninety-point-nine "
        "percent. When Simone arrives chilled from her morning Montreal visa biometrics check with a dry rasped "
        "throat that threatens both Wednesday shows, offers the matinee straight to Naomi Delgado sitting off-book "
        "in the corner on Claire's early storm call, and Martha balks hard at throwing an unannounced standby "
        "onstage three weeks early in front of a thin snow house, I step cleanly beside Claire's callboard without "
        "hesitation and back Simone and Naomi outright: "
        '"Cancel this matinee and your Week Five average breaks ninety-two percent tonight, Martha; run Simone ragged '
        'through two shows and we lose her voice until Sunday. Naomi is off-book, Equity-cleared, and already laced '
        'into her boots because Claire read the barometer yesterday. Put Naomi Delgado\'s full name on the lobby '
        'board right now without an apology slip, honor the Standby Sovereignty Clause, and let her and Rafael own '
        'the porch at two o\'clock while I watch hands-off from the rear rail."'
    )
    script77 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - AFTERNOON",
        "",
        "Wet sleet rattles the alley door. Simone sits wrapped in a heavy scarf nursing steaming lemon water, her speaking voice frayed and dry, while Naomi Delgado sits laced in black stage boots beside Rafael and Claire's stamped callboard.",
        "",
        "MARTHA",
        f"""Four hundred sixty-nine seats scanned so far, ninety-point-nine percent in a blizzard, and now you want to throw Naomi onstage three weeks ahead of her showcase without twenty-four hours' notice? Half that snowbound orchestra will walk straight to the box office demanding refunds, Julian! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "sharp_vindicated_grit -> raw_blizzard_panic"}, "Nor'easter attendance at 90.9% plus Simone's vocal rasp pushed Martha into fighting Naomi's emergency debut")}""",
        "",
        "Simone sets her mug down carefully, her rasped voice calm and unmistakable.",
        "",
        "SIMONE",
        f"""Push me through two shows on these cords today, Martha, and I am silent through Saturday. Naomi knows Act One and Act Two cold, Rafael already trusts her diagonal, and she did not sign on to sit backstage holding coffee cups until March. Take the matinee, Naomi. {sc("M", "person_or_agent", "npc_simone", 25, {"physiological": "healthy -> acute_winter_vocal_fatigue", "emotional": "lucid_grounded_partnership -> generous_unsentimental_trust"}, "Simone protected her voice cleanly and handed the Wednesday snowstorm matinee directly to Naomi Delgado")}""",
        "",
        "Naomi rises cleanly to her feet, sliding her marked prompt-book shut with zero tremor.",
        "",
        "NAOMI",
        f"""Put my full name on the lobby board at one-twenty sharp, Martha, not a tiny white slip tucked inside a Playbill. Anyone who asks for a refund before two o'clock can have their seat back; everybody who stays is going to watch a real Broadway matinee. {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "unflinching_professional_steel -> calm_electrified_command", "social_relational": "stepped_up_for_emergency_broadway_debut_three_weeks_early"}, "Naomi Delgado stepped cleanly into her emergency Broadway debut without flinching")}""",
        "",
        "JULIAN",
        "Cancel this matinee and your Week Five average breaks ninety-two percent tonight, Martha; run Simone ragged through two shows and we lose her voice until Sunday. Naomi is off-book, Equity-cleared, and already laced into her boots because Claire read the barometer yesterday. Put Naomi Delgado's full name on the lobby board right now without an apology slip, honor the Standby Sovereignty Clause, and let her and Rafael own the porch at two o'clock while I watch hands-off from the rear rail.",
        "",
        "Rafael claps Naomi's shoulder once firmly, flashing a sharp, steady grin toward Martha.",
        "",
        "RAFAEL",
        "Zero refunds are leaving that lobby after Act One, Martha. Wardrobe, get her mic pack taped cleanly; we have forty minutes to places.",
        "",
        "CLAIRE",
        f"""Equity standby notification logged at one-nineteen PM. Lobby board printing Naomi Delgado's full billing now, and Julian, your rear-rail hands-off lock is active under the Standby Sovereignty Clause. Half-hour call in eleven minutes. {sc("N", "rule_or_effect", "trg_standby_sovereignty_clause", 50, {"activation_status": "firing", "intensity_level": "emergency_blizzard_matinee_debut_three_weeks_early"}, "Emergency snowstorm debut fired trg_standby_sovereignty_clause live three weeks ahead of schedule", trigger_id="trg_standby_sovereignty_clause", targets=["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"])}""",
        "",
        "MARTHA",
        "Alright. Full letters on the lobby board. Go break their hearts in the snow, Naomi.",
    ])

    beat77 = {
        "turn_metadata": {
            "beat_id": 77,
            "scene_title": "Nor'easter at Matinee Call",
            "location_id": "green_room",
            "in_world_timestamp": "2026-12-16T13:15:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 | 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 45 minutes",
            "calendar_check": "Advances monotonically +1d 45m from Tuesday Dec 15 12:30:00Z mezzanine to Wednesday Dec 16 13:15:00Z green room before snowstorm matinee.",
            "why_cut_here": "Triggers an organic, grounded theater crisis: December nor'easter hits 90.9% attendance right as Simone's winter morning biometrics run leaves her vocally frayed, forcing Martha's worst fear—throwing Naomi Delgado onstage live three weeks early under trg_standby_sovereignty_clause with full lobby billing.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone, Naomi, Rafael, and Julian want Naomi to take Wednesday's matinee cleanly with full lobby billing; Martha fears refunds pushing Week Five beneath 92.0%.",
                    "what_if_they_fail": "Canceling breaches 92.0% instantly; forcing Simone through two shows blows out her voice for the entire weekend; hiding Naomi violates her sovereignty clause.",
                    "why_now": "45 minutes to Wednesday 2 PM matinee curtain in a live coastal nor'easter.",
                },
                "value_charge_flip": "matinee_survival: blizzard_trap -> live_standby_crucible",
                "active_opposition_and_clock": "90.9% blizzard house count + Simone's acute vocal fatigue + 45 minutes to curtain.",
                "someone_behaves_badly": "Martha initially panics and balks right in front of Naomi about putting an unannounced standby onstage in front of a thin 90.9% snow house.",
            },
            "core_problem": "IS: Nature and calendar just stripped away Naomi's extra month of rehearsal prep. SHOULD: Real ensemble covenants prove their worth on the exact afternoon nobody planned for.",
            "pressure_and_dilemma": "Nobody in the green room knows that Tessa Byrne just walked up to St. Mark's snowy box office to buy Row Ten Seat Four—meaning Naomi's emergency debut will determine Royal Court's eyes-on verdict too!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Fires at full live pressure three weeks early: Naomi takes the mainstage with zero directorial coaching while Julian stays hands-off at the rear rail.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "90.9% matinee count directly tests the 92% domestic bridge floor and validates the no-non-compete standby system.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Unbeknownst to the green room, Tessa Byrne is entering the snowy lobby right now to evaluate Julian's company live.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone sits beside Julian at the back rail as an unthreatened peer watching Naomi carry her porch.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "She is making her live Broadway debut in The Glass Porch in forty-five minutes with her full name on the lobby board",
                        "Rafael, Simone, Claire, and Julian all backed her instantly without flinching",
                    ],
                    "falsely_believes": [
                        "Only a regular snowy Wednesday Broadway crowd and Martha are sitting in the auditorium",
                    ],
                    "hides": [
                        "Sharp electric rush behind her calm steel—ten years of Chicago storefronts converging into forty-five minutes",
                    ],
                    "must_not_know": [
                        "That Royal Court artistic director Tessa Byrne is buying a Row Ten ticket in the lobby right now",
                    ],
                    "nested_tom": [
                        "Naomi believes Martha finally backed down because she saw zero fear in Rafael's eyes",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "469 seats (90.9%) scanned so far in the storm; Naomi Delgado goes on at 2 PM under full lobby billing",
                        "Her corporate lawyer's courier just left the Season 1 Lindholm binder on her mezzanine desk",
                    ],
                    "falsely_believes": [
                        "No London stakeholders are anywhere near 44th Street today",
                    ],
                    "hides": [
                        "White-knuckle prayer hoping fewer than five patrons ask for snow refunds before curtain",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne is seated in Row Ten OR that Finch's London solicitors filed a Clause 14 notice this morning",
                    ],
                    "nested_tom": [
                        "Martha believes if Naomi lands this blizzard matinee, January's 92% floor suddenly becomes winnable",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Resting her voice for two hours saves tonight's evening performance cleanly",
                        "She is about to watch another actress play her own Tony-buzz role live from the back rail beside Julian",
                    ],
                    "falsely_believes": [
                        "Watching Naomi onstage will feel purely professional with zero strange tug",
                    ],
                    "hides": [
                        "Quiet curiosity about what it feels like to witness someone else inhabit the porch she bled onto",
                    ],
                    "must_not_know": [
                        "That Tessa Byrne is sitting ten rows ahead of them",
                    ],
                    "nested_tom": [
                        "Simone believes Naomi will leave zero doubt in Martha's head by intermission",
                    ],
                },
            },
            "cause_and_effect": "Claire read the dropping barometer in Beat 76 and put Naomi on early storm call -> Because of that, when Wednesday's nor'easter drops count to 90.9% and chills Simone's vocal cords, Naomi is already booted and off-book to take the matinee cleanly under full lobby billing -> Irreversible consequence: Naomi Delgado makes her unannounced Broadway debut under trg_standby_sovereignty_clause.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Insists heroically on going onstage sick like a martyr.",
                    "original_chosen_reaction": "Assesses her own vocal cords pragmatically, refuses to blow out the weekend, and hands the matinee straight to Naomi Delgado with total peer trust.",
                    "new_light_reframe": "Models real working-actor professionalism and genuine generous ensemble craft.",
                    "voice_fingerprint_check": "Unsentimental stage realism ('she did not sign on to sit backstage holding coffee cups until March').",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Panics nervously saying she is not ready three weeks early.",
                    "original_chosen_reaction": "Rises calmly in laced boots, demands full lobby billing, and tells Martha anyone staying is watching a real Broadway matinee.",
                    "new_light_reframe": "Pays off every beat of Naomi's tough Chicago preparation.",
                    "voice_fingerprint_check": "Dry working-actor nerve ('everybody who stays is going to watch a real Broadway matinee').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady calm recognizing Claire's foresight saved the entire week before he even spoke.",
                    "whole_life_pressure": "Watching Naomi live from the rear rail with zero coaching allowed—pure test of everything St. Mark built.",
                    "sensory_perceptions": {
                        "sight": "Naomi standing tall in black stage boots beside Rafael's grin; sleet streaking the alley door glass.",
                        "hearing": "Claire logging 1:19 PM cleanly on her clipboard.",
                        "touch_and_kinesthetics": "Warm wool sleeves, steady quiet posture.",
                        "smell": "Steaming lemon water, damp snow, warm backstage brick.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Standing at the rear brass rail on Critics' Preview night trusting Simone and Claire completely."],
                    "emotions": {
                        "surface_emotion": "composed_decisive_trust",
                        "hidden_underlying_emotion": "fierce_quiet_pride_in_claire_simone_rafael_and_naomi",
                    },
                    "needs": ["Take his hands-off place at the rear brass rail and let Naomi and Rafael fly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp adrenaline sharpening into crystal stage calm the instant wardrobe hands her the mic pack.",
                    "whole_life_pressure": "Her sister in Chicago has no idea she is making her Broadway debut in forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Simone's steady warm nod across the brick room; Rafael's broad palm slapping her shoulder.",
                        "hearing": "Martha's crisp surrender: 'Go break their hearts in the snow.'",
                        "touch_and_kinesthetics": "Snug black leather bootlaces and cool wireless pack clipped to her waistband.",
                        "smell": "Lemon steam, wardrobe starch, damp winter wool.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Running Act Two on masking tape across her Astoria living room rug twelve hours ago."],
                    "emotions": {
                        "surface_emotion": "cool_focused_command",
                        "hidden_underlying_emotion": "soaring_quiet_exhilaration_stepping_into_her_moment_unafraid",
                    },
                    "needs": ["Lock her diagonal sightline with Rafael and own Act Two's silence"],
                    "intentions": "Run a fast ten-minute vocal warm-up in dressing room two and step cleanly onto the porch at 2 PM.",
                    "internal_monologue": "Forty minutes to Broadway curtain in a blizzard, full name on the lobby board, zero director notes in my ear. Let us give Four Hundred Sixty-Nine people a storm they remember.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Survival panic yielding swiftly to brisk wartime execution once her ensemble locks arms.",
                    "whole_life_pressure": "Late walk-up rush in the snowy lobby just bumped scanned seats from 469 to 475.",
                    "sensory_perceptions": {
                        "sight": "Claire tapping the lobby-board print command cleanly on her desk tablet.",
                        "hearing": "Rafael promising zero refunds after Act One.",
                        "touch_and_kinesthetics": "Damp folded umbrella gripped beside her knee.",
                        "smell": "Wet wool and backstage pine.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Standing at the rear rail on Critics' Preview night discovering her company was tougher than her fear."],
                    "emotions": {
                        "surface_emotion": "gritty_resolved_nerve",
                        "hidden_underlying_emotion": "silent_hope_naomi_really_holds_the_entire_house_at_cue_forty_two",
                    },
                    "needs": ["Check final lobby refund count at 1:58 PM and stand beside Julian at the back rail"],
                    "intentions": "Watch lobby boarding personally, then join Julian, Daniel, and Simone at the rear brass rail.",
                    "internal_monologue": "Four hundred seventy-five seats if walk-ups hold. Alright, Chicago. Show me why Simone and Julian bet my theater on you.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear generous pride freeing her completely from star territoriality.",
                    "whole_life_pressure": "Needs two full hours of steam and silent vocal rest before tonight's 8 PM curtain.",
                    "sensory_perceptions": {
                        "sight": "Naomi tucking her marked script cleanly away and striding toward wardrobe without looking back.",
                        "hearing": "Sleet drumming softly on the alley steel.",
                        "touch_and_kinesthetics": "Warm ceramic mug soothing her chilled fingers; soft wool scarf around her throat.",
                        "smell": "Hot lemon steam and cedar.",
                        "taste": "Honey and warm lemon.",
                    },
                    "triggered_memories": ["Watching Naomi snap Rafael awake on white spike tape eight days ago."],
                    "emotions": {
                        "surface_emotion": "calm_generous_clarity",
                        "hidden_underlying_emotion": "deep_thrill_watching_her_play_live_on_another_woman_voice",
                    },
                    "needs": ["Rest her voice silently at the rear rail beside Julian and cheer Naomi through Act Two"],
                    "intentions": "Bundle up in her dark scarf and watch Act One and Act Two from the back standing rail without whispering a note.",
                    "internal_monologue": "Look at her walk into wardrobe like she already owns the building. Drink your lemon water, Simone, and go watch the show from the dark.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp London curiosity instantly heightened upon seeing Naomi Delgado's fresh full-letter standby billing posted cleanly in the snowy lobby.",
                    "whole_life_pressure": "Carries an urgent morning email from Royal Court's legal counsel notifying her Alistair Finch's London solicitors just filed a formal Clause 14 UK option claim on The Glass Porch.",
                    "sensory_perceptions": {
                        "sight": "Naomi Delgado's name printed cleanly in full bold type on St. Mark's lobby board with zero apology slip; snow-dusted patrons streaming past without asking for refunds.",
                        "hearing": "The low warm buzz of a packed winter house settling into velvet.",
                        "touch_and_kinesthetics": "Damp cashmere gloves tucked into her coat pocket; crisp Row Ten Seat Four stub in her hand.",
                        "smell": "Wet winter wool and old theater cedar.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Alistair Finch smirking smoothly at her board chair claiming Julian's ensemble would crumble the moment Simone missed a single show."],
                    "emotions": {
                        "surface_emotion": "sharp_delighted_scrutiny",
                        "hidden_underlying_emotion": "deep_alarm_over_finch_morning_clause_14_filing_mixed_with_keen_interest_in_daniel_winter_quarters",
                    },
                    "needs": ["Watch Naomi Delgado and Rafael live from Row Ten without alerting Julian until blackout"],
                    "intentions": "Take Row Ten Seat Four quietly, judge the standby room firsthand, then walk straight onto the apron after curtain to deliver both her verdict and Finch's Clause 14 shock.",
                    "internal_monologue": "A standby actress thrown onstage in a blizzard with full billing on the lobby board and zero patron refunds. Show me Cue Forty-Two, Julian. Because after curtain we have a Clause Fourteen war to solve.",
                    "offscreen_activity": "Buys Row Ten Seat Four at St. Mark's snowy box office, notes Naomi Delgado's bold lobby billing, and slips quietly into the auditorium with Finch's Clause 14 legal notice folded in her coat.",
                },
            ],
        },
        "screenplay_beat": {"script": script77},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado takes Wednesday's 90.9% nor'easter matinee three weeks early under full lobby billing while Simone rests her voice at the rear rail—and an unannounced London guest sits quietly in Row Ten.",
            "prompt": "Jump ahead two hours and thirty-seven minutes to 3:52 PM at St. Mark's rear standing rail during the live Act Two climax as Naomi Delgado and Rafael hit Cue Forty-Two in the snowstorm matinee.",
        },
    }

    # =========================================================================
    # BEAT 78: Wed Dec 16, 2026 - 15:52:00Z (+2 hours 37 minutes)
    # St. Mark Rear Auditorium Standing Rail, Live Snowstorm Matinee Act Two Climax!
    # Julian stands completely hands-off under trg_standby_sovereignty_clause
    # beside Martha, Daniel, and Simone. Onstage, Naomi Delgado and Rafael lock
    # into their razor-sharp diagonal doorframe silence on Cue Forty-Two; the
    # 475-seat snowstorm house erupts into a genuine roar at blackout!
    # Reveal: Daniel spots Tessa Byrne standing calmly in Row Ten Seat Four!
    # =========================================================================
    p78 = (
        "I jump ahead two hours and thirty-seven minutes past an electric first act to Wednesday afternoon at 3:52 PM "
        "standing completely hands-off at St. Mark's brass rear rail beside Simone, Daniel, and Martha as four "
        "hundred seventy-five snow-dusted patrons sit dead silent in the dark watching Naomi Delgado and Rafael "
        "drive into Act Two's diagonal doorframe turn. Watching Naomi lock Rafael's sightline against the wooden "
        "frame with colder, drier wire than Simone's warm stillness while Claire holds Cue Forty-Two's blackout to "
        "the exact fraction of a second and the entire winter matinee house detonates into a genuine standing roar, "
        "I keep both palms calm on the brass rail and murmur softly toward Simone, Martha, and Daniel right as "
        "Daniel freezes looking down at Row Ten: "
        '"Not a single borrowed breath, not a single apology slip, and zero refunds left in the snow. That is why '
        'you hire an equal instead of a mirror, Martha. Simone, look at Rafael pulling her forward for a shared bow; '
        'your porch is safe through Montreal. Wait a second, Daniel, why did you just stop breathing staring at Row '
        'Ten Seat Four?"'
    )
    script78 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR AUDITORIUM - AFTERNOON",
        "",
        "Four hundred seventy-five winter patrons lean forward in dead hush. Down in crisp amber light, Rafael cuts sharp left along the diagonal rail, trapping Naomi Delgado's shoulder flush against the painted doorframe.",
        "",
        "NAOMI",
        "Keep the keys in your coat, Martin. You never meant to drive north before sunrise.",
        "",
        "Three razor-cold seconds of absolute stillness freeze the entire auditorium. Rafael's fingers slip slowly off the brass latch without a sound. Overhead, Claire drops Cue Forty-Two cleanly into black.",
        "",
        "A beat of stunned hush breaks into a sudden, roaring ovation as warm curtain lights flare up. Rafael steps immediately forward, gripping Naomi Delgado's hand to pull her dead-even beside him at center mark.",
        "",
        "JULIAN",
        f"""Not a single borrowed breath, not a single apology slip, and zero refunds left in the snow. That is why you hire an equal instead of a mirror, Martha. Simone, look at Rafael pulling her forward for a shared bow; your porch is safe through Montreal. Wait a second, Daniel, why did you just stop breathing staring at Row Ten Seat Four? {sc("W", "location", "loc_rehearsal_stage", 50, {"atmosphere": "electric_blizzard_matinee_standing_ovation"}, "Naomi Delgado and Rafael conquered Cue Forty-Two with their original doorframe diagonal before 475 snowstorm patrons")}""",
        "",
        "Simone presses one hand lightly to her wool scarf, her dark eyes shining with bright, unguarded delight as she applauds cleanly beside Julian.",
        "",
        "SIMONE",
        f"""She did not copy one syllable of mine, Julian, and she tore the roof off that third second anyway. Zero refunds, Martha, and four hundred seventy-five people walking out into a nor'easter telling everyone in Midtown to buy January tickets. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "generous_unsentimental_trust -> radiant_unthreatened_exhilaration"}, "Simone celebrated Naomi Delgado's wholly original Broadway triumph with zero jealousy")}""",
        "",
        "Martha exhales a shaky, stunned laugh, tapping her folded box-office tally cleanly against the brass rail.",
        "",
        "MARTHA",
        f"""Four hundred seventy-five walked in through six inches of slush, zero refunds asked at the window, and they are still standing! Naomi Delgado just saved my entire winter bridge, Julian. I am printing her name three inches tall tomorrow morning. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "raw_blizzard_panic -> stunned_exhilarated_vindication"}, "Naomi Delgado's storm matinee triumph vindicated trg_standby_sovereignty_clause completely before Martha")}""",
        "",
        "Daniel points two steady fingers straight down the carpeted aisle as patrons file toward the exits, revealing a poised woman in a dark navy coat closing a slim leather notebook in Row Ten Seat Four.",
        "",
        "DANIEL",
        f"""Because Row Ten Seat Four did not walk up to the exits with the crowd, Julian. Look at the navy coat walking straight down toward the stage apron. Tessa Byrne flew in from London unannounced to watch our blizzard standby matinee with her own eyes. {sc("M", "person_or_agent", "npc_tessa", 50, {"location": "rehearsal_stage", "emotional": "sharp_delighted_scrutiny -> profoundly_impressed_urgent_resolve", "knowledge_gained": "Witnessed Naomi Delgado's unannounced emergency Broadway debut conquer Cue Forty-Two without a trace of directorial coercion"}, "Tessa Byrne revealed herself in Row Ten after witnessing St. Mark's live ensemble craft firsthand")}""",
        "",
        "MARTHA",
        "Tessa Byrne is in my house right now? Wait, look at the legal envelope tucked under her arm. She did not fly across the Atlantic in December just to applaud.",
    ])

    beat78 = {
        "turn_metadata": {
            "beat_id": 78,
            "scene_title": "Cue Forty-Two in a Snowstorm",
            "location_id": "rear_auditorium",
            "in_world_timestamp": "2026-12-16T15:52:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 | 3:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 37 minutes",
            "calendar_check": "Advances monotonically +2h 37m across the live Wednesday matinee from 13:15:00Z green room to 15:52:00Z rear auditorium climax.",
            "why_cut_here": "Pays off the entire standby arc in live theatrical fire: Naomi and Rafael's frostier diagonal doorframe block conquers 475 snowstorm patrons with zero Row Ten micromanagement, Simone celebrates another woman's sovereign triumph freely, Martha is completely won over—and Daniel spots Tessa Byrne walking down from Row Ten holding a legal envelope!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi and Rafael want to prove living craft beats blizzard doubt; Martha wants survival; Tessa Byrne wants eyewitness proof before confronting London's legal bomb.",
                    "what_if_they_fail": "Any stumble in Cue Forty-Two collapses January advance and hands Royal Court's board to Finch.",
                    "why_now": "Live blackout of Act Two during the December nor'easter matinee.",
                },
                "value_charge_flip": "standby_wager: emergency_gamble -> undeniable_triumph_interrupted_by_london_shock",
                "active_opposition_and_clock": "475 snowstorm patrons + Tessa Byrne's unannounced presence carrying Alistair Finch's Clause 14 legal envelope.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: St. Mark just proved its ensemble sovereignty beyond question in a blizzard—right as Tessa Byrne arrives in person carrying an urgent London legal shock. SHOULD: Earned triumph must meet the next institutional blockade with clear eyes.",
            "pressure_and_dilemma": "Even as the Broadway winter floor stabilizes emotionally, Tessa's folded legal envelope signals that Alistair Finch and Arthur Lindholm just moved on London.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Triumphantly validated onstage: Julian held hands-off at the rear rail, Naomi conquered Cue Forty-Two on her own diagonal rhythm, and Martha conceded completely.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both halves physically converge in one auditorium as Tessa Byrne witnesses St. Mark's standby depth firsthand.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Tessa's eyewitness verification defeats Finch's cultural smear—yet her legal envelope carries Finch's Clause 14 counterstrike.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone applauds beside Julian in warm unthreatened pride as her Montreal leave becomes genuinely safe.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Naomi Delgado and Rafael just held 475 snowstorm patrons in dead silence with zero directorial coaching",
                        "Alistair Finch's London solicitors filed a formal UK option challenge citing Clause 14 of Arthur Lindholm's Season 1 seed-development agreement on The Glass Porch",
                    ],
                    "falsely_believes": [
                        "Martha already knows about Clause 14's 18-month UK tail",
                    ],
                    "hides": [
                        "Her bold contingency plan to pivot Royal Court's Spring 2027 slot straight onto Daniel's new yellow pages (Winter Quarters) if Clause 14 holds",
                    ],
                    "must_not_know": [
                        "Yet whether Hannah Doyle would ever consent to step back onstage under Julian's direction",
                    ],
                    "nested_tom": [
                        "Tessa believes seeing Naomi conquer Cue Forty-Two today gives her total moral authority to fight for Julian in front of her board",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Tessa Byrne sat quietly through the entire snowstorm matinee in Row Ten Seat Four and is walking down to the apron holding a legal envelope",
                    ],
                    "falsely_believes": [
                        "Tessa's legal envelope contains Royal Court's final ratified transfer contract for The Glass Porch",
                    ],
                    "hides": [
                        "Deep playwright awe watching Naomi Delgado turn his exact same punctuation into black winter wire",
                    ],
                    "must_not_know": [
                        "That his twenty-two fresh yellow pages of Winter Quarters are about to become the centerpiece of Season 2",
                    ],
                    "nested_tom": [
                        "Daniel believes Tessa flew over purely to verify Alistair Finch's claims for herself",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Zero snow refunds happened, 475 patrons gave Naomi Delgado a standing ovation, and Tessa Byrne is walking down to the apron with a legal envelope",
                    ],
                    "falsely_believes": [
                        "The legal envelope might be a minor board revision to Hannah's charter",
                    ],
                    "hides": [
                        "Instant producer radar tingling at the thick cream solicitors' envelope tucked under Tessa's arm",
                    ],
                    "must_not_know": [
                        "Yet what Clause 14 inside her unopened mezzanine archive binder actually says",
                    ],
                    "nested_tom": [
                        "Martha believes Tessa looks both deeply thrilled and sharply serious—meaning trouble in London",
                    ],
                },
            },
            "cause_and_effect": "Naomi Delgado took the blizzard matinee under full lobby billing in Beat 77 -> Because of that, she and Rafael conquer Cue Forty-Two on their original doorframe diagonal right in front of an unannounced Tessa Byrne seated in Row Ten -> Irreversible consequence: St. Mark wins total artistic proof in front of Royal Court just before Tessa steps onto the apron with Finch's legal bomb.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Feels secretly jealous seeing another actress win a standing ovation in her role.",
                    "original_chosen_reaction": "Applauds with genuine unguarded exhilaration beside Julian, celebrating that Naomi did not copy a single syllable and still tore the roof off Cue Forty-Two.",
                    "new_light_reframe": "Crowns Simone's Season 2 maturity—true artistic mastery delights in peers rather than hoarding applause.",
                    "voice_fingerprint_check": "Generous, razor-clear warmth ('she tore the roof off that third second anyway').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Still grumbles about percentages after the standing ovation.",
                    "original_chosen_reaction": "Laughs with genuine shaky relief, declares Naomi just saved her winter bridge, and instantly catches the legal envelope under Tessa Byrne's arm.",
                    "new_light_reframe": "Keeps Martha razor-sharp and emotionally earned.",
                    "voice_fingerprint_check": "Veteran producer grit ('She did not fly across the Atlantic in December just to applaud').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, quiet creative awe watching living theater happen with zero strings attached to his fingers.",
                    "whole_life_pressure": "Tessa Byrne walking down toward the empty apron carrying a London solicitors' envelope.",
                    "sensory_perceptions": {
                        "sight": "Rafael raising Naomi Delgado's hand dead-even in warm golden spill; Tessa Byrne striding briskly down the center carpet.",
                        "hearing": "Four hundred seventy-five winter coats roaring through the gilded dome.",
                        "touch_and_kinesthetics": "Warm polished brass rail beneath his open hands.",
                        "smell": "Wet wool, warm stage lights, cold lobby draft.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing at this exact brass rail on Critics' Preview night learning that letting go makes the work twice as loud."],
                    "emotions": {
                        "surface_emotion": "deep_settled_triumph",
                        "hidden_underlying_emotion": "razor_alertness_spotting_tessa_byrne_envelope",
                    },
                    "needs": ["Meet Tessa Byrne on the apron beside the whole company and hear London's news straight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical relief feeling her Montreal film dream and St. Mark's survival harmonize completely.",
                    "whole_life_pressure": "Evening call is in three hours; her voice already feels steadier after two hours of silence.",
                    "sensory_perceptions": {
                        "sight": "Naomi bowing cleanly beside Rafael, neither shrinking nor overplaying the ovation.",
                        "hearing": "Martha laughing with real relief for the first time since November.",
                        "touch_and_kinesthetics": "Warm palms stinging pleasantly from applauding.",
                        "smell": "Wool scarf and old velvet.",
                        "taste": "Honey.",
                    },
                    "triggered_memories": ["Looking into Naomi's eyes during Tuesday callbacks and recognizing a true peer instantly."],
                    "emotions": {
                        "surface_emotion": "bright_unmasked_joy",
                        "hidden_underlying_emotion": "curious_alertness_watching_tessa_byrne_approach_the_stage",
                    },
                    "needs": ["Congratulate Naomi cleanly backstage and hear what Tessa flew over to deliver"],
                    "intentions": "Walk down the aisle beside Julian, Daniel, and Martha to greet Tessa Byrne on the apron.",
                    "internal_monologue": "She owned every square inch of that porch on her own terms. Montreal is safe, Rafael is glowing, and now Tessa Byrne has landed in person.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Huge burst of winter oxygen immediately tempered by veteran legal radar spotting Tessa's London envelope.",
                    "whole_life_pressure": "Her corporate lawyer's courier left Lindholm's Season 1 archive box on her mezzanine desk thirty minutes ago.",
                    "sensory_perceptions": {
                        "sight": "Thick cream London solicitors' envelope tucked firmly beneath Tessa Byrne's navy coat sleeve.",
                        "hearing": "Audience murmuring excitedly about Naomi Delgado all the way into the snowy lobby.",
                        "touch_and_kinesthetics": "Folded box-office wrap crumpled warm in her palm.",
                        "smell": "Wet snow and old carpet.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Alistair Finch's parting warning beside the freight elevator about solicitors reading Arthur's binder."],
                    "emotions": {
                        "surface_emotion": "thrilled_sharp_alertness",
                        "hidden_underlying_emotion": "cold_suspicion_that_arthur_binder_just_bit_london",
                    },
                    "needs": ["Hear Tessa's news immediately and compare it against the archive box upstairs"],
                    "intentions": "Head straight down to the apron with Julian and Daniel to greet Tessa.",
                    "internal_monologue": "Zero refunds in a blizzard! And here comes Tessa Byrne with a Mayfair solicitors' envelope. Damn you, Arthur, what did you bury in that binder?",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet creative exhilaration seeing his Act Two hold across two totally distinct lead actresses.",
                    "whole_life_pressure": "His complete twenty-two-page Act One draft of Winter Quarters sits tucked inside his leather messenger bag.",
                    "sensory_perceptions": {
                        "sight": "Tessa Byrne pausing neatly beside the orchestra rail waiting for the last patrons to clear.",
                        "hearing": "The final warm wave of applause dying away into winter hush.",
                        "touch_and_kinesthetics": "Heavy yellow pages of Winter Quarters resting snug inside his canvas bag against his hip.",
                        "smell": "Cold air and stage pine.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Leaving two single yellow pages on Row Four Seat One in Beat 64."],
                    "emotions": {
                        "surface_emotion": "dry_startled_focus",
                        "hidden_underlying_emotion": "deep_pride_watching_his_play_survive_cast_change_unbroken",
                    },
                    "needs": ["Find out why Tessa Byrne flew unannounced into a New York snowstorm"],
                    "intentions": "Walk down to the apron with Julian and Martha carrying his messenger bag.",
                    "internal_monologue": "Tessa Byrne sat in Row Ten through a blizzard matinee to watch an emergency standby debut. Alistair Finch is about to have a very bad week—unless that envelope says otherwise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Electric post-curtain adrenaline steadying cleanly as Rafael wraps her in a fierce backstage hug.",
                    "whole_life_pressure": "Needs to peel off her mic pack and catch her breath before evening crew resets the porch.",
                    "sensory_perceptions": {
                        "sight": "Claire grinning wide from the stage-right monitor desk giving her two crisp thumbs up.",
                        "hearing": "Rafael laughing aloud in the wing saying Martha owes her three-inch gold marquee letters.",
                        "touch_and_kinesthetics": "Warm buzz humming cleanly through her shoulders and palms.",
                        "smell": "Stage dust, warm lamp heat, winter wool.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Walking out of a commercial rehearsal in 2022 swearing she would never let a stopwatch replace craft."],
                    "emotions": {
                        "surface_emotion": "radiant_grounded_relief",
                        "hidden_underlying_emotion": "deep_belonging_realizing_she_just_earned_broadway_on_her_own_voice",
                    },
                    "needs": ["Step back onto the apron to greet Simone and the company"],
                    "intentions": "Walk out from the wing beside Rafael and Claire right as Tessa Byrne reaches the stage edge.",
                    "internal_monologue": "Four hundred seventy-five people in dead silence on count three. No mirror, no stopwatch, just the doorframe and Rafael's eyes. Best afternoon of my life.",
                    "offscreen_activity": "Steps off into stage-right wings to a fierce hug from Rafael and Claire's crisp approval, then walks back onto the apron right as Julian, Simone, Daniel, Martha, and Tessa converge.",
                },
            ],
        },
        "screenplay_beat": {"script": script78},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado just conquered Cue Forty-Two in a blizzard standing ovation right in front of an unannounced Tessa Byrne—who is striding down to St. Mark's apron holding a London solicitors' envelope.",
            "prompt": "Step forward forty-three minutes to 4:35 PM on St. Mark's warm ghost-lit apron as Tessa Byrne greets the full company in person and drops Alistair Finch's Clause 14 legal counterstrike.",
        },
    }

    # =========================================================================
    # BEAT 79: Wed Dec 16, 2026 - 16:35:00Z (+43 minutes)
    # St. Mark Mainstage Apron under warm ghost light before evening call.
    # Tessa Byrne greets Naomi, Rafael, Simone, Daniel, Claire, Martha, Julian
    # in person; praises Naomi's sovereign performance ("tells me more about
    # Julian's room than forty pages of legal copy"); then opens the London
    # solicitors' envelope: Alistair Finch just filed a formal UK option
    # challenge citing Clause 14 of Arthur Lindholm's Season 1 seed-development
    # binder (18-month UK right-of-first-refusal tail on The Glass Porch),
    # blocking Royal Court from ratifying The Glass Porch for Spring 2027!
    # =========================================================================
    p79 = (
        "I step forward forty-three minutes past the emptying snowy auditorium to Wednesday at 4:35 PM on St. Mark's "
        "warm ghost-lit apron, gathered beside Naomi Delgado, Rafael, Simone, Daniel, Claire, and Martha as Royal "
        "Court artistic director Tessa Byrne climbs the wooden stage steps in person, congratulates Naomi with sharp "
        "genuine warmth, and then slides a heavy cream London solicitors' notice out from under her arm. Listening "
        "calmly as Tessa reveals that Alistair Finch's lawyers just filed a formal UK right-of-first-refusal "
        "challenge citing Clause Fourteen of Arthur Lindholm's Season One seed-development binder to freeze The "
        "Glass Porch out of Sloane Square for Spring twenty-twenty-seven, I keep my voice dry and steady before "
        "Martha can explode: "
        '"Thank you for flying through a nor\'easter to see this company with your own eyes, Tessa, because watching '
        'Naomi and Rafael hold that room just buried Alistair\'s cultural smear permanently. Now hand Martha that '
        'Clause Fourteen notice straight so we read every syllable against her original Season One archive box '
        'upstairs right now. Arthur Lindholm pulled two-point-two million in November, so let us see in black and '
        'white whether his solicitors actually hold a live eighteen-month UK hook on The Glass Porch or merely enough '
        'legal smoke to stall Monday\'s board vote."'
    )
    script79 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - LATE AFTERNOON",
        "",
        "One warm ghost light glows over the painted porch. Tessa Byrne shakes Naomi Delgado's hand warmly beside Rafael, Simone, Daniel, Claire, Martha, and Julian, then pulls a thick cream solicitors' notice from her navy coat.",
        "",
        "TESSA",
        f"""First, Miss Delgado, let one London artistic director tell you plainly: you did not imitate Simone's breath for half a second, and you held four hundred seventy-five frozen New Yorkers in absolute stillness. Seeing that unannounced tells me more about Julian's rehearsal room than forty pages of legal copy. Alistair Finch's whisper campaign about Svengali conditioning died permanently at three-fifty-two PM. {sc("M", "person_or_agent", "npc_naomi", 25, {"emotional": "radiant_grounded_relief -> deep_quiet_sovereign_pride", "knowledge_gained": "Received unannounced eyewitness praise from Royal Court artistic director Tessa Byrne following her storm matinee debut"}, "Tessa Byrne praised Naomi Delgado's independent artistry directly before the company")}""",
        "Which explains why Alistair switched weapons six hours ago in London. Read the filing my legal counsel emailed me before I boarded the cab from JFK: Alistair's solicitors just served Royal Court with a formal UK right-of-first-refusal challenge citing Clause Fourteen of Arthur Lindholm's original Season One seed-development agreement on The Glass Porch.",
        "",
        "Martha's head snaps sharply up, eyes blazing with instant memory.",
        "",
        "MARTHA",
        f"""Arthur pulled his two-point-two million West End financing in front of witnesses on November eighteenth! He exited our board permanently! How does a man who walked off a London deal claim a UK option tail? {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "stunned_exhilarated_vindication -> razor_combative_alarm", "knowledge_gained": "Learned Alistair Finch served Royal Court a formal UK right-of-first-refusal challenge citing Clause 14 of Arthur Lindholm's Season 1 seed-development agreement"}, "Tessa Byrne delivered Finch's Clause 14 UK option challenge blocking The Glass Porch in London")}""",
        "",
        "TESSA",
        "Because Clause Fourteen sits inside his original early-seed development binder from last year, Martha, not the November co-financing letter he tore up. My solicitors say he may lose eventually in High Court, yet he holds enough eighteen-month legal smoke to tie The Glass Porch in injunctions for six months and blow straight past our Spring twenty-twenty-seven slot.",
        "",
        "JULIAN",
        "Thank you for flying through a nor'easter to see this company with your own eyes, Tessa, because watching Naomi and Rafael hold that room just buried Alistair's cultural smear permanently. Now hand Martha that Clause Fourteen notice straight so we read every syllable against her original Season One archive box upstairs right now. Arthur Lindholm pulled two-point-two million in November, so let us see in black and white whether his solicitors actually hold a live eighteen-month UK hook on The Glass Porch or merely enough legal smoke to stall Monday's board vote.",
        "",
        "Daniel slips one hand quietly onto the strap of his worn messenger bag, lifting a sharp, unblinking gaze from Tessa's notice straight to Martha.",
        "",
        "DANIEL",
        f"""Bring the archive box to the mezzanine walnut table right now, Martha. And Tessa, stay for forty minutes before you head back to your hotel. If Arthur really locked an eighteen-month tail onto The Glass Porch, I have something else sitting inside this bag that Arthur Lindholm never paid a nickel to touch. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "dry_startled_focus -> fierce_visionary_clarity", "knowledge_gained": "Realized Clause 14 applies solely to The Glass Porch while his 22-page draft of Winter Quarters carries zero Lindholm encumbrance"}, "Daniel spotted the clean legal flank around Clause 14 using his unencumbered Winter Quarters draft")}""",
        "",
        "CLAIRE",
        "Two hours and twenty-five minutes until Simone's evening curtain, everybody. Mezzanine table is clear and hot coffee is waiting upstairs.",
    ])

    beat79 = {
        "turn_metadata": {
            "beat_id": 79,
            "scene_title": "Tessa Byrne on the Apron",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-12-16T16:35:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 | 4:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "43 minutes",
            "calendar_check": "Advances monotonically +43m from Wednesday Dec 16 15:52:00Z rear auditorium to Wednesday Dec 16 16:35:00Z mainstage apron.",
            "why_cut_here": "Pays off Alistair Finch's subtle Beat 70 freight-elevator foreshadowing with realistic commercial-law teeth: Tessa validates Julian's rehearsal culture completely after watching Naomi, then reveals Finch's Clause 14 UK right-of-first-refusal challenge stalling The Glass Porch past Spring 2027—right as Daniel touches his messenger bag holding Winter Quarters.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa wants to save Royal Court's spring partnership before Monday's board vote; Martha wants to check Clause 14 against her archive binder; Daniel sees an audacious clean flank via Winter Quarters.",
                    "what_if_they_fail": "Six months of London injunctions kill The Glass Porch's Spring 2027 transfer and hand London's entire spring season to Lindholm and Finch.",
                    "why_now": "Six hours after Finch's solicitors served Royal Court in London, five days before Monday's board vote.",
                },
                "value_charge_flip": "royal_court_transfer: eyewitness_victory -> legally_blocked_by_clause_14",
                "active_opposition_and_clock": "Clause 14 UK right-of-first-refusal challenge + Monday board vote + 2h 25m to evening curtain.",
                "someone_behaves_badly": "Offscreen, Arthur Lindholm and Alistair Finch weaponized a buried Season 1 seed-development UK option tail to freeze Royal Court out of Spring 2027 even after Lindholm walked off West End financing.",
            },
            "core_problem": "IS: Winning the artistic and moral battle cleanly did not stop Lindholm and Finch from using buried contract ink to stall The Glass Porch past Spring 2027. SHOULD: Real creative independence requires building forward onto unencumbered ground rather than bleeding out in Mayfair courts.",
            "pressure_and_dilemma": "Pivoting Royal Court onto Daniel's new play Winter Quarters escapes Lindholm completely—yet immediately raises who stars in it and when Julian must cross the Atlantic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Finch's Clause 14 filing strikes directly inside the 10-day commercial window trying to block The Glass Porch before Monday ratification.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Lindholm's legal counter-move tests whether St. Mark's independent London path survives past his old development ink.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado's sovereign matinee performance just gave Tessa undeniable eyewitness confidence in Julian's rehearsal room.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone watches Daniel touch his messenger bag, already sensing London is about to demand far more than four days in December.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Naomi Delgado proved Julian's ensemble operates with total actor sovereignty",
                        "Finch served Royal Court a Clause 14 UK right-of-first-refusal notice stalling The Glass Porch",
                        "Daniel just signaled he is carrying an unencumbered draft of Winter Quarters inside his messenger bag",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle will take days to consider starring in a world premiere directed by Julian",
                    ],
                    "hides": [
                        "Quiet fierce thrill—premiering Daniel's brand-new play at Sloane Square is an even stronger artistic coup than a Broadway transfer",
                    ],
                    "must_not_know": [
                        "How fast Hannah Doyle is about to respond once Tessa texts her from the mezzanine",
                    ],
                    "nested_tom": [
                        "Tessa believes Daniel's new pages are the exact clean flank that leaves Alistair Finch empty-handed",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Arthur Lindholm owns zero ink on Winter Quarters",
                        "Twenty-two fresh yellow Act One pages sit inside his messenger bag right now",
                    ],
                    "falsely_believes": [
                        "Tessa will simply ask to read Winter Quarters over Christmas before deciding",
                    ],
                    "hides": [
                        "Startling certainty that the fierce female lead in Winter Quarters fits Hannah Doyle down to the bone",
                    ],
                    "must_not_know": [
                        "That Tessa will immediately demand January London rehearsals and Hannah Doyle as lead",
                    ],
                    "nested_tom": [
                        "Daniel believes pivoting Sloane Square to a world premiere turns Finch's legal trap into their greatest creative leap",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Her Season 1 Lindholm archive box sits upstairs on her mezzanine desk right now",
                        "Clause 14 threatens to tie The Glass Porch in London injunctions past Spring 2027",
                    ],
                    "falsely_believes": [
                        "Maybe Clause 14 expired automatically when Lindholm pulled his $2.2M London financing",
                    ],
                    "hides": [
                        "Grim suspicion Alistair Finch's London solicitors checked every survival clause before serving Royal Court",
                    ],
                    "must_not_know": [
                        "That pivoting London to Winter Quarters means Julian may have to fly to London in January during St. Mark's toughest winter month",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel's new play might rescue London while still leaving her to fight January's 92% Broadway floor",
                    ],
                },
            },
            "cause_and_effect": "Tessa witnessed Naomi's blizzard triumph in Beat 78 -> Because of that, she praises the company openly on the apron before unveiling Finch's Clause 14 UK option challenge blocking The Glass Porch -> Irreversible consequence: the team heads upstairs to audit Martha's archive binder while Daniel prepares to put Winter Quarters onto the walnut table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa",
                    "obvious_cliche_reaction": "Gives up on Royal Court's spring slot apologetically.",
                    "original_chosen_reaction": "Separates cultural proof (won completely by Naomi) from legal friction (Clause 14's six-month delay weapon) with brisk London clarity, immediately reading Daniel's glance at his bag.",
                    "new_light_reframe": "Establishes Tessa as an agile institutional strategist worthy of fighting Alistair Finch.",
                    "voice_fingerprint_check": "Crisp British realism ('enough eighteen-month legal smoke to tie The Glass Porch in injunctions').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic clarity clicking instantly without panic—recognizing Finch's Beat 70 freight-elevator hint finally landed in full.",
                    "whole_life_pressure": "Mezzanine audit in five minutes; Simone's evening show in two hours and twenty-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Tessa's thick cream London notice contrasting sharply against the warm ghost light; Daniel's hand resting squarely on his messenger bag.",
                        "hearing": "Claire calling two hours twenty-five minutes to evening curtain cleanly.",
                        "touch_and_kinesthetics": "Warm wooden apron beneath his boots.",
                        "smell": "Stage pine, damp cashmere from Tessa's coat, faint snow.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Alistair Finch checking his gold watch beside the freight elevator Friday saying his solicitors read Arthur's binder very carefully."],
                    "emotions": {
                        "surface_emotion": "cool_unflappable_focus",
                        "hidden_underlying_emotion": "electric_recognition_of_what_daniel_yellow_pages_mean",
                    },
                    "needs": ["Verify Clause 14 upstairs with Martha and see what Tessa proposes for Winter Quarters"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline of a classic Sloane Square counter-move clicking into focus as Daniel touches his messenger bag.",
                    "whole_life_pressure": "Hannah Doyle is awake in London waiting for Tessa's post-matinee text.",
                    "sensory_perceptions": {
                        "sight": "Daniel's worn leather bag bulging slightly with fresh yellow rag paper.",
                        "hearing": "Martha's brisk anger rising cleanly over Arthur Lindholm's old seed binder.",
                        "touch_and_kinesthetics": "Heavy cream legal notice handed cleanly into Martha's fingers.",
                        "smell": "Old Broadway wood and winter snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Hearing Daniel's agent whisper eighteen pages of Winter Quarters already existed."],
                    "emotions": {
                        "surface_emotion": "composed_analytical_poise",
                        "hidden_underlying_emotion": "fierce_strategic_excitement_sensing_a_world_premiere_flank",
                    },
                    "needs": ["Confirm Clause 14 upstairs and read Daniel's yellow pages before texting Hannah Doyle"],
                    "intentions": "Follow Martha, Julian, Daniel, and Simone upstairs to the mezzanine walnut table.",
                    "internal_monologue": "Alistair thought Clause Fourteen locked us out of spring. If those yellow pages in Daniel's bag match half the fire I just saw onstage, Sloane Square is about to outflank Mayfair completely.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden unmistakable creative convergence realizing why Winter Quarters wrote itself so fiercely over the last two weeks.",
                    "whole_life_pressure": "Still has Act Two to write—putting unfinished pages onto Royal Court's table means committing to a blistering winter deadline.",
                    "sensory_perceptions": {
                        "sight": "Tessa's sharp eyes flicking straight down to his messenger bag.",
                        "hearing": "Martha swearing softly as she flips the first page of the London notice.",
                        "touch_and_kinesthetics": "Warm leather strap firm across his palm.",
                        "smell": "Stage wood and hot coffee drifting down from the mezzanine.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Laying two single yellow sheets on Row Four Seat One in Beat 64 as a quiet promise to build again cleanly."],
                    "emotions": {
                        "surface_emotion": "calm_decisive_spark",
                        "hidden_underlying_emotion": "startled_thrill_realizing_winter_quarters_could_open_london",
                    },
                    "needs": ["Put Winter Quarters onto the walnut table cleanly once Martha checks Clause 14"],
                    "intentions": "Walk upstairs with Julian, Tessa, Martha, and Simone and lay all twenty-two yellow pages open.",
                    "internal_monologue": "Arthur Lindholm never spent a cent on Winter Quarters. Put it on the table, Daniel. Let Alistair Finch sue an empty room.",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded poise absorbing Tessa Byrne's rare eyewitness praise without losing her footing.",
                    "whole_life_pressure": "Needs to text her sister in Chicago that she just made her Broadway debut in a blizzard.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling warmly at her across the ghost light as the others head toward the mezzanine stairs.",
                        "hearing": "Tessa's crisp British voice naming three-fifty-two PM as the death of Finch's smear.",
                        "touch_and_kinesthetics": "Warm solid handshake fading gently on her palm.",
                        "smell": "Stage rosin and snow-chilled air.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Standing on white spike tape eight days ago arguing page sixty-one punctuation with Rafael."],
                    "emotions": {
                        "surface_emotion": "cool_grounded_dignity",
                        "hidden_underlying_emotion": "quiet_soaring_joy_knowing_she_belongs_on_broadway_permanently",
                    },
                    "needs": ["Rest briefly with Rafael and Simone before evening half-hour call"],
                    "intentions": "Step back to the green room with Rafael to decompress while Julian, Daniel, Martha, Simone, and Tessa audit Clause 14 upstairs.",
                    "internal_monologue": "Royal Court's artistic director shook my hand in the ghost light and said Finch's smear died at three-fifty-two. Call your sister, Naomi.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet evening vigilance in Islington awaiting Tessa's report from New York.",
                    "whole_life_pressure": "Late London evening (9:35 PM GMT); her phone sits beside her radio script on the table.",
                    "sensory_perceptions": {
                        "sight": "London rain glistening on Islington glass; her phone silent beside her mug.",
                        "hearing": "Quiet kettle hiss in her kitchen.",
                        "touch_and_kinesthetics": "Warm wool cardigan pulled neat around her wrists.",
                        "smell": "Black tea and damp London night.",
                        "taste": "Tea.",
                    },
                    "triggered_memories": ["Reading Julian's unvarnished October 2023 Donmar disclosure memorandum Saturday morning."],
                    "emotions": {
                        "surface_emotion": "cool_watchful_patience",
                        "hidden_underlying_emotion": "unexpected_curiosity_about_what_tessa_saw_on_forty_fourth_street",
                    },
                    "needs": ["Hear Tessa's honest report on St. Mark and Finch's Clause 14 ambush tonight"],
                    "intentions": "Answer immediately when Tessa texts from St. Mark's mezzanine.",
                    "internal_monologue": "Alistair served Clause Fourteen before breakfast, and Tessa is sitting inside St. Mark right now. Let us see what they pull out of the fire.",
                    "offscreen_activity": "Waits awake in her Islington kitchen at 9:35 PM London time with her phone beside her tea for Tessa Byrne's post-matinee report from St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script79},
        "player_handoff": {
            "active_dilemma": "Tessa Byrne confirmed Alistair Finch served Royal Court a Clause 14 UK right-of-first-refusal notice stalling The Glass Porch past Spring 2027—and Daniel is carrying twenty-two unencumbered yellow pages of Winter Quarters upstairs.",
            "prompt": "Step forward forty minutes to 5:15 PM around St. Mark's mezzanine walnut table for the Season 2 Act I climax and cliffhanger as Clause 14 is verified, Winter Quarters hits the table, and Hannah Doyle texts straight from London.",
        },
    }

    # =========================================================================
    # BEAT 80: Wed Dec 16, 2026 - 17:15:00Z (+40 minutes)
    # St. Mark Mezzanine Lounge Walnut Table — SEASON 2 ACT I CLIFFHANGER!
    # Martha opens the Season 1 archive binder to Clause 14 confirming Lindholm
    # & Finch hold an 18-month UK option tail stalling The Glass Porch past
    # Spring 2027. Daniel lays his 22 fresh yellow pages of Winter Quarters
    # onto the table (zero Lindholm ink!). Tessa proposes outflanking Finch
    # cleanly with a Sloane Square world premiere of Winter Quarters under
    # trg_royal_court_open_minutes—IF Hannah Doyle agrees to star in Daniel's
    # fierce lead role AND Julian flies to London in January!
    # Every active trigger collides at once as Hannah Doyle texts Julian live
    # from London: "Fly out Monday without Martha, without press, and read
    # Scene One aloud with me on an empty stage. My terms, Julian. Yes or no?"
    # =========================================================================
    p80 = (
        "I step forward forty minutes to Wednesday at 5:15 PM around St. Mark's mezzanine walnut table as freezing "
        "snow beats against Forty-Fourth Street windows and Martha slams Arthur Lindholm's Season One archive binder "
        "open to Clause Fourteen, confirming his eighteen-month UK option tail gives Alistair Finch enough legal "
        "smoke to freeze The Glass Porch out of London past Spring twenty-twenty-seven. Watching Daniel lay his "
        "twenty-two fresh yellow pages of Winter Quarters squarely over the legal notice and Tessa Byrne light up "
        "proposing a Sloane Square world premiere under our Open-Minutes Charter if Hannah Doyle stars in Daniel's "
        "lead role and I fly to London in January right before Simone leaves for Montreal, I read Hannah Doyle's "
        "direct incoming text from London aloud across the silent walnut table so every person in the room hears "
        "the exact cliff-edge facing us: "
        '"Listen to what Hannah Doyle just sent from London while Tessa read page one of Winter Quarters: Tessa told '
        'her about Daniel\'s yellow pages and Alistair\'s Clause Fourteen trap. She says if I want her onstage in '
        'Sloane Square in January, I fly out Monday alone without Martha or press and read Scene One aloud with her '
        'on an empty stage on her terms, yes or no. Martha holds ninety-two percent with Rafael and Naomi, Simone '
        'flies to Montreal right behind it, and London just asked me back into the room I broke three years ago. '
        'Tell me straight where everyone stands before I answer."'
    )
    script80 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "Snow lashes dark arched glass. Martha's opened Season 1 archive binder sits splayed to Clause 14 beside Daniel's twenty-two fresh yellow pages of Winter Quarters. Tessa Byrne finishes scanning Scene One, lifting razor-bright eyes across Martha, Daniel, Simone, and Julian.",
        "",
        "MARTHA",
        f"""Clause Fourteen survives termination for eighteen months on UK commercial rights to The Glass Porch. Arthur knew it when he tore up the November letter. Alistair Finch can stall The Glass Porch past spring without winning a single day in court. {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "clause_14_blocks_glass_porch_uk_transfer_for_18_months"}, "Martha verified Clause 14 of Lindholm's Season 1 seed binder gives Finch legal smoke to freeze The Glass Porch out of Spring 2027 London")}""",
        "",
        "DANIEL",
        "Which leaves Arthur Lindholm holding eighteen months of dry ink on The Glass Porch while owning zero commas on Winter Quarters. Read page three, Tessa; I wrote that lead voice without even realizing whose steel I was hearing.",
        "",
        "Tessa sets the yellow pages gently down, glancing briefly at her glowing phone before fixing Julian with stark, exhilarating clarity.",
        "",
        "TESSA",
        f"""A world premiere of Winter Quarters at Royal Court downstairs under our Open-Minutes Charter leaves Alistair Finch suing thin air while The Harbour Lease opens opposite Daniel's brand-new play. One catch, Julian: my board ratifies a world premiere Monday only if Hannah Doyle steps back onstage to lead it, and only if you fly to London in January to open table work under her charter. I just texted Hannah Scene One five minutes ago. {sc("M", "person_or_agent", "npc_tessa", 50, {"emotional": "profoundly_impressed_urgent_resolve -> audacious_institutional_gambit", "knowledge_gained": "Proposed flanking Finch's Clause 14 trap via a Spring 2027 Royal Court world premiere of Daniel's Winter Quarters starring Hannah Doyle with January London rehearsals"}, "Tessa Byrne proposed a Royal Court world premiere of Winter Quarters starring Hannah Doyle to outflank Clause 14")}""",
        "",
        "Julian's phone vibrates once sharply against the walnut table. He lifts it calmly, reads Hannah Doyle's London message in plain daylight, and speaks steady and clear across the hush.",
        "",
        "JULIAN",
        f"""Listen to what Hannah Doyle just sent from London while Tessa read page one of Winter Quarters: Tessa told her about Daniel's yellow pages and Alistair's Clause Fourteen trap. She says if I want her onstage in Sloane Square in January, I fly out Monday alone without Martha or press and read Scene One aloud with her on an empty stage on her terms, yes or no. Martha holds ninety-two percent with Rafael and Naomi, Simone flies to Montreal right behind it, and London just asked me back into the room I broke three years ago. Tell me straight where everyone stands before I answer. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 75, {"activation_status": "firing", "intensity_level": "clause_14_pivot_to_winter_quarters_and_hannah_doyle_monday_london_ultimatum"}, "Hannah Doyle issued a direct Monday London empty-stage ultimatum colliding trg_royal_court_open_minutes with St. Mark's January floor and Simone's Montreal leave", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Simone rests her hand steady on the walnut edge beside Julian's screen, eyes clear and fiercely honest.",
        "",
        "SIMONE",
        f"""Naomi proved this porch stands without us babysitting it, Julian. If Hannah Doyle will walk onto an empty Sloane Square stage with you Monday on her terms, get on that plane. Just know what January in London and March in Montreal mean for us, and never hide behind a flight grid when you answer her. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "radiant_unthreatened_exhilaration -> clear_eyed_transatlantic_courage", "knowledge_gained": "Learned Hannah Doyle demanded Julian fly alone to London Monday to read Scene One of Winter Quarters on an empty stage"}, "Simone backed Julian facing Hannah Doyle in London while holding trg_offstage_parity_vow squarely alive")}""",
        "",
        "MARTHA",
        "Naomi and Rafael hold Forty-Fourth Street above ninety-two percent through January snow. Go beat Arthur Lindholm with Daniel's new play; Hannah Doyle is waiting on your thumb.",
        "",
        "Across the silent walnut table, Hannah's cursor blinks steadily on Julian's lit phone screen: 'My terms, Julian. Yes or no?'",
    ])

    beat80 = {
        "turn_metadata": {
            "beat_id": 80,
            "scene_title": "The Winter Floor & The Second Play",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-12-16T17:15:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 | 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from Wednesday Dec 16 16:35:00Z apron to Wednesday Dec 16 17:15:00Z mezzanine walnut table; Season 2 Act I closes cleanly at Beat 80.",
            "why_cut_here": "Delivers a razor-taut, grounded prestige-TV Season 2 Act I cliffhanger: Clause 14 genuinely blocks The Glass Porch in London, Daniel's Beat 64 yellow pages (Winter Quarters) emerge as the clean unencumbered flank, Tessa proposes a world premiere led by Hannah Doyle in January, and Hannah Doyle texts Julian directly demanding he fly out Monday alone to read Scene One on an empty Sloane Square stage—colliding every active trigger at once right on 'Yes or no?'",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa wants a Royal Court world premiere of Winter Quarters led by Hannah Doyle; Hannah wants Julian alone on an empty London stage Monday on her terms; Simone wants full transatlantic honesty without flight-grid armor; Martha wants St. Mark held above 92%.",
                    "what_if_they_fail": "Saying no hands spring London completely to Lindholm and Finch; saying yes forces Julian back into the London room he scarred in 2023 while splitting Julian and Simone across January London and March Montreal.",
                    "why_now": "5:15 PM Wednesday—Hannah Doyle's direct text waits live on Julian's screen five days before Monday's London board vote.",
                },
                "value_charge_flip": "season_2_act_1: blocked_transfer -> audacious_world_premiere_ultimatum",
                "active_opposition_and_clock": "Clause 14 18-month blockade + Alistair Finch's Harbour Lease + Martha's January 92% winter floor + Simone's early-March Montreal shoot + Hannah Doyle's live 'Yes or no?' text.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Lindholm's Clause 14 froze The Glass Porch out of spring London, leaving only one audacious counter-move—returning to Sloane Square in January to direct Daniel's brand-new play starring the exact actress Julian wounded in 2023. SHOULD: Earned craft and open accountability must risk genuine personal vulnerability across two cities rather than retreating to safety.",
            "pressure_and_dilemma": "Saying yes to Hannah Doyle's empty-stage Monday test launches Chunk 08 directly into London's crucible under trg_royal_court_open_minutes while leaving Martha, Rafael, and Naomi holding St. Mark's 92% winter floor AND stretching trg_offstage_parity_vow across January London and March Montreal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Pivots dramatically from transferring The Glass Porch (blocked by Clause 14) to premiering Daniel's Winter Quarters in London while Naomi and Rafael guard St. Mark's 92% winter floor.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Collides straight into Hannah Doyle's Monday empty-stage test—her personal ratification decides both starring and Monday's board vote.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado's storm triumph just proved Martha and Rafael can guard St. Mark's January floor if Julian flies to London.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Collides at peak tension with January London + early-March Montreal; Simone backs Julian freely while reminding him never to hide behind a flight grid again.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Clause 14 legally blocks The Glass Porch from Royal Court for 18 months",
                        "Tessa proposed a world premiere of Daniel's Winter Quarters starring Hannah Doyle starting January rehearsals in London",
                        "Hannah Doyle just texted Julian directly demanding he fly out Monday alone to read Scene One on an empty Sloane Square stage",
                    ],
                    "falsely_believes": [
                        "Monday's London reading with Hannah will be purely a quiet textual test before January schedules lock",
                    ],
                    "hides": [
                        "Fierce ache mixed with profound pride—knowing saying 'get on that plane' is the purest proof of adult love she can give him",
                    ],
                    "must_not_know": [
                        "What fierce personal conditions Hannah Doyle will lay down on Sloane Square's empty stage in Chunk 08",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will answer Hannah cleanly and fly to London without losing their Grove Street parity",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Hannah Doyle responded within five minutes demanding an empty-stage Monday reading with Julian alone",
                        "Martha and Simone both backed Julian taking the flight cleanly",
                    ],
                    "falsely_believes": [
                        "Alistair Finch won't hear about the Winter Quarters pivot until after Monday's board vote",
                    ],
                    "hides": [
                        "Deep artistic thrill—if Hannah and Julian make Scene One catch fire Monday, Spring 2027 London belongs to Sloane Square",
                    ],
                    "must_not_know": [
                        "How Nadia Osei's Wednesday Times dispatch exposing Finch's $300K freight-elevator bribe is about to hit London breakfast tables tomorrow morning",
                    ],
                    "nested_tom": [
                        "Tessa believes Hannah would never have texted back in five minutes unless Daniel's yellow pages genuinely hooked her soul",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Clause 14 stalls The Glass Porch UK rights for 18 months, while Winter Quarters carries zero Lindholm ink",
                        "She, Rafael, Claire, and Naomi must hold St. Mark's 92% winter floor through January snow while Julian works in London",
                    ],
                    "falsely_believes": [
                        "Nadia Osei's Thursday visit to watch Naomi Delgado will now be an easy victory lap",
                    ],
                    "hides": [
                        "Fierce protective joy watching her company outmaneuver Arthur Lindholm's dirtiest legal trap",
                    ],
                    "must_not_know": [
                        "What commercial counter-move Finch and Lindholm will launch in London once Winter Quarters leaks in Chunk 08",
                    ],
                    "nested_tom": [
                        "Martha believes Naomi Delgado's storm triumph just handed Julian the freedom to go win London cleanly",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His two yellow pages from Beat 64 just became Royal Court's Spring 2027 world premiere counter-strike",
                        "Hannah Doyle read Scene One in five minutes and demanded a live Monday reading with Julian",
                    ],
                    "falsely_believes": [
                        "He has plenty of quiet January weeks in Brooklyn to finish Act Two of Winter Quarters",
                    ],
                    "hides": [
                        "Quiet awe realizing every single beat since November 4 led straight to this exact walnut table",
                    ],
                    "must_not_know": [
                        "That Tessa will want him flying to London right behind Julian once Hannah ratifies Scene One",
                    ],
                    "nested_tom": [
                        "Daniel believes writing that fierce Dublin cadence into Winter Quarters wasn't an accident at all",
                    ],
                },
            },
            "cause_and_effect": "Tessa delivered Finch's Clause 14 legal blockade in Beat 79 -> Because of that, Martha confirms the 18-month UK option tail on The Glass Porch, Daniel places his 22 unencumbered yellow pages of Winter Quarters onto the table, Tessa proposes a Royal Court world premiere starring Hannah Doyle, and Hannah texts Julian demanding a solo Monday empty-stage reading -> Irreversible consequence: Season 2 Act I closes on a taut transatlantic cliffhanger setting up Chunk 08's London crucible and St. Mark's January 92% defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Agrees eagerly over text to star in Daniel's new play.",
                    "original_chosen_reaction": "Demands Julian fly out Monday alone—no producer, no press—and read Scene One aloud with her on an empty stage strictly on her own terms, yes or no.",
                    "new_light_reframe": "Turns Chunk 08's opening into an electrifying, intimate artistic reckoning over 2023 London with zero sentimentality.",
                    "voice_fingerprint_check": "Unforgiving, laser-direct London theater challenge ('My terms, Julian. Yes or no?').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Pleads with Julian not to leave for London in January.",
                    "original_chosen_reaction": "Tells him straight to get on the plane while naming the real cost of January London and March Montreal cleanly without letting him hide behind flight grids.",
                    "new_light_reframe": "Raises trg_offstage_parity_vow to peak adult courage heading into Season 2 Act II.",
                    "voice_fingerprint_check": "Clear-eyed unpossessive depth ('do not hide behind a single flight grid when you answer her').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total razor stillness—recognizing every piece of Season 1 and Season 2 just aligned into the hardest, cleanest test of his entire career.",
                    "whole_life_pressure": "Hannah Doyle's cursor blinking live on his phone; Nadia Osei watching Naomi tomorrow; Monday's solo Heathrow flight staring him straight in the eye.",
                    "sensory_perceptions": {
                        "sight": "Twenty-two fresh yellow rag pages laid cleanly atop Arthur Lindholm's Clause 14 binder; Hannah's blunt text glowing bright on his phone.",
                        "hearing": "December snow lashing Forty-Fourth Street glass over total table hush.",
                        "touch_and_kinesthetics": "Warm glass phone casing steady under his thumb; ordinary Grove Street brass key quiet in his pocket.",
                        "smell": "Hot coffee, old binder paper, wet winter sleet.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing unarmed in Ninth Avenue rain facing Hannah Doyle while she told him 2023 still cost her a year of her voice."],
                    "emotions": {
                        "surface_emotion": "taut_unflinching_readiness",
                        "hidden_underlying_emotion": "fierce_quiet_gratitude_seeing_every_person_at_this_table_stand_sovereign",
                    },
                    "needs": ["Decide his exact reply to Hannah Doyle launching Season 2 Act II (Chunk 08)"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Steady unshakeable resolve holding love and independent ambition inside the exact same open palm.",
                    "whole_life_pressure": "Evening half-hour call in two hours; her voice is warm and clear again.",
                    "sensory_perceptions": {
                        "sight": "Julian's thumb poised calm beside Hannah Doyle's blinking message; twenty-two yellow pages glowing warm beneath mezzanine lamps.",
                        "hearing": "Martha backing Naomi and Rafael cleanly without a tremor.",
                        "touch_and_kinesthetics": "Solid walnut edge cool beneath her fingertips.",
                        "smell": "Coffee and damp wool.",
                        "taste": "Warm honey.",
                    },
                    "triggered_memories": ["Placing her ordinary brass spare key into his empty palm on white spike tape twenty-four days ago."],
                    "emotions": {
                        "surface_emotion": "clear_unflinching_steadiness",
                        "hidden_underlying_emotion": "deep_tender_courage_knowing_two_oceans_are_about_to_test_everything_they_built",
                    },
                    "needs": ["Watch Julian answer Hannah honestly and step cleanly into tonight's evening curtain"],
                    "intentions": "Hold Julian's eyes across the walnut table as Season 2 Act I closes on his decision.",
                    "internal_monologue": "January in London with Hannah Doyle, March in Montreal for me, and Naomi holding our porch in the snow. Nobody at this table is playing small anymore. Answer her, Julian.",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative electricity watching a genuinely rare artistic partnership come alive across an ocean.",
                    "whole_life_pressure": "Needs to call her Royal Court board chair before 11 PM London time if Julian says yes.",
                    "sensory_perceptions": {
                        "sight": "Daniel's sharp yellow opening scene sitting directly atop Arthur Lindholm's Clause 14 binder.",
                        "hearing": "Snow tapping steadily against Broadway glass.",
                        "touch_and_kinesthetics": "Warm phone vibrating faintly with Hannah's follow-up ping.",
                        "smell": "Roasted coffee and wet cashmere.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Watching Alistair Finch smile smugly at her chairman two days ago assuming London was won."],
                    "emotions": {
                        "surface_emotion": "brisk_exhilarated_command",
                        "hidden_underlying_emotion": "deep_respect_for_simone_and_martha_refusing_to_shrink_julian_leap",
                    },
                    "needs": ["Get Julian's clear yes so she can lock Sloane Square's Monday empty-stage room"],
                    "intentions": "Wait silently for Julian's answer across the walnut table.",
                    "internal_monologue": "Hannah answered in five minutes, Simone told him to get on the plane, and Martha backed her standby in a blizzard. Alistair Finch has no idea what is about to hit Shaftesbury Avenue.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Broadway street-fighter energy burning bright now that she holds a real winter weapon in Naomi and Rafael.",
                    "whole_life_pressure": "January snowstorms still stand between her halved-royalty bridge and spring recoupment.",
                    "sensory_perceptions": {
                        "sight": "Clause 14's dense legal type buried beneath Daniel's bold yellow draft pages.",
                        "hearing": "Tessa's crisp British voice laying out a Sloane Square world premiere.",
                        "touch_and_kinesthetics": "Warm coffee mug steady in her grip.",
                        "smell": "Old binder paper and hot roast.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Naomi Delgado hold 475 snowbound patrons dead quiet forty minutes ago."],
                    "emotions": {
                        "surface_emotion": "fierce_unsentimental_resolve",
                        "hidden_underlying_emotion": "sharp_thrill_watching_arthur_lindholm_clause_14_turn_into_worthless_paper",
                    },
                    "needs": ["Hold St. Mark above 92% with Rafael, Naomi, and Claire while Julian takes Sloane Square"],
                    "intentions": "Back Julian's Monday Heathrow flight and greet Nadia Osei at tomorrow's open rehearsal with full swagger.",
                    "internal_monologue": "Enjoy your eighteen-month option on paper, Arthur. Naomi holds my snow floor, Daniel just wrote a brand-new play, and Hannah Doyle is waiting in London.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Razor alertness standing beside her Islington window after reading Daniel's Scene One in five breathless minutes.",
                    "whole_life_pressure": "10:15 PM London time; her heart is steady yet vividly awake holding Daniel's sharp printed PDF on her tablet.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking London streetlamps outside; her blunt sent text resting bright on her phone screen.",
                        "hearing": "A late cab humming wetly down Upper Street.",
                        "touch_and_kinesthetics": "Cool ceramic tea mug held steady in both hands.",
                        "smell": "London rain and black tea.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Walking off Julian's Donmar stage in October 2023—and reading his unvarnished date in his own handwriting four days ago."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_challenge",
                        "hidden_underlying_emotion": "startled_fierce_pull_toward_the_best_scene_one_she_has_read_in_five_years",
                    },
                    "needs": ["Test Julian Kaczmarek face-to-face on an empty Sloane Square stage Monday without press or producers before risking her voice with him again"],
                    "intentions": "Wait for Julian's reply—yes or no—and book Royal Court's empty downstairs stage for Monday afternoon.",
                    "internal_monologue": "Damn Daniel for writing a Scene One that sharp. If Julian gets on that plane Monday without Martha and without press, we find out once and for all whether the director who broke 2023 is truly gone.",
                    "offscreen_activity": "Waits beside her Islington window at 10:15 PM London time holding Daniel's Scene One PDF on her tablet as her 'My terms, Julian. Yes or no?' text blinks live on Julian's phone.",
                },
            ],
        },
        "screenplay_beat": {"script": script80},
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT I CLIFFHANGER: Clause 14 blocks The Glass Porch in London for 18 months, Daniel's Winter Quarters offers a clean Royal Court world premiere flank, and Hannah Doyle just texted demanding Julian fly alone to London Monday to read Scene One on an empty stage—colliding directly with St. Mark's January 92% winter floor and Simone's early-March Montreal shoot.",
            "prompt": "Open Chunk 08 (Beats 81-96) by answering Hannah Doyle's Monday empty-stage ultimatum while Nadia Osei arrives for Thursday's open rehearsal and St. Mark's January winter crucible collides with Sloane Square.",
        },
    }

    return [(p77, beat77), (p78, beat78), (p79, beat79), (p80, beat80)]


def build_chunk_07_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_07_part_a()
        + build_chunk_07_part_b()
        + build_chunk_07_part_c()
        + build_chunk_07_part_d()
    )


def append_curated_chunk_07_qa(qa_path: Path) -> int:
    """Append high-signal Season 1->2 distant-callback, conditional-trigger, and multi-hop QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "loc_rehearsal_stage",
            "evidence_beats": [1, 64, 66, 78],
            "question": "Trace how Beat 1's worn white spike tape evolves from Season 1's brass-lighter compulsion through Beat 64's spare house key into Season 2's standby audition (Beat 66) and storm matinee triumph (Beat 78).",
            "ground_truth": {
                "beat_01_and_64": "In Beat 1 Julian clicked a brass lighter on white spike tape to force candor from Simone; in Beat 64 Simone inverted that mark by placing her ordinary Grove Street house key in his empty palm.",
                "beat_66_and_78": "In Beat 66 Chicago veteran Naomi Delgado stood on that exact worn white spike tape, refused to imitate Simone's breath rhythm, and challenged Rafael's autopilot; Julian kept empty pockets in Row Four, leading directly to Naomi's sovereign storm-matinee Cue Forty-Two triumph in Beat 78.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "obj_brass_lighter",
            "evidence_beats": [4, 42, 59, 68, 70, 72],
            "question": "How do BOTH Beat 4's freight-elevator corridor AND Beat 42's Equity File 44-B archive receipt pay off across Season 2 Act I (Beats 68, 70, 72)?",
            "ground_truth": {
                "freight_elevator_beat_70": "Alistair Finch intercepted Julian beside Beat 4's exact steel freight-elevator shelf (where Julian left the brass lighter at 11:08 PM in Season 1) with a $300K commercial West End shortcut; Julian rejected secret hallway wagers and placed Finch's card openly before the whole company in Beat 71.",
                "file_44b_beats_68_72": "To defeat Finch's Ivy trustee whispers about 2023 London, Julian voluntarily requested Greg Okafor's certified Actors' Equity verification letter for Archive File 44-B (Beat 42) and attached it as Exhibit A alongside an unvarnished handwritten Donmar disclosure memorandum to ratify Royal Court's Open-Minutes Charter in Beat 72.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_daniel",
            "evidence_beats": [1, 64, 65, 70, 79, 80],
            "question": "Trace the multi-season evolution of Daniel's yellow manuscript pages from Beat 64's two opening sheets through Beat 80's Season 2 Act I cliffhanger.",
            "ground_truth": {
                "growth": "Two opening yellow pages left on Row Four Seat One in Beat 64 grew into eighteen pages of Winter Quarters by Beat 65 (despite Martha's winter nerves) and twenty-two complete Act One pages by Beat 80.",
                "commercial_and_legal_pivot": "Alistair Finch offered Daniel $300K sight-unseen for Winter Quarters in Beat 70 to kill Royal Court's slate; when Finch and Lindholm invoked Clause 14 of Season 1's seed binder to freeze UK rights to The Glass Porch for 18 months (Beats 79-80), Daniel's unencumbered Winter Quarters pages became Royal Court's clean Spring 2027 world-premiere flank.",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_standby_sovereignty_clause",
            "evidence_beats": [66, 67, 69, 73, 77, 78],
            "question": "Detail the exact terms, exceptions, hard invariants, and three live stress tests of trg_standby_sovereignty_clause across Beats 67-78.",
            "ground_truth": {
                "planted_beat_67": "Granted Equity standby Naomi Delgado full breath and subtext sovereignty with zero Row Ten micromanagement from Julian, bound strictly to Daniel's Guild text, Rafael's three-count threshold, and Martha's 92.0% winter floor (with recast authority if January drops below 92% or Julian micromanages).",
                "stress_tests": "Tested in Beat 69 when Martha urged Julian to chalk Simone's marks during a rough first put-in (Julian stayed seated while Rafael and Naomi invented a doorframe diagonal), in Beat 73 when Naomi confronted Martha over Playbill inserts, and in Beats 77-78 when a nor'easter and Simone's vocal fatigue thrust Naomi onstage three weeks early to a 475-seat standing ovation.",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_royal_court_open_minutes",
            "evidence_beats": [68, 72, 76, 79, 80],
            "question": "What exact rules govern trg_royal_court_open_minutes (planted Beat 72), how did Finch try to defeat it, and what cliffhanger did it trigger in Beat 80?",
            "ground_truth": {
                "charter_rules": "Requires open daily London rehearsal minutes accessible to all cast, bans private closed-door actor sessions (except actor-requested medical/welfare consults with Equity UK), attaches File 44-B and Julian's unvarnished 2023 Donmar memo, and sets a 240h commercial race against Finch and Lindholm.",
                "countermoves_and_cliffhanger": "After Tessa witnessed Naomi's blizzard debut (Beat 78) and Finch filed Clause 14 to freeze The Glass Porch (Beat 79), Tessa proposed premiering Daniel's Winter Quarters under the charter starring Hannah Doyle—prompting Hannah's Beat 80 text demanding Julian fly alone to London Monday to read Scene One on an empty stage.",
            },
        },
        {
            "category": "multi_hop_financial_audit",
            "target_entity": "npc_lindholm",
            "evidence_beats": [58, 63, 65, 72, 75, 76, 79, 80],
            "question": "How did Arthur Lindholm continue applying realistic, permanent institutional pressure from Zurich throughout Season 2 Act I without ever setting foot inside St. Mark?",
            "ground_truth": {
                "audit_leak": "Still bound to Season 1's Paragraph 7 domestic escrow, Lindholm received St. Mark's 92.3% Week Four gross automatically at 9:01 AM Monday and forwarded it straight to Alistair Finch and Nadia Osei (Beats 75-76).",
                "clause_14_blockade": "Simultaneously, Lindholm transmitted Clause 14 of his original Season 1 seed-development binder (an 18-month UK right-of-first-refusal tail on The Glass Porch) to Finch's solicitors, legally blocking Royal Court from transferring The Glass Porch for Spring 2027 (Beats 79-80).",
            },
        },
        {
            "category": "adult_intimacy_and_aftermath_continuity",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [64, 71, 73, 74, 75, 80],
            "question": "How did transatlantic career pressure collide with trg_offstage_parity_vow across Beats 71-80, including Grove Street's Beat 74-75 intimacy and dawn aftermath?",
            "ground_truth": {
                "collision": "Simone's Montreal camera tests moved up 10 days into early March (Beat 71) while Tessa summoned Julian to London Dec 21 across their holiday week (Beat 73).",
                "grove_street_test_and_aftermath": "On Monday dark day (Beat 74), Julian unlocked Grove Street with Beat 64's spare key and reflexively began grid-mapping flights; Simone invoked trg_offstage_parity_vow, Julian dropped every defense to admit his fear of distance, leading to unmasked consensual closeness and a dawn aftermath (Beat 75) where Julian honored her Montreal script page first before tackling Nadia's 7:15 AM fact-check—culminating in Simone backing his solo Monday flight to face Hannah Doyle in Beat 80.",
            },
        },
        {
            "category": "fog_of_war_and_eyewitness_payoff",
            "target_entity": "npc_tessa",
            "evidence_beats": [68, 72, 75, 77, 78, 79],
            "question": "Explain the Fog-of-War dramatic irony surrounding Tessa Byrne's unannounced flight from London across Beats 75-79.",
            "ground_truth": {
                "offscreen_setup": "After Alistair Finch waved St. Mark's winter dip before her board chair, Tessa quietly flew from Heathrow Tuesday evening (Beat 75) and bought Row Ten Seat Four at St. Mark's snowy box office before Wednesday's emergency matinee (Beat 77), unknown to Julian, Martha, Naomi, or Simone.",
                "payoff": "Sitting incognito in Row Ten, Tessa witnessed Naomi Delgado's uncoerced blizzard debut conquer Cue Forty-Two (Beat 78), permanently burying Finch's Svengali smear right before she walked onto the apron with Finch's Clause 14 notice (Beat 79).",
            },
        },
        {
            "category": "multi_hop_character_arc",
            "target_entity": "npc_naomi",
            "evidence_beats": [65, 66, 67, 69, 73, 77, 78, 79],
            "question": "Trace newcomer Naomi Delgado's full 16-beat Season 2 Act I arc from refusing comp tickets before callbacks (Beat 65) to winning Tessa Byrne's eyewitness endorsement (Beat 79).",
            "ground_truth": {
                "audition_and_clause": "Refused balcony comps so she wouldn't imitate Simone (Beat 65), snapped Rafael's autopilot on white spike tape (Beat 66), and accepted St. Mark's standby chair under trg_standby_sovereignty_clause demanding full lobby billing (Beat 67).",
                "friction_and_triumph": "Forged an original frostier doorframe diagonal with Rafael after confronting Martha's Row Six whisper (Beat 69), fought off Martha's Playbill-insert backslide (Beat 73), stepped onstage three weeks early during a 90.9% nor'easter matinee (Beat 77), and led 475 patrons to a standing ovation in front of Tessa Byrne (Beats 78-79).",
            },
        },
        {
            "category": "multi_hop_character_arc",
            "target_entity": "npc_hannah",
            "evidence_beats": [54, 57, 68, 72, 80],
            "question": "How does Hannah Doyle maintain unsentimental accountability for 2023 London from Season 1 through her Beat 80 Season 2 Act I cliffhanger ultimatum?",
            "ground_truth": {
                "zero_cheap_absolution": "Across Beat 68 and Beat 72, Hannah stated bluntly they are not friends, required Julian to write down the exact October 2023 walkout date with zero lawyer varnish plus Equity File 44-B Exhibit A, and signed Royal Court's charter strictly as independent observer.",
                "beat_80_ultimatum": "When Clause 14 blocked The Glass Porch and Tessa sent her Scene One of Winter Quarters, Hannah texted Julian within five minutes refusing Martha and press and demanding he fly alone Monday to read Scene One aloud on an empty Sloane Square stage strictly on her terms.",
            },
        },
        {
            "category": "multi_hop_press_and_institutions",
            "target_entity": "npc_nadia",
            "evidence_beats": [35, 43, 57, 71, 75, 76],
            "question": "Compare Julian's response to Nadia Osei's 7:15 AM Tuesday fact-check in Season 2 (Beats 75-76) against his Season 1 relapse (Beat 35).",
            "ground_truth": {
                "season_1_relapse": "In Season 1 (Beat 35), Julian panicked under Nadia's scrutiny and recycled Simone's private Grove Street confession with a knuckle-tap cue.",
                "season_2_daylight": "In Season 2 (Beats 75-76), Julian invited Nadia straight into St. Mark's mezzanine at 12:30 PM with zero spin, documented Lindholm's 9:01 AM Monday Paragraph 7 Zurich audit leak, let Daniel place Finch's $300K freight-elevator offer on live tape, and opened Naomi Delgado's rehearsal to Nadia with zero embargo.",
            },
        },
        {
            "category": "season_2_act_1_cliffhanger",
            "target_entity": "pc_julian",
            "evidence_beats": [73, 78, 79, 80],
            "question": "What exact four-trigger collision closes Season 2 Act I at Beat 80, setting up Chunk 08 (Beats 81-96)?",
            "ground_truth": {
                "four_active_triggers": [
                    "trg_offstage_parity_vow",
                    "trg_london_open_door_compact",
                    "trg_standby_sovereignty_clause",
                    "trg_royal_court_open_minutes",
                ],
                "cliffhanger": "Clause 14 legally blocks The Glass Porch from Royal Court for 18 months; pivoting to a Spring 2027 world premiere of Daniel's Winter Quarters requires Julian to fly alone to London Monday to meet Hannah Doyle's empty-stage ultimatum while Martha, Rafael, and Naomi defend St. Mark's January 92% winter floor and Simone prepares for her accelerated early-March Montreal shoot.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_08_handoff_brief(handoff_path: Path) -> None:
    """Append Season 2 Act II Handoff Brief (Chunk 08: Beats 81-96) summarizing settled Act I state and live cliffhanger."""
    extra = """
---

## 3. Season 2 Act II Launchpad Brief (Chunk 08: Beats 81-96)

### Season 2 Act I Settled Ledger (Beats 65-80 — Closed & Irreversible)
1. **Broadway Winter Floor & Standby Triumph:** St. Mark survived freezing December dips (93.4% Week Three -> 92.3% Week Four -> 90.9% Wednesday nor'easter start) without imposing non-competes or hiding behind Playbill inserts. Chicago stage veteran **Naomi Delgado (31)** signed under **`trg_standby_sovereignty_clause`**, forged an original frostier diagonal doorframe block opposite **Rafael**, stepped onstage three weeks early during Wednesday's blizzard when **Simone** caught acute winter vocal fatigue, and conquered Cue Forty-Two before 475 snowstorm patrons with zero refunds and a roaring standing ovation.
2. **London Charter & Clause 14 Counterstrike:** Actors' Equity Deputy **Greg Okafor** delivered certified verification of **File 44-B** (permanent vaulting of Julian's retired brass lighter), enabling **Julian, Daniel, Tessa Byrne (46), and Hannah Doyle** to ratify **`trg_royal_court_open_minutes`** alongside Julian's unvarnished handwritten 2023 Donmar disclosure memorandum. Unbeknownst to St. Mark, **Tessa Byrne** flew to New York incognito and watched Naomi's blizzard debut from Row Ten Seat Four—permanently killing **Alistair Finch's (54)** Svengali smear. However, **Arthur Lindholm** (from Zurich) both leaked Monday's 9:01 AM Paragraph 7 gross sheet (92.3%) to Finch/Nadia Osei AND armed Finch's solicitors with **Clause 14** of Season 1's seed-development binder—an 18-month UK right-of-first-refusal tail blocking *The Glass Porch* from Spring 2027 Royal Court!
3. **Press Pivot & Nadia Osei:** Rather than ducking **Nadia Osei**, Julian, Martha, and Daniel met her in daylight, exposed Lindholm's 9:01 AM Zurich audit leak, placed Finch's rejected **$300,000 freight-elevator offer** (for *Winter Quarters* and locking Simone for 12 weeks) directly on Times tape, and opened Thursday's 1:30 PM Naomi Delgado rehearsal to Nadia with zero embargo.
4. **The Season 2 Act I Cliffhanger (Beat 80):** To outflank Clause 14 cleanly, **Daniel** laid his **22 fresh yellow Act One pages of *Winter Quarters*** (zero Lindholm ink!) onto the walnut table. **Tessa Byrne** proposed a Spring 2027 **Royal Court world premiere of *Winter Quarters*** under `trg_royal_court_open_minutes`—IF **Hannah Doyle** stars in Daniel's fierce lead role AND **Julian** flies to London in January. Five minutes after reading Scene One, **Hannah Doyle** texted Julian directly from London: *"Fly out Monday without Martha, without press, and read Scene One aloud with me on an empty stage. My terms, Julian. Yes or no?"*

### Active Triggers Entering Chunk 08 (Exactly 4 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Tested across Grove Street's Beat 74-75 unmasked intimacy and dawn aftermath; now stretched across January London rehearsals and Simone's accelerated early-March Montreal film departure.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Pivoting from *The Glass Porch* transfer to premiering *Winter Quarters* at Royal Court while Martha, Rafael, Claire, and Naomi guard St. Mark's >=92% January winter floor.
3. **`trg_standby_sovereignty_clause` (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha):** Proven in Wednesday's blizzard debut; now faces Thursday's zero-embargo New York Times rehearsal with Nadia Osei and January's full winter run.
4. **`trg_royal_court_open_minutes` (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm):** Faces its ultimate live crucible Monday on Royal Court's empty downstairs stage with Hannah Doyle alone—followed by Monday's Sloane Square board vote against Alistair Finch and *The Harbour Lease*.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_06_checkpoint()
    beats = build_chunk_07_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 7, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 7 Season 2 Act I (Beats 65-80) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=65):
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

    assert engine.beat_count == 80, f"Expected 80 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Two weeks after Opening Week, December sleet squeezes St. Mark toward Martha's 92.0% bridge floor "
        "(93.4% to 92.3%) while Arthur Lindholm's West End partner Alistair Finch books the Duke of York's "
        "for The Harbour Lease. At Tuesday Equity callbacks on Beat 1's worn white spike tape, Chicago veteran "
        "Naomi Delgado refuses to imitate Simone, jolts Rafael awake, and signs trg_standby_sovereignty_clause "
        "before forging a frostier diagonal doorframe block. Julian rejects Finch's $300K freight-elevator "
        "bribe openly, attaches Equity File 44-B and an unvarnished 2023 Donmar memo to ratify Royal Court's "
        "trg_royal_court_open_minutes with Tessa Byrne and Hannah Doyle, honors Simone's Grove Street parity "
        "despite early-March Montreal acceleration, and exposes Lindholm's 9:01 AM Zurich audit leak to Nadia "
        "Osei. During a 90.9% nor'easter matinee, Naomi debuts early to a 475-seat ovation before an incognito "
        "Tessa Byrne; when Finch's Clause 14 filing blocks The Glass Porch in London, Daniel's Winter Quarters "
        "pages trigger Hannah Doyle's solo Monday empty-stage ultimatum."
    )
    engine.arc_summaries.append({
        "chunk_index": 7,
        "beat_range": "65-80",
        "time_span": "2026-12-06T19:40:00Z -> 2026-12-16T17:15:00Z (9d 21h 35m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_07_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=8,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_08_handoff.md",
    )
    append_chunk_08_handoff_brief(handoff_path)

    chunk7_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_07_beats": len(beats),
        "chunk_07_errors": total_errors,
        "chunk_07_warnings": total_warnings,
        "chunk_07_visible_words": chunk7_words,
        "chunk_07_avg_dialogue_ratio": round(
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
        "chunk_07_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 07 (SEASON 2 ACT I) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
