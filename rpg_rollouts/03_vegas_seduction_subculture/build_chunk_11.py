#!/usr/bin/env python3
"""Build & Validate Chunk 11 - Season 3 Act I: 'The Loneliness Franchise & The San Jose Telemetry' (Beats 129-144) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 10 Season 2 Finale checkpoint (beat_count == 128)
- Auto-rebuilds via build_chunk_10.py if beat_count != 128 for 100% deterministic reproducibility
- Advances 16 sequential Season 3 Act I beats (Beats 129-144, Feb 18 - Feb 22, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-2 scar with zero windfall resets:
  - Roman checking at $3,120 (Wilmington $2,500 bond returned, Boston note cleared via Rule 11 fees, Stripe still unwinding)
  - Ray Mendoza permanently absorbed his $4,200 weekend loss; Maya permanently absorbed her $15,000 Q1 loss
  - Camila Duarte serving her 24-month federal compliance decree in Boston; Solis under federal indictment
- Launches & collides Season 3's twin grounded fronts:
  1. Meridian Brotherhood Collective ($1,400/mo wellness franchise backed by Halvorsen's Scottsdale syndicate)
  2. Alder Social Systems (Silicon Valley dating-app match-throttling telemetry probe led by Hannah on West 23rd St)
- Introduces 3 grounded adult NPCs (25+, zero minors, zero disabled, zero promptonyms):
  - Dr. Jonah Beckwith (43), Meridian co-founder & former Chicago therapist
  - Priya Subramanian (31), senior recommendation-systems engineer at Alder Social Systems (San Jose)
  - Trevor O'Malley (35), Greenpoint operations analyst & locked-in Meridian Brooklyn member
- Plants 2 new intricate conditional triggers (`trg_s3_biometric_cancellation_trap`, `trg_s3_retention_board_overlap`)
  and collides them live with `trg_s2_bicoastal_firewall_pact`, `trg_s3_dating_app_algorithm_probe`, and
  `trg_s3_loneliness_franchise_audit`
- Includes 2 earned consensual adult sensual sequences (Beat 130 -> Beat 131 aftermath; Beat 140 -> Beat 141 aftermath)
  balancing 50% non-graphic soft-erotic literary prose with 50% crisp HBO fade-to-black
- Ends on a taut Season 3 Act I Cliffhanger (Beat 144) setting up Chunk 12 (Beats 145-160)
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
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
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


def build_chunk_11_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 129: Season 3 Premiere - Buy Your Own Seltzer
    # (Thu Feb 18, 2027, 6:30 PM EST / 23:30 UTC - Franklin Ave Corner Bar, Brooklyn)
    # =========================================================================
    p129 = (
        "Time-skip twenty-two days, twenty hours, and forty minutes to Thursday, February 18, 2027 at 6:30 PM EST (23:30 UTC) inside a dim, wood-paneled corner bar on Franklin Avenue in Crown Heights, honoring our locked bi-coastal calendar three weeks after Season 2 closed. "
        "My canvas duffel rests dry beside my boot after a three-hundred-eighteen-dollar economy flight into LaGuardia; Wilmington mailed back my twenty-five-hundred-dollar bond check last Tuesday and Rule Eleven fees settled Boston's bridge note cleanly, leaving three thousand one hundred twenty dollars in checking while Stripe finishes unwinding next week. "
        "I set Hannah's folded January twenty-sixth Phoenix cocktail napkin flat beside my ringless left hand on the dark walnut bar, slide a five-dollar bill back toward her seltzer glass with wry warmth, and greet her plainly: "
        "\"February eighteenth, Franklin Avenue, snow on the curb, and my ringless left hand flat on walnut right on schedule. "
        "Wilmington mailed back my bond check, Boston is paid off clean, and I still flew coach on three thousand one hundred twenty dollars because Stripe takes its sweet time. "
        "No docket talk, Hannah, keep Alder Social Systems sealed inside West Twenty-Third Street. "
        "Just tell me honestly whether buying your own seltzer in Brooklyn feels better than four months ago in Nevada, and tell me how many hours tonight belongs strictly to us before Manhattan wakes up.\""
    )
    s129 = "\n".join([
        "INT. FRANKLIN AVENUE CORNER BAR, BROOKLYN - EVENING",
        "",
        "Winter sleet taps frosted glass. Roman sets Hannah's folded Phoenix napkin on dark walnut beside his ringless hand. HANNAH lifts her seltzer with dry warmth.",
        "",
        "ROMAN",
        "February eighteenth, Franklin Avenue, snow on the curb, and my ringless left hand flat on walnut right on schedule. Wilmington mailed back my bond check, Boston is paid off clean, and I still flew coach on three thousand one hundred twenty dollars because Stripe takes its sweet time. No docket talk, Hannah, keep Alder Social Systems sealed inside West Twenty-Third Street. Just tell me honestly whether buying your own seltzer in Brooklyn feels better than four months ago in Nevada, and tell me how many hours tonight belongs strictly to us before Manhattan wakes up. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "franklin_ave_corner_bar_brooklyn", "knowledge_gained": "wilmington_2500_bond_refunded_boston_bridge_cleared_checking_at_3120_stripe_pending", "emotional": "serene_unperformed_presence -> grounded_warm_anticipation"}, "Roman arrives in Brooklyn for locked Feb 18 week honoring the Beat 128 napkin and settled Season 2 finances"),
        "",
        "HANNAH",
        "You actually kept that Phoenix cocktail napkin flat in your coat pocket for three whole weeks? Careful, Halek, if Marco from Vegas ever hears you brought receipts to Brooklyn without a hammered silver ring, he is going to ask who hijacked your body. And yes, buying my own seltzer three blocks from my own apartment beats counting exits behind a blackjack terrace by about ten thousand miles. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "franklin_ave_corner_bar_brooklyn", "emotional": "enduring_adult_parity_across_two_coasts -> unguarded_warm_relief"}, "Hannah greets Roman cleanly in Crown Heights on Feb 18 with zero Vegas armor"),
        "",
        "She slides her paid five-dollar bill under her coaster and taps his folded napkin once.",
        "",
        "HANNAH",
        "For the record, my West Twenty-Third Street folder stays locked in my canvas satchel until nine a.m. tomorrow, and Claire cleared my weekend light so we actually get Friday evening through Sunday afternoon without a single press rope between us. One mild warning before we step out into this sleet: my radiator still clicks like an old typewriter, and I am starving because I skipped lunch running interviews in Midtown.",
        "",
        "HANNAH",
        "Also, tell me in two plain sentences that Ray Mendoza's back door stayed unlocked and your twelve Scottsdale chairs survived Brent Gallagher's glossy linen brochure. Nothing that touches my desk, just tell me how Phoenix actually feels on a normal Thursday.",
        "",
        "A bartender wipes walnut down the rail as Roman pockets the dry napkin cleanly.",
        "",
        "HANNAH",
        "Wait, I saw that quick pause when I said Gallagher's name. Do not start turning into a stoic statue over seltzer, Roman. If Meridian's fancy wellness lounge five miles north actually pulled one of your Tuesday guys, say it plain on the walk upstairs or save it for morning. Tonight I waited twenty-two days to get you past my front door without a lawyer calling at midnight. Grab your duffel and buy me dumplings on Franklin. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "feb_18_brooklyn_overlap_active_with_clean_daylight_honesty"}, "Feb 18 bi-coastal overlap begins cleanly in Brooklyn under the Daylight Pact", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b129 = {
        "turn_metadata": {
            "beat_id": 129,
            "scene_title": "Buy Your Own Seltzer",
            "location_id": "franklin_ave_corner_bar_brooklyn",
            "in_world_timestamp": "2027-02-18T23:30:00Z",
            "in_world_day_label": "Thursday, Feb 18, 2027 - 6:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "22 days 20 hours 40 minutes",
            "calendar_check": "Advances monotonically +22d20h40m from Beat 128 (2027-01-27T02:50Z -> 2027-02-18T23:30Z = Thu Feb 18, 6:30 PM EST); honors locked Feb 18 Brooklyn overlap.",
            "why_cut_here": "Cuts cleanly as Hannah clocks Roman's brief hesitation over Meridian's Scottsdale shadow right before they head upstairs into a rare peacetime evening.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants an unperformed peacetime reunion honoring Feb 18; Hannah wants Roman fully present without hiding Scottsdale friction behind polite calm.",
                    "what_if_they_fail": "Polite distance creeps into their locked spring week before night one even starts.",
                    "why_now": "February 18 was circled in black ink on Roman's Phoenix calendar in Beat 126.",
                },
                "value_charge_flip": "bi_coastal_distance: three_weeks_apart -> warm_present_parity",
                "active_opposition_and_clock": "Meridian Brotherhood Collective quietly poaching Scottsdale chairs + West 23rd Street's active Alder Social Systems probe ticking 14 hours away at 9:00 AM Friday.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three weeks of real recovery left both adults solvent yet modest ($3,120 checking), while new corporate loneliness machines already circle both coasts. SHOULD: Tonight belongs to honest presence before Friday opens.",
            "pressure_and_dilemma": "Enjoy a genuine peacetime reunion without letting subtle unspoken worries about Meridian or Alder bleed across the standing firewall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Locked Feb 18 Brooklyn week executes cleanly; Alder dossier stays sealed in Hannah's satchel while both preserve full candid parity.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Held strictly behind the wall inside Hannah's closed work satchel until 9:00 AM Friday.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's Scottsdale opening lingers quietly in Roman's hesitation before tomorrow morning's update from Marcus.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman landed on time for Feb 18 with his Wilmington bond refunded and checking at $3,120", "She kept her Beat 128 seltzer vow", "Claire cleared her weekend light around the Alder Social Systems desk"],
                    "falsely_believes": ["Meridian Brotherhood Collective is strictly a Scottsdale local competitor with zero Brooklyn footprint"],
                    "hides": ["Quiet surge of happiness seeing him completely stripped of Vegas armor on Franklin Avenue"],
                    "must_not_know": ["That Meridian already opened a Williamsburg flagship fifteen minutes away or shares an advisory board with Alder"],
                    "nested_tom": ["Hannah noticed Roman pause half a beat on Gallagher's name and suspects Meridian already nudged one of his Tuesday regulars."],
                },
            },
            "cause_and_effect": "Beat 128 walnut napkin pact -> Because Roman honors Feb 18 cleanly on modest post-Season 2 cash while respecting the Alder wall, they secure one real peacetime night in Brooklyn -> Sets up Beat 130's unguarded reunion before Friday morning breaks both Season 3 fronts wide open.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Immediately spill details about her Alder investigation over drinks to show intimacy.",
                    "original_chosen_reaction": "Keep her work satchel strictly shut, tease him about Marco's Beat 2 seltzer line, and read his tiny pause on Gallagher's name with crisp reporter radar.",
                    "new_light_reframe": "Shows earned intimacy grounded in respect for each other's boundaries rather than melodrama.",
                    "voice_fingerprint_check": "Dry, incisive Brooklyn warmth ('Marco from Vegas', 'clicks like an old typewriter', 'buy me dumplings on Franklin').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sitting beside Hannah on walnut wood with zero case pending makes him acutely aware how rare quiet daylight feels.",
                    "whole_life_pressure": "$3,120 checking balance until Stripe releases next week; Kyle missed Tuesday's Scottsdale circle.",
                    "sensory_perceptions": {
                        "sight": "Frosted corner glass, Hannah's five-dollar bill under her coaster, and his folded Phoenix napkin.",
                        "hearing": "Low Brooklyn neighborhood chatter and sleet brushing the awning.",
                        "touch_and_kinesthetics": "Warm polished walnut beneath an open ringless left palm.",
                        "smell": "Cold winter wool, lemon peel, and old cedar.",
                        "taste": "Crisp cold water.",
                    },
                    "triggered_memories": ["Beat 2 telling Marco to leave Hannah's seltzer off Valeria's booth slip in Vegas."],
                    "emotions": {
                        "surface_emotion": "grounded_warm_anticipation",
                        "hidden_underlying_emotion": "quiet_unease_about_kyle_missing_tuesday_chairs_in_scottsdale",
                    },
                    "needs": ["Leave Scottsdale friction on the sidewalk tonight and be fully present with Hannah"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Three weeks of solo investigative interviews made her miss how effortless conversation feels when nobody is hedging.",
                    "whole_life_pressure": "Skipped lunch chasing Alder user-retention leads in Midtown; 9:00 AM Friday check-in with Claire.",
                    "sensory_perceptions": {
                        "sight": "Snow melting on Roman's charcoal wool shoulder and the crisp crease of her own Phoenix napkin.",
                        "hearing": "The easy low cadence of Roman's unhurried voice.",
                        "touch_and_kinesthetics": "Chilled seltzer glass warming in her fingertips.",
                        "smell": "Wet pavement, wool, and citrus.",
                        "taste": "Sharp sparkling water and lime.",
                    },
                    "triggered_memories": ["Beat 128 calling him from Franklin Avenue sleet three weeks ago."],
                    "emotions": {
                        "surface_emotion": "unguarded_warm_relief",
                        "hidden_underlying_emotion": "fierce_hope_that_this_february_week_stays_free_of_another_ethics_wall",
                    },
                    "needs": ["Real food, warm steam heat, and an unhurried night with Roman before Friday starts"],
                    "intentions": "Walk Roman three blocks home past the dumpling counter and shut the door on winter.",
                    "internal_monologue": "He kept the napkin flat for three weeks and didn't ask one question about Alder. Whatever Brent Gallagher is up to in Scottsdale can wait until coffee tomorrow morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward the twelve-chair circle flares after spotting Kyle's car outside Meridian's glass lobby.",
                    "whole_life_pressure": "Wrapping Thursday's Scottsdale attendance sheet while balancing his CPA tax season.",
                    "sensory_perceptions": {
                        "sight": "An email confirmation from Meridian's Scottsdale press release showing their Brooklyn flagship launch.",
                        "hearing": "Ray Mendoza wiping down the espresso steam wand.",
                        "touch_and_kinesthetics": "Cool metal folding chair stacked cleanly against brick.",
                        "smell": "Guatemalan dark roast.",
                        "taste": "Bitter afternoon espresso.",
                    },
                    "triggered_memories": ["Beat 127 telling Brent Gallagher to keep his $85,000 wristband job."],
                    "emotions": {
                        "surface_emotion": "wry_steadfast_alertness",
                        "hidden_underlying_emotion": "sharp_frustration_watching_kyle_buy_a_1400_dollar_wellness_pitch",
                    },
                    "needs": ["Let Roman enjoy tonight with Hannah before giving him the Scottsdale and Williamsburg update at 8:10 AM EST"],
                    "intentions": "Hold his call until Friday morning so he does not ruin Roman's first night in Brooklyn.",
                    "internal_monologue": "Give him one clean night with Hannah first. Tomorrow morning he needs to know Meridian didn't just poach Kyle; they opened a glass palace fifteen minutes from her stoop.",
                    "offscreen_activity": "Photographs Meridian's Williamsburg flagship launch flyer beside Kyle's Scottsdale cancellation text to share with Roman Friday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": s129},
        "player_handoff": {
            "active_dilemma": "You arrived cleanly in Brooklyn honoring Feb 18 and both of you kept every work file sealed; after sharing dumplings on Franklin Avenue, her quiet Crown Heights walk-up waits with zero clocks until morning.",
            "prompt": "Step inside Hannah's warm Crown Heights bedroom at 9:15 PM EST with both phones powered off on the butcher block and meet her unhurriedly after three weeks apart.",
        },
    }
    beats.append((p129, b129))

    # =========================================================================
    # BEAT 130: Consensual Adult Sensual Sequence #1 (50% Soft-Erotic / 50% FTB)
    # (Thu Feb 18, 2027, 9:15 PM EST / Feb 19 02:15 UTC - Crown Heights Bedroom)
    # =========================================================================
    p130 = (
        "Two hours and forty-five minutes later at 9:15 PM EST (Friday 02:15 UTC), after clearing dumpling cartons from the butcher block and powering both phones completely dark beside the moka pot, steam heat ticks steadily inside Hannah's dim Crown Heights bedroom while snow softens against the brick sill. "
        "No press badge on her coat, no Scottsdale ledger in my pocket, and three weeks of desert miles finally closed down to inches. "
        "I step close beside the low bed, lift the dark knit sweater slowly over her shoulders onto the wooden chair, and let my warm palms rest steady along her waist as my lips brush the quiet pulse along her throat and collarbone, speaking low against her skin: "
        "\"Three weeks of desert highways and empty midnight kitchens, Hannah, and I did not cross two thousand four hundred miles to stand polite across a doorway. "
        "Both phones are dead in the kitchen, tomorrow morning can wait behind the deadbolt, and right now all I want is the warmth of your skin against my hands without a single clock between us. "
        "Stay slow with me tonight.\""
    )
    s130 = "\n".join([
        "INT. CROWN HEIGHTS APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamp glow softens plaster as Roman lifts HANNAH's sweater aside, palms warm at her waist, lips brushing her neck and collarbone.",
        "",
        "ROMAN",
        "Three weeks of desert highways and empty midnight kitchens, Hannah, and I did not cross two thousand four hundred miles to stand polite across a doorway. Both phones are dead in the kitchen, tomorrow morning can wait behind the deadbolt, and right now all I want is the warmth of your skin against my hands without a single clock between us. Stay slow with me tonight. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "crown_heights_brooklyn_bedroom", "emotional": "grounded_warm_anticipation -> unhurried_sensual_presence"}, "Roman drops all distance tension into warm, unperformed closeness with Hannah"),
        "",
        "Hannah turns inside his reach, kissing him unhurriedly.",
        "",
        "HANNAH",
        "Good, because if you had stood polite on my rug after twenty-two days apart, I would have shoved you straight back onto Franklin Avenue. Kiss me again right there, Roman, slow enough that I forget snow is falling outside that brick sill. God, feel how warm your palms turn against my ribs and waist when nobody from Manhattan or Scottsdale is sitting on the other end of a speakerphone. Look at us in this quiet room, zero armor left on either side. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "crown_heights_brooklyn_bedroom", "emotional": "unguarded_warm_relief -> deeply_present_desire"}, "Hannah meets Roman with complete emotional and physical parity"),
        "",
        "His lips trace her throat and collarbone as she eases him onto linen.",
        "",
        "HANNAH",
        "Right there, don't hurry past a single breath of it. Three whole weeks listening to strangers pitch angles across conference tables, and every single night I missed the real weight of your chest against mine, your fingertips caressing slow down my spine, your breath warming my ear with zero theater and zero scorecards. Keep your hands steady right where they are and stay close against me while the radiator ticks.",
        "",
        "She draws the duvet close, kissing him deeply before clicking the lamp dark.",
        "",
        "HANNAH",
        "No instruments tonight, Halek, no walls, no three thousand miles left in this room. Just warm skin, quiet breath, your mouth unhurried along my shoulder, and two stubborn adults who actually kept February eighteenth in ink. Do you realize how rare it feels not to measure a single sentence against a clock or a headline? Hold me right here until winter sunrise hits the brick.",
        "",
        "FADE TO BLACK.",
    ])
    b130 = {
        "turn_metadata": {
            "beat_id": 130,
            "scene_title": "Radiator Heat, Zero Instruments",
            "location_id": "crown_heights_brooklyn_bedroom",
            "in_world_timestamp": "2027-02-19T02:15:00Z",
            "in_world_day_label": "Thursday, Feb 18, 2027 - 9:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 129 (Thu 23:30Z -> Fri 02:15Z = Thu 9:15 PM EST); spatial move bar -> Crown Heights bedroom verified.",
            "why_cut_here": "Balances 50% non-graphic soft-erotic sensory warmth with 50% crisp HBO fade-to-black cutting straight into Friday morning's reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both Roman and Hannah want unhurried, unperformed physical and emotional presence after twenty-two days apart before Friday reopens both coasts.",
                    "what_if_they_fail": "They stay trapped in guarded crisis mode even when peacetime finally arrives.",
                    "why_now": "Night one of their locked Feb 18 week before Friday 9:00 AM returns both fronts.",
                },
                "value_charge_flip": "intimacy: long_distance_restraint -> unguarded_adult_parity",
                "active_opposition_and_clock": "Friday 8:10 AM Scottsdale update and 9:00 AM West 23rd Street Alder check-in waiting past sunrise.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Genuine adult closeness cannot be scripted, bottled, or scheduled around corporate schedules. SHOULD: Honor the quiet room completely while they have it.",
            "pressure_and_dilemma": "Hold full vulnerability wide awake knowing both demanding careers wake up again at sunrise.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Clean peacetime personal night; zero case overlap and both phones powered completely off.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Locked completely outside the bedroom until Friday morning on West 23rd Street.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Held outside until Marcus and Ray call Friday morning.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Both phones are off and tonight carries zero legal or editorial shadow"],
                    "falsely_believes": ["Their Feb 18 week will stay insulated from West 23rd Street's Alder investigation"],
                    "hides": ["Quiet awe at how thoroughly Roman outgrew Vegas scorekeeping"],
                    "must_not_know": ["About Meridian's Williamsburg launch or Kyle's Scottsdale defection"],
                    "nested_tom": ["Hannah knows Roman crossed the country without performing a single line to earn tonight."],
                },
            },
            "cause_and_effect": "Beat 129 Franklin Avenue reunion -> Because both power off their phones and meet without armor, they cement real peacetime intimacy before Season 3's storm hits -> Raises the real relational stakes when Friday's discoveries threaten their firewall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Turn breathless and passive or deliver a generic soap-opera speech.",
                    "original_chosen_reaction": "Keep her dry Brooklyn wit right beside unguarded physical warmth, demanding slowness and parity with zero scorecards.",
                    "new_light_reframe": "Contrasts genuine unscalable human warmth directly against Meridian's $1,400/mo lounges and Alder's retention algorithms without naming any theme aloud.",
                    "voice_fingerprint_check": "Crisp, witty, deeply grounded intimacy ('shoved you straight back onto Franklin Avenue', 'two stubborn adults who actually kept February eighteenth in ink').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Every old Vegas habit of steering a room is gone; simple warmth and breath anchor him completely.",
                    "whole_life_pressure": "None allowed inside this room until sunrise.",
                    "sensory_perceptions": {
                        "sight": "Soft amber paper-lamp light along Hannah's collarbone and dark hair.",
                        "hearing": "The quiet rhythmic tick of Brooklyn steam heat and snow against brick.",
                        "touch_and_kinesthetics": "Warmth of her waist and shoulders steady beneath his palms.",
                        "smell": "Clean wool, cedar soap, and winter air.",
                        "taste": "Warm skin and soft breath.",
                    },
                    "triggered_memories": ["Beat 125 quiet Phoenix bedroom three weeks ago."],
                    "emotions": {
                        "surface_emotion": "unhurried_sensual_presence",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_authentic_parity",
                    },
                    "needs": ["Hold tonight cleanly before Friday wakes up"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Letting go of twenty-two days of investigative vigilance feels startlingly safe.",
                    "whole_life_pressure": "8:25 AM subway train to West 23rd Street waits on the other side of sleep.",
                    "sensory_perceptions": {
                        "sight": "Amber shadows across pale plaster and Roman's steady gaze inches away.",
                        "hearing": "His unhurried voice warm against her neck.",
                        "touch_and_kinesthetics": "Steady palms warming her ribs and spine beneath linen.",
                        "smell": "Winter cotton and warm skin.",
                        "taste": "Soft unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 71 sleet tapping this exact Crown Heights glass in January."],
                    "emotions": {
                        "surface_emotion": "deeply_present_desire",
                        "hidden_underlying_emotion": "fierce_determination_not_to_let_distance_erode_what_is_real",
                    },
                    "needs": ["Stay fully present in this warm room until sunrise"],
                    "intentions": "Click the paper lamp dark and hold him close until winter morning.",
                    "internal_monologue": "No synthetic ghosts, no cameras across the street, just real warmth and two people who chose each other wide awake. Tomorrow can wait its turn.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s130},
        "player_handoff": {
            "active_dilemma": "Morning arrives clean and crisp across Crown Heights; after Hannah catches the 8:25 AM train to West 23rd Street, your powered-on phone lights up with Marcus and Ray Mendoza calling urgently from Scottsdale.",
            "prompt": "Fade in to Friday morning at 8:10 AM EST in Hannah's sunlit kitchen, watch her leave cleanly for West 23rd Street, and answer Marcus and Ray's call on speaker without dodging what Brent Gallagher just pulled.",
        },
    }
    beats.append((p130, b130))

    # =========================================================================
    # BEAT 131: Aftermath - The Scottsdale Seat & The Williamsburg Loft
    # (Fri Feb 19, 2027, 8:10 AM EST / 13:10 UTC - Crown Heights Kitchen)
    # =========================================================================
    p131 = (
        "Fade in ten hours and fifty-five minutes later at Friday, February 19 at 8:10 AM EST (6:10 AM MST in Arizona) as pale winter sun hits Hannah's scarred butcher-block table beside a burbling aluminum moka pot. "
        "Hannah kisses my temple cleanly by the doorway in her wool coat, zero work chatter crossing the kitchen, and heads down to the 2 train for West Twenty-Third Street. "
        "The second the deadbolt latches behind her, I power my phone back on and pick up Marcus and Ray Mendoza's early Scottsdale video call beside my coffee mug: "
        "\"Room is completely empty, Marcus, Ray, Hannah just caught the subway. "
        "You don't dial Brooklyn at six-ten in the morning Arizona time just to check my flight receipt. "
        "Give it to me straight: did Kyle actually cancel his Tuesday chair to sign with Meridian Brotherhood Collective up Scottsdale Road, and what is that flyer you texted me with a Brooklyn street address stamped across the bottom?\""
    )
    s131 = "\n".join([
        "FADE IN:",
        "",
        "INT. CROWN HEIGHTS KITCHEN - MORNING",
        "",
        "Pale sun stripes butcher block beside a steaming moka pot. HANNAH lifts her satchel at the door, smiling warmly before latching the deadbolt behind her.",
        "",
        "HANNAH",
        "Coffee's hot, spare keys are on the brass hook, and Claire expects my weekly Alder outline by noon so I am free by six. Enjoy a quiet Brooklyn morning, Halek, zero courtrooms on the docket today. See you for dinner. "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "deeply_present_desire -> crisp_morning_clarity"}, "Hannah leaves cleanly for West 23rd Street keeping work completely separate from home"),
        "",
        "The latch clicks shut. Roman taps his phone onto speaker as MARCUS (ON SCREEN) and RAY MENDOZA (ON SCREEN) appear beside Ray's roaster.",
        "",
        "ROMAN",
        "Room is completely empty, Marcus, Ray, Hannah just caught the subway. You don't dial Brooklyn at six-ten in the morning Arizona time just to check my flight receipt. Give it to me straight: did Kyle actually cancel his Tuesday chair to sign with Meridian Brotherhood Collective up Scottsdale Road, and what is that flyer you texted me with a Brooklyn street address stamped across the bottom? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "crown_heights_brooklyn_kitchen", "emotional": "unhurried_sensual_presence -> alert_daylight_focus"}, "Roman pivots from quiet morning directly into Meridian franchise encroachment"),
        "",
        "MARCUS (ON SCREEN)",
        "Not just cancelled his chair, Roman. Kyle signed a twelve-month Meridian Brotherhood membership at fourteen hundred dollars a month Tuesday afternoon after Brent Gallagher invited him to a free 'biometric readiness preview' five miles north of us. He texted me last night sounding weirdly rehearsed, saying twelve folding chairs felt 'unstructured' compared to Meridian's wearable heart-rate dashboard and clinical facilitator track. "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"knowledge_gained": "kyle_signed_1400_month_annual_meridian_contract_in_scottsdale"}, "Marcus confirms Brent Gallagher poached Gavin's younger brother Kyle onto a 12-month Meridian contract"),
        "",
        "Ray Mendoza slides a crisp folded screenshot right in front of the webcam lens.",
        "",
        "RAY MENDOZA (ON SCREEN)",
        "My roastery is holding steady, kid, eating my forty-two hundred from January and making full rent on the first, so don't worry about my door. Look at the bottom of Gallagher's Scottsdale press release instead. Meridian isn't staying in Arizona. Their flagship Brooklyn campus on North Sixth Street in Williamsburg opens its doors at two o'clock today with co-founder Doctor Jonah Beckwith hosting a public 'Open Belonging Salon.' That is fifteen minutes up the subway from where you are holding your coffee cup. "
        + sc("W", "object", "obj_meridian_brooklyn_flyer", 50, {"spatial_location": "roman_phone_crown_heights_kitchen", "functional_or_digital_state": "confirms_meridian_williamsburg_flagship_2pm_open_salon_hosted_by_dr_jonah_beckwith"}, "Ray exposes Meridian's Williamsburg Brooklyn flagship launch hosted by co-founder Dr. Jonah Beckwith"),
        "",
        "MARCUS (ON SCREEN)",
        "Gavin in Denver is going to lose his mind when he finds out his kid brother just signed sixteen thousand eight hundred dollars a year onto a credit card for a wrist strap. You do not have to play crusader on your week off, Roman, yet if Beckwith is standing fifteen minutes away in daylight at two o'clock, I would sure like to know who is actually steering Halvorsen's money. "
        + sc("N", "rule_or_effect", "trg_s3_loneliness_franchise_audit", 50, {"activation_status": "firing", "intensity_level": "kyle_poached_in_scottsdale_and_meridian_brooklyn_flagship_opens_2pm_williamsburg"}, "Meridian poaches Kyle in Scottsdale and launches Williamsburg campus fifteen minutes from Crown Heights", trigger_id="trg_s3_loneliness_franchise_audit", targets=["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"]),
    ])
    b131 = {
        "turn_metadata": {
            "beat_id": 131,
            "scene_title": "Aftermath: The Scottsdale Seat",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-02-19T13:10:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 8:10 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 55 minutes",
            "calendar_check": "Advances monotonically +10h55m from Beat 130 (02:15Z -> 13:10Z = Fri Feb 19, 8:10 AM EST / 6:10 AM MST); spatial continuity verified.",
            "why_cut_here": "Cuts right as Roman's Scottsdale craft crisis lands literally fifteen minutes away in Brooklyn at 2:00 PM today.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus and Ray want Roman to know Meridian poached Kyle onto a $16,800/year contract and opened a Williamsburg flagship fifteen minutes away.",
                    "what_if_they_fail": "Meridian quietly cannibalizes Roman's honest Scottsdale circle under slick clinical language while expanding unchecked.",
                    "why_now": "Dr. Jonah Beckwith's public Williamsburg Open Belonging Salon starts in under six hours at 2:00 PM EST.",
                },
                "value_charge_flip": "brooklyn_peacetime: insulated -> encroached",
                "active_opposition_and_clock": "Meridian's $1,400/month annual contract poaching Kyle + 2:00 PM Williamsburg flagship salon + Roman's promise not to turn his Feb 18 week into a crusade.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Meridian poached Gavin's younger brother completely legally using glossy biometric wellness language and opened right next door in Brooklyn. SHOULD: Roman wants to protect his Feb 18 week with Hannah without ignoring a $16,800/year trap.",
            "pressure_and_dilemma": "Attend Beckwith's public 2:00 PM Williamsburg salon to inspect the machine firsthand, risking turning his rare Brooklyn week with Hannah into another campaign, or stay away and let Gallagher strip his Scottsdale circle.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah left cleanly for West 23rd Street; Roman still has zero idea Meridian links back to her Alder Social Systems probe.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Runs parallel on West 23rd Street this morning; unknown overlap looms.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Fires live: Kyle signed a $1,400/month annual Meridian contract and Meridian's Brooklyn flagship opens at 2:00 PM in Williamsburg.",
                },
            ],
            "who_knows_what": {
                "npc_marcus": {
                    "knows": ["Kyle signed a 12-month $1,400/mo contract with Meridian Scottsdale", "Meridian opens its Williamsburg flagship at 2:00 PM today with Dr. Jonah Beckwith"],
                    "falsely_believes": ["Meridian is strictly funded by Halvorsen's real-estate circle without any Silicon Valley dating-app tie"],
                    "hides": ["Genuine sting that Kyle called their honest circle 'unstructured'"],
                    "must_not_know": ["About Hannah's Alder Social Systems investigation"],
                    "nested_tom": ["Marcus knows Roman will hate interrupting his Brooklyn week, yet doubts Roman can ignore Kyle signing $16,800 onto a credit card."],
                },
                "npc_ray_mendoza": {
                    "knows": ["His roastery stays solvent after eating his $4,200 January loss", "Meridian opened fifteen minutes from Hannah's apartment"],
                    "falsely_believes": ["Checking out a public salon is harmless curiosity"],
                    "hides": ["Quiet pride that his shop held steady on honest rent"],
                    "must_not_know": ["Anything about Alder Social Systems"],
                    "nested_tom": ["Ray thinks Roman deserves to see who is bankrolling Gallagher face to face."],
                },
            },
            "cause_and_effect": "Beat 130 quiet reunion -> Because Roman powers his phone on after Hannah leaves, Marcus and Ray hit him with Kyle's $16,800/year poaching and Meridian's 2:00 PM Williamsburg opening -> Pulls Season 3's franchise conflict physically into Brooklyn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Demand Roman fly back to Phoenix immediately to stop Kyle.",
                    "original_chosen_reaction": "Give Roman the exact annual dollar math ($16,800/yr) and the local Williamsburg address, leaving the choice cleanly in Roman's hands without guilt-tripping his week off.",
                    "new_light_reframe": "Establishes Meridian's slick therapeutic vocabulary ('biometric readiness preview', 'unstructured') as far subtler than loud Vegas PUA hustles.",
                    "voice_fingerprint_check": "CPA precision ('sixteen thousand eight hundred dollars a year onto a credit card', 'sounded weirdly rehearsed').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Kyle parrot corporate wellness jargon hits a deeper nerve than any Strip insult ever did.",
                    "whole_life_pressure": "Wants to protect his rare five days in Brooklyn with Hannah while watching a student he promised Gavin to treat squarely get locked into $16,800/yr.",
                    "sensory_perceptions": {
                        "sight": "Bright Brooklyn morning sun over Hannah's spare keys on the brass hook and Meridian's sleek press flyer on his phone.",
                        "hearing": "The low whistle of Ray's roastery boiler over speakerphone.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting between his palms.",
                        "smell": "Fresh moka espresso.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Beat 63 reading Gavin's Denver email trusting Roman with his younger brother Kyle."],
                    "emotions": {
                        "surface_emotion": "alert_daylight_focus",
                        "hidden_underlying_emotion": "sharp_quiet_anger_at_clinical_jargon_disguising_the_same_loneliness_tax",
                    },
                    "needs": ["Verify who Dr. Jonah Beckwith actually is before deciding whether to engage"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Energized after an unguarded night, focused sharply on verifying her San Jose telemetry tip.",
                    "whole_life_pressure": "Noon outline deadline with Claire Bennett on West 23rd Street.",
                    "sensory_perceptions": {
                        "sight": "Subway tiles blurring past the 2 train window.",
                        "hearing": "Steel rails clattering toward Manhattan.",
                        "touch_and_kinesthetics": "Canvas work satchel steady on her lap.",
                        "smell": "Cold wool and damp concrete.",
                        "taste": "Moka coffee lingering.",
                    },
                    "triggered_memories": ["Beat 126 circling Feb 18 on Roman's Phoenix calendar."],
                    "emotions": {
                        "surface_emotion": "crisp_morning_clarity",
                        "hidden_underlying_emotion": "quiet_determination_to_keep_alder_completely_clean_of_personal_overlap",
                    },
                    "needs": ["Lock her Friday Alder Social Systems outline with Claire before noon"],
                    "intentions": "Review anonymized San Jose retention-model screenshots with West 23rd Street data editors.",
                    "internal_monologue": "Clear the Alder outline by noon, keep the firewall invisible because Roman has zero connection to Silicon Valley dating apps, and actually enjoy a Friday night in Brooklyn.",
                    "offscreen_activity": "Rides the 2 train to West 23rd Street to review leaked Alder Social Systems match-throttling metrics with Claire Bennett.",
                },
            ],
        },
        "screenplay_beat": {"script": s131},
        "player_handoff": {
            "active_dilemma": "Meridian poached Gavin's younger brother Kyle onto a $16,800/year contract in Scottsdale and opens its Williamsburg flagship fifteen minutes away at 2:00 PM; before you even finish breakfast, an Austin 512 number you haven't seen since November flashes on your screen.",
            "prompt": "Walk down to a quiet Franklin Avenue diner at 11:40 AM EST and take Tarek Haddad's unexpected call from Austin without dropping your guard or pretending old Vegas history vanished.",
        },
    }
    beats.append((p131, b131))

    # =========================================================================
    # BEAT 132: Cross-Season Callback (Beat 1 & Beat 59) - The Austin Freight Line
    # (Fri Feb 19, 2027, 11:40 AM EST / 16:40 UTC - Franklin Ave Diner, Brooklyn)
    # =========================================================================
    p132 = (
        "Three hours and thirty minutes later at 11:40 AM EST (10:40 AM CST in Texas), I sit in a scratched corner booth at a Franklin Avenue diner over plain eggs and black coffee while snow melts off the glass. "
        "My phone vibrates with a 512 Austin number I have not heard from since Tarek Haddad threw a crisp hundred-dollar bill on a Sahara Avenue Formica counter in November to settle our Beat One Carbone prime-rib wager and swore never to look me up in Texas. "
        "I tap speakerphone low beside my napkin and greet him straight without softening three years of scar tissue: "
        "\"Last time we spoke off Sahara Avenue, Tarek, you told me to buy a steak on the drive home and lose your number forever. "
        "You are selling diesel freight logistics for your uncle in Austin, so do not waste my coffee telling me you missed my company. "
        "Tell me bluntly why a five-one-two number is ringing me in Brooklyn two hours before Meridian Brotherhood Collective opens a glass loft fifteen minutes from my booth.\""
    )
    s132 = "\n".join([
        "INT. FRANKLIN AVENUE DINER, BROOKLYN - LATE MORNING",
        "",
        "Winter slush streaks plate glass beside Roman's coffee mug. TAREK (V.O.) laughs dryly over highway traffic noise from Austin.",
        "",
        "ROMAN",
        "Last time we spoke off Sahara Avenue, Tarek, you told me to buy a steak on the drive home and lose your number forever. You are selling diesel freight logistics for your uncle in Austin, so do not waste my coffee telling me you missed my company. Tell me bluntly why a five-one-two number is ringing me in Brooklyn two hours before Meridian Brotherhood Collective opens a glass loft fifteen minutes from my booth. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "franklin_ave_diner_brooklyn"}, "Roman takes Tarek's unexpected Austin call before deciding on Meridian's 2 PM Williamsburg salon"),
        "",
        "TAREK (V.O.)",
        "Relax, maestro, I didn't call to join your twelve-chair prayer group, and I still haven't forgiven you for torching four-thousand-dollar weekends. I called because last night a guy named Brent Gallagher bought me a sixty-dollar ribeye on Congress Avenue trying to recruit me to run Meridian Brotherhood Collective's Austin 'Renewal Conversion Desk' at a hundred and ten grand plus commission. "
        + sc("M", "person_or_agent", "npc_tarek", 50, {"location": "austin_texas_freight_office", "emotional": "abrasive_unsentimental_concession -> wry_cynical_amusement", "knowledge_gained": "brent_gallagher_tried_recruiting_tarek_to_run_meridian_austin_renewal_desk"}, "Tarek reveals Brent Gallagher tried recruiting him in Austin to run Meridian's renewal conversion desk"),
        "",
        "A truck horn blares faintly behind Tarek's dry chuckle.",
        "",
        "TAREK (V.O.)",
        "Funny thing, Halek: Gallagher didn't pitch me nightclub openers. He slid over a linen-bound wellness manual full of cortisol scores, 'emotional readiness benchmarks,' and twelve-month auto-renewing agreements. Took me three minutes to spot the exact same Vegas scarcity engine we used to run on lonely coders, except these guys wear brushed cotton and charge sixteen thousand eight hundred dollars a year with a lawyer backing the cancellation wall!",
        "",
        "TAREK (V.O.)",
        "I turned him down, before you ask. Not because I turned into a saint like you, Roman. Because my uncle's freight dispatchers actually sleep at night, and after Judge Castellano almost put me in Clark County stripes, I recognize a dressed-up trap when somebody waves Greg Halvorsen's Scottsdale seed money across a steakhouse table. "
        + sc("M", "person_or_agent", "npc_tarek", 25, {"social_relational": "declines_meridian_austin_offer_staying_clean_in_freight_sales"}, "Tarek refuses Meridian's $110k pitch out of unsentimental self-preservation"),
        "",
        "Paper rustles sharply on Tarek's dashboard.",
        "",
        "TAREK (V.O.)",
        "Here is why I bothered dialing you, and after this we really are done forever. On slide nine of Gallagher's Austin conversion deck, he bragged that Meridian barely spends a dime on cold ads because their 'upstream behavioral partner' in San Francisco flags high-churn single men right when they cancel paid dating-app tiers. Sounds like your old Scottsdale nemesis Halvorsen didn't just copy your workshop, partner. They plugged it into Silicon Valley. Enjoy Brooklyn, and lose this number for real this time. "
        + sc("M", "person_or_agent", "pc_roman", 50, {"knowledge_gained": "meridian_austin_deck_boasts_upstream_san_francisco_dating_app_churn_targeting_partner"}, "Roman learns Meridian's conversion deck relies on an upstream San Francisco dating-app churn partner"),
    ])
    b132 = {
        "turn_metadata": {
            "beat_id": 132,
            "scene_title": "The Austin Freight Line",
            "location_id": "franklin_ave_diner_brooklyn",
            "in_world_timestamp": "2027-02-19T16:40:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 11:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h30m from Beat 131 (13:10Z -> 16:40Z = Fri 11:40 AM EST / 10:40 AM CST); spatial continuity verified.",
            "why_cut_here": "Cuts the instant Tarek's unsentimental Season 1 callback plants the bomb: Meridian's acquisition funnel plugs straight into a San Francisco dating-app churn pipeline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to know why Tarek broke his Sahara Avenue silence; Tarek wants to drop an unsentimental warning about Gallagher's dressed-up scarcity funnel without getting dragged back into Roman's orbit.",
                    "what_if_they_fail": "Roman walks blind into Dr. Jonah Beckwith's 2:00 PM Williamsburg salon thinking Meridian is merely a pretentious Scottsdale wellness club.",
                    "why_now": "Meridian's Williamsburg Open Belonging Salon opens in two hours and twenty minutes.",
                },
                "value_charge_flip": "threat_scope: local_franchise -> interstate_behavioral_pipeline",
                "active_opposition_and_clock": "Hidden San Francisco dating-app churn partner feeding Meridian's $16,800/yr funnel + 2:00 PM Williamsburg opening + looming firewall collision with Hannah's Alder probe.",
                "someone_behaves_badly": "Tarek stays prickly and unsentimental, mocking Roman's 'twelve-chair prayer group' and refusing any reconciliation before hanging up.",
            },
            "core_problem": "IS: Even a former Vegas hustler like Tarek recognizes Meridian's wellness rhetoric as old scarcity mechanics scaled with corporate lawyers and Silicon Valley churn feeds. SHOULD: Roman must verify what Meridian is actually selling without triggering a careless firewall breach with Hannah.",
            "pressure_and_dilemma": "Roman now hears an unmistakable echo of Hannah's San Francisco dating-app beat — forcing him to investigate Meridian strictly through public doors without ever fishing inside Hannah's notebooks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Tarek's unverified 'San Francisco dating-app partner' rumor puts the standing firewall on yellow alert before Roman even steps into Williamsburg.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "First oblique intersection: Tarek's Austin slide-nine clue points toward the exact San Francisco dating-app sector Hannah is auditing right now.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Confirms Meridian's 12-city rollout uses aggressive renewal-desk conversion scripts and punitive cancellation clauses across Scottsdale, Austin, and Brooklyn.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Brent Gallagher tried to recruit him for Meridian's Austin Renewal Conversion Desk at $110k plus commission", "Slide 9 cited an upstream San Francisco dating-app churn partner", "Greg Halvorsen's Scottsdale investors back Meridian"],
                    "falsely_believes": ["Roman has zero connection to any San Francisco dating-app investigation"],
                    "hides": ["Grudging relief that he stayed straight in Austin freight sales instead of biting Gallagher's ribeye hook"],
                    "must_not_know": ["That Hannah is actively investigating Alder Social Systems for Pacific Monthly"],
                    "nested_tom": ["Tarek believes Roman will appreciate the dry irony of Vegas hustlers putting on brushed cotton and quoting cortisol scores."],
                },
            },
            "cause_and_effect": "Beat 59 Tarek Austin move + Beat 131 Williamsburg flyer -> Because Brent Gallagher foolishly tried recruiting Tarek in Austin, Tarek clocks the dressed-up scarcity trap and tips Roman to Meridian's upstream San Francisco dating-app churn feed -> Arms Roman walking straight into Dr. Jonah Beckwith's 2:00 PM Williamsburg loft.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Apologize for Season 1 and volunteer to go undercover inside Meridian Austin for Roman.",
                    "original_chosen_reaction": "Stay abrasive, refuse any saintly alliance, admit he turned down $110k strictly because he prefers sleeping cleanly after Judge Castellano, drop slide 9 out of cynical irony, and hang up for good.",
                    "new_light_reframe": "Gives Season 1's sharpest cynic an earned adult evolution while delivering a devastating structural diagnosis of Meridian's business model.",
                    "voice_fingerprint_check": "Unmistakable Tarek cadence ('twelve-chair prayer group', 'sixty-dollar ribeye on Congress Avenue', 'lose this number for real this time').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Tarek mention an upstream San Francisco dating-app partner immediately triggers his protective radar for Hannah's West 23rd Street byline.",
                    "whole_life_pressure": "Two hours until Meridian's 2:00 PM public Williamsburg salon; promised Hannah a clean Brooklyn dinner at six.",
                    "sensory_perceptions": {
                        "sight": "Cold diner eggs, wet Brooklyn slush outside, and his phone showing Austin's 512 call timer.",
                        "hearing": "Tarek's dry sarcastic bark over Texas diesel traffic.",
                        "touch_and_kinesthetics": "Chipped porcelain mug warming his right thumb.",
                        "smell": "Griddle butter and wet wool coats.",
                        "taste": "Sharp diner coffee.",
                    },
                    "triggered_memories": ["Beat 1 betting Tarek prime rib at Carbone; Beat 59 Tarek slapping a $100 bill on Sahara Avenue Formica."],
                    "emotions": {
                        "surface_emotion": "razor_analytical_alertness",
                        "hidden_underlying_emotion": "cold_premonition_that_hannahs_alder_beat_and_meridian_are_about_to_collide",
                    },
                    "needs": ["Inspect Meridian's public 2:00 PM Williamsburg salon under his own name before jumping to conclusions"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Dry amusement at spotting an old Vegas con dressed up like a yoga studio.",
                    "whole_life_pressure": "Two flatbed freight quotes due before noon CST.",
                    "sensory_perceptions": {
                        "sight": "I-35 traffic glaring off his truck hood.",
                        "hearing": "Dispatch radio crackling softly on the passenger seat.",
                        "touch_and_kinesthetics": "Warm leather steering wheel.",
                        "smell": "Black coffee and highway diesel.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": ["Beat 30 Judge Castellano assessing $2,500 sanctions in Clark County Courtroom 14."],
                    "emotions": {
                        "surface_emotion": "wry_cynical_amusement",
                        "hidden_underlying_emotion": "quiet_unsentimental_satisfaction_staying_clean_in_texas",
                    },
                    "needs": ["Close his noon freight manifest and stay permanently out of Roman's fights"],
                    "intentions": "Delete Roman's thread and get back to Austin logistics.",
                    "internal_monologue": "Sixty-dollar ribeye and a cortisol dashboard. Unbelievable. Have fun with the linen-slack hustlers, Halek; I got two flatbeds heading for Dallas.",
                    "offscreen_activity": "Returns to his uncle's Austin freight brokerage desk and stays cleanly outside New York.",
                },
            ],
        },
        "screenplay_beat": {"script": s132},
        "player_handoff": {
            "active_dilemma": "Tarek's Austin warning points straight to a San Francisco dating-app churn pipeline feeding Meridian's $16,800/year lounges; in two hours, Meridian's Williamsburg flagship opens its doors to the public fifteen minutes away.",
            "prompt": "Walk openly under your own name into Meridian Brotherhood Collective's Williamsburg Open Belonging Salon at 2:15 PM EST and test co-founder Dr. Jonah Beckwith in broad daylight without touching a single hidden mic or trick.",
        },
    }
    beats.append((p132, b132))

    # =========================================================================
    # BEAT 133: Fresh Adult Antagonist - Fourteen Hundred Dollars for Breath
    # (Fri Feb 19, 2027, 2:15 PM EST / 19:15 UTC - Meridian Flagship, Williamsburg)
    # =========================================================================
    p133 = (
        "Two hours and thirty-five minutes later at 2:15 PM EST (19:15 UTC), I walk openly under my own name into Meridian Brotherhood Collective's sunlit flagship loft on North Sixth Street in Williamsburg: travertine oat-milk espresso bar, brushed cedar acoustic slats, matte-black biometric wristbands glowing softly on velvet trays, and thirty well-dressed men browsing clinical 'Belonging Readiness' brochures. "
        "Near the glass billing desk, I notice a tired thirty-five-year-old member arguing tightly in low tones with a receptionist over a printed membership sheet before Brent Gallagher spots me across the loft and steers co-founder Dr. Jonah Beckwith (forty-three, warm brushed-cotton overshirt, calm Chicago clinical poise, zero Strip flash) straight over. "
        "I keep both hands open at my sides, decline the complimentary wristband tray without dramatics, and address Dr. Beckwith plainly: "
        "\"Roman Halek, no fake badge and no hidden recorder, Doctor Beckwith. "
        "Your regional director Mr. Gallagher already knows my twelve folding chairs in Scottsdale, since he just signed one of my Tuesday students onto a fourteen-hundred-dollar-a-month annual contract five miles up the road. "
        "Greg Halvorsen's Scottsdale syndicate tried writing me a forty-five-thousand-dollar retreat check back in November, and I pushed it back across a coffee counter. "
        "Tell me plainly in broad daylight: why does a former couples therapist need biometric wrist sensors and a sixteen-thousand-eight-hundred-dollar annual lock-in to teach grown men how to sit in a room without pretending?\""
    )
    s133 = "\n".join([
        "INT. MERIDIAN BROTHERHOOD FLAGSHIP, WILLIAMSBURG - AFTERNOON",
        "",
        "Eucalyptus steam drifts over black wristbands. TREVOR O'MALLEY, 35, argues at billing as BRENT GALLAGHER stiffens beside DR. JONAH BECKWITH, 43.",
        "",
        "ROMAN",
        "Roman Halek, no fake badge and no hidden recorder, Doctor Beckwith. Your regional director Mr. Gallagher already knows my twelve folding chairs in Scottsdale, since he just signed one of my Tuesday students onto a fourteen-hundred-dollar-a-month annual contract five miles up the road. Greg Halvorsen's Scottsdale syndicate tried writing me a forty-five-thousand-dollar retreat check back in November, and I pushed it back across a coffee counter. Tell me plainly in broad daylight: why does a former couples therapist need biometric wrist sensors and a sixteen-thousand-eight-hundred-dollar annual lock-in to teach grown men how to sit in a room without pretending? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "meridian_williamsburg_flagship", "emotional": "razor_analytical_alertness -> calm_direct_confrontation"}, "Roman confronts Dr. Jonah Beckwith openly inside Meridian's Williamsburg flagship"),
        "",
        "BRENT GALLAGHER",
        "Mr. Halek, this is a curated membership salon, not an open debate floor, and if your Scottsdale attendee chose a superior program freely, that is market competition. Please keep your voice down near our guests. "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 25, {"location": "meridian_williamsburg_flagship", "emotional": "predatory_polite_warning -> tight_protective_irritation"}, "Brent Gallagher attempts to shield Meridian's Williamsburg salon from Roman's scrutiny"),
        "",
        "Jonah Beckwith steps past Gallagher with calm clinical warmth.",
        "",
        "JONAH BECKWITH",
        "Easy, Brent. Actually, I read both of Pacific Monthly's profiles cover to cover, Roman, and I respected your candor enough to send Greg Halvorsen's partners a memo after you turned down his forty-five grand. You proved the Vegas pickup circus was bankrupt, yet twelve folding chairs in an Arizona coffee shop helps exactly twelve men a month while ten million isolated thirty-somethings are rotting on dating apps. "
        + sc("W", "person_or_agent", "npc_jonah_beckwith", 50, {"location": "meridian_williamsburg_flagship", "age": 43, "role": "cofounder_chief_clinical_officer_meridian_brotherhood_collective", "emotional": "disarming_clinical_poise -> earnest_philosophical_challenge"}, "Dr. Jonah Beckwith enters the board acknowledging Halvorsen's post-Beat-60 seed backing"),
        "",
        "Jonah lifts a matte-black Presence Band cleanly.",
        "",
        "JONAH BECKWITH",
        "Twelve years running a Chicago group practice taught me one brutal truth about lonely men, Roman: without financial skin in the game and objective heart-rate variability feedback, eighty percent quit the exact week honest vulnerability feels uncomfortable. Our annual commitment keeps men inside the work long enough to change, and our investors fund clean sanctuaries across twelve cities instead of strip-mall folding chairs.",
        "",
        "Trevor O'Malley folds his contract sharply, locking eyes with Roman before stepping outside.",
        "",
        "JONAH BECKWITH",
        "Stay for the three o'clock breathwork circle if you like, Roman, completely on the house. Just stop confusing small scale with moral superiority. Some problems are too big for twelve chairs and a pot of drip coffee. "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 25, {"location": "north_sixth_street_williamsburg", "age": 35, "role": "greenpoint_operations_analyst_meridian_member", "emotional": "frustrated_trapped_fatigue -> alert_recognition"}, "Trevor O'Malley recognizes Roman from Pacific Monthly and steps outside waiting"),
    ])
    b133 = {
        "turn_metadata": {
            "beat_id": 133,
            "scene_title": "Fourteen Hundred Dollars for Breath",
            "location_id": "meridian_williamsburg_flagship",
            "in_world_timestamp": "2027-02-19T19:15:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 2:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m from Beat 132 (16:40Z -> 19:15Z = Fri 2:15 PM EST); spatial move Crown Heights -> Williamsburg verified.",
            "why_cut_here": "Cuts cleanly after Beckwith makes a genuinely persuasive, disturbingly articulate case for industrialized wellness—while Trevor O'Malley's quiet billing dispute steps outside onto North Sixth Street.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to expose whether Beckwith is a slick hustler; Beckwith wants to neutralize Roman effortlessly by framing twelve-chair craft as quaint nostalgia.",
                    "what_if_they_fail": "Roman realizes legal/moral outrage cannot touch a calm clinician backed by clean venture disclaimers.",
                    "why_now": "Meridian's Williamsburg launch brings Halvorsen's Scottsdale ecosystem straight into Hannah's borough.",
                },
                "value_charge_flip": "moral_clarity: simple_con_man -> articulate_ideological_adversary",
                "active_opposition_and_clock": "Dr. Jonah Beckwith's genuinely persuasive clinical branding + Trevor O'Malley waiting outside on North Sixth Street.",
                "someone_behaves_badly": "Brent Gallagher tries to brush Roman off as an irrelevant small-shop rival before Beckwith smoothly overrides him.",
            },
            "core_problem": "IS: Unlike Rafael Solis or Victor Delgado, Jonah Beckwith sounds calm, clinical, and genuinely convinced he is helping lonely men at scale. SHOULD: Genuine human agency cannot be measured by a wristband or locked inside an annual subscription.",
            "pressure_and_dilemma": "How do you challenge a legal, polite wellness franchise whose founder genuinely believes scale justifies locking members in? Answer waits on the sidewalk with Trevor O'Malley.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman entered an open public salon under his own name; zero press or Alder contact yet.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Jonah's remark about 'ten million isolated thirty-somethings rotting on dating apps' foreshadows the hidden board link.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Direct Beat 60 callback confirmed: Halvorsen's syndicate funded Meridian right after Roman rejected his $45,000 check.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Roman rejected Greg Halvorsen's $45,000 Scottsdale check in November", "Meridian signed Kyle in Scottsdale", "He privately advises Alder Social Systems on behavioral retention"],
                    "falsely_believes": ["Roman is merely an idealistic small-room teacher nostalgic for strip-mall coffee shops"],
                    "hides": ["His paid seat on Alder Social Systems' Behavioral Retention Advisory Board and Meridian's punitive $4,200 exit-buyout math"],
                    "must_not_know": ["That Roman already spoke to Tarek about slide 9 or that Hannah is auditing Alder Social Systems"],
                    "nested_tom": ["Jonah believes Roman expected a sleazy promoter and will lose footing facing a calm clinician."],
                },
                "npc_trevor_omalley": {
                    "knows": ["Meridian just denied his cancellation request citing his wristband 'Readiness Index'", "Roman Halek is the exact former coach from Pacific Monthly's Loneliness Invoice"],
                    "falsely_believes": ["Roman might be in Brooklyn consulting on a competing workshop"],
                    "hides": ["Embarrassment at getting trapped in a $16,800/year contract after trying to avoid toxic pickup scams"],
                    "must_not_know": ["Anything about Hannah Cole or Alder's San Jose telemetry leak"],
                    "nested_tom": ["Trevor thinks Roman actually saw past the eucalyptus veneer at the billing desk."],
                },
            },
            "cause_and_effect": "Beat 132 Tarek Austin clue -> Because Roman walks openly into Meridian's Williamsburg launch, Dr. Jonah Beckwith confirms Halvorsen's post-Beat-60 backing while Trevor O'Malley spots Roman during a blocked cancellation -> Leads directly to Trevor laying the biometric cancellation trap bare on Bedford Avenue.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Sneer like a greedy villain and have security throw Roman out of the Williamsburg loft.",
                    "original_chosen_reaction": "Welcome Roman calmly, cite Pacific Monthly with genuine respect, and dismantle small-scale purity with articulate clinical language while offering him a complimentary seat.",
                    "new_light_reframe": "Makes Season 3's antagonist far more formidable and realistic than a cartoon hustler.",
                    "voice_fingerprint_check": "Measured, articulate therapist-founder syntax ('objective heart-rate variability feedback', 'stop confusing small scale with moral superiority').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Jonah's calm reasonableness feels far more dangerous than Delgado's Miami swagger ever was.",
                    "whole_life_pressure": "Three hours before his Friday dinner with Hannah; noticed Trevor's clipped argument at the glass billing desk.",
                    "sensory_perceptions": {
                        "sight": "Matte-black wristbands on velvet trays, brushed cedar acoustic slats, and Trevor folding his contract sharply by the door.",
                        "hearing": "Soft ambient cello and Jonah's unhurried Chicago baritone.",
                        "touch_and_kinesthetics": "Warm loft air after freezing Williamsburg wind.",
                        "smell": "Eucalyptus diffuser and steamed oat milk.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 check back across Ray's cedar counter."],
                    "emotions": {
                        "surface_emotion": "calm_direct_confrontation",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_trevor_was_arguing_at_the_billing_desk",
                    },
                    "needs": ["Step outside and talk straight to the member who just walked out clutching his contract"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jonah_beckwith",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine pride in his clinical pedigree blinds him to how coercive his investors' retention clauses actually feel on the floor.",
                    "whole_life_pressure": "Series B investor walkthrough in ten days requires 92% twelve-month Brooklyn cohort retention.",
                    "sensory_perceptions": {
                        "sight": "Roman's plain charcoal coat standing out against thirty linen-clad prospects.",
                        "hearing": "Gallagher exhaling tightly beside his elbow.",
                        "touch_and_kinesthetics": "Smooth matte silicone of the Presence Band between his fingers.",
                        "smell": "Cedar oil and espresso.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Leaving his exhausted Chicago couples-therapy practice in 2024 when half his clients couldn't get insurance authorization."],
                    "emotions": {
                        "surface_emotion": "earnest_philosophical_challenge",
                        "hidden_underlying_emotion": "quiet_competitive_irritation_that_roman_still_draws_respect_with_twelve_chairs",
                    },
                    "needs": ["Keep the Williamsburg launch spotless and preserve investor confidence"],
                    "intentions": "Lead the 3:00 PM breathwork salon smoothly and tell Gallagher later to monitor whether Roman poaches any Brooklyn prospects.",
                    "internal_monologue": "He really thinks twelve folding chairs solves a national epidemic. Charming, honest, and completely unscalable. Let him watch how real capital builds belonging.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s133},
        "player_handoff": {
            "active_dilemma": "Dr. Jonah Beckwith sounded disarmingly sincere inside his eucalyptus-scented loft, yet the 35-year-old member you spotted arguing at the billing desk just stepped out onto North Sixth Street clutching his printed contract.",
            "prompt": "Follow Trevor O'Malley two blocks to a plain Bedford Avenue coffee counter at 3:20 PM EST, skip every sales pitch, and ask him cleanly what Meridian's billing desk just told him.",
        },
    }
    beats.append((p133, b133))

    # =========================================================================
    # BEAT 134: Planting New Trigger 1 - The Readiness Clause
    # (Fri Feb 19, 2027, 3:20 PM EST / 20:20 UTC - Bedford Ave Coffee Counter)
    # =========================================================================
    p134 = (
        "An hour and five minutes later at 3:20 PM EST (20:20 UTC), I sit beside Trevor O'Malley (thirty-five, worn Patagonia fleece, Greenpoint operations analyst) along a narrow steamed-glass coffee counter on Bedford Avenue two blocks from Meridian's loft. "
        "He unclips his matte-black Presence Band, drops it beside a creased twelve-page Meridian Brotherhood annual agreement, and stares at me half-guarded, half-exhausted. "
        "I keep my tone plain with zero coaching posture and point once at paragraph nine on his folded page: "
        "\"I am not pitching you a workshop, Trevor, and I am not taking notes for a magazine. "
        "One of my Scottsdale students just signed that exact fourteen-hundred-dollar-a-month sheet four days ago, and I just listened to Doctor Beckwith swear the annual commitment exists for your own mental health. "
        "Show me plainly what that glass billing desk just quoted you when you tried to cancel, and tell me straight how you even heard about Meridian Brotherhood Collective in the first place.\""
    )
    s134 = "\n".join([
        "INT. BEDFORD AVENUE COFFEE COUNTER, WILLIAMSBURG - AFTERNOON",
        "",
        "Cold rain mists the window. TREVOR O'MALLEY drops his matte-black wristband beside a creased contract, tapping paragraph nine.",
        "",
        "ROMAN",
        "I am not pitching you a workshop, Trevor, and I am not taking notes for a magazine. One of my Scottsdale students just signed that exact fourteen-hundred-dollar-a-month sheet four days ago, and I just listened to Doctor Beckwith swear the annual commitment exists for your own mental health. Show me plainly what that glass billing desk just quoted you when you tried to cancel, and tell me straight how you even heard about Meridian Brotherhood Collective in the first place. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "bedford_ave_coffee_counter_williamsburg"}, "Roman listens directly to Trevor O'Malley's firsthand experience inside Meridian"),
        "",
        "TREVOR O'MALLEY",
        "Read paragraph nine, Mr. Halek. I actually read Pacific Monthly's piece about Vegas last fall because I got divorced in twenty twenty-five and hated all that toxic pickup garbage online. When Meridian opened their beta lounge here in November promising non-toxic clinical community, I thought I was being the responsible adult. Then last month I met a real woman at my running club in McCarren Park, actually started having normal Tuesday dinners, and realized I didn't need four weekly vulnerability circles anymore. "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 50, {"location": "bedford_ave_coffee_counter_williamsburg", "emotional": "alert_recognition -> blunt_cornered_candor"}, "Trevor explains how Meridian's non-toxic branding drew him in honestly after divorce"),
        "",
        "Trevor flips to page eleven, highlighting a boxed fee table in yellow ink.",
        "",
        "TREVOR O'MALLEY",
        "When I asked to cancel at month four, their coordinator pointed to Clause Nine-B: a four-thousand-two-hundred-dollar early-exit buyout unless I pass an 'Emotional Readiness Exit Review' scored off this wristband's heart-rate telemetry. Funny coincidence, right? Two days after I requested cancellation, my dashboard flagged 'elevated autonomic avoidance drift,' failed my exit review, and Brent Gallagher's rep pitched me an extra six-month Tier Two stabilization track instead! "
        + sc("N", "rule_or_effect", "trg_s3_biometric_cancellation_trap", 75, {"name": "The Twelve-Month Readiness Lock", "activation_status": "active", "condition": "Meridian Brotherhood Collective's $1,400/month annual agreement enforces a punitive $4,200 early-exit buyout unless a member passes a subjective biometric Emotional Readiness Exit Review scored by Meridian facilitators, turning clinical language into a legal subscription cage.", "exceptions": ["Voidable only if members prove deceptive behavioral-data brokerage under NY/AZ consumer law or force public voluntary release", "Standard breach-of-contract suits remain legally enforceable if members simply stop paying"], "hard_invariants": ["Roman refuses to coach members into faking biometric metrics or risking collection judgments", "Any challenge must preserve adult agency rather than replacing one dependency with another"], "intensity_driver": "trevor_failed_exit_review_and_kyle_locked_into_same_annual_clause", "cooldown_or_timer_hours": 168.0}, "Planted trg_s3_biometric_cancellation_trap exposing Meridian's $4,200 buyout and subjective wristband exit gate", trigger_id="trg_s3_biometric_cancellation_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"]),
        "",
        "Trevor opens his phone email archive and turns the glowing glass flat toward Roman.",
        "",
        "TREVOR O'MALLEY",
        "And here is the creepiest part, since you asked how I found them. Look at these two timestamps from October twenty-ninth. At nine-twelve p.m., I cancelled my seventy-nine-dollar paid tier on Hearth, Alder Social Systems' big dating app, after three dead months of zero matches right before every billing renewal. At nine-fifty-two p.m., forty minutes later to the second, Meridian's Brooklyn concierge ad hit my inbox promising 'real-world belonging after app burnout.' Tell me that's a coincidence, Halek. "
        + sc("W", "object", "obj_trevor_meridian_contract", 75, {"spatial_location": "bedford_ave_coffee_counter_williamsburg", "functional_or_digital_state": "documents_4200_buyout_readiness_gate_and_40_minute_post_hearth_cancellation_ad_timestamp"}, "Trevor documents both the $4,200 biometric buyout trap and the 40-minute post-Hearth cancellation ad targeting"),
        "",
        "Trevor slips the wristband back into his fleece pocket with dry bitterness.",
        "",
        "TREVOR O'MALLEY",
        "If I stop paying my card, they send four thousand two hundred dollars straight to collections and ding my security clearance at the actuarial firm. Either I stay lonely inside their lounge so my wrist score turns green, or I pay ransom for graduating.",
    ])
    b134 = {
        "turn_metadata": {
            "beat_id": 134,
            "scene_title": "The Readiness Clause",
            "location_id": "bedford_ave_coffee_counter_williamsburg",
            "in_world_timestamp": "2027-02-19T20:20:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 3:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h05m from Beat 133 (19:15Z -> 20:20Z = Fri 3:20 PM EST); spatial move loft -> Bedford Ave counter verified.",
            "why_cut_here": "Cuts cleanly on two devastating revelations: Meridian punishes graduation with a $4,200 biometric exit gate, AND Trevor was acquired forty minutes after canceling Alder Social Systems' Hearth app.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants concrete proof of Meridian's lock-in mechanics; Trevor wants an honest sanity check without being sold another guru's rescue.",
                    "what_if_they_fail": "Trevor eats a $4,200 buyout or a collections hit on his actuarial clearance, and Kyle faces the exact same cage in Scottsdale.",
                    "why_now": "Trevor just left the billing desk holding his failed biometric exit review and timestamped Hearth ad.",
                },
                "value_charge_flip": "meridian_veneer: earnest_therapy -> punitive_retention_cage",
                "active_opposition_and_clock": "Enforceable $4,200 contract buyout + 40-minute Hearth/Alder timestamp confirming Roman is now standing straight on top of Hannah's West 23rd Street target.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Meridian literally penalizes men for forming genuine outside relationships by using biometric scores to fail their exit reviews, while harvesting churn straight off Alder Social Systems' dating app. SHOULD: Real mentorship celebrates graduation; instead Roman now holds proof colliding directly with Hannah's editorial firewall.",
            "pressure_and_dilemma": "Roman just heard 'Alder Social Systems' straight out of a Brooklyn Meridian member's mouth on Day 2 of his Feb 18 week — forcing him to verify the telemetry bridge through San Jose without violating a single inch of Hannah's firewall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Trevor's Hearth/Alder timestamp trips the exact red wire of the standing firewall: Roman's Meridian thread now touches Alder Social Systems directly.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Trevor's 9:12 PM Hearth cancellation -> 9:52 PM Meridian ad proves Alder's churn telemetry and Meridian's acquisition funnel are connected.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Exposes Meridian's sanitized clinical branding as a $4,200-buyout retention trap.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Newly planted trigger active: subjective wristband readiness scoring blocks Trevor's clean exit.",
                },
            ],
            "who_knows_what": {
                "npc_trevor_omalley": {
                    "knows": ["Meridian demanded a $4,200 buyout after failing his biometric exit review", "Meridian's ad hit his inbox 40 minutes after he canceled Alder's Hearth app on Oct 29"],
                    "falsely_believes": ["He is probably an unlucky outlier whose cancellation got flagged by an overzealous coordinator"],
                    "hides": ["Real anger at feeling penalized for finally building a healthy relationship outside the paid lounge"],
                    "must_not_know": ["That Roman is dating the Pacific Monthly journalist investigating Alder Social Systems"],
                    "nested_tom": ["Trevor sees Roman's posture sharpen the instant he says 'Alder Social Systems' and assumes Roman knows their reputation from tech circles."],
                },
            },
            "cause_and_effect": "Beat 133 Williamsburg salon -> Because Roman follows Trevor out cleanly instead of arguing philosophy with Beckwith, Trevor hands him both Clause 9-B ($4,200 biometric gate) and the 40-minute Hearth/Alder targeting timestamp -> Forces Roman to check the wristband telemetry vendor with Dennis and Maya before Hannah comes home.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_omalley",
                    "obvious_cliche_reaction": "Break down weeping about being lonely and beg Roman to be his new mentor.",
                    "original_chosen_reaction": "Speak with crisp, wry actuarial clarity about why he joined responsibly, why he is ready to leave because he met someone real, and why a $4,200 collections hit threatens his professional clearance.",
                    "new_light_reframe": "Proves Meridian's trap catches smart, self-aware adults trying to do the healthy thing, making the predatory monetization of belonging genuinely chilling.",
                    "voice_fingerprint_check": "Dry, analytical Brooklyn adult ('actuarial firm', 'elevated autonomic avoidance drift', 'pay ransom for graduating').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing 'Alder Social Systems' forty minutes before a Meridian ad hits his stomach like ice—he knows Hannah's Friday evening peace just shattered.",
                    "whole_life_pressure": "Hannah gets home to Crown Heights in two hours; needs technical clarity on Meridian's wristband privacy policy without breaking his Beat 126 vow not to fish into Hannah's Alder probe.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter over '$4,200 Early Exit Buyout' and two October 29 email timestamps forty minutes apart.",
                        "hearing": "Espresso steam hissing along Bedford Avenue.",
                        "touch_and_kinesthetics": "Cold ceramic cup resting against his knuckles.",
                        "smell": "Wet pavement and roasted beans.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 126 Hannah saying 'Do not call Dennis about Alder, Roman' over his Phoenix kitchen table."],
                    "emotions": {
                        "surface_emotion": "grave_surgical_stillness",
                        "hidden_underlying_emotion": "fierce_frustration_watching_corporate_loneliness_hijack_their_brooklyn_week_again",
                    },
                    "needs": ["Verify Meridian's wristband privacy policy and data broker cleanly before telling Hannah their firewall just tripped"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_trevor_omalley",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at finally explaining the absurdity aloud to someone who doesn't reply with therapy-speak.",
                    "whole_life_pressure": "Dinner with his running-club girlfriend at 7:00 PM; $1,400 auto-draft hits March 1.",
                    "sensory_perceptions": {
                        "sight": "Matte-black wristband sitting dead on the wood like a plastic ankle monitor.",
                        "hearing": "Rain ticking steadily on Bedford Avenue glass.",
                        "touch_and_kinesthetics": "Creased contract edges stiff under his thumb.",
                        "smell": "Coffee and damp fleece.",
                        "taste": "Lukewarm americano.",
                    },
                    "triggered_memories": ["Signing Meridian's tablet in November thinking it was the healthiest choice he had made since his divorce."],
                    "emotions": {
                        "surface_emotion": "blunt_cornered_candor",
                        "hidden_underlying_emotion": "quiet_determination_not_to_pay_ransom_to_leave_a_club",
                    },
                    "needs": ["Keep his actuarial clearance clean while finding a lawful way out of Clause 9-B before March 1"],
                    "intentions": "Forward Roman the redacted wristband privacy PDF and head home to Greenpoint.",
                    "internal_monologue": "At least Halek didn't try to diagnose my cortisol drift. If forty minutes after Hearth isn't a coincidence, somebody in that loft is lying about what these bands actually collect.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s134},
        "player_handoff": {
            "active_dilemma": "Trevor just handed you both Meridian's $4,200 biometric buyout clause and a timestamp proving Meridian targeted him forty minutes after he canceled Alder Social Systems' Hearth app; you promised Hannah never to call Dennis about Alder, yet Trevor's wristband privacy policy lists a San Jose hardware telemetry vendor Maya knows.",
            "prompt": "Return to Crown Heights at 5:45 PM EST before Hannah gets home, call Dennis and Maya strictly about Meridian's public wristband hardware policy without asking a word about Alder, and brace for what Dennis admits.",
        },
    }
    beats.append((p134, b134))

    # =========================================================================
    # BEAT 135: San Jose Telemetry Intersects Meridian - The Upstream Handshake
    # (Fri Feb 19, 2027, 5:45 PM EST / 22:45 UTC - Crown Heights Kitchen)
    # =========================================================================
    p135 = (
        "Two hours and twenty-five minutes later at 5:45 PM EST (2:45 PM PST in California), back inside Hannah's empty Crown Heights kitchen forty-five minutes before her train arrives, I forward Trevor's public Meridian wristband privacy PDF to Dennis and Maya in San Jose and open a crisp video call. "
        "Honoring my Beat One-Twenty-Six vow to Hannah never to pry into Alder Social Systems through Dennis, I put that boundary on the table in my very first sentence before asking Maya a single technical question: "
        "\"First rule before either of you says a word, Dennis, Maya: do not tell me one syllable about any dating-app tip or West Twenty-Third Street inquiry, because my firewall with Hannah is airtight. "
        "I am calling strictly about that public wristband privacy PDF I just sent from Meridian Brotherhood Collective's Williamsburg loft. "
        "Maya, tell me who runs the Bluetooth telemetry SDK listed on page four, and tell me straight why Dennis just went pale looking at that exact vendor name.\""
    )
    s135 = "\n".join([
        "INT. CROWN HEIGHTS KITCHEN - DUSK",
        "",
        "Blue winter dusk settles past fire escapes. On Roman's laptop screen, MAYA scans Trevor's wristband PDF beside DENNIS, whose expression freezes sharp.",
        "",
        "ROMAN",
        "First rule before either of you says a word, Dennis, Maya: do not tell me one syllable about any dating-app tip or West Twenty-Third Street inquiry, because my firewall with Hannah is airtight. I am calling strictly about that public wristband privacy PDF I just sent from Meridian Brotherhood Collective's Williamsburg loft. Maya, tell me who runs the Bluetooth telemetry SDK listed on page four, and tell me straight why Dennis just went pale looking at that exact vendor name. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "crown_heights_brooklyn_kitchen"}, "Roman enforces his Beat 126 firewall upfront while querying Meridian's public wristband privacy policy"),
        "",
        "MAYA (ON SCREEN)",
        "Page four lists SignalLoom Telemetry out of San Jose for raw heart-rate variability ingest, Roman, and my Sunnyvale lab actually audited SignalLoom's Bluetooth packet schema last summer before that Palo Alto client dropped our fifteen-grand Q-one retainer. SignalLoom isn't a medical wellness vendor. They sell behavioral churn-prediction pipes almost exclusively to consumer subscription apps. "
        + sc("M", "person_or_agent", "npc_maya", 25, {"knowledge_gained": "meridian_presence_band_uses_signalloom_san_jose_churn_telemetry_sdk"}, "Maya identifies Meridian's wristband vendor SignalLoom as a San Jose behavioral churn-prediction pipeline"),
        "",
        "Dennis rubs his forehead slowly, pulling his chair closer to the camera with stark, reluctant candor.",
        "",
        "DENNIS (ON SCREEN)",
        "I am going to respect your firewall with Hannah completely, Roman, so I am not repeating any confidential data. Just hear one personal friend-to-friend problem that just crashed straight into your wristband PDF. Two days ago, my former Sunnyvale lab colleague Priya Subramanian texted me terrified because her employer's legal team started auditing engineers over an outbound retention-cohort tag labeled M-R-D-R-E-T-zero-nine. Look at the four letters on Trevor's Meridian privacy appendix, Roman: M-R-D-R-E-T. "
        + sc("M", "person_or_agent", "npc_dennis", 50, {"emotional": "grounded_permanent_graduation -> tense_protective_alarm", "knowledge_gained": "priya_subramanian_outbound_tag_mrd_ret_09_matches_meridian_wristband_appendix"}, "Dennis realizes his former colleague Priya Subramanian's San Jose NDA panic matches Meridian's telemetry tag"),
        "",
        "DENNIS (ON SCREEN)",
        "Wait, it gets tighter. Priya flies into Manhattan tonight for a Saturday morning Columbia University data-ethics panel, and she is terrified of ending up like Maya's shop did when Bradford Keene dropped a Delaware federal suit on our kitchen table. She doesn't have an attorney, Roman. Forget Hannah's magazine completely: if I text Priya tonight, will you hand her Miriam Cho's business card in daylight tomorrow strictly so she has her own lawyer before Silicon Valley eats her alive? "
        + sc("M", "person_or_agent", "pc_roman", 50, {"knowledge_gained": "priya_subramanian_in_manhattan_saturday_without_counsel_and_mrd_ret_09_links_meridian_to_san_jose"}, "Roman learns Meridian's telemetry tag MRD-RET-09 overlaps Dennis's former colleague Priya Subramanian"),
        "",
        "MAYA (ON SCREEN)",
        "And Roman? Close your laptop before Hannah walks up those stairs in thirty minutes, because you just tripped straight across her West Twenty-Third Street wire without even trying. Tell her the bare structural fact tonight before Claire finds out secondhand.",
    ])
    b135 = {
        "turn_metadata": {
            "beat_id": 135,
            "scene_title": "The Upstream Handshake",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-02-19T22:45:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 5:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h25m from Beat 134 (20:20Z -> 22:45Z = Fri 5:45 PM EST / 2:45 PM PST); spatial move Bedford Ave -> Crown Heights verified.",
            "why_cut_here": "Cuts cleanly thirty minutes before Hannah walks in: SignalLoom's MRD-RET-09 tag confirms Meridian and Alder share the exact same behavioral retention pipe, and Dennis begs Roman to get Priya independent legal counsel tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a clean technical read on Meridian's wristband policy; Dennis wants Roman to get his former colleague Priya independent legal counsel before Silicon Valley destroys her like Keene tried to destroy Maya.",
                    "what_if_they_fail": "Priya walks unprotected into an employer NDA ambush, AND Roman blows Hannah's West 23rd Street firewall if he hides the Meridian-Alder overlap.",
                    "why_now": "Hannah walks up the Crown Heights stairs in thirty minutes, and Priya speaks at Columbia tomorrow morning.",
                },
                "value_charge_flip": "bicoastal_peacetime: precarious -> shattered",
                "active_opposition_and_clock": "SignalLoom MRD-RET-09 telemetry convergence + Hannah arriving home in 30 minutes + Priya facing an imminent employer NDA audit in Manhattan.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even when Roman strictly obeys his firewall, Meridian's wristband PDF and Dennis's former colleague collide straight on top of Hannah's Alder beat. SHOULD: Roman must disclose the bare structural overlap to Hannah immediately without passing a single confidential San Jose name across the glass.",
            "pressure_and_dilemma": "Handing Priya Miriam Cho's card saves an unprotected engineer from a Season 2 CFAA replay, yet stepping anywhere near Manhattan's Alder orbit risks triggering Claire Bennett's ethics guillotine.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Standing firewall now faces unavoidable live collision on Day 2 of Roman's Feb 18 Brooklyn week.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Dennis's former colleague Priya Subramanian surfaces explicitly with the MRD-RET-09 retention tag.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's Presence Band SDK (SignalLoom) links directly to San Jose subscription churn brokers.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Undisclosed behavioral data brokerage via SignalLoom creates the exact consumer-law exception needed to challenge Clause 9-B.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Maya permanently ate her $15,000 Q1 Palo Alto loss", "Meridian's Presence Band uses SignalLoom's MRD-RET appendix", "His former Sunnyvale colleague Priya Subramanian is panicking over an MRD-RET-09 NDA audit and speaks at Columbia tomorrow"],
                    "falsely_believes": ["Passing Miriam Cho's card to Priya will stay cleanly outside Pacific Monthly's ethics desk"],
                    "hides": ["Lingering guilt over how close Keene's Season 2 Delaware suit came to wrecking Maya's lab"],
                    "must_not_know": ["Any internal details of Hannah's West 23rd Street Alder draft"],
                    "nested_tom": ["Dennis knows Roman won't touch Priya's technical files and trusts him to hand her Miriam's number strictly for her own protection."],
                },
                "npc_maya": {
                    "knows": ["SignalLoom Telemetry sells behavioral churn-prediction pipes to subscription apps", "Roman's Meridian thread just collided with Hannah's Alder beat"],
                    "falsely_believes": ["Her own Sunnyvale acoustics lab is completely clear of Alder Social Systems"],
                    "hides": ["Wry dread watching another Silicon Valley legal fight spin up two months after Delaware"],
                    "must_not_know": ["That Alder's lawyers will later trace Priya's metadata check to Dennis's 2025 shared test repo"],
                    "nested_tom": ["Maya believes Hannah will appreciate Roman telling her the bare overlap tonight instead of waiting until Monday."],
                },
            },
            "cause_and_effect": "Beat 134 Trevor's Hearth timestamp -> Because Roman asks Maya about Meridian's public wristband SDK while enforcing his Alder firewall, Maya spots SignalLoom and Dennis links MRD-RET-09 to his unprotected former colleague Priya -> Forces Roman to trigger the firewall cleanly the moment Hannah climbs her stairs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Offer to hack SignalLoom's servers for Roman like a movie coder.",
                    "original_chosen_reaction": "Respect Roman's firewall, refuse to spill confidential files, and make a deeply human Season 2-scarred request: get his frightened former colleague an independent lawyer before a Silicon Valley legal team crushes her.",
                    "new_light_reframe": "Honors Dennis's Beat 122 graduation into Roman's full peer while honoring Season 2's permanent trauma from Bradford Keene's CFAA suit.",
                    "voice_fingerprint_check": "Grounded Silicon Valley peer tone ('my former Sunnyvale lab colleague', 'before Silicon Valley eats her alive').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Packing his canvas duffel a second time in Crown Heights feels like a cruel mirror of Beat 79's freezing sleet exit.",
                    "whole_life_pressure": "Only $3,120 in checking; booking a Brooklyn hotel for four nights eats $432 right out of his modest February cushion.",
                    "sensory_perceptions": {
                        "sight": "Blue winter twilight over fire escapes and Hannah's brass key hook by the door.",
                        "hearing": "The distant metallic rattle of the hallway stairwell downstairs.",
                        "touch_and_kinesthetics": "Cool aluminum lid closing cleanly over his laptop.",
                        "smell": "Cold radiator dust and lingering morning espresso.",
                        "taste": "Dry mouth from tension.",
                    },
                    "triggered_memories": ["Beat 79 standing under Franklin Avenue's dripping green subway awning holding his packed duffel."],
                    "emotions": {
                        "surface_emotion": "grave_disciplined_resolve",
                        "hidden_underlying_emotion": "sharp_quiet_grief_losing_their_rare_peacetime_week_on_day_two",
                    },
                    "needs": ["Tell Hannah the bare structural overlap immediately without leaking Priya's name or a single San Jose file"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Hyper-vigilance from noticing an unexpected Alder IT compliance ping on her corporate laptop before boarding at SFO.",
                    "whole_life_pressure": "Six-figure vested Alder equity vesting in May; Columbia panel notes due tomorrow at 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "JFK taxi taillights blurring across wet Queensboro pavement.",
                        "hearing": "Her phone buzzing once with Dennis Chen's cautious text from San Jose.",
                        "touch_and_kinesthetics": "Cold glass window beside her temple.",
                        "smell": "Vinyl cab seats and wet asphalt.",
                        "taste": "Stale airplane tea.",
                    },
                    "triggered_memories": ["Discovering Retention Horizon v4 quietly suppressing high-match profiles during billing days 19 to 27."],
                    "emotions": {
                        "surface_emotion": "controlled_engineering_poise",
                        "hidden_underlying_emotion": "cold_fear_of_forfeiting_vested_equity_and_eating_a_trade_secret_lawsuit",
                    },
                    "needs": ["Independent legal advice before Alder's security team finishes its Monday morning log audit"],
                    "intentions": "Reply cautiously to Dennis agreeing to a ten-minute public coffee after her Columbia panel strictly to receive an attorney's card.",
                    "internal_monologue": "Dennis says Roman Halek won't touch my files and just has Miriam Cho's card. Ten minutes in public after Columbia, zero data spoken aloud, and I call Cho before Monday.",
                    "offscreen_activity": "Lands at JFK from San Jose for Saturday's Columbia data-ethics panel and texts Dennis agreeing to take Miriam Cho's business card in public tomorrow.",
                },
            ],
        },
        "screenplay_beat": {"script": s135},
        "player_handoff": {
            "active_dilemma": "Meridian's wristband telemetry tag (MRD-RET-09) directly overlaps San Jose dating-app churn feeds tied to Hannah's West 23rd Street probe, and Hannah's footsteps just echoed up the Crown Heights stairs carrying dinner.",
            "prompt": "Meet Hannah in the Crown Heights entryway at 7:30 PM EST without leaking Priya's name or a single San Jose technical fact, disclose the bare Meridian-Alder structural overlap cleanly, and face the firewall clicking shut on Day 2 of your Brooklyn week.",
        },
    }
    beats.append((p135, b135))

    # =========================================================================
    # BEAT 136: Planting New Trigger 2 & Multi-Trigger Collision - The Wall Clicks Shut
    # (Fri Feb 19, 2027, 7:30 PM EST / Feb 20 00:30 UTC - Crown Heights Living Room)
    # =========================================================================
    p136 = (
        "An hour and forty-five minutes later at 7:30 PM EST (Saturday 00:30 UTC), Hannah pushes open her Crown Heights apartment door balancing two warm paper bags of Thai food and kicking snow off her boots, already smiling before she spots my zipped canvas duffel sitting neatly beside the brass key hook. "
        "I stop two paces short of her, keeping my hands open and zero San Jose names anywhere near my tongue, and lay the bare structural collision down before she sets the takeout on the table: "
        "\"Before you unpack a single container, Hannah, stop right there so your notebook stays spotless. "
        "I am not giving you a single witness name, email, or San Jose detail, and do not tell me one word about your West Twenty-Third Street files. "
        "Here is the only structural fact you need for Claire's ethics ledger: Meridian Brotherhood Collective opened a fourteen-hundred-dollar-a-month flagship fifteen minutes north in Williamsburg today, one of its locked-in Brooklyn members showed me a Meridian acquisition ad timestamped forty minutes after he cancelled Alder Social Systems' Hearth app, and Meridian's public wristband privacy policy runs straight into a San Jose behavioral churn broker. "
        "Our standing firewall just clicked shut on Day Two of February eighteenth, so I already booked a hundred-eight-dollar room in Greenpoint for the rest of the week.\""
    )
    s136 = "\n".join([
        "INT. CROWN HEIGHTS LIVING ROOM, BROOKLYN - NIGHT",
        "",
        "Snow melts beside HANNAH's boots. She freezes over two warm takeout bags, eyes dropping to Roman's zipped canvas duffel by the doorway.",
        "",
        "ROMAN",
        "Before you unpack a single container, Hannah, stop right there so your notebook stays spotless. I am not giving you a single witness name, email, or San Jose detail, and do not tell me one word about your West Twenty-Third Street files. Here is the only structural fact you need for Claire's ethics ledger: Meridian Brotherhood Collective opened a fourteen-hundred-dollar-a-month flagship fifteen minutes north in Williamsburg today, one of its locked-in Brooklyn members showed me a Meridian acquisition ad timestamped forty minutes after he cancelled Alder Social Systems' Hearth app, and Meridian's public wristband privacy policy runs straight into a San Jose behavioral churn broker. Our standing firewall just clicked shut on Day Two of February eighteenth, so I already booked a hundred-eight-dollar room in Greenpoint for the rest of the week. "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 75, {"name": "The Shared Advisory Board Collision", "activation_status": "active", "condition": "Independent public proof links Alder Social Systems' Hearth dating-app churn pipeline directly to Meridian Brotherhood Collective's $1,400/month franchise funnel, snapping the standing bi-coastal firewall shut mid-Brooklyn week across West 23rd Street, Williamsburg, and San Jose.", "exceptions": ["Permits strictly public civic/regulatory appearances and Arthur Glick logged off-docket personal meals with zero case talk", "Lifts only if Roman steps wholly outside Meridian's dispute or Claire reassigns Hannah off Alder"], "hard_invariants": ["Roman never passes Priya's identity or private telemetry across the wall", "Hannah never shares West 23rd Street drafts, sources, or subpoena timing off-record"], "intensity_driver": "day_two_feb_18_brooklyn_week_hijacked_by_alder_meridian_overlap", "cooldown_or_timer_hours": 120.0}, "Planted trg_s3_retention_board_overlap as Meridian's Hearth churn ad triggers immediate firewall lock", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
        "",
        "Hannah sets the paper takeout bags down slowly on the scarred coffee table, disbelief sharpening into cold, weary fury.",
        "",
        "HANNAH",
        "Forty minutes after he cancelled Hearth? You have got to be kidding me, Roman. Twenty-two days we circled February eighteenth in black ink, we got exactly one clean night without a glass wall between us, and by Friday at two o'clock you walked straight into Meridian's Williamsburg lobby and stepped onto the exact San Francisco company sitting on my West Twenty-Third Street desk! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "crown_heights_brooklyn_apartment", "emotional": "crisp_morning_clarity -> stung_defensive_exasperation"}, "Hannah absorbs the sudden Day-2 firewall collapse with raw frustration"),
        "",
        "She pulls her work phone out without taking off her wet wool coat and taps Claire Bennett's direct line onto speaker so Roman hears the formal log cleanly.",
        "",
        "HANNAH",
        "Claire, logging an immediate conflict disclosure at seven-thirty-two p.m. Friday. Roman Halek just informed me verbally that his Scottsdale workshop rival Meridian Brotherhood Collective opened a Williamsburg lounge whose public wristband vendor and customer ad targeting appear to overlap Alder Social Systems' Hearth app. Zero names or source files crossed this room, and Roman is checking out of my apartment into a separate Greenpoint hotel right now. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 75, {"activation_status": "firing", "intensity_level": "automatic_standing_firewall_activated_mid_brooklyn_week_logged_live_with_claire"}, "Standing Daylight Pact ethics firewall snaps automatically into formal West 23rd Street enforcement", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "CLAIRE (V.O.)",
        "Unbelievable, Hannah. Three weeks after closing PM-27-014 and Mr. Halek's folding chairs are parked on top of my Q-one investigative lead again. Good that you logged it within five minutes. Conference Room B, tomorrow morning at ten-thirty sharp, both of you on Arthur Glick's recorded ethics line, and zero shared roof tonight. Good night. "
        + sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "icy_institutional_confrontation -> clipped_exasperated_scrutiny", "knowledge_gained": "roman_meridian_thread_overlaps_alder_social_systems_hearth_funnel"}, "Claire logs the live overlap and summons both Roman and Hannah to Saturday 10:30 AM Conference Room B"),
        "",
        "The line clicks dead. Hannah stares once at Roman's zipped duffel, then squarely into his eyes.",
        "",
        "HANNAH",
        "Take one of those Thai containers with you to Greenpoint, Halek, because I am too angry to watch you walk back into sleet hungry. Ten-thirty tomorrow in Conference Room B, strictly on opposite sides of the mahogany again. Go before I say something unfair while my coat is still wet.",
    ])
    b136 = {
        "turn_metadata": {
            "beat_id": 136,
            "scene_title": "The Wall Clicks Shut",
            "location_id": "crown_heights_brooklyn_apartment",
            "in_world_timestamp": "2027-02-20T00:30:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 7:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h45m from Beat 135 (22:45Z -> Feb 20 00:30Z = Fri 7:30 PM EST); spatial continuity verified.",
            "why_cut_here": "Cuts cleanly as all five Season 3 triggers collide live on Day 2 of Roman's Feb 18 week and Claire summons them back to Conference Room B at 10:30 AM Saturday.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to protect Hannah's Alder byline by disclosing the bare overlap before dinner; Hannah wants one uninterrupted week without her job and his craft smashing together.",
                    "what_if_they_fail": "Claire strips Hannah off Alder permanently if any unlogged overlap looks hidden.",
                    "why_now": "Hannah just walked in carrying Friday dinner while Claire's weekend ethics clock starts ticking.",
                },
                "value_charge_flip": "feb_18_week: shared_home -> separate_hotel_and_ethics_hearing",
                "active_opposition_and_clock": "Claire Bennett's 10:30 AM Saturday Conference Room B ethics hearing + $432 unbudgeted Brooklyn hotel cost eating Roman's $3,120 checking.",
                "someone_behaves_badly": "Claire snaps icily over speakerphone questioning why Roman's folding chairs keep landing on her Q1 docket; Hannah cuts off warm reconciliation sharply so she doesn't snap unfairly.",
            },
            "core_problem": "IS: Doing the ethically right thing still costs them their locked Brooklyn week and drags them straight back under Claire's microscope. SHOULD: Neither hides an overlap, even when honesty feels punishing.",
            "pressure_and_dilemma": "Walk cleanly into Conference Room B tomorrow morning knowing Claire suspects Roman is chasing her spotlight, while Dennis still needs Roman to deliver Miriam's card to Priya after Columbia.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Automatic standing firewall locks immediately upon Hearth/Meridian overlap; Roman moves to Greenpoint hotel.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Claire now knows Alder Social Systems' Hearth funnel intersects Meridian Brotherhood Collective.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's Williamsburg launch just collided straight into West 23rd Street's flagship Q1 series.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor's Hearth-to-Meridian ad timestamp links the cancellation trap directly to Alder's churn pipeline.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Newly planted trigger fires immediately, locking Roman and Hannah into separate roofs mid-visit.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Meridian opened a Williamsburg flagship and targeted a locked-in member 40 minutes after he canceled Alder's Hearth app", "Roman booked a Greenpoint hotel cleanly", "Claire summoned both of them to Conference Room B at 10:30 AM Saturday"],
                    "falsely_believes": ["Roman sought out Meridian in Williamsburg purely out of stubborn habit rather than knowing about Kyle's $16,800 contract yet"],
                    "hides": ["Genuine hurt that even February 18 couldn't stay safe from another glass wall"],
                    "must_not_know": ["Priya Subramanian's name from Dennis or that Roman plans to hand Priya Miriam Cho's lawyer card tomorrow"],
                    "nested_tom": ["Hannah knows Roman kept her byline clean by disclosing immediately, which somehow makes her annoyance harder to aim cleanly."],
                },
                "npc_claire": {
                    "knows": ["Roman's Meridian rival appears to intersect Alder Social Systems' Hearth app", "Hannah disclosed within minutes and Roman moved out of Crown Heights"],
                    "falsely_believes": ["Roman may be subconsciously gravitating toward her investigative docket"],
                    "hides": ["Sharp journalistic intrigue that Alder's dating-app throttling might actually feed an offline $1,400/month franchise"],
                    "must_not_know": ["About Tarek's Austin call or Dennis's connection to Priya Subramanian"],
                    "nested_tom": ["Claire plans to test Roman sharply tomorrow at 10:30 AM to make sure he has zero legal or financial claim against Alder."],
                },
            },
            "cause_and_effect": "Beat 135 SignalLoom confirmation -> Because Roman refuses to hide the Hearth-Meridian overlap from Hannah, the standing firewall locks mid-Brooklyn week and Claire calls a Saturday 10:30 AM ethics hearing -> Sets up Beat 137's tense Conference Room B interrogation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Thank Roman warmly for his noble ethics and hug him goodbye in the doorway.",
                    "original_chosen_reaction": "Log the disclosure ruthlessly fast with Claire while still letting her real human anger flare, shoving a warm takeout carton into his hands so she doesn't snap unfairly before he leaves.",
                    "new_light_reframe": "Captures the exact HBO tension of caring fiercely for someone while resenting how brutally their principles complicate ordinary life.",
                    "voice_fingerprint_check": "Sharp, unsentimental Brooklyn cadence ('take one of those Thai containers', 'before I say something unfair while my coat is still wet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Carrying a warm cardboard Thai container out of her apartment into freezing sleet stings twice as hard as Season 2 because this week was supposed to be peacetime.",
                    "whole_life_pressure": "$432 hotel bill drops his $3,120 checking cushion down to $2,688; 10:30 AM Saturday West 23rd St hearing.",
                    "sensory_perceptions": {
                        "sight": "Snow melting around Hannah's boots and Claire's red speaker light fading on her phone.",
                        "hearing": "The crisp click of the Crown Heights deadbolt behind him.",
                        "touch_and_kinesthetics": "Warm takeout container tucked against his damp wool coat.",
                        "smell": "Lemongrass, basil, and cold radiator iron.",
                        "taste": "Cold Brooklyn winter air.",
                    },
                    "triggered_memories": ["Beat 79 walking down Franklin Avenue into sleet five weeks ago."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_restraint",
                        "hidden_underlying_emotion": "quiet_ache_leaving_her_entryway_again",
                    },
                    "needs": ["Survive Claire's 10:30 AM ethics hearing cleanly and get Priya independent legal counsel without crossing Hannah's wall"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Realizes halfway through Claire's call that she isn't even mad at Roman's honesty; she's furious at how little ordinary life they ever get to keep.",
                    "whole_life_pressure": "10:30 AM Saturday ethics session with Claire and Arthur Glick; Alder telemetry verification due Monday.",
                    "sensory_perceptions": {
                        "sight": "Two unpacked takeout cartons cooling on the coffee table and an empty brass key hook.",
                        "hearing": "Roman's boots descending four flights of wooden stairs.",
                        "touch_and_kinesthetics": "Cold wet wool sleeves still clinging to her wrists.",
                        "smell": "Warm Thai curry and wet snow.",
                        "taste": "Nothing yet; appetite vanished.",
                    },
                    "triggered_memories": ["Beat 130 barely twenty-two hours earlier when both phones sat dead in the kitchen."],
                    "emotions": {
                        "surface_emotion": "stung_defensive_exasperation",
                        "hidden_underlying_emotion": "fierce_frustration_at_another_glass_wall_between_them",
                    },
                    "needs": ["Prepare her airtight disclosure log for Claire tomorrow and tell Roman straight what she actually felt once the hearing ends"],
                    "intentions": "Print her Friday West 23rd Street timestamp log and keep her Alder notes completely isolated.",
                    "internal_monologue": "One single night. We got one clean night out of February eighteenth before Greg Halvorsen's linen-slack club marched straight onto my Alder docket. Tomorrow I survive Claire, and then Halek and I are having an unvarnished dinner.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s136},
        "player_handoff": {
            "active_dilemma": "You moved cleanly into a $108/night Greenpoint hotel room (dropping checking to $2,688) and Claire Bennett just summoned both you and Hannah back into Conference Room B at 10:30 AM Saturday on Arthur Glick's recorded line.",
            "prompt": "Walk into West 23rd Street Conference Room B at 10:30 AM Saturday with zero spin, meet Claire Bennett's sharp institutional challenge squarely, and lock the exact Season 3 firewall boundaries before your 1:15 PM Morningside Heights coffee drop.",
        },
    }
    beats.append((p136, b136))

    # =========================================================================
    # BEAT 137: Institutional Friction - The Second Glass Wall
    # (Sat Feb 20, 2027, 10:30 AM EST / 15:30 UTC - Pacific Monthly Conf Room B)
    # =========================================================================
    p137 = (
        "Fifteen hours later at Saturday, February 20 at 10:30 AM EST (15:30 UTC), I sit straight across the long polished mahogany table inside Pacific Monthly's glass Conference Room B on West Twenty-Third Street while a red recorder blinks between me and Claire Bennett, with Hannah seated crisp and silent beside her closed notebook and General Counsel Arthur Glick patched live on speakerphone. "
        "Before Claire can finish questioning why my Scottsdale workshop keeps colliding with her Manhattan front page, I keep my ringless left hand flat on the wood and answer with unvarnished daylight math: "
        "\"Let's skip the polite suspicion, Ms. Bennett, because I did not fly coach into LaGuardia on three thousand one hundred twenty dollars to chase your masthead. "
        "Meridian Brotherhood Collective opened five miles from my Scottsdale roastery, poached Gavin's younger brother Kyle onto a sixteen-thousand-eight-hundred-dollar annual contract four days ago, and opened a Brooklyn flagship fifteen minutes from Crown Heights yesterday afternoon. "
        "I have zero lawsuit, zero financial claim, and zero interest in Alder Social Systems' proprietary code. "
        "Put your exact Season Three firewall terms on Arthur's tape right now, and tell me straight whether Hannah keeps her solo lead byline on Alder without another probation shadow.\""
    )
    s137 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B, MANHATTAN - MORNING",
        "",
        "Cold Saturday sunlight cuts across mahogany. A red recorder blinks between Roman, CLAIRE BENNETT, and HANNAH while ARTHUR GLICK (V.O.) listens over speaker.",
        "",
        "ROMAN",
        "Let's skip the polite suspicion, Ms. Bennett, because I did not fly coach into LaGuardia on three thousand one hundred twenty dollars to chase your masthead. Meridian Brotherhood Collective opened five miles from my Scottsdale roastery, poached Gavin's younger brother Kyle onto a sixteen-thousand-eight-hundred-dollar annual contract four days ago, and opened a Brooklyn flagship fifteen minutes from Crown Heights yesterday afternoon. I have zero lawsuit, zero financial claim, and zero interest in Alder Social Systems' proprietary code. Put your exact Season Three firewall terms on Arthur's tape right now, and tell me straight whether Hannah keeps her solo lead byline on Alder without another probation shadow. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "steady_unflinching_restraint -> crisp_institutional_candor"}, "Roman puts his Scottsdale poaching facts and zero Alder financial stake cleanly on Claire's record"),
        "",
        "CLAIRE BENNETT",
        "Spare me the injured innocence, Mr. Halek. Twice in four months my lead investigative reporter's boyfriend has walked out of a private room carrying a business conflict straight onto my front page. If I thought for thirty seconds you stepped into Williamsburg yesterday to manufacture a joint crusade with Hannah, I would pull her off Alder Social Systems before eleven o'clock. "
        + sc("M", "person_or_agent", "npc_claire", 25, {"emotional": "clipped_exasperated_scrutiny -> razor_institutional_testing"}, "Claire presses Roman aggressively to test for spotlight-chasing or editorial interference"),
        "",
        "HANNAH",
        "Claire, look at my Friday timestamps. I didn't even know Meridian had a Brooklyn address until seven-thirty last night, and Roman checked himself into Greenpoint ten minutes later without giving me a single source name. Do not punish my desk because Greg Halvorsen's investors shop in the same Silicon Valley pool we are auditing.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Both of you pause and listen to counsel. Legally, this is cleaner than Biscayne precisely because Mr. Halek has zero civil lawsuit and zero revenue claim against Alder Social Systems. If Pacific Monthly broadens its audit to examine whether Alder's dating-app churn feeds outside wellness franchises, Hannah keeps her solo byline strictly under three binding rules.",
        "",
        "Claire taps her silver pen once against the printed ethics sheet.",
        "",
        "CLAIRE BENNETT",
        "Rule one: zero shared lodging while Roman remains in Brooklyn through Thursday, and any personal meal gets pre-logged with Arthur with zero case talk. Rule two: Roman never speaks to, solicits, or receives technical files from any Pacific Monthly confidential source on Alder. Rule three: if Roman ever takes a public stand against Meridian at a municipal hearing or court, Hannah covers him strictly from behind the press bench with an upfront transparency disclosure. Sign your copy, Mr. Halek, and keep your distance from my reporting. "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 50, {"activation_status": "firing", "intensity_level": "claire_locks_three_binding_season_3_firewall_rules_keeping_hannah_solo_byline_intact"}, "Claire Bennett formalizes the three-rule Season 3 Firewall Protocol preserving Hannah's solo Alder byline", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
    ])
    b137 = {
        "turn_metadata": {
            "beat_id": 137,
            "scene_title": "The Second Glass Wall",
            "location_id": "manhattan_pacific_monthly_office",
            "in_world_timestamp": "2027-02-20T15:30:00Z",
            "in_world_day_label": "Saturday, Feb 20, 2027 - 10:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 hours",
            "calendar_check": "Advances monotonically +15h from Beat 136 (00:30Z -> 15:30Z = Sat Feb 20, 10:30 AM EST); spatial move Brooklyn -> West 23rd St verified.",
            "why_cut_here": "Cuts cleanly as Claire locks Rule Two ('never speaks to, solicits, or receives technical files from any Pacific Monthly confidential source on Alder') — right two hours and forty-five minutes before Dennis asked Roman to drop Miriam Cho's card to Priya in Morningside Heights!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want Hannah's solo Alder byline protected cleanly; Claire wants ironclad proof Roman isn't chasing her front page or contaminating source privilege.",
                    "what_if_they_fail": "Claire strips Hannah off her flagship Q1 series on the spot.",
                    "why_now": "Saturday morning ethics lock ahead of Monday's Alder source meetings.",
                },
                "value_charge_flip": "hannah_byline: threatened -> secured_under_razor_rules",
                "active_opposition_and_clock": "Claire's Rule Two razor wire vs. Roman's 1:15 PM Morningside Heights errand to hand unprotected engineer Priya Subramanian Miriam Cho's lawyer card.",
                "someone_behaves_badly": "Claire comes in hot and suspicious ('Spare me the injured innocence, Mr. Halek'), refusing to grant Roman easy goodwill despite Season 2's spotless record.",
            },
            "core_problem": "IS: Claire's Rule Two bars Roman from touching any confidential Pacific Monthly Alder source, yet Dennis asked Roman to deliver Miriam Cho's card to Priya purely so Priya has an attorney before Alder crushes her. SHOULD: Roman must keep his Morningside Heights drop strictly legal-referral only with zero Alder secrets ever spoken.",
            "pressure_and_dilemma": "If Roman cancels on Priya, Dennis's frightened colleague faces an Alder NDA trap alone; if he hears one confidential Alder fact from her, he risks blowing Claire's Rule Two.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Claire's three binding rules operationalize the Daylight Pact's standing ethics wall for Season 3.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Arthur Glick confirms Pacific Monthly can broaden the Alder audit to examine offline wellness funnel overlap while keeping Hannah on solo byline.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Rule Three explicitly anticipates Roman challenging Meridian in public while Hannah covers strictly behind the press bench.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Remains strictly Roman's Scottsdale/Brooklyn craft front outside West 23rd Street's legal brief.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Rule Two raises immediate tension over Roman's 1:15 PM Morningside Heights card handoff to Priya.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Kyle signed a $16,800/yr Meridian Scottsdale contract", "Roman has zero legal or revenue claim against Alder Social Systems", "Her three-rule protocol now binds both Hannah and Roman"],
                    "falsely_believes": ["Roman has zero upcoming contact with anyone from Alder's San Jose engineering circle"],
                    "hides": ["Quiet professional excitement that Alder's dating-app throttling may feed a $1,400/mo real-world franchise"],
                    "must_not_know": ["About Dennis asking Roman to pass Miriam Cho's business card to Priya Subramanian"],
                    "nested_tom": ["Claire respects that Roman didn't flinch under her accusation and expects him to honor Rule Two down to the syllable."],
                },
                "npc_hannah": {
                    "knows": ["She keeps her solo lead byline on Alder Social Systems", "Kyle was poached in Scottsdale onto Meridian's annual contract", "Arthur Glick allows pre-logged off-docket personal dinners"],
                    "falsely_believes": ["Roman's afternoon in Manhattan is completely clear until their logged Greenpoint dinner tonight"],
                    "hides": ["Lingering irritation at how fast Roman dove into Meridian on Day 2 of their week"],
                    "must_not_know": ["That Roman is handing Miriam Cho's lawyer card to Dennis's colleague Priya at 1:15 PM"],
                    "nested_tom": ["Hannah knows Claire only kept her solo byline because neither of them lied by a single minute last night."],
                },
            },
            "cause_and_effect": "Beat 136 live firewall disclosure -> Because Roman puts his zero-claim Scottsdale facts on Arthur Glick's tape and Hannah backs her timestamps, Claire keeps Hannah on solo byline under three razor rules -> Sets an exact ethical tightrope for Roman's 1:15 PM Morningside Heights meeting with Priya.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Warmly praise Roman's integrity and invite him to help investigate Meridian.",
                    "original_chosen_reaction": "Challenge him bluntly for stepping onto her masthead twice in four months, then issue three cold, enforceable institutional rules that protect her newsroom first.",
                    "new_light_reframe": "Maintains authentic *Succession*/*The Wire* institutional realism where editors protect credibility ruthlessly.",
                    "voice_fingerprint_check": "Icy Manhattan editor cadence ('Spare me the injured innocence', 'before eleven o'clock', 'keep your distance from my reporting').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Claire's Rule Two makes him hyper-precise about how he handles Dennis's 1:15 PM request for Priya: hand over Miriam's card, refuse every single confidential byte, walk away clean.",
                    "whole_life_pressure": "Pre-logging Saturday dinner in Greenpoint with Arthur Glick just to eat pasta with the woman he flew 2,400 miles to see.",
                    "sensory_perceptions": {
                        "sight": "Bright winter glare across polished mahogany and Hannah's steady profile three chairs down.",
                        "hearing": "The clipped tap of Claire's silver pen and Arthur's dry baritone over speaker.",
                        "touch_and_kinesthetics": "Cool paper ethics sheet sliding under his bare fingertips.",
                        "smell": "Floor polish and stale newsroom coffee.",
                        "taste": "Plain cold water.",
                    },
                    "triggered_memories": ["Beat 74 sitting across this exact mahogany table answering Hannah's 2023 Rio questions on tape."],
                    "emotions": {
                        "surface_emotion": "crisp_institutional_candor",
                        "hidden_underlying_emotion": "taut_discipline_balancing_dennis_loyalty_against_claires_rule_two",
                    },
                    "needs": ["Sign Claire's protocol cleanly, drop Miriam's card to Priya with zero confidential leakage, and meet Hannah honestly tonight"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely impressed by Hannah's discipline, yet determined never to give Silicon Valley lawyers a single millimeter of conflict ammunition.",
                    "whole_life_pressure": "Alder Social Systems retains top Menlo Park libel counsel; Monday's verification deadline looms.",
                    "sensory_perceptions": {
                        "sight": "Roman's unblinking gaze and Hannah's spotless timestamp printout.",
                        "hearing": "Arthur Glick's crisp legal clearance over the Polycom.",
                        "touch_and_kinesthetics": "Cool barrel of her silver pen.",
                        "smell": "Black espresso and wool.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Beat 96 watching Rafael Solis weaponize a 7:20 AM hotel lobby still via The Media Ledger."],
                    "emotions": {
                        "surface_emotion": "razor_institutional_testing",
                        "hidden_underlying_emotion": "sharp_editorial_hunger_at_the_alder_meridian_pipeline_story",
                    },
                    "needs": ["Lock an airtight legal wall before Alder's Menlo Park counsel notices anything moving"],
                    "intentions": "Send Arthur's logged protocol to the publisher's ombudsman immediately after Roman signs.",
                    "internal_monologue": "If Alder Social Systems is throttling lonely men on Hearth and feeding them into a fourteen-hundred-dollar wellness franchise, that is a National Magazine Award story. Keep Halek cleanly on his own sidewalk.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s137},
        "player_handoff": {
            "active_dilemma": "Claire Bennett locked Hannah's solo Alder byline under three strict rules including zero contact with confidential Pacific Monthly Alder sources; Dennis's former lab colleague Priya Subramanian is finishing her Columbia panel at 1:15 PM terrified and unrepresented.",
            "prompt": "Meet Priya Subramanian briefly at a public Morningside Heights coffee counter at 1:15 PM EST strictly to hand her Miriam Cho's independent counsel card, explicitly forbidding her from telling you a single word about Alder's private files or any press tip.",
        },
    }
    beats.append((p137, b137))

    # =========================================================================
    # BEAT 138: Fresh Adult Cast Deepening - Retention Horizon Four
    # (Sat Feb 20, 2027, 1:15 PM EST / 18:15 UTC - Morningside Heights Coffee Counter)
    # =========================================================================
    p138 = (
        "Two hours and forty-five minutes later at 1:15 PM EST (18:15 UTC), I meet Priya Subramanian (thirty-one, structured dark blazer, Columbia data-ethics conference lanyard still around her wrist, zero wasted motion) for five strictly public minutes at a bright Broadway coffee counter in Morningside Heights. "
        "Honoring Claire Bennett's Rule Two to the exact millimeter, I do not sit down with a notebook or ask a single question about Alder Social Systems' internal logs or any journalist; I slide Miriam Cho's embossed Manhattan business card straight across the marble counter and put my boundary on the wood immediately: "
        "\"I am here strictly as a favor to Dennis Chen, Priya, because last month a billionaire's lawyers hit Dennis and Maya's San Jose lab with a million-dollar federal suit and cost Maya fifteen thousand dollars in cancelled Q-one business. "
        "Do not tell me a single word about Alder Social Systems' internal code, do not tell me whether you ever spoke to any reporter, and do not hand me a single file. "
        "Call Miriam Cho on that card before Monday morning so you have an independent whistleblower attorney protecting your own equity and NDA exposure, because an engineer I worked with in January kept her freedom only by walking in clean under counsel while still eating a twenty-four-month compliance bar and losing her bonus. "
        "Take the card, verify Miriam yourself, and I am walking straight back to the subway.\""
    )
    s138 = "\n".join([
        "INT. MORNINGSIDE HEIGHTS COFFEE COUNTER, MANHATTAN - AFTERNOON",
        "",
        "Bright winter sun hits white marble. PRIYA SUBRAMANIAN, 31, studies Miriam Cho's business card beside her untouched green tea without blinking.",
        "",
        "ROMAN",
        "I am here strictly as a favor to Dennis Chen, Priya, because last month a billionaire's lawyers hit Dennis and Maya's San Jose lab with a million-dollar federal suit and cost Maya fifteen thousand dollars in cancelled Q-one business. Do not tell me a single word about Alder Social Systems' internal code, do not tell me whether you ever spoke to any reporter, and do not hand me a single file. Call Miriam Cho on that card before Monday morning so you have an independent whistleblower attorney protecting your own equity and NDA exposure, because an engineer I worked with in January kept her freedom only by walking in clean under counsel while still eating a twenty-four-month compliance bar and losing her bonus. Take the card, verify Miriam yourself, and I am walking straight back to the subway. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "morningside_heights_coffee_counter", "emotional": "crisp_institutional_candor -> surgical_boundary_discipline"}, "Roman hands Priya Miriam Cho's card strictly on Dennis's safety request while enforcing zero Alder leakage"),
        "",
        "Priya lifts Miriam's card between two steady fingers, dryly appraising Roman's rigid discipline.",
        "",
        "PRIYA SUBRAMANIAN",
        "Dennis warned me you don't play cloak-and-dagger anymore, Mr. Halek. Good, because I did not build recommendation models for seven years just to hand a stranger trade secrets next to a muffin display. I read about Camila Duarte's twenty-four-month decree in Boston, by the way. Thank you for not insulting my intelligence by pretending whistleblowers walk out rich. "
        + sc("W", "person_or_agent", "npc_priya_subramanian", 50, {"location": "morningside_heights_coffee_counter", "age": 31, "role": "senior_recommendation_systems_engineer_alder_social_systems", "emotional": "controlled_engineering_poise -> sharp_unsentimental_appraisal", "knowledge_gained": "received_miriam_cho_counsel_card_and_camila_duarte_realistic_cost_warning"}, "Priya Subramanian takes Miriam Cho's card while respecting zero confidential leakage"),
        "",
        "She slips Miriam's card neatly inside her blazer pocket, then taps a public SEC proxy filing already open on her phone screen without tilting any internal log toward him.",
        "",
        "PRIYA SUBRAMANIAN",
        "And since you are walking straight back to Brooklyn over that wellness franchise, zero NDA material here, just a public Delaware corporate governance roster filed with California regulators last October that anyone with Google can pull in six seconds. Look at seat four on Alder Social Systems' paid Behavioral Retention Advisory Board: Doctor Jonah Beckwith, Chicago and New York, annual advisory retainer one hundred twenty thousand dollars plus performance warrants. "
        + sc("W", "object", "obj_alder_advisory_board_filing", 75, {"spatial_location": "public_delaware_corporate_registry_and_roman_phone", "functional_or_digital_state": "confirms_dr_jonah_beckwith_holds_paid_120k_seat_on_alder_social_systems_behavioral_retention_advisory_board"}, "Public corporate governance filing confirms Dr. Jonah Beckwith sits personally on Alder Social Systems' paid Behavioral Retention Advisory Board"),
        "",
        "Priya picks up her conference leather folio and stands cleanly.",
        "",
        "PRIYA SUBRAMANIAN",
        "That is public paper, Mr. Halek, not a leak. Your calm Chicago therapist gets paid a hundred twenty grand a year to advise a dating-app conglomerate on keeping lonely subscribers paying, and then catches them forty minutes after they quit inside his own fourteen-hundred-dollar lounge. I will call Miriam Cho from my hotel room in twenty minutes. Do not contact me again until my own lawyer says it is safe. "
        + sc("M", "person_or_agent", "pc_roman", 50, {"knowledge_gained": "public_filing_confirms_dr_jonah_beckwith_paid_120k_on_alder_behavioral_retention_advisory_board"}, "Roman confirms Jonah Beckwith's public paid advisory seat on Alder Social Systems' board"),
    ])
    b138 = {
        "turn_metadata": {
            "beat_id": 138,
            "scene_title": "Retention Horizon Four",
            "location_id": "morningside_heights_coffee_counter",
            "in_world_timestamp": "2027-02-20T18:15:00Z",
            "in_world_day_label": "Saturday, Feb 20, 2027 - 1:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 137 (15:30Z -> 18:15Z = Sat 1:15 PM EST); spatial move West 23rd St -> Morningside Heights verified.",
            "why_cut_here": "Cuts cleanly on a devastating PUBLIC-RECORD revelation: Dr. Jonah Beckwith personally takes $120,000/year plus warrants on Alder Social Systems' Behavioral Retention Advisory Board—handing Roman daylight proof without touching a single confidential byte!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Priya safely connected to Miriam Cho without breaching Claire's Rule Two; Priya wants real unvarnished legal reality rather than activist cheerleading.",
                    "what_if_they_fail": "Priya walks into Monday's employer audit unprotected, or Roman violates Claire's Rule Two and costs Hannah her Alder byline.",
                    "why_now": "Priya's Columbia panel just wrapped and Alder's corporate IT audit intensifies over the weekend.",
                },
                "value_charge_flip": "beckwith_alibi: sincere_independent_therapist -> paid_retention_board_architect",
                "active_opposition_and_clock": "Jonah Beckwith's $120,000 Alder advisory seat + Alder's impending security lockout on Priya's corporate laptop + Roman's logged 6:45 PM Greenpoint dinner with Hannah.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Dr. Jonah Beckwith isn't an innocent clinician competing against toxic dating apps; he is literally paid $120k/year to advise Alder Social Systems on behavioral retention before harvesting their burned-out subscribers into Meridian. SHOULD: Expose that exact contradiction in daylight without ever leaning on Hannah's private files.",
            "pressure_and_dilemma": "Roman now holds explosive public governance proof against Jonah Beckwith, yet he must keep every syllable of it locked inside his coat pocket during tonight's Arthur Glick-logged dinner with Hannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman strictly refused any confidential Alder data or press discussion, keeping the ethics wall spotless.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Priya moves to retain Miriam Cho independently, preserving clean separation from Pacific Monthly's reporting.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Public Delaware filing links Meridian co-founder Jonah Beckwith directly to Alder's paid retention board.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Beckwith's undisclosed Alder advisory seat blows a massive hole in Meridian's 'pure therapeutic independence' defense.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Confirms the exact shared Behavioral Retention Advisory Board linking both Season 3 fronts.",
                },
            ],
            "who_knows_what": {
                "npc_priya_subramanian": {
                    "knows": ["Roman warned her honestly about Camila Duarte's 24-month decree and Maya's $15k Q1 loss", "Miriam Cho is an independent former NY AG deputy", "Jonah Beckwith's $120k Alder advisory seat is already public in Delaware filings"],
                    "falsely_believes": ["Her corporate laptop won't be locked until Monday morning back in San Jose"],
                    "hides": ["That she already dropped an anonymized Retention Horizon v4 summary into Pacific Monthly's encrypted tip box before flying east"],
                    "must_not_know": ["That Roman is dating the specific Pacific Monthly reporter assigned to Alder"],
                    "nested_tom": ["Priya respects that Roman refused to listen to a single confidential fact and didn't try to play hero."],
                },
            },
            "cause_and_effect": "Beat 137 Claire's Rule Two -> Because Roman honors Rule Two rigidly while delivering Miriam Cho's card for Dennis, Priya respects his discipline and points him strictly to a public corporate filing revealing Jonah Beckwith's $120k Alder board seat -> Gives Roman clean daylight ammunition for confronting Beckwith tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Whisper a dramatic thriller monologue and slip Roman a secret thumb drive under her teacup.",
                    "original_chosen_reaction": "Respect strict operational security, appreciate Roman's unvarnished honesty about Camila's real costs, point strictly to an already-public Delaware governance filing, and cut contact until she retains Miriam Cho.",
                    "new_light_reframe": "Makes Priya feel like a sharp, credible senior Silicon Valley engineer rather than a disposable plot informant.",
                    "voice_fingerprint_check": "Crisp, technical precision ('next to a muffin display', 'annual advisory retainer one hundred twenty thousand dollars plus performance warrants').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Jonah Beckwith's calm Chicago therapist mask dissolve into a $120,000 retention-board warrant sheet sharpens his focus to ice.",
                    "whole_life_pressure": "Logged off-docket dinner with Hannah in Greenpoint in five hours; zero mention of Beckwith's filing allowed over pasta.",
                    "sensory_perceptions": {
                        "sight": "Crisp Delaware corporate registry print on Priya's phone reading 'Jonah Beckwith - Behavioral Retention Advisory Board.'",
                        "hearing": "Broadway traffic humming past steamed windows.",
                        "touch_and_kinesthetics": "Cold marble counter edge beneath his ringless left hand.",
                        "smell": "Green tea, toasted sesame, and wet wool.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 133 Jonah Beckwith calmly preaching about ten million lonely men rotting on dating apps."],
                    "emotions": {
                        "surface_emotion": "surgical_boundary_discipline",
                        "hidden_underlying_emotion": "icy_clarity_seeing_the_entire_two_stage_loneliness_machine",
                    },
                    "needs": ["Keep tonight's Greenpoint dinner 100% clean of work and confront Jonah Beckwith in broad daylight Sunday"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Camila's real unvarnished cost actually calms her panic by replacing vague dread with concrete legal math.",
                    "whole_life_pressure": "Needs to call Miriam Cho before Alder's San Jose security team finishes its weekend VPN audit.",
                    "sensory_perceptions": {
                        "sight": "Miriam Cho's plain heavy cardstock slipping neatly into her blazer pocket.",
                        "hearing": "The low grind of the espresso hopper behind the bar.",
                        "touch_and_kinesthetics": "Conference lanyard cool against her wrist.",
                        "smell": "Matcha and steamed milk.",
                        "taste": "Plain sencha tea.",
                    },
                    "triggered_memories": ["Sitting in a San Jose engineering review watching executives cheer a 14% spike in day-25 renewal clicks after throttling high-compatibility matches."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_appraisal",
                        "hidden_underlying_emotion": "quiet_determination_to_lawyer_up_cleanly_before_monday",
                    },
                    "needs": ["Retain Miriam Cho immediately from her Midtown hotel room"],
                    "intentions": "Walk out cleanly, dial Miriam Cho's office, and shut off her Alder Slack notifications.",
                    "internal_monologue": "He didn't ask for a single byte. Good. Calling Miriam Cho in twenty minutes, and if Alder's IT team comes knocking before Monday, they talk to a former New York deputy AG.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s138},
        "player_handoff": {
            "active_dilemma": "You now hold verifiable public Delaware proof that Dr. Jonah Beckwith takes $120,000/year plus warrants on Alder Social Systems' Behavioral Retention Advisory Board, yet Claire's Rule One forbids mentioning a single word of it at tonight's Arthur Glick-logged Greenpoint dinner where Hannah is still simmering over Day 2's collapse.",
            "prompt": "Sit across from Hannah at a quiet Greenpoint bistro at 6:45 PM EST with both phones stowed and Arthur Glick's dinner log clear, refuse to hide behind stoic calm, and let the real argument between two stubborn adults land cleanly on the wood.",
        },
    }
    beats.append((p138, b138))

    # =========================================================================
    # BEAT 139: Raw Relational Friction (Someone Behaves Badly) - Two Stubborn Adults
    # (Sat Feb 20, 2027, 6:45 PM EST / 23:45 UTC - Greenpoint Neighborhood Bistro)
    # =========================================================================
    p139 = (
        "Five hours and thirty minutes later at Saturday, February 20 at 6:45 PM EST (23:45 UTC), wet snow drifts past candlelit glass inside a cramped Greenpoint neighborhood bistro four blocks from my hundred-eight-dollar hotel, pre-logged cleanly with Arthur Glick so zero case talk enters the booth. "
        "Hannah hasn't touched her sparkling water in four minutes, staring past my shoulder with that tight, clipped Brooklyn edge she holds when she is trying not to pick a fight over breadsticks. "
        "Honoring the Daylight Pact's brutal-honesty clause instead of nodding like a polite monk, I set my fork cleanly beside my plate and push straight at the real friction sitting between us: "
        "\"Zero work, zero names, zero West Twenty-Third Street, and Arthur Glick has our restaurant address logged in ink. "
        "Now stop tearing your paper napkin into strips and put what you held back last night straight on the table, Hannah. "
        "You sat across Conference Room B this morning defending my name to Claire, and the second we walked onto Manhattan Avenue you turned cold as ice. "
        "If you are angry that I walked into a public Brooklyn showroom on Day Two of our week off, say it straight to my face instead of freezing me out across pasta.\""
    )
    s139 = "\n".join([
        "INT. GREENPOINT NEIGHBORHOOD BISTRO, BROOKLYN - NIGHT",
        "",
        "Candlelight flickers across tight wooden tables. HANNAH drops a torn paper napkin beside her untouched seltzer, glaring squarely across at Roman.",
        "",
        "ROMAN",
        "Zero work, zero names, zero West Twenty-Third Street, and Arthur Glick has our restaurant address logged in ink. Now stop tearing your paper napkin into strips and put what you held back last night straight on the table, Hannah. You sat across Conference Room B this morning defending my name to Claire, and the second we walked onto Manhattan Avenue you turned cold as ice. If you are angry that I walked into a public Brooklyn showroom on Day Two of our week off, say it straight to my face instead of freezing me out across pasta. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_neighborhood_bistro", "emotional": "surgical_boundary_discipline -> raw_unvarnished_candor"}, "Roman breaks polite tension inviting Hannah's real grievance onto the table under the Daylight Pact"),
        "",
        "HANNAH",
        "Fine! Yes, I am furious, Roman, and stop acting like I am being irrational! We waited twenty-two days for five quiet nights in Brooklyn, we got exactly one clean morning, and five hours after I caught the subway you were standing inside Jonah Beckwith's showroom collecting contracts! Did it cross your mind once at one-thirty yesterday afternoon that you could have waited until Tuesday back in Phoenix instead of turning our rare week together into Conference Room B part two?! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "greenpoint_neighborhood_bistro", "emotional": "stung_defensive_exasperation -> hot_unfiltered_resentment"}, "Hannah drops composure and calls out Roman sharply for diving into Meridian on Day 2 of their Brooklyn week"),
        "",
        "A waiter slips two steaming bowls of rigatoni onto the wood and retreats swiftly. Hannah leans closer, voice low and razor-sharp.",
        "",
        "HANNAH",
        "And here is the petty part I didn't want to admit out loud: watching Claire look down her nose at me this morning like I can't keep my boyfriend off my masthead made me want to throw my notebook across West Twenty-Third Street! I worked six years to earn that lead desk, Halek, and you make staying spotless feel like walking a tightrope every single month!",
        "",
        "Three sharp seconds hang over the candle before Hannah catches herself, exhaling slowly with bruised, stubborn honesty.",
        "",
        "HANNAH",
        "Wait. Look at your face right now. You aren't backing down an inch either, are you? Fine. Say your half straight back at me, because I know you didn't walk into Williamsburg to chase my headline, and I sure as hell don't want you nodding politely like a guilty husband just to calm me down. Tell me why you couldn't wait until Tuesday, Roman, and don't dress it up. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "brutal_honesty_clause_tested_live_in_unfiltered_greenpoint_argument"}, "Daylight Pact's brutal-honesty clause withstands raw unfiltered adult conflict without polite evasion", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b139 = {
        "turn_metadata": {
            "beat_id": 139,
            "scene_title": "Two Stubborn Adults",
            "location_id": "greenpoint_neighborhood_bistro",
            "in_world_timestamp": "2027-02-20T23:45:00Z",
            "in_world_day_label": "Saturday, Feb 20, 2027 - 6:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h30m from Beat 138 (18:15Z -> 23:45Z = Sat Feb 20, 6:45 PM EST); spatial move Morningside Heights -> Greenpoint bistro verified.",
            "why_cut_here": "Cuts cleanly at peak authentic relational heat—Hannah owns her unfair pettiness while refusing to shrink her anger, demanding Roman's unvarnished counter-punch rather than polite appeasement.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants Roman to feel the real weight of putting her six-year career under Claire's microscope again; Roman wants unvarnished truth instead of cold silence.",
                    "what_if_they_fail": "Unspoken resentment turns their bi-coastal Daylight Pact brittle right before Season 3's storm peaks.",
                    "why_now": "Saturday night after Claire's brutal 10:30 AM interrogation.",
                },
                "value_charge_flip": "relational_charge: icy_suppression -> raw_equal_friction",
                "active_opposition_and_clock": "Genuine conflict between two adults who refuse to shrink their craft + Claire's logged zero-case-talk rule.",
                "someone_behaves_badly": "Hannah snaps hotly across a public bistro table blaming Roman for putting her under Claire's microscope and admits petty humiliation before catching herself and demanding he hit back honestly.",
            },
            "core_problem": "IS: Protecting your craft and protecting the person you love genuinely collide when the same corporate ecosystem sits on both of your desks. SHOULD: Fight cleanly in daylight rather than smiling politely while trust rots.",
            "pressure_and_dilemma": "Own his mistake of rushing into Williamsburg on Day 2 without apologizing for refusing to abandon Kyle and Trevor to a $16,800/yr trap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Raw honesty clause passes its toughest test yet: zero polite hiding even when feelings turn ugly.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Zero Alder case details spoken; strictly personal emotional fallout.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Roman's Day-2 Williamsburg visit is the exact flashpoint testing their Brooklyn week.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Kept strictly off the bistro table under Arthur Glick's dinner log.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "The emotional cost of living under a second glass wall erupts directly between them.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Arthur Glick logged this dinner cleanly", "She felt humiliated under Claire's gaze this morning", "Roman isn't folding into fake appeasement"],
                    "falsely_believes": ["Roman might try to smooth her anger over with calm logic if she doesn't push him to answer straight"],
                    "hides": ["Deep relief underneath her heat that they can actually fight like equals without either walking out"],
                    "must_not_know": ["About Priya Subramanian or Jonah Beckwith's $120k Alder advisory seat"],
                    "nested_tom": ["Hannah sees the flash of stubborn pushback in Roman's eyes and wants to hear his honest counter-argument without varnish."],
                },
            },
            "cause_and_effect": "Beat 137 Claire's icy interrogation -> Because Hannah swallows humiliation all day until Roman pushes for unvarnished candor at dinner, the real friction erupts cleanly across the table -> Clears the air for Beat 140's earned, stripped-down reconciliation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Stay serenely understanding and tell Roman she admires his crusade.",
                    "original_chosen_reaction": "Let real human pettiness and anger spill out over how exhausting it is defending her desk to Claire twice in four months, then catch herself and demand Roman's equally unvarnished pushback.",
                    "new_light_reframe": "Prevents polite-ethics theater completely; proves their bond survives genuine friction.",
                    "voice_fingerprint_check": "Sharp, grounded, self-aware heat ('Conference Room B part two', 'throw my notebook across West Twenty-Third Street', 'like a guilty husband').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Getting yelled at over rigatoni by someone who doesn't flinch feels infinitely more alive than five years of Strip flattery.",
                    "whole_life_pressure": "Knows he genuinely owed her an honest heads-up Friday morning before stepping onto North Sixth Street.",
                    "sensory_perceptions": {
                        "sight": "Shredded white cocktail napkin beside Hannah's seltzer and steam curling off two bowls of rigatoni.",
                        "hearing": "Low bistro clatter and Hannah's clipped, fierce voice.",
                        "touch_and_kinesthetics": "Warm candle draft across his knuckles resting flat on the table.",
                        "smell": "Tomato basil, garlic, and wet snow from the doorway.",
                        "taste": "Plain sparkling water.",
                    },
                    "triggered_memories": ["Beat 89 Tribeca corner booth when she snapped at him for locking her behind six inches of legal glass."],
                    "emotions": {
                        "surface_emotion": "raw_unvarnished_candor",
                        "hidden_underlying_emotion": "fierce_admiration_and_genuine_regret_for_not_giving_her_friday_morning_first",
                    },
                    "needs": ["Own his blind spot cleanly without shrinking his craft and walk back to Greenpoint together on equal footing"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Saying the petty, humiliated part out loud immediately drains half the poison out of her chest.",
                    "whole_life_pressure": "Monday morning Alder verification sprint; knows she only has three more evenings with Roman before he flies back to Phoenix.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady unyielding eyes across the candle flame.",
                        "hearing": "Waiters clinking plates along the cramped Greenpoint aisle.",
                        "touch_and_kinesthetics": "Warmth returning slowly to her cold fingertips.",
                        "smell": "Fresh parmesan and winter wool.",
                        "taste": "Sharp seltzer.",
                    },
                    "triggered_memories": ["Beat 118 snapping at her desk editor in Las Vegas because 2,400 miles hurt."],
                    "emotions": {
                        "surface_emotion": "hot_unfiltered_resentment",
                        "hidden_underlying_emotion": "raw_love_mixed_with_exhaustion_at_constant_glass_walls",
                    },
                    "needs": ["Hear Roman push back honestly, eat warm pasta, and drop the fight before another night slips away"],
                    "intentions": "Listen to his plain answer without softening her standards, then decide if she walks four blocks back to his Greenpoint hotel.",
                    "internal_monologue": "At least he didn't blink or hand me a smooth apology. Tell me straight why you walked into that loft, Halek, and then let's stop wasting Saturday night.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s139},
        "player_handoff": {
            "active_dilemma": "Hannah just threw her unfiltered anger and humiliation squarely across the bistro table and dared you to answer back without polite appeasement; after you own your Friday blind spot honestly without abandoning your Scottsdale chairs, the walk through falling snow leads four blocks to your quiet Greenpoint hotel room.",
            "prompt": "Step inside your plain $108 Greenpoint hotel room at 9:30 PM EST after finishing dinner honestly, power both phones dark on the windowsill strictly off-docket, and meet Hannah with zero armor left between you.",
        },
    }
    beats.append((p139, b139))

    # =========================================================================
    # BEAT 140: Consensual Adult Sensual Sequence #2 (50% Soft-Erotic / 50% FTB)
    # (Sat Feb 20, 2027, 9:30 PM EST / Feb 21 02:30 UTC - Greenpoint Hotel Room)
    # =========================================================================
    p140 = (
        "Two hours and forty-five minutes later at Saturday, February 20 at 9:30 PM EST (Sunday 02:30 UTC), after I owned my Friday morning blind spot straight over rigatoni without backing off Kyle's chair and Hannah met me halfway through falling snow, we step inside my plain hundred-eight-dollar Greenpoint hotel room overlooking pale Brooklyn roofs. "
        "Zero notebooks, zero laptops, both phones powered completely dark along the frosted windowsill, honoring every word of Arthur Glick's logged wall while refusing to let another corporate storm turn us cold. "
        "I ease the snow-damp wool coat off Hannah's shoulders onto the wooden bench, step close as she turns, and rest my warm palms along the sides of her neck while my thumb brushes below her ear, speaking low against her lips: "
        "\"You were right over dinner about one thing, Hannah: I should have told you Friday morning before walking into Williamsburg, and I am glad you threw every sharp word across that table instead of smiling politely. "
        "Zero case talk inside these four walls, zero glass between us tonight, and nobody from West Twenty-Third Street or Scottsdale owns the next ten hours. "
        "Come here and let me feel you warm against my hands without a single trace of that argument left between us.\""
    )
    s140 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Amber lamp light warms plaster as Roman lifts HANNAH's damp coat away, warm palms cradling her neck.",
        "",
        "ROMAN",
        "You were right over dinner about one thing, Hannah: I should have told you Friday morning before walking into Williamsburg, and I am glad you threw every sharp word across that table instead of smiling politely. Zero case talk inside these four walls, zero glass between us tonight, and nobody from West Twenty-Third Street or Scottsdale owns the next ten hours. Come here and let me feel you warm against my hands without a single trace of that argument left between us. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room_brooklyn", "emotional": "raw_unvarnished_candor -> unhurried_grounded_desire"}, "Roman meets Hannah cleanly after owning his Friday blind spot with zero case talk"),
        "",
        "Hannah slides warm palms beneath his overshirt, drawing his mouth to hers.",
        "",
        "HANNAH",
        "God, you really are infuriating when you own your mistakes without flinching, Halek. Do not say another rational sentence for the rest of Saturday night, just kiss me like that again. Feel how fast all that Manhattan static burns off the second your palms settle steady along my waist and your mouth finds my jawline. Half an hour ago I wanted to throw breadsticks at you, and now I just want you close enough that my cold hands warm right against your ribs. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "greenpoint_hotel_room_brooklyn", "emotional": "hot_unfiltered_resentment -> fierce_unguarded_closeness"}, "Hannah sheds all bistro tension into deeply present adult intimacy"),
        "",
        "His lips trace her neck and collarbone as her knit collar slips free.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm right against my throat and don't rush past a single second. Two stubborn adults fighting over pasta in the snow, and five minutes later all I want is your fingertips caressing slow down my spine, warm skin pressed close beneath this cheap hotel quilt, nothing borrowed and nothing measured by any clock in this city. Stay slow with me while snow hits that window.",
        "",
        "She pulls him onto the cotton pillows and clicks the brass lamp dark.",
        "",
        "HANNAH",
        "Stay right here against me until sunrise, Roman. Whatever Monday morning drops on either of our desks, tonight belongs completely to us, zero glass walls and zero holding back. Fighting you in broad daylight only proved we stopped pretending months ago, so keep your mouth right there along my shoulder and hold me close.",
        "",
        "FADE TO BLACK.",
    ])
    b140 = {
        "turn_metadata": {
            "beat_id": 140,
            "scene_title": "Quiet After the Argument",
            "location_id": "greenpoint_hotel_room_brooklyn",
            "in_world_timestamp": "2027-02-21T02:30:00Z",
            "in_world_day_label": "Saturday, Feb 20, 2027 - 9:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 139 (Sat 23:45Z -> Sun 02:30Z = Sat 9:30 PM EST); spatial move bistro -> Greenpoint hotel verified.",
            "why_cut_here": "Balances 50% non-graphic soft-erotic warmth after real adult reconciliation with 50% crisp HBO fade-to-black cutting straight into Sunday dawn's Scottsdale & Manhattan blows.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both want unperformed, fiercely real physical closeness after fighting honestly as equals before Sunday's storm hits.",
                    "what_if_they_fail": "They carry residual frost into Monday's collision.",
                    "why_now": "Saturday night immediately after clearing the air at dinner; zero case overlap.",
                },
                "value_charge_flip": "relational_bond: bruised_friction -> annealed_adult_intimacy",
                "active_opposition_and_clock": "Sunday 8:20 AM Scottsdale collections call from Kyle + Alder Social Systems locking Priya's laptop overnight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Authentic connection is forged through surviving ugly fights without shrinking, not through frictionless wellness scripts. SHOULD: Claim tonight cleanly before Sunday breaks open.",
            "pressure_and_dilemma": "Even as they hold each other cleanly in the dark, both Season 3 corporate machines are moving overnight across Scottsdale and San Jose.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero case talk, both phones off, strictly honoring personal parity after resolving friction.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Sealed completely outside the hotel room; Alder security locks Priya's laptop offscreen tonight.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Held outside until Kyle calls from Scottsdale at sunrise.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Brent Gallagher threatens Kyle with Clause 9-B collections offscreen in Scottsdale.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Strictly zero work contact tonight; Hannah exits cleanly before phones boot at dawn.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman owned his Friday oversight cleanly without abandoning his principles", "Both phones are powered off with zero case overlap"],
                    "falsely_believes": ["Sunday will stay relatively quiet before Monday's West 23rd Street verification sprint"],
                    "hides": ["Deep certainty that fighting honestly made her trust him twice as much"],
                    "must_not_know": ["That Alder's security team is remotely wiping/locking Priya's laptop overnight"],
                    "nested_tom": ["Hannah knows Roman isn't hiding a single ounce of Vegas armor tonight."],
                },
            },
            "cause_and_effect": "Beat 139 honest Greenpoint bistro fight -> Because neither retreated into polite distance, their reconciliation lands with deep earned weight -> Makes Sunday dawn's sudden multi-front escalation hit twice as hard.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Apologize profusely for getting angry at dinner.",
                    "original_chosen_reaction": "Stay unapologetically sharp, tease him for being infuriating when he owns his mistakes, and pull him cleanly into unhurried, fiercely real intimacy.",
                    "new_light_reframe": "Preserves complete adult parity while grounding the series' central contrast between unscalable real presence and packaged wellness theater.",
                    "voice_fingerprint_check": "Crisp, witty, warmly grounded voice ('infuriating when you own your mistakes', 'two stubborn adults fighting over pasta in the snow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Realizes quietly that surviving an ugly Saturday argument without retreating into smooth performance is the truest proof Vegas is dead.",
                    "whole_life_pressure": "Sunday daylight confrontation with Dr. Jonah Beckwith awaits past sunrise.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes drifting past pale Greenpoint roofs and warm amber glow along Hannah's collarbone.",
                        "hearing": "Soft steady breath close to his ear and quiet Brooklyn winter wind.",
                        "touch_and_kinesthetics": "Warmth of her palms sliding beneath his shirt along his ribs.",
                        "smell": "Cold wool, rain, and warm skin.",
                        "taste": "Soft lingering kiss.",
                    },
                    "triggered_memories": ["Beat 90 Chambers Street radiator after their Tribeca booth confrontation."],
                    "emotions": {
                        "surface_emotion": "unhurried_grounded_desire",
                        "hidden_underlying_emotion": "deep_steady_certainty_in_their_parity",
                    },
                    "needs": ["Hold tonight cleanly without hurrying before Sunday morning arrives"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fighting openly instead of bottling resentment makes stepping close feel effortless.",
                    "whole_life_pressure": "Heads back to Crown Heights cleanly at dawn before either phone powers on.",
                    "sensory_perceptions": {
                        "sight": "Low amber lamp light softening plain hotel plaster.",
                        "hearing": "Roman's quiet unhurried cadence against her throat.",
                        "touch_and_kinesthetics": "Steady fingertips warm along her spine and waist.",
                        "smell": "Cedar soap and crisp winter snow.",
                        "taste": "Warm unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 130 Crown Heights bedroom two nights ago."],
                    "emotions": {
                        "surface_emotion": "fierce_unguarded_closeness",
                        "hidden_underlying_emotion": "quiet_pride_that_they_never_shrink_for_each_other",
                    },
                    "needs": ["Keep tonight completely theirs until winter sunrise"],
                    "intentions": "Click the brass lamp dark and hold him close until dawn.",
                    "internal_monologue": "We fought loud over rigatoni, nobody lied, nobody blinked, and here we are. Monday can wait outside the door.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s140},
        "player_handoff": {
            "active_dilemma": "Sunday dawn breaks crisp over Greenpoint; right after Hannah heads cleanly back to Crown Heights before either phone boots up, both Scottsdale (Kyle & Marcus) and Manhattan (Miriam Cho) light up your screen at once.",
            "prompt": "Fade in to Sunday morning at 8:20 AM EST in your Greenpoint hotel room, see Hannah out cleanly with zero docket overlap, and answer Kyle and Marcus's urgent Scottsdale call while reading Miriam Cho's stark morning alert about Priya.",
        },
    }
    beats.append((p140, b140))

    # =========================================================================
    # BEAT 141: Aftermath - Scottsdale on the Line
    # (Sun Feb 21, 2027, 8:20 AM EST / 13:20 UTC - Greenpoint Hotel Room)
    # =========================================================================
    p141 = (
        "Fade in ten hours and fifty minutes later at Sunday, February 21 at 8:20 AM EST (6:20 AM MST in Arizona) as crisp winter sun stripes the pale plaster wall of my Greenpoint hotel room. "
        "Hannah buttons her dark wool coat cleanly by the door before either phone powers on, resting two warm fingers lightly against my wrist for one unhurried second before stepping out toward the G train back to Crown Heights so zero overlap crosses her notebooks. "
        "The instant the door latches shut, I power my phone on, catch an urgent text from Miriam Cho warning that Priya Subramanian retained her at eight a.m. after Alder remotely locked Priya's laptop overnight, and tap speakerphone straight onto Kyle and Marcus calling tense from Scottsdale: "
        "\"I am completely alone in my Brooklyn room, Marcus, Kyle, so speak plain. "
        "Kyle, your brother Gavin in Denver trusted me not to preach at you or sell you theater, so I am not going to lecture you for signing Meridian's paperwork Tuesday. "
        "Tell me straight what Brent Gallagher just showed you on that Scottsdale screen, and tell me exact numbers on what he threatened when you asked to pause your fourteen-hundred-dollar draft.\""
    )
    s141 = "\n".join([
        "FADE IN:",
        "",
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - MORNING",
        "",
        "Winter glare crosses pale plaster. HANNAH buttons her dark coat at the door, pausing one warm second before letting the latch click cleanly shut.",
        "",
        "HANNAH",
        "Last night stays right where it belongs, Roman, zero hedging and zero polite distance. My phone stays off until I hit Crown Heights, Arthur's log stays spotless, and neither of us shrinks an inch this week. Have a clean Sunday, Halek. "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"location": "crown_heights_brooklyn_apartment", "emotional": "fierce_unguarded_closeness -> steady_clear_headed_resolve"}, "Hannah exits cleanly before phones boot up, keeping Claire's firewall intact"),
        "",
        "The lock clicks. Roman powers his phone on, scanning MIRIAM CHO's alert before putting KYLE (V.O.) and MARCUS (V.O.) onto speaker.",
        "",
        "ROMAN",
        "I am completely alone in my Brooklyn room, Marcus, Kyle, so speak plain. Kyle, your brother Gavin in Denver trusted me not to preach at you or sell you theater, so I am not going to lecture you for signing Meridian's paperwork Tuesday. Tell me straight what Brent Gallagher just showed you on that Scottsdale screen, and tell me exact numbers on what he threatened when you asked to pause your fourteen-hundred-dollar draft. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room_brooklyn", "emotional": "unhurried_grounded_desire -> razor_protective_focus", "knowledge_gained": "alder_remotely_locked_priya_laptop_and_priya_retained_miriam_cho_independently"}, "Roman pivots from Sunday dawn into both Kyle's Scottsdale squeeze and Miriam's alert on Priya"),
        "",
        "KYLE (V.O.)",
        "Man, I feel like an idiot calling you at six in the morning, Roman. Thursday night Gallagher ran a 'Cohort Benchmarking' slide mocking Ray's coffee shop as unlicensed amateur therapy, then pushed me to bring two warehouse guys in for referral credits. Yesterday I called Gavin in Denver, he read the fine print I emailed him, and he told me to cancel immediately before March first. "
        + sc("M", "person_or_agent", "npc_kyle", 50, {"location": "scottsdale_arizona", "emotional": "restless_ambitious_temptation -> stung_embarrassed_awakening", "knowledge_gained": "brent_gallagher_threatened_4200_buyout_and_collections_on_cancellation_request"}, "Kyle realizes Meridian's wellness pitch is a referral-and-buyout trap"),
        "",
        "KYLE (V.O.)",
        "When I emailed Gallagher asking to cancel inside five days, he didn't act friendly anymore. He sent back Clause Nine-B saying my annual membership is already active because I synced the Presence Band, demanded four thousand two hundred dollars cash buyout by Friday, or threatened to refer the balance straight to Maricopa collections and wreck my truck financing!",
        "",
        "MARCUS (V.O.)",
        "Same exact four-thousand-two-hundred-dollar hammer your Brooklyn contact hit, Roman. Oh, and check your text from Miriam Cho too, because Ray just forwarded me a rumor that Greg Halvorsen flew out of Scottsdale private aviation heading east last night. Looks like Meridian's checkbook is landing in New York right beside you. "
        + sc("N", "rule_or_effect", "trg_s3_biometric_cancellation_trap", 50, {"activation_status": "firing", "intensity_level": "gallagher_weaponizes_4200_clause_9b_collections_threat_against_kyle_in_scottsdale"}, "Meridian fires Clause 9-B collections threat against Kyle five days after sign-up in Scottsdale", trigger_id="trg_s3_biometric_cancellation_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"]),
        "",
        "Roman's phone lights up.",
        "",
        "MIRIAM CHO (TEXT)",
        "Priya Subramanian retained me at 8 AM after Alder locked her laptop overnight. Strict ethics wall between her file and yours. Come to Chambers Street Monday 10:15 AM strictly regarding Meridian.",
    ])
    b141 = {
        "turn_metadata": {
            "beat_id": 141,
            "scene_title": "Aftermath: Scottsdale on the Line",
            "location_id": "greenpoint_hotel_room_brooklyn",
            "in_world_timestamp": "2027-02-21T13:20:00Z",
            "in_world_day_label": "Sunday, Feb 21, 2027 - 8:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 50 minutes",
            "calendar_check": "Advances monotonically +10h50m from Beat 140 (02:30Z -> 13:20Z = Sun Feb 21, 8:20 AM EST / 6:20 AM MST); spatial continuity verified.",
            "why_cut_here": "Cuts cleanly on a triple dawn strike: Gallagher hits Kyle with a $4,200 Clause 9-B collections threat, Alder locks Priya's laptop forcing her into Miriam Cho's office, and Greg Halvorsen flies east toward Brooklyn.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kyle wants a real way out of Gallagher's $4,200 Friday collections threat without wrecking his credit; Roman wants exact proof of Meridian's interstate pattern before facing Jonah Beckwith today.",
                    "what_if_they_fail": "Kyle eats a $4,200 buyout or collections hit five days after syncing a wristband, and Alder crushes Priya before Monday.",
                    "why_now": "Gallagher set a Friday buyout deadline on Kyle, Alder locked Priya's laptop overnight, and Halvorsen just flew east.",
                },
                "value_charge_flip": "sunday_calm: restored -> triple_front_escalation",
                "active_opposition_and_clock": "Kyle's Friday $4,200 collections deadline + Alder's overnight laptop lockout on Priya + Greg Halvorsen arriving in New York.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Syncing a Bluetooth wristband on day one is being used as legal pretext to lock a young Scottsdale tradesman into a $4,200 buyout five days later, while Alder simultaneously moves on Priya. SHOULD: Confront Jonah Beckwith face-to-face in daylight today before Meridian's investors tighten the screws Monday.",
            "pressure_and_dilemma": "Roman cannot tell Kyle to breach a signed contract blindly, nor can he touch Priya's Alder defense behind Miriam's ethics wall; his cleanest direct weapon is confronting Dr. Jonah Beckwith on public ground with his own $120,000 Delaware advisory filing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah left cleanly before phones booted; zero docket bleed.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder remotely locking Priya's corporate laptop signals Menlo Park counsel is actively hunting the San Jose leak.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher mocks Ray's roastery as 'unlicensed amateur therapy' and Greg Halvorsen flies east to Brooklyn.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Now hitting both coasts simultaneously: Trevor in Brooklyn and Kyle in Scottsdale face the identical $4,200 Clause 9-B hammer.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam Cho enforces a strict attorney-client ethics wall separating Priya's Alder defense from Roman's Meridian counsel.",
                },
            ],
            "who_knows_what": {
                "npc_kyle": {
                    "knows": ["Gallagher mocked Ray's studio and demanded $4,200 buyout by Friday after Kyle synced the Presence Band", "His brother Gavin warned him to get out immediately"],
                    "falsely_believes": ["He might be forced to pay $4,200 out of pocket to protect his truck financing"],
                    "hides": ["Sharp embarrassment at falling for Meridian's polished pitch after Gavin warned him about slick coaches"],
                    "must_not_know": ["Anything about Hannah Cole, Alder Social Systems, or Priya Subramanian"],
                    "nested_tom": ["Kyle respects that Roman refused to say 'I told you so' at six in the morning."],
                },
                "npc_miriam_cho": {
                    "knows": ["Priya Subramanian retained her at 8:00 AM after Alder locked Priya's laptop remotely", "She must enforce a strict ethics screen between Priya's Alder defense and Roman's Meridian matter"],
                    "falsely_believes": ["Meridian hasn't fired a formal legal warning at Roman yet"],
                    "hides": ["Sharp anticipation watching two separate Silicon Valley and wellness fronts converge on Manhattan"],
                    "must_not_know": ["That Jonah Beckwith's counsel is about to serve Roman and Trevor a cease-and-desist this afternoon"],
                    "nested_tom": ["Miriam knows Roman will respect her ethics wall without asking one question about Priya's files."],
                },
            },
            "cause_and_effect": "Beat 140 quiet Greenpoint night -> Because both fronts accelerated overnight while phones were off, Roman wakes to Kyle's $4,200 collections threat, Priya's Alder laptop lockout, and Halvorsen flying east -> Drives Roman straight onto the Williamsburg waterfront to confront Dr. Jonah Beckwith in broad daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Blame Roman angrily for not stopping him sooner.",
                    "original_chosen_reaction": "Own his embarrassment bluntly ('feel like an idiot calling you at six in the morning'), cite Gavin's common sense, and lay out the exact truck-financing collections leverage Gallagher is using.",
                    "new_light_reframe": "Grounds Clause 9-B in real working-class economic stakes (truck financing, credit score) rather than abstract philosophy.",
                    "voice_fingerprint_check": "Plain Arizona tradesman voice ('wreck my truck financing', 'syncing the Presence Band').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Brent Gallagher mock Ray Mendoza's honest twelve-year roastery while threatening a kid's truck loan snaps his strategy into razor focus.",
                    "whole_life_pressure": "Monday 10:15 AM appointment at Miriam Cho's office; $2,688 left in checking until Stripe releases Thursday.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun across hotel carpet and Miriam Cho's stark morning text glowing beside Kyle's caller ID.",
                        "hearing": "The worried tremor beneath Kyle's plain Scottsdale voice.",
                        "touch_and_kinesthetics": "Cool phone glass gripped firmly against his palm.",
                        "smell": "Fresh hotel coffee and crisp winter draft from the sill.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 63 reading Gavin's email entrusting his younger brother Kyle to Roman's Phoenix circle."],
                    "emotions": {
                        "surface_emotion": "razor_protective_focus",
                        "hidden_underlying_emotion": "cold_unwavering_resolve_to_strip_beckwiths_clinical_mask_off_in_daylight",
                    },
                    "needs": ["Confront Dr. Jonah Beckwith face-to-face on public ground today using strictly public records"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold adrenaline after waking up to a dead remotely-wiped Alder MacBook screen.",
                    "whole_life_pressure": "Her return flight to San Jose leaves Tuesday; Menlo Park legal already emailed her personal Gmail demanding a Monday 9 AM compliance call.",
                    "sensory_perceptions": {
                        "sight": "Black corporate MacBook screen displaying 'Device Locked by Alder MDM.'",
                        "hearing": "Miriam Cho's calm, authoritative Manhattan voice walking her through legal preservation.",
                        "touch_and_kinesthetics": "Cold metal table edge inside Miriam's Sunday emergency office session.",
                        "smell": "Strong black tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Roman warning her yesterday at Morningside Heights about Camila Duarte getting blindsided without counsel."],
                    "emotions": {
                        "surface_emotion": "taut_controlled_poise",
                        "hidden_underlying_emotion": "deep_relief_that_she_took_miriam_chos_card_twenty_hours_ago",
                    },
                    "needs": ["Keep her personal devices legally preserved and block Alder's Monday morning fishing expedition"],
                    "intentions": "Sign Miriam Cho's formal engagement letter and route every Menlo Park email strictly through counsel.",
                    "internal_monologue": "Thank God Dennis sent Halek with that card yesterday. If I had answered Alder's security ping alone at seven a.m., they would have buried me before lunch.",
                    "offscreen_activity": "Meets Miriam Cho privately in Lower Manhattan to sign formal whistleblower representation after Alder remotely locks her work laptop.",
                },
            ],
        },
        "screenplay_beat": {"script": s141},
        "player_handoff": {
            "active_dilemma": "Brent Gallagher just weaponized Clause 9-B ($4,200 buyout/collections) against Kyle in Scottsdale, Greg Halvorsen flew east toward Brooklyn, and Priya is now safely behind Miriam Cho's ethics wall; Dr. Jonah Beckwith agreed to meet you alone for fifteen minutes on a freezing Williamsburg waterfront bench at 2:00 PM.",
            "prompt": "Meet Dr. Jonah Beckwith at 2:00 PM EST on a public Williamsburg East River bench with zero hidden recorders, lay Trevor's contract, Kyle's collections threat, and Jonah's public $120,000 Alder Social Systems advisory seat flat between you, and test whether the clinician actually believes his own pitch.",
        },
    }
    beats.append((p141, b141))

    # =========================================================================
    # BEAT 142: Ideological & Tactical Showdown - The Clinician's Pitch
    # (Sun Feb 21, 2027, 2:00 PM EST / 19:00 UTC - Williamsburg Waterfront Bench)
    # =========================================================================
    p142 = (
        "Five hours and forty minutes later at Sunday, February 21 at 2:00 PM EST (19:00 UTC), icy wind cuts off the East River across an empty cedar bench along North Fifth Street Pier in Williamsburg, Manhattan glass gleaming cold across the gray water. "
        "Dr. Jonah Beckwith sits beside me in a tailored camel overcoat holding a paper tea cup, completely composed without Brent Gallagher or eucalyptus diffusers anywhere near him. "
        "I set three plain printed public sheets flat on the cold cedar between us: Trevor O'Malley's Clause Nine-B buyout table, Kyle's five-day Scottsdale collections threat, and the public October Delaware governance filing listing Jonah Beckwith on Seat Four of Alder Social Systems' Behavioral Retention Advisory Board, and meet his calm gaze squarely: "
        "\"No loft lighting and no ambient cello out here, Jonah, just three pieces of daylight paper. "
        "In Brooklyn, your billing desk used a wrist sensor to fail a thirty-five-year-old actuary's exit review the exact week he started dating a real woman outside your lounge. "
        "In Scottsdale, Brent Gallagher just threatened a young warehouse worker's truck loan over a four-thousand-two-hundred-dollar buyout five days after he synced your band. "
        "And on that bottom public Delaware sheet sits your own name taking one hundred twenty thousand dollars a year plus warrants on Alder Social Systems' Behavioral Retention Advisory Board, the exact dating-app conglomerate whose cancelled Hearth subscribers get targeted by Meridian forty minutes later. "
        "Look me in the eye in this wind and tell me you still think you are healing lonely men instead of farming them at both ends of the funnel.\""
    )
    s142 = "\n".join([
        "EXT. WILLIAMSBURG WATERFRONT PIER, BROOKLYN - AFTERNOON",
        "",
        "Gray East River wind lifts paper edges flat across a cedar bench. DR. JONAH BECKWITH studies the Delaware advisory filing calmly without flinching.",
        "",
        "ROMAN",
        "No loft lighting and no ambient cello out here, Jonah, just three pieces of daylight paper. In Brooklyn, your billing desk used a wrist sensor to fail a thirty-five-year-old actuary's exit review the exact week he started dating a real woman outside your lounge. In Scottsdale, Brent Gallagher just threatened a young warehouse worker's truck loan over a four-thousand-two-hundred-dollar buyout five days after he synced your band. And on that bottom public Delaware sheet sits your own name taking one hundred twenty thousand dollars a year plus warrants on Alder Social Systems' Behavioral Retention Advisory Board, the exact dating-app conglomerate whose cancelled Hearth subscribers get targeted by Meridian forty minutes later. Look me in the eye in this wind and tell me you still think you are healing lonely men instead of farming them at both ends of the funnel. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "williamsburg_waterfront_pier", "emotional": "razor_protective_focus -> cold_unblinking_clarity"}, "Roman confronts Jonah Beckwith 1-on-1 with Clause 9-B abuses and his public $120k Alder advisory seat"),
        "",
        "Jonah sips his hot tea slowly, studying the Manhattan skyline before answering with chilling, unhurried conviction.",
        "",
        "JONAH BECKWITH",
        "You really did do your homework on public registries, Roman. Fine, drop the outrage and look at the world as it actually exists. Yes, I sit on Alder's advisory board, completely disclosed in corporate filings, because ten million men already live inside algorithmic dating apps and refusing to advise those platforms leaves engineers optimizing blind. If a burned-out Hearth subscriber opts into targeted wellness advertising and walks into my lounge instead of spiraling on toxic forums, I call that harm reduction, not farming. "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"location": "williamsburg_waterfront_pier", "emotional": "earnest_philosophical_challenge -> icy_pragmatic_conviction"}, "Jonah openly defends his $120k Alder advisory seat as 'harm reduction' while revealing his steel underneath"),
        "",
        "Jonah reaches inside his camel coat and sets a crisp folded attorney letter flat on top of Roman's three sheets.",
        "",
        "JONAH BECKWITH",
        "As for your Scottsdale tradesman and Trevor O'Malley, I will personally review Brent's collections tone Monday because sloppy enforcement hurts our clinical mission. Yet hear me clearly about commitment contracts, Roman: your romantic gospel of twelve folding chairs in a coffee roastery helps twelve men a quarter and pays you twelve hundred dollars in checking. Real infrastructure costs fourteen hundred a month, real commitment requires teeth, and neither you nor Nevada Gaming Control can shut down a completely legal membership agreement. "
        + sc("W", "object", "obj_meridian_cease_and_desist", 75, {"spatial_location": "williamsburg_waterfront_bench_and_ray_roastery_inbox", "functional_or_digital_state": "meridian_counsel_served_tortious_interference_cease_and_desist_on_roman_trevor_and_ray_roastery"}, "Meridian serves formal tortious-interference cease-and-desist notices on Roman, Trevor, and Ray's studio"),
        "",
        "Jonah stands smoothly, buttoning his collar against the river wind.",
        "",
        "JONAH BECKWITH",
        "Read that letter before you recruit another one of my Brooklyn members across a coffee counter. Our counsel served formal tortious-interference cease-and-desist notices on you, Trevor O'Malley, and your Scottsdale studio landlord an hour ago. Tomorrow at five p.m. our expansion permit clears the Williamsburg civic board cleanly with Greg Halvorsen sitting beside me. Stay inside your twelve chairs, Roman, before you burn your last three thousand dollars fighting a contract you cannot break. "
        + sc("N", "rule_or_effect", "trg_s3_loneliness_franchise_audit", 75, {"activation_status": "firing", "intensity_level": "meridian_fires_tortious_interference_cease_and_desist_ahead_of_monday_5pm_williamsburg_civic_hearing"}, "Jonah Beckwith strikes back legally ahead of Monday 5 PM Williamsburg civic expansion hearing", trigger_id="trg_s3_loneliness_franchise_audit", targets=["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"]),
    ])
    b142 = {
        "turn_metadata": {
            "beat_id": 142,
            "scene_title": "The Clinician's Pitch",
            "location_id": "williamsburg_waterfront_pier",
            "in_world_timestamp": "2027-02-21T19:00:00Z",
            "in_world_day_label": "Sunday, Feb 21, 2027 - 2:00 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 40 minutes",
            "calendar_check": "Advances monotonically +5h40m from Beat 141 (13:20Z -> 19:00Z = Sun 2:00 PM EST); spatial move Greenpoint -> Williamsburg Pier verified.",
            "why_cut_here": "Cuts cleanly on Jonah's razor counter-stroke: zero cartoon panic, chillingly articulate 'harm reduction' self-justification, formal tortious-interference notices hitting Roman, Trevor, and Ray, and a ticking Monday 5:00 PM Williamsburg civic-board clock with Greg Halvorsen arriving.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Jonah to face the hypocrisy of farming loneliness at both ends of the Alder-Meridian funnel; Jonah wants Roman intimidated cleanly back into Scottsdale before Monday's 5:00 PM Williamsburg civic board vote.",
                    "what_if_they_fail": "Meridian wins tax-abated Brooklyn expansion Monday at 5 PM while burying Trevor and Kyle under enforceable private contracts and threatening Ray's roastery again.",
                    "why_now": "Twenty-seven hours before Monday's 5:00 PM Williamsburg civic-board expansion hearing.",
                },
                "value_charge_flip": "leverage: roman_public_proof -> beckwith_legal_and_ideological_counterpunch",
                "active_opposition_and_clock": "Meridian's tortious-interference cease-and-desist targeting Roman, Trevor, and Ray + Monday 5:00 PM Williamsburg civic hearing with Greg Halvorsen.",
                "someone_behaves_badly": "Jonah weaponizes Roman's exact Season 2 poverty ('pays you twelve hundred dollars in checking') while dropping legal threats onto Ray Mendoza's innocent Scottsdale roastery.",
            },
            "core_problem": "IS: Meridian operates behind completely legal membership agreements and an articulate founder who genuinely believes venture scale beats unscalable craft—and just aimed tortious-interference letters straight at Trevor and Ray. SHOULD: Challenge the deceptive Alder-Meridian pipeline strictly in public daylight without exposing Trevor or Ray to private contract ruin.",
            "pressure_and_dilemma": "Roman cannot win a private breach-of-contract war on $2,688 checking; tomorrow morning's 10:15 AM Chambers Street session with Miriam Cho must find a clean public-record lever ahead of the 5:00 PM civic board.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman stayed 100% on public records without touching a single confidential West 23rd Street fact.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Jonah openly concedes his Alder advisory seat while assuming Alder's internal match-throttling code remains safely sealed.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian escalates directly against Ray's roastery and sets Monday 5:00 PM Williamsburg civic expansion hearing with Greg Halvorsen.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Jonah explicitly defends Clause 9-B as legal 'commitment teeth' and serves Trevor a cease-and-desist.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Jonah admits advising Alder directly, cementing the live intersection between both Season 3 tracks.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Roman knows about his $120k Alder advisory seat and Kyle's collections threat", "Meridian just served tortious-interference cease-and-desists on Roman, Trevor, and Ray", "Greg Halvorsen joins him at tomorrow's 5:00 PM Williamsburg civic board hearing"],
                    "falsely_believes": ["Alder's internal match-throttling telemetry is completely sealed and Pacific Monthly isn't investigating Alder Social Systems"],
                    "hides": ["Genuine irritation that Brent Gallagher's sloppy Scottsdale collections threat gave Roman a sympathetic example"],
                    "must_not_know": ["That Priya Subramanian retained Miriam Cho or that Hannah Cole is investigating Alder Social Systems"],
                    "nested_tom": ["Jonah believes threatening Ray's Scottsdale roastery and Trevor's clearance will force Roman to back down before Monday at five."],
                },
            },
            "cause_and_effect": "Beat 141 Kyle's collections threat -> Because Roman confronts Jonah Beckwith directly with his $120k Alder board seat, Jonah drops the warm therapist veil, defends scalable retention pragmatically, and serves tortious-interference letters ahead of Monday's 5:00 PM civic hearing -> Sends Roman straight into Miriam Cho's office Monday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Deny sitting on Alder's board angrily or panic over getting exposed.",
                    "original_chosen_reaction": "Own the public advisory seat calmly as 'harm reduction,' expose Roman's small-scale limitation with surgical accuracy, and calmly serve a crisp tortious-interference letter hitting Roman's exact legal vulnerability.",
                    "new_light_reframe": "Elevates Season 3's conflict into genuine prestige-TV moral and structural warfare: scalable corporate paternalism vs. unscalable craft.",
                    "voice_fingerprint_check": "Cool, articulate therapist-executive cadence ('call that harm reduction, not farming', 'real commitment requires teeth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Jonah's swipe at Ray Mendoza's roastery proves that underneath the brushed-cotton calm sits the exact same coercive reflex as Halvorsen and Solis.",
                    "whole_life_pressure": "Needs to warn Ray and Trevor calmly tonight and bring Meridian's cease-and-desist straight to Miriam Cho at 10:15 AM Monday.",
                    "sensory_perceptions": {
                        "sight": "Gray whitecaps on the East River and Meridian's heavy bond-paper legal notice pinning his three public sheets to the cedar bench.",
                        "hearing": "Ferry horn echoing low across cold water as Jonah walks briskly toward Wythe Avenue.",
                        "touch_and_kinesthetics": "Biting river wind numbing bare knuckles.",
                        "smell": "Cold brine and winter river mist.",
                        "taste": "Sharp cold air.",
                    },
                    "triggered_memories": ["Beat 60 Greg Halvorsen lecturing him about leaving half a million dollars on a coffee counter."],
                    "emotions": {
                        "surface_emotion": "cold_unblinking_clarity",
                        "hidden_underlying_emotion": "quiet_certainty_that_monday_5pm_public_civic_board_is_where_jonahs_armor_cracks",
                    },
                    "needs": ["Get Miriam Cho's exact legal assessment of the cease-and-desist and civic-board standing Monday at 10:15 AM"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jonah_beckwith",
                    "entity_type": "human",
                    "unconscious_effects": "Briefly rattled by seeing his October Delaware advisory filing printed in Roman's hand, masked completely beneath practiced clinical composure.",
                    "whole_life_pressure": "Greg Halvorsen expects tomorrow's 5:00 PM Williamsburg expansion permit vote to pass unanimously ahead of Series B close.",
                    "sensory_perceptions": {
                        "sight": "Roman sitting motionless beside the legal letter on the cold cedar bench.",
                        "hearing": "Wind whistling past pier railings.",
                        "touch_and_kinesthetics": "Cooling cardboard tea cup warming his gloved palm.",
                        "smell": "River salt and chamomile.",
                        "taste": "Faint warm tea.",
                    },
                    "triggered_memories": ["Signing Halvorsen's Series A term sheet knowing investor retention targets would dictate pricing."],
                    "emotions": {
                        "surface_emotion": "icy_pragmatic_conviction",
                        "hidden_underlying_emotion": "sharp_annoyance_that_gallaghers_scottsdale_collections_threat_gave_roman_ammunition",
                    },
                    "needs": ["Reign in Gallagher's tone in Scottsdale and glide smoothly through Monday 5:00 PM's Williamsburg civic board"],
                    "intentions": "Call Greg Halvorsen and Alder's VP of Trust & Safety to ensure tomorrow's municipal permit hearing stays quiet and scripted.",
                    "internal_monologue": "He pulled the Delaware proxy sheet. Fine, let him wave it at a cedar bench; the cease-and-desist keeps him and O'Malley off our backs through tomorrow's five o'clock vote.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s142},
        "player_handoff": {
            "active_dilemma": "Dr. Jonah Beckwith calmly defended his $120,000 Alder advisory seat as 'harm reduction' and hit you, Trevor O'Malley, and Ray Mendoza's Scottsdale studio with tortious-interference cease-and-desist notices twenty-seven hours before Meridian's Monday 5:00 PM Williamsburg civic-board expansion vote with Greg Halvorsen.",
            "prompt": "Bring Meridian's cease-and-desist straight into Miriam Cho's Chambers Street office Monday at 10:15 AM EST, respect her strict ethics wall regarding Priya Subramanian completely, and find the exact lawful public-record play before 5:00 PM.",
        },
    }
    beats.append((p142, b142))

    # =========================================================================
    # BEAT 143: Legal Boundaries & The Ethics Screen - Two Separate Tables
    # (Mon Feb 22, 2027, 10:15 AM EST / 15:15 UTC - Miriam Cho Law Office)
    # =========================================================================
    p143 = (
        "Nineteen hours and fifteen minutes later at Monday, February 22 at 10:15 AM EST (15:15 UTC), winter sleet taps Miriam Cho's fourth-floor Chambers Street glass as I set Meridian's tortious-interference cease-and-desist flat across her oak desk beside Trevor's Clause Nine-B buyout sheet and Jonah Beckwith's public Delaware advisory filing. "
        "Knowing Priya Subramanian sits behind Miriam's separate whistleblower retainer wall, I put that boundary upfront before asking a single legal question: "
        "\"Zero questions about your new Silicon Valley client, Miriam, keep that ethics wall concrete. "
        "Just read Meridian's Sunday cease-and-desist targeting me, Trevor O'Malley, and Ray Mendoza's roastery, and give me the unvarnished legal truth before five o'clock today. "
        "Can Jonah Beckwith actually enforce a four-thousand-two-hundred-dollar biometric exit buyout on Trevor and Kyle, what happens if Trevor and I speak strictly on public record at Williamsburg's five p.m. municipal expansion hearing, and what public docket alert just popped up on your second monitor?\""
    )
    s143 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - MORNING",
        "",
        "Sleet streaks high windows above stacked binders. MIRIAM CHO studies Meridian's cease-and-desist cleanly while a fresh federal PACER alert glows on her second screen.",
        "",
        "ROMAN",
        "Zero questions about your new Silicon Valley client, Miriam, keep that ethics wall concrete. Just read Meridian's Sunday cease-and-desist targeting me, Trevor O'Malley, and Ray Mendoza's roastery, and give me the unvarnished legal truth before five o'clock today. Can Jonah Beckwith actually enforce a four-thousand-two-hundred-dollar biometric exit buyout on Trevor and Kyle, what happens if Trevor and I speak strictly on public record at Williamsburg's five p.m. municipal expansion hearing, and what public docket alert just popped up on your second monitor? "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "miriam_cho_manhattan_office"}, "Roman brings Meridian's cease-and-desist to Miriam Cho while respecting her Priya ethics wall"),
        "",
        "MIRIAM CHO",
        "Thank you for keeping my separate client completely off this desk, Roman. Now hear the blunt truth on Meridian: unlike Rafael Solis, Jonah Beckwith did not forge a DocuSign key or wipe a gaming server. Under standard commercial contract law, a signed twelve-month membership agreement with a liquidated buyout clause is annoyingly enforceable unless New York's Consumer Protection Bureau or Arizona's AG proves deceptive undisclosed data brokerage. "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"emotional": "razor_litigator_certainty -> sharp_pragmatic_caution", "knowledge_gained": "reviewed_meridian_tortious_interference_cease_and_desist_and_clause_9b_contract"}, "Miriam confirms Meridian's annual contracts hold on paper without regulatory proof of deceptive brokerage"),
        "",
        "Miriam taps Meridian's cease-and-desist twice with her silver pen.",
        "",
        "MIRIAM CHO",
        "That tortious-interference letter, however, is pure corporate bluffing designed to scare you away from tonight's five p.m. Williamsburg community-board hearing. Meridian is applying for a commercial tax-abated expansion permit for a second Brooklyn campus. Under New York's anti-SLAPP statute, truthful public testimony by you and Trevor O'Malley about your own verified contracts and Jonah Beckwith's public Delaware advisory seat is completely protected municipal speech. Just do not tell anyone to breach their contract, and keep Ray's roastery completely out of it.",
        "",
        "Miriam turns her second monitor half an inch toward Roman, expression darkening sharply.",
        "",
        "MIRIAM CHO",
        "And this is strictly public federal PACER news filed fifteen minutes ago in Northern California, zero breach of my client screen: Alder Social Systems' Menlo Park counsel just filed a John Doe trade-secret misappropriation action seeking expedited discovery into who exported Retention Horizon Four telemetry before flying east. Worse, notice line six of their public preservation list: they are subpoenaing external GitHub commit logs from a shared Sunnyvale acoustic-and-signal test repo. Call Dennis Chen after five o'clock, Roman, because Silicon Valley just opened fire on California too. "
        + sc("W", "object", "obj_alder_california_subpoena", 75, {"spatial_location": "northern_district_california_pacer_and_miriam_monitor", "functional_or_digital_state": "alder_filed_john_doe_trade_secret_action_targeting_sunnyvale_github_test_repo_linked_to_dennis"}, "Public Northern California PACER filing exposes Alder's John Doe trade-secret subpoena targeting Dennis's Sunnyvale test repo"),
        "",
        "Miriam closes Roman's Meridian folder crisply.",
        "",
        "MIRIAM CHO",
        "Walk cleanly into Williamsburg Civic Hall at five, put Jonah's public advisory seat and Clause Nine-B straight onto the municipal transcript, and do not whisper a word across the press rope if Hannah shows up wearing her badge.",
    ])
    b143 = {
        "turn_metadata": {
            "beat_id": 143,
            "scene_title": "Two Separate Tables",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-22T15:15:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 10:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 15 minutes",
            "calendar_check": "Advances monotonically +19h15m from Beat 142 (Sun 19:00Z -> Mon 15:15Z = Mon Feb 22, 10:15 AM EST); spatial move Pier -> Chambers St verified.",
            "why_cut_here": "Cuts cleanly with two sharp stakes armed for 5:00 PM: New York anti-SLAPP shields truthful public testimony at Williamsburg Civic Hall tonight, while Alder's brand-new California John Doe suit threatens Dennis Chen's shared Sunnyvale repo!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a lawful way to counter Meridian's cease-and-desist and Clause 9-B without ruining Trevor or Ray; Miriam wants Roman protected under NY anti-SLAPP while warning him of Alder's brand-new public California filing.",
                    "what_if_they_fail": "Meridian glides past the 5 PM Williamsburg permit vote unchallenged while Alder's Menlo Park lawyers ambush Dennis Chen in California.",
                    "why_now": "Less than seven hours until Williamsburg's 5:00 PM civic-board hearing, and Alder filed in Northern California fifteen minutes ago.",
                },
                "value_charge_flip": "legal_path: blocked_by_contract -> public_anti_slapp_window_vs_california_strike",
                "active_opposition_and_clock": "Alder's brand-new Northern California John Doe trade-secret subpoena targeting Dennis's Sunnyvale repo + 6 hours 45 minutes to Williamsburg Civic Hall at 5:00 PM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Meridian's contracts hold on paper without deceptive-brokerage proof, AND Alder just escalated into Northern California federal court targeting a Sunnyvale repo tied to Dennis. SHOULD: Put Meridian's biometric lock-in and Jonah's public Alder seat onto the open municipal record at 5:00 PM without touching a single confidential press or legal wall.",
            "pressure_and_dilemma": "Speaking at Williamsburg Civic Hall under NY anti-SLAPP is 100% lawful and public, yet puts Roman directly in front of Greg Halvorsen, Jonah Beckwith, and Hannah Cole behind the press rope right as California erupts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Miriam reminds Roman of Claire's Rule Three: zero whispers across the press rope if Hannah covers tonight's municipal hearing.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's public Northern California John Doe suit escalates the probe sharply and drags Dennis Chen's Sunnyvale repo directly into the crosshairs.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's tax-abated Brooklyn expansion permit faces public municipal scrutiny at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Miriam confirms Clause 9-B stays enforceable privately unless regulatory scrutiny forces deceptive-brokerage disclosure or public retreat.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam maintains strict attorney-client separation between Priya and Roman while both fronts race toward 5:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Meridian's cease-and-desist is bluster against NY anti-SLAPP municipal testimony", "Alder just filed a Northern California John Doe suit targeting a shared Sunnyvale GitHub repo", "Priya's private files stay strictly walled off from Roman"],
                    "falsely_believes": ["Greg Halvorsen will probably stay off the microphone tonight and let Jonah speak alone"],
                    "hides": ["Fierce litigator focus preparing to quash Alder's California discovery subpoena for Priya"],
                    "must_not_know": ["What Claire Bennett is about to greenlight at West 23rd Street at 5:00 PM"],
                    "nested_tom": ["Miriam knows Roman is sharp enough to keep his three-minute municipal speech strictly factual and devastating."],
                },
            },
            "cause_and_effect": "Beat 142 Jonah's cease-and-desist -> Because Roman brings it straight to Miriam Cho while respecting her Priya ethics screen, Miriam hands him NY anti-SLAPP armor for 5:00 PM Williamsburg Civic Hall while exposing Alder's California strike on Dennis's Sunnyvale repo -> Launches Beat 144's Season 3 Act I cliffhanger convergence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Secretly slip Roman Priya's Alder files anyway to help him win.",
                    "original_chosen_reaction": "Enforce her attorney-client ethics screen rigorously, admit honestly that Meridian's contracts hold legally on paper, arm Roman strictly with NY anti-SLAPP public-testimony rules, and share only public California PACER news.",
                    "new_light_reframe": "Reinforces realistic legal constraints: nobody wins by magic paperwork or broken ethics.",
                    "voice_fingerprint_check": "Crisp former-NY-AG litigator syntax ('annoyingly enforceable', 'pure corporate bluffing', 'zero breach of my client screen').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Alder's California subpoena name a Sunnyvale test repo immediately brings back Maya's permanent $15,000 Q1 scar.",
                    "whole_life_pressure": "Must warn Trevor cleanly about NY anti-SLAPP rules before 5:00 PM and check on Dennis the second the civic hearing wraps.",
                    "sensory_perceptions": {
                        "sight": "Cold sleet streaming past Chambers Street windows and PACER docket text glowing on Miriam's second screen.",
                        "hearing": "The crisp metallic tap of Miriam's silver pen against heavy bond paper.",
                        "touch_and_kinesthetics": "Cool oak table edge steady under both forearms.",
                        "smell": "Old case binders and sharp Manhattan espresso.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 85 watching Maya's face over video when Bradford Keene's Delaware FedEx envelope hit their San Jose kitchen table."],
                    "emotions": {
                        "surface_emotion": "taut_disciplined_resolve",
                        "hidden_underlying_emotion": "fierce_determination_not_to_let_alder_bleed_dennis_and_maya_a_second_time",
                    },
                    "needs": ["Deliver three devastating, 100% factual public-record minutes at Williamsburg Civic Hall at 5:00 PM"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Admires how cleanly Roman navigates legal walls now compared to his impulsive Season 2 arrival.",
                    "whole_life_pressure": "Drafting Priya's protective motion for Northern California before Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Two completely separate client binders spaced three feet apart on her oak desk.",
                        "hearing": "Radiator steam hissing beside the fourth-floor sill.",
                        "touch_and_kinesthetics": "Smooth silver barrel of her fountain pen.",
                        "smell": "Paper ink and cold rain.",
                        "taste": "Bitter oolong tea.",
                    },
                    "triggered_memories": ["Beat 73 telling Roman to stop lecturing a former NY AG deputy on how con men bluff."],
                    "emotions": {
                        "surface_emotion": "sharp_pragmatic_caution",
                        "hidden_underlying_emotion": "quiet_respect_for_romans_growth_and_discipline",
                    },
                    "needs": ["Keep both ethics screens bulletproof while protecting Priya and guiding Roman lawfully"],
                    "intentions": "File Priya's California counsel appearance right after Roman exits.",
                    "internal_monologue": "Give Halek three clean minutes on a public Williamsburg microphone and watch how fast Jonah Beckwith's tax-abatement board asks uncomfortable questions.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s143},
        "player_handoff": {
            "active_dilemma": "New York anti-SLAPP protects truthful public testimony at Williamsburg's 5:00 PM municipal expansion hearing, while Alder Social Systems just filed a Northern California John Doe trade-secret subpoena pointing straight at Dennis Chen's Sunnyvale test repo.",
            "prompt": "Step cleanly up to the public-comment microphone inside Williamsburg Public Civic Hall at 5:10 PM EST beside Trevor O'Malley, keep zero private contact with Hannah behind the press rope, and put Jonah Beckwith's $120,000 Alder advisory seat and Clause 9-B straight onto the public municipal record in front of Greg Halvorsen.",
        },
    }
    beats.append((p143, b143))

    # =========================================================================
    # BEAT 144: Season 3 Act I Cliffhanger - The Shared Advisory Seat
    # (Mon Feb 22, 2027, 5:10 PM EST / 22:10 UTC - Williamsburg Public Civic Hall)
    # =========================================================================
    p144 = (
        "Six hours and fifty-five minutes later at Monday, February 22 at 5:10 PM EST (22:10 UTC), fluorescent glare fills the packed wood-paneled chamber of Williamsburg Public Civic Hall where Meridian Brotherhood Collective seeks municipal tax-abated expansion approval for a second Brooklyn lounge. "
        "At the developer table sits Dr. Jonah Beckwith flanked directly by Scottsdale investor Greg Halvorsen (forty-four, cashmere blazer, Season One's rejected forty-five-thousand-dollar check come east in person) while an Alder Social Systems vice president watches quietly from row two. "
        "Twenty feet across the center aisle behind the public press bench sits Hannah Cole wearing her Pacific Monthly press badge cleanly over her dark coat, notebook open, zero personal glance crossing the room under Claire's Rule Three. "
        "When the civic chair calls my name for three minutes of public comment beside Trevor O'Malley and two other locked-in Brooklyn members, I step cleanly to the brass microphone holding strictly public records and speak plain onto the municipal transcript: "
        "\"Roman Halek, speaking strictly on public municipal record regarding Meridian Brotherhood Collective's tax-abated Brooklyn expansion permit. "
        "Before this board grants public relief to a fourteen-hundred-dollar-a-month wellness club, read three verified public documents I am entering beside Brooklyn resident Trevor O'Malley. "
        "First, Clause Nine-B enforcing a four-thousand-two-hundred-dollar buyout unless members pass a subjective wristband score run by Meridian's billing desk, matching a Scottsdale collections threat five days ago. "
        "Second, an October twenty-ninth ad timestamp targeting Mr. O'Malley forty minutes after he cancelled Alder Social Systems' Hearth app. "
        "Third, Delaware's public governance filing placing Doctor Jonah Beckwith on Seat Four of Alder Social Systems' Behavioral Retention Advisory Board at one hundred twenty thousand dollars a year plus warrants. "
        "Ask Mr. Halvorsen and Doctor Beckwith whether Brooklyn taxpayers should subsidize a lounge that profits from online loneliness and bills ransom when men graduate.\""
    )
    s144 = "\n".join([
        "INT. WILLIAMSBURG PUBLIC CIVIC HALL, BROOKLYN - DUSK",
        "",
        "DR. JONAH BECKWITH sits beside GREG HALVORSEN, 44. HANNAH writes behind the press rope as Roman addresses the microphone beside TREVOR O'MALLEY.",
        "",
        "ROMAN",
        "Roman Halek, speaking strictly on public municipal record regarding Meridian Brotherhood Collective's tax-abated Brooklyn expansion permit. Before this board grants public relief to a fourteen-hundred-dollar-a-month wellness club, read three verified public documents I am entering beside Brooklyn resident Trevor O'Malley. First, Clause Nine-B enforcing a four-thousand-two-hundred-dollar buyout unless members pass a subjective wristband score run by Meridian's billing desk, matching a Scottsdale collections threat five days ago. Second, an October twenty-ninth ad timestamp targeting Mr. O'Malley forty minutes after he cancelled Alder Social Systems' Hearth app. Third, Delaware's public governance filing placing Doctor Jonah Beckwith on Seat Four of Alder Social Systems' Behavioral Retention Advisory Board at one hundred twenty thousand dollars a year plus warrants. Ask Mr. Halvorsen and Doctor Beckwith whether Brooklyn taxpayers should subsidize a lounge that profits from online loneliness and bills ransom when men graduate. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "williamsburg_public_civic_hall", "emotional": "taut_disciplined_resolve -> steady_public_command"}, "Roman enters Clause 9-B, Trevor's 40-minute Hearth timestamp, and Jonah's $120k Alder advisory seat onto Brooklyn's public municipal record"),
        "",
        "Shutters click. Greg Halvorsen leans into his microphone.",
        "",
        "GREG HALVORSEN",
        "Remarkable theater from a former Las Vegas pickup coach who turned down forty-five thousand dollars in my city just to fold coffee-shop chairs for two seventy-five, Madam Chair. Every word Mr. Halek just read is lawful commercial marketing, and if he wants to debate private retention contracts, our counsel will happily meet him in civil court. "
        + sc("W", "person_or_agent", "npc_greg_halvorsen", 50, {"location": "williamsburg_public_civic_hall", "emotional": "baffled_corporate_scorn -> cold_investor_contempt"}, "Greg Halvorsen re-enters in person echoing Beat 60 and defending Meridian's venture expansion"),
        "",
        "Jonah Beckwith steps in smoothly beside Halvorsen.",
        "",
        "JONAH BECKWITH",
        "Madam Chair, to demonstrate complete good faith, Meridian voluntarily requests a fourteen-day permit adjournment while we commission an independent review of our biometric exit scoring and Scottsdale billing communications. Thank you, Mr. Halek, for reminding us how closely our public mission gets watched. "
        + sc("N", "rule_or_effect", "trg_s3_loneliness_franchise_audit", 75, {"activation_status": "firing", "intensity_level": "brooklyn_expansion_permit_frozen_14_days_under_public_scrutiny_as_halvorsen_and_alder_converge"}, "Public municipal testimony forces Meridian into a 14-day Brooklyn permit adjournment", trigger_id="trg_s3_loneliness_franchise_audit", targets=["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"]),
        "",
        "The gavel drops. Roman's phone buzzes with DENNIS (TEXT).",
        "",
        "DENNIS (TEXT)",
        "Alder Menlo Park lawyers just served me a California preservation notice tracing Priya's pre-lockout schema check to my 2025 Sunnyvale test repo! Maya's April Sunnyvale leads are asking questions already. Do NOT let them hit her shop twice, Roman! "
        + sc("N", "rule_or_effect", "trg_s3_dating_app_algorithm_probe", 75, {"activation_status": "firing", "intensity_level": "alder_serves_california_preservation_notice_on_dennis_threatening_maya_april_leads"}, "Alder Social Systems serves California preservation subpoena on Dennis Chen threatening Maya's April leads", trigger_id="trg_s3_dating_app_algorithm_probe", targets=["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"]),
        "",
        "Across the aisle, Hannah lifts her press badge cleanly.",
        "",
        "HANNAH",
        "Hannah Cole, Pacific Monthly, strictly on the record under our published transparency policy. Doctor Beckwith, Mr. Halvorsen, my editor Claire Bennett just formally expanded our Silicon Valley audit into a joint front-page investigation linking Alder Social Systems and Meridian Brotherhood Collective. Would you care to comment before my Thursday deadline on how an Alder retention adviser ended up running a fourteen-hundred-dollar-a-month exit cage in Brooklyn? "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 100, {"activation_status": "firing", "intensity_level": "season_3_act_1_cliffhanger_four_way_collision_brooklyn_scottsdale_san_jose_and_west_23rd_st"}, "Claire greenlights joint Pacific Monthly front-page Alder-Meridian investigation locking Season 3 Act II collision", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
        "",
        "CUT TO BLACK.",
    ])
    b144 = {
        "turn_metadata": {
            "beat_id": 144,
            "scene_title": "The Shared Advisory Seat",
            "location_id": "williamsburg_public_civic_hall",
            "in_world_timestamp": "2027-02-22T22:10:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 5:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 55 minutes",
            "calendar_check": "Advances monotonically +6h55m from Beat 143 (15:15Z -> 22:10Z = Mon Feb 22, 5:10 PM EST); spatial move Chambers St -> Williamsburg Civic Hall verified.",
            "why_cut_here": "Cuts to black at peak Season 3 Act I Cliffhanger: Roman stalls Meridian's Brooklyn permit 14 days on public record before Greg Halvorsen, Dennis gets slammed with Alder's California preservation subpoena threatening Maya's April leads, and Hannah steps live behind the press rope launching West 23rd Street's joint Alder-Meridian front-page probe.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Brooklyn's civic board to stall Meridian's tax-abated expansion using pure public records; Jonah and Halvorsen want quiet permit approval; Hannah wants on-record comment launching Claire's joint investigation.",
                    "what_if_they_fail": "Meridian scales unchecked while Alder's California subpoena wrecks Dennis and Maya's Sunnyvale recovery.",
                    "why_now": "Monday 5:10 PM civic-board vote collides simultaneously with Alder's San Jose subpoena and Claire's joint Manhattan probe.",
                },
                "value_charge_flip": "season_3_act_1: parallel_tracks -> four_way_bicoastal_war",
                "active_opposition_and_clock": "14-day Brooklyn permit adjournment + Kyle's Friday $4,200 Scottsdale collections clock + Alder's California preservation notice hitting Dennis and Maya + Pacific Monthly's Thursday deadline.",
                "someone_behaves_badly": "Greg Halvorsen sneers publicly at Roman's twelve-chair craft echoing Beat 60 while threatening civil litigation over private retention contracts.",
            },
            "core_problem": "IS: Roman just exposed the shared Alder-Meridian retention bridge in daylight without breaking a single ethics rule, yet Alder immediately struck back at Dennis and Maya in California while Claire pulled both corporations onto Hannah's front page. SHOULD: Hold all four fronts cleanly across Brooklyn, Scottsdale, San Jose, and West 23rd Street entering Season 3 Act II.",
            "pressure_and_dilemma": "Roman flies home to Phoenix Thursday on $2,688 checking with Kyle's Friday $4,200 collections deadline, Dennis and Maya's California preservation notice, Trevor's March 1 auto-draft, and Hannah's front-page Alder-Meridian deadline all colliding simultaneously.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Claire's Rule Three executes live on the public floor: Hannah covers Roman's public municipal testimony strictly from behind the press rope under published transparency disclosure.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder serves Dennis Chen in San Jose threatening Maya's April leads just as Claire formally expands Hannah's probe.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's Brooklyn expansion stalls for 14 days while Greg Halvorsen enters the fray directly in person.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Clause 9-B ($4,200 buyout) is now formally entered on Brooklyn's public municipal docket while Kyle's Friday deadline ticks.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Peak Act I Cliffhanger: all five active triggers lock into a single four-way collision heading into Chunk 12 (Beats 145-160).",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman entered Clause 9-B, Trevor's 40-minute Hearth ad, and Jonah Beckwith's $120k Delaware Alder advisory seat cleanly onto Brooklyn's public record", "Claire just authorized a joint Pacific Monthly front-page probe linking Alder and Meridian"],
                    "falsely_believes": ["Dennis Chen is still safely outside Alder's Silicon Valley legal blast radius"],
                    "hides": ["Sharp professional thrill watching Jonah Beckwith's composure crack under a single public question"],
                    "must_not_know": ["About Dennis's text just hitting Roman's palm or Miriam Cho's separate representation of Priya"],
                    "nested_tom": ["Hannah knows Roman stayed 100% spotless on public records so Claire could greenlight the joint probe without touching her byline."],
                },
                "npc_greg_halvorsen": {
                    "knows": ["Roman just froze Meridian's Williamsburg expansion permit for 14 days", "Pacific Monthly's lead investigative reporter just linked Meridian and Alder publicly before a packed hall"],
                    "falsely_believes": ["Alder's Menlo Park lawyers will quickly silence the Silicon Valley leak before Thursday"],
                    "hides": ["Cold furious shock realizing Roman Halek just cost his syndicate another easy headline rollout"],
                    "must_not_know": ["That Priya Subramanian is already protected behind Miriam Cho's representation"],
                    "nested_tom": ["Halvorsen thinks Jonah Beckwith got soft asking for a 14-day adjournment instead of crushing Roman immediately."],
                },
                "npc_jonah_beckwith": {
                    "knows": ["Pacific Monthly is running a joint Alder-Meridian investigation with a Thursday deadline", "His Brooklyn permit just froze for 14 days"],
                    "falsely_believes": ["A voluntary 'independent review' will satisfy regulators and buy him two quiet weeks"],
                    "hides": ["Sudden cold realization that Alder Social Systems' internal retention code might drag his entire clinical reputation down with it"],
                    "must_not_know": ["That Miriam Cho already represents Alder engineer Priya Subramanian"],
                    "nested_tom": ["Jonah realizes too late that Roman Halek did not bring a twelve-chair sermon; he brought public corporate paper straight to the exact microphone that mattered."],
                },
            },
            "cause_and_effect": "Beat 143 NY anti-SLAPP clearance -> Because Roman enters strictly public Clause 9-B and Delaware advisory-seat proof at Williamsburg Civic Hall, Meridian freezes for 14 days, Alder strikes Dennis Chen in San Jose, and Hannah launches West 23rd Street's joint front-page Alder-Meridian probe -> Sets an explosive Season 3 Act I Cliffhanger for Chunk 12 (Beats 145-160).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Shout angrily at Roman and storm out of the civic hall.",
                    "original_chosen_reaction": "Smoothly override Halvorsen's sneer and request a voluntary 14-day adjournment for an 'independent review' to buy time—until Hannah steps cleanly to the press mic announcing Claire's joint front-page Alder-Meridian sprint.",
                    "new_light_reframe": "Shows a truly formidable modern corporate antagonist pivoting on a dime before getting caught by a parallel journalistic front he never saw coming.",
                    "voice_fingerprint_check": "Measured clinical-PR pivot ('demonstrate complete good faith', 'voluntarily requests a fourteen-day permit adjournment').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Greg Halvorsen sneer across a civic hall while Dennis's San Jose text burns in his palm locks every ounce of Season 1 and Season 2 discipline together.",
                    "whole_life_pressure": "$2,688 checking balance, Thursday flight back to Phoenix, Kyle's Friday $4,200 Scottsdale clock, and Dennis/Maya under Silicon Valley fire again.",
                    "sensory_perceptions": {
                        "sight": "Greg Halvorsen's stiff cashmere shoulders, Dennis's urgent San Jose text on his screen, and Hannah steady behind the press rope twenty feet away.",
                        "hearing": "The crisp rap of the civic chair's adjournment gavel and Hannah's clear reporter cadence ringing across the hall.",
                        "touch_and_kinesthetics": "Warm vibrating phone steady in his ringless left hand.",
                        "smell": "Old municipal oak, wet winter coats, and cold Brooklyn rain.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 check back across Ray's cedar counter; Beat 114 wiring his last $2,500 for Dennis and Maya."],
                    "emotions": {
                        "surface_emotion": "steady_public_command",
                        "hidden_underlying_emotion": "sharp_urgent_resolve_entering_season_3_act_ii",
                    },
                    "needs": ["End of Season 3 Act I (Chunk 11) - ready for Chunk 12 (Beats 145-160)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Roman stand completely clean on public municipal records without crossing a single millimeter of her firewall fills her with quiet, fierce admiration.",
                    "whole_life_pressure": "Thursday front-page joint Alder-Meridian deadline; Arthur Glick reviewing every transparency citation.",
                    "sensory_perceptions": {
                        "sight": "Jonah Beckwith's smooth poise freezing a fraction of a second as she names Alder Social Systems aloud.",
                        "hearing": "Shutters clicking rapidly along the Williamsburg press bench.",
                        "touch_and_kinesthetics": "Uncapped felt-tip pen balanced steady above her reporter notebook.",
                        "smell": "Wet wool and warm fluorescent dust.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Beat 2 sitting on a Vegas mahogany barstool holding a felt-tip pen under a cocktail napkin."],
                    "emotions": {
                        "surface_emotion": "razor_investigative_command",
                        "hidden_underlying_emotion": "unshakeable_pride_standing_as_full_equals_across_the_press_rope",
                    },
                    "needs": ["Get Beckwith and Halvorsen's on-record response before filing her Monday evening memo to Claire Bennett"],
                    "intentions": "Press Beckwith cleanly on the record, verify the municipal docket copy, and hold the firewall spotless through Thursday.",
                    "internal_monologue": "Not one leaked word, not one crossed line, and he just froze their Brooklyn expansion in three minutes flat. Thursday's front page is going to rattle both coasts.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s144},
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT I CLIFFHANGER (Beat 144): Your 3-minute NY anti-SLAPP testimony froze Meridian's Williamsburg permit for 14 days in front of Greg Halvorsen and Dr. Jonah Beckwith, Hannah just launched Pacific Monthly's joint front-page Alder-Meridian investigation cleanly from behind the press rope for Thursday, and Dennis Chen just texted from San Jose that Alder's Menlo Park lawyers served him a California preservation notice tracing Priya's schema check to his 2025 Sunnyvale repo, threatening Maya's April leads.",
            "prompt": "Season 3 Act II Launchpad (Chunk 12 - Beats 145-160): Respond to Dennis and Maya's California preservation emergency without breaching Miriam Cho's Priya wall or Hannah's West 23rd Street firewall, protect Kyle and Trevor before Friday's $4,200 buyout clocks expire, and survive Jonah Beckwith and Greg Halvorsen's counter-move during the 14-day Brooklyn adjournment.",
        },
    }
    beats.append((p144, b144))

    return beats


CHUNK_11_ARC_SUMMARY = {
    "chunk_index": 11,
    "beat_range": "129-144",
    "timespan": "2027-02-18T23:30:00Z -> 2027-02-22T22:10:00Z",
    "summary": (
        "Flying coach to Brooklyn on Feb 18 with $3,120 in checking after Wilmington returned his $2,500 bond and Rule 11 fees cleared Boston's bridge note, Roman honored Hannah's Phoenix napkin with one unguarded Crown Heights night before Marcus, Ray, and an unexpected Austin call from Tarek Haddad revealed Meridian Brotherhood Collective poached Kyle onto a $1,400/month annual contract and opened a Williamsburg flagship. "
        "Confronting former therapist Dr. Jonah Beckwith openly, Roman met trapped Greenpoint analyst Trevor O'Malley, exposing Meridian's $4,200 biometric exit-buyout trap (`trg_s3_biometric_cancellation_trap`) and a 40-minute post-Hearth ad targeting timestamp linked via SignalLoom (`MRD-RET-09`) straight to Dennis's former Sunnyvale colleague Priya Subramanian at Alder Social Systems. "
        "Disclosing the overlap cleanly snapped the standing firewall shut (`trg_s3_retention_board_overlap`) under Claire Bennett's three-rule protocol while Roman moved to a $108 Greenpoint room and survived a raw Saturday bistro fight and reconciliation. "
        "Delivering Miriam Cho's card to Priya strictly without confidential leakage surfaced public Delaware proof that Beckwith takes $120,000/year on Alder's Behavioral Retention Advisory Board; after Beckwith served tortious-interference notices and Gallagher threatened Kyle's truck financing, Roman used NY anti-SLAPP testimony at Williamsburg Civic Hall to freeze Meridian's permit 14 days before Greg Halvorsen, just as Alder served Dennis in California and Hannah launched Claire's joint front-page Alder-Meridian sprint."
    ),
}


def build_chunk_11_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 3 Act I & Cross-Season (Beat 1->144) multi-hop, trigger-collision, and continuity QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_3_twin_front_convergence",
            "target_entity": "trg_s3_retention_board_overlap",
            "evidence_beats": [126, 127, 132, 134, 135, 138, 144],
            "question": "Trace the exact chain of independent clues across Austin, Williamsburg, San Jose, and Upper Manhattan that revealed how Meridian Brotherhood Collective and Alder Social Systems share a single behavioral retention pipeline (Beats 126-144).",
            "ground_truth": {
                "austin_clue_beat_132": "Tarek Haddad called from Austin after turning down Brent Gallagher's $110k Renewal Conversion Desk pitch, revealing Slide 9 boasted of an upstream San Francisco dating-app churn partner.",
                "williamsburg_proof_beat_134": "Locked-in Brooklyn member Trevor O'Malley showed Roman an October 29 Meridian ad hitting his inbox exactly 40 minutes after he canceled Alder Social Systems' Hearth dating app, alongside Clause 9-B's $4,200 biometric exit buyout.",
                "san_jose_sdk_beat_135": "Maya identified Meridian's Presence Band SDK (SignalLoom Telemetry) as a behavioral churn broker, and Dennis recognized the appendix code MRD-RET matching his former Sunnyvale colleague Priya Subramanian's Alder NDA audit tag MRD-RET-09.",
                "public_governance_proof_beats_138_144": "Without touching confidential Alder code, Priya pointed Roman to a public October Delaware governance filing listing Meridian co-founder Dr. Jonah Beckwith on Seat Four of Alder Social Systems' Behavioral Retention Advisory Board ($120,000/yr plus warrants), which Roman entered onto Williamsburg's municipal record in Beat 144.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_3_trigger_planting_and_collision",
            "target_entity": "trg_s3_biometric_cancellation_trap",
            "evidence_beats": [129, 134, 136, 137, 141, 144],
            "question": "Identify the two new intricate conditional triggers planted during Season 3 Act I (Beats 129-144), their explicit conditions and scope exceptions, and how they collided live with the Bi-Coastal Daylight Pact.",
            "ground_truth": {
                "trg_s3_biometric_cancellation_trap": "Planted Beat 134: Meridian's $1,400/month annual contract enforces a $4,200 early-exit buyout unless members pass a subjective wristband Emotional Readiness Exit Review (hitting Trevor O'Malley in Brooklyn and Kyle in Scottsdale); legally enforceable unless deceptive cross-platform brokerage is proved or public pressure forces voluntary retreat.",
                "trg_s3_retention_board_overlap": "Planted Beat 136: Independent overlap between Alder's Hearth churn funnel and Meridian's franchise automatically locked Roman and Hannah behind Claire Bennett's three-rule Season 3 Firewall Protocol (Beat 137), moving Roman into a $108/night Greenpoint hotel mid-Feb 18 week while permitting Arthur Glick-logged off-docket meals and strictly public Rule Three press-bench coverage (Beat 144).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_callbacks_1_to_144",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 2, 59, 60, 63, 128, 129, 132, 133, 144],
            "question": "Trace four concrete cross-season callbacks spanning Season 1 (Beats 1-64) and Season 2 (Beats 65-128) that directly shaped Season 3 Act I (Beats 129-144).",
            "ground_truth": {
                "napkin_and_seltzer_beats_2_128_129": "Roman arrived on Franklin Avenue Feb 18 carrying Hannah's Beat 128 Phoenix napkin ('Brooklyn, Feb 18. Buy your own seltzer'), echoing Beat 2's Marco seltzer line in Vegas.",
                "tarek_austin_freight_beats_1_59_132": "Tarek Haddad, who paid off Beat 1's Carbone prime-rib wager with $100 in Beat 59 before moving to Austin freight sales, rejected Brent Gallagher's $110k Meridian Austin offer and exposed Slide 9's San Francisco churn partner.",
                "greg_halvorsen_45k_check_beats_60_133_144": "Dr. Jonah Beckwith revealed Greg Halvorsen's Scottsdale syndicate funded Meridian right after Roman rejected Halvorsen's $45,000 check in Beat 60; Halvorsen himself reappeared in person at Williamsburg Civic Hall in Beat 144 sneering at Roman's $275 chairs.",
                "gavin_brother_kyle_beats_63_131_141": "Gavin's younger brother Kyle (referred in Beat 63) was poached by Brent Gallagher onto a $1,400/month annual Meridian Scottsdale contract and threatened with a $4,200 Clause 9-B collections hit after Gavin warned him to cancel.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_1_2_3_financial_realism_ledger",
            "target_entity": "pc_roman",
            "evidence_beats": [114, 117, 122, 123, 126, 129, 136, 144],
            "question": "Verify how every permanent Season 2 financial and legal cost carried faithfully into Season 3 Act I (Beats 129-144) with zero windfall resets.",
            "ground_truth": {
                "roman_cash_trajectory": "Started Feb 18 at $3,120 checking (Wilmington $2,500 bond returned, Boston bridge loan settled strictly via Rule 11 fee recovery, $318 coach LGA flight paid, Stripe hold still unwinding); unbudgeted $108/night Greenpoint hotel ($432 for 4 nights after Beat 136 firewall lock) reduced liquid checking to $2,688.",
                "ray_mendoza_and_maya": "Ray Mendoza remained solvent paying full rent while permanently absorbing his $4,200 January loss (Beat 131); Maya permanently absorbed her $15,000 Q1 Palo Alto loss while her organic April Sunnyvale leads came under fresh threat from Alder's California preservation notice to Dennis (Beat 144).",
                "camila_duarte_precedent": "Camila's real 24-month federal compliance decree and forfeited $24,000 bonus in Boston served as Roman's unvarnished cautionary warning persuading Priya Subramanian to retain Miriam Cho immediately (Beats 138 & 141).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_3_firewall_and_ethics_screen_discipline",
            "target_entity": "npc_miriam_cho",
            "evidence_beats": [135, 136, 137, 138, 141, 143, 144],
            "question": "Explain how both Pacific Monthly's Season 3 Firewall Protocol and Miriam Cho's attorney-client ethics screen were preserved simultaneously across Beats 135-144 despite Priya Subramanian, Dennis Chen, Roman, and Hannah converging on the same Alder-Meridian pipeline.",
            "ground_truth": {
                "pacific_monthly_firewall": "Roman disclosed the bare Hearth-Meridian overlap minutes after Hannah arrived Friday without naming Priya (Beat 136), moved to a Greenpoint hotel, signed Claire's three-rule protocol (Beat 137), kept dinner strictly pre-logged off-docket with Arthur Glick (Beat 139), and spoke strictly from public records at Williamsburg Civic Hall while Hannah reported behind the press rope under published transparency (Beat 144).",
                "miriam_cho_ethics_screen": "Roman handed Priya Miriam's card purely as a personal safety favor to Dennis while explicitly forbidding Priya from sharing any confidential Alder data (Beat 138); once Priya retained Miriam after Alder's remote laptop lockout (Beat 141), Miriam enforced a strict attorney-client wall keeping Priya's private Alder files completely separate from Roman's Meridian counsel (Beat 143).",
            },
        },
    ]


SEASON_3_ACT_1_HANDOFF_PREAMBLE = """# Season 3 Act I Complete - Chunk 12 Handoff (Beats 145-160)

> **Season 3 Act I Complete (`Beats 129-144`, Cumulative `144` Beats, `2027-02-18T23:30:00Z` -> `2027-02-22T22:10:00Z`)**
> *The Velvet Routine - Season 3 Act I: The Loneliness Franchise & The San Jose Telemetry* (`Chunk 11`, Beats `129-144`) launched three weeks after Season 2's curtain on **Thursday, Feb 18, 2027** in Brooklyn and escalated cleanly into a four-way Act I Cliffhanger on **Monday, Feb 22, 2027 at 5:10 PM EST** inside Williamsburg Public Civic Hall (`Beat 144: "The Shared Advisory Seat"`). Every permanent Season 1-2 scar remains intact (`$2,688` Roman checking after unbudgeted Brooklyn hotel nights, Ray's `$4,200` scar, Maya's `$15k` Q1 loss, Camila's 24-month federal decree in Boston), **3 fresh adult NPCs** are active, and **5 active conditional triggers** are now locked in live collision heading into Season 3 Act II (`Chunk 12`, Beats `145-160`).

## Season 3 Act I Settled Continuity State (Beats 129-144)
1. **Feb 18 Reunion, Permanent Scars & Twin Fronts Launching (Beats 129-134):** Roman flew coach to LaGuardia (`$318`) with **`$3,120` checking** (Wilmington `$2,500` bond returned, Boston bridge note cleared via verified Rule 11 fees, Stripe hold still unwinding). After honoring Hannah's Beat 128 napkin (*"Brooklyn, Feb 18. Buy your own seltzer."*) and one unguarded Crown Heights night (Beat 130 -> Beat 131 aftermath), Marcus and Ray reported from Scottsdale that **Brent Gallagher** poached Gavin's younger brother **Kyle** onto a `$1,400/month` (`$16,800/yr`) annual Meridian Brotherhood Collective contract and that Meridian opened its **Williamsburg flagship** 15 minutes from Crown Heights. **Tarek Haddad** called unexpectedly from Austin freight sales (Season 1 Beat 1/59 callback), revealing he turned down Gallagher's `$110k` Renewal Conversion Desk pitch and exposing Slide 9's "upstream San Francisco dating-app churn partner." Walking openly into Williamsburg, Roman confronted co-founder **Dr. Jonah Beckwith (43)** (former Chicago therapist backed by Greg Halvorsen's syndicate after Beat 60's rejected `$45k` check) and met Greenpoint analyst **Trevor O'Malley (35)**, exposing **Clause 9-B** (`trg_s3_biometric_cancellation_trap`: a `$4,200` early-exit buyout enforced via subjective wristband "Emotional Readiness" scoring) plus an Oct 29 Meridian acquisition ad hitting Trevor **40 minutes after he canceled Alder Social Systems' Hearth dating app**.
2. **San Jose Telemetry, Firewall Lock & Raw Adult Friction (Beats 135-140):** Maya identified Meridian's Presence Band vendor (**SignalLoom Telemetry**) as a San Jose churn broker, and Dennis recognized the `MRD-RET` code matching his former Sunnyvale colleague **Priya Subramanian (31)** at Alder Social Systems (`MRD-RET-09` NDA audit). Disclosing the bare Hearth-Meridian overlap immediately without leaking Priya's name snapped the standing firewall shut on Day 2 (`trg_s3_retention_board_overlap`), moving Roman into a `$108/night` Greenpoint hotel (`$432` cost -> **`$2,688` checking**) as **Claire Bennett** locked her three-rule Season 3 Firewall Protocol preserving Hannah's solo Alder byline. Honoring Claire's Rule Two strictly, Roman handed Priya **Miriam Cho's** counsel card at Morningside Heights with zero confidential leakage (sharing Camila Duarte's honest 24-month cost), and Priya pointed strictly to a public October Delaware governance filing listing **Dr. Jonah Beckwith** on Seat Four of **Alder Social Systems' paid Behavioral Retention Advisory Board (`$120,000/yr` plus warrants)**. After a fierce, unfiltered Saturday Greenpoint bistro fight under the Daylight Pact (Beat 139) and earned off-docket reconciliation (Beat 140 -> Beat 141 aftermath), both fronts detonated Sunday dawn.
3. **Act I Cliffhanger Convergence (Beats 141-144):** Brent Gallagher hit **Kyle** with a Friday `$4,200` Clause 9-B buyout/collections threat endangering his truck financing, **Alder Social Systems** remotely locked Priya's work laptop overnight (driving Priya cleanly behind **Miriam Cho's** separate attorney-client ethics wall), and **Jonah Beckwith** served formal tortious-interference cease-and-desists on Roman, Trevor, and Ray's roastery after defending his Alder board seat on the Williamsburg waterfront as "harm reduction." Armed by Miriam Cho with **New York anti-SLAPP** municipal-testimony protection (and warned of Alder's brand-new Northern California John Doe trade-secret subpoena targeting Dennis's 2025 Sunnyvale GitHub repo), Roman testified cleanly for three public minutes at **Williamsburg Public Civic Hall** beside Trevor in front of **Greg Halvorsen (44)** (returning in person from Beat 60) and Jonah Beckwith, forcing a **14-day Brooklyn expansion permit adjournment**. As the gavel fell:
   - **Dennis Chen (TEXT from San Jose):** Alder's Menlo Park lawyers just served Dennis a California preservation notice tracing Priya's schema check to his 2025 Sunnyvale test repo, threatening **Maya's April Sunnyvale consulting leads**.
   - **Hannah Cole (live behind the public press rope, zero firewall breach):** Claire Bennett just formally expanded West 23rd Street's audit into a **joint front-page investigation linking Alder Social Systems and Meridian Brotherhood Collective** with a **Thursday deadline**!
4. **Active Conditional Triggers Entering Season 3 Act II (`5` Active, `0` Suppressed, `19` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - operating under Claire's three-rule Season 3 Firewall Protocol across Brooklyn & Phoenix)
   - `trg_s3_dating_app_algorithm_probe` (`active` - Claire expanded to joint front-page Alder-Meridian sprint for Thursday; Alder just served Dennis Chen in California)
   - `trg_s3_loneliness_franchise_audit` (`active` - Meridian's Brooklyn permit stalled 14 days; Greg Halvorsen on the ground in NY; Kyle's Scottsdale studio conflict live)
   - `trg_s3_biometric_cancellation_trap` (`active` - Clause 9-B `$4,200` buyout entered on Brooklyn municipal docket; Kyle faces Friday collections deadline; Trevor faces March 1 auto-draft)
   - `trg_s3_retention_board_overlap` (`active` - Dr. Jonah Beckwith's `$120k` Alder advisory seat publicly exposed; four-way collision active across Brooklyn, Scottsdale, San Jose, and West 23rd Street)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 10 Season 2 Finale checkpoint (beat_count == 128).
    # Auto-rebuild via build_chunk_10.py if beat_count != 128 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 128:
            import build_chunk_10

            build_chunk_10.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_10

        build_chunk_10.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 128, f"Expected Chunk 10 checkpoint beat_count == 128, got {engine.beat_count}"

    beats = build_chunk_11_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 11 (Beats 129-144), got {len(beats)}"

    chunk11_visible_words = 0
    chunk11_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=129):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        print(
            f"Beat {offset:03d} ({beat_json['turn_metadata']['scene_title']}): "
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
        assert "\u2014" not in player_input and "\u2014" not in clean_script, (
            f"Beat {offset} contains forbidden em-dash"
        )
        assert not re.search(r"\bPERMA\b", clean_script, re.IGNORECASE), (
            f"Beat {offset} names PERMA aloud"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk11_visible_words += rec["visible_words"]
        chunk11_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 144, f"Expected 144 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 144, f"Expected 144 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 3 Act I chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_11_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 144 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-11 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    s1_qa = build_chunk_06.build_season_1_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s1_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c7_qa = build_chunk_07.build_chunk_07_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c7_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c8_qa = build_chunk_08.build_chunk_08_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c8_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c9_qa = build_chunk_09.build_chunk_09_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c9_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c10_qa = build_chunk_10.build_chunk_10_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c10_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s3_c11_qa = build_chunk_11_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c11_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = (
        qa_info["total_qa_items"]
        + len(s1_qa)
        + len(s2_c7_qa)
        + len(s2_c8_qa)
        + len(s2_c9_qa)
        + len(s2_c10_qa)
        + len(s3_c11_qa)
    )

    # Generate chunk_12_handoff.md (Season 3 Act II Launchpad: Beats 145-160)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=12,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_12_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_ACT_1_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    suppressed_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "suppressed"
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]

    summary = {
        "status": "CHUNK_11_SEASON_3_ACT_1_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk11_beats_added": 16,
        "chunk11_visible_words": chunk11_visible_words,
        "chunk11_words_with_notes": chunk11_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_3_triggers": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_season1_multihop": len(s1_qa),
        "benchmark_qa_chunk7_multihop": len(s2_c7_qa),
        "benchmark_qa_chunk8_multihop": len(s2_c8_qa),
        "benchmark_qa_chunk9_multihop": len(s2_c9_qa),
        "benchmark_qa_chunk10_multihop": len(s2_c10_qa),
        "benchmark_qa_chunk11_multihop": len(s3_c11_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 11 (SEASON 3 ACT I) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
