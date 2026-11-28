#!/usr/bin/env python3
"""Build & Validate Chunk 6 — Season 1 Finale (Beats 53-64) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 5 checkpoint (beat_count == 52)
- Auto-rebuilds via build_chunk_05.py if beat_count != 52 for 100% reproducibility
- Validates every beat (Beats 53-64) via validate_beat() asserting 0 errors, 0 warnings,
  350-500 clean visible words, true dialogue ratio >= 0.80, and 0 em-dashes
- Applies 12 sequential Season 1 Finale beats across:
  Sunday Nov 1 twilight -> Monday Nov 2 midnight digital publication of Pacific Monthly's
  'The Loneliness Invoice' & Manhattan desk decision -> mid-Nov Nevada Gaming Enforcement
  docket NGC-26-4092 & Tarek's Carbone reckoning -> late-Nov $45k retreat refusal ->
  December Bay Area/Noe Valley/Scottsdale solvency & understated HBO Season 1 closing curtain
- Cleanly retires all completed Season 1 triggers via inline state_change markers while
  planting 2 crisp active Season 2 hooks (trg_s2_ai_voice_clone_funnel, trg_s2_bicoastal_firewall_pact)
- Appends a ~130-word Season 1 Finale chronicle summary to engine.arc_summaries
- Saves updated world_state.json & beats.jsonl (64 cumulative beats)
- Regenerates FULL_SCREENPLAY.fountain (all 64 beats), benchmark_qa.jsonl (145+ full-season
  multi-hop causal/trigger/state-change QA items), and chunk_07_handoff.md (Season 2 Launchpad)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "03_vegas_seduction_subculture"

for p in (str(REPO_ROOT), str(OUT_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay scripts."""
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


def true_dialogue_ratio(clean_script: str) -> float:
    """Measure strict dialogue ratio where blank lines terminate dialogue blocks."""
    dial_words = 0
    action_words = 0
    in_dial = False
    for raw in (clean_script or "").splitlines():
        ln = raw.strip()
        if not ln:
            in_dial = False
            continue
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,32}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
            in_dial = True
            continue
        if in_dial and ln.startswith("(") and ln.endswith(")"):
            action_words += len(ln.split())
            continue
        if in_dial:
            dial_words += len(ln.split())
        else:
            action_words += len(ln.split())
    total = dial_words + action_words
    return round(dial_words / total, 3) if total else 0.0


def build_chunk_06_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_input, beat_json) turns for Chunk 6 (Beats 53-64)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 53: Opening Situation — Three Thousand Miles on the Patio
    # =========================================================================
    p53 = (
        "Thirty-seven minutes later at Sunday 6:25 PM, we sit on a cool stone bench outside Old Town Civic Plaza beneath warm desert string lights while the evening wind lifts dry mesquite leaves across the brick courtyard. "
        "Hannah sets her switched-off recorder on the stone between us and watches me with guarded, sharp scrutiny, waiting to see whether I will play the noble martyr who pushes her onto a New York plane before she even finishes thinking. "
        "I keep my shoulders square, meet her eyes without a single ounce of false lightness, and give her both halves of the truth at once: "
        "\"I am not going to sit on this bench and give you a polished movie speech about letting you fly free, Hannah, and I am not going to pretend three thousand miles between Phoenix and West Twenty-Third Street sounds easy. "
        "You walked through six-month probation, a Maricopa subpoena, and Bradford Keene without trading an inch of your work. Claire offered you the lead investigative desk because nobody else in that building earned it. "
        "Tell me honestly what scares you more right now: walking into Manhattan in January, or watching what happens between us once midnight drops and the adrenaline wears off?\""
    )
    s53 = "\n".join([
        "EXT. OLD TOWN SCOTTSDALE COURTYARD - EVENING",
        "",
        "Amber string lights sway above desert brick. HANNAH sits beside Roman on a stone bench, her switched-off recorder flat between them.",
        "",
        "ROMAN",
        f"I am not going to sit on this bench and give you a polished movie speech about letting you fly free, Hannah, and I am not going to pretend three thousand miles between Phoenix and West Twenty-Third Street sounds easy. You walked through six-month probation, a Maricopa subpoena, and Bradford Keene without trading an inch of your work. Claire offered you the lead investigative desk because nobody else in that building earned it. Tell me honestly what scares you more right now: walking into Manhattan in January, or watching what happens between us once midnight drops and the adrenaline wears off? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_courtyard_bench', 'emotional': 'razor_daylight_command -> stark_unguarded_candor'}, 'Roman refuses noble martyr theater and names both pride and geographic cost honestly')}",
        "",
        "Hannah laughs dryly, studying him sideways.",
        "",
        "HANNAH",
        f"Thank you for skipping the selfless saint act, Halek. If you had smiled bravely and told me to chase my dreams while secretly counting yourself out, I would have thrown this recorder into the fountain. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'scottsdale_courtyard_bench', 'emotional': 'stunned_electric_crossroads -> taut_defensive_candor'}, 'Hannah tests Roman honesty rather than accepting easy romantic platitudes')}",
        "",
        "She thumbs the worn corner of her notebook.",
        "",
        "HANNAH",
        "You want the ugly, unedited truth? I spent five years pitching national desks from a cramped studio in Noe Valley, eating rejection emails from editors who thought a poker beat meant fluff. Claire just offered me a hundred and forty-five thousand dollars, full subpoena backing, and my own investigative docket starting January second. Turning that down would be insane.",
        "",
        "She turns squarely toward him, eyes sharp.",
        "",
        "HANNAH",
        f"Here is the part that actually annoys me, Roman. For nine days we have been running on pure crisis fuel. Courtrooms, casino back offices, subpoenas, hotel rooms with the phones face-down. At midnight two million people read your worst sixteen seconds from Rio, and by Tuesday your nine Scottsdale guys might drop to four while you pay rent out of a coffee shop. Meanwhile I am supposed to box up San Francisco and move to Brooklyn. Tell me why I shouldn't suspect we only work when somebody is shooting at us. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'taut_defensive_candor -> sharp_unsentimental_scrutiny', 'social_relational': 'challenges_whether_connection_survives_ordinary_peacetime_and_distance'}, 'Hannah forces real adult friction questioning whether their bond survives peacetime and Manhattan distance')}",
        "",
        "Across the plaza, a guard locks the glass lobby doors. Hannah taps her watch.",
        "",
        "HANNAH",
        f"Five hours and thirty-five minutes until midnight digital drop, Roman, and seventeen hours until I owe Claire Bennett an answer. Let's go buy two cheap burritos, sit in that ugly motel room, and watch your Rio quote hit the internet together before either of us promises a single thing about January. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 25, {'activation_status': 'active -> firing', 'intensity_level': 'manhattan_offer_deadline_collides_with_midnight_publication_truth_test'}, 'Hannah links her Monday noon Manhattan decision directly to facing midnight publication honestly together', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
    ])
    b53 = {
        "turn_metadata": {
            "beat_id": 53,
            "scene_title": "Three Thousand Miles on the Patio",
            "location_id": "loc_scottsdale_courtyard",
            "in_world_timestamp": "2026-11-01T18:25:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 6:25 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "37 minutes",
            "calendar_check": "Advances +37m monotonically from Sunday 2026-11-01T17:48:00Z to 2026-11-01T18:25:00Z outside Old Town Civic Plaza.",
            "why_cut_here": "Cuts on Hannah refusing premature promises and challenging whether their connection survives peacetime, distance, and midnight's public fallout.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants raw honesty about Manhattan and their future; Hannah wants proof that neither of them is mistaking crisis adrenaline for sustainable adult life.",
                    "what_if_they_fail": "They either slide into dishonest romantic denial or break prematurely before seeing who they are in ordinary daylight.",
                    "why_now": "Five hours and thirty-five minutes remain until midnight digital publication and seventeen hours until Claire's Monday noon Manhattan deadline.",
                },
                "value_charge_flip": "post-victory euphoria: warm -> stripped down to blunt geographic and peacetime friction",
                "active_opposition_and_clock": "5h 35m to midnight digital drop of 'The Loneliness Invoice'; 17h 35m to Claire's Monday noon Manhattan deadline.",
                "someone_behaves_badly": "Hannah sharply interrogates their own relationship right after winning Suite 410, bluntly asking why she shouldn't assume they only work when someone is shooting at them.",
            },
            "core_problem": "IS: Winning in Suite 410 removed their external enemies, leaving three thousand miles of career divergence and midnight's public Rio fallout exposed on the stone bench. SHOULD: Two clear-eyed adults must test whether their bond holds in ordinary daylight without shrinking either person's craft.",
            "pressure_and_dilemma": "Face midnight's publication fallout side by side with zero false promises about January, OR hide behind polished noble speeches that neither adult respects.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Hannah flags that midnight publication of Roman's Rio quote could still slash his nine Scottsdale students in half, testing whether his daylight shift holds when applause vanishes.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Locked into midnight's live release; awaits final publication verification at 12:00 AM.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Probation lifts Monday morning, converting the firewall into Claire's live noon deadline on permanent Manhattan relocation.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Claire offered $145,000 and permanent Manhattan lead investigative desk starting January 2", "Roman refuses to play noble martyr or pretend 3,000 miles is painless", "Digital publication drops in 5h 35m"],
                    "falsely_believes": ["Roman might secretly resent how easily her career leaps forward on the exact night his old Rio quote goes viral"],
                    "hides": ["Fierce hope that they can actually build a real rhythm between Phoenix and New York without breaking"],
                    "must_not_know": ["How Dennis, Maya, and Paul will actually respond to Section Three at midnight"],
                    "nested_tom": ["Hannah believes Roman thinks she is testing his composure, when she is actually testing her own fear of losing real closeness."],
                },
                "npc_claire": {
                    "knows": ["Print lock is set for 6:00 AM and digital release goes live at midnight", "Hannah owes her an answer by Monday noon"],
                    "falsely_believes": ["Hannah is spending Sunday night quietly reviewing New York real estate listings in her Old Town hotel"],
                    "hides": ["Quiet satisfaction that Pacific Monthly crushed an Arizona defamation bluff without trimming a single word"],
                    "must_not_know": ["That Hannah is eating takeout with Roman in a $79 Camelback motel waiting for midnight"],
                    "nested_tom": ["Claire believes Hannah knows Manhattan is a once-in-a-decade seat."],
                },
            },
            "cause_and_effect": "Beat 52 Claire's Manhattan offer -> Because Roman refuses a noble movie speech and asks Hannah what actually scares her, Hannah names the real $145k Manhattan stake and challenges whether they work outside crisis adrenaline -> They head back to face midnight publication stripped of illusion.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Declare she is turning down New York to stay with Roman or weep melodramatically about distance.",
                    "original_chosen_reaction": "Name the exact $145,000 salary and five years of Noe Valley rejection emails, then grill Roman sharply on whether their chemistry is just crisis adrenaline before insisting they wait for midnight together.",
                    "new_light_reframe": "Honors real adult ambition and investigative skepticism instead of cheap rom-com erasure.",
                    "voice_fingerprint_check": "Blunt newsroom realism ('selfless saint act', 'full subpoena backing', 'pure crisis fuel').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old instinct to smooth over awkward silence with charm flickers briefly and dies; sitting inside her blunt challenge feels cleaner than any easy reassurance.",
                    "whole_life_pressure": "Five and a half hours until two million readers see his March 16 Rio voice memo in bold type; $4,610 total working cash after Ray's workshop settlement.",
                    "sensory_perceptions": {
                        "sight": "Amber string lights reflected in the dark glass of Civic Plaza; Hannah's steady dark eyes watching him over her worn notebook.",
                        "hearing": "Dry mesquite leaves scraping across courtyard brick and a deadbolt clicking inside the plaza lobby.",
                        "touch_and_kinesthetics": "Cool rough stone bench beneath his palms.",
                        "smell": "Cool desert dusk and faint mesquite smoke from a nearby taco grill.",
                        "taste": "Dry desert air.",
                    },
                    "triggered_memories": ["Nine nights ago leaning over a brass Strip rail treating honesty like a dinner wager instead of a life."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_candor",
                        "hidden_underlying_emotion": "quiet_respect_and_sharp_ache_hearing_how_much_manhattan_means_to_her",
                    },
                    "needs": ["Face midnight's digital drop honestly beside Hannah without ever pressuring her Monday noon decision"],
                    "intentions": "Awaiting player move at midnight digital publication.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Self-protective reporter reflex demands stress-testing their peacetime viability before allowing herself to imagine January with him.",
                    "whole_life_pressure": "Noe Valley lease ends December 31 anyway; needs to reply to Claire by Monday noon and book her morning flight back to SFO.",
                    "sensory_perceptions": {
                        "sight": "Roman's empty hands resting open on his knees, no silver ring catching the string lights.",
                        "hearing": "Distant Old Town traffic and the soft snap of her wristwatch clasp.",
                        "touch_and_kinesthetics": "Cool evening wind lifting the edge of her jacket.",
                        "smell": "Grilled tortillas and desert sage.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Reading three straight polite rejection notes from New York editors in her cold Noe Valley kitchen two winters ago."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_scrutiny",
                        "hidden_underlying_emotion": "tender_fear_of_choosing_between_the_desk_she_earned_and_the_only_man_she_trusts",
                    },
                    "needs": ["See how Roman absorbs midnight's public blow without hiding or spinning"],
                    "intentions": "Grab cheap dinner and watch the December feature go live beside him at midnight.",
                    "internal_monologue": "Five years I bled for that West Twenty-Third Street desk, and I am not shrinking it for anyone. Still, watch how he didn't blink when I threw peacetime in his face. Let's see what happens at twelve-oh-one.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Amused anticipation waiting for Pacific Monthly's midnight link while refusing to obsess over it.",
                    "whole_life_pressure": "Firmware sprint review at 9:00 AM Monday; Maya left her favorite vinyl turntable mat on his coffee table.",
                    "sensory_perceptions": {
                        "sight": "Warm yellow kitchen bulb over a soldered amplifier board.",
                        "hearing": "Soft jazz record spinning in his San Jose living room.",
                        "touch_and_kinesthetics": "Warm mug of chamomile tea.",
                        "smell": "Rosin solder and cedar.",
                        "taste": "Honey tea.",
                    },
                    "triggered_memories": ["Standing on the Mirage balcony ten days ago wondering if he just flushed two months of San Jose rent down a casino drain."],
                    "emotions": {
                        "surface_emotion": "relaxed_steady_amusement",
                        "hidden_underlying_emotion": "quiet_gratitude_for_hannah_and_roman_keeping_their_word",
                    },
                    "needs": ["Get a solid night's sleep and read the feature cleanly over Monday coffee"],
                    "intentions": "Set his phone on Do Not Disturb until 7:00 AM.",
                    "internal_monologue": "Maya laughed when I told her a Vegas promoter tried to subpoena my name out of a magazine vault. Whoever reads that article at midnight won't know me from Adam, and I finally like the guy waking up in my apartment.",
                    "offscreen_activity": "Switches off his soldering iron, checks Pacific Monthly's homepage countdown once, and goes to sleep calmly.",
                },
            ],
        },
        "screenplay_beat": {"script": s53},
        "player_handoff": {
            "active_dilemma": "Hannah refused easy romantic speeches, named her $145,000 Manhattan lead desk openly, and challenged whether your bond survives ordinary peacetime once midnight drops.",
            "prompt": "Time-skip to Monday 12:04 AM inside the Phoenix motel room as 'The Loneliness Invoice' goes live online to two million readers with your verbatim March 16 Rio quote in bold pull-quote type. How do you meet the first wave of midnight fallout?",
        },
    }
    beats.append((p53, b53))

    # =========================================================================
    # BEAT 54: Inciting Incident (Finale) — The Loneliness Invoice Goes Live
    # (Expires trg_consent_alias_protocol cleanly upon live publication!)
    # =========================================================================
    p54 = (
        "Time-skip five hours and thirty-nine minutes to Monday 12:04 AM inside the quiet Camelback motel room. "
        "Hannah refreshes Pacific Monthly's homepage on her laptop at the laminate desk and turns the screen squarely toward me: 'The Loneliness Invoice' is live across the front banner with her clean solo investigative byline, Dennis completely shielded as 'Dennis, a twenty-seven-year-old Bay Area engineer,' zero mention of Valeria or Mirage, and my verbatim March sixteenth Rio voice memo set in large bold pull-quote type at the top of Section Three. "
        "Within three minutes my phone vibrates four times on the bedside table: two furious texts from old Vegas promoters, a mocked screenshot from a coaching forum, and a short message from Paul, the aerospace technician from yesterday's Scottsdale circle, asking bluntly whether the guy on that Rio tape is really gone when nobody is grading him. "
        "I read Paul's message aloud without flinching, type a plain two-line reply promising zero excuses and offering his January deposit back anytime he doubts me, and look up at Hannah: "
        "\"Dennis is completely invisible, Valeria's floor is nowhere in four thousand words, and Section Four hits Dante and Delgado right between the eyes. "
        "Look at Section Three's pull-quote, though: 'Four grand from a lonely coder buys my bottle service in Leblon.' It looks uglier in twelve-point serif than it ever sounded on tape. "
        "Paul just asked me straight whether that guy is actually dead when the lights are off. I told him he gets a full refund any morning he thinks otherwise. Read me the first reader mail hitting your inbox, Hannah, do not spare me a word.\""
    )
    s54 = "\n".join([
        "INT. PHOENIX MOTEL ROOM - NIGHT",
        "",
        "Laptop light glows across the desk: THE LONELINESS INVOICE, BY HANNAH COLE. Roman sets his buzzing phone flat beside the screen.",
        "",
        "ROMAN",
        f"Dennis is completely invisible, Valeria's floor is nowhere in four thousand words, and Section Four hits Dante and Delgado right between the eyes. Look at Section Three's pull-quote, though: 'Four grand from a lonely coder buys my bottle service in Leblon.' It looks uglier in twelve-point serif than it ever sounded on tape. Paul just asked me straight whether that guy is actually dead when the lights are off. I told him he gets a full refund any morning he thinks otherwise. Read me the first reader mail hitting your inbox, Hannah, do not spare me a word. {sc('W', 'object', 'obj_published_feature', 100, {'spatial_location': 'pacific_monthly_front_page_live', 'functional_or_digital_state': 'published_midnight_nov_2_solo_byline_dennis_valeria_shielded_rio_quote_verbatim'}, 'Pacific Monthly publishes The Loneliness Invoice live at midnight with full source protection and unfiltered Rio pull-quote')}",
        "",
        "Hannah scrolls slowly through her inbox.",
        "",
        "HANNAH",
        f"First things first: check line ninety-two of Section Two. 'Dennis, a twenty-seven-year-old Bay Area engineer.' Zero company, zero last name, zero casino floor, zero VIP host anywhere in four thousand two hundred words. We kept every single promise we made inside that diner booth nine nights ago. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 100, {'activation_status': 'active -> expired', 'intensity_level': 'fulfilled_permanently_in_live_published_feature_dennis_and_valeria_100_percent_shielded'}, 'The First-Name Glass Wall fulfills its exact mandate in live publication and expires cleanly', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "She clicks open three midnight reader replies.",
        "",
        "HANNAH",
        "Now the bruising part. Two Strip club promoters already called me a hack on X, a Miami thread is calling you a washed-up snitch who blew up his own industry, and three readers emailed my desk saying no man who recorded that Rio line deserves another dime teaching communication. Not one of them is lying about who you were in twenty twenty-four, Roman, and neither of us gets to pretend that sting isn't real.",
        "",
        "Roman's phone chimes once. Hannah reads Paul's preview aloud.",
        "",
        "HANNAH",
        f"Now listen to Paul's reply right there on your screen. 'Keep my January seat. Nobody who still wants to sell me a trick offers my money back at twelve-oh-six a.m. See you next month.' {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'sharp_unsentimental_scrutiny -> moved_quiet_recognition', 'cognitive_beliefs': 'witnesses_roman_absorb_public_shame_without_spinning_or_blaming'}, 'Hannah sees Roman answer midnight public exposure with calm zero-excuse accountability')}",
        "",
        "She closes the laptop lid, leaving only the warm amber nightstand lamp.",
        "",
        "HANNAH",
        "You did not delete a text, you did not blame Tarek, and you did not ask me to soften one syllable of Section Three. Come over here and put that phone face-down, Halek. Tomorrow morning's storms can wait until sunrise.",
    ])
    b54 = {
        "turn_metadata": {
            "beat_id": 54,
            "scene_title": "The Loneliness Invoice Goes Live",
            "location_id": "loc_phoenix_motel_room",
            "in_world_timestamp": "2026-11-02T00:04:00Z",
            "in_world_day_label": "Monday, Nov 2, 2026 | 12:04 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 39 minutes",
            "calendar_check": "Advances +5h39m monotonically from Sunday 2026-11-01T18:25:00Z to Monday 2026-11-02T00:04:00Z inside the Phoenix motel room.",
            "why_cut_here": "Cuts as 'The Loneliness Invoice' drops live with Dennis and Valeria 100% shielded, retiring trg_consent_alias_protocol permanently while Paul's midnight reply proves unvarnished honesty earns real trust even amid real public hostility.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unsparing truth about the first midnight public backlash; Hannah wants to verify Dennis and Valeria's shield and see whether Roman holds steady under real print fire.",
                    "what_if_they_fail": "If Roman spirals into defensive self-justification or spins Paul, the entire nine-day transformation collapses at 12:04 AM.",
                    "why_now": "Midnight digital release just put Roman's worst 2024 quote in front of two million readers.",
                },
                "value_charge_flip": "dread of public exposure: looming -> live real hostility balanced by earned zero-spin trust",
                "active_opposition_and_clock": "Live viral backlash across Vegas/Miami coaching forums; 11h 56m until Claire's Monday noon Manhattan deadline.",
                "someone_behaves_badly": "None this beat (backlash arrives externally via Strip promoters and harsh reader emails).",
            },
            "core_problem": "IS: Living in daylight means absorbing real public disgust over who Roman was in 2024 without controlling the narrative. SHOULD: Accountability holds only when you absorb the blow without trying to manage the audience.",
            "pressure_and_dilemma": "Face harsh reader condemnation and Strip mockery straight-on while letting students walk freely, OR spin excuses to protect his fragile bank balance.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Old Strip promoters mock Roman as a 'washed-up snitch,' yet Paul keeps his January seat precisely because Roman refused to sell a spin.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Retires cleanly as live publication proves Dennis stays first-name-only and Valeria's casino never appears in print.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah's solo investigative byline goes live cleanly; Claire's Monday noon Manhattan deadline sits twelve hours away.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["'The Loneliness Invoice' is live under her clean solo byline", "Dennis and Valeria are 100% shielded in print", "Roman offered Paul an instant refund at 12:06 AM and Paul kept his seat"],
                    "falsely_believes": ["Most of Roman's other Scottsdale signups will react as generously as Paul did"],
                    "hides": ["Deep, quiet ache seeing Roman absorb public judgment with zero armor"],
                    "must_not_know": ["That two Scottsdale attendees and a $3,500 corporate inquiry will cancel by 8:00 AM"],
                    "nested_tom": ["Hannah believes Roman knows she finally trusts the peacetime man, not just the crisis strategist."],
                },
                "npc_dante": {
                    "knows": ["Section Four just named Apex Hospitality Scottsdale LLC alongside Nevada Gaming Enforcement docket NGC-26-4092 to two million readers"],
                    "falsely_believes": ["His Scottsdale club partners won't see the article until morning"],
                    "hides": ["Frantic voicemails flooding his phone from angry investors at 12:10 AM"],
                    "must_not_know": ["Where Roman and Hannah are staying in Phoenix"],
                    "nested_tom": ["Dante believes Delgado is already talking to a Miami attorney to distance Biscayne Apex completely."],
                },
            },
            "cause_and_effect": "Beat 53 courtyard reckoning -> Because Roman faces midnight's bold Rio pull-quote without spinning or hiding, trg_consent_alias_protocol completes permanently and Hannah shuts her laptop choosing the unguarded night before Monday's crossroads -> Opens the earned quiet threshold of Beat 55.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Reassure Roman that the harsh reader emails are unfair and nobody really cares about Rio.",
                    "original_chosen_reaction": "Read the harshest reader criticism straight aloud ('Not one of them is lying about who you were in twenty twenty-four') before pointing quietly to Paul's earned reply and shutting the laptop.",
                    "new_light_reframe": "Refuses cheap absolution; honors that real redemption carries real scars alongside earned respect.",
                    "voice_fingerprint_check": "Crisp journalist ledger ('check line ninety-two', 'four thousand two hundred words', 'twelve-oh-six a.m.').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing his 2024 Leblon quote in sharp serif type stings cleanly like antiseptic rather than panic; answering Paul without a pitch settles his pulse.",
                    "whole_life_pressure": "Morning inbox will bring real cancellations alongside real support; Hannah flies out before noon.",
                    "sensory_perceptions": {
                        "sight": "Bright digital banner shutting dark as Hannah closes the laptop; warm amber lamp pooling across the quilted bedspread.",
                        "hearing": "Soft chime of Paul's reply and distant highway hum on Camelback Road.",
                        "touch_and_kinesthetics": "Warm phone glass cooling under his thumb.",
                        "smell": "Cool desert night air and faint paper-bag cumin from earlier dinner.",
                        "taste": "Clean tap water.",
                    },
                    "triggered_memories": ["Sitting in a Rio cab at 3:00 AM in March 2024 feeling smug and hollow while recording a sixteen-second joke he thought nobody would ever hear."],
                    "emotions": {
                        "surface_emotion": "sober_unflinching_composure",
                        "hidden_underlying_emotion": "deep_quiet_relief_seeing_dennis_safe_and_paul_answering_in_kind",
                    },
                    "needs": ["Set the phone down completely and meet Hannah cleanly in the last quiet hours before sunrise"],
                    "intentions": "Awaiting player move for the quiet post-midnight threshold.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Roman answer Paul with zero theater dissolves her last lingering suspicion from Beat 2.",
                    "whole_life_pressure": "Claire expects her Manhattan answer by noon; 12:30 PM SFO flight booked out of Sky Harbor.",
                    "sensory_perceptions": {
                        "sight": "Amber light catching the clean line of Roman's jaw and his empty left hand beside the face-down phone.",
                        "hearing": "Quiet click of the laptop latch shutting off two million opinions.",
                        "touch_and_kinesthetics": "Warm knit sleeves against her wrists.",
                        "smell": "Warm amber lamp dust and cool night breeze.",
                        "taste": "Faint lime from earlier dinner.",
                    },
                    "triggered_memories": ["Sliding the heavy hammered silver ring across a walnut bar nine nights ago wondering if a real man existed beneath the stagecraft."],
                    "emotions": {
                        "surface_emotion": "quiet_clear_eyed_warmth",
                        "hidden_underlying_emotion": "profound_settled_desire_for_this_exact_unperformed_night",
                    },
                    "needs": ["Leave Manhattan, Phoenix, and two million readers outside the door until morning"],
                    "intentions": "Draw Roman away from the desk into the quiet amber light.",
                    "internal_monologue": "He read his own worst sentence in print, offered a stranger his money back at midnight, and didn't ask me to flatter him once. That answers my courtyard question cleanly enough.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s54},
        "player_handoff": {
            "active_dilemma": "The piece is live, Dennis and Valeria are permanently shielded, and Hannah has shut her laptop on two million readers, inviting you away from the desk until sunrise.",
            "prompt": "Step into the quiet amber light with Hannah at 12:40 AM with both phones face-down and zero Vegas illusions left between you. How do you meet this final unhurried night before Monday's Manhattan deadline?",
        },
    }
    beats.append((p54, b54))

    # =========================================================================
    # BEAT 55: Contrast Breath — What Stays When the Lamp Goes Out
    # (50% Soft-Erotic Sensual Prose / 50% Crisp HBO Fade-to-Black;
    #  Retires trg_hannah_tell_tracker & trg_silver_ring_anchor permanently!)
    # =========================================================================
    p55 = (
        "Thirty-six minutes later at Monday 12:40 AM, I set my phone face-down beside Hannah's closed laptop so every Vegas text and midnight alert stays silent until morning. "
        "Only the low amber nightstand lamp lights the small room as cool desert air moves gently through the half-open window. "
        "Hannah sits at the edge of the bed having slipped off her cardigan, watching me in her dark soft cotton top with quiet, unhurried steadiness. "
        "I cross the three steps between us, take her hands gently without rushing a single breath, and speak low and plain: "
        "\"Ten nights ago I slid a pawn-shop ring across a walnut bar thinking honesty was a clever wager I could still steer. "
        "You proved me wrong in every room from Las Vegas to Old Town, Hannah. Tomorrow noon you call Claire and choose the desk you earned, and we face whatever real miles come next with our eyes open. "
        "Right now there is no ring on my hand, no script in my head, and nowhere else in the world I want to be than right here with you.\""
    )
    s55 = "\n".join([
        "INT. PHOENIX MOTEL ROOM - NIGHT",
        "",
        "Amber lamplight warms HANNAH at the bed's edge as Roman takes her hands.",
        "",
        "ROMAN",
        f"Ten nights ago I slid a pawn-shop ring across a walnut bar thinking honesty was a clever wager I could still steer. You proved me wrong in every room from Las Vegas to Old Town, Hannah. Tomorrow noon you call Claire and choose the desk you earned, and we face whatever real miles come next with our eyes open. Right now there is no ring on my hand, no script in my head, and nowhere else in the world I want to be than right here with you. {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 100, {'activation_status': 'suppressed -> expired', 'intensity_level': 'retired_permanently_no_stage_props_or_truth_toggles_needed'}, 'The Silver Ring Tell-Inversion Anchor retires permanently as all stage props vanish between them', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "Hannah rises, warm palms cupping his neck, thumbs caressing his jaw.",
        "",
        "HANNAH",
        f"Good. Because my notebook is shut, my tell-tracker is retired for good, and I am done measuring every second against a clock. Kiss me slowly, Roman. Not like tomorrow is stealing anything from us, and not like we have to rush past a single breath. For nine days I waited for the old costume to come back out, and you never once reached for it, even when everything was on fire. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 100, {'activation_status': 'suppressed -> expired', 'intensity_level': 'retired_permanently_uncalculated_trust_earned'}, 'Journalist Micro-Routine Detector retires permanently as Hannah drops every defensive audit', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "Her lips meet his softly, warm breath mingling; his fingers caress her waist.",
        "",
        "HANNAH",
        f"Right there. Feel how warm and quiet your hands are against my ribs when you aren't trying to steer a room? Stay slow with me tonight. I want to feel every second of your skin against mine, your breath against my throat, without a single headline, a single recorder, or a single Vegas angle between us. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'moved_quiet_recognition -> deeply_present_sensual_trust', 'social_relational': 'chooses_unhurried_adult_intimacy_without_denying_tomorrow'}, 'Hannah steps fully into unguarded sensual closeness grounded in mutual adult agency')}",
        "",
        "His mouth trails slow warmth down her neck and collarbone; her fingers thread his hair.",
        "",
        "HANNAH",
        f"I am taking that Manhattan desk tomorrow, Roman, and I still do not want to let go of you for a single minute. Don't make me promise easy things in the dark, and don't let go of me either. Just keep your mouth right there on my collarbone and hold me close until sunrise. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'stark_unguarded_candor -> grounded_present_tenderness'}, 'Roman holds Hannah cleanly through the night accepting both her Manhattan choice and their real closeness')}",
        "",
        "She kisses him deeply onto the linen and clicks the lamp dark.",
        "",
        "HANNAH",
        "Stay right here with me, Roman. Leave New York, Phoenix, and two million readers outside until morning. Tonight belongs to nobody else, and I am not letting go of you before dawn.",
        "",
        "FADE TO BLACK.",
    ])
    b55 = {
        "turn_metadata": {
            "beat_id": 55,
            "scene_title": "What Stays When the Lamp Goes Out",
            "location_id": "loc_phoenix_motel_room",
            "in_world_timestamp": "2026-11-02T00:40:00Z",
            "in_world_day_label": "Monday, Nov 2, 2026 | 12:40 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "36 minutes",
            "calendar_check": "Advances +36m monotonically from Monday 2026-11-02T00:04:00Z to 2026-11-02T00:40:00Z inside the Phoenix motel room.",
            "why_cut_here": "Executes the earned 50% soft-erotic sensual prose / 50% crisp HBO fade-to-black threshold, retiring both trg_silver_ring_anchor and trg_hannah_tell_tracker permanently right as Hannah voices her honest Manhattan decision aloud.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both consenting adults want unperformed emotional and physical closeness without erasing tomorrow's real Manhattan choice.",
                    "what_if_they_fail": "Escaping into fantasy promises would poison the exact honesty they spent nine days earning.",
                    "why_now": "Publication is live, every defense is retired, and Hannah flies out in less than twelve hours.",
                },
                "value_charge_flip": "guarded distance over Manhattan: braced -> openly named and embraced inside mutual adult intimacy",
                "active_opposition_and_clock": "11h 20m until Claire's Monday noon Manhattan deadline; dawn's real-world publication fallout waiting outside.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Real adult intimacy means holding someone closely while knowing they are choosing a career three thousand miles away tomorrow morning. SHOULD: Love and closeness stand strongest when neither adult uses desire to cage the other.",
            "pressure_and_dilemma": "Stay completely present inside this unhurried night while letting Hannah voice her Manhattan choice freely without flinching.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Suspended outside the quiet room while morning's reader and student fallout builds offscreen.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah explicitly names her decision to accept Claire's Manhattan desk at noon.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Explicitly retired permanently; no stage props or truth toggles remain between them.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Explicitly retired permanently; Hannah closes her micro-routine audit for good.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["She is accepting Claire's Manhattan lead desk at noon", "Roman respects her decision without trying to steer or guilt her", "Every Vegas routine and truth-toggle prop is permanently retired"],
                    "falsely_believes": ["Monday morning's Phoenix business fallout will stay small after Paul's generous midnight text"],
                    "hides": ["Quiet awe at how completely steady she feels choosing both her career and this man"],
                    "must_not_know": ["That two Phoenix signups and a $3,500 corporate inquiry are emailing cancellations overnight"],
                    "nested_tom": ["Hannah believes Roman knows she named Manhattan right here because she trusts him with the truth."],
                },
            },
            "cause_and_effect": "Beat 54 midnight launch -> Because Roman meets public scrutiny without theater, both retire their early Vegas triggers permanently and share an earned, unperformed night before fading to black -> Cuts directly into Monday dawn's sobering real-world fallout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Whisper vague promises that distance won't matter or hesitate over Manhattan in the heat of the moment.",
                    "original_chosen_reaction": "Name clearly that she is taking the Manhattan desk tomorrow AND refuse to let go of Roman tonight, pairing deep sensual tenderness with crisp adult clarity.",
                    "new_light_reframe": "Elevates intimacy from escapist fantasy into genuine adult partnership.",
                    "voice_fingerprint_check": "Unmistakable Hannah Cole candor ('my tell-tracker is retired for good', 'Don't make me promise easy things in the dark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "For the first time in five years there is zero background scorekeeping—only warmth, breath, and calm presence.",
                    "whole_life_pressure": "Dawn will bring morning emails, Marcus's headcount, and Hannah's flight to San Francisco.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp light warming Hannah's collarbone and dark loose hair before clicking softly dark.",
                        "hearing": "Quiet mingled exhales and faint desert wind outside the vinyl blinds.",
                        "touch_and_kinesthetics": "Warm palms at the nape of his neck; soft cotton against his fingers; unhurried press of lips.",
                        "smell": "Clean soap, warm skin, and cool desert night.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Realizing how hollow every velvet VIP booth in Las Vegas feels next to one honest beige room."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_tenderness",
                        "hidden_underlying_emotion": "deep_quiet_certainty_that_he_will_never_put_the_costume_back_on",
                    },
                    "needs": ["Hold this unperformed stillness cleanly until dawn"],
                    "intentions": "Awaiting player move after the fade-to-black into Monday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Naming Manhattan aloud inside his arms removes the last knot of guilt, leaving pure unhurried closeness.",
                    "whole_life_pressure": "12:30 PM Sky Harbor flight to SFO; Claire's noon Manhattan call.",
                    "sensory_perceptions": {
                        "sight": "Warm quiet steadiness in Roman's eyes as the brass lamp clicks dark.",
                        "hearing": "Low cadence of his voice promising no tricks and no cages.",
                        "touch_and_kinesthetics": "Warmth of his mouth along her throat and collarbone; steady hands cradling her waist.",
                        "smell": "Clean cedar and warm cotton.",
                        "taste": "Warm lingering kiss.",
                    },
                    "triggered_memories": ["Standing in her Noe Valley kitchen wondering what it would feel like to be with someone who didn't need her smaller."],
                    "emotions": {
                        "surface_emotion": "warm_sensual_clarity",
                        "hidden_underlying_emotion": "deep_anchored_love_untangled_from_illusion",
                    },
                    "needs": ["Rest fully in this quiet room before stepping into Monday's sunlight"],
                    "intentions": "Click the lamp dark and stay close until morning.",
                    "internal_monologue": "No ring, no notebook, no scoreboard. I am going to Manhattan on January second, and somehow saying it right against his mouth made me want him even more.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s55},
        "player_handoff": {
            "active_dilemma": "After a deeply grounded, unperformed night and crisp fade-to-black, Monday morning brings both Dennis's San Jose reaction and the real financial sting of two million readers seeing Section Three.",
            "prompt": "Fade in at Monday 8:15 AM inside the sunlit motel room as Dennis calls from San Jose and Marcus delivers the real commercial cost of your printed Rio quote. How do you take both calls cleanly?",
        },
    }
    beats.append((p55, b55))

    # =========================================================================
    # BEAT 56: Progressive Complication — Dawn Across the Comment Section
    # =========================================================================
    p56 = (
        "Fade in seven hours and thirty-five minutes later at Monday 8:15 AM as bright desert sun slices through the motel blinds onto two paper cups of gas-station coffee. "
        "Hannah sits cross-legged on the chair in her denim jacket with her overnight bag already zipped beside the door, scrolling her morning press traffic while my phone rings first with Dennis from San Jose and a minute later buzzes with Marcus from Scottsdale. "
        "I put Dennis straight onto speaker beside the coffee cups and greet him plainly: "
        "\"Morning, Dennis. Before you say a word, confirm your name stayed clean inside Section Two, then give it to me straight on Section Three. "
        "I know reading that March twenty twenty-four Leblon quote over breakfast had to land hard, and you do not owe me a polite pass. "
        "And Marcus, stay right on the line behind him once Dennis hangs up, tell me the exact damage to our November calendar.\""
    )
    s56 = "\n".join([
        "FADE IN:",
        "",
        "INT. PHOENIX MOTEL ROOM - MORNING",
        "",
        "Desert sun stripes two coffee cups beside HANNAH's zipped duffel as Roman taps speakerphone for DENNIS (V.O.).",
        "",
        "ROMAN",
        f"Morning, Dennis. Before you say a word, confirm your name stayed clean inside Section Two, then give it to me straight on Section Three. I know reading that March twenty twenty-four Leblon quote over breakfast had to land hard, and you do not owe me a polite pass. And Marcus, stay right on the line behind him once Dennis hangs up, tell me the exact damage to our November calendar. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'grounded_present_tenderness -> crisp_daylight_accountability'}, 'Roman meets Monday morning publication fallout openly with both Dennis and Marcus')}",
        "",
        "Warm laughter from MAYA (V.O.) echoes faintly behind Dennis.",
        "",
        "DENNIS (V.O.)",
        f"Totally clean, Roman. Nobody at work knows it's me, and Maya literally read Section Two out loud while burning our toast. Look, I'm not going to lie to you: that Leblon line stung for ten ugly seconds. Then I realized you left it in there when you could have begged Hannah to blur it. Funny thing is, my engineering director forwarded the article to a twelve-guy Slack thread asking whether your Phoenix workshop is real, because half of Silicon Valley is sick of slick coaches pretending they never screwed up. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'amused_unshakeable_steadiness -> proud_unshakeable_clarity', 'social_relational': 'validates_roman_honesty_publicly_among_bay_area_peers'}, 'Dennis absorbs the Rio quote without illusion and affirms Roman real integrity alongside Maya')}",
        "",
        "Dennis clicks off. Marcus patches straight onto the speaker.",
        "",
        "MARCUS (V.O.)",
        f"Do not pop champagne yet, Roman. Here is the real ledger at eight-fifteen. Two of our nine Saturday follow-up men just emailed asking out after their wives read that bold pull-quote on X, and the Chandler hotel conference director cancelled our three-thousand-five-hundred-dollar December corporate inquiry ten minutes ago. That leaves seven confirmed seats, four thousand six hundred in the bank, and zero corporate cushion. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 50, {'cohesion': 'self_sustaining_nine_person_phoenix_practice -> seven_committed_local_seats_post_publication_shock', 'resources': '4610_honest_working_cash_after_3500_corporate_cancellation'}, 'Midnight publication imposes real commercial loss canceling a $3,500 corporate inquiry and two seats')}",
        "",
        "Hannah sets her coffee cup down slowly.",
        "",
        "HANNAH",
        f"Seven real seats and a cancelled thirty-five-hundred-dollar check, Roman. That is what honest daylight actually costs on a Monday morning. Still sure you wouldn't rather be leaning over a blackjack rail selling four-thousand-dollar armor? {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'deeply_present_sensual_trust -> sober_admiring_realism'}, 'Hannah observes the real financial cost of daylight integrity without romanticizing it')}",
        "",
        "MARCUS (V.O.)",
        "Ray says the roastery studio is still yours next month, Roman, seven seats or twelve. Just tell me before noon whether we hold the line at three hundred bucks a head or panic, because I am not running a fire sale on this room.",
    ])
    b56 = {
        "turn_metadata": {
            "beat_id": 56,
            "scene_title": "Dawn Across the Comment Section",
            "location_id": "loc_phoenix_motel_room",
            "in_world_timestamp": "2026-11-02T08:15:00Z",
            "in_world_day_label": "Monday, Nov 2, 2026 | 8:15 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "Advances +7h35m monotonically from Monday 2026-11-02T00:40:00Z to 2026-11-02T08:15:00Z inside the Phoenix motel room.",
            "why_cut_here": "Cuts straight from Fade-to-Black into Monday dawn's mixed ledger: Dennis and Maya validate Roman's honesty while real commercial cancellations strip away $3,500 and two seats, proving zero fairytale rescue.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unvarnished morning numbers from Dennis and Marcus; Marcus wants to know whether Roman holds his modest pricing under immediate financial loss.",
                    "what_if_they_fail": "Panicking over a $3,500 cancellation pulls Roman right back toward hype pricing and Vegas tricks.",
                    "why_now": "Eight hours after midnight publication, the first real commercial fallout just landed while Hannah's flight leaves in four hours.",
                },
                "value_charge_flip": "post-intimacy calm: warm -> hit by concrete $3,500 commercial cancellation alongside Dennis's quiet endorsement",
                "active_opposition_and_clock": "3h 45m until Claire's Monday noon Manhattan deadline; real Phoenix cash-flow pressure on $4,610 total liquidity.",
                "someone_behaves_badly": "None this beat (sharp commercial reality delivers the friction).",
            },
            "core_problem": "IS: Truthfulness earned Dennis's respect while immediately costing Roman two seats and a $3,500 corporate contract. SHOULD: Building an honest craft means absorbing real financial hits without reverting to spectacle.",
            "pressure_and_dilemma": "Hold the slow $300 daylight studio model on $4,610 working cash while driving Hannah to Sky Harbor for her noon Manhattan call, OR chase quick money to patch the hole.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis proves genuine transformation outlives Vegas scripts, while the $3,500 cancellation echoes Tarek's exact taunt that honesty is a terrible business model.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Claire's Monday noon Manhattan deadline sits three hours and forty-five minutes away.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["His identity stayed 100% protected in Section Two", "Roman refused to scrub the ugly Leblon quote", "His Bay Area engineering director circulated the piece positively"],
                    "falsely_believes": ["Roman's Phoenix workshop is probably flooded with new signups this morning"],
                    "hides": ["Quiet affection hearing Maya tease him over burned Monday toast"],
                    "must_not_know": ["About the $3,500 Chandler hotel cancellation or Claire's Manhattan offer"],
                    "nested_tom": ["Dennis believes Roman thinks the Rio quote ruined their friendship."],
                },
                "npc_marcus": {
                    "knows": ["Two Scottsdale men pulled out and the $3,500 Chandler inquiry cancelled", "Ray Mendoza still backs the studio room"],
                    "falsely_believes": ["Roman might be tempted to slash prices or rebrand to recover quickly"],
                    "hides": ["Real worry about covering December studio overhead if more cancellations arrive"],
                    "must_not_know": ["That Hannah is flying back to San Francisco to pack for Manhattan"],
                    "nested_tom": ["Marcus believes Roman wants the cold numbers immediately rather than pep talks."],
                },
                "npc_hannah": {
                    "knows": ["Dennis is thriving with Maya", "Publication immediately cost Roman two students and $3,500"],
                    "falsely_believes": ["Roman will carry this financial squeeze quietly without ever asking for her help"],
                    "hides": ["Fierce admiration watching him absorb a $3,500 blow over gas-station coffee without flinching"],
                    "must_not_know": ["That Nevada Gaming Enforcement is already drafting a vendor-revocation summons for Dante Morales this morning"],
                    "nested_tom": ["Hannah believes Roman knows she respects how hard this Monday actually is."],
                },
            },
            "cause_and_effect": "Beat 55 fade-to-black -> Because dawn brings both Dennis's steady endorsement and an immediate $3,500 commercial loss, Roman's daylight rebuild faces genuine solvency pressure right before Hannah's noon Manhattan decision -> Drives directly into the Sky Harbor curbside call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Pretend the Rio quote didn't bother him at all and heap praise on Roman.",
                    "original_chosen_reaction": "Admit plainly that the Leblon quote stung for ten ugly seconds before explaining why Roman leaving it unedited actually won his peers' trust.",
                    "new_light_reframe": "Keeps Dennis grounded as a perceptive adult peer rather than a grateful sidekick.",
                    "voice_fingerprint_check": "Silicon Valley dry specificity ('stung for ten ugly seconds', 'twelve-guy Slack thread', 'burning our toast').",
                },
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Report a viral flood of instant bookings after the magazine drops.",
                    "original_chosen_reaction": "Deliver a cold $3,500 cancellation and two dropped seats straight over speakerphone.",
                    "new_light_reframe": "Enforces zero cheap fantasy shortcuts: integrity has an immediate dollar bill attached.",
                    "voice_fingerprint_check": "Plain operational math ('seven confirmed seats', 'zero corporate cushion', 'hold the line or panic').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing the $3,500 cancellation hits solidly in the stomach, yet Dennis's casual mention of Maya burning toast anchors him harder than any retainer check ever did.",
                    "whole_life_pressure": "$4,610 total cash; needs a cheap month-to-month Tempe rental by Friday; driving Hannah to Sky Harbor in three hours.",
                    "sensory_perceptions": {
                        "sight": "Bright sunbeams illuminating dust motes above Hannah's zipped canvas duffel.",
                        "hearing": "Maya laughing faintly behind Dennis's voice followed by Marcus's crisp ledger tone.",
                        "touch_and_kinesthetics": "Warm cardboard sleeve of gas-station coffee.",
                        "smell": "Burnt motel-lobby coffee and desert morning heat.",
                        "taste": "Bitter diner roast.",
                    },
                    "triggered_memories": ["Tarek sneering at Sunset Grill yesterday that daylight was a terrible business model."],
                    "emotions": {
                        "surface_emotion": "composed_unsentimental_resolve",
                        "hidden_underlying_emotion": "sober_determination_to_prove_honest_work_can_stand_without_tricks",
                    },
                    "needs": ["Hold Marcus's line on honest pricing and stand beside Hannah cleanly at Sky Harbor for her noon call"],
                    "intentions": "Awaiting player move at Sky Harbor curbside before noon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Roman take a $3,500 commercial hit without spinning deepens her resolve to meet him with matching honesty at noon.",
                    "whole_life_pressure": "12:30 PM Sky Harbor flight to San Francisco; Claire Bennett waiting for her Manhattan decision by noon.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady hand resting beside his paper cup as Marcus reads out the cancellations.",
                        "hearing": "Traffic picking up outside on Camelback Road.",
                        "touch_and_kinesthetics": "Worn denim cuff brushing her wrist.",
                        "smell": "Coffee and crisp morning air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Her own lean freelance months in San Francisco when turning down sponsored advertorial copy meant eating rice and beans for three weeks."],
                    "emotions": {
                        "surface_emotion": "sober_admiring_realism",
                        "hidden_underlying_emotion": "fierce_tenderness_and_resolve_ahead_of_calling_claire",
                    },
                    "needs": ["Call Claire Bennett before boarding and settle their real adult terms without rushing"],
                    "intentions": "Pack her charger into her tote and head to Sky Harbor with Roman.",
                    "internal_monologue": "Two cancellations and thirty-five hundred gone before nine a.m., and he didn't even curse. If he can stand inside daylight like that, I can look Claire straight in the eye at noon and negotiate my own terms.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s56},
        "player_handoff": {
            "active_dilemma": "Dennis validated your honesty while publication immediately cost you two seats and a $3,500 corporate contract; now Hannah's noon deadline with Claire Bennett arrives at Sky Harbor Terminal 4.",
            "prompt": "Time-skip to Monday 11:45 AM outside Sky Harbor Terminal 4 curbside as Hannah prepares to dial Claire Bennett on her Manhattan lead investigative desk offer. How do you send her into that call?",
        },
    }
    beats.append((p56, b56))

    # =========================================================================
    # BEAT 57: Pinch Point / Relational Truth — West Twenty-Third Street
    # (Expires trg_disclosure_firewall_pact cleanly as Claire lifts probation!)
    # =========================================================================
    p57 = (
        "Time-skip three hours and thirty minutes to Monday 11:45 AM outside Phoenix Sky Harbor Terminal 4 departures curb, where bright midday glare bounces off taxi roofs and shuttle exhaust. "
        "I set Hannah's canvas duffel cleanly beside the sliding glass doors without crowding her space while she pulls up Claire Bennett's Manhattan line fifteen minutes before noon. "
        "Before she taps dial, I tell Marcus by text to hold our seven seats at three hundred flat, slip my phone away, and look straight at Hannah with zero hesitation: "
        "\"Make the call right here, Hannah, and do not shave a single inch off what you earned. "
        "I told Marcus we hold the seven seats at three hundred and let the slow work build itself from scratch. "
        "Take West Twenty-Third Street, negotiate whatever West Coast reporting weeks you need, and when you land in San Francisco tonight we put real November and December dates on paper like two adults who mean it.\""
    )
    s57 = "\n".join([
        "EXT. SKY HARBOR TERMINAL 4 CURBSIDE - LATE MORNING",
        "",
        "Midday glare gleams off airport glass. Roman sets HANNAH's duffel down as she dials CLAIRE (V.O.).",
        "",
        "ROMAN",
        f"Make the call right here, Hannah, and do not shave a single inch off what you earned. I told Marcus we hold the seven seats at three hundred and let the slow work build itself from scratch. Take West Twenty-Third Street, negotiate whatever West Coast reporting weeks you need, and when you land in San Francisco tonight we put real November and December dates on paper like two adults who mean it. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'sky_harbor_terminal_4_curb', 'emotional': 'crisp_daylight_accountability -> steady_generous_clarity'}, 'Roman backs Hannah Manhattan decision cleanly while holding firm on honest Phoenix pricing')}",
        "",
        "Hannah taps speakerphone. Claire answers on the second ring.",
        "",
        "CLAIRE (V.O.)",
        "Eleven-forty-six, Ms. Cole. Digital traffic just crossed nine hundred thousand unique reads before noon, three national desks already picked up Section Four, and Nevada Gaming Control called our press office asking for clean copies of your public citations. Give me your answer on Manhattan.",
        "",
        "HANNAH",
        f"I am taking the permanent lead investigative desk starting January second, Claire. On two written terms: my six-month probation comes off my personnel file today, and my Q-one contract includes two flexible West Coast field-reporting weeks per quarter so I am not chained to a Midtown cubicle while chasing national stories. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'location': 'sky_harbor_terminal_4_curb', 'emotional': 'sober_admiring_realism -> crisp_triumphant_command', 'social_relational': 'accepts_permanent_manhattan_lead_desk_with_negotiated_west_coast_reporting_weeks'}, 'Hannah accepts Claire Manhattan lead investigative desk starting Jan 2 on her own negotiated terms')}",
        "",
        "Claire lets out a dry, approving hum across the line.",
        "",
        "CLAIRE (V.O.)",
        f"Probation cleared effective nine a.m. this morning, Hannah. Two West Coast field weeks per quarter approved pending story pitches, and HR sends your West Twenty-Third Street packet before three. Welcome to the lead desk. Now catch your plane and stop spending your morning on an airport curb. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 100, {'activation_status': 'active -> expired', 'intensity_level': 'probation_lifted_manhattan_contract_locked_season_1_firewall_closed_cleanly'}, 'The Dual-Byline Firewall expires cleanly as Claire lifts probation and formalizes Hannah Manhattan lead desk', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Hannah pockets her phone and steps one pace closer.",
        "",
        "HANNAH",
        f"Eight weeks until January second, Halek. You stay in Phoenix, clear your Vegas hearing next week cleanly, and prove seven chairs can turn into twelve without a single shortcut or hype pitch. I pack up Noe Valley, find a Brooklyn lease I can afford, and you buy a cheap Southwest ticket up north before Thanksgiving so we test peacetime like grownups. Deal? {sc('M', 'person_or_agent', 'npc_claire', 50, {'emotional': 'stern_grudging_verification -> brisk_institutional_pride', 'social_relational': 'elevates_hannah_to_permanent_manhattan_lead_investigative_desk'}, 'Claire closes Hannah probation and formally welcomes her onto Manhattan lead staff')}",
        "",
        "She touches two warm fingers briefly to his left wrist, lifts her duffel, and enters Terminal 4.",
    ])
    b57 = {
        "turn_metadata": {
            "beat_id": 57,
            "scene_title": "West Twenty-Third Street",
            "location_id": "loc_sky_harbor_curb",
            "in_world_timestamp": "2026-11-02T11:45:00Z",
            "in_world_day_label": "Monday, Nov 2, 2026 | 11:45 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances +3h30m monotonically from Monday 2026-11-02T08:15:00Z to 2026-11-02T11:45:00Z outside Sky Harbor Terminal 4.",
            "why_cut_here": "Cuts on Hannah accepting Manhattan on her own negotiated terms, retiring trg_disclosure_firewall_pact permanently, and laying down honest eight-week adult terms before walking through the terminal doors.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants the Manhattan lead desk with written West Coast field autonomy; Claire wants Hannah locked in before noon; Roman wants Hannah to claim every inch she earned.",
                    "what_if_they_fail": "Shrinking either career breeds quiet resentment that kills real partnership.",
                    "why_now": "Fifteen minutes before Claire's Monday noon deadline as digital traffic surges past 900,000 reads.",
                },
                "value_charge_flip": "geographic uncertainty: suspended -> locked irreversibly into Manhattan Jan 2 plus real adult commitment",
                "active_opposition_and_clock": "Eight weeks until Hannah's Jan 2 Manhattan start; Nevada Gaming Control inquiry NGC-26-4092 pulling Roman back to Las Vegas next week.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Hannah just irreversibly committed to moving three thousand miles east on January 2 while Roman is rebuilding a seven-chair studio in Arizona. SHOULD: Neither adult sacrifices their earned craft; both commit to testing real distance on concrete dates.",
            "pressure_and_dilemma": "Watch her walk through the glass doors toward Manhattan and honor the slow work in Phoenix and Las Vegas without slipping back into old habits.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman holds firm on $300 modest workshop pricing despite the $3,500 cancellation; Tarek's final Vegas reckoning awaits next week.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Retires cleanly as Claire lifts Hannah's probation and locks her permanent Manhattan lead desk contract.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Her probation is cleared off her file permanently", "She starts on Manhattan's lead investigative desk Jan 2 with two Q1 West Coast field weeks", "Nevada Gaming Control called Pacific Monthly's desk about NGC-26-4092"],
                    "falsely_believes": ["Next week's Las Vegas Gaming Enforcement filing will be brief and quiet for Roman"],
                    "hides": ["Brief sharp pang walking through the sliding doors leaving him on the Phoenix curb"],
                    "must_not_know": ["That Tarek is packing up to leave Vegas permanently next week"],
                    "nested_tom": ["Hannah believes Roman knows touching his bare left wrist was her quiet goodbye to the silver ring era."],
                },
                "npc_claire": {
                    "knows": ["Hannah accepted Manhattan lead desk starting Jan 2", "Traffic crossed 900,000 reads before noon", "Nevada Gaming Control contacted the press desk"],
                    "falsely_believes": ["Hannah negotiated West Coast field weeks purely for Silicon Valley tech reporting"],
                    "hides": ["Genuine satisfaction retaining her best young investigator"],
                    "must_not_know": ["That Roman was standing three feet away listening on the Sky Harbor curb"],
                    "nested_tom": ["Claire believes Hannah knows Manhattan will test her harder than Vegas ever did."],
                },
            },
            "cause_and_effect": "Beat 56 dawn cancellations -> Because Roman holds his modest Phoenix line and refuses to shrink Hannah's ambition, Hannah accepts Manhattan with negotiated West Coast field weeks and retires trg_disclosure_firewall_pact -> Shifts ten days forward to Las Vegas Gaming Control's verdict on Dante.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Turn down Manhattan at the last second at the airport gate like a rom-com.",
                    "original_chosen_reaction": "Accept Manhattan decisively on speakerphone while sharply negotiating two Q1 West Coast field-reporting weeks, then challenge Roman to prove his seven chairs grow cleanly before Thanksgiving.",
                    "new_light_reframe": "Refuses cheap fairytale convenience; earns a grown-up bi-coastal reality.",
                    "voice_fingerprint_check": "Crisp professional negotiation ('personnel file today', 'chained to a Midtown cubicle', 'cheap Southwest ticket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling her two warm fingers touch his bare left wrist instead of a silver band lands with quiet, unmistakable pride.",
                    "whole_life_pressure": "Needs to sign his cheap Tempe sublease this afternoon and prepare his sworn witness confirmation for Nevada Gaming Enforcement next Thursday.",
                    "sensory_perceptions": {
                        "sight": "Bright sun catching Hannah's dark hair as the Terminal 4 glass doors slide shut behind her.",
                        "hearing": "Shuttle air brakes hissing and distant jet roar overhead.",
                        "touch_and_kinesthetics": "Warmth lingering on his bare left wrist.",
                        "smell": "Dry jet fuel and warm desert concrete.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Standing on the Noe Valley back landing three days ago keeping two feet of distance for her probation—now watching her claim the top desk in New York."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_pride",
                        "hidden_underlying_emotion": "sharp_honest_loneliness_balanced_by_clear_purpose",
                    },
                    "needs": ["Close out Las Vegas permanently at next week's Gaming Enforcement hearing and build Phoenix cleanly"],
                    "intentions": "Awaiting player move ten days later in Las Vegas.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Negotiating West Coast field weeks felt instinctive—neither shrinking Manhattan nor surrendering what she found in daylight.",
                    "whole_life_pressure": "Boarding group B in thirty-five minutes; three weeks to give notice to her Noe Valley landlord.",
                    "sensory_perceptions": {
                        "sight": "Roman standing calm beside the concrete pillar as she turns toward security.",
                        "hearing": "Claire's crisp welcome fading as the terminal AC hums overhead.",
                        "touch_and_kinesthetics": "Heavy canvas duffel strap settling firmly onto her shoulder.",
                        "smell": "Airport coffee and cool terminal air.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Sitting in the Peppermint Diner ten nights ago expecting a hollow Vegas caricature."],
                    "emotions": {
                        "surface_emotion": "crisp_triumphant_command",
                        "hidden_underlying_emotion": "warm_steady_faith_that_distance_will_not_erase_what_is_real",
                    },
                    "needs": ["Board SFO flight, review HR's Manhattan offer letter, and line up November visits"],
                    "intentions": "Walk cleanly through TSA and start closing out her San Francisco chapter.",
                    "internal_monologue": "Permanent lead desk, probation wiped clean, two field weeks on the books. Don't look back through the glass, Cole—he's already watching the road ahead too.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s57},
        "player_handoff": {
            "active_dilemma": "Hannah accepted Manhattan starting January 2 cleanly; ten days later, Nevada Gaming Control calls you back to Las Vegas one last time to sign your factual witness confirmation on docket NGC-26-4092.",
            "prompt": "Time-skip ten days to Thursday, Nov 12 at 3:20 PM inside the Las Vegas Gaming Control Hearing Annex corridor as Dante Morales exits behind his defense lawyer and Valeria steps out from compliance review. How do you close the Vegas chapter?",
        },
    }
    beats.append((p57, b57))

    # =========================================================================
    # BEAT 58: Reversal / Plot Verdict — Docket NGC-26-4092
    # =========================================================================
    p58 = (
        "Time-skip ten days to Thursday, November 12 at 3:20 PM inside the sunlit marble corridor of the Las Vegas Gaming Control Enforcement Annex, miles off the neon Strip. "
        "I step out of Hearing Room B wearing a plain navy button-down after signing my brief factual confirmation for investigator Nadia Osei on docket NGC-26-4092. "
        "Ten feet down the hall, Dante Morales walks stiffly past beside a grim criminal-defense lawyer holding a thick red-tabbed vendor-revocation packet, refusing to look at me, while Valeria stands crisp by the glass elevator in a tailored slate blazer holding her cleared compliance binder. "
        "I let Dante pass in total silence without a single mocking word, then stop three paces from Valeria by the elevator bank and speak plainly: "
        "\"I gave Nadia Osei my exact five-minute statement and nothing extra, Valeria. Not a syllable about your floor, not a word off the record. "
        "Looks like Dante just lost his Nevada hospitality clearance and picked up a Clark County referral on Devon's five-hundred-dollar Zelle and Tarek's page-two runner receipt. "
        "Tell me straight that your license is clear and you are done paying for the night I walked into your lounge.\""
    )
    s58 = "\n".join([
        "INT. NEVADA GAMING CONTROL ANNEX CORRIDOR - AFTERNOON",
        "",
        "DANTE MORALES stalks past with a grim defense lawyer clutching a red revocation order. VALERIA stands crisp by the glass elevator.",
        "",
        "ROMAN",
        f"I gave Nadia Osei my exact five-minute statement and nothing extra, Valeria. Not a syllable about your floor, not a word off the record. Looks like Dante just lost his Nevada hospitality clearance and picked up a Clark County referral on Devon's five-hundred-dollar Zelle and Tarek's page-two runner receipt. Tell me straight that your license is clear and you are done paying for the night I walked into your lounge. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_gaming_control_annex', 'emotional': 'steady_generous_clarity -> cool_unsentimental_closure'}, 'Roman completes his factual witness statement on NGC-26-4092 in broad daylight')}",
        "",
        "Valeria watches Dante exit through the glass doors, then turns squarely to Roman.",
        "",
        "VALERIA",
        f"Clear across every line, Halek. Not only did the board close my Mirage review with zero findings, corporate moved me upstairs Monday to senior guest-relations compliance. As for Dante Morales, Nadia Osei just revoked Apex Hospitality's Nevada vendor clearance permanently and referred both Devon's Zelle and the Scottsdale cash-courier affidavit to the Clark County District Attorney. His Scottsdale club partners forced him out of his equity at thirty cents on the dollar Tuesday. {sc('W', 'object', 'obj_ngc_public_docket', 100, {'spatial_location': 'nevada_gaming_control_final_order', 'functional_or_digital_state': 'apex_hospitality_vendor_clearance_revoked_da_referral_filed_valeria_cleared'}, 'NGC-26-4092 revokes Dante vendor clearance permanently and refers bribery evidence to Clark County DA')}",
        "",
        "She presses the elevator call button, a crisp glint of amusement showing.",
        "",
        "VALERIA",
        f"And if you were wondering about your Miami friend Victor Delgado: Pacific Monthly crossed two point four million reads yesterday, and Biscayne Apex's payment processor froze his merchant reserve under fraud review. The whole four-thousand-dollar Strip seminar circuit is radioactive for the next three years, and nobody in this valley is booking another velvet table on your old name. {sc('M', 'person_or_agent', 'npc_dante', 100, {'location': 'vegas_gaming_control_parking_lot', 'emotional': 'cornered_explosive_collapse -> ruined_defeated_panic', 'social_relational': 'stripped_of_nevada_clearance_and_ousted_by_scottsdale_partners'}, 'Dante syndicate collapses irreversibly under NGC-26-4092 revocation and partner buyout')}",
        "",
        "The elevator chimes open. Valeria steps inside and holds the brass edge briefly.",
        "",
        "VALERIA",
        f"Funny thing, Roman. You never did use my VIP host card to beg a favor, you kept my casino out of four thousand words of print, and you stayed off Las Vegas Boulevard just like you swore. Take care of that sharp little reporter before New York eats her alive, and keep both feet in Arizona. If Tarek texted you to meet at that Sahara Avenue coffee counter at five, go listen once before he leaves town for good. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'location': 'vegas_gaming_control_annex', 'emotional': 'icily_protective_rage -> poised_unsentimental_respect', 'social_relational': 'promoted_to_senior_compliance_and_grants_roman_clean_final_closure'}, 'Valeria closes her chapter with Roman cleanly as promoted compliance executive')}",
        "",
        "The brass doors slide shut cleanly.",
    ])
    b58 = {
        "turn_metadata": {
            "beat_id": 58,
            "scene_title": "Docket NGC-26-4092",
            "location_id": "loc_vegas_gaming_annex",
            "in_world_timestamp": "2026-11-12T15:20:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 3:20 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "10 days 3 hours 35 minutes",
            "calendar_check": "Advances +10d3h35m monotonically from Monday 2026-11-02T11:45:00Z to Thursday 2026-11-12T15:20:00Z inside the Nevada Gaming Control Annex.",
            "why_cut_here": "Delivers the irreversible Plot Verdict on Dante Morales, Victor Delgado's old mailer/merchant accounts, and Valeria's spotless license, then points Roman straight to one final 5:10 PM Sahara Avenue meeting with Tarek.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants confirmation that Valeria emerged spotless and NGC-26-4092 closed cleanly; Valeria wants one final unsentimental boundary before closing the Vegas book forever.",
                    "what_if_they_fail": "Unfinished regulatory threads would keep pulling Roman back onto the Strip.",
                    "why_now": "Nadia Osei just issued the final NGC-26-4092 revocation order ten days after publication.",
                },
                "value_charge_flip": "Vegas syndicate threat: lingering -> irreversibly dismantled by state enforcement and payment compliance",
                "active_opposition_and_clock": "Tarek waiting at a Sahara Avenue coffee counter at 5:10 PM before leaving Las Vegas permanently.",
                "someone_behaves_badly": "Dante refuses even basic acknowledgment, stalking out behind defense counsel while blaming everyone else for his ruined partnership.",
            },
            "core_problem": "IS: Institutional enforcement finally buried the predatory Vegas PUA brokerage without Roman needing a single shady favor. SHOULD: Victory in daylight leaves zero desire to gloat—only clean exits.",
            "pressure_and_dilemma": "Walk cleanly away from Las Vegas Boulevard forever after meeting Tarek one last time at 5:10 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Valeria confirms the four-thousand-dollar Strip seminar circuit is dead for three years and tips Roman that Tarek is leaving Las Vegas tonight.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Her compliance audit closed spotless and she moved up to senior guest-relations compliance", "Dante lost his vendor clearance and Scottsdale equity", "Delgado's merchant processor froze Biscayne Apex's reserve", "Tarek asked to see Roman at 5:10 PM before driving out of Nevada"],
                    "falsely_believes": ["Victor Delgado is completely finished in the coaching industry forever"],
                    "hides": ["Quiet genuine satisfaction that Roman kept every word he gave her in the diner"],
                    "must_not_know": ["That Delgado's silent Miami backers are already exploring AI-cloned voice subscription funnels"],
                    "nested_tom": ["Valeria believes Roman knows she finally respects him without wanting him back in her lounge."],
                },
                "npc_dante": {
                    "knows": ["Apex Hospitality lost Nevada vendor clearance permanently", "Clark County DA received Devon's Zelle and Tarek's page-two cash affidavit", "His Scottsdale partners bought him out at thirty cents on the dollar"],
                    "falsely_believes": ["He can negotiate probation quickly without flipping on anyone else"],
                    "hides": ["Cold humiliation walking past Roman in silence"],
                    "must_not_know": ["About Hannah's Manhattan promotion"],
                    "nested_tom": ["Dante believes Valeria handed Nadia Osei everything deliberately to destroy him."],
                },
            },
            "cause_and_effect": "Beat 57 Hannah's departure -> Ten days later, Roman's factual witness confirmation seals NGC-26-4092, dismantling Dante and Delgado's Strip pipeline and clearing Valeria -> Valeria points Roman to Tarek's 5:10 PM farewell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Embrace Roman warmly or offer him a lucrative new hospitality partnership.",
                    "original_chosen_reaction": "Report Dante's collapse and her own corporate promotion with dry executive elegance, salute his integrity from inside the elevator, and point him toward Tarek without letting him back on her floor.",
                    "new_light_reframe": "Gives Valeria a sharp, earned institutional win completely independent of Roman.",
                    "voice_fingerprint_check": "Pure Valeria Strip-executive polish ('thirty cents on the dollar', 'radioactive for the next three years', 'before New York eats her alive').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dante walk past defeated brings zero rush of dominance—only quiet relief that the Strip machine finally broke.",
                    "whole_life_pressure": "Four-hour drive back to Tempe tonight; wants to be back before Friday's workshop prep.",
                    "sensory_perceptions": {
                        "sight": "Red revocation stamp peeking from Dante's lawyer's folder; polished brass elevator doors gliding shut on Valeria's composed nod.",
                        "hearing": "Soft elevator chime and distant slap of lobby glass doors.",
                        "touch_and_kinesthetics": "Cool folded witness receipt tucked in his shirt pocket.",
                        "smell": "Marble floor polish and dry Nevada sun.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Valeria's dark back office three weeks ago refusing her exclusive lounge contract."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_closure",
                        "hidden_underlying_emotion": "quiet_gratitude_seeing_valeria_walk_out_stronger_than_she_walked_in",
                    },
                    "needs": ["Meet Tarek once on Sahara Avenue and close the Velvet Routine era for good"],
                    "intentions": "Awaiting player move at the 5:10 PM Sahara Avenue coffee counter.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in earning her compliance promotion entirely on clean paper cools every trace of old rivalry.",
                    "whole_life_pressure": "5:00 PM executive compliance briefing back at Mirage tower.",
                    "sensory_perceptions": {
                        "sight": "Roman standing calm in a plain navy shirt with bare hands, looking nothing like the peacocking Strip legend she knew in 2024.",
                        "hearing": "Soft hum of the annex elevator motor.",
                        "touch_and_kinesthetics": "Crisp leather cover of her compliance binder against her ribs.",
                        "smell": "Clean citrus perfume and cool marble.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Handing Roman her black VIP card and watching him put it back on the terrace marble without asking for a dime."],
                    "emotions": {
                        "surface_emotion": "poised_unsentimental_respect",
                        "hidden_underlying_emotion": "genuine_relief_that_both_of_them_escaped_dante_clean",
                    },
                    "needs": ["Get back to Mirage before 5:00 PM and leave the entire bootcamp world behind forever"],
                    "intentions": "Step cleanly out of Roman's story on her own terms.",
                    "internal_monologue": "He actually stayed off the Strip, kept my lounge out of print, and buried Dante in daylight. Goodbye, Halek—don't ever come back to Las Vegas Boulevard.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s58},
        "player_handoff": {
            "active_dilemma": "NGC-26-4092 just ended Dante's hospitality career and cleared Valeria cleanly; Tarek is waiting at a Sahara Avenue coffee counter at 5:10 PM before leaving Nevada for good.",
            "prompt": "Drive over to the off-Strip Sahara Avenue coffee counter at 5:10 PM to settle Beat 1's Carbone prime rib wager and close the Velvet chapter with Tarek.",
        },
    }
    beats.append((p58, b58))

    # =========================================================================
    # BEAT 59: Recognition / Friction Beat — The Carbone Receipt
    # (Beat 1 Callback; expires trg_status_mirror permanently!)
    # =========================================================================
    p59 = (
        "One hour and fifty minutes later at Thursday 5:10 PM, I walk into a strip-mall coffee counter off Sahara Avenue where a loaded grey SUV sits idling in the gravel lot with moving boxes stacked behind the seats. "
        "Tarek sits alone in a corner vinyl booth wearing a plain dark work jacket over a collared shirt, nursing an untouched espresso beside a folded highway map to Austin. "
        "I slide into the opposite seat without softening my posture, set my keys flat on the Formica, and open plain: "
        "\"Valeria said you wanted five minutes before you pointed that SUV east, Tarek. I am not here to trade speeches or pretend we were ever brothers. "
        "Nadia Osei just stripped Dante's vendor clearance and sent your page-two cash-courier affidavit straight to the Clark County District Attorney. "
        "Tell me straight where you are driving tonight, and why you bothered calling me to a coffee counter on Sahara Avenue.\""
    )
    s59 = "\n".join([
        "INT. SAHARA AVENUE COFFEE COUNTER - LATE AFTERNOON",
        "",
        "Late sun hits cracked Formica beside TAREK's cold espresso and his packed SUV outside.",
        "",
        "ROMAN",
        f"Valeria said you wanted five minutes before you pointed that SUV east, Tarek. I am not here to trade speeches or pretend we were ever brothers. Nadia Osei just stripped Dante's vendor clearance and sent your page-two cash-courier affidavit straight to the Clark County District Attorney. Tell me straight where you are driving tonight, and why you bothered calling me to a coffee counter on Sahara Avenue. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'sahara_avenue_coffee_counter'}, 'Roman meets Tarek one final time off the Strip before Tarek leaves Nevada')}",
        "",
        "Tarek flicks a crisp hundred-dollar bill squarely onto the Formica.",
        "",
        "TAREK",
        f"Relax, Halek, I did not summon you here for a group hug. My uncle runs a commercial freight brokerage outside Austin, and since your journalist friend just turned four-thousand-dollar Las Vegas weekend bootcamps into punchlines for two point four million readers, I am driving to Texas tomorrow morning to sell diesel logistics for a straight salary. {sc('M', 'person_or_agent', 'npc_tarek', 75, {'location': 'sahara_avenue_coffee_counter', 'emotional': 'dry_vindictive_self_preservation -> abrasive_unsentimental_concession', 'social_relational': 'exits_vegas_pua_circuit_permanently_for_austin_freight_sales'}, 'Tarek confirms permanent exit from the collapsed Vegas bootcamp subculture')}",
        "",
        "He taps the bill twice with one knuckle.",
        "",
        "TAREK",
        f"And that hundred bucks is the closest you are ever getting to prime rib at Carbone. Three weeks ago on that blackjack terrace I bet you dinner and Saturday morning's podium that you couldn't walk down to a walnut bar and fly without instruments. You actually did it, you burned our whole business model to the ground, and somehow you are still alive in Arizona charging three hundred bucks inside a coffee roastery. {sc('N', 'rule_or_effect', 'trg_status_mirror', 100, {'activation_status': 'active -> expired', 'intensity_level': 'tarek_concedes_beat_one_carbone_wager_and_leaves_vegas_bootcamp_era_permanently'}, 'The Unscripted Honesty Penalty expires permanently as Tarek settles the Beat 1 wager and exits Vegas', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Tarek grabs his keys and stands.",
        "",
        "TAREK",
        "Still think you're crazy, partner. Three hundred bucks a head in Phoenix won't ever buy a penthouse view, and half the guys out there still want a magic trick more than they want the truth. Still, watch your back with Miami. Dante wasn't the only guy archiving old twenty twenty-three seminar audio back at the Rio hotel desk, and Delgado's silent backers don't walk away from a frozen reserve quietly when they think they hold old recordings. Buy yourself a decent steak on the drive home, Roman, and never look me up in Texas.",
        "",
        "Tarek drops two singles by his cup and walks out to his SUV.",
    ])
    b59 = {
        "turn_metadata": {
            "beat_id": 59,
            "scene_title": "The Carbone Receipt",
            "location_id": "loc_sahara_coffee_counter",
            "in_world_timestamp": "2026-11-12T17:10:00Z",
            "in_world_day_label": "Thursday, Nov 12, 2026 | 5:10 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances +1h50m monotonically from Thursday 2026-11-12T15:20:00Z to 2026-11-12T17:10:00Z at an off-Strip Sahara Avenue coffee counter.",
            "why_cut_here": "Closes the Beat 1 Carbone prime rib wager cleanly, expires Season 1's final remaining trigger trg_status_mirror permanently, and plants a subtle foreshadowing ripple about archived 2023 Rio seminar audio.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tarek wants to settle the Beat 1 wager on his own prickly terms without pretending to convert; Roman wants clean closure on the Velvet era.",
                    "what_if_they_fail": "Leaving Tarek's transactional rivalry unresolved would blur Season 1's verdict on the Vegas PUA circuit.",
                    "why_now": "Tarek drives out of Nevada for Austin tomorrow morning after 'The Loneliness Invoice' burned the Strip bootcamp market.",
                },
                "value_charge_flip": "Beat 1 status rivalry: unresolved -> conceded unsentimentally with a $100 bill and permanent Vegas exit",
                "active_opposition_and_clock": "Faint warning of archived 2023 Rio seminar audio and Delgado's silent Miami backers lingering past Vegas.",
                "someone_behaves_badly": "Tarek refuses any sentimental truce, sneers at Roman's $300 Phoenix workshop economics, and slaps $100 down as a cheap substitute for Carbone prime rib.",
            },
            "core_problem": "IS: Tarek never converts into a saint, yet reality forced him to concede that Roman actually flew without instruments while dismantling their old market. SHOULD: Authentic endings respect each character's hard invariant instead of forcing fake apologies.",
            "pressure_and_dilemma": "Accept Tarek's abrasive goodbye and carry his quiet warning about old Rio audio back to Phoenix without letting old Vegas paranoia take over.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Retires permanently as Tarek pays off Beat 1's Carbone wager with a $100 bill and exits Las Vegas for straight commercial freight sales in Austin.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Vegas PUA bootcamps are dead after 2.4 million reads", "He is driving to Austin for straight freight-brokerage sales", "Old 2023 Rio seminar audio was archived off-books years ago"],
                    "falsely_believes": ["He will never cross paths with Roman or Miami again once he hits Texas"],
                    "hides": ["Grudging, unsentimental respect that Roman never folded or chased easy money back"],
                    "must_not_know": ["Exactly how Delgado's silent Miami backers plan to weaponize those archived recordings"],
                    "nested_tom": ["Tarek believes Roman thinks Tarek only called to gloat about Dante."],
                },
            },
            "cause_and_effect": "Beat 58 Valeria's tip -> Because Roman meets Tarek cleanly off-Strip, Tarek settles Beat 1's Carbone wager, retires trg_status_mirror permanently, and leaves Nevada while warning about archived Rio audio -> Clears the board for Roman's pure thematic crucible in Phoenix.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Apologize tearfully for stealing the alumni USB and ask Roman to forgive him.",
                    "original_chosen_reaction": "Stay prickly and pragmatic, flick a $100 bill across the table for Beat 1's Carbone bet, mock Roman's modest $300 Phoenix pricing, drop one unsentimental warning about old Rio audio, and walk out to his Austin-bound SUV.",
                    "new_light_reframe": "Preserves Tarek's Beat 1 hard invariant ('transactional code') while giving Season 1 a razor-sharp full-circle payoff.",
                    "voice_fingerprint_check": "Pure Tarek ('group hug', 'sell diesel logistics', 'closest you are ever getting to prime rib at Carbone').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Tarek flick a $100 bill onto cracked Formica lands funnier and cleaner than any dinner at Carbone ever could; the stray remark about 2023 Rio seminar audio lodges quietly in his memory.",
                    "whole_life_pressure": "Four-hour night drive back down Highway 93 to Tempe; Tuesday evening workshop prep with Marcus.",
                    "sensory_perceptions": {
                        "sight": "Crisp hundred-dollar bill resting on speckled Formica beside a cooling demitasse; Tarek's taillights blinking onto Sahara Avenue.",
                        "hearing": "Soft jingle of the coffee-shop door bell and low diner radio.",
                        "touch_and_kinesthetics": "Cool car keys resting under his fingertips.",
                        "smell": "Burnt espresso beans and desert dusk.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Leaning over the blackjack terrace brass rail in Beat 1 while Tarek grinned and raised the stakes to Saturday's debrief."],
                    "emotions": {
                        "surface_emotion": "dry_amused_closure",
                        "hidden_underlying_emotion": "quiet_watchful_alertness_at_tarek_mention_of_archived_rio_audio",
                    },
                    "needs": ["Leave Las Vegas behind for good and test whether his modest Phoenix craft can withstand real temptation"],
                    "intentions": "Awaiting player move twelve days later in Scottsdale.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Settling the Carbone debt with a $100 bill satisfies his stubborn transactional code without admitting defeat in words.",
                    "whole_life_pressure": "Twelve-hour drive east to Austin starting at 6:00 AM; uncle expects him at the warehouse Monday.",
                    "sensory_perceptions": {
                        "sight": "Roman sitting completely unbothered in a plain navy shirt with zero ring and zero swagger.",
                        "hearing": "Diner door chime ringing behind him.",
                        "touch_and_kinesthetics": "Warm steering wheel grip inside his loaded SUV.",
                        "smell": "Cardboard moving boxes and stale coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Roman hold the room at the 2023 Rio seminar before either of them admitted how hollow the room felt at dawn."],
                    "emotions": {
                        "surface_emotion": "abrasive_unsentimental_concession",
                        "hidden_underlying_emotion": "grudging_respect_that_roman_actually_beat_the_house_without_bluffing",
                    },
                    "needs": ["Hit I-15 east before traffic thickens and start a straight paycheck far from Vegas"],
                    "intentions": "Drive to Austin and never touch coaching again.",
                    "internal_monologue": "Hundred bucks clears the Carbone tab. Still think three hundred a head is poverty wages, Halek, and still glad I watched you bury Dante before I left town.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s59},
        "player_handoff": {
            "active_dilemma": "Every Vegas legal and rivalry thread from Season 1 is finally closed; twelve days later in Scottsdale, your real thematic test arrives not from an enemy, but from a wealthy investor offering $45,000 to turn your redemption into a luxury spectacle.",
            "prompt": "Time-skip twelve days to Tuesday, Nov 24 at 7:00 PM inside Ray Mendoza's Scottsdale roastery studio as founder Greg Halvorsen lays a $45,000 retainer check on the cedar counter with Marcus watching intently. How do you answer?",
        },
    }
    beats.append((p59, b59))

    # =========================================================================
    # BEAT 60: Crisis / Thematic Reckoning — The Forty-Five-Thousand-Dollar Costume
    # (Irreversible choice of quiet craft & mutual agency over spectacle/status)
    # =========================================================================
    p60 = (
        "Time-skip twelve days to Tuesday, November 24 at 7:00 PM inside Ray Mendoza's quiet Scottsdale roastery studio after our ten-person Tuesday evening group wraps up cleanly and heads home. "
        "Marcus is stacking the last folding chairs while our modest studio account sits at five thousand four hundred dollars after rent. "
        "Through the cedar door walks Greg Halvorsen, a polished forty-four-year-old Scottsdale software founder in an expensive cashmere quarter-zip, who just slid a printed forty-five-thousand-dollar retainer check across the espresso counter proposing a six-thousand-dollar-a-head Paradise Valley 'Executive Charisma Retreat' starring me as the viral reformed Vegas coach from Pacific Monthly. "
        "Marcus stops stacking chairs and stares at the check with unmistakable financial hesitation. "
        "I do not touch the pen beside the check. I slide the forty-five-thousand-dollar paper cleanly back across the cedar wood toward Greg and speak evenly to both men: "
        "\"Forty-five thousand dollars would pay this studio rent for two years and put real savings in both my account and Marcus's, Greg, so I am not going to pretend it is nothing. "
        "Here is why I am pushing it back across the wood: six-thousand-dollar Paradise Valley resorts selling 'executive charisma' are just the Mirage penthouse with better upholstery and a cleaner story. "
        "The second I turn my own worst mistake in Rio into a headline costume to charge lonely guys six grand, I am back on the Strip wearing a different suit. "
        "Twelve chairs in daylight at two seventy-five works precisely because nobody in this room is buying an illusion. Take your check back, Greg.\""
    )
    s60 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EVENING",
        "",
        "GREG HALVORSEN (44) stands beside a $45,000 retainer check on the cedar counter as MARCUS watches tightly. Roman slides the check back.",
        "",
        "ROMAN",
        f"Forty-five thousand dollars would pay this studio rent for two years and put real savings in both my account and Marcus's, Greg, so I am not going to pretend it is nothing. Here is why I am pushing it back across the wood: six-thousand-dollar Paradise Valley resorts selling 'executive charisma' are just the Mirage penthouse with better upholstery and a cleaner story. The second I turn my own worst mistake in Rio into a headline costume to charge lonely guys six grand, I am back on the Strip wearing a different suit. Twelve chairs in daylight at two seventy-five works precisely because nobody in this room is buying an illusion. Take your check back, Greg. {sc('W', 'person_or_agent', 'pc_roman', 100, {'location': 'scottsdale_roastery_studio', 'emotional': 'dry_amused_closure -> irreversible_craft_conviction'}, 'Roman rejects a $45,000 luxury charisma-retreat check choosing quiet honest craft over status spectacle')}",
        "",
        "Greg lifts the check between two fingers, coolly irritated.",
        "",
        "GREG HALVORSEN",
        f"Let me make sure I heard you right, Roman. You survived a two-million-read profile, buried a Scottsdale club syndicate, and you are turning down forty-five grand up front plus forty percent of a Paradise Valley weekend because you would rather fold metal chairs for two hundred seventy-five bucks a seat? That is not integrity, that is leaving half a million dollars on a coffee counter while pretending scale is a sin. {sc('M', 'person_or_agent', 'npc_greg_halvorsen', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'smooth_investor_confidence -> baffled_corporate_scorn'}, 'Halvorsen cannot comprehend choosing unscalable human craft over monetized redemption')}",
        "",
        "Greg pockets the check and exits cleanly. Marcus sets his last chair down hard.",
        "",
        "MARCUS",
        f"I am going to be completely honest with you right now, Roman, because we promised no polite lies in here. For ten straight seconds I wanted you to sign that paper. Forty-five grand would have cleared my daughter's braces and kept this room funded through twenty twenty-eight without sweating a single cancellation. {sc('M', 'person_or_agent', 'npc_marcus', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'steady_encouraging_calm -> stung_honest_tension'}, 'Marcus openly admits real financial temptation creating grounded adult friction')}",
        "",
        "Marcus looks across the empty wooden tables, letting out a quiet breath.",
        "",
        "MARCUS",
        f"And five seconds after he walked out that door, I pictured Paul sitting inside some six-thousand-dollar Paradise Valley ballroom listening to guys brag about closing deals, and it made my stomach turn. Damn you for being right on an empty wallet, Halek. Let's sweep the floor and get ready for December's twelve chairs. {sc('M', 'person_or_agent', 'npc_marcus', 50, {'emotional': 'stung_honest_tension -> fierce_unshakeable_partnership', 'social_relational': 'commits_permanently_to_modest_daylight_workshop_craft'}, 'Marcus affirms the modest daylight model after wrestling honestly with the $45,000 loss')}",
    ])
    b60 = {
        "turn_metadata": {
            "beat_id": 60,
            "scene_title": "The Forty-Five-Thousand-Dollar Costume",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2026-11-24T19:00:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 | 7:00 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "12 days 1 hour 50 minutes",
            "calendar_check": "Advances +12d1h50m monotonically from Thursday 2026-11-12T17:10:00Z to Tuesday 2026-11-24T19:00:00Z inside Ray Mendoza's Scottsdale roastery studio.",
            "why_cut_here": "Delivers Season 1's irreversible Thematic Reckoning: Roman turns down $45,000 in easy luxury-retreat money while Marcus openly wrestles with real financial temptation before choosing honest craft beside him.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Greg Halvorsen wants to monetize Roman's viral redemption into a $6,000 luxury retreat; Marcus desperately wants financial relief; Roman refuses to resell Strip status tricks under a cleaner label.",
                    "what_if_they_fail": "Taking $45,000 turns Roman's genuine daylight transformation right back into hollow spectacle and status theater.",
                    "why_now": "Two nights before Thanksgiving, while Roman and Marcus are still running on a thin $5,400 studio margin.",
                },
                "value_charge_flip": "temptation of painless solvency: offered on cedar -> rejected irreversibly in favor of unscalable genuine craft",
                "active_opposition_and_clock": "Thin $5,400 working cushion and real personal bills (Marcus's daughter's braces, Tempe rent) pressing against modest $275 pricing.",
                "someone_behaves_badly": "Marcus bluntly admits he resented Roman for ten full seconds for pushing $45,000 off the counter while real family bills sit waiting.",
            },
            "core_problem": "IS: Modern culture eagerly pays ten times more to package redemption as luxury status theater than to fund quiet, honest human work. SHOULD: Real meaning and mutual agency cannot be scaled into a $6,000 resort costume without destroying the craft itself.",
            "pressure_and_dilemma": "Push away $45,000 while looking your hardworking partner in the eye on a thin bank balance, OR take the cash and watch your real work rot back into Velvet with nicer chairs.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_greg_halvorsen": {
                    "knows": ["Roman rejected $45,000 up front and 40% of a Paradise Valley retreat"],
                    "falsely_believes": ["Roman is simply bad at business and will regret it in three months"],
                    "hides": ["Mild annoyance at wasting a forty-minute drive to Scottsdale"],
                    "must_not_know": ["About Roman's history with Hannah or Nevada Gaming Control"],
                    "nested_tom": ["Greg believes Marcus wanted to take the check and thinks Roman overruled him foolishly."],
                },
                "npc_marcus": {
                    "knows": ["Roman refused $45,000 cleanly on a $5,400 studio account", "He felt real financial envy for ten seconds before realizing Paul would never belong in a $6,000 ballroom"],
                    "falsely_believes": ["The rest of December will simply be quiet local workshops without outside storms"],
                    "hides": ["Deep relief that his partner won't sell out when the real check finally hits the table"],
                    "must_not_know": ["About Tarek's stray warning regarding old 2023 Rio audio tapes"],
                    "nested_tom": ["Marcus believes Roman respected him enough to let him voice the ten-second resentment aloud."],
                },
            },
            "cause_and_effect": "Beat 59 Tarek's exit -> Because Roman chooses modest $275 daylight craft over Greg Halvorsen's $45,000 luxury retreat check, Season 1's thematic verdict locks irreversibly and Marcus commits fully as an equal partner -> Clears Roman to fly north to San Jose and Noe Valley in December.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Applaud immediately and deliver a righteous lecture about money not buying happiness.",
                    "original_chosen_reaction": "Admit plainly that for ten full seconds he wished Roman had signed because $45,000 would have paid for his daughter's braces, then arrive honestly at why the $6,000 ballroom would ruin their work.",
                    "new_light_reframe": "Grounds the thematic choice in real working-class economic weight rather than cheap moralizing.",
                    "voice_fingerprint_check": "Plainspoken partner grit ('cleared my daughter's braces', 'sweating a single cancellation', 'Damn you for being right on an empty wallet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Pushing $45,000 back across the cedar brings zero performance rush—only calm, deep certainty that the old Strip hunger for applause is genuinely dead.",
                    "whole_life_pressure": "Cheaper $98 flight to San Jose booked for December 6 to help Hannah pack Noe Valley boxes.",
                    "sensory_perceptions": {
                        "sight": "Warm pendant light on stacked steel chairs and clean swept concrete.",
                        "hearing": "Heavy cedar door closing behind Greg Halvorsen and Marcus setting the last chair against the brick.",
                        "touch_and_kinesthetics": "Rough warm grain of the cedar espresso counter under his palm.",
                        "smell": "Fresh roasted Ethiopian beans and dry broom dust.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing in the Mirage penthouse six weeks ago charging $4,000 for scripts while hating the sound of his own voice by midnight."],
                    "emotions": {
                        "surface_emotion": "calm_irreversible_resolve",
                        "hidden_underlying_emotion": "quiet_gratitude_that_marcus_told_him_the_unvarnished_truth_instead_of_flattering_him",
                    },
                    "needs": ["Keep building December's twelve-chair circle honestly and fly north to see Dennis, Maya, and Hannah"],
                    "intentions": "Awaiting player move twelve days later on a sunlit San Jose coffee patio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Honest exhaustion over household bills briefly pulled him toward Halvorsen's check before genuine craft pride took back the wheel.",
                    "whole_life_pressure": "Orthodontist payment plan for his daughter due December 1; needs twelve paid seats next Saturday.",
                    "sensory_perceptions": {
                        "sight": "Ten simple wooden tables arranged cleanly in the warm studio glow.",
                        "hearing": "Distant evening traffic along Scottsdale Road.",
                        "touch_and_kinesthetics": "Cold metal folding-chair frame against his fingers.",
                        "smell": "Dark coffee grounds and warm cedar.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Watching Paul laugh at his own rehearsed sentence three weeks ago and seeing nine strangers relax in real time."],
                    "emotions": {
                        "surface_emotion": "fierce_unshakeable_partnership",
                        "hidden_underlying_emotion": "quiet_pride_building_something_real_from_the_ground_up",
                    },
                    "needs": ["Sweep the concrete floor, lock the studio, and fill all twelve chairs cleanly in December"],
                    "intentions": "Grab the push broom and finish closing up with Roman.",
                    "internal_monologue": "Ten seconds I wanted the braces paid off in one signature. Then I remembered why those guys actually come back here every month. Twelve real chairs beats a resort stage every day of the week.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s60},
        "player_handoff": {
            "active_dilemma": "You turned down $45,000 in luxury spectacle money to keep your Phoenix craft honest; twelve days later, you fly north on a $98 weekend ticket to help Hannah pack Noe Valley, stopping first in San Jose to meet Dennis and Maya.",
            "prompt": "Time-skip twelve days to Sunday, Dec 6 at 10:30 AM on a sunlit San Jose coffee patio with Dennis and Maya—where an unexpected message from Miami connects straight back to Tarek's parting warning.",
        },
    }
    beats.append((p60, b60))

    # =========================================================================
    # BEAT 61: Reframing Reveal / Season 2 Hook #1 — The Voice in the Archive
    # (Beat 1 Dennis Callback; plants active Season 2 Trigger #1!)
    # =========================================================================
    p61 = (
        "Time-skip twelve days to Sunday, December 6 at 10:30 AM on a crisp, sunlit San Jose coffee patio before driving north to Noe Valley to help Hannah pack boxes. "
        "Dennis sits relaxed across a weathered redwood table beside Maya, a sharp twenty-eight-year-old hardware test engineer in an olive utility jacket, both laughing easily over ceramic mugs with zero trace of the nervous man who froze on a Vegas barstool six weeks ago. "
        "Before we finish our coffee, Dennis taps a folded three-page printout tucked beneath his saucer, looking suddenly serious. "
        "I set my mug down cleanly and grin once at both of them before pointing at the folded pages: "
        "\"First of all, Dennis, you are sitting here six weeks after Las Vegas not holding your breath like you are defusing luggage, and Maya looks like she hasn't heard a single jealous-girlfriend opener all month. "
        "I would say that clears my conscience on your four thousand dollars. "
        "Now stop smiling at your saucer and slide that folded printout across the redwood, because you did not bring three pages of server logs to Sunday coffee just to talk about speakers.\""
    )
    s61 = "\n".join([
        "EXT. SAN JOSE COFFEE PATIO - MORNING",
        "",
        "Winter sun warms redwood tables. DENNIS sits relaxed beside MAYA (28), a folded printout pinned beneath his saucer.",
        "",
        "ROMAN",
        f"First of all, Dennis, you are sitting here six weeks after Las Vegas not holding your breath like you are defusing luggage, and Maya looks like she hasn't heard a single jealous-girlfriend opener all month. I would say that clears my conscience on your four thousand dollars. Now stop smiling at your saucer and slide that folded printout across the redwood, because you did not bring three pages of server logs to Sunday coffee just to talk about speakers. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'san_jose_coffee_patio'}, 'Roman reunites with Dennis and meets Maya in sunlit San Jose before heading to Noe Valley')}",
        "",
        "Maya flashes Dennis a dry grin.",
        "",
        "MAYA",
        f"He actually did try describing the jealous-girlfriend line once at the swap meet, Roman, and then he laughed so hard he dropped a pair of nineteen-seventy-eight Pioneer tweeters on my boot. Keep the ringless left hand, by the way. Dennis told me you used to wear a chunk of pawn-shop silver the size of a hotel key fob. {sc('M', 'person_or_agent', 'npc_maya', 25, {'location': 'san_jose_coffee_patio', 'emotional': 'wry_grounded_warmth -> sharp_amused_ease'}, 'Maya brings grounded ordinary humor echoing Beat 1 and 2 from complete safety')}",
        "",
        "Dennis slides the folded three-page printout across the redwood.",
        "",
        "DENNIS",
        f"Okay, joke over, read page one. Three nights ago an anonymous whistleblower messaged my public GitHub repo because they noticed my old SMTP spam report on Biscayne Apex. Turns out when Stripe froze Victor Delgado's old mailing account last month, his silent Miami backers at Biscayne Holdings did not shut down. {sc('W', 'object', 'obj_miami_voice_clone_tip', 100, {'spatial_location': 'san_jose_redwood_table', 'functional_or_digital_state': 'whistleblower_printout_exposing_biscayne_ai_voice_clone_app_using_2023_rio_velvet_tapes'}, 'Whistleblower printout exposes Biscayne Holdings training a $199/mo AI coaching app on archived 2023 Velvet tapes')}",
        "",
        "He taps a printed audio waveform on page two.",
        "",
        "DENNIS",
        f"Somebody backed up forty hours of unedited twenty twenty-three and twenty twenty-four Velvet seminar recordings straight off the old Rio hotel AV server, tapes Tarek never even knew Dante copied. Delgado's Miami backers fed your voice and cadence into a synthetic voice-cloning engine and quietly launched a hundred-ninety-nine-dollar monthly app called Velvet Live targeting lonely tech guys in twenty states! {sc('N', 'rule_or_effect', 'trg_s2_ai_voice_clone_funnel', 100, {'name': 'The Synthetic Velvet Clone Funnel', 'targets': ['pc_roman', 'npc_hannah', 'npc_delgado', 'npc_dennis'], 'condition': 'Biscayne Holdings in Miami is quietly operating a $199/month AI voice-cloned coaching subscription app trained on stolen 2023-2024 Velvet seminar audio using Roman synthetic voice and cadence; unless exposed legally and journalistically, the synthetic ghost of Roman old Strip persona exploits thousands of new clients while implicating his real Phoenix practice.', 'exceptions': ['Cannot be resolved through informal Vegas threats because corporate shells sit behind offshore Delaware and Miami processors', 'Requires verifiable audio forensics and independent editorial reporting without breaching Hannah Manhattan firewall'], 'hard_invariants': ['Roman refuses to fight predatory tech scams using old manipulation tricks', 'Hannah must preserve strict Manhattan editorial independence if Pacific Monthly investigates Biscayne Holdings'], 'intensity_driver': 'season_2_hook_live_synthetic_voice_app_scaling_across_20_states', 'cooldown_or_timer_hours': 168.0, 'activation_status': 'active'}, 'Season 2 Hook #1 planted: Biscayne Holdings monetizes stolen 2023-2024 Velvet audio into a $199/mo AI voice-clone funnel', trigger_id='trg_s2_ai_voice_clone_funnel', targets=['pc_roman', 'npc_hannah', 'npc_delgado', 'npc_dennis'])}",
        "",
        "Maya taps the bottom billing line soberly.",
        "",
        "DENNIS",
        f"There is a synthetic version of twenty twenty-four Roman Halek still selling four-thousand-dollar illusions over headphones at two in the morning. Take those three pages up to Noe Valley tonight, Roman, and show Hannah what Miami built out of your ghost. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'proud_unshakeable_clarity -> razor_protective_alliance', 'social_relational': 'hands_roman_whistleblower_evidence_as_trusted_equal'}, 'Dennis delivers the Miami AI-clone dossier stepping up once more as Roman sharpest technical ally')}",
    ])
    b61 = {
        "turn_metadata": {
            "beat_id": 61,
            "scene_title": "The Voice in the Archive",
            "location_id": "loc_san_jose_coffee_patio",
            "in_world_timestamp": "2026-12-06T10:30:00Z",
            "in_world_day_label": "Sunday, Dec 6, 2026 | 10:30 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "11 days 15 hours 30 minutes",
            "calendar_check": "Advances +11d15h30m monotonically from Tuesday 2026-11-24T19:00:00Z to Sunday 2026-12-06T10:30:00Z on a San Jose coffee patio.",
            "why_cut_here": "Pays off Dennis's Beat 1 arc with grounded sunlit joy beside Maya AND plants Season 2's electrifying Hook #1 (trg_s2_ai_voice_clone_funnel): Delgado's Miami backers resurrected Roman's 2023-2024 Strip persona as a $199/month AI voice-cloned coaching app.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dennis wants Roman warned before his synthetic ghost harms thousands of new men; Roman wants to see Dennis thriving and verify what Tarek warned about in Vegas.",
                    "what_if_they_fail": "Biscayne Holdings scales a synthetic version of Roman's worst self across twenty states, profiting off loneliness while tainting his real Phoenix practice.",
                    "why_now": "An anonymous former Biscayne billing analyst sent Dennis the waveform proof three nights ago right as Hannah prepares to move to Manhattan.",
                },
                "value_charge_flip": "warm sunlit reunion: settled -> reframed into a sharper modern Season 2 threat using Roman's own archived voice",
                "active_opposition_and_clock": "Biscayne Holdings' synthetic $199/month 'Velvet Live' app scaling silently across 20 states; Hannah's Manhattan move three weeks away.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Even after Roman walked away from the Strip forever, his archived 2023-2024 persona has been weaponized into a scalable AI subscription trap. SHOULD: Confronting your past means not letting corporate ghosts resell the armor you already burned.",
            "pressure_and_dilemma": "Carry this explosive dossier up to Noe Valley knowing it could become Hannah's first major Manhattan investigation—retesting their brand-new ethics boundaries across 3,000 miles.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Newly planted Season 2 trigger linking Tarek's Beat 59 Rio audio warning directly to Biscayne Holdings' synthetic voice-clone funnel.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Biscayne Holdings built a $199/mo AI voice-clone app trained on stolen 2023-2024 Velvet seminar audio", "He passed the three-page whistleblower dossier directly to Roman"],
                    "falsely_believes": ["Hannah can simply jump straight onto the story alongside Roman in January"],
                    "hides": ["Genuine quiet pride seeing how far both he and Roman have traveled since the Mirage bar"],
                    "must_not_know": ["How strict Claire's Manhattan editorial conflict rules will be once Hannah starts Jan 2"],
                    "nested_tom": ["Dennis believes Roman knows he will help trace Biscayne's servers whenever asked."],
                },
                "npc_maya": {
                    "knows": ["Dennis finally found his real voice and Roman helped without charging tricks", "Biscayne Holdings is cloning Roman's voice commercially"],
                    "falsely_believes": ["A quick cease-and-desist letter will shut down an unlicensed voice-clone app cleanly"],
                    "hides": ["Quiet protective amusement watching Dennis operate like a forensic analyst over Sunday coffee"],
                    "must_not_know": ["About Dante's Clark County bribery referral or Claire Bennett"],
                    "nested_tom": ["Maya believes Dennis thinks Roman is still carrying too much guilt over four thousand dollars."],
                },
            },
            "cause_and_effect": "Beat 59 Tarek's Rio audio warning + Beat 60 craft conviction -> Because Dennis forwards an anonymous Miami whistleblower's proof that Biscayne Holdings cloned Roman's 2023-2024 voice into a $199/mo app, trg_s2_ai_voice_clone_funnel ignites Season 2 -> Roman carries the printout straight up to Hannah's moving boxes in Noe Valley.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Gush over Roman as the wise guru who saved Dennis's love life.",
                    "original_chosen_reaction": "Tease Dennis lightly about dropping vintage 1978 Pioneer tweeters on her boot while joking about Roman's abandoned pawn-shop silver ring.",
                    "new_light_reframe": "Grounds Dennis's happy ending in real, funny adult warmth rather than hero worship.",
                    "voice_fingerprint_check": "Dry hardware-engineer partner wit ('nineteen-seventy-eight Pioneer tweeters', 'chunk of pawn-shop silver').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing his 2024 Strip voice literally cloned into a $199/month ghost hits with sharp ironic clarity—yet zero panic, only clean resolve to hand the paper straight to Hannah without hiding a single line.",
                    "whole_life_pressure": "Driving north on I-280 to Noe Valley to help Hannah tape moving boxes before her Brooklyn move.",
                    "sensory_perceptions": {
                        "sight": "Waveform spikes and 'VELVET LIVE — $199/MO' printed stark in black ink across white paper in the morning sun.",
                        "hearing": "Sycamore leaves rustling over quiet patio espresso clatter and Maya's warm laugh.",
                        "touch_and_kinesthetics": "Crisp folded printout tucked inside his jacket pocket.",
                        "smell": "Fresh roasted coffee and damp Bay Area eucalyptus.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": ["Tarek dropping his keys in Sahara Avenue warning that Dante wasn't the only one archiving 2023 Rio audio."],
                    "emotions": {
                        "surface_emotion": "composed_wry_alertness",
                        "hidden_underlying_emotion": "deep_satisfaction_seeing_dennis_free_paired_with_sharp_focus_on_miami_ghost",
                    },
                    "needs": ["Bring the dossier openly to Hannah in Noe Valley and settle their honest bi-coastal adult terms"],
                    "intentions": "Awaiting player move in Hannah's Noe Valley apartment.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Helping Roman uncover Biscayne's voice-clone scam feels like closing the circle completely as equals.",
                    "whole_life_pressure": "Helping Maya calibrate her home turntable preamp at 1:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Roman tucking the three folded pages away calmly without a flicker of Vegas bluster.",
                        "hearing": "Maya's amused chuckle beside his shoulder.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady in his palm.",
                        "smell": "Cedar patio tables and espresso.",
                        "taste": "Oat latte.",
                    },
                    "triggered_memories": ["Retreating up the Mirage lounge stairs in Beat 1 clutching a flat club soda."],
                    "emotions": {
                        "surface_emotion": "razor_protective_alliance",
                        "hidden_underlying_emotion": "quiet_joy_standing_in_daylight_as_his_own_man",
                    },
                    "needs": ["Make sure Roman has clean technical proof before Miami scales the app further"],
                    "intentions": "Enjoy the rest of Sunday morning with Maya after seeing Roman off.",
                    "internal_monologue": "Six weeks ago I paid four grand to memorize a fake friend with a jealous girlfriend. Now a guy in Miami is trying to clone the old Roman on a server—and the real Roman is driving up 280 to tape moving boxes.",
                },
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Protective skepticism toward any former pickup coach melts quickly seeing how unpretentious and quiet Roman actually is.",
                    "whole_life_pressure": "Afternoon audio test bench setup back at her apartment.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight across the redwood table.",
                        "hearing": "Low hum of San Jose Sunday traffic.",
                        "touch_and_kinesthetics": "Warm jacket cuffs resting on the wood.",
                        "smell": "Espresso and crisp citrus.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Dennis dropping two heavy vintage speakers on her steel-toe boot while laughing at himself."],
                    "emotions": {
                        "surface_emotion": "sharp_amused_ease",
                        "hidden_underlying_emotion": "quiet_respect_for_both_men_at_the_table",
                    },
                    "needs": ["Keep Dennis grounded while letting him help his friend cleanly"],
                    "intentions": "Finish her coffee and head home with Dennis.",
                    "internal_monologue": "Expected a slick Vegas operator; got a quiet guy who didn't blink once at three pages of voice-clone fraud. No wonder Dennis actually trusts him.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s61},
        "player_handoff": {
            "active_dilemma": "Dennis just handed you whistleblower proof of Biscayne Holdings' $199/month AI voice-clone app using your stolen 2023-2024 Velvet audio (trg_s2_ai_voice_clone_funnel). Six days later, Hannah's Noe Valley apartment is stacked with Manhattan moving boxes.",
            "prompt": "Time-skip six days to Saturday, Dec 12 at 6:40 PM inside Hannah's box-lined Noe Valley apartment to confront her deepest fear about Manhattan distance, lay down real bi-coastal calendar terms, and hand over Dennis's Miami printout cleanly.",
        },
    }
    beats.append((p61, b61))

    # =========================================================================
    # BEAT 62: Denouement / Relational Pact — Boxes in Noe Valley
    # (Plants active Season 2 Trigger #2: trg_s2_bicoastal_firewall_pact!)
    # =========================================================================
    p62 = (
        "Time-skip six days to Saturday, December 12 at 6:40 PM inside Hannah's Noe Valley living room, where rain taps softly against the bay window and twenty taped cardboard moving boxes line the baseboards beside her signed Crown Heights Brooklyn sublease. "
        "We just finished taping her bookshelves with packing tape and two mugs of hot tea sit on top of an upside-down crate. "
        "Hannah stares at the printed Brooklyn lease for a quiet beat, clearly holding back the hardest fear she has carried since November first. "
        "I set Dennis's folded three-page Miami printout flat beside her lease without sliding it into her press bag, lean back against the doorframe so she has full space, and meet her straight: "
        "\"Say the hard thing out loud, Hannah, do not pack it into a box for Brooklyn. "
        "Here is my half first: I am not asking you to dim West Twenty-Third Street by a single watt, and I am not lying to you that three thousand miles is effortless. "
        "I have our January through March calendar blocked for fixed bi-monthly weeks east and west, zero vague promises, and we tell each other the exact day if the distance starts turning us into polite strangers. "
        "And before movers show up next week, read those three pages from Dennis beside your lease, because Victor Delgado's Miami backers just built an AI voice-clone app out of my old twenty twenty-three Rio tapes.\""
    )
    s62 = "\n".join([
        "INT. HANNAH'S NOE VALLEY APARTMENT - EVENING",
        "",
        "Rain taps the bay window beside twenty moving boxes, HANNAH's Brooklyn sublease, and Dennis's printout.",
        "",
        "ROMAN",
        f"Say the hard thing out loud, Hannah, do not pack it into a box for Brooklyn. Here is my half first: I am not asking you to dim West Twenty-Third Street by a single watt, and I am not lying to you that three thousand miles is effortless. I have our January through March calendar blocked for fixed bi-monthly weeks east and west, zero vague promises, and we tell each other the exact day if the distance starts turning us into polite strangers. And before movers show up next week, read those three pages from Dennis beside your lease, because Victor Delgado's Miami backers just built an AI voice-clone app out of my old twenty twenty-three Rio tapes. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'noe_valley_apartment', 'emotional': 'composed_wry_alertness -> steady_committed_transparency'}, 'Roman puts concrete bi-coastal calendar math and Dennis Miami dossier cleanly on the table')}",
        "",
        "Hannah sets down her tape gun, letting out a quiet, vulnerable laugh.",
        "",
        "HANNAH",
        f"You really did learn how to skip the sales pitch, didn't you? Fine, here is the ugly fear I have been carrying since Sky Harbor: I start twelve-hour investigative days in Manhattan January second, you build twelve-chair workshops in Phoenix, and by April we are two tired people making polite ten-minute Sunday calls until somebody blinks first. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'noe_valley_apartment', 'emotional': 'crisp_triumphant_command -> raw_vulnerable_realism'}, 'Hannah voices her real fear that 3,000 miles of career intensity could erode them quietly')}",
        "",
        "She picks up Dennis's printout, scanning the billing screenshot sharply.",
        "",
        "HANNAH",
        "Wait a second. A hundred and ninety-nine dollars a month using cloned twenty twenty-three Rio seminar audio routed through Biscayne Holdings? That is wire fraud, right-of-publicity theft, and synthetic consumer deception across twenty states. Claire is going to put that straight on my January investigative board the second an independent tip hits New York.",
        "",
        "She rests her palm firmly over both the Brooklyn lease and the Miami paper.",
        "",
        "HANNAH",
        f"So we draw the new rule right here on top of my moving boxes, Roman. Fixed bi-monthly weeks between Phoenix and Brooklyn, zero pretending distance is painless, and if Manhattan opens a formal investigation into Biscayne's AI voice funnel in Q-one, you stay strictly an on-record witness with zero private editorial leaks between us. Same daylight honesty across three thousand miles. Do we have a deal? {sc('N', 'rule_or_effect', 'trg_s2_bicoastal_firewall_pact', 100, {'name': 'The Bi-Coastal Daylight Pact', 'targets': ['pc_roman', 'npc_hannah', 'npc_claire'], 'condition': 'Across Phoenix and Manhattan starting January 2, Roman and Hannah commit to fixed bi-monthly shared weeks and brutal honesty if distance begins eroding trust, while enforcing a strict editorial firewall if Hannah Manhattan lead desk formally investigates Biscayne Holdings AI voice-clone funnel (Roman remains strictly on-record witness with zero back-channel editorial bleed).', 'exceptions': ['Suspends editorial wall only if Roman is not a subject or source on a given Pacific Monthly story', 'Breaks immediately if either hides real doubt behind polite distance or sacrifices their core craft out of guilt'], 'hard_invariants': ['Neither adult asks the other to shrink their craft', 'Claire Bennett retains full institutional oversight of Manhattan investigative ethics'], 'intensity_driver': 'season_2_hook_live_3000_mile_adult_pact_and_editorial_firewall_armed', 'cooldown_or_timer_hours': 336.0, 'activation_status': 'active'}, 'Season 2 Hook #2 planted: Roman and Hannah forge a grounded bi-coastal adult pact and Q1 Manhattan editorial firewall', trigger_id='trg_s2_bicoastal_firewall_pact', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "Hannah lifts her steaming tea mug across the cardboard crate, steady and unafraid.",
    ])
    b62 = {
        "turn_metadata": {
            "beat_id": 62,
            "scene_title": "Boxes in Noe Valley",
            "location_id": "loc_noe_valley_apartment",
            "in_world_timestamp": "2026-12-12T18:40:00Z",
            "in_world_day_label": "Saturday, Dec 12, 2026 | 6:40 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "6 days 8 hours 10 minutes",
            "calendar_check": "Advances +6d8h10m monotonically from Sunday 2026-12-06T10:30:00Z to Saturday 2026-12-12T18:40:00Z inside Hannah's Noe Valley apartment.",
            "why_cut_here": "Delivers Season 1's Relational Cost & Truth verdict without erasing geography, planting Season 2 Trigger #2 (trg_s2_bicoastal_firewall_pact) right across Hannah's Brooklyn sublease and Dennis's Miami AI-clone dossier.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both adults want a real future across 3,000 miles without dishonest reassurance or sacrificing Manhattan/Phoenix craft.",
                    "what_if_they_fail": "Vague promises collapse into quiet resentment by April, or sloppy coordination compromises Hannah's first major Manhattan story.",
                    "why_now": "Movers arrive next week for Crown Heights and Dennis's Miami AI-voice dossier just dropped straight into Q1.",
                },
                "value_charge_flip": "unspoken dread of Manhattan distance: hidden -> named aloud and converted into an explicit adult pact and Season 2 firewall",
                "active_opposition_and_clock": "Crown Heights move in ten days; Jan 2 Manhattan start; Biscayne Holdings' AI voice-clone funnel scaling silently.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Three thousand miles and a Manhattan investigative desk create genuine relational and ethical friction that romantic platitudes cannot fix. SHOULD: Adult partnership names the real cost up front and builds explicit rules that honor both love and craft.",
            "pressure_and_dilemma": "Commit to concrete bi-monthly travel math and a fresh Manhattan editorial firewall without ever flinching from the distance.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Hannah instantly recognizes Biscayne Holdings' cloned-voice wire fraud as a major Q1 Manhattan investigative target, colliding directly with their personal relationship.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Newly planted Season 2 adult pact reconciling bi-coastal partnership with strict Manhattan editorial integrity.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["She signed a Crown Heights Brooklyn sublease starting late December", "Roman blocked concrete bi-monthly Jan-Mar weeks", "Biscayne Holdings is running a $199/mo AI voice-clone app using 2023 Rio audio"],
                    "falsely_believes": ["Claire won't hear anything about the Miami AI-clone outfit until January"],
                    "hides": ["Fierce relief hearing Roman put concrete calendar dates down instead of vague reassurance"],
                    "must_not_know": ["That an independent consumer-fraud tip on the Miami app will hit Claire's New York desk on December 20"],
                    "nested_tom": ["Hannah believes Roman knows she drew the Q1 firewall specifically so neither of them ever loses respect for the other."],
                },
            },
            "cause_and_effect": "Beat 61 Miami AI-clone reveal -> Because Roman pairs concrete bi-coastal calendar dates with Dennis's dossier in Noe Valley, Hannah voices her real distance fear and codifies trg_s2_bicoastal_firewall_pact -> Sets up the final Phoenix craft verdict and closing HBO Season 1 curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Declare love conquers all distance effortlessly and toss the Miami printout aside.",
                    "original_chosen_reaction": "Name bluntly that twelve-hour Manhattan days could turn them into polite ten-minute Sunday callers by April, then lock concrete bi-monthly weeks AND an explicit Q1 editorial firewall on top of her moving boxes.",
                    "new_light_reframe": "Makes their bond genuinely durable because it is engineered for reality instead of fantasy.",
                    "voice_fingerprint_check": "Sharp investigative pragmatism ('polite ten-minute Sunday calls', 'synthetic consumer deception', 'Same daylight honesty across three thousand miles').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing her draw a fresh ethical boundary across cardboard moving boxes feels strangely thrilling—proof they are building something sharp and real, not coasting on nostalgia.",
                    "whole_life_pressure": "Flies back to Phoenix tomorrow night for December's twelve-chair studio session before meeting Hannah one final evening before her Brooklyn flight.",
                    "sensory_perceptions": {
                        "sight": "Coastal rain sliding down the dark windowpanes; twenty neat cardboard boxes and two steaming tea mugs.",
                        "hearing": "Rain tapping glass and the soft hum of the San Francisco radiator.",
                        "touch_and_kinesthetics": "Warm drywall doorframe resting against his shoulder.",
                        "smell": "Cardboard packing tape, wet eucalyptus, and mint tea.",
                        "taste": "Hot peppermint tea.",
                    },
                    "triggered_memories": ["Standing in this same apartment six weeks earlier soaked in guilt over forty seconds of silence—now standing clean with nothing hidden."],
                    "emotions": {
                        "surface_emotion": "steady_committed_transparency",
                        "hidden_underlying_emotion": "quiet_deep_love_grounded_in_total_respect",
                    },
                    "needs": ["Finish December's Scottsdale studio cleanly and share one last unhurried west-coast evening before she flies to Brooklyn"],
                    "intentions": "Awaiting player move one week later in Scottsdale.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Naming the April fear aloud immediately shrinks its power; the Miami AI-clone dossier sparks pure investigative electricity.",
                    "whole_life_pressure": "Movers booked for December 22; spending December 20 evening in Phoenix on her way east for one quiet dinner before flying to JFK.",
                    "sensory_perceptions": {
                        "sight": "Roman leaning easily in the doorway with zero armor, watching her claim both Brooklyn and the Miami story.",
                        "hearing": "Steady San Francisco rain against the bay window.",
                        "touch_and_kinesthetics": "Smooth signed Brooklyn sublease under her left palm.",
                        "smell": "Mint tea and fresh cardboard.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Claire Bennett telling her on the Manhattan screen that ethics discipline is what built her career."],
                    "emotions": {
                        "surface_emotion": "raw_vulnerable_realism",
                        "hidden_underlying_emotion": "electric_joy_realizing_she_does_not_have_to_choose_between_her_work_and_this_man",
                    },
                    "needs": ["Pack the last kitchen boxes, spend Sunday Dec 20 cleanly with Roman, and land in Brooklyn ready for Jan 2"],
                    "intentions": "Clink tea mugs over the cardboard crate and seal their bi-coastal pact.",
                    "internal_monologue": "Bi-monthly weeks on paper, zero polite lies, and a synthetic voice-clone fraud waiting for West Twenty-Third Street in January. Honestly? I wouldn't trade this mess for anyone else's easy life.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s62},
        "player_handoff": {
            "active_dilemma": "You and Hannah forged a grounded bi-coastal adult pact and Q1 editorial firewall in Noe Valley; seven days later, December's twelve-chair Scottsdale studio closes out your first solvent month in daylight.",
            "prompt": "Time-skip seven days to Saturday, Dec 19 at 2:15 PM inside Ray Mendoza's sun-filled Scottsdale roastery studio as December's twelve attendees wrap up, Ray hands you the honest ledger, and Marcus delivers a surprise note from Denver.",
        },
    }
    beats.append((p62, b62))

    # =========================================================================
    # BEAT 63: Denouement / Craft Verdict — Twelve Chairs, Zero Scripts
    # (Honest solvency + Beat 13 Gavin $4,000 refund callback!)
    # =========================================================================
    p63 = (
        "Time-skip seven days to Saturday, December 19 at 2:15 PM inside Ray Mendoza's sun-drenched Scottsdale roastery studio as all twelve attendees wrap up our December Saturday workshop, engineers, a widower ER nurse, a quiet architect, and returning aerospace technician Paul laughing easily around the espresso counter without a single rehearsed line in the room. "
        "Ray Mendoza slides a plain single-page December studio ledger across the cedar bar beside Marcus, who is holding open a crisp two-line email on his phone with a wide, understated grin. "
        "I set my marker down beside the blank whiteboard, pick up Ray's plain ledger sheet cleanly, and look across at both men: "
        "\"Twelve chairs full, zero scripts on the board, and nobody checked their phone once for three straight hours. "
        "Give me the real bottom line on this sheet, Ray, rent paid and zero magic tricks, and Marcus, stop grinning at your screen and tell me who just signed onto January's waitlist from out of state.\""
    )
    s63 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "December sun fills twelve wooden chairs. PAUL waves by the espresso bar while RAY MENDOZA lays a ledger beside MARCUS's phone.",
        "",
        "ROMAN",
        f"Twelve chairs full, zero scripts on the board, and nobody checked their phone once for three straight hours. Give me the real bottom line on this sheet, Ray, rent paid and zero magic tricks, and Marcus, stop grinning at your screen and tell me who just signed onto January's waitlist from out of state. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_studio', 'emotional': 'steady_committed_transparency -> quiet_craft_fulfillment'}, 'Roman reviews his first fully solvent honest December studio ledger')}",
        "",
        "Ray taps the ink column cleanly.",
        "",
        "RAY MENDOZA",
        f"Twelve paid seats at two seventy-five equals thirty-three hundred gross. Studio rent cleared, espresso tab cleared, Marcus split cleared, and nine paid deposits already sitting in escrow for January's room with zero debt on the books. Not penthouse money, Roman, never will be. Just an honest roof, a real paycheck, and twelve grown men walking out onto Scottsdale Road talking like themselves instead of reciting index cards. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 100, {'cohesion': 'twelve_full_chairs_and_nine_person_january_waitlist_zero_scripts', 'resources': 'solvent_honest_monthly_practice_zero_debt_rent_cleared'}, 'Phoenix daylight communication practice reaches honest debt-free solvency at twelve full chairs plus January waitlist')}",
        "",
        "Paul raises his paper cup from the cedar doorway.",
        "",
        "PAUL",
        "See you third Saturday in January, Roman! Tell Marcus I'm bringing my brother-in-law if a waitlist seat opens up, because he saw how much calmer I was at Thanksgiving without rehearsing every sentence in my head.",
        "",
        "Marcus tilts his phone cleanly toward Roman.",
        "",
        "MARCUS",
        f"And speaking of brothers, read what just landed from Denver at one-forty. 'Roman: read section three in Pacific Monthly, still glad I took my four-thousand-dollar cashier's check back at the Annex. Put my younger brother Kyle on your January Phoenix waitlist anyway, because you didn't flinch when you handed back the check. Best, Gavin.' Tell Greg Halvorsen to keep his forty-five-grand resort ballroom and his executive charisma pitch. {sc('M', 'person_or_agent', 'npc_gavin', 50, {'location': 'denver_colorado', 'emotional': 'unsentimental_closure -> dry_earned_respect', 'social_relational': 'refers_younger_brother_to_roman_january_daylight_waitlist'}, 'Beat 13 refund student Gavin sends an unsentimental Denver referral validating Roman daylight craft')}",
        "",
        "Ray wipes the cedar counter cleanly.",
        "",
        "RAY MENDOZA",
        f"A guy you refunded four grand in Vegas just sent his own brother to a two-seventy-five coffee shop in Scottsdale, and nine more already put down deposits for next month. Go wash the whiteboard ink off your hands, Halek. Hannah's plane gets in from San Francisco at six, and tomorrow she flies east for New York, so do not keep her waiting on my account. {sc('M', 'person_or_agent', 'npc_ray_mendoza', 25, {'emotional': 'dry_earned_respect -> quiet_settled_pride'}, 'Ray Mendoza celebrates the honest studio milestone before sending Roman off to Hannah')}",
    ])
    b63 = {
        "turn_metadata": {
            "beat_id": 63,
            "scene_title": "Twelve Chairs, Zero Scripts",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2026-12-19T14:15:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 | 2:15 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "6 days 19 hours 35 minutes",
            "calendar_check": "Advances +6d19h35m monotonically from Saturday 2026-12-12T18:40:00Z to Saturday 2026-12-19T14:15:00Z inside Ray Mendoza's Scottsdale roastery studio.",
            "why_cut_here": "Seals the honest solvency verdict of Roman's daylight practice with a razor-sharp Beat 13 callback—Gavin referring his younger brother from Denver—right before Hannah arrives for one final Sunday evening before Manhattan.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable honest solvency without Strip illusions; Ray and Marcus want to celebrate the real ledger and Gavin's earned referral.",
                    "what_if_they_fail": "If honest craft couldn't pay basic rent, Tarek's cynicism would have won the season's argument.",
                    "why_now": "December's workshop just filled all twelve chairs with a nine-person January waitlist on the eve of Hannah's final west-coast night.",
                },
                "value_charge_flip": "fragile post-publication survival: uncertain -> modest, debt-free, self-sustaining craft validated by Beat 13's Gavin",
                "active_opposition_and_clock": "Hannah flies to Brooklyn Monday morning for Jan 2 Manhattan start; Biscayne Holdings' AI voice-clone funnel still running quietly in Miami.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Quiet, unscalable honesty never buys a Vegas penthouse, yet it builds durable solvency and word-of-mouth trust that survives even a two-million-read expose. SHOULD: Real craft stands on plain numbers and genuine human respect.",
            "pressure_and_dilemma": "Close out the December studio cleanly and step into one final understated west-coast evening with Hannah tomorrow night before Manhattan begins.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Remains active offscreen in Miami as Roman's real twelve-chair practice stabilizes cleanly.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Governs tomorrow evening's final west-coast dinner before Hannah boards for Brooklyn and January 2.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Twelve paid seats at $275 cleared rent, split, and espresso with nine January deposits waiting", "Gavin referred his brother from Denver", "Hannah arrives from SF before moving to New York"],
                    "falsely_believes": ["Roman's old Miami enemies are completely out of his life forever"],
                    "hides": ["Quiet fatherly pride watching a man rebuild honestly inside his roastery"],
                    "must_not_know": ["About Biscayne Holdings' synthetic AI voice-clone app"],
                    "nested_tom": ["Ray believes Marcus knows turning down Greg Halvorsen's $45,000 check saved this room's soul."],
                },
                "npc_gavin": {
                    "knows": ["Roman left his Rio quote unfiltered in Pacific Monthly and refunded $4,000 without flinching in Beat 13"],
                    "falsely_believes": ["His short Denver email is just a casual practical referral"],
                    "hides": ["Genuine quiet respect that Roman proved himself outside Vegas"],
                    "must_not_know": ["About Hannah, Dante's NGC-26-4092 revocation, or Miami"],
                    "nested_tom": ["Gavin believes Roman will appreciate directness more than flattery."],
                },
            },
            "cause_and_effect": "Beat 60 $45k refusal + Beat 62 Noe Valley pact -> Because Roman held firm on modest honest work, December's twelve chairs reach debt-free solvency and earn Gavin's unsentimental Denver referral -> Sets the stage for Beat 64's unforgettable Season 1 closing curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gavin",
                    "obvious_cliche_reaction": "Send a tearful testimonial calling Roman a life-changing mentor.",
                    "original_chosen_reaction": "Send a crisp, unsentimental two-line Denver email noting he is still glad he took his $4,000 check back—and putting his younger brother on January's waitlist precisely because Roman didn't flinch.",
                    "new_light_reframe": "Pays off Beat 13's painful $4,000 refund with authentic HBO restraint.",
                    "voice_fingerprint_check": "Pure Gavin pragmatism ('still glad I took my four-thousand-dollar cashier's check back', 'didn't flinch when you handed back the check').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Reading Gavin's two dry lines from Denver lands with quiet, grounded fullness—zero applause needed, just proof the craft works.",
                    "whole_life_pressure": "Picking Hannah up at 6:00 PM; tomorrow evening is their last quiet west-coast night before her Brooklyn move.",
                    "sensory_perceptions": {
                        "sight": "Clean handwritten numbers on Ray's ledger page gleaming in bright December sunlight.",
                        "hearing": "Paul's easy farewell at the cedar door and soft clink of ceramic cups.",
                        "touch_and_kinesthetics": "Chalky dry-erase ink dusting his right fingertips.",
                        "smell": "Fresh roasted beans and sunlit cedar.",
                        "taste": "Warm black coffee.",
                    },
                    "triggered_memories": ["Handing Gavin a $4,000 cashier's check inside Suite 1408 in Beat 13 thinking he might be watching his entire livelihood disappear."],
                    "emotions": {
                        "surface_emotion": "quiet_craft_fulfillment",
                        "hidden_underlying_emotion": "deep_settled_peace_ready_for_one_last_evening_before_manhattan",
                    },
                    "needs": ["Meet Hannah tomorrow evening at a quiet walnut bar before she boards east for New York"],
                    "intentions": "Awaiting player move for the Season 1 Finale closing curtain.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in backing Roman on a raw SMTP header back in October now sits proven in plain ink.",
                    "whole_life_pressure": "Afternoon roast batch cooling in the back hopper.",
                    "sensory_perceptions": {
                        "sight": "Twelve neat chairs standing empty in winter sun.",
                        "hearing": "Soft hum of the coffee roaster cooling fan.",
                        "touch_and_kinesthetics": "Warm damp linen bar towel in his hand.",
                        "smell": "Dark roasted espresso and citrus peel.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Standing behind this same counter November 1 watching Roman refund $900 out of his last $2,800 without blinking."],
                    "emotions": {
                        "surface_emotion": "quiet_settled_pride",
                        "hidden_underlying_emotion": "genuine_warmth_for_roman_and_marcus",
                    },
                    "needs": ["Close out the roastery books cleanly before Sunday"],
                    "intentions": "Send Roman off early to pick up Hannah.",
                    "internal_monologue": "Not penthouse money, and it's cleaner than any dollar ever made on Las Vegas Boulevard. Good luck in New York, kid.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Gavin's Denver email validates every ounce of grit it took to walk past Halvorsen's $45,000 check.",
                    "whole_life_pressure": "Picking his daughter up from soccer practice at 3:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Roman's genuine quiet smile reading Gavin's two lines.",
                        "hearing": "Ray wiping down the espresso steam wand.",
                        "touch_and_kinesthetics": "Warm phone screen in his palm.",
                        "smell": "Roasted coffee and clean cedar.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Admitting ten seconds of resentment over Halvorsen's check three weeks ago—now completely glad Roman pushed it back."],
                    "emotions": {
                        "surface_emotion": "warm_understated_triumph",
                        "hidden_underlying_emotion": "deep_steadiness_about_january_and_beyond",
                    },
                    "needs": ["Lock January's nine waitlist deposits and head to soccer practice"],
                    "intentions": "Log Kyle's name onto January's sheet before heading out.",
                    "internal_monologue": "Twelve chairs full, rent paid, and a four-thousand-dollar refund just turned into a brother referral. Tell Halvorsen to keep his ballroom.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s63},
        "player_handoff": {
            "active_dilemma": "Your Phoenix practice is debt-free and full at twelve chairs, Gavin's refund came full circle, and tomorrow evening is your final west-coast night with Hannah before she flies east to Manhattan.",
            "prompt": "Step into Beat 64—the Season 1 Final Curtain—at Sunday, Dec 20, 7:50 PM inside a quiet Phoenix neighborhood walnut bar that visually echoes Beat 1 and 2 with complete earned transformation.",
        },
    }
    beats.append((p63, b63))

    # =========================================================================
    # BEAT 64: Final Curtain Image — No Ring on the Rail
    # (Understated HBO Season 1 Closing Scene echoing Beats 1-2;
    #  Season 2 live fuse pings gently from Claire's Manhattan desk!)
    # =========================================================================
    p64 = (
        "Time-skip one day and five hours and thirty-five minutes to Sunday, December 20 at 7:50 PM inside a quiet neighborhood walnut bar in Phoenix, our final evening before Hannah's early-morning flight to Brooklyn and her January second desk on West Twenty-Third Street. "
        "Warm brass lamps pool low amber light across dark wood, with no blackjack pit behind us, no terrace rail twenty feet above, no velvet rope, and no students keeping score. "
        "Hannah sits beside me on a worn leather stool with a cold seltzer with lemon and her capped felt-tip pen resting flat beside a plain folded cocktail napkin, while my left hand rests open and ringless on the walnut beside a neat rye I have barely touched. "
        "Across the dim room, a nervous twenty-something man tries a painfully stiff memorized opener on a woman at a corner table, freezes when she smiles gently, exhales, laughs at himself, and simply asks an honest question, and she leans right in. "
        "I catch Hannah watching the exact same table, lift my glass an inch off the coaster without checking my watch once, and speak low and wry: "
        "\"No blackjack pit, no velvet rope, no prime rib at Carbone, and I did not glance at my watch once in forty minutes. "
        "Look over at that corner table, Hannah: he just threw away page forty-two in thirty seconds flat and didn't even have to pay four grand for the privilege. "
        "Your Brooklyn flight boards at seven a.m., so give me your honest last verdict on the night before Manhattan calls you back on the clock.\""
    )
    s64 = "\n".join([
        "INT. NEIGHBORHOOD WALNUT BAR - NIGHT",
        "",
        "Brass lamps warm dark walnut. HANNAH sits beside Roman with lemon seltzer and a capped pen on a napkin while a nervous young man drops a stiff opener nearby.",
        "",
        "ROMAN",
        f"No blackjack pit, no velvet rope, no prime rib at Carbone, and I did not glance at my watch once in forty minutes. Look over at that corner table, Hannah: he just threw away page forty-two in thirty seconds flat and didn't even have to pay four grand for the privilege. Your Brooklyn flight boards at seven a.m., so give me your honest last verdict on the night before Manhattan calls you back on the clock. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'phoenix_neighborhood_walnut_bar', 'emotional': 'quiet_craft_fulfillment -> serene_unperformed_presence'}, 'Roman echoes Beat 1 and 2 at a quiet walnut bar stripped of every Vegas costume and watch-glance')}",
        "",
        "Hannah glances down at Roman's empty left hand, smiling warmly.",
        "",
        "HANNAH",
        f"Zero watch-glance, zero hammered silver key fob, zero four-thousand-dollar handbook. Took you five years in Las Vegas and a two-million-read expose to catch up with a kid in a flannel shirt on Central Avenue. Honestly? Best story I ever got put on probation for, and the only interview subject who ever made me glad I stayed past midnight instead of catching my cab back to McCarran. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'phoenix_neighborhood_walnut_bar', 'emotional': 'raw_vulnerable_realism -> luminous_grounded_certainty', 'social_relational': 'enters_manhattan_chapter_in_earned_equal_adult_partnership_with_roman'}, 'Hannah delivers an understated full-circle verdict echoing Beat 2 with complete earned warmth')}",
        "",
        "Her phone lights silently with a text from CLAIRE BENNETT.",
        "",
        "HANNAH",
        f"Well, Halek, read Claire's timing: 'Preliminary NY consumer tip landed on unlicensed Miami voice-clone app using archived NV seminar audio. Save it for Jan 2 desk.' Looks like your twenty twenty-four Miami ghost just knocked on West Twenty-Third Street twelve days early. And under our Noe Valley pact, you do not ask me a single question about Claire's source until I put you formally on the record in January, no matter how curious you get. {sc('N', 'rule_or_effect', 'trg_s2_ai_voice_clone_funnel', 50, {'activation_status': 'active -> firing', 'intensity_level': 'claire_bennett_receives_independent_ny_consumer_tip_on_miami_voice_clone_app_for_jan_2_desk'}, 'Season 2 fuse lights gently as Claire alerts Hannah to an independent NY tip on Biscayne voice-clone app', trigger_id='trg_s2_ai_voice_clone_funnel', targets=['pc_roman', 'npc_hannah', 'npc_delgado', 'npc_dennis'])}",
        "",
        "She turns her phone face-down atop the folded napkin.",
        "",
        "HANNAH",
        f"Manhattan starts January second, Roman, and Brooklyn waits for me at seven a.m. Tonight I am still buying my own seltzer, you are still flying without instruments, and neither of us has to pretend a single thing or perform for a single room. Come on, finish your drink and walk me outside before I miss my alarm. {sc('N', 'rule_or_effect', 'trg_s2_bicoastal_firewall_pact', 25, {'activation_status': 'active -> firing', 'intensity_level': 'hannah_turns_phone_facedown_honoring_both_jan_2_manhattan_firewall_and_unperformed_present'}, 'Hannah honors The Bi-Coastal Daylight Pact setting Manhattan cleanly aside until Jan 2 while clinking glasses with Roman', trigger_id='trg_s2_bicoastal_firewall_pact', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "She clinks her glass against his on the dark walnut.",
        "",
        "FADE OUT.",
    ])
    b64 = {
        "turn_metadata": {
            "beat_id": 64,
            "scene_title": "No Ring on the Rail",
            "location_id": "loc_phoenix_walnut_bar",
            "in_world_timestamp": "2026-12-20T19:50:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 | 7:50 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 35 minutes",
            "calendar_check": "Advances +1d5h35m monotonically from Saturday 2026-12-19T14:15:00Z to Sunday 2026-12-20T19:50:00Z inside a quiet Phoenix neighborhood walnut bar.",
            "why_cut_here": "Delivers an unforgettable, understated HBO Season 1 closing curtain echoing Beats 1-2 (walnut bar, seltzer with lemon, felt-tip pen, folded napkin, ringless left hand, flying without instruments) while softly igniting Season 2's Manhattan/Miami fuse via Claire's phone alert.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both adults want to savor one clean, unperformed final evening before Manhattan starts without denying the real work and Season 2 storm waiting on January 2.",
                    "what_if_they_fail": "Clinging to Vegas nostalgia or panicking over Claire's alert would undo every lesson of Season 1.",
                    "why_now": "Eleven hours before Hannah's 7:00 AM flight to Brooklyn, closing Season 1 two months after Beat 1's Vegas terrace wager.",
                },
                "value_charge_flip": "Beat 1 staged bar spectacle: hollow & guarded -> transformed into unperformed presence with Season 2's live horizon cleanly framed",
                "active_opposition_and_clock": "7:00 AM Brooklyn flight; January 2 Manhattan lead desk launch; independent NY consumer tip hitting Claire's desk on Biscayne Holdings' synthetic voice-clone app.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Season 1's Vegas costume is dead forever, replaced by real craft, earned love, and three thousand miles of honest adult horizon—just as Roman's cloned 2024 ghost knocks on New York's door. SHOULD: Face whatever comes next with empty hands, clear eyes, and zero illusions.",
            "pressure_and_dilemma": "Season 1 concludes cleanly on earned transformation; Season 2 launches on January 2 when Hannah's Manhattan investigative desk opens the Biscayne AI voice-clone file across 3,000 miles.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Claire's brief Manhattan alert proves an independent NY consumer tip just hit West Twenty-Third Street on Biscayne's unlicensed AI voice-clone app, arming Season 2.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah enforces the new editorial boundary lightly and turns her phone face-down on the napkin—honoring both Manhattan's ethics and tonight's unperformed closeness.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Claire just received an independent NY consumer tip about the Miami voice-clone app for her Jan 2 desk", "Roman's twelve-chair Phoenix studio is solvent and Gavin referred his brother", "She boards at 7:00 AM for Brooklyn with bi-monthly shared weeks locked"],
                    "falsely_believes": ["The Biscayne Holdings shell trail will be straightforward once federal consumer records open in January"],
                    "hides": ["Quiet, luminous gratitude watching Roman's ringless left hand rest calmly on the dark walnut"],
                    "must_not_know": ["Who inside Miami is silently financing Victor Delgado's offshore voice-clone processor"],
                    "nested_tom": ["Hannah believes Roman knows she turned the phone face-down so Season 1 ends in peace before Season 2 begins."],
                },
                "npc_claire": {
                    "knows": ["An independent NY consumer-fraud tip just landed naming a Miami voice-clone coaching app built on archived Nevada seminar audio"],
                    "falsely_believes": ["Hannah hasn't heard anything about the Miami app yet and will be surprised on January 2"],
                    "hides": ["Sharp editorial thrill knowing Hannah's first permanent lead-desk investigation is already landing on West Twenty-Third Street"],
                    "must_not_know": ["That Dennis already handed Roman three pages of Biscayne billing logs in San Jose"],
                    "nested_tom": ["Claire believes Hannah will handle any Nevada witness overlap with the same iron ethics she proved in October."],
                },
            },
            "cause_and_effect": "Beats 1-63 full-season transformation -> Returning to a quiet walnut bar with lemon seltzer, folded napkin, and zero silver ring visually seals Season 1's 5-axis verdict while Claire's brief NY tip arms Season 2 cleanly -> END OF SEASON ONE.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver a sweeping emotional monologue about destiny or panic immediately over Claire's text.",
                    "original_chosen_reaction": "Tease Roman warmly about a kid in flannel beating his five-year Vegas learning curve, note Claire's Miami voice-clone alert with dry investigative amusement, enforce their Jan 2 firewall cleanly, and turn her phone face-down to buy her own seltzer.",
                    "new_light_reframe": "Mirrors Beat 2's exact imagery ('buy my own seltzer', 'felt-tip pen', 'folded napkin', 'hammered silver key fob') with complete relational alchemy.",
                    "voice_fingerprint_check": "Pure Hannah Cole closing cadence ('kid in a flannel shirt on Central Avenue', 'still buying my own seltzer', 'still flying without instruments').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sitting beside Hannah at a walnut bar without a single routine, watch-glance, or silver ring feels completely natural—not an achievement to display, just who he is now.",
                    "whole_life_pressure": "Driving Hannah to Sky Harbor at 5:30 AM tomorrow; January's twelve-chair studio waitlist waiting; Miami's synthetic ghost looming for Q1.",
                    "sensory_perceptions": {
                        "sight": "Amber brass lamp pooling across dark walnut, Hannah's face-down phone resting atop her folded cocktail napkin, and a young stranger laughing genuinely across the room.",
                        "hearing": "Soft clink of cold glass against glass and quiet jazz vinyl turning behind the bar.",
                        "touch_and_kinesthetics": "Cool smooth walnut under his open ringless left hand.",
                        "smell": "Fresh lemon peel, rye spice, and polished wood.",
                        "taste": "Clean rye warmth.",
                    },
                    "triggered_memories": ["October 23 at 10:36 PM sitting on a Strip barstool catching Hannah's cool eye while wearing a chunk of hammered silver the size of a hotel key fob."],
                    "emotions": {
                        "surface_emotion": "serene_unperformed_presence",
                        "hidden_underlying_emotion": "deep_unsentimental_gratitude_and_quiet_readiness_for_january",
                    },
                    "needs": ["Walk Hannah outside into the cool Phoenix night and carry this clean daylight life straight into Season 2"],
                    "intentions": "Awaiting Season 2 Launchpad (Chunk 7 — January 2, 2027).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Turning Claire's alert face-down on the napkin feels effortless because she trusts both her Manhattan desk and the man beside her.",
                    "whole_life_pressure": "7:00 AM Sky Harbor flight to JFK; boxes arriving in Crown Heights Tuesday; Jan 2 lead desk launch.",
                    "sensory_perceptions": {
                        "sight": "Roman's empty left hand steady on the walnut beside her cold seltzer.",
                        "hearing": "Quiet chime of her glass tapping his beneath the brass lamp.",
                        "touch_and_kinesthetics": "Cold glass condensation on her fingertips.",
                        "smell": "Lemon zest and warm dark wood.",
                        "taste": "Crisp cold seltzer with lemon.",
                    },
                    "triggered_memories": ["Pulling her cocktail napkin an inch closer to her purse on October 23 thinking she was just profiling another hollow Vegas hustler."],
                    "emotions": {
                        "surface_emotion": "luminous_grounded_certainty",
                        "hidden_underlying_emotion": "deep_adult_love_paired_with_sharp_excitement_for_new_york",
                    },
                    "needs": ["Savor tonight cleanly, catch her 7:00 AM Brooklyn flight, and open the Miami AI-clone file January 2"],
                    "intentions": "Walk out into the December night with Roman before tomorrow begins.",
                    "internal_monologue": "Still buying my own seltzer. Still sharp, still free, and heading to West Twenty-Third Street with a man who threw the silver ring in the trash and kept the truth. See you in January, Miami.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Editorial adrenaline spotting a huge follow-up story linking consumer AI fraud back to an unlicensed Miami network.",
                    "whole_life_pressure": "Wrapping December holiday staffing on West Twenty-Third Street before flying to Vermont for Christmas.",
                    "sensory_perceptions": {
                        "sight": "Snow dusting Manhattan glass outside her thirty-fourth-floor office.",
                        "hearing": "Quiet click of her keyboard logging the NY consumer-fraud tip into Hannah's January 2 docket folder.",
                        "touch_and_kinesthetics": "Warm ceramic mug of Earl Grey.",
                        "smell": "Bergamot tea and crisp paper proofs.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Reading Hannah's spotless Maricopa subpoena refusal back on November 1 and knowing she had her next lead investigator."],
                    "emotions": {
                        "surface_emotion": "crisp_executive_anticipation",
                        "hidden_underlying_emotion": "fierce_editorial_satisfaction_building_hannah_january_docket",
                    },
                    "needs": ["Hold the preliminary Miami voice-clone tip cleanly until Hannah takes her Manhattan seat January 2"],
                    "intentions": "Shut down her desk lamp and lock the Q1 folder for January 2.",
                    "internal_monologue": "An unlicensed Miami AI voice-clone coaching scam built on archived Nevada seminar audio? Welcome to West Twenty-Third Street, Ms. Cole. Happy New Year.",
                    "offscreen_activity": "Logs the independent NY consumer-fraud tip into Hannah Cole's January 2 Manhattan investigative queue and sends a single crisp preview text before closing her office.",
                },
            ],
        },
        "screenplay_beat": {"script": s64},
        "player_handoff": {
            "active_dilemma": "SEASON 1 COMPLETE. Every Vegas thread is settled irreversibly—Dante's syndicate dismantled under NGC-26-4092, Tarek gone to Austin, Roman's twelve-chair Phoenix studio honestly solvent, and Hannah heading to Manhattan's lead desk January 2—while two live Season 2 triggers (trg_s2_ai_voice_clone_funnel and trg_s2_bicoastal_firewall_pact) wait on the other side of the glass.",
            "prompt": "Season 2 Launchpad (Chunk 7 — January 2027): When Claire Bennett opens the Miami AI voice-clone investigation on West Twenty-Third Street and Biscayne Holdings' synthetic ghost of 2024 Roman Halek collides with your honest Phoenix practice, how do you step into Season 2?",
        },
    }
    beats.append((p64, b64))

    return beats


CHUNK_06_ARC_SUMMARY = {
    "chunk_index": 6,
    "beat_range": "53-64",
    "timespan": "2026-11-01T18:25:00Z -> 2026-12-20T19:50:00Z",
    "summary": (
        "At midnight November 2, Pacific Monthly published 'The Loneliness Invoice' with Dennis and Valeria 100% shielded and Roman's March 16 Rio quote verbatim, retiring the First-Name Glass Wall, tell-tracker, and silver-ring anchor after an unguarded night together. "
        "Absorbing two student drops and a $3,500 cancellation without spin, Roman backed Hannah as she accepted Claire's permanent January 2 Manhattan lead desk with negotiated West Coast weeks. "
        "Ten days later, NGC-26-4092 revoked Dante's clearance and referred bribery charges while Valeria earned promotion and Tarek settled Beat 1's Carbone wager with $100 before leaving for Austin. "
        "Rejecting a $45,000 luxury charisma-retreat check, Roman built a solvent twelve-chair Phoenix practice endorsed by Gavin—before Dennis exposed Biscayne's $199/month AI clone of Roman's 2023-2024 Rio voice, arming Season 2 across a bi-coastal firewall."
    ),
}


def build_season_1_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich full-season Beat 1->64 multi-hop causal, trigger, and state-change QA items."""
    start_id = 1
    existing_count = 0
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    if qa_path.exists():
        existing_count = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip())
        start_id = existing_count + 1

    items: list[dict[str, Any]] = [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_tarek",
            "evidence_beats": [1, 30, 49, 59],
            "question": "Trace Beat 1's Carbone prime rib wager and `trg_status_mirror` across the full 64-beat season from Las Vegas to Beat 59: how did Tarek's transactional code backfire on Dante and ultimately settle the wager?",
            "ground_truth": {
                "beat_1_origin": "Tarek bet Roman prime rib at Carbone plus Saturday debrief control that Roman could not approach Hannah without canned routines ('fly without instruments').",
                "beat_30_reversal": "Roman exposed Tarek's page-4 perjury before Judge Castellano via the Oct 21 Apex Social LLC filing, incurring a $2,500 court sanction.",
                "beat_49_poison_pill": "After Dante's runner paid Tarek's $2,500 fine in cash to buy a recantation, Tarek notarized the payoff inside paragraph 3 on page 2 to burn Dante for betraying him on the Mirage terrace.",
                "beat_59_verdict": "With Vegas PUA bootcamps collapsed after 2.4M reads, Tarek leaves for Austin freight sales, flicks a $100 bill on Formica as the closest Roman gets to Carbone, concedes Roman flew without instruments, and retires `trg_status_mirror` permanently.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "obj_silver_ring",
            "evidence_beats": [2, 3, 55, 64],
            "question": "How does the hammered silver ring motif evolve from Beat 2-3 to Beat 55 and Beat 64's final curtain image at the Phoenix walnut bar?",
            "ground_truth": {
                "beat_2_3_origin": "Hannah clocked Roman's watch-glance tell and oversized hammered silver ring ('size of a hotel key fob'); Roman removed it onto her cocktail napkin to plant `trg_silver_ring_anchor`.",
                "beat_55_retirement": "After discarding the ring in Vegas and facing midnight publication cleanly, Roman and Hannah explicitly expire both `trg_silver_ring_anchor` and `trg_hannah_tell_tracker` during unperformed intimacy.",
                "beat_64_mirror": "At a quiet Phoenix walnut bar with lemon seltzer, folded napkin, and capped felt-tip pen, Roman's empty left hand rests flat on the wood with zero watch-glance while a stranger drops a memorized opener on his own.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_dennis",
            "evidence_beats": [1, 27, 44, 54, 56, 61],
            "question": "Trace Dennis's complete Season 1 arc from Beat 1's failed bar opener to Beat 61's San Jose coffee patio, including how `trg_consent_alias_protocol` protected him and how he launches Season 2.",
            "ground_truth": {
                "beat_1_start": "Dennis bombed a rehearsed jealous-girlfriend opener ('defusing luggage') after paying $4,000.",
                "beat_27_growth": "Dennis dropped scripts and connected authentically with hardware engineer Maya in San Jose.",
                "beat_44_alliance": "Despite Bradford Keene's Rule 45 subpoena fishing for his identity, Dennis stayed steady and told Roman to inspect Ray Mendoza's raw SMTP headers.",
                "beat_54_56_shield": "'The Loneliness Invoice' published with Dennis 100% shielded as first-name-only (expiring `trg_consent_alias_protocol`); Dennis admitted the Rio quote stung for 10 seconds then endorsed Roman's honesty.",
                "beat_61_s2_hook": "Thriving beside Maya, Dennis hands Roman a whistleblower printout revealing Biscayne Holdings cloned Roman's stolen 2023-2024 Rio seminar audio into a $199/mo AI app (`trg_s2_ai_voice_clone_funnel`).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_valeria",
            "evidence_beats": [17, 19, 50, 54, 58],
            "question": "Trace the surveillance watermark `ANX-ELV-04` and Devon Reyes's $500 Zelle payment from Beat 17-19 through Beat 58's Nevada Gaming Control Enforcement verdict (`NGC-26-4092`).",
            "ground_truth": {
                "beat_17_19_origin": "Roman and Hannah traced the leaked 8:15 PM elevator still (`ANX-ELV-04`) to bribed clerk Devon Reyes, who confessed to a $500 Zelle from Dante's Apex Hospitality Scottsdale shell.",
                "beat_50_docket": "Valeria secured public Gaming Control inquiry `NGC-26-4092` naming Apex Hospitality Scottsdale with zero Mirage attribution.",
                "beat_54_print": "Published December cover kept Valeria and Mirage completely out of print.",
                "beat_58_verdict": "Nadia Osei permanently revoked Apex Hospitality's Nevada vendor clearance and referred Devon's Zelle plus Tarek's cash-courier affidavit to the Clark County DA; Valeria was promoted to senior guest-relations compliance.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_hannah",
            "evidence_beats": [21, 52, 53, 57, 62, 64],
            "question": "How did Claire Bennett's `trg_disclosure_firewall_pact` evolve from Beat 21's probation ultimatum to Hannah's permanent Manhattan lead desk and Season 2's `trg_s2_bicoastal_firewall_pact`?",
            "ground_truth": {
                "beat_21_probation": "Hannah accepted mandatory ethics recusal and six-month co-byline probation in exchange for written first-name escrow protecting Dennis.",
                "beat_52_offer": "After Hannah held the Arizona shield-law firewall spotless through Keene's subpoena, Claire lifted probation and offered a permanent $145,000 Manhattan lead investigative desk starting Jan 2.",
                "beat_53_57_decision": "Refusing cheap romantic shortcuts, Hannah accepted Manhattan on Sky Harbor curbside while negotiating two Q1 West Coast field weeks, expiring `trg_disclosure_firewall_pact`.",
                "beat_62_64_s2_pact": "Facing 3,000 miles of real distance and Biscayne's AI voice-clone dossier, Hannah and Roman codified `trg_s2_bicoastal_firewall_pact` (fixed bi-monthly weeks plus strict on-record Manhattan firewall).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "season_1_multi_hop_state_change",
            "target_entity": "pc_roman",
            "evidence_beats": [34, 45, 54, 56, 60, 63],
            "question": "Track the real financial and reputational cost of Roman's March 16, 2024 Rio voice memo from Beat 34 through Beat 63, and explain why Beat 60 is Season 1's irreversible thematic verdict.",
            "ground_truth": {
                "beat_34_45_cost": "Roman paid $6,500 to Rafael Moura with zero NDA, refunded $900 to three Scottsdale attendees after disclosing the quote upfront, and left the quote verbatim in Section Three.",
                "beat_54_56_fallout": "Midnight publication triggered hostile Strip mockery, two cancelled Scottsdale follow-up seats, and a cancelled $3,500 Chandler corporate inquiry.",
                "beat_60_reckoning": "Running on a thin $5,400 cushion with Marcus openly tempted, Roman rejected Greg Halvorsen's $45,000 check for a $6,000/head Paradise Valley 'Executive Charisma Retreat', refusing to repackage redemption as Strip spectacle.",
                "beat_63_solvency": "By Dec 19, Roman's modest $275 Scottsdale roastery studio filled all 12 chairs debt-free with a 9-person January waitlist.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_gavin",
            "evidence_beats": [13, 63],
            "question": "How does Beat 13's unconditional $4,000 refund to Gavin inside Suite 1408 pay off fifty beats later in Beat 63?",
            "ground_truth": {
                "beat_13_refund": "Roman admitted Rio cleanly and handed skeptical student Gavin an unconditional $4,000 cashier's check without fighting or pitching.",
                "beat_63_callback": "Five weeks after 'The Loneliness Invoice' dropped, Gavin emails from Denver saying he is still glad he took his $4,000 check back—and asks to put his younger brother Kyle on January's $275 Phoenix waitlist precisely because Roman never flinched.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 7:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_delgado",
            "evidence_beats": [27, 46, 51, 58, 59, 61, 64],
            "question": "Trace Victor Delgado and Biscayne's Miami network from Beat 27's alumni list purchase through Beat 58's payment freeze and the Season 2 AI voice-clone hook (`trg_s2_ai_voice_clone_funnel`).",
            "ground_truth": {
                "beat_27_51_defeat": "Delgado bought Tarek's mirrored alumni CSV, got neutralized by Roman's NRS 603A breach notice, then left an unstripped Brickell SMTP header on Ray Mendoza's smear email, forcing Delgado to disavow Dante live in Suite 410.",
                "beat_58_freeze": "After 2.4M Pacific Monthly reads, Delgado's merchant processor froze Biscayne Apex's reserve.",
                "beat_59_61_64_s2_pivot": "Following Tarek's warning about archived 2023 Rio audio, Dennis's whistleblower printout reveals Biscayne Holdings launched a $199/mo AI voice-clone app ('Velvet Live') trained on stolen 2023-2024 Velvet audio; Claire alerts Hannah on Dec 20 that an independent NY consumer tip just hit West Twenty-Third Street.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 8:04d}",
            "category": "season_1_trigger_ledger_audit",
            "target_entity": "engine_triggers",
            "evidence_beats": [52, 54, 55, 57, 59, 61, 62, 64],
            "question": "Which Season 1 conditional triggers were explicitly retired during the Chunk 6 Season 1 Finale (Beats 53-64), and which two live triggers remain active for Season 2?",
            "ground_truth": {
                "retired_season_1_triggers": [
                    "trg_consent_alias_protocol (expired Beat 54 upon live protected publication)",
                    "trg_silver_ring_anchor (expired Beat 55 upon permanent abandonment of stage props)",
                    "trg_hannah_tell_tracker (expired Beat 55 upon earned uncalculated trust)",
                    "trg_disclosure_firewall_pact (expired Beat 57 upon probation lift & Manhattan desk lock)",
                    "trg_status_mirror (expired Beat 59 upon Tarek's $100 Carbone concession & Austin departure)",
                ],
                "active_season_2_triggers": [
                    "trg_s2_ai_voice_clone_funnel (planted Beat 61, firing Beat 64)",
                    "trg_s2_bicoastal_firewall_pact (planted Beat 62, firing Beat 64)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 9:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_dante",
            "evidence_beats": [23, 42, 49, 51, 52, 58],
            "question": "Explain the complete causal chain that turned Dante Morales's Beat 42 Scottsdale defamation offensive into his irreversible Beat 58 Nevada Gaming Control revocation.",
            "ground_truth": {
                "beat_42_offensive": "Dante hired Bradford Keene to serve an expedited Maricopa Rule 45 subpoena to scare Pacific Monthly's insurers into cutting Section Four.",
                "beat_49_51_implosion": "Dante's cash runner paid Tarek's $2,500 fine to buy a recantation, enabling Tarek's notarized page-two witness-tampering poison pill, which collided with Valeria's public docket NGC-26-4092 and Ray's SMTP header in Suite 410.",
                "beat_52_58_collapse": "Keene withdrew with prejudice; ten days later Nadia Osei permanently revoked Apex Hospitality's Nevada vendor clearance, referred Devon's $500 Zelle and Tarek's affidavit to the Clark County DA, and Dante's Scottsdale partners forced him out at 30 cents on the dollar.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 10:04d}",
            "category": "season_1_multi_hop_state_change",
            "target_entity": "grp_velvet_cohort",
            "evidence_beats": [45, 50, 56, 60, 63],
            "question": "Track Roman and Marcus's Phoenix workshop ledger from Beat 45's venue freeze through Beat 56's post-publication cancellations, Beat 60's $45,000 refusal, and Beat 63's December solvency.",
            "ground_truth": {
                "beat_45_50": "Roman refunded $900 to 3 of 12 Scottsdale attendees after disclosing Rio upfront; 9 stayed, unfreezing Ray Mendoza's $1,200 deposit and yielding ~$4,610 modest cash.",
                "beat_56_shock": "Midnight publication triggered 2 cancellations and lost a $3,500 Chandler corporate inquiry, leaving 7 confirmed seats and zero corporate cushion.",
                "beat_60_refusal": "Running on $5,400 working cash with Marcus admitting 10 seconds of real financial temptation over his daughter's braces, Roman rejected Greg Halvorsen's $45,000 luxury retreat check.",
                "beat_63_solvency": "December filled all 12 chairs at $275 ($3,300 gross), cleared rent and splits debt-free, and locked 9 January waitlist deposits including Gavin's brother Kyle.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 11:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_claire",
            "evidence_beats": [21, 34, 52, 57, 64],
            "question": "How did Claire Bennett's institutional credibility invariant shape her decisions toward Hannah from Beat 21 through Beat 64's Manhattan alert?",
            "ground_truth": {
                "beat_21_34": "Claire imposed 6-month probation in Beat 21 and 36-hour byline suspension in Beat 34 over the unlogged Rio debt without wavering.",
                "beat_52_57": "Once Hannah held the Arizona shield-law firewall spotless through Keene's subpoena, Claire lifted probation, offered a permanent $145k Manhattan lead desk starting Jan 2, and approved two Q1 West Coast field weeks.",
                "beat_64_s2_fuse": "On Dec 20, Claire sent Hannah a brief preview of an independent NY consumer-fraud tip targeting an unlicensed Miami voice-clone app built on archived Nevada seminar audio for her Jan 2 docket.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 12:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "obj_published_feature",
            "evidence_beats": [34, 45, 54, 56],
            "question": "How did Roman's verbatim March 16, 2024 Rio voice memo quote ('Four grand from a lonely coder buys my bottle service in Leblon') travel from Beat 34 to Beat 54's live publication and Beat 56's mixed morning reactions?",
            "ground_truth": {
                "beat_34_45": "Roman refused to dispute the audio, wired Rafael Moura $6,500 without an NDA, and read the quote upfront to Ray Mendoza and twelve Phoenix attendees.",
                "beat_54_live": "Pacific Monthly published the quote verbatim in Section Three pull-quote type; hostile Strip promoters mocked Roman while attendee Paul kept his January seat after Roman offered an instant midnight refund.",
                "beat_56_aftermath": "Dennis admitted the quote stung for ten seconds before endorsing Roman's refusal to bury it, while two Scottsdale attendees and a $3,500 Chandler corporate inquiry cancelled.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 13:04d}",
            "category": "season_1_multi_hop_causal_chain",
            "target_entity": "npc_bradford_keene",
            "evidence_beats": [42, 46, 49, 51, 52],
            "question": "How did Bradford Keene's Beat 42 Maricopa Rule 45 discovery vise (`trg_scottsdale_subpoena_shield`) collapse in Suite 410 without piercing Hannah's raw audio?",
            "ground_truth": {
                "beat_42_46": "Keene served an expedited Rule 45 subpoena targeting Dennis and Valeria inside Hannah's raw recordings and transmitted Tarek's Saturday recantation to Manhattan without reading page two.",
                "beat_49_52": "Tarek handed Roman notarized page two confessing Dante's $2,500 cash runner payoff; paired with NGC-26-4092 and Ray's Brickell SMTP header in Suite 410, Arthur Glick forced Keene to withdraw both the defamation claim and subpoena with prejudice.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 14:04d}",
            "category": "season_1_multi_hop_state_change",
            "target_entity": "npc_maya",
            "evidence_beats": [27, 44, 56, 61],
            "question": "Trace Maya's progression from Beat 27's offscreen text to Beat 61's San Jose coffee patio, and explain what evidence surfaces at that table.",
            "ground_truth": {
                "beat_27_56": "Dennis met hardware engineer Maya naturally after dropping scripts (Beat 27), took her to a hi-fi swap meet during Keene's subpoena scare (Beat 44), and read Section Two aloud with her over Monday toast (Beat 56).",
                "beat_61_onscreen": "In sunlit San Jose, Maya teases Dennis about dropping 1978 Pioneer tweeters and jokes about Roman's abandoned silver ring right before Dennis hands Roman whistleblower proof of Biscayne Holdings' $199/mo AI voice-clone app ('Velvet Live').",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 15:04d}",
            "category": "season_1_five_axis_finale_verdict",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 2, 54, 55, 57, 58, 59, 60, 62, 63, 64],
            "question": "Summarize how Beats 53-64 settle all five Season 1 Finale axes (plot verdict, thematic reckoning, relational cost, trigger ledger closure, and final curtain symmetry with Beats 1-2).",
            "ground_truth": {
                "plot_verdict": "The Loneliness Invoice hit 2.4M reads with Dennis and Valeria shielded; NGC-26-4092 revoked Dante's clearance and referred bribery charges; Tarek left Vegas for Austin; Roman's 12-chair Phoenix studio reached debt-free solvency.",
                "thematic_reckoning": "Roman irreversibly chose modest craft and mutual agency by rejecting Greg Halvorsen's $45,000 luxury charisma-retreat check on a $5,400 bank cushion.",
                "relational_cost": "Hannah accepted permanent Manhattan lead desk starting Jan 2; both faced 3,000-mile fear candidly in Noe Valley and established fixed bi-monthly weeks plus a Q1 editorial firewall.",
                "trigger_closure": "All 12 Season 1 triggers explicitly expired; 2 live Season 2 triggers (`trg_s2_ai_voice_clone_funnel`, `trg_s2_bicoastal_firewall_pact`) remain active.",
                "final_curtain_symmetry": "Beat 64 returns to a quiet walnut bar with lemon seltzer, folded napkin, capped felt-tip pen, zero silver ring, zero watch-glance, and a stranger dropping a memorized opener as Claire's Dec 20 NY tip arms Season 2.",
            },
        },
    ]
    return items


SEASON_2_LAUNCHPAD_PREAMBLE = """# Season 1 Finale Settled Ledger & Season 2 Launchpad — Chunk 07 Handoff

> **Season 1 Complete (`Beats 01–64`, `2026-10-23T22:32:00Z` -> `2026-12-20T19:50:00Z`)**
> *The Velvet Routine* Season 1 concluded cleanly on Beat 64 (*"No Ring on the Rail"*). Every Season 1 trigger is formally retired, and **2 crisp, active Season 2 hooks** are planted for a January 2027 Season 2 launch.

## Season 1 Five-Axis Settled Verdict
1. **Plot Verdict:** *Pacific Monthly*'s *"The Loneliness Invoice"* published live at midnight Nov 2 (crossing 2.4M reads) with Dennis and Valeria 100% shielded and Roman's March 16 Rio quote printed verbatim. Nevada Gaming Enforcement docket `NGC-26-4092` permanently revoked Dante Morales's Apex Hospitality vendor clearance, referred Devon's $500 Zelle and Tarek's cash-courier affidavit to the Clark County DA, and pushed Dante out of his Scottsdale equity at 30 cents on the dollar. Valeria earned promotion to senior guest-relations compliance. Tarek settled Beat 1's Carbone prime rib wager with a $100 bill and left Vegas for straight freight-brokerage sales in Austin. Roman's Phoenix roastery studio reached honest, debt-free solvency at 12 full seats ($275/head) plus a 9-person January waitlist including an unsentimental brother referral from Beat 13's Gavin.
2. **Thematic Reckoning:** Running on a thin $5,400 cushion after absorbing $3,500 in post-publication cancellations, Roman irreversibly rejected founder Greg Halvorsen's $45,000 check for a $6,000/head Paradise Valley "Executive Charisma Retreat" — choosing modest, unscalable craft and mutual agency over reselling his redemption as a cleaner Strip costume.
3. **Relational Cost & Truth:** Zero fairytale erasure of distance. Hannah accepted Claire Bennett's permanent $145,000 Manhattan lead investigative desk starting January 2 (negotiating two Q1 West Coast field weeks), signed a Crown Heights Brooklyn sublease, voiced her real fear of 3,000-mile erosion in Noe Valley, and forged concrete bi-monthly adult terms with Roman.
4. **Trigger Ledger Closure:** All Season 1 triggers (`trg_velvet_audit_clock`, `trg_ledger_inversion_gambit`, `trg_surveillance_chain_gambit`, `trg_perjury_sanctions_vise`, `trg_rio_omission_detonator`, `trg_scottsdale_subpoena_shield`, `trg_phoenix_daylight_compact`, `trg_consent_alias_protocol`, `trg_silver_ring_anchor`, `trg_hannah_tell_tracker`, `trg_disclosure_firewall_pact`, `trg_status_mirror`) are explicitly `expired`.
5. **Active Season 2 Launchpad Triggers (`2` Live Hooks):**
   - **`trg_s2_ai_voice_clone_funnel` (`active`):** Victor Delgado's silent Miami backers (*Biscayne Holdings*) fed stolen 2023–2024 Rio Velvet seminar audio into an unlicensed $199/month AI voice-cloned coaching app (*"Velvet Live"*) scaling across 20 states using Roman's synthetic cadence. On Dec 20, an independent NY consumer-fraud tip hit Claire Bennett's Manhattan desk for Hannah's January 2 docket.
   - **`trg_s2_bicoastal_firewall_pact` (`active`):** Across Phoenix and Brooklyn/Manhattan, Roman and Hannah bound themselves to fixed bi-monthly shared weeks, blunt honesty if distance erodes trust, and a strict Q1 editorial firewall keeping Roman strictly an on-record witness with zero private editorial bleed once Manhattan investigates Biscayne Holdings.

---

"""


def main() -> None:
    # Load reproducibly from Chunk 5 checkpoint (beat_count == 52).
    # If world_state.json is missing or beat_count != 52, rebuild Chunk 5 cleanly first.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 52:
            import build_chunk_05

            build_chunk_05.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_05

        build_chunk_05.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 52, f"Expected Chunk 5 checkpoint beat_count == 52, got {engine.beat_count}"

    beats = build_chunk_06_beats()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 6, got {len(beats)}"

    chunk6_visible_words = 0
    chunk6_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=53):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        from rpg_pipeline.state_engine import extract_inline_state_changes

        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        print(
            f"Beat {offset:02d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} "
            f"words={clean_words} val_dial={v.metrics['dialogue_ratio']:.3f} true_dial={strict_dial:.3f} "
            f"sc={v.metrics['inline_state_changes']} em={v.metrics['em_dashes']}"
        )
        if v.errors:
            for err in v.errors:
                print(f"  ERROR: {err}")
        if v.warnings:
            for warn in v.warnings:
                print(f"  WARN:  {warn}")
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 range"
        )
        assert strict_dial >= 0.80, (
            f"Beat {offset} true dialogue ratio {strict_dial:.3f} below required 0.80"
        )
        assert "—" not in player_input and "—" not in clean_script, (
            f"Beat {offset} contains forbidden em-dash"
        )
        assert not re.search(r"\bPERMA\b", clean_script, re.IGNORECASE), (
            f"Beat {offset} names PERMA aloud"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk6_visible_words += rec["visible_words"]
        chunk6_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 64, f"Expected 64 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 64, f"Expected 64 beat_log entries, got {len(engine.beat_log)}"

    # Append ~130-word Season 1 Finale chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_06_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 64 beats) and sanitize any legacy em-dashes in player_input headers if needed
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_txt:
        # Replace any legacy Chunk 1-5 player-move header em-dashes cleanly so FULL_SCREENPLAY.fountain has 0 em-dashes
        fountain_txt = fountain_txt.replace("—", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    # Regenerate benchmark_qa.jsonl + append full-season Beat 1->64 multi-hop QA items
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    extra_qa = build_season_1_multi_hop_qa(engine)
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    with qa_path.open("a", encoding="utf-8") as f:
        for item in extra_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa = qa_info["total_qa_items"] + len(extra_qa)

    # Generate chunk_07_handoff.md (Season 2 Launchpad)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=7,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_07_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_LAUNCHPAD_PREAMBLE + handoff_body, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]

    summary = {
        "status": "CHUNK_06_SEASON_1_FINALE_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk6_visible_words": chunk6_visible_words,
        "chunk6_words_with_notes": chunk6_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_2_triggers": active_triggers,
        "expired_season_1_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_season1_multihop": len(extra_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 06 (SEASON 1 FINALE) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

