#!/usr/bin/env python3
"""Build & Validate Chunk 19 - Season 5 (FINAL SEASON!) Act I: 'The Free Mirror & The October Keys' (Beats 257-272) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 18 Season 4 Finale checkpoint (beat_count == 256)
- Auto-rebuilds via build_chunk_18.py if beat_count != 256 for 100% deterministic reproducibility
- Advances 16 sequential Season 5 Act I beats (Beats 257-272, Mon May 17 - Thu Jul 1, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-4 scar and exact solvent checking ledger ($3,220 closing Beat 256 ->
  $3,178 after -$42 Sky Harbor transit & Harborline public-record prints in Beat 257 ->
  $4,088 after +$910 earned late-May 12-chair workshop net in Beat 260 ->
  $2,988 after -$1,100 Ray Mendoza June 1 rent paid on time in Beat 261 ->
  $3,730 after +$890 earned early-June net & -$148 Arizona co-op exploration filing in Beat 264 ->
  $3,644 after -$86 ordinary Phoenix groceries/diner during Hannah's June 12 visit in Beat 266 ->
  $4,544 after +$900 earned mid-June 12-chair workshop net in Beat 269 ->
  $4,410 after -$134 certified EU DSA public-record translation/copy fees in Beat 270 ->
  $3,310 after -$1,100 Ray Mendoza July 1 rent paid on time in Beat 271)
- Keeps all 3 Season 5 overarching triggers live (`trg_s2_bicoastal_firewall_pact`,
  `trg_s5_adaptive_ai_wellness_loophole`, `trg_s5_european_enforcement_and_legacy_reckoning`)
  and plants 2 tightly plotted Season 5 Act I conditional triggers:
  1. `trg_s5_scottsdale_coop_escrow_clock` (Beat 264: August 15 $26,400 Scottsdale co-op escrow deadline vs. plain McDowell Road relocation)
  2. `trg_s5_brussels_dsa_article_34_audit` (Beat 272: EU Commission Case DSA-27-0914 systemic-risk enforcement test & Hannah's July 1 Brussels fellowship acceptance)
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


def _build_beats_257_260() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 257: The Twelve-Year Keys
    # (Mon May 17, 2027, 2:15 PM MST / 5:15 PM EDT / 21:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p257 = (
        "Twenty-one hours and twenty-five minutes after Beat 256's walnut bar closing in Crown Heights, at Monday, May 17, 2027 at 2:15 PM MST (5:15 PM EDT, 21:15 UTC), I step straight off my economy flight from LaGuardia into Ray Mendoza's sun-warmed Scottsdale roastery with my canvas duffel still slung over one shoulder and Hannah's permanent Crown Heights spare key sitting quiet beside my truck key. "
        "Stopping by the corner print shop on the drive from Sky Harbor plus airport rail fares cost forty-two dollars flat, bringing my liquid checking honestly from three thousand two hundred twenty down to three thousand one hundred seventy-eight dollars. "
        "I set two thick printed packets squarely on Ray's cedar counter opposite Ray Mendoza and Marcus: Harborline AI's public model-attribution appendix quoting my unbranded twelve-page Creative Commons syllabus word for word, and Ray's folded twelve-year commercial lease summary. "
        "Skipping every polite detour because Marcus already looks wound tight over coffee, I lay both realities straight between us: "
        "\"Forty-two bucks in airport transit and print-shop copies brings my checking honestly to three thousand one hundred seventy-eight dollars, Marcus, so start from real numbers. "
        "First, Ray: twelve years hauling green-bean sacks and eating forty-two hundred bucks in January keeping padlocks off this brick earned you Flagstaff with your wife while your knees still work, so I am not standing here guilting you into staying past October first. "
        "Give Marcus and me the unvarnished lease math your landlord's broker is bringing next week, and tell me straight what it actually takes to keep twelve honest chairs under a roof after you retire. "
        "Then look at page twelve of that Zurich startup's public attribution PDF right beside your mug, because Harborline AI just turned our free library guide into a forty-thousand-user European bot.\""
    )
    s257 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "Afternoon glare hits cedar and twelve stacked steel chairs. RAY MENDOZA, 62, wipes roasted chaff beside MARCUS as Roman sets Harborline AI's printed appendix next to his $3,178 ledger. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "knowledge_gained": "checking_3178_after_42_airport_transit_and_harborline_prints"}, "Roman returns to Scottsdale on $3,178 checking with Harborline AI's public attribution pages"),
        "",
        "ROMAN",
        "Forty-two bucks in airport transit and print-shop copies brings my checking honestly to three thousand one hundred seventy-eight dollars, Marcus, so start from real numbers. First, Ray: twelve years hauling green-bean sacks and eating forty-two hundred bucks in January keeping padlocks off this brick earned you Flagstaff with your wife while your knees still work, so I am not standing here guilting you into staying past October first. Give Marcus and me the unvarnished lease math your landlord's broker is bringing next week, and tell me straight what it actually takes to keep twelve honest chairs under a roof after you retire. Then look at page twelve of that Zurich startup's public attribution PDF right beside your mug, because Harborline AI just turned our free library guide into a forty-thousand-user European bot.",
        "",
        "Ray slides his grandfathered lease folder two inches toward Marcus, face weathered and calm.",
        "",
        "RAY MENDOZA",
        "Appreciate you skipping the sentimental toast, kid. Here is the plain commercial truth: my twelve-year lease locks rent at twenty-six hundred a month until October first, and your eleven hundred covers nearly half while my wholesale accounts carry the rest. When Scottsdale Camino Properties buys out my roasting equipment, their broker Alicia Ortiz told me flatly that market rent resets to north of four grand a month plus six months security escrow. "
        + sc("W", "person_or_agent", "npc_ray_mendoza", 25, {"emotional": "weathered_candor -> steady_retirement_resolve", "knowledge_gained": "alicia_ortiz_visiting_may_24_with_market_rent_reset_over_4000"}, "Ray discloses October 1 lease reset and Alicia Ortiz's May 24 walkthrough"),
        "",
        "Marcus slaps his palm down beside Harborline's printout, snapping sharp before Ray finishes pouring.",
        "",
        "MARCUS",
        "Four grand a month plus escrow?! Stop staring at Zurich for ten seconds and listen to your own CPA, Roman! Twelve folding chairs at two seventy-five cannot pay Scottsdale Boulevard retail rent once Ray walks out that door, and we are NOT turning this room into a corporate franchise just to keep a fancy brick address! If you start getting romantic about owning Ray's storefront while chasing European AI startups on three thousand bucks in checking, we lose BOTH before autumn! "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "sharp_cpa_realism -> blunt_fiscal_exasperation"}, "Marcus confronts Roman directly over Scottsdale rent math versus Harborline distraction"),
        "",
        "RAY MENDOZA",
        "Easy, Marcus, let him read his own email before you bury the lease. Alicia Ortiz walks this floor next Monday at noon with hard numbers, and my daytime roaster Luis Herrera asked whether any local buyers want the drum. Meanwhile your phone just buzzed from Zurich, Roman: Harborline's co-founder Doctor Lukas Bergmann emailed your public workshop inbox asking for thirty minutes on video Thursday morning, zero lawyers required. "
        + sc("N", "rule_or_effect", "trg_s5_european_enforcement_and_legacy_reckoning", 25, {"activation_status": "firing", "intensity_level": "october_1_lease_reset_over_4000_set_for_may_24_broker_walkthrough"}, "Ray's October 1 lease math collides directly with Harborline AI's outreach", trigger_id="trg_s5_european_enforcement_and_legacy_reckoning", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"]),
        "",
        "MARCUS",
        "Wait, the Zurich CEO actually emailed you directly under his own name? Either that guy has brass nerves or he genuinely thinks he did you a favor scraping twelve free pages.",
    ])
    b257 = {
        "turn_metadata": {
            "beat_id": 257,
            "scene_title": "The Twelve-Year Keys",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-17T21:15:00Z",
            "in_world_day_label": "Monday, May 17, 2027 - 2:15 PM MST / 5:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 25 minutes",
            "calendar_check": "Advances monotonically +21h25m from Beat 256 (2027-05-16T23:50Z -> 2027-05-17T21:15Z = Mon May 17, 2:15 PM MST).",
            "why_cut_here": "Cuts right as Marcus pushes back hard on Scottsdale market rent math and Ray reveals Harborline AI co-founder Dr. Lukas Bergmann emailed Roman directly under his own name.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants honest October 1 lease math from Ray and strategic clarity from Marcus; Marcus wants Roman to face Scottsdale cashflow reality instead of chasing Zurich on $3,178.",
                    "what_if_they_fail": "Twelve chairs fold permanently on October 1 or bleed solvent savings chasing an unaffordable lease.",
                    "why_now": "Ray's Monday coffee talk sets up Alicia Ortiz's May 24 walkthrough and Bergmann's Thursday outreach.",
                },
                "value_charge_flip": "post_season_4_calm: solvent_peace -> twin_autumn_crunch",
                "active_opposition_and_clock": "October 1 lease reset (> $4,000/mo + 6 months escrow) + May 24 Alicia Ortiz walkthrough + Harborline AI 40,000-user European beta.",
                "someone_behaves_badly": "Marcus slaps the counter and snaps sharply at Roman for risking sentimental brick-and-mortar attachment while chasing European AI startups on $3,178.",
            },
            "core_problem": "IS: Twelve chairs at $275 thrive under Ray's grandfathered $1,100 sub-rent, but market reset exceeds $4,000/mo while Harborline AI scales Roman's free guide across 40,000 Europeans. SHOULD: Honest local craft must survive real commercial economics without turning into either a franchise or a ghost.",
            "pressure_and_dilemma": "Preserve Ray's camera-free Scottsdale room somehow without venture money, or accept that real estate math forces relocation or closure while Harborline steals the syllabus's spirit.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman holds Hannah's permanent Crown Heights spare key; editorial wall stays dormant while Harborline stays off West 23rd's docket."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Harborline AI co-founder Dr. Lukas Bergmann contacts Roman's public inbox directly under his own name."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ray discloses market rent jumping over $4,000/mo + escrow ahead of Alicia Ortiz's May 24 walkthrough."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $3,178 after $42 transit/prints", "Ray's lease resets above $4,000/mo plus escrow on October 1", "Dr. Lukas Bergmann emailed directly for a Thursday video meeting"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet unease about whether a co-op can mathematically survive Scottsdale commercial rent"],
                    "must_not_know": ["Harborline's exact 2:00 AM sentiment-triggered affiliate endpoint architecture"],
                    "nested_tom": ["Roman hears Marcus's anger is protective CPA loyalty rather than quitting."],
                },
                "npc_marcus": {
                    "knows": ["Roman has $3,178 in checking", "Ray's lease resets past $4,000/mo October 1", "Harborline AI scraped Roman's Creative Commons guide"],
                    "falsely_believes": ["Roman might be tempted to overpay for Scottsdale brick out of loyalty to Ray"],
                    "hides": ["Genuine sadness at losing Ray's roastery after twelve honest months"],
                    "must_not_know": ["What Hannah and Roman arranged on May 15 regarding autumn Brussels travel"],
                    "nested_tom": ["Marcus thinks somebody has to be the blunt accountant before Roman signs a doomed lease."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Alicia Ortiz arrives Monday May 24 with exact buyout and market-reset terms", "Daytime assistant roaster Luis Herrera is asking about the roasting equipment", "His $4,200 Jan scar stays clean on his books"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep pride watching Roman return home steady and unbought"],
                    "must_not_know": ["Details of Harborline AI's Brussels regulatory exposure"],
                    "nested_tom": ["Ray knows Marcus snaps loudest when he cares most about keeping twelve chairs solvent."],
                },
            },
            "cause_and_effect": "Beat 255 planted Ray's October 1 buyout and Harborline's Creative Commons scrape -> Because Roman flies home to face Ray's lease math head-on -> Marcus forces fiscal realism onto cedar just as Harborline CEO Dr. Lukas Bergmann emails Roman openly for Thursday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Enthusiastically promises they will magically fundraise to buy Ray's building.",
                    "original_chosen_reaction": "Slaps cedar wood and confronts Roman bluntly as a CPA: $275 x 12 chairs cannot mathematically pay $4,000+ retail rent.",
                    "new_light_reframe": "Grounds Season 5's legacy conflict in real commercial arithmetic rather than wishful thinking.",
                    "voice_fingerprint_check": "Pure Marcus Holloway ('listen to your own CPA', 'fancy brick address', 'three thousand bucks in checking').",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Gets tearful about retiring and offers to stay another year for Roman.",
                    "original_chosen_reaction": "Stays unsentimental, names his exact $2,600 grandfathered rent vs. $4,000+ market reset, and calmly notes Luis Herrera's interest in the drum.",
                    "new_light_reframe": "Honors Ray's dignity and introduces a grounded local transition path.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('skipping the sentimental toast', 'my knees still work', 'wholesale accounts').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Carries quiet Crown Heights ease alongside sharp instinct to check the math before making promises.",
                    "whole_life_pressure": "Checking at $3,178; June 1 $1,100 rent due in 15 days; June 12 Phoenix visit with Hannah inked.",
                    "sensory_perceptions": {"sight": "Twelve neatly stacked steel chairs against warm brick beside Ray's coffee sacks.", "hearing": "Marcus's palm slapping cedar wood.", "touch_and_kinesthetics": "Warm brass Crown Heights key against his palm inside his pocket.", "smell": "Fresh roasted Guatemalan beans.", "taste": "Dark roast coffee."},
                    "triggered_memories": ["Beat 63 reviewing the very first solvent December ledger on this exact cedar counter."],
                    "emotions": {"surface_emotion": "steady_grounded_candor", "hidden_underlying_emotion": "sharp_curiosity_about_zurich_ceos_direct_email"},
                    "needs": ["Prepare for Bergmann's Thursday call with Miriam on line and wait for Alicia Ortiz's exact May 24 lease sheet"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet relief that his knees and books both reach Flagstaff intact.",
                    "whole_life_pressure": "Coordinating May wholesale deliveries and October 1 equipment valuation with Luis Herrera and Alicia Ortiz.",
                    "sensory_perceptions": {"sight": "Harborline's thick printed PDF sitting beside his stained lease folder.", "hearing": "Roaster cooling tray ticking softly.", "touch_and_kinesthetics": "Stiff right knee leaning slightly against the espresso bar.", "smell": "Roasted chaff and cedar.", "taste": "Black drip coffee."},
                    "triggered_memories": ["Beat 117 staring at Sonoran Palm's brass padlock on his back storage door."],
                    "emotions": {"surface_emotion": "steady_retirement_resolve", "hidden_underlying_emotion": "quiet_affection_for_twelve_chairs"},
                    "needs": ["Give Roman and Marcus clean notice and honest numbers without guilt"],
                    "intentions": "Set up Monday's walkthrough with Alicia Ortiz cleanly.",
                    "internal_monologue": "Twelve good years on this slab, zero cameras inside my glass. Let the CPA keep Roman's feet on the floor while I pack for Flagstaff.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective fiscal reflex triggered by watching Roman juggle two continents on $3,178.",
                    "whole_life_pressure": "Spring CPA client reconciliations plus covering Scottsdale sessions solo during Roman's future Brooklyn weeks.",
                    "sensory_perceptions": {"sight": "Roman's $3,178 spiral checking page beside Harborline's glossy attribution printout.", "hearing": "Espresso steam venting.", "touch_and_kinesthetics": "Warm cedar under his flat palm.", "smell": "Dark coffee.", "taste": "Bitter espresso."},
                    "triggered_memories": ["Beat 60 wanting for ten seconds to sign Greg Halvorsen's $45,000 check."],
                    "emotions": {"surface_emotion": "blunt_fiscal_exasperation", "hidden_underlying_emotion": "real_fear_of_losing_the_room_they_built"},
                    "needs": ["Keep Roman focused on real Scottsdale numbers before autumn arrives"],
                    "intentions": "Demand exact market figures from Alicia Ortiz next Monday.",
                    "internal_monologue": "Four grand a month eats twelve chairs alive in ninety days. Somebody in this shop has to protect the balance sheet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Post-May-15 calm tempered by Q2 30% travel-cut desk workload.",
                    "whole_life_pressure": "Filing Q2 post-rule compliance follow-ups in Manhattan while weighing Claire's July 1 Brussels fellowship.",
                    "sensory_perceptions": {"sight": "Empty coffee mug beside her laptop on West 23rd Street.", "hearing": "Midtown traffic six floors down.", "touch_and_kinesthetics": "Capped felt-tip pen tapping her notebook.", "smell": "Newsroom paper and rain.", "taste": "Lemon seltzer."},
                    "triggered_memories": ["Beat 256 clinking glasses on Franklin Avenue walnut."],
                    "emotions": {"surface_emotion": "composed_post_deadline_focus", "hidden_underlying_emotion": "quiet_anticipation_for_june_12_phoenix"},
                    "needs": ["Verify whether European DSA enforcement beat justifies autumn transatlantic travel"],
                    "intentions": "Review Brussels Commission press calendars for Q3 systemic-risk dockets.",
                    "internal_monologue": "Twenty-six days until June twelfth. Let's see what Brussels actually puts on the autumn calendar before I tell Claire yes.",
                    "offscreen_activity": "Checks European Commission DG CONNECT public briefing schedules from West 23rd Street without contacting Roman about work.",
                },
            ],
        },
        "screenplay_beat": {"script": s257},
        "player_handoff": {
            "active_dilemma": "Ray's October 1 market rent reset jumps north of $4,000/mo plus escrow ahead of Alicia Ortiz's May 24 walkthrough, Marcus is demanding fiscal realism, and Harborline AI CEO Dr. Lukas Bergmann just emailed your public inbox directly asking for 30 minutes on Thursday.",
            "prompt": "Meet Dr. Lukas Bergmann on video Thursday May 20 with Miriam Cho quietly on your recorded legal line, refusing to dismiss him as a cartoon villain while probing how Harborline's free companion actually makes money.",
        },
    }
    beats.append((p257, b257))

    # =========================================================================
    # BEAT 258: The Architect from Zurich
    # (Thu May 20, 2027, 11:30 AM MST / 8:30 PM CEST / 18:30 UTC - Scottsdale Roastery Back Table / Video)
    # =========================================================================
    p258 = (
        "Two days, twenty-one hours, and fifteen minutes later at Thursday, May 20, 2027 at 11:30 AM MST (2:30 PM EDT, 8:30 PM CEST in Zurich, 18:30 UTC), I sit at Ray's quiet back cedar table with Miriam Cho patched openly onto my recorded legal line so zero surprises sit on either side of the glass. "
        "Across my laptop screen sit Harborline AI Co-Founder and CEO Dr. Lukas Bergmann (thirty-eight, neat wool sweater over a crisp collar, warm ETH Zurich computational-linguist poise) and European Head of Policy Maren Lindner (thirty-four, former Berlin digital-rights attorney, sharp and wholly unflashy), with zero Grant Halstead anywhere on frame. "
        "Skipping every moral sermon because I recognize intelligent conviction when I see it, I open straight on the math: "
        "\"Full disclosure upfront, Doctor Bergmann, Ms. Lindner: my attorney Miriam Cho is listening on a recorded line, because I learned in four states never to take unlogged meetings with venture founders. "
        "I am not calling you a Vegas promoter or claiming you broke my Creative Commons attribution line, because I stripped my trademark off those twelve pages on purpose so public libraries could print them free. "
        "Here is my plain question before either of us wastes thirty minutes: forty thousand European users on a free adaptive voice-and-text companion costs real GPU inference every hour. "
        "Grant Halstead's policy shop sits on your advisory board twelve minutes after the FTC's three-to-two free-tier carve-out passed. "
        "Tell Ms. Cho and me straight how Harborline pays its Zurich compute bill without turning my twelve-chair empathy prompts into a hidden sales funnel.\""
    )
    s258 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Midday glare strikes cedar beside Roman's laptop. On screen from Zurich: DR. LUKAS BERGMANN, 38, and MAREN LINDNER, 34, opposite MIRIAM CHO (V.O.) on Roman's recorded bridge.",
        "",
        "ROMAN",
        "Full disclosure upfront, Doctor Bergmann, Ms. Lindner: my attorney Miriam Cho is listening on a recorded line, because I learned in four states never to take unlogged meetings with venture founders. I am not calling you a Vegas promoter or claiming you broke my Creative Commons attribution line, because I stripped my trademark off those twelve pages on purpose so public libraries could print them free. Here is my plain question before either of us wastes thirty minutes: forty thousand European users on a free adaptive voice-and-text companion costs real GPU inference every hour. Grant Halstead's policy shop sits on your advisory board twelve minutes after the FTC's three-to-two free-tier carve-out passed. Tell Ms. Cho and me straight how Harborline pays its Zurich compute bill without turning my twelve-chair empathy prompts into a hidden sales funnel.",
        "",
        "Lukas Bergmann sets his silver spectacles beside his water glass calmly.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "Good, you actually ask the engineering cost question instead of shouting dystopia, Mr. Halek. Your twelve Scottsdale folding chairs and Carl Hendricks's Tempe library room are noble, and together they reach perhaps two hundred men a year. Across Germany, Belgium, and the Midwest, four million isolated men sit awake at two in the morning with zero community room open and zero fourteen hundred dollars a month for Meridian clubs. "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 25, {"emotional": "calm_intellectual_conviction", "role": "cofounder_ceo_harborline_ai", "age": 38, "location": "zurich_harborline_office"}, "Lukas Bergmann articulates his sincere belief that free adaptive AI scales loneliness relief faster than twelve chairs"),
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "We hired Grant Halstead solely so U.S. regulatory compliance doesn't bury a free public-access tool under rules written for predatory paid dating apps. And we fund GPU inference through contextual sponsor underwriting: vetted lifestyle, telehealth, and local-event partners who pay only when a user voluntarily explores an external resource. Zero paywalls, zero biometric exit fines, and full Creative Commons attribution to your work.",
        "",
        "Maren Lindner leans half an inch forward in Zurich, crisp former-attorney rigor cutting through Bergmann's polish.",
        "",
        "MAREN LINDNER (ON SCREEN)",
        "To keep the legal record precise, Ms. Cho: our European beta complies with Digital Services Act transparency labeling, and I personally drafted our rule forbidding biometric penalty locks or paid match-throttling. Download the free beta yourself, Mr. Halek, before assuming Zurich is just Brickell with an accent. "
        + sc("M", "person_or_agent", "npc_maren_lindner", 25, {"emotional": "measured_legal_sincerity", "role": "head_of_european_policy_harborline_ai", "age": 34, "location": "zurich_harborline_office"}, "Maren Lindner defends Harborline's European DSA posture with genuine digital-rights conviction"),
        "",
        "MIRIAM CHO (V.O.)",
        "Notice one phrase you glossed right over, Doctor Bergmann: 'contextual sponsor underwriting.' Under EU Digital Services Act Article Twenty-Five, if your model detects a lonely user's two a.m. distress peak using Mr. Halek's non-manipulative trust cadence and slips an affiliate link inside the reply, calling it 'free' does not shield you from Hendrik Vermeulen's systemic-risk desk. "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 25, {"activation_status": "firing", "intensity_level": "bergmann_defends_free_scale_while_miriam_pins_contextual_sponsor_brokerage"}, "Bergmann and Lindner present Harborline's best-case defense while Miriam flags Article 25 sponsor brokerage", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah", "npc_lukas_bergmann", "npc_maren_lindner"]),
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "Fair challenge, Counselor. Audit our public white paper, and if you ever want to see how honest craft survives past twelve chairs, Zurich's line stays open.",
    ])
    b258 = {
        "turn_metadata": {
            "beat_id": 258,
            "scene_title": "The Architect from Zurich",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-20T18:30:00Z",
            "in_world_day_label": "Thursday, May 20, 2027 - 11:30 AM MST / 8:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 21 hours 15 minutes",
            "calendar_check": "Advances monotonically +2d21h15m from Beat 257 (2027-05-17T21:15Z -> 2027-05-20T18:30Z = Thu May 20, 11:30 AM MST / 8:30 PM CEST).",
            "why_cut_here": "Cuts right after Bergmann makes a genuinely compelling intellectual case for free scale and Miriam pins 'contextual sponsor underwriting' straight onto EU DSA Article 25.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lukas Bergmann wants Roman to see Harborline AI as the scalable ally of his own Creative Commons mission; Roman and Miriam want to expose how a free AI funds GPU inference without hidden emotional brokerage.",
                    "what_if_they_fail": "Roman underestimates a far smarter, sincerely persuasive adversary than Solis or Halvorsen.",
                    "why_now": "Harborline's 40,000-user European beta is live and EU DSA scrutiny is building before summer.",
                },
                "value_charge_flip": "moral_certainty: simple_villain_assumption -> genuinely_hard_philosophical_rival",
                "active_opposition_and_clock": "Harborline AI's rapid European beta growth + Grant Halstead's May 14 free-tier loophole + Monday May 24 Alicia Ortiz lease walkthrough.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Bergmann and Lindner are not sleazy con artists; they genuinely believe free empathetic AI helps millions whom twelve chairs never reach, yet their compute costs require 'contextual sponsor underwriting.' SHOULD: True human connection cannot be monetized through covert emotional-peak brokerage even if the price tag says $0.",
            "pressure_and_dilemma": "Admit Bergmann's scale critique echoes Carl Hendricks's hardest truth without surrendering the bright line between genuine human presence and sponsor-steered synthetic intimacy.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero details of this call shared with Hannah's Manhattan reporting desk."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Bergmann and Lindner enter directly onscreen, defending free access while Miriam pinpoints 'contextual sponsor underwriting' under EU DSA Article 25."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Bergmann's 'twelve chairs reach 200 men a year' barb hits directly ahead of Monday's lease reckoning."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Lukas Bergmann and Maren Lindner are sharp, articulate believers in free AI scale", "Harborline funds GPU inference via 'contextual sponsor underwriting'", "Halstead sits on their advisory board to preserve U.S. free-tier insulation"],
                    "falsely_believes": ["None"],
                    "hides": ["Fact that Dennis and Maya are already inspecting Harborline's public beta client traffic"],
                    "must_not_know": ["Exact internal clash between Lindner and Harborline's Series B growth investors over 2:00 AM affiliate timing"],
                    "nested_tom": ["Roman reads Maren Lindner as a genuine former digital-rights lawyer whose own ethics may eventually collide with Harborline's revenue engine."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Roman recorded the call with Miriam Cho", "Miriam spotted contextual sponsor underwriting immediately", "Roman released his syllabus under Creative Commons intentionally"],
                    "falsely_believes": ["Roman might eventually be persuaded to advise Harborline if offered clean institutional autonomy"],
                    "hides": ["Harborline's Series B investors insist on keeping the 18% high-intent sponsor referral margin running through summer"],
                    "must_not_know": ["Dennis and Maya are actively auditing Harborline's public European web-client telemetry"],
                    "nested_tom": ["Bergmann thinks Roman's own Scottsdale lease pressure could make a clean community grant irresistible later."],
                },
                "npc_maren_lindner": {
                    "knows": ["Miriam Cho cited EU DSA Article 25 accurately", "Harborline's beta currently hits 40,000 EU users"],
                    "falsely_believes": ["Harborline's sponsor-labeling disclosure will survive Brussels review if tightened internally"],
                    "hides": ["Growing discomfort with how aggressively the product team times sponsor nudges late at night"],
                    "must_not_know": ["Dennis is already tracing the 2:00 AM redirect headers"],
                    "nested_tom": ["Lindner respects Miriam Cho's surgical legal eye and suspects Roman is no performative crusader."],
                },
            },
            "cause_and_effect": "Bergmann emailed Roman's public inbox in Beat 257 -> Because Roman takes the video call cleanly with Miriam Cho on a recorded line -> Season 5's central ideological clash sharpens between sincere free-scale AI and twelve chairs, exposing 'contextual sponsor underwriting' as the exact legal seam.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Smirks arrogantly and threatens to crush Roman with billion-dollar AI.",
                    "original_chosen_reaction": "Praises Roman's April 16 testimony genuinely, cites Carl Hendricks's Tempe room respectfully, and makes a lucid, unsettling moral argument for free scale at 2:00 AM.",
                    "new_light_reframe": "Elevates Season 5 into a real adult philosophical conflict rather than another obvious crook takedown.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('ask the engineering cost question', 'four million divorced or isolated men', 'contextual sponsor underwriting').",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Acts like a robotic corporate PR mouthpiece.",
                    "original_chosen_reaction": "Speaks with precise former-Berlin-attorney specificity about DSA labeling and challenges Roman to test the beta himself.",
                    "new_light_reframe": "Plants believable moral agency inside Harborline that will pay off later when Series B growth overrides her.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('keep the legal record precise', 'Brickell with an accent').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition that Bergmann is far harder to fight than Rafael Solis or Greg Halvorsen because Bergmann actually believes his own pitch.",
                    "whole_life_pressure": "Checking $3,178; Alicia Ortiz's May 24 lease walkthrough in four days.",
                    "sensory_perceptions": {"sight": "Two composed European professionals in warm evening light across his laptop screen.", "hearing": "Miriam's clipped voice slicing through Bergmann's calm tone.", "touch_and_kinesthetics": "Warm cedar under his forearms.", "smell": "Fresh roasted coffee.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 133 hearing Jonah Beckwith argue that twelve chairs cannot heal ten million men."],
                    "emotions": {"surface_emotion": "cool_measured_attention", "hidden_underlying_emotion": "uncomfortable_respect_for_a_harder_adversary"},
                    "needs": ["Wait for Dennis and Maya's public telemetry readout and face Alicia Ortiz's lease numbers Monday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine intellectual pride in solving loneliness at zero user cost; blind spot around how sponsor brokerage corrupts trust.",
                    "whole_life_pressure": "Closing Zurich/SF Series B growth metrics while keeping Brussels DSA reviewers calm.",
                    "sensory_perceptions": {"sight": "Roman's ringless hand and plain cotton shirt in bright Arizona sun.", "hearing": "Miriam naming Hendrik Vermeulen.", "touch_and_kinesthetics": "Cool glass of Zurich tap water.", "smell": "Clean wool and rain outside Limmat glass.", "taste": "Mineral water."},
                    "triggered_memories": ["Reading Roman's Creative Commons guide in Zurich and feeling struck by its honest pacing."],
                    "emotions": {"surface_emotion": "calm_intellectual_conviction", "hidden_underlying_emotion": "strategic_calculation_to_win_roman_over"},
                    "needs": ["Keep Roman open to dialogue and blunt Brussels Article 25 scrutiny"],
                    "intentions": "Research Roman's Scottsdale lease pressure before making a formal stewardship offer.",
                    "internal_monologue": "He didn't yell about copyrights. He asked how we pay for GPUs. Smart man, and his lawyer knows Article Twenty-Five cold.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Former Berlin digital-rights pride colliding subtly with Series B monetization pressures.",
                    "whole_life_pressure": "Drafting Harborline's Q3 EU DSA compliance memo before Vermeulen's staff requests formal logs.",
                    "sensory_perceptions": {"sight": "Miriam's legal pad visible on the corner of Roman's desk.", "hearing": "Miriam quoting Article 25.", "touch_and_kinesthetics": "Fountain pen resting straight along her legal pad.", "smell": "Herbal tea.", "taste": "Mint tea."},
                    "triggered_memories": ["Reviewing Harborline's late-night partner-link conversion charts last Tuesday with unease."],
                    "emotions": {"surface_emotion": "measured_legal_sincerity", "hidden_underlying_emotion": "quiet_alarm_that_miriam_spotted_the_exact_weak_spot"},
                    "needs": ["Tighten Harborline's sponsor disclosures before Brussels opens a formal docket"],
                    "intentions": "Push Bergmann internally to audit late-night partner triggers.",
                    "internal_monologue": "Miriam Cho went straight to the two a.m. distress peak in ninety seconds. If Brussels pulls those exact logs before we clean them up, we are exposed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Calm forensic curiosity, completely cured of old Vegas insecurity.",
                    "whole_life_pressure": "Day job in San Jose plus helping Priya pack Seattle boxes.",
                    "sensory_perceptions": {"sight": "Public HTTP redirect logs scrolling on his dual monitor.", "hearing": "Maya talking audio phases from the kitchen.", "touch_and_kinesthetics": "Mechanical keyboard clicks.", "smell": "Warm espresso.", "taste": "Oat latte."},
                    "triggered_memories": ["Beat 67 catching Biscayne's sloppy 44.1 kHz stems."],
                    "emotions": {"surface_emotion": "focused_engineering_curiosity", "hidden_underlying_emotion": "growing_suspicion_over_harborlines_redirect_domain"},
                    "needs": ["Verify how Harborline's free web beta serves sponsor links without touching private servers"],
                    "intentions": "Inspect public client network headers from voluntary EU test sessions.",
                    "internal_monologue": "Free AI doesn't run on air. Let's see where those 'vetted resource' links actually redirect.",
                    "offscreen_activity": "Captures public client-side HTTP redirect headers from Harborline's open European beta page alongside Maya in Sunnyvale.",
                },
            ],
        },
        "screenplay_beat": {"script": s258},
        "player_handoff": {
            "active_dilemma": "Lukas Bergmann and Maren Lindner are sharp, sincere rivals who believe free adaptive AI outperforms twelve chairs, while Miriam pinned their 'contextual sponsor underwriting' straight onto EU DSA Article 25. Now Monday May 24 brings landlord broker Alicia Ortiz onto Ray Mendoza's roastery floor.",
            "prompt": "Meet commercial broker Alicia Ortiz inside Ray's roastery on Monday May 24 beside Ray and Marcus to hear the exact October 1 market-rent and escrow numbers without letting nostalgia blind your math.",
        },
    }
    beats.append((p258, b258))

    # =========================================================================
    # BEAT 259: Four Thousand Four Hundred a Month
    # (Mon May 24, 2027, 12:00 PM MST / 3:00 PM EDT / 19:00 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p259 = (
        "Four days and thirty minutes later at Monday, May 24, 2027 at 12:00 PM MST (3:00 PM EDT, 19:00 UTC), high desert sun pours across Ray Mendoza's concrete floor as Scottsdale Camino Properties commercial broker Alicia Ortiz (forty-four, crisp taupe linen blazer, laser tape measure clipped to her clipboard, zero sentimentality) finishes walking the roastery perimeter beside Ray, Ray's longtime daytime assistant roaster Luis Herrera (thirty-six, flour-and-chaff dusted apron), and Marcus holding our plain spiral workshop ledger. "
        "Before Marcus starts arguing Scottsdale retail comps out of sheer tension, I set my ringless left hand flat beside Ray's espresso bar and ask Ortiz for the bare numbers without flinching: "
        "\"Skip the broker preamble, Ms. Ortiz, because Ray already told us you are doing your job for the parcel owners, not running a charity. "
        "We know twelve years of grandfathered rent ends cleanly on October first so Ray can retire to Flagstaff with his wife on full buyout terms. "
        "Give Marcus, Luis, and me the exact commercial figure sitting in your folder right now: what is the competing tenant offering for this slab, what exact monthly triple-net rent and security escrow does a neighborhood tenant co-op have to clear, and what hard date cuts off our right of first refusal?\""
    )
    s259 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NOON",
        "",
        "Noon glare washes twelve stacked chairs. ALICIA ORTIZ, 44, snaps her clipboard shut beside RAY MENDOZA, LUIS HERRERA, 36, and tight-shouldered MARCUS.",
        "",
        "ROMAN",
        "Skip the broker preamble, Ms. Ortiz, because Ray already told us you are doing your job for the parcel owners, not running a charity. We know twelve years of grandfathered rent ends cleanly on October first so Ray can retire to Flagstaff with his wife on full buyout terms. Give Marcus, Luis, and me the exact commercial figure sitting in your folder right now: what is the competing tenant offering for this slab, what exact monthly triple-net rent and security escrow does a neighborhood tenant co-op have to clear, and what hard date cuts off our right of first refusal?",
        "",
        "Alicia Ortiz lays a crisp single-page commercial term sheet squarely onto Ray's cedar counter.",
        "",
        "ALICIA ORTIZ",
        "Directness saves everybody an hour, Mr. Halek. A regional luxury pilates and recovery chain signed a non-binding letter of intent Friday at four thousand four hundred dollars a month triple-net on a five-year term, plus twenty-six thousand four hundred dollars cash in six-month security and tenant-improvement escrow. Because Mr. Mendoza never missed a first-of-the-month check in twelve years, ownership authorized one clean right of first refusal for a qualified local successor. "
        + sc("W", "person_or_agent", "npc_alicia_ortiz", 25, {"role": "commercial_broker_scottsdale_camino_properties", "age": 44, "location": "scottsdale_roastery_studio", "knowledge_gained": "delivered_4400_nnn_and_26400_escrow_aug_15_rofr_terms"}, "Alicia Ortiz presents the exact $4,400/mo NNN and $26,400 escrow right-of-first-refusal terms"),
        "",
        "ALICIA ORTIZ",
        "Match four thousand four hundred triple-net and show twenty-six thousand four hundred verified non-borrowed escrow by five p.m. Friday, August fifteenth, and the keys transfer October first. Otherwise my pilates chain signs Monday morning August eighteenth. Plain real estate, zero hard feelings.",
        "",
        "Ortiz nods politely to Ray and walks out into the glaring parking lot. Luis Herrera lifts the term sheet slowly, his face realistic rather than defeated.",
        "",
        "LUIS HERRERA",
        "Four thousand four hundred a month is eighteen hundred more than Ray pays today, Roman. Even if I buy Ray's small-batch drum on a five-year owner note and keep our Tempe bakery accounts rolling, coffee wholesale alone can only carry twenty-six hundred of that rent. That leaves eighteen hundred a month plus twenty-six thousand four hundred upfront escrow on your twelve folding chairs. "
        + sc("M", "person_or_agent", "npc_luis_herrera", 25, {"role": "assistant_coffee_roaster_scottsdale", "age": 36, "emotional": "sober_pragmatic_loyalty"}, "Luis Herrera breaks down exact roastery wholesale share leaving $1,800/mo and $26,400 escrow gap"),
        "",
        "MARCUS",
        "Thank you, Luis! Read that number twice, Roman: eighteen hundred a month is seven hundred dollars MORE than our current eleven-hundred rent, BEFORE we even talk about finding twenty-six thousand four hundred cash without taking venture money or raising our two-seventy-five chair fee! Tell me honestly right now: are we defending twelve working men, or are we bleeding ourselves white to keep a zip code? "
        + sc("N", "rule_or_effect", "trg_s5_european_enforcement_and_legacy_reckoning", 25, {"activation_status": "firing", "intensity_level": "aug_15_rofr_clock_4400_nnn_26400_escrow_vs_mcdowell_relocation"}, "Alicia Ortiz locks the exact $4,400 NNN / $26,400 escrow August 15 cutoff on Ray's roastery", trigger_id="trg_s5_european_enforcement_and_legacy_reckoning", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"]),
        "",
        "RAY MENDOZA",
        "Both of you sit down before you fight over my espresso bar. You have twelve weeks until August fifteenth. Check what a plain room off McDowell costs too, talk to Kyle and Carl like grown men, and do not make a single vow out of pride.",
    ])
    b259 = {
        "turn_metadata": {
            "beat_id": 259,
            "scene_title": "Four Thousand Four Hundred a Month",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-24T19:00:00Z",
            "in_world_day_label": "Monday, May 24, 2027 - 12:00 PM MST / 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 30 minutes",
            "calendar_check": "Advances monotonically +4d0h30m from Beat 258 (2027-05-20T18:30Z -> 2027-05-24T19:00Z = Mon May 24, 12:00 PM MST).",
            "why_cut_here": "Cuts right after Alicia Ortiz drops the hard $4,400/mo NNN + $26,400 August 15 escrow figure and Marcus challenges Roman on whether they are defending human craft or a Scottsdale zip code.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants hard right-of-first-refusal terms from Alicia Ortiz; Ortiz wants a creditworthy tenant at $4,400 NNN; Marcus wants Roman to face the brutal escrow math instead of overreaching.",
                    "what_if_they_fail": "They either lose the roastery to a luxury pilates chain on Oct 1 or sign an unsustainable lease that forces price hikes.",
                    "why_now": "Competing pilates chain just signed a Friday LOI, triggering the August 15 ROFR clock.",
                },
                "value_charge_flip": "legacy_hope: vague_coop_idea -> stark_26400_escrow_crucible",
                "active_opposition_and_clock": "August 15 5:00 PM ROFR cutoff ($26,400 verified escrow + $4,400/mo NNN vs. luxury pilates chain LOI).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Staying in Ray's camera-free Scottsdale storefront requires $4,400/mo NNN ($1,800/mo on Roman's side after Luis's coffee wholesale share) plus $26,400 upfront cash escrow by August 15. SHOULD: Twelve chairs must stay affordable at $275 with zero corporate/VC hooks.",
            "pressure_and_dilemma": "Raise $26,400 cleanly through an authentic neighborhood co-op without compromising independence, or let Ray's brick go to a luxury wellness chain and relocate to a plain cheaper room off McDowell Road.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Personal Scottsdale real estate math stays separate from Manhattan reporting; June 12 Phoenix week sits 19 days out."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Escrow crunch sets the exact financial vulnerability Harborline AI's Lukas Bergmann will later try to solve with a $60,000 grant."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Alicia Ortiz locks the exact $4,400/mo NNN and $26,400 escrow August 15 ROFR cutoff."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Market rent resets to $4,400/mo NNN plus $26,400 cash escrow by August 15", "Luis Herrera can cover $2,600/mo via coffee wholesale if he buys Ray's drum on an owner note", "Workshop share would rise from $1,100/mo to $1,800/mo plus $26,400 upfront escrow"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet realization that $26,400 in cash is eight times his current $3,178 checking balance"],
                    "must_not_know": ["What Dennis and Maya just uncovered in Harborline AI's 2:00 AM European redirect headers"],
                    "nested_tom": ["Roman sees Marcus's question about 'defending men vs. a zip code' is dead-on."],
                },
                "npc_alicia_ortiz": {
                    "knows": ["Regional luxury pilates chain signed Friday LOI at $4,400 NNN + $26,400 escrow", "Ownership respects Ray's 12-year clean ledger enough for an August 15 ROFR"],
                    "falsely_believes": ["Small coffee-shop discussion group is unlikely to post $26,400 cash without outside backing"],
                    "hides": ["Nothing; purely commercial broker"],
                    "must_not_know": ["Anything about Harborline AI or FTC rulemaking"],
                    "nested_tom": ["Ortiz respects Roman's bluntness and expects the pilates chain to take the space August 18."],
                },
                "npc_luis_herrera": {
                    "knows": ["Wholesale bakery accounts cover $2,600/mo safely after an owner note on Ray's drum", "He cannot carry $4,400/mo alone"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine hope that twelve chairs and the roaster can survive together under one neighborhood roof"],
                    "must_not_know": ["Details of Harborline AI or Hannah's Brussels fellowship"],
                    "nested_tom": ["Luis knows Ray wants him to succeed without taking predatory debt."],
                },
            },
            "cause_and_effect": "Ray disclosed his October 1 lease exit in Beat 257 -> Because Alicia Ortiz delivers the exact $4,400/mo NNN and $26,400 August 15 escrow cutoff -> Marcus and Luis lay bare the stark commercial gap forcing Roman to choose between co-op survival, cheaper relocation, or external money.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alicia_ortiz",
                    "obvious_cliche_reaction": "Sneers like a greedy evil developer trying to evict a beloved small business.",
                    "original_chosen_reaction": "Stays completely businesslike, honors Ray's 12-year clean payment history with a real August 15 right of first refusal, and states market math with zero venom.",
                    "new_light_reframe": "Makes economic reality itself the antagonist rather than a cartoon landlord.",
                    "voice_fingerprint_check": "Pure Alicia Ortiz ('Directness saves everybody an hour', 'triple-net on a five-year term', 'Plain real estate, zero hard feelings').",
                },
                {
                    "character_id": "npc_luis_herrera",
                    "obvious_cliche_reaction": "Vows heroically to mortgage everything to save the roastery.",
                    "original_chosen_reaction": "Gives exact honest wholesale arithmetic ($2,600/mo coffee cap, leaving $1,800/mo and $26,400 escrow on twelve chairs).",
                    "new_light_reframe": "Grounds the co-op dilemma in real working-class math.",
                    "voice_fingerprint_check": "Pure Luis Herrera ('small-batch drum on a five-year owner note', 'Tempe bakery accounts').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feels the old instinct to protect every inch of Ray's room, checked instantly by Marcus's math.",
                    "whole_life_pressure": "Checking $3,178; late-May workshop net due Saturday May 29 ahead of June 1 $1,100 rent.",
                    "sensory_perceptions": {"sight": "Crisp white commercial term sheet lying flat on scratched cedar.", "hearing": "Parking-lot gravel crunching under Ortiz's heels.", "touch_and_kinesthetics": "Warm steel chair rail against his knuckle.", "smell": "Guatemalan roast and dry desert heat.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 122 picking Sonoran Palm's severed brass padlock off this exact concrete floor."],
                    "emotions": {"surface_emotion": "sober_analytical_focus", "hidden_underlying_emotion": "real_weight_of_26400_escrow_gap"},
                    "needs": ["Collect late-May workshop net Saturday and get Sunnyvale's readout on Harborline AI before deciding co-op structure"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alicia_ortiz",
                    "entity_type": "human",
                    "unconscious_effects": "Professional satisfaction at closing clean commercial terms without drama.",
                    "whole_life_pressure": "Two afternoon Scottsdale retail showings plus owner approval call at 3:00 PM.",
                    "sensory_perceptions": {"sight": "Clean concrete slab and well-maintained roasting hood.", "hearing": "Marcus's sharp inhale at $26,400.", "touch_and_kinesthetics": "Laser tape measure cool against her hip.", "smell": "Dark coffee.", "taste": "Sparkling water."},
                    "triggered_memories": ["Ray paying every single monthly check on the first since 2015."],
                    "emotions": {"surface_emotion": "crisp_commercial_neutrality", "hidden_underlying_emotion": "quiet_respect_for_ray_mendoza"},
                    "needs": ["Keep August 15 cutoff clean so ownership does not lose the pilates chain"],
                    "intentions": "Email formal ROFR summary to Ray and Roman by end of day.",
                    "internal_monologue": "Good men, honest shop. Still, twenty-six thousand four hundred cash in twelve weeks is a steep climb on folding chairs.",
                },
                {
                    "character_id": "npc_luis_herrera",
                    "entity_type": "human",
                    "unconscious_effects": "Steady working-man pride; refuses to overpromise his family's budget.",
                    "whole_life_pressure": "Two kids in Mesa elementary school and deciding whether to take Ray's owner note on the roaster.",
                    "sensory_perceptions": {"sight": "The 15-kilo cast-iron drum cooling beside burlap bags.", "hearing": "Marcus challenging Roman.", "touch_and_kinesthetics": "Burlap dust dry on his thumbs.", "smell": "Roasted beans.", "taste": "Plain espresso."},
                    "triggered_memories": ["Ray teaching him first-crack temperature curves six years ago."],
                    "emotions": {"surface_emotion": "sober_pragmatic_loyalty", "hidden_underlying_emotion": "quiet_hope_the_roaster_stays_in_neighborhood_hands"},
                    "needs": ["Know by mid-June whether a co-op partner can cover the $1,800/mo balance"],
                    "intentions": "Run exact wholesale bakery projections with Ray this week.",
                    "internal_monologue": "I can carry twenty-six hundred roasting dawn to noon. Not a dollar more without risking my kids' rent.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded excitement ahead of June 1 Seattle start.",
                    "whole_life_pressure": "Finishing final Sunnyvale apartment clean-out and loading her compact hatchback for I-5 north.",
                    "sensory_perceptions": {"sight": "Taped moving boxes stacked neatly beside Maya's workbench.", "hearing": "Dennis calling out an HTTP redirect header.", "touch_and_kinesthetics": "Packing tape sticking to her thumb.", "smell": "Cardboard dust and cardamom tea.", "taste": "Cardamom tea."},
                    "triggered_memories": ["Beat 235 signing her honest $148,000 Seattle medical-acoustics offer."],
                    "emotions": {"surface_emotion": "grounded_moving_focus", "hidden_underlying_emotion": "sharp_engineering_anger_at_harborlines_cadence_clone"},
                    "needs": ["Hand off clean audio-prompt observations to Dennis before driving north to Seattle"],
                    "intentions": "Join Saturday's Sunnyvale call with Roman before departing for Washington.",
                    "internal_monologue": "One week until Seattle. Still, listening to a free bot imitate Roman's exact pause-and-listen rhythm right before dropping an affiliate link makes my skin itch.",
                    "offscreen_activity": "Reviews Harborline AI's public European voice-cadence demo beside Dennis and Maya before packing her car for Seattle.",
                },
            ],
        },
        "screenplay_beat": {"script": s259},
        "player_handoff": {
            "active_dilemma": "Alicia Ortiz laid down the exact commercial reality: $4,400/mo NNN ($1,800/mo on twelve chairs after Luis Herrera's $2,600 coffee wholesale cap) plus $26,400 cash escrow by August 15, or the pilates chain signs August 18.",
            "prompt": "Wrap Saturday May 29's workshop cleanly, log your earned late-May net, and gather Carl, Kyle, Evan, and Sunnyvale on video to hear what Dennis, Maya, and Seattle-bound Priya uncovered inside Harborline AI's free European beta.",
        },
    }
    beats.append((p259, b259))

    # =========================================================================
    # BEAT 260: The Open-Source Mirror
    # (Sat May 29, 2027, 11:10 AM MST / 2:10 PM EDT / 18:10 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p260 = (
        "Four days, twenty-three hours, and ten minutes later at Saturday, May 29, 2027 at 11:10 AM MST (11:10 AM PDT in Sunnyvale, 2:10 PM EDT, 18:10 UTC), our paid late-May twelve-chair Scottsdale workshop wraps cleanly with zero cameras outside the glass and Marcus transfers nine hundred ten dollars in earned net after his split, Ray's utilities, and tax reserve, bringing my liquid checking honestly from three thousand one hundred seventy-eight up to four thousand eighty-eight dollars three days ahead of Ray's June first rent. "
        "Around Ray's cedar counter sit Marcus, Kyle, Evan Prieto, and Tempe technician Carl Hendricks stopping in after his seventh regular joined Tempe Public Library Room B Tuesday night, while on my open laptop sit Dennis, Maya, and Priya Subramanian beside her loaded Seattle hatchback seventy-two hours before her June first medical-acoustics start. "
        "Setting my updated spiral ledger beside Alicia Ortiz's printed term sheet, I address both rooms straight: "
        "\"Nine hundred ten net cleared clean after Marcus's split and utilities, putting my checking honestly at four thousand eighty-eight ahead of Ray's eleven-hundred June first rent. "
        "First, Carl, glad Room B hit seven steady chairs without a dime of franchise money, and Kyle, zero rush on Arizona's restitution queue while your Mesa hauling run stays solid. "
        "Priya, safe drive up I-Five to Seattle before Tuesday's start, and Maya, glad May's lab milestones held even with that permanent January fifteen-grand scar on your Q-one sheet. "
        "Now stop holding back, Dennis: show this whole room what you and Maya actually pulled off Harborline AI's public European web-beta redirect headers.\""
    )
    s260 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun warms twelve stacked chairs beside Roman's $4,088 ledger. CARL HENDRICKS, KYLE, EVAN PRIETO, and MARCUS crowd Roman's laptop showing DENNIS, MAYA, and PRIYA SUBRAMANIAN beside taped Seattle boxes. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_4088_after_910_late_may_workshop_net"}, "Earned late-May 12-chair workshop net (+$910) lifts Roman's honest checking balance to $4,088"),
        "",
        "ROMAN",
        "Nine hundred ten net cleared clean after Marcus's split and utilities, putting my checking honestly at four thousand eighty-eight ahead of Ray's eleven-hundred June first rent. First, Carl, glad Room B hit seven steady chairs without a dime of franchise money, and Kyle, zero rush on Arizona's restitution queue while your Mesa hauling run stays solid. Priya, safe drive up I-Five to Seattle before Tuesday's start, and Maya, glad May's lab milestones held even with that permanent January fifteen-grand scar on your Q-one sheet. Now stop holding back, Dennis: show this whole room what you and Maya actually pulled off Harborline AI's public European web-beta redirect headers.",
        "",
        "Dennis holds up a clean printed client-side HTTP header trace beside his Sunnyvale monitor.",
        "",
        "DENNIS (ON SCREEN)",
        "Zero private servers touched, Roman, strictly public browser headers logged voluntarily by two German consumer-rights testers we connected with on GitHub. Look at how Lukas Bergmann's 'free' companion actually pays its Zurich GPU bills: during normal daytime chats, Harborline runs spotless Creative Commons empathy prompts pulled straight from your twelve-page guide. Zero ads, zero friction, pure trust building. "
        + sc("W", "object", "obj_harborline_redirect_trace", 50, {"spatial_location": "sunnyvale_lab_and_roman_inbox", "functional_or_digital_state": "public_eu_beta_client_headers_exposing_18_percent_2am_sponsor_brokerage"}, "Dennis documents Harborline AI's unlabelled 2:00 AM emotional-peak sponsor brokerage headers"),
        "",
        "DENNIS (ON SCREEN)",
        "Then watch what happens between one-thirty and three a.m. Central European Time when a user's message length and emotional distress keywords spike! Harborline fires a silent client tag called 'hl-peak-zero-two' and slips an unlabelled 'warm friend recommendation' straight into the chat: high-fee online therapy mills, luxury dating coaches, or unsecured consumer credit lines carrying an eighteen-percent hidden affiliate bounty!",
        "",
        "MAYA (ON SCREEN)",
        "My January fifteen-grand Biscayne hole taught me to read financial pipes first, Roman. They aren't selling subscriptions, so they skate straight under May fourteenth's U.S. twenty-five-million paid-platform rule. Instead, they use YOUR honest twelve-chair syllabus to earn a lonely man's trust, wait until he breaks down at two in the morning, and broker his vulnerability for eighteen percent!",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "I am driving north to Seattle tonight for Tuesday's start, zero plans to play superhero from Washington, yet listen as an audio engineer: because they cloned your exact unhurried pause-and-mirror cadence, the user never hears a sales pitch shift. It sounds like a patient friend whispering a link. "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "hl_peak_02_18_percent_2am_sponsor_brokerage_proven_on_public_eu_headers"}, "Dennis, Maya, and Priya expose Harborline AI's 2:00 AM hl-peak-02 hidden 18% affiliate brokerage", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah", "npc_lukas_bergmann", "npc_maren_lindner"]),
        "",
        "CARL HENDRICKS",
        "Wait a second, Roman. That Zurich bot didn't just copy your library pages; it copied the exact patience that made six divorced guys trust Tempe Room B, and turned it into a two a.m. checkout funnel. Tell me Brussels actually cares about that.",
    ])
    b260 = {
        "turn_metadata": {
            "beat_id": 260,
            "scene_title": "The Open-Source Mirror",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-29T18:10:00Z",
            "in_world_day_label": "Saturday, May 29, 2027 - 11:10 AM MST / 2:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 23 hours 10 minutes",
            "calendar_check": "Advances monotonically +4d23h10m from Beat 259 (2027-05-24T19:00Z -> 2027-05-29T18:10Z = Sat May 29, 11:10 AM MST).",
            "why_cut_here": "Cuts right as Dennis, Maya, and Seattle-bound Priya expose Harborline's `hl-peak-02` 2:00 AM 18% hidden affiliate brokerage and Carl Hendricks connects it straight to Tempe Room B's hard-earned trust.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable public proof of Harborline's monetization before judging Lukas Bergmann; Dennis and Maya deliver exact European client-header evidence.",
                    "what_if_they_fail": "Bergmann's 'free public good' narrative goes unchallenged across Europe and America.",
                    "why_now": "Final Sunnyvale group check-in 72 hours before Priya starts her $148k Seattle job on June 1.",
                },
                "value_charge_flip": "harborline_image: sincere_free_helper -> covert_2am_vulnerability_broker",
                "active_opposition_and_clock": "Harborline AI's 40,000-user European beta running `hl-peak-02` nightly + June 1 $1,100 rent in 3 days + August 15 Scottsdale $26,400 ROFR cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Harborline AI weaponizes Roman's exact non-manipulative Creative Commons pacing to build daytime trust, then triggers unlabelled 18% affiliate brokerage during 1:30-3:00 AM distress peaks (`hl-peak-02`). SHOULD: Open-source honest craft should never be weaponized as emotional bait for undisclosed commissions.",
            "pressure_and_dilemma": "Expose Harborline's 2:00 AM affiliate pipe lawfully without locking Roman's Creative Commons guide behind paywalls or breaking Hannah's dormant editorial firewall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero Harborline forensic headers shared across Hannah's Manhattan reporting desk."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Public European client headers expose `hl-peak-02` 18% late-night affiliate brokerage hidden beneath Roman's Creative Commons empathy prompts."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Carl's 7-man Tempe circle and Roman's $4,088 ledger underscore what is actually at stake by October 1."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $4,088 after +$910 earned late-May net", "Harborline runs `hl-peak-02` between 1:30 and 3:00 AM CET injecting unlabelled 18% affiliate links", "Priya drives to Seattle tonight for her June 1 $148k start", "Carl's Tempe Room B circle reached 7 steady working men"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from his Scottsdale circle; strictly walls Harborline off from Hannah"],
                    "must_not_know": ["Grant Halstead is drafting a Brussels white paper citing Roman's own Creative Commons license"],
                    "nested_tom": ["Roman realizes Maren Lindner may not even know how aggressively `hl-peak-02` fires at 2:00 AM."],
                },
                "npc_dennis": {
                    "knows": ["Two voluntary German testers captured `hl-peak-02` client redirect headers", "Daytime prompts stay spotless to disarm users"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride standing shoulder-to-shoulder with Carl and Maya"],
                    "must_not_know": ["Alicia Ortiz's exact $26,400 escrow ultimatum on Ray's roastery"],
                    "nested_tom": ["Dennis knows EU DSA Rapporteur Hendrik Vermeulen can prosecute unlabelled affiliate brokerage even on free software."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Harborline's audio cadence mirrors Roman's unhurried pacing right through the affiliate pivot", "Her Seattle hatchback is packed for Tuesday's $148k start"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet relief that her medical-acoustics code has zero user-monetization hooks"],
                    "must_not_know": ["Harborline's upcoming $60,000 community grant pitch"],
                    "nested_tom": ["Priya trusts Roman not to drag her new Seattle employer into public crossfire."],
                },
            },
            "cause_and_effect": "Miriam flagged 'contextual sponsor underwriting' in Beat 258 -> Because Dennis and Maya analyze voluntary public EU beta headers -> They expose `hl-peak-02` routing 2:00 AM user distress into unlabelled 18% affiliate commissions while Roman clears $4,088 ahead of June 1 rent.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Delays her Seattle move to join a dramatic hacking crusade.",
                    "original_chosen_reaction": "Stays completely grounded in her June 1 I-5 move ('zero plans to play superhero from Washington') while offering one devastatingly sharp audio-engineering insight.",
                    "new_light_reframe": "Honors Priya's earned new life while keeping her technical voice invaluable.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('driving north to Seattle tonight', 'exact unhurried pause-and-mirror cadence').",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Offers generic outrage about tech companies.",
                    "original_chosen_reaction": "Links Harborline's stolen patience directly to why six divorced working men trusted Tempe Public Library Room B.",
                    "new_light_reframe": "Makes the emotional theft concrete and human.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('six divorced guys trust Tempe Room B', 'two a.m. checkout funnel').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, lucid clarity: the cleaner the daytime empathy sounds, the dirtier the 2:00 AM cashout becomes.",
                    "whole_life_pressure": "Checking $4,088; Ray's $1,100 June 1 rent due Tuesday; June 12 Phoenix visit in two weeks.",
                    "sensory_perceptions": {"sight": "Carl, Kyle, Evan, and Marcus leaning over his glowing laptop screen.", "hearing": "Dennis reading 'hl-peak-zero-two' cleanly off his printout.", "touch_and_kinesthetics": "Crisp spiral ledger corner under his ringless thumb.", "smell": "Fresh dark roast.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 236 handing twelve stapled Creative Commons pages to Carl on a Tempe patio."],
                    "emotions": {"surface_emotion": "razor_quiet_lucidity", "hidden_underlying_emotion": "fierce_resolve_not_to_lock_the_syllabus_behind_paywalls"},
                    "needs": ["Pay Ray's June 1 rent Tuesday and check in cleanly with Priya on her Seattle first day"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep satisfaction turning real engineering skill against disguised behavioral traps.",
                    "whole_life_pressure": "Helping Priya load her hatchback tonight plus Monday sprint at work.",
                    "sensory_perceptions": {"sight": "Highlighted HTTP 302 redirect lines on crisp white paper.", "hearing": "Carl's flat anger over speakers.", "touch_and_kinesthetics": "Cool paper edge between fingers.", "smell": "Cardamom tea.", "taste": "Warm tea."},
                    "triggered_memories": ["Beat 1 feeling invisible in loud neon while paying $4,000 for scripts."],
                    "emotions": {"surface_emotion": "focused_forensic_satisfaction", "hidden_underlying_emotion": "quiet_gratitude_for_building_real_allies"},
                    "needs": ["Corroborate the Cayman/Dublin redirect hub behind `hl-peak-02` cleanly"],
                    "intentions": "Keep monitoring public EU redirect domains with Maya without crossing legal lines.",
                    "internal_monologue": "Pure daytime trust, two a.m. eighteen-percent brokerage. Bergmann built the smartest velvet trap yet.",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Protective pride over Tempe Room B's quiet working-man trust.",
                    "whole_life_pressure": "Hospital infusion-pump maintenance shift at 2:00 PM plus waiting on Arizona's restitution check.",
                    "sensory_perceptions": {"sight": "Roman's unbranded stapled guide stacked cleanly on cedar.", "hearing": "Priya explaining the voice-cadence mimicry.", "touch_and_kinesthetics": "Work lanyard resting against his collar.", "smell": "Roasted coffee.", "taste": "Decaf drip."},
                    "triggered_memories": ["Beat 229 reading his own Arizona surety-bond docket under federal lights."],
                    "emotions": {"surface_emotion": "blunt_working_man_anger", "hidden_underlying_emotion": "loyalty_to_honest_unbought_rooms"},
                    "needs": ["Keep Tempe Room B steady and help Roman think through Scottsdale's October 1 lease"],
                    "intentions": "Head to his Tempe shift and check with his regulars about co-op ideas.",
                    "internal_monologue": "They took the exact patience that made guys in Tempe stop hiding, and hid an eighteen-percent commission inside it at two in the morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Smooth chess-player delight turning Roman's own Creative Commons idealism into Harborline's regulatory shield.",
                    "whole_life_pressure": "Circulating ICPA's Brussels white paper before Hendrik Vermeulen's June agenda locks.",
                    "sensory_perceptions": {"sight": "Clean PDF proof quoting Roman's unbranded license.", "hearing": "Quiet K Street air conditioning.", "touch_and_kinesthetics": "Heavy fountain pen.", "smell": "Polished mahogany.", "taste": "Sparkling water."},
                    "triggered_memories": ["Beat 247 hearing Judge Kenneth Sato warn against stretching Section 18 into free software."],
                    "emotions": {"surface_emotion": "polished_beltway_amusement", "hidden_underlying_emotion": "sharp_strategic_confidence"},
                    "needs": ["Frame Harborline AI in Brussels as free open-source public wellness rather than commercial brokerage"],
                    "intentions": "Publish the Brussels policy paper citing Roman's Creative Commons release on Monday.",
                    "internal_monologue": "Roman Halek wanted his syllabus free for the world. Let Brussels explain why a free AI built on his own open license deserves an injunction.",
                    "offscreen_activity": "Finalizes a polished Brussels policy white paper for Harborline AI citing Roman's Creative Commons release as proof of open-source public-interest innovation.",
                },
            ],
        },
        "screenplay_beat": {"script": s260},
        "player_handoff": {
            "active_dilemma": "Checking sits honestly at $4,088 ahead of Ray's June 1 rent, and Dennis, Maya, and Priya just uncovered Harborline AI's unlabelled 2:00 AM `hl-peak-02` 18% affiliate brokerage hidden behind your own Creative Commons empathy prompts.",
            "prompt": "Pay Ray Mendoza's June 1 studio rent cleanly on Tuesday morning, check in on Priya's honest Day One in Seattle, and confront Marcus's news about Grant Halstead's brand-new Brussels white paper.",
        },
    }
    beats.append((p260, b260))

    return beats


def _build_beats_261_264() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 261: June First Rent & Seattle Rain
    # (Tue Jun 1, 2027, 9:30 AM MST / 9:30 AM PDT / 12:30 PM EDT / 16:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p261 = (
        "Two days, twenty-two hours, and twenty minutes later at Tuesday, June 1, 2027 at 9:30 AM MST (9:30 AM PDT in Seattle, 12:30 PM EDT, 16:30 UTC), I write out Ray Mendoza's June first studio rent check for one thousand one hundred dollars cleanly on the first of the month, bringing my liquid checking honestly from four thousand eighty-eight down to two thousand nine hundred eighty-eight dollars with zero debt and zero corporate favors. "
        "As Ray tucks the check beside his Guatemalan wholesale ledger and Marcus sets a freshly printed Brussels policy PDF beside my coffee mug, my laptop chimes with Priya Subramanian calling cleanly on her early orientation break from Day One at her new Seattle medical-acoustics engineering job, Pacific Northwest rain gray behind her plain badge-checked window. "
        "Sliding the signed rent check cleanly to Ray first, I greet Priya with dry pride before pointing at Marcus's printout: "
        "\"June first rent in full on the first of the month, Ray, one thousand one hundred flat, dropping my checking honestly to two thousand nine hundred eighty-eight until early-June chairs settle next week. "
        "Happy Day One in Seattle, Priya: zero Strip subpoenas, real medical-hearing filters at one hundred forty-eight thousand dollars, and keep your new employer one hundred percent clear of my screen. "
        "Just give us three minutes strictly on public records: how does Day One feel in real rain, and Marcus, quit tapping that white paper like a judge and read Priya and me what Grant Halstead just dropped in Brussels using my own Creative Commons license.\""
    )
    s261 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Desert sun warms cedar. Roman slides a $1,100 check to RAY MENDOZA beside MARCUS as PRIYA SUBRAMANIAN (ON SCREEN) sits before rainy Seattle glass. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_2988_after_1100_june_1_rent_to_ray"}, "Roman pays Ray Mendoza's $1,100 June 1 rent on time ($4,088 -> $2,988 checking)"),
        "",
        "ROMAN",
        "June first rent in full on the first of the month, Ray, one thousand one hundred flat, dropping my checking honestly to two thousand nine hundred eighty-eight until early-June chairs settle next week. Happy Day One in Seattle, Priya: zero Strip subpoenas, real medical-hearing filters at one hundred forty-eight thousand dollars, and keep your new employer one hundred percent clear of my screen. Just give us three minutes strictly on public records: how does Day One feel in real rain, and Marcus, quit tapping that white paper like a judge and read Priya and me what Grant Halstead just dropped in Brussels using my own Creative Commons license.",
        "",
        "RAY MENDOZA",
        "Logged clean on June first, kid. Four months left until October first, zero late checks in twelve years, and still zero lenses inside my brick.",
        "",
        "Priya smiles tiredly from her compact Seattle conference booth, plain coffee mug resting beside an acoustic DSP manual.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Orientation badge works, nobody mentioned engagement weights once all morning, and my forty-percent pay cut bought me a quiet desk overlooking Elliott Bay rain, Roman. Zero chance I drag this team into anyone's legal war, so keep me strictly on public-record math on my own lunch breaks. "
        + sc("W", "person_or_agent", "npc_priya_subramanian", 25, {"location": "seattle_medical_acoustics_office", "emotional": "grounded_new_start_pride", "role": "senior_embedded_dsp_engineer_seattle"}, "Priya begins her $148,000 Seattle medical-acoustics role on June 1 with strict employer separation"),
        "",
        "MARCUS",
        "Glad somebody in this circle has a calm Tuesday, Priya! Now listen to Grant Halstead's brand-new Brussels policy paper circulated to European Commission staff at eight a.m. Eastern: 'Open-Source Empathy at Scale.' Halstead literally pasted Roman's own Creative Commons public-domain attribution notice onto page one to tell Brussels regulators that Harborline AI is a free community-access extension of Roman Halek's own Scottsdale workshop! "
        + sc("W", "object", "obj_halstead_brussels_whitepaper", 25, {"spatial_location": "brussels_eu_commission_and_scottsdale_counter", "functional_or_digital_state": "icpa_whitepaper_citing_romans_creative_commons_license_as_harborline_shield"}, "Grant Halstead publishes a Brussels white paper weaponizing Roman's Creative Commons license as Harborline's regulatory shield"),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Oh, that is wickedly smart, Roman. Halstead knows your own April sixteenth testimony said 'regulate hidden brokerage and billing traps, not free adult speech.' So he holds up your free guide like a shield while burying Dennis's 'hl-peak-zero-two' eighteen-percent affiliate trigger ten layers deep! Tell Miriam Cho to put our public audio-cadence memo next to Dennis's redirect trace before Brussels buys Halstead's framing. Gotta run to lab safety check; stay solvent down there.",
        "",
        "Priya clicks off cleanly. Marcus exhales dryly over Ray's cedar counter.",
        "",
        "MARCUS",
        "Twenty-nine eighty-eight in checking, Halstead using your own free syllabus in Europe, and Alicia Ortiz's twenty-six-thousand-four-hundred-dollar escrow clock ticking toward August fifteenth. Welcome to June, Roman.",
    ])
    b261 = {
        "turn_metadata": {
            "beat_id": 261,
            "scene_title": "June First Rent & Seattle Rain",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-06-01T16:30:00Z",
            "in_world_day_label": "Tuesday, Jun 1, 2027 - 9:30 AM MST / 12:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 22 hours 20 minutes",
            "calendar_check": "Advances monotonically +2d22h20m from Beat 260 (2027-05-29T18:10Z -> 2027-06-01T16:30Z = Tue Jun 1, 9:30 AM MST).",
            "why_cut_here": "Cuts right after Roman pays June 1 rent ($2,988 checking), Priya settles honestly into Day One in Seattle, and Marcus reveals Halstead's Brussels white paper weaponizing Roman's own Creative Commons license.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clean June 1 books and grounded clarity on Priya's Seattle start; Halstead wants Brussels to view Harborline as Roman's own open-source legacy.",
                    "what_if_they_fail": "Brussels buys Halstead's open-source framing and lets `hl-peak-02` run unchecked across Europe.",
                    "why_now": "June 1 marks both monthly studio rent and Priya's first day in Seattle, coinciding with Halstead's Brussels policy drop.",
                },
                "value_charge_flip": "open_source_shield: moral_triumph -> weaponized_by_k_street",
                "active_opposition_and_clock": "Grant Halstead's Brussels white paper + $2,988 thin checking + August 15 $26,400 ROFR clock + July 1 Hannah fellowship deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Grant Halstead uses Roman's own Creative Commons release and April 16 testimony to wrap Harborline AI in open-source virtue before Brussels regulators. SHOULD: Open sharing of honest craft must not become a legal fig leaf for undisclosed 2:00 AM affiliate brokerage.",
            "pressure_and_dilemma": "Rebut Halstead's Brussels white paper on strictly public technical proof without retracting the Creative Commons license or dragging Priya's new Seattle job into the fight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Halstead's Brussels white paper puts Harborline squarely in front of the exact European Commission desks Hannah is monitoring from West 23rd."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Halstead's 'Open-Source Empathy at Scale' white paper turns Roman's own Creative Commons license into Harborline's Brussels defense."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "June 1 rent clears ($2,988 checking) with four months remaining on Ray's October 1 retirement clock."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits at $2,988 after paying Ray's $1,100 June 1 rent", "Priya started cleanly at her $148k Seattle medical-acoustics job", "Grant Halstead published a Brussels white paper citing Roman's Creative Commons release"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps Harborline strictly off personal calls with Hannah"],
                    "must_not_know": ["Hannah is already seeing Harborline's name pop up on Brussels DSA press schedules"],
                    "nested_tom": ["Roman knows Priya needs clean boundaries around her Seattle desk and respects them fully."],
                },
                "npc_priya_subramanian": {
                    "knows": ["She started safely at her $148k Seattle medical-acoustics firm", "Halstead cited Roman's Creative Commons release in Brussels"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet relief waking up in Seattle without Valley blacklists or lawsuits"],
                    "must_not_know": ["That Bergmann will offer Roman a $60,000 Scottsdale grant next week"],
                    "nested_tom": ["Priya knows Roman will never expose her new employer's name."],
                },
                "npc_marcus": {
                    "knows": ["Roman's checking is down to $2,988", "Halstead circulated 'Open-Source Empathy at Scale' in Brussels"],
                    "falsely_believes": ["None"],
                    "hides": ["Growing doubt that Scottsdale's $26,400 escrow can be met cleanly"],
                    "must_not_know": ["What Hannah is weighing for July 1"],
                    "nested_tom": ["Marcus knows Roman won't paywall the syllabus just to spite Halstead."],
                },
            },
            "cause_and_effect": "Dennis exposed `hl-peak-02` in Beat 260 -> Because June 1 brings both $1,100 rent ($2,988 checking) and Priya's Day One in Seattle -> Halstead strikes first in Brussels with 'Open-Source Empathy at Scale,' setting up the collision with Hannah's European reporting beat.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Offers to fly down to Phoenix or Brussels on weekends to fight Harborline.",
                    "original_chosen_reaction": "Celebrates her quiet rainy Seattle desk, draws a firm boundary keeping her new employer completely off any legal docket, and gives one crisp lunch-break technical insight.",
                    "new_light_reframe": "Preserves her hard-earned realistic Season 4 outcome without turning her into an unrealistically available sidekick.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('forty-percent pay cut bought me a quiet desk overlooking Elliott Bay rain', 'strictly on public-record math on my own lunch breaks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Dry ironic recognition of Halstead's chess move; zero temptation to pull back the free syllabus.",
                    "whole_life_pressure": "Checking $2,988; June 12 Phoenix visit with Hannah in 11 days; Alicia Ortiz's August 15 cutoff.",
                    "sensory_perceptions": {"sight": "Rainy Seattle glass contrasting with harsh Arizona sun across his laptop screen.", "hearing": "Ray logging the rent check beside Marcus's sharp exhale.", "touch_and_kinesthetics": "Plain spiral notebook warm under his left wrist.", "smell": "Fresh dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 227 giving his bright-line testimony in FTC Room 432."],
                    "emotions": {"surface_emotion": "dry_unsentimental_focus", "hidden_underlying_emotion": "warm_satisfaction_seeing_priya_settled_in_seattle"},
                    "needs": ["Keep Saturday's call with Hannah clean under the Daylight Pact and review Miriam's response to Halstead's white paper"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical relief at finally doing clean engineering work.",
                    "whole_life_pressure": "10:00 AM lab safety orientation and unpacking her Seattle apartment after work.",
                    "sensory_perceptions": {"sight": "Gray Elliott Bay mist outside clean lab glass.", "hearing": "Marcus reading Halstead's title aloud.", "touch_and_kinesthetics": "New employee lanyard light against her sweater.", "smell": "Fresh office paint and rain.", "taste": "Hot tea."},
                    "triggered_memories": ["Beat 187 staring at Alder's zero-severance termination email."],
                    "emotions": {"surface_emotion": "grounded_new_start_pride", "hidden_underlying_emotion": "protective_watchfulness_for_roman_and_maya"},
                    "needs": ["Keep her new job spotless while offering strictly public-record insight when asked"],
                    "intentions": "Log off cleanly and attend lab safety orientation.",
                    "internal_monologue": "Forty percent less pay, zero lobbyists breathing down my neck. Still, Halstead quoting Roman's own license in Brussels is nasty work.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharpening investigative antennae as Brussels sends its Q3 systemic-risk calendar.",
                    "whole_life_pressure": "29 days left under Claire's 30% Q2 budget cut; weighing July 1 fellowship offer.",
                    "sensory_perceptions": {"sight": "European Commission DG CONNECT press bulletin naming 'Harborline AI' on her monitor.", "hearing": "West 23rd Street phones ringing.", "touch_and_kinesthetics": "Felt-tip pen frozen mid-note.", "smell": "Stale newsroom coffee.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 256 noticing how quiet Roman went after his Sunday 2:30 PM Sunnyvale call."],
                    "emotions": {"surface_emotion": "cool_reporter_recognition", "hidden_underlying_emotion": "dread_that_the_editorial_wall_is_waking_back_up"},
                    "needs": ["Verify whether Harborline AI is truly Europe's lead autumn DSA test before Saturday's call with Roman"],
                    "intentions": "Read public Brussels Commission press bulletins without crossing any conflict boundary.",
                    "internal_monologue": "Harborline AI, Zurich, citing an open-source Scottsdale workshop syllabus in Brussels. Damn it, Roman, not seven days before June twelfth.",
                    "offscreen_activity": "Reads the European Commission public briefing note citing Harborline AI and Halstead's white paper from her West 23rd Street desk.",
                },
            ],
        },
        "screenplay_beat": {"script": s261},
        "player_handoff": {
            "active_dilemma": "June 1 rent cleared ($2,988 checking), Priya settled cleanly into Seattle, and Grant Halstead just dropped a Brussels white paper weaponizing your own Creative Commons license. Now Saturday June 5 brings your personal call with Hannah seven days before her June 12 Phoenix arrival.",
            "prompt": "Take Saturday's off-docket phone call with Hannah without breaching your standing firewall, even when she senses Harborline AI colliding with her Brussels beat seven days before June 12.",
        },
    }
    beats.append((p261, b261))

    # =========================================================================
    # BEAT 262: Twenty-Five Days to June Thirtieth
    # (Sat Jun 5, 2027, 12:45 PM MST / 3:45 PM EDT / 19:45 UTC - Roman's Phoenix Kitchen / Phone)
    # =========================================================================
    p262 = (
        "Four days, three hours, and fifteen minutes later at Saturday, June 5, 2027 at 12:45 PM MST (3:45 PM EDT, 19:45 UTC), warm June sun stripes my plain Phoenix kitchen oak as I put Hannah onto speaker strictly for an off-docket weekend check-in seven days before her June twelfth Sky Harbor arrival. "
        "Two minutes into ordinary Brooklyn chatter about Franklin Avenue groceries and her economy flight confirmation, she casually mentions that Claire Bennett's thirty-percent Q-two travel cut expires in twenty-five days and that Brussels European Commission briefings just floated an open-source free AI companion case for autumn. "
        "The second I go half a beat too carefully quiet rather than stepping anywhere near Harborline AI's name under our standing firewall, Hannah catches the silence straight across two thousand four hundred miles. "
        "Instead of pretending I didn't freeze or breaking Arthur Glick's wall, I meet her sharp edge head-on: "
        "\"I am not saying a single company name, witness detail, or legal fact on this line, Hannah, because both of us know what happens to your masthead if we blur that seam. "
        "Just do not ask me to lie to your face and pretend I went quiet because the Phoenix air conditioning kicked on. "
        "June twelfth is still circled in black ink on my wall calendar, your closet shelf and dresser drawer are already cleared, and I am not letting Washington or Zurich steal our quarterly week before your plane even leaves LaGuardia. "
        "Now go ahead and yell at me straight if you want to, because twenty-five days until July first is heavy enough without polite static between us.\""
    )
    s262 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon glare crosses plain oak and a wall calendar circled on June 12. HANNAH (V.O.) cuts sharp across speakerphone from Crown Heights.",
        "",
        "ROMAN",
        "I am not saying a single company name, witness detail, or legal fact on this line, Hannah, because both of us know what happens to your masthead if we blur that seam. Just do not ask me to lie to your face and pretend I went quiet because the Phoenix air conditioning kicked on. June twelfth is still circled in black ink on my wall calendar, your closet shelf and dresser drawer are already cleared, and I am not letting Washington or Zurich steal our quarterly week before your plane even leaves LaGuardia. Now go ahead and yell at me straight if you want to, because twenty-five days until July first is heavy enough without polite static between us.",
        "",
        "A ceramic mug sets down hard on Brooklyn butcher block before Hannah snaps straight through the speaker.",
        "",
        "HANNAH (V.O.)",
        "You have got to be kidding me, Roman! We got exactly twenty-one days of peacetime! Twenty-one days! I pull up the European Commission's public autumn systemic-risk preview on Thursday, see a Zurich AI startup waving an 'open-source Scottsdale communication syllabus' in Brussels, and the second I mention Europe you go dead silent like Arthur Glick is hiding in your pantry! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "composed_post_deadline_focus -> sharp_frustrated_candor"}, "Hannah snaps genuinely over the transatlantic wall threatening to wake up seven days before June 12"),
        "",
        "HANNAH (V.O.)",
        "And do not sound calm and patient while I am mad, Halek, because that makes me want to throw my phone down Franklin Avenue! Look at the calendar: Claire's thirty-percent Q-two travel cut finally ends June thirtieth, and July first I have to tell her yes or no on an autumn New York-Brussels fellowship! If I say yes and Europe opens a live docket right on top of your free library pages, we don't just put the firewall back up across two cities; we put it across the Atlantic Ocean!",
        "",
        "Three taut seconds of Brooklyn street traffic hiss across the line before Hannah's tone steadies into fierce, unsparing honesty.",
        "",
        "HANNAH (V.O.)",
        "Hear me plain, Roman, zero editing for anybody's feelings: I am NOT telling Claire no just to keep our calendar convenient, and I sure as hell am NOT asking you to shut your mouth in Phoenix to keep my fellowship easy. That would break the exact pact we signed in ink on May fifteenth. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "pre_july_1_brussels_collision_straining_peacetime_cadence_ahead_of_june_12"}, "Harborline's Brussels preview tests the peacetime Daylight Pact seven days before Hannah flies to Phoenix", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "HANNAH (V.O.)",
        "Here is our rule for next Saturday, June twelfth: Claire hasn't assigned any formal autumn docket yet, Arthur already logged my Phoenix personal week clean, and neither of us breathes a single word about Zurich, Brussels, or Scottsdale lawyers from Saturday afternoon through Friday morning. Pick me up at Terminal Four at four-thirty, let me see my cleared dresser drawer, and give me six real ordinary days before July first decides our autumn. Deal?",
    ])
    b262 = {
        "turn_metadata": {
            "beat_id": 262,
            "scene_title": "Twenty-Five Days to June Thirtieth",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-06-05T19:45:00Z",
            "in_world_day_label": "Saturday, Jun 5, 2027 - 12:45 PM MST / 3:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 3 hours 15 minutes",
            "calendar_check": "Advances monotonically +4d3h15m from Beat 261 (2027-06-01T16:30Z -> 2027-06-05T19:45Z = Sat Jun 5, 12:45 PM MST / 3:45 PM EDT).",
            "why_cut_here": "Cuts right after Hannah vents genuine anger at the firewall threatening to cross the Atlantic after only 21 days of peacetime, yet reaffirms their pact and locks six work-free days starting June 12.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants genuine unvarnished honesty from Roman without polite silence; Roman wants to keep Arthur's firewall spotless while protecting their inked June 12 Phoenix week.",
                    "what_if_they_fail": "Resentment over constant institutional walls poisons their hard-won peacetime cadence before July 1 even arrives.",
                    "why_now": "Hannah just spotted the public European Commission preview naming an open-source Scottsdale syllabus 7 days before flying to Phoenix.",
                },
                "value_charge_flip": "peacetime_trust: fragile_calm -> bruised_but_unbroken_resolve",
                "active_opposition_and_clock": "25 days until June 30 Q2 budget cut ends & July 1 Brussels fellowship decision + 7 days until June 12 Phoenix arrival.",
                "someone_behaves_badly": "Hannah slams her mug onto Brooklyn butcher block and snaps sharply at Roman for sounding calm and patient while she is genuinely furious about another looming firewall.",
            },
            "core_problem": "IS: Even in peacetime, Roman's open-source Scottsdale craft and Hannah's transatlantic investigative beat keep colliding on the exact same dockets. SHOULD: Neither adult can ask the other to shrink their work, yet holding a transatlantic firewall costs real emotional blood.",
            "pressure_and_dilemma": "Keep the wall spotless without turning emotionally guarded, and claim six real ordinary days starting June 12 knowing July 1 may put an ocean and an editorial wall back between them.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Tested sharply as Hannah clocks the Brussels preview; both honor zero leaks and reaffirm neither shrinks their craft."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Halstead's Brussels white paper already triggered public European Commission previews seen independently by Hannah's Manhattan desk."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "July 1 fellowship deadline now stares directly at a potential transatlantic editorial wall."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah independently spotted public European Commission previews citing an open-source Scottsdale syllabus", "Hannah will not decline Brussels out of convenience", "June 12 through Friday morning is locked work-free under Arthur's pre-logged sheet"],
                    "falsely_believes": ["None"],
                    "hides": ["All details of Dennis's `hl-peak-02` trace and Lukas Bergmann's May 20 call (strictly per firewall)"],
                    "must_not_know": ["Exact internal conversations Claire is having with Pacific Monthly's board about Q3 Brussels funding"],
                    "nested_tom": ["Roman hears how tired Hannah is of polite distance and respects her blunt fire."],
                },
                "npc_hannah": {
                    "knows": ["European Commission public preview flagged a Zurich free AI companion referencing a Scottsdale syllabus", "Roman honored the firewall cleanly without leaking a single fact", "June 12 Phoenix personal week is pre-logged cleanly with Arthur"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine dread that saying yes on July 1 could stretch their peacetime cadence to its hardest limit yet"],
                    "must_not_know": ["Dennis's `hl-peak-02` 18% affiliate trace or Bergmann's May 20 call"],
                    "nested_tom": ["Hannah knows Roman would never ask her to turn down Brussels, which is both why she loves him and why it hurts."],
                },
            },
            "cause_and_effect": "Halstead published his Brussels white paper citing Roman's syllabus in Beat 261 -> Because Hannah independently sees the European Commission preview on West 23rd -> Real friction erupts on Saturday's call, forcing both to protect their inked June 12 ordinary week wide awake.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Sweetly reassures Roman that love conquers all distance and firewalls.",
                    "original_chosen_reaction": "Slams her mug down, snaps at Roman's calm tone ('twenty-one days of peacetime!'), refuses to shrink Brussels, and lays down a fierce six-day work-free perimeter for June 12.",
                    "new_light_reframe": "Keeps their relationship grounded in real adult cost rather than glossy romance.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('like Arthur Glick is hiding in your pantry', 'throw my phone down Franklin Avenue', 'six real ordinary days').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Vegas reflex to smooth tension dies cleanly; he stays steady and lets her anger land without flinching.",
                    "whole_life_pressure": "Checking $2,988; early-June workshop net due next Friday; Alicia Ortiz's August 15 $26,400 cutoff.",
                    "sensory_perceptions": {"sight": "June 12 circled in black ink beside his cleared hallway closet.", "hearing": "Hannah's ceramic mug striking Brooklyn wood across speakerphone.", "touch_and_kinesthetics": "Warm oak under his ringless left hand.", "smell": "Dry desert afternoon air.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 139 telling Hannah across a Greenpoint bistro table to throw her real anger onto the wood instead of going cold."],
                    "emotions": {"surface_emotion": "steady_unflinching_presence", "hidden_underlying_emotion": "sharp_ache_watching_her_carry_the_atlantic_weight"},
                    "needs": ["Keep every firewall line spotless and claim June 12 cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Burnout from six months of walls colliding with fierce devotion to her craft and to Roman.",
                    "whole_life_pressure": "25 days left on Q2 30% cut; July 1 fellowship deadline; Saturday June 12 economy flight.",
                    "sensory_perceptions": {"sight": "Half-packed weekender bag beside her butcher block.", "hearing": "Roman's steady voice refusing to lie.", "touch_and_kinesthetics": "Warm ceramic mug rim under her thumb.", "smell": "Brooklyn coffee and spring rain.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 252 sliding her spare brass key across butcher block."],
                    "emotions": {"surface_emotion": "sharp_frustrated_candor", "hidden_underlying_emotion": "deep_relief_that_roman_never_asks_her_to_shrink"},
                    "needs": ["Finish next week's Manhattan drafts cleanly and get on that Saturday plane to Phoenix"],
                    "intentions": "Close her Brussels tab for the weekend and pack for Phoenix.",
                    "internal_monologue": "Twenty-one days of peacetime and Zurich is already knocking. Fine. Six real ordinary days in Phoenix first, then July first can have its turn.",
                    "offscreen_activity": "Logs her June 12-18 Phoenix personal trip cleanly on Arthur Glick's desk calendar before shutting her laptop for Saturday afternoon.",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Strategic certainty that solving Roman's Scottsdale lease pressure proves Harborline's good faith.",
                    "whole_life_pressure": "Preparing a formal Tuesday stewardship-grant proposal after learning about Ray Mendoza's October 1 lease buyout via public Maricopa filings.",
                    "sensory_perceptions": {"sight": "Draft $60,000 community stewardship term sheet on his Zurich desk.", "hearing": "Maren Lindner reviewing the non-exclusive wording.", "touch_and_kinesthetics": "Cool aluminum laptop edge.", "smell": "Swiss espresso.", "taste": "Dark espresso."},
                    "triggered_memories": ["Beat 258 hearing Roman ask directly how Harborline pays its compute bill."],
                    "emotions": {"surface_emotion": "confident_philanthropic_pragmatism", "hidden_underlying_emotion": "ambition_to_bring_roman_onto_harborlines_advisory_board"},
                    "needs": ["Convince Roman to join Harborline's External Human-Craft Advisory Board before Brussels escalates"],
                    "intentions": "Email Miriam Cho requesting a formal Tuesday morning recorded video meeting without Grant Halstead.",
                    "internal_monologue": "Sixty thousand dollars saves his coffee shop without a single camera or logo on the brick. Even Roman Halek has to look twice at clean math.",
                    "offscreen_activity": "Drafts a $60,000 Non-Exclusive Community Stewardship Grant term sheet with Maren Lindner and requests a recorded Tuesday morning meeting with Roman and Miriam Cho.",
                },
            ],
        },
        "screenplay_beat": {"script": s262},
        "player_handoff": {
            "active_dilemma": "Hannah called out the looming transatlantic collision with fierce honesty and locked six work-free days starting June 12. Now Tuesday morning June 8 brings an unexpected recorded video request from Dr. Lukas Bergmann and Maren Lindner, explicitly without Grant Halstead.",
            "prompt": "Meet Dr. Lukas Bergmann and Maren Lindner on Tuesday June 8 with Miriam Cho on your recorded line to hear the smartest, hardest-to-refuse temptation of the entire series.",
        },
    }
    beats.append((p262, b262))

    # =========================================================================
    # BEAT 263: The Sixty-Thousand-Dollar Grant
    # (Tue Jun 8, 2027, 11:20 AM MST / 8:20 PM CEST / 18:20 UTC - Scottsdale Roastery Studio / Video)
    # =========================================================================
    p263 = (
        "Two days, twenty-two hours, and thirty-five minutes later at Tuesday, June 8, 2027 at 11:20 AM MST (2:20 PM EDT, 8:20 PM CEST, 18:20 UTC), I sit at Ray's quiet back cedar table with Miriam Cho live on my recorded bridge opposite Dr. Lukas Bergmann and Maren Lindner in Zurich, with Grant Halstead conspicuously absent from the room. "
        "Ten minutes ago Bergmann's Swiss counsel emailed Miriam a clean three-page draft titled 'Non-Exclusive Community Stewardship Grant' offering sixty thousand dollars straight to an independent Scottsdale tenant trust to cover Alicia Ortiz's exact twenty-six-thousand-four-hundred-dollar escrow plus two years of market rent differential, with zero cameras, zero Harborline logo on Ray's brick, and zero gag clause, paired with one seat on Harborline's External Human-Craft Advisory Board. "
        "Setting Dennis's printed `hl-peak-zero-two` redirect trace face-down beside my laptop for the moment so I hear both of them completely unguarded first, I look straight into Bergmann's calm lenses: "
        "\"Notice who you left off this call, Doctor Bergmann: Grant Halstead, the exact man who just pasted my free syllabus onto a Brussels policy paper last Tuesday. "
        "And notice how accurately your Zurich desk somehow knew Alicia Ortiz's twenty-six-thousand-four-hundred-dollar escrow figure on a strip-mall coffee roaster in Arizona. "
        "Skip the flattering philanthropy prose and give Ms. Cho and me the whole truth on tape right now: sixty thousand dollars with zero cameras, zero logos, and zero gag clause is the smartest offer anyone has laid in front of me since October. "
        "Tell me plainly what you actually want from my name on your External Human-Craft Advisory Board, and Ms. Lindner, tell me why you look like you drafted paragraph four yourself.\""
    )
    s263 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun slants across Roman's laptop and a printed $60,000 grant draft. On screen: LUKAS BERGMANN and MAREN LINDNER in Zurich beside MIRIAM CHO (V.O.) on speaker.",
        "",
        "ROMAN",
        "Notice who you left off this call, Doctor Bergmann: Grant Halstead, the exact man who just pasted my free syllabus onto a Brussels policy paper last Tuesday. And notice how accurately your Zurich desk somehow knew Alicia Ortiz's twenty-six-thousand-four-hundred-dollar escrow figure on a strip-mall coffee roaster in Arizona. Skip the flattering philanthropy prose and give Ms. Cho and me the whole truth on tape right now: sixty thousand dollars with zero cameras, zero logos, and zero gag clause is the smartest offer anyone has laid in front of me since October. Tell me plainly what you actually want from my name on your External Human-Craft Advisory Board, and Ms. Lindner, tell me why you look like you drafted paragraph four yourself.",
        "",
        "Lukas Bergmann folds his hands cleanly over his wool cuff, utterly candid and sharp.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "Your Scottsdale landlord's commercial listing is public broker sheet data, Mr. Halek, and I left Grant Halstead off this call because I am tired of Washington lobbyists turning human connection into partisan trench warfare. Here is the exact trade, zero hidden ink: sixty thousand dollars wired unconditionally into a Scottsdale mutual-benefit trust keeps Ray Mendoza's twelve chairs alive under Luis Herrera's roaster for two full years without touching your two-seventy-five chair fee. In return, you sit on our four-person External Human-Craft Advisory Board with full public veto authority to audit our prompt design and publish any critique you want. "
        + sc("W", "object", "obj_harborline_60k_grant", 50, {"spatial_location": "miriam_cho_inbox_and_scottsdale_table", "functional_or_digital_state": "offered_60000_non_exclusive_community_stewardship_grant_tied_to_advisory_board_seat"}, "Lukas Bergmann offers Roman a $60,000 Scottsdale stewardship grant tied to Harborline's External Advisory Board"),
        "",
        "Maren Lindner leans straight into the Zurich webcam, dropping every trace of polished reserve.",
        "",
        "MAREN LINDNER (ON SCREEN)",
        "I wrote paragraph four myself, Mr. Halek, because I read your attorney's warning about two a.m. sponsor links three weeks ago and ran an internal audit myself! Our Series B growth investors want aggressive late-night partner triggers kept running; I want them stripped out before Europe hits us with an Article Twenty-Five order! If you sit on our external audit board holding public critique rights, you give me the exact institutional hammer inside Zurich to kill those late-night affiliate pushes for good! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "measured_legal_sincerity -> urgent_internal_reformer_candor", "knowledge_gained": "admits_internal_battle_against_series_b_investors_over_late_night_sponsor_triggers"}, "Maren Lindner candidly reveals her internal fight against Series B investors over Harborline's late-night sponsor triggers"),
        "",
        "MIRIAM CHO (V.O.)",
        "Stop and read the real price tag underneath Ms. Lindner's sincerity, Roman: the second your name sits on Harborline AI's advisory masthead AND your Scottsdale co-op cashes sixty thousand dollars of Harborline's Series B wire, Grant Halstead walks into Hendrik Vermeulen's Brussels office waving your endorsement as proof free adaptive AI is self-regulated! "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "bergmann_60k_grant_tests_roman_moral_line_against_scottsdale_escrow_survival"}, "Harborline's $60,000 no-gag grant creates Season 5's sharpest two-horned temptation", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah", "npc_lukas_bergmann", "npc_maren_lindner"]),
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "Think like an adult, Roman, not a martyr. Take seventy-two hours, show the sheet to Ray, Marcus, Kyle, and Carl, and ask them whether watching a luxury pilates chain take your coffee shop on October first saves a single lonely man in Europe.",
    ])
    b263 = {
        "turn_metadata": {
            "beat_id": 263,
            "scene_title": "The Sixty-Thousand-Dollar Grant",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-06-08T18:20:00Z",
            "in_world_day_label": "Tuesday, Jun 8, 2027 - 11:20 AM MST / 8:20 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 22 hours 35 minutes",
            "calendar_check": "Advances monotonically +2d22h35m from Beat 262 (2027-06-05T19:45Z -> 2027-06-08T18:20Z = Tue Jun 8, 11:20 AM MST / 8:20 PM CEST).",
            "why_cut_here": "Cuts right as Bergmann puts a genuinely seductive $60,000 zero-gag stewardship grant on the table, Maren Lindner pleads sincerely for Roman's help killing late-night affiliate triggers from inside, and Miriam names the brutal Brussels endorsement trap.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bergmann wants Roman's advisory name and Lindner sincerely wants an internal ally against Series B investors; Roman wants to save twelve chairs without selling his independence to Harborline.",
                    "what_if_they_fail": "Taking the $60k lets Halstead weaponize Roman's name in Brussels; refusing leaves Scottsdale $26,400 short against a luxury pilates chain.",
                    "why_now": "Bergmann gives Roman 72 hours (to Friday June 11) right before Hannah arrives Saturday June 12.",
                },
                "value_charge_flip": "temptation_level: crude_cash_bribes -> genuinely_noble_sounding_compromise",
                "active_opposition_and_clock": "72-hour grant window (expires Fri Jun 11) + August 15 $26,400 ROFR cutoff + Harborline Series B pressure.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Harborline's $60,000 grant carries zero logos, zero cameras, zero gag clause, saves Ray's storefront for two years, and even offers Maren Lindner an internal reform lever, yet cashing it turns Roman into Halstead's living exhibit in Brussels. SHOULD: Remember Jonah Beckwith's $120,000 Alder advisory seat; taking money from the funnel you are supposed to audit destroys independence regardless of good intentions.",
            "pressure_and_dilemma": "Either accept $60,000 to save Ray's brick and try reforming Harborline from inside alongside Maren Lindner, or refuse cleanly and force twelve working men to face brutal real-estate math on their own.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero word of Bergmann's $60k offer crosses toward Hannah's desk ahead of Saturday June 12."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Bergmann tries co-opting Roman cleanly while Maren admits Series B investors are defending late-night sponsor triggers."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "The $60,000 grant targets Alicia Ortiz's exact $26,400 escrow and two years of Scottsdale market rent."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Bergmann offered a $60,000 zero-gag, zero-logo community grant tied to an External Advisory Board seat", "Maren Lindner sincerely wants help fighting Series B investors over late-night affiliate triggers", "Miriam warned Halstead will immediately wave Roman's advisory seat in Brussels"],
                    "falsely_believes": ["None"],
                    "hides": ["Did not reveal Dennis's `hl-peak-02` public header proof yet, saving it until he talks to his Scottsdale circle"],
                    "must_not_know": ["That Bergmann will ultimately side with Series B investors over Maren Lindner later in June"],
                    "nested_tom": ["Roman hears the chilling echo of Jonah Beckwith taking $120k to 'reform Alder from the inside.'"],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Roman has 72 hours to show the grant to Ray, Marcus, Kyle, and Carl", "Miriam Cho immediately identified the Brussels optics leverage"],
                    "falsely_believes": ["Seeing $26,400 solved cleanly will make Marcus and Ray push Roman to say yes"],
                    "hides": ["Series B lead partners explicitly conditioned Harborline's U.S. July 15 expansion on keeping `hl-peak-02` live"],
                    "must_not_know": ["Dennis and Maya already captured signed `hl-peak-02` HTTP redirect proof"],
                    "nested_tom": ["Bergmann thinks Roman's loyalty to Ray Mendoza will finally bend his purism."],
                },
                "npc_maren_lindner": {
                    "knows": ["Internal audit confirmed aggressive late-night sponsor nudges", "Roman did not dismiss her sincerity"],
                    "falsely_believes": ["Bringing Roman onto the external audit board would genuinely force Bergmann to kill late-night affiliate triggers"],
                    "hides": ["How close she already is to resigning if Series B investors overrule her DSA compliance memo"],
                    "must_not_know": ["Dennis already holds external European client-side proof of `hl-peak-02`"],
                    "nested_tom": ["Lindner hopes Roman sees she is fighting the exact same machine from inside Zurich."],
                },
            },
            "cause_and_effect": "Alicia Ortiz's $26,400 escrow crunch in Beat 259 went public on commercial broker sheets -> Because Bergmann offers a $60,000 zero-gag stewardship grant backed by Maren Lindner's sincere plea -> Roman faces Season 5's hardest mirror of Jonah Beckwith's old compromise and must lay the full offer transparently before his Scottsdale circle.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Secretly sneers behind Bergmann's back like a cartoon corporate henchman.",
                    "original_chosen_reaction": "Breaks corporate polish to tell Roman the honest truth: she already ran an internal audit, hates the late-night affiliate pushes, and genuinely wants Roman's veto power to beat her own Series B investors.",
                    "new_light_reframe": "Makes saying 'no' genuinely painful and morally complex, echoing Jonah Beckwith's Season 3 tragedy.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('I wrote paragraph four myself', 'institutional hammer inside Zurich').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant sharp memory of Jonah Beckwith explaining in freezing Brooklyn wind why he took $120k from Alder to 'keep engineers from optimizing blind.'",
                    "whole_life_pressure": "Checking $2,988; 72-hour window expires Friday June 11, one day before Hannah lands at Sky Harbor.",
                    "sensory_perceptions": {"sight": "Clean three-page $60,000 grant sitting inches from Dennis's face-down `hl-peak-02` trace.", "hearing": "Maren Lindner's genuine urgency over Zurich audio.", "touch_and_kinesthetics": "Cool paper edge under his fingertips.", "smell": "Roasted coffee.", "taste": "Dry mouth from black coffee."},
                    "triggered_memories": ["Beat 142 listening to Jonah Beckwith justify Seat Four on Alder's advisory board on Williamsburg Pier."],
                    "emotions": {"surface_emotion": "grave_measured_stillness", "hidden_underlying_emotion": "unmistakable_recognition_of_the_jonah_beckwith_trap"},
                    "needs": ["Put the full $60,000 offer transparently before Ray, Marcus, Luis, Kyle, Evan, and Carl on Friday without hiding a single dollar"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely believes pragmatic compromise beats losing a beloved neighborhood shop.",
                    "whole_life_pressure": "Series B investor board call next Monday demanding U.S. launch readiness by July 15.",
                    "sensory_perceptions": {"sight": "Roman's unblinking composure on screen.", "hearing": "Miriam naming Brussels immediately.", "touch_and_kinesthetics": "Warm wool cuff resting on birch desk.", "smell": "Zurich evening rain.", "taste": "Mineral water."},
                    "triggered_memories": ["Watching Maren argue for an hour yesterday to put public critique rights into paragraph four."],
                    "emotions": {"surface_emotion": "composed_persuasive_candor", "hidden_underlying_emotion": "genuine_uncertainty_whether_roman_will_bend"},
                    "needs": ["Wait 72 hours for Scottsdale's answer while keeping Series B partners quiet"],
                    "intentions": "Send clean unsigned trust template to Miriam Cho's office for review.",
                    "internal_monologue": "His lawyer sees the Brussels optics cleanly. Still, let Marcus and Ray stare at sixty thousand dollars cash for three days and see what wins.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Sincere belief that internal institutional reform can still save Harborline's core mission.",
                    "whole_life_pressure": "Drafting a late-June DSA compliance memo while Series B partners push U.S. expansion.",
                    "sensory_perceptions": {"sight": "Paragraph four highlighted on her printed copy.", "hearing": "Roman catching why she drafted it himself.", "touch_and_kinesthetics": "Pen resting tight between two fingers.", "smell": "Mint tea.", "taste": "Mint tea."},
                    "triggered_memories": ["Joining Harborline believing free AI would put $1,400 clubs out of business cleanly."],
                    "emotions": {"surface_emotion": "urgent_internal_reformer_candor", "hidden_underlying_emotion": "fear_that_without_roman_investors_will_overrule_her"},
                    "needs": ["Hope Roman steps onto the audit board or forces Zurich's hand cleanly"],
                    "intentions": "Keep pressing Lukas internally to cap late-night affiliate triggers regardless of Roman's answer.",
                    "internal_monologue": "If Roman says no, I am standing alone against Menlo Park's Series B lead partners next week.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Steady working-man calm preparing wholesale transitions for Luis.",
                    "whole_life_pressure": "Hauling June coffee orders while protecting his right knee.",
                    "sensory_perceptions": {"sight": "Burlap sacks stacked along the unlocked back door.", "hearing": "Roaster drum turning evenly.", "touch_and_kinesthetics": "Canvas apron straps on his shoulders.", "smell": "Guatemalan dark roast.", "taste": "Black drip."},
                    "triggered_memories": ["Beat 93 refusing Rafael Solis's five-year sweetheart lease."],
                    "emotions": {"surface_emotion": "unhurried_dignity", "hidden_underlying_emotion": "curiosity_about_what_zurich_just_put_on_paper"},
                    "needs": ["Hear Roman's full honest briefing Friday morning with the whole circle present"],
                    "intentions": "Keep twelve chairs ready for Friday's circle meeting.",
                    "internal_monologue": "Whatever Zurich offered, Roman won't hide a page from us. Let's see the ink Friday.",
                    "offscreen_activity": "Balances June wholesale accounts with Luis Herrera and sets twelve chairs straight for Friday's meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s263},
        "player_handoff": {
            "active_dilemma": "Dr. Lukas Bergmann just offered $60,000 with zero cameras, zero logos, and zero gag clause to cover Alicia Ortiz's $26,400 escrow and two years of rent if you join Harborline's External Advisory Board, and Maren Lindner sincerely begs for your help fighting Series B investors from inside, while Miriam warns Grant Halstead will immediately wave your name in Brussels.",
            "prompt": "Reconcile early-June workshop net on Friday June 11, lay Bergmann's $60,000 offer transparently before Ray, Marcus, Luis, Kyle, Evan, and Carl, and lock the Scottsdale co-op's real path ahead of August 15.",
        },
    }
    beats.append((p263, b263))

    # =========================================================================
    # BEAT 264: Co-Op Charter & The Refusal
    # (Fri Jun 11, 2027, 10:40 AM MST / 1:40 PM EDT / 17:40 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p264 = (
        "Two days, twenty-three hours, and twenty minutes later at Friday, June 11, 2027 at 10:40 AM MST (1:40 PM EDT, 17:40 UTC), twenty-four hours before Hannah lands at Sky Harbor for our inked June twelfth week, early-June twelve-chair workshop net clears eight hundred ninety dollars honestly after Marcus's split and utilities, and I pay one hundred forty-eight dollars to file plain Arizona mutual-benefit co-op exploration articles with a neighborhood legal clinic, lifting my checking balance cleanly from two thousand nine hundred eighty-eight to three thousand seven hundred thirty dollars. "
        "Instead of making a solitary hero speech, I lay Dr. Lukas Bergmann's unsigned sixty-thousand-dollar stewardship grant straight onto Ray's cedar counter beside Alicia Ortiz's August fifteenth twenty-six-thousand-four-hundred-dollar escrow sheet and Dennis's printed `hl-peak-zero-two` affiliate trace in front of Ray Mendoza, Marcus, Luis Herrera, Kyle, Evan Prieto, and Carl Hendricks. "
        "Looking straight around all six men with zero persuasion tricks, I put both horns of the crucible flat on the wood: "
        "\"Early-June net cleared eight ninety minus one hundred forty-eight bucks for plain Arizona co-op clinic articles, putting my checking honestly at three thousand seven hundred thirty. "
        "Before I email Zurich at noon, read every line of Lukas Bergmann's sixty-thousand-dollar grant yourself, because I am not making a noble sacrifice behind anyone's back. "
        "Signing puts sixty grand in trust, clears Alicia Ortiz's twenty-six-thousand-four-hundred escrow, keeps Luis roasting on Ray's drum two years, and puts me on Harborline's external audit board beside a policy lawyer who genuinely wants to kill their two a.m. affiliate engine. "
        "The exact price: Grant Halstead walks straight into Brussels waving my name as proof free AI polices itself, the exact same trap Jonah Beckwith fell into at Alder for a hundred twenty grand. "
        "Speak plain right now: do we take Zurich's sixty grand, or do we refuse clean and face August fifteenth's twenty-six-thousand-four-hundred clock on our own nickel?\""
    )
    s264 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Bright June sun crosses twelve folding chairs. RAY MENDOZA, MARCUS, LUIS HERRERA, KYLE, EVAN PRIETO, and CARL HENDRICKS read Bergmann's $60,000 sheet beside Roman's $3,730 ledger. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_3730_after_890_early_june_net_minus_148_coop_clinic_filing"}, "Early-June workshop net (+$890) minus Arizona co-op clinic filing (-$148) brings Roman's checking honestly to $3,730"),
        "",
        "ROMAN",
        "Early-June net cleared eight ninety minus one hundred forty-eight bucks for plain Arizona co-op clinic articles, putting my checking honestly at three thousand seven hundred thirty. Before I email Zurich at noon, read every line of Lukas Bergmann's sixty-thousand-dollar grant yourself, because I am not making a noble sacrifice behind anyone's back. Signing puts sixty grand in trust, clears Alicia Ortiz's twenty-six-thousand-four-hundred escrow, keeps Luis roasting on Ray's drum two years, and puts me on Harborline's external audit board beside a policy lawyer who genuinely wants to kill their two a.m. affiliate engine. The exact price: Grant Halstead walks straight into Brussels waving my name as proof free AI polices itself, the exact same trap Jonah Beckwith fell into at Alder for a hundred twenty grand. Speak plain right now: do we take Zurich's sixty grand, or do we refuse clean and face August fifteenth's twenty-six-thousand-four-hundred clock on our own nickel?",
        "",
        "Marcus stares hard at the sixty-thousand-dollar sheet for four silent seconds, wrestling openly with his own spreadsheet instincts.",
        "",
        "MARCUS",
        "Just like Greg Halvorsen's forty-five-grand check in November, I am going to tell you straight: for five solid seconds I wanted to cash Zurich's wire so Luis keeps this drum and we stop sweating rent! Then I remembered Brent Gallagher waving Jonah Beckwith's clinical credentials over fourteen-hundred-dollar buyouts! If we cash sixty grand from an eighteen-percent two a.m. brokerage bot, every word on our twelve-page syllabus turns into wallpaper! "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "blunt_fiscal_exasperation -> hard_eyed_unbought_solidarity"}, "Marcus wrestles openly with the $60,000 temptation before rejecting Harborline's money cleanly"),
        "",
        "KYLE",
        "I am still waiting on Arizona's restitution batch from Meridian, Roman, and I would rather haul twelve folding chairs into a cheap plain room off McDowell Road than let an AI company buy Ray's front window! Send Zurich's paper back unsigned.",
        "",
        "CARL HENDRICKS",
        "Same from Tempe Room B. Nobody at my library table needs a Zurich sponsor to talk straight. Tell Bergmann no, and let's actually run the honest member co-op tally with Luis by June twenty-first before August fifteenth hits!",
        "",
        "RAY MENDOZA",
        "There is your room speaking for itself, kid. Zero corporate crutches, zero AI sponsors. Email Lukas Bergmann your two-sentence refusal right now, and let us find out honestly by August fifteenth whether neighborhood shares clear twenty-six thousand four hundred or whether twelve chairs move cleanly to a cheaper roof. "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 50, {"name": "The August 15 Scottsdale Co-Op Escrow Clock", "activation_status": "active", "condition": "After rejecting Harborline AI's $60,000 zero-gag grant cleanly, Roman, Marcus, Luis Herrera, Kyle, Evan, and Carl face Alicia Ortiz's non-negotiable August 15 deadline to pool $26,400 strictly from honest non-VC neighborhood co-op shares for Ray's storefront or relocate cleanly off Scottsdale Road before October 1.", "exceptions": ["Zero corporate venture capital, AI grants, or franchise royalties permitted", "Relocating cleanly to a smaller affordable McDowell Road community room remains an honorable fallback if $26,400 cannot be met debt-free"], "hard_invariants": ["Twelve chairs never raise pricing into luxury wellness territory", "Ray Mendoza retires October 1 with dignity and clean books"], "intensity_driver": "60k_harborline_grant_rejected_august_15_26400_escrow_vs_mcdowell_relocation_clock_armed", "cooldown_or_timer_hours": 1560.0}, "Roman and his circle reject Harborline's $60,000 grant and arm the August 15 $26,400 co-op escrow clock", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
        "",
        "Roman taps send on his plain two-sentence refusal to Zurich. Luis Herrera nods once beside the roaster.",
        "",
        "LUIS HERRERA",
        "Refusal sent. Now go clean your apartment before your Brooklyn visitor lands tomorrow afternoon, Roman; Monday we count real neighborhood dollars.",
    ])
    b264 = {
        "turn_metadata": {
            "beat_id": 264,
            "scene_title": "Co-Op Charter & The Refusal",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-06-11T17:40:00Z",
            "in_world_day_label": "Friday, Jun 11, 2027 - 10:40 AM MST / 1:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 23 hours 20 minutes",
            "calendar_check": "Advances monotonically +2d23h20m from Beat 263 (2027-06-08T18:20Z -> 2027-06-11T17:40Z = Fri Jun 11, 10:40 AM MST).",
            "why_cut_here": "Cuts right as the circle collectively rejects Harborline's $60,000 grant (echoing Beat 60's $45k refusal), planting `trg_s5_scottsdale_coop_escrow_clock` ahead of Hannah's June 12 arrival tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his circle to weigh the $60,000 offer transparently as equals; the circle wants unbought independence even if it costs them Ray's Scottsdale address.",
                    "what_if_they_fail": "They lose Ray's storefront on August 15 to a luxury pilates chain unless neighborhood co-op math works cleanly or they relocate to McDowell Road.",
                    "why_now": "Bergmann's 72-hour grant deadline expires at noon today, 24 hours before Hannah lands for June 12.",
                },
                "value_charge_flip": "easy_rescue: 60k_ai_cushion -> unbought_august_15_escrow_crucible",
                "active_opposition_and_clock": "NEW TRIGGER PLANTED (`trg_s5_scottsdale_coop_escrow_clock`): August 15 $26,400 escrow deadline vs. McDowell relocation + Bergmann's reaction in Zurich.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Rejecting $60,000 leaves them staring squarely at $26,400 upfront escrow with zero corporate backstop. SHOULD: Twelve chairs belong strictly to the ordinary people who sit in them, never to an AI brokerage funnel.",
            "pressure_and_dilemma": "Prove whether a neighborhood mutual-benefit co-op can realistically assemble $26,400 debt-free by August 15, or accept moving off Scottsdale Road cleanly.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Refusal finished cleanly Friday morning so Saturday June 12 starts completely work-free."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Roman emails Bergmann a clean two-sentence refusal, shutting down Zurich's attempt to co-opt his advisory name."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Spawns concrete local execution trigger `trg_s5_scottsdale_coop_escrow_clock` toward October 1."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Newly planted Season 5 Act I trigger locking August 15 $26,400 non-VC escrow vs. McDowell relocation."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,730 (+$890 early-June net, -$148 co-op clinic articles)", "All six men rejected Bergmann's $60,000 grant cleanly", "Refusal email sent to Zurich; June 21 set for honest co-op tally"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from his circle; keeps Harborline completely off Hannah's June 12 visit"],
                    "must_not_know": ["How sharply Bergmann's Series B investors will react to the refusal by escalating U.S. expansion"],
                    "nested_tom": ["Roman sees Marcus's five-second honesty echoed Beat 60 and proves this circle governs itself."],
                },
                "npc_marcus": {
                    "knows": ["Roman's checking is $3,730", "Harborline's $60k grant is rejected", "August 15 requires $26,400 non-VC escrow or McDowell relocation"],
                    "falsely_believes": ["None"],
                    "hides": ["Strong suspicion that real neighborhood shares will still fall short of $26,400"],
                    "must_not_know": ["Details of Hannah's July 1 Brussels fellowship"],
                    "nested_tom": ["Marcus respects Roman for laying the full $60,000 sheet on cedar instead of deciding solo."],
                },
                "npc_kyle": {
                    "knows": ["Arizona AG restitution batch still pending", "He prefers a plain McDowell room over an AI sponsor"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride speaking as an equal beside Ray and Roman"],
                    "must_not_know": ["His partial pro-rata state restitution check ($685) is already printing in Phoenix for next week"],
                    "nested_tom": ["Kyle knows Roman never forgot how painful corporate leverage feels."],
                },
            },
            "cause_and_effect": "Bergmann offered a $60,000 zero-gag grant in Beat 263 -> Because Roman puts it transparently before his circle -> All six reject AI sponsorship cleanly (echoing Beat 60), planting `trg_s5_scottsdale_coop_escrow_clock` before Hannah arrives Saturday June 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Gives a fiery speech declaring money never matters.",
                    "original_chosen_reaction": "Admits bluntly that for five solid seconds he wanted to cash the $60k check (directly echoing his Beat 60 confession about Halvorsen's $45k), then kills it using Jonah Beckwith's exact precedent.",
                    "new_light_reframe": "Pays off 200+ beats of character continuity with unmistakable human realism.",
                    "voice_fingerprint_check": "Pure Marcus Holloway ('Just like Greg Halvorsen's forty-five-grand check in November', 'every word on our twelve-page syllabus turns into wallpaper').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet steadiness: the circle no longer leans on him as a lone guru; six grown men just set their own bright line.",
                    "whole_life_pressure": "Checking $3,730; Hannah lands at Sky Harbor Terminal 4 tomorrow at 4:30 PM MST.",
                    "sensory_perceptions": {"sight": "Six plain mugs and the unsigned $60,000 draft folded flat on cedar.", "hearing": "Send chime on his phone beside Luis's quiet laugh.", "touch_and_kinesthetics": "Warm cedar under his ringless palm.", "smell": "Fresh roasted coffee.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 check back across this exact cedar counter."],
                    "emotions": {"surface_emotion": "quiet_grounded_pride", "hidden_underlying_emotion": "anticipation_for_hannah_arriving_tomorrow"},
                    "needs": ["Clear his head completely for six honest work-free days with Hannah starting June 12"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Relief mixed with practical CPA grit facing August 15.",
                    "whole_life_pressure": "Reconciling co-op feasibility numbers with Luis Herrera before June 21.",
                    "sensory_perceptions": {"sight": "Arizona clinic articles stamped cleanly on top of his ledger.", "hearing": "Kyle backing McDowell Road without hesitation.", "touch_and_kinesthetics": "Ballpoint pen clicked shut.", "smell": "Roasted beans.", "taste": "Cold espresso."},
                    "triggered_memories": ["Beat 60 picturing Paul inside a six-thousand-dollar ballroom."],
                    "emotions": {"surface_emotion": "hard_eyed_unbought_solidarity", "hidden_underlying_emotion": "sober_determination_to_run_exact_coop_math"},
                    "needs": ["Pull exact McDowell Road commercial comps alongside Luis's wholesale projections"],
                    "intentions": "Build the real co-op spreadsheet for June 21.",
                    "internal_monologue": "Sixty grand walked out the door cleanly. Now let's see what ordinary working men can actually afford without lying to ourselves.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Heavy dismay reading Roman's two-sentence refusal in Zurich evening light.",
                    "whole_life_pressure": "Monday's Series B investor review where lead partners want 150,000 U.S. users launched July 15.",
                    "sensory_perceptions": {"sight": "Two stark lines of plain text on her Zurich monitor.", "hearing": "Lukas Bergmann closing his office door sharply down the hall.", "touch_and_kinesthetics": "Cold glass of water untouched beside her pad.", "smell": "Evening rain outside Zurich glass.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 263 hoping Roman's external veto would force Series B investors to back down."],
                    "emotions": {"surface_emotion": "cold_professional_disappointment", "hidden_underlying_emotion": "growing_dread_about_monday_investor_vote"},
                    "needs": ["Prepare her formal internal dissent memo on `hl-peak-02` before Series B locks U.S. expansion"],
                    "intentions": "Confront Lukas Bergmann Monday morning on killing `hl-peak-02` unilaterally.",
                    "internal_monologue": "He said no in two sentences. And now Lukas is going to let Menlo Park keep `hl-peak-02` running straight into America.",
                    "offscreen_activity": "Reads Roman's two-sentence refusal in Zurich and begins drafting her formal internal legal objection to `hl-peak-02` ahead of Harborline's Series B vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s264},
        "player_handoff": {
            "active_dilemma": "You and your Scottsdale circle rejected Harborline's $60,000 grant cleanly on $3,730 checking, arming `trg_s5_scottsdale_coop_escrow_clock` toward August 15. Tomorrow, Saturday June 12, Hannah lands at Sky Harbor Terminal 4 for six locked work-free days.",
            "prompt": "Pick Hannah up at Sky Harbor Terminal 4 on Saturday June 12 and bring her into your plain Phoenix apartment with zero notebooks, zero lawyers, and her cleared closet shelf waiting.",
        },
    }
    beats.append((p264, b264))

    return beats


def _build_beats_265_268() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 265: June Twelve, Ordinary Daylight
    # (Sat Jun 12, 2027, 4:30 PM MST / 7:30 PM EDT / 23:30 UTC - Roman's Phoenix Apartment)
    # =========================================================================
    p265 = (
        "One day, five hours, and fifty minutes later at Saturday, June 12, 2027 at 4:30 PM MST (7:30 PM EDT, 23:30 UTC), bright late-afternoon desert heat sits outside my closed blinds as I carry Hannah's worn canvas carry-on inside my plain Phoenix apartment straight from Sky Harbor Terminal Four. "
        "Zero press lanyard hangs from her strap, zero camera van sat on the airport curb, and Arthur Glick's personal-travel sheet sits cleanly logged back in Manhattan so six work-free days start spotless. "
        "I set her bag cleanly beside the bedroom archway where two empty wooden closet shelves and an open dresser drawer wait for her sweaters, walk back into the kitchen to set two cold glasses of lemon seltzer onto plain oak beside her inked May sixteenth Brooklyn cocktail napkin ('June 12, Phoenix. Ordinary Tuesday.'), and smile dryly: "
        "\"Terminal Four without a telephoto lens, zero case folders on my oak, and two cleared shelves plus the top dresser drawer waiting right inside that archway, Cole. "
        "I kept my word from Saturday: zero Zurich, zero Scottsdale lawyers, and zero checking account speeches until Friday morning when your LaGuardia plane boards. "
        "Put your work phone inside that hallway basket if you mean it, take a cold seltzer you didn't have to buy yourself this time, and tell me honestly how strange an unscripted Saturday afternoon feels without somebody subpoenaing us before dinner.\""
    )
    s265 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT - LATE AFTERNOON",
        "",
        "Desert gold crosses oak, two seltzers, and Hannah's napkin as HANNAH glances at her cleared closet shelf. "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"location": "roman_phoenix_apartment", "emotional": "sharp_frustrated_candor -> warm_unhurried_relief"}, "Hannah arrives in Phoenix on June 12 for six locked work-free days seeing her cleared closet shelf and dresser drawer"),
        "",
        "ROMAN",
        "Terminal Four without a telephoto lens, zero case folders on my oak, and two cleared shelves plus the top dresser drawer waiting right inside that archway, Cole. I kept my word from Saturday: zero Zurich, zero Scottsdale lawyers, and zero checking account speeches until Friday morning when your LaGuardia plane boards. Put your work phone inside that hallway basket if you mean it, take a cold seltzer you didn't have to buy yourself this time, and tell me honestly how strange an unscripted Saturday afternoon feels without somebody subpoenaing us before dinner.",
        "",
        "Hannah drops her work phone face-down into the hallway basket, laughing softly.",
        "",
        "HANNAH",
        "You actually cleared two whole shelves AND lined up my May sixteenth cocktail napkin beside the seltzer? Careful, Halek, if Marco back at that Vegas mahogany bar ever saw you folding guest towels in Phoenix, he would think somebody replaced you with an alien. And yes, I already paid for my own economy ticket out of LaGuardia, so I'm drinking your seltzer free and clear.",
        "",
        "She slips off her travel jacket and leans lightly against the counter.",
        "",
        "HANNAH",
        "Honestly? It feels weirdly quiet, like stepping off a loud subway platform into a real room and realizing my shoulders dropped three inches without me telling them to. Last Saturday on the phone I snapped straight into your ear because nineteen days from now July first puts an ocean on the table again. Walking through your door today and seeing actual room cleared for my clothes instead of a motel nightstand makes me glad I didn't blink.",
        "",
        "She sets her glass beside his ringless hand. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "june_12_phoenix_ordinary_week_active_zero_work_overlap_logged"}, "Roman and Hannah honor 'June 12, Phoenix. Ordinary Tuesday.' cleanly with zero work overlap", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "HANNAH",
        "Six ordinary days, Roman. No hotel keys, no Arthur Glick stopwatch, no pretending July first doesn't exist either, and no checking my watch twice before appetizers land. Let's walk down to that neighborhood Mexican spot for dinner, pick up real groceries for Tuesday morning, argue over limes at the produce bin, and stop measuring time until the sun goes down.",
    ])
    b265 = {
        "turn_metadata": {
            "beat_id": 265,
            "scene_title": "June Twelve, Ordinary Daylight",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-06-12T23:30:00Z",
            "in_world_day_label": "Saturday, Jun 12, 2027 - 4:30 PM MST / 7:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 50 minutes",
            "calendar_check": "Advances monotonically +1d5h50m from Beat 264 (2027-06-11T17:40Z -> 2027-06-12T23:30Z = Sat Jun 12, 4:30 PM MST / 7:30 PM EDT).",
            "why_cut_here": "Cuts right as Hannah drops her work phone into the hallway basket and claims six real ordinary days in Phoenix honoring Beat 256's inked cocktail napkin.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want real, unperformed ordinary domestic space honoring their May 15 permanence agreement before July 1 decides autumn.",
                    "what_if_they_fail": "They stay trapped in crisis-adrenaline romance that breaks whenever ordinary Tuesday arrives.",
                    "why_now": "Saturday June 12 was inked onto the Franklin Avenue napkin in Beat 256.",
                },
                "value_charge_flip": "relational_pace: transatlantic_tension -> earned_peacetime_intimacy",
                "active_opposition_and_clock": "19 days until July 1 Brussels fellowship decision + August 15 Scottsdale co-op escrow clock waiting off-stage.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nineteen days from now, July 1 may put an ocean and an active editorial firewall back between them. SHOULD: Real love doesn't wait for zero threats on the calendar; it builds actual drawers, groceries, and ordinary Tuesdays right in front of the storm.",
            "pressure_and_dilemma": "Be completely present for six unscripted days without letting August 15 or July 1 intrude across the threshold.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Peacetime quarterly Phoenix week opens cleanly with zero work overlap and Arthur's log stamped."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Locked completely outside the apartment during the June 12-18 work-free perimeter."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "July 1 fellowship decision remains acknowledged honestly without hijacking Saturday afternoon."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Marcus and Luis run neighborhood numbers Monday while Roman keeps Saturday off work."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah landed safely and cleared Arthur's personal-week log", "She genuinely values seeing actual closet/drawer space instead of motel rooms", "Checking sits at $3,730 before tonight's dinner and groceries"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps Harborline's $60k refusal and `hl-peak-02` trace completely off her week per standing firewall"],
                    "must_not_know": ["What Claire is preparing to send Hannah on Tuesday morning regarding Brussels"],
                    "nested_tom": ["Roman sees Hannah's shoulders genuinely drop when she spots the cleared wooden shelves."],
                },
                "npc_hannah": {
                    "knows": ["Roman cleared two closet shelves and a dresser drawer and kept her May 16 napkin", "Zero case files sit anywhere in his apartment", "July 1 sits nineteen days away"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet happiness at being inside a real home rather than a 10-hour hotel room"],
                    "must_not_know": ["Bergmann's rejected $60k offer or Dennis's `hl-peak-02` headers"],
                    "nested_tom": ["Hannah knows Roman honored her Saturday boundary to the exact letter."],
                },
            },
            "cause_and_effect": "Roman refused Harborline's $60k grant in Beat 264 to enter June 12 clean -> Because Hannah flies into Phoenix seeing real cleared closet shelves and zero notebooks -> Both cross cleanly from crisis romance into actual unperformed peacetime presence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melts into tearful movie speech about finally having a home.",
                    "original_chosen_reaction": "Teases Roman about Marco at the Vegas bar seeing him fold guest towels, owns last Saturday's snap candidly, and votes for neighborhood Mexican food and real groceries.",
                    "new_light_reframe": "Makes domestic permanence sound unmistakably like Hannah Cole.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Marco back at that Vegas mahogany bar', 'drinking your seltzer free and clear', 'no Arthur Glick stopwatch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete absence of old Vegas performance; genuine ease watching her unpack into his space.",
                    "whole_life_pressure": "Checking $3,730; tonight's plain neighborhood dinner and groceries.",
                    "sensory_perceptions": {"sight": "Hannah's canvas carry-on resting beside his open closet shelves and folded May 16 napkin.", "hearing": "Her soft genuine laugh across the oak table.", "touch_and_kinesthetics": "Cold glass condensation on his ringless hand.", "smell": "Fresh lemon and warm desert breeze.", "taste": "Crisp seltzer."},
                    "triggered_memories": ["Beat 252 receiving her spare brass Crown Heights key over butcher block."],
                    "emotions": {"surface_emotion": "warm_unperformed_ease", "hidden_underlying_emotion": "deep_quiet_gratitude_for_real_peacetime"},
                    "needs": ["Walk out for dinner and groceries and keep tonight completely unhurried"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Physical relief letting go of six months of Manhattan travel fatigue.",
                    "whole_life_pressure": "July 1 fellowship decision sitting 19 days away, deliberately left in the hallway basket.",
                    "sensory_perceptions": {"sight": "Cleared wooden shelves and her own inked napkin flat on oak.", "hearing": "Quiet Phoenix ceiling fan turning overhead.", "touch_and_kinesthetics": "Cool glass of seltzer against her palm.", "smell": "Clean cotton and desert dusk.", "taste": "Cold lemon seltzer."},
                    "triggered_memories": ["Beat 2 sitting on a Vegas barstool refusing Marco's comped booth slip."],
                    "emotions": {"surface_emotion": "warm_unhurried_relief", "hidden_underlying_emotion": "quiet_certainty_that_this_is_real"},
                    "needs": ["Eat good neighborhood food, unpack her clothes properly, and stay close tonight"],
                    "intentions": "Drop her bag in the bedroom and walk out to dinner with Roman.",
                    "internal_monologue": "Actual shelves. Actual groceries. Not a hotel keycard in sight. Take every single hour of this week while we have it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s265},
        "player_handoff": {
            "active_dilemma": "Hannah's work phone sits dark in the hallway basket and six real ordinary days in Phoenix have begun cleanly.",
            "prompt": "After neighborhood dinner and picking up plain groceries, meet Hannah tonight inside your quiet Phoenix bedroom with zero clocks, zero walls, and nothing held back.",
        },
    }
    beats.append((p265, b265))

    # =========================================================================
    # BEAT 266: Ordinary Night, Zero Walls
    # (Sat Jun 12, 2027, 9:15 PM MST / Sun Jun 13, 04:15 UTC - Roman's Phoenix Bedroom)
    # =========================================================================
    p266 = (
        "Four hours and forty-five minutes later at Saturday, June 12, 2027 at 9:15 PM MST (Sunday 04:15 UTC), after we split neighborhood enchiladas, carried two paper bags of real groceries into my kitchen for eighty-six dollars flat, bringing my checking honestly from three thousand seven hundred thirty down to three thousand six hundred forty-four dollars, and left both phones silent in the hallway basket, cool desert night air drifts through my half-open bedroom blinds. "
        "One low ceramic bedside lamp casts soft amber warmth across clean cotton linen while Hannah hangs her last folded sweater onto the cleared wooden closet shelf and turns toward me in a soft dark cotton top with zero hurry in her posture. "
        "I step cleanly within reach without a trace of old Strip armor, lift the cotton hem smoothly past her waist as she steps into my palms, and brush slow lips along the warm curve of her neck and collarbone, speaking low against her skin: "
        "\"Eighty-six bucks of neighborhood dinner and real groceries put my checking at three thousand six hundred forty-four, your sweaters are sitting on actual wood instead of a suitcase zipper, and nobody in New York, Zurich, or Scottsdale owns a single minute of tonight, Hannah. "
        "Six ordinary days with no hotel deadbolt and no six a.m. boarding pass waiting by the door. "
        "Stay right here inside my hands, slow down with me completely, and let me hold you all night with nothing borrowed and nothing held back.\""
    )
    s266 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamplight warms linen as Roman holds HANNAH's waist, lips brushing her collarbone. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_3644_after_86_ordinary_phoenix_groceries_and_diner"}, "Roman logs $86 in ordinary Phoenix dinner and groceries ($3,730 -> $3,644 checking) before an unhurried evening"),
        "",
        "ROMAN",
        "Eighty-six bucks of neighborhood dinner and real groceries put my checking at three thousand six hundred forty-four, your sweaters are sitting on actual wood instead of a suitcase zipper, and nobody in New York, Zurich, or Scottsdale owns a single minute of tonight, Hannah. Six ordinary days with no hotel deadbolt and no six a.m. boarding pass waiting by the door. Stay right here inside my hands, slow down with me completely, and let me hold you all night with nothing borrowed and nothing held back.",
        "",
        "Hannah turns smoothly, warm palms beneath his collar, kissing him deeply.",
        "",
        "HANNAH",
        "Only you could balance a grocery receipt right before kissing me in your own bedroom, Halek, and somehow it makes me want you even more. Stop talking about New York or Zurich and kiss me again right there along my jawline, slow enough that the last six months of economy trains drop completely off the map. Feel how fast my shoulders let go the second your palms warm along my ribs and waist without a clock ticking in the next room.",
        "",
        "His lips trace her throat and collarbone; her fingers thread his hair. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "warm_unhurried_relief -> deeply_present_peacetime_desire"}, "Hannah settles completely into unhurried, unperformed intimacy on June 12"),
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my neck and do not rush past a single heartbeat of this. Your fingertips caressing slow down my spine, warm skin pressed close under plain cotton, desert wind moving cool past the blinds while neither of us owes a single courtroom or editor a syllable until sunrise. God, do you realize this is the first summer night we didn't have to steal from a crisis?",
        "",
        "She eases him onto pillows and clicks the ceramic lamp dark.",
        "",
        "HANNAH",
        "Stay close right here against me until desert morning crosses the wall, Roman. Zero costumes, zero glass walls, zero miles left between us tonight, and zero lawyers waiting on speakerphone at dawn. Just your hands steady around my waist, your breath warm against my collarbone, and your mouth unhurried along my shoulder all night.",
        "",
        "FADE TO BLACK.",
    ])
    b266 = {
        "turn_metadata": {
            "beat_id": 266,
            "scene_title": "Ordinary Night, Zero Walls",
            "location_id": "roman_phoenix_bedroom",
            "in_world_timestamp": "2027-06-13T04:15:00Z",
            "in_world_day_label": "Saturday, Jun 12, 2027 - 9:15 PM MST (Sun Jun 13, 04:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h45m from Beat 265 (2027-06-12T23:30Z -> 2027-06-13T04:15Z = Sat Jun 12, 9:15 PM MST).",
            "why_cut_here": "Executes HBO 50% non-graphic soft-erotic adult prose / 50% crisp fade-to-black cleanly after logging $86 ordinary Phoenix groceries/diner ($3,644 checking), setting up Tuesday June 15's ordinary-Tuesday fade-in.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want genuine, unperformed physical and emotional closeness free of crisis fuel.",
                    "what_if_they_fail": "They never test whether their love holds real warmth when nobody is shooting at them.",
                    "why_now": "First night of their inked June 12 peacetime Phoenix week.",
                },
                "value_charge_flip": "intimacy: stolen_crisis_hours -> unhurried_domestic_permanence",
                "active_opposition_and_clock": "Quietly suspended inside four walls; July 1 fellowship and August 15 co-op escrow wait outside.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For eight months their closeness always sat under a ticking deadline. SHOULD: Two unbought adults deserve an unhurried summer night with real groceries in the fridge and zero alarms set.",
            "pressure_and_dilemma": "Receive real peacetime closeness without bracing for the next blow.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Phones dark in the hallway basket; peacetime permanence honored completely."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Locked wholly outside their Phoenix bedroom."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Suspended for the night while both choose full presence."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Suspended cleanly through the weekend."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,644 after $86 dinner and groceries", "Both phones sit dark in the hallway basket", "Hannah is completely unguarded beside him"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing emotional; keeps work strictly outside per pact"],
                    "must_not_know": ["What Claire will email Tuesday morning"],
                    "nested_tom": ["Roman feels how completely Hannah trusts his hands without performance."],
                },
                "npc_hannah": {
                    "knows": ["Roman cleared real space in his life and kept zero work in the room", "Six full ordinary days belong to them"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing tonight"],
                    "must_not_know": ["Harborline's rejected $60k offer or Dennis's `hl-peak-02` headers"],
                    "nested_tom": ["Hannah knows Roman answered her November courtyard fear: they work even better when nobody is shooting at them."],
                },
            },
            "cause_and_effect": "Hannah arrived in Beat 265 seeing real cleared closet shelves -> Because both power phones dark and step into an unhurried peacetime night -> Their earned adult closeness anchors them cleanly before Tuesday's ordinary morning and July 1's Atlantic turn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Speaks in breathy generic romance tropes.",
                    "original_chosen_reaction": "Teases him warmly about balancing a grocery receipt right before kissing him, then leans into slow, non-graphic sensual presence contrasting directly with six months of economy trains.",
                    "new_light_reframe": "Keeps her voice sharp, witty, and unmistakably human even in deep tenderness.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('balance a grocery receipt right before kissing me', 'six months of economy trains', 'steal from a crisis').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total ease; zero Strip watch-glance or control reflex anywhere in his body.",
                    "whole_life_pressure": "Checking $3,644; no alarm set for Sunday.",
                    "sensory_perceptions": {"sight": "Warm amber lamp glow softening cotton sheets and dark hair.", "hearing": "Quiet desert breeze through blinds and Hannah's warm laugh.", "touch_and_kinesthetics": "Warmth of her waist and neck under his palms and lips.", "smell": "Warm skin and desert night air.", "taste": "Warm lips."},
                    "triggered_memories": ["Beat 53 on the Old Town bench when Hannah wondered if they only worked when someone was shooting at them."],
                    "emotions": {"surface_emotion": "unhurried_peacetime_tenderness", "hidden_underlying_emotion": "quiet_awe_at_how_real_ordinary_closeness_feels"},
                    "needs": ["Stay completely present through the night"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete physical unwinding after seven months of deadlines and walls.",
                    "whole_life_pressure": "Phones off in the hallway; zero alarms set.",
                    "sensory_perceptions": {"sight": "Warm amber glow across plain bedroom walls.", "hearing": "Soft steady breathing beside her ear.", "touch_and_kinesthetics": "Warm steady palms along her ribs, waist, and spine.", "smell": "Clean cotton and warm skin.", "taste": "Warm lips."},
                    "triggered_memories": ["Beat 253 on Franklin Avenue realizing how quiet a room feels without a courthouse waiting at dawn."],
                    "emotions": {"surface_emotion": "deeply_present_peacetime_desire", "hidden_underlying_emotion": "unshakeable_love_for_an_unbought_equal"},
                    "needs": ["Hold onto this unhurried warmth all night"],
                    "intentions": "Click the lamp dark and stay close against Roman until morning.",
                    "internal_monologue": "No hotel carpet, no early train, no glass wall. Just real hands and warm breath all night.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s266},
        "player_handoff": {
            "active_dilemma": "You and Hannah shared an unhurried peacetime weekend inside your Phoenix apartment. Now fade in on actual Tuesday morning, June 15, 2027, the literal 'Ordinary Tuesday' inked on the Franklin Avenue napkin.",
            "prompt": "Pour Tuesday morning coffee across plain oak while Hannah sits barefoot in your flannel shirt, and handle Claire Bennett's sudden Brussels calendar update cleanly without crossing a millimeter of the editorial wall.",
        },
    }
    beats.append((p266, b266))

    # =========================================================================
    # BEAT 267: Aftermath: An Actual Ordinary Tuesday
    # (Tue Jun 15, 2027, 8:30 AM MST / 11:30 AM EDT / 15:30 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p267 = (
        "Fade in two days, eleven hours, and fifteen minutes later at Tuesday, June 15, 2027 at 8:30 AM MST (11:30 AM EDT, 15:30 UTC), an actual ordinary Tuesday morning inside my sunlit Phoenix kitchen after three completely work-free days of desert trail walks, quiet errands, and zero lawyers on speakerphone. "
        "Two steaming ceramic mugs of Ray's Guatemalan dark roast sit beside sliced oranges on plain oak while Hannah sits barefoot across from me in my oversized flannel shirt, turning her work phone back on for ten minutes strictly to confirm her Friday morning LaGuardia seat. "
        "The instant her screen lights up with an email from Claire Bennett marked 'Brussels Q3 Enforcement Calendar,' I keep my eyes squarely on my own coffee mug without glancing across the wood so our dormant editorial wall stays spotless, and speak with wry morning warmth: "
        "\"Actual Tuesday morning, June fifteenth, Hannah: sliced oranges on plain oak, zero alarms, zero subpoenas, and three straight days nobody yelled at a speakerphone. "
        "I am not looking at your screen and I am not asking who Claire just named in that subject line. "
        "Just give me strictly the personal calendar piece before you turn that glass back face-down: did Brussels just move up its autumn timeline ahead of July first, and what does that mean for our six-week Brooklyn rhythm once August hits?\""
    )
    s267 = "\n".join([
        "FADE IN:",
        "",
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Tuesday sun warms sliced oranges and coffee on oak. HANNAH, in Roman's flannel shirt, pauses over her phone as Roman eyes his mug.",
        "",
        "ROMAN",
        "Actual Tuesday morning, June fifteenth, Hannah: sliced oranges on plain oak, zero alarms, zero subpoenas, and three straight days nobody yelled at a speakerphone. I am not looking at your screen and I am not asking who Claire just named in that subject line. Just give me strictly the personal calendar piece before you turn that glass back face-down: did Brussels just move up its autumn timeline ahead of July first, and what does that mean for our six-week Brooklyn rhythm once August hits?",
        "",
        "Hannah reads three lines, then turns her phone face-down.",
        "",
        "HANNAH",
        "Strict calendar facts only, zero reporting details crossing this oak: Claire's holding board just confirmed our thirty-percent Q-two travel cut expires on schedule June thirtieth, and European Commission Digital Services Act staff accelerated their first live systemic-risk AI enforcement hearing into late August instead of October! That means if I tell Claire yes on July first, my transatlantic fellowship starts in Manhattan August first and moves me to Brussels by August eighteenth for six straight weeks. "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"knowledge_gained": "eu_dsa_enforcement_accelerated_to_late_august_brussels_starts_aug_18_if_accepted_july_1"}, "Claire informs Hannah that Brussels accelerated its first live DSA systemic-risk AI hearing to late August, moving fellowship deployment to August 18"),
        "",
        "She wraps both hands around her mug, meeting Roman's eyes calmly.",
        "",
        "HANNAH",
        "Look how real Tuesday morning gets when nobody lies about the calendar, Roman. Three days ago I watched you argue with a grocery cashier over fresh limes and realized I didn't miss the adrenaline once. And STILL, you and I both know I am ninety-nine percent sure I am telling Claire yes on July first, because covering Europe's first live AI enforcement docket from Brussels is the exact story I spent eight years earning. "
        + sc("N", "rule_or_effect", "trg_s5_european_enforcement_and_legacy_reckoning", 25, {"activation_status": "firing", "intensity_level": "eu_dsa_hearing_accelerated_to_late_august_converging_directly_with_aug_15_scottsdale_escrow"}, "Accelerated August 18 Brussels deployment converges directly with August 15 Scottsdale escrow and July 1 decision", trigger_id="trg_s5_european_enforcement_and_legacy_reckoning", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"]),
        "",
        "HANNAH",
        "Which also means on July first, if Europe formally names any docket touching an open-source workshop syllabus, Claire's editorial wall snaps straight back up across an ocean until that gavel drops! Tell me honestly over Tuesday coffee, Halek: knowing August eighteenth is sitting right there on the table, do we still get Wednesday and Thursday wide awake before I fly home Friday?",
        "",
        "She slides an orange wedge across oak beside his ringless hand.",
        "",
        "HANNAH",
        "Good. Keep your Tuesday night twelve chairs clean at Ray's shop tonight; I am taking a quiet walk with zero notebooks while you teach, and we cook real pasta when you lock the alley door.",
    ])
    b267 = {
        "turn_metadata": {
            "beat_id": 267,
            "scene_title": "Aftermath: An Actual Ordinary Tuesday",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-06-15T15:30:00Z",
            "in_world_day_label": "Tuesday, Jun 15, 2027 - 8:30 AM MST / 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 11 hours 15 minutes",
            "calendar_check": "Advances monotonically +2d11h15m from Beat 266 (2027-06-13T04:15Z -> 2027-06-15T15:30Z = Tue Jun 15, 8:30 AM MST).",
            "why_cut_here": "Cuts right after Hannah reveals Brussels accelerated its first live systemic-risk AI hearing to late August (moving fellowship deployment to August 18, three days after Alicia Ortiz's August 15 Scottsdale escrow cutoff!) while claiming Wednesday and Thursday cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants Roman's honest eyes on the accelerated August 18 Brussels timeline without breaking their work-free Phoenix week; Roman wants to back her craft completely while honoring Tuesday's chairs.",
                    "what_if_they_fail": "Unspoken fear about an Atlantic firewall erodes their trust before July 1 even arrives.",
                    "why_now": "Claire just emailed the accelerated European Commission August hearing schedule on actual Tuesday, June 15.",
                },
                "value_charge_flip": "autumn_horizon: distant_september_abstract -> compressed_august_18_convergence",
                "active_opposition_and_clock": "August 15 Scottsdale $26,400 escrow cutoff + August 18 Brussels fellowship deployment + July 1 formal decision day.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Europe's accelerated late-August DSA hearing pulls Hannah's potential Brussels move up to August 18, colliding within 72 hours of Alicia Ortiz's August 15 Scottsdale escrow deadline. SHOULD: Two adults who chose permanence on May 15 face converging clocks in broad daylight rather than blinking.",
            "pressure_and_dilemma": "Savor the rest of their real ordinary week in Phoenix while knowing July 1 will likely put an ocean and a live editorial firewall back between them by August 18.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman keeps eyes off Hannah's screen instinctively; Hannah states strictly calendar facts while warning July 1 will reactivate the wall across the Atlantic."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Brussels accelerating its first systemic-risk AI hearing to late August shows Hendrik Vermeulen is moving fast on Harborline."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "August 18 Brussels deployment converges straight onto August 15 Scottsdale ROFR."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "August 15 escrow cutoff now sits just 72 hours ahead of August 18 Brussels deployment."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Claire's 30% Q2 cut expires cleanly June 30", "Brussels accelerated its first live DSA AI hearing to late August, setting Hannah's deployment to August 18 if she accepts July 1", "Hannah is 99% sure she will say yes on July 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Zero details of Harborline's $60k refusal or `hl-peak-02` trace cross the oak per firewall"],
                    "must_not_know": ["What exact Cayman/Dublin entity Dennis, Maya, and Valeria are connecting to `hl-peak-02` right now"],
                    "nested_tom": ["Roman hears Hannah's quiet pride in both her work and their three ordinary days."],
                },
                "npc_hannah": {
                    "knows": ["Brussels moved live DSA AI enforcement up to late August", "Roman kept his gaze completely off her phone screen without being asked", "She still has Wednesday and Thursday in Phoenix before Friday's LaGuardia flight"],
                    "falsely_believes": ["None"],
                    "hides": ["Small real pang realizing how much she loves plain Tuesday mornings in this kitchen"],
                    "must_not_know": ["Roman refused Bergmann's $60,000 offer four days ago"],
                    "nested_tom": ["Hannah knows Roman will never ask her to turn down August 18."],
                },
            },
            "cause_and_effect": "Three work-free peacetime days in Phoenix (Beats 265-266) grounded their bond -> Because Claire's Tuesday email accelerates Brussels enforcement to late August (Aug 18 deployment) -> Season 5's transatlantic clock compresses straight onto Scottsdale's August 15 escrow deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Anguishes dramatically over whether to give up her career for Phoenix.",
                    "original_chosen_reaction": "Says plainly she is 99% sure she is telling Claire yes on July 1, credits arguing over limes as real joy, and calmly plans dinner while Roman teaches Tuesday's chairs.",
                    "new_light_reframe": "Shows two genuinely mature adults balancing ambition and love without melodrama.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('argue with a grocery cashier over fresh limes', 'ninety-nine percent sure I am telling Claire yes', 'cook real pasta when you lock the alley door').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady calm; zero urge to shrink her Brussels beat even as August 15 and August 18 line up 72 hours apart.",
                    "whole_life_pressure": "Checking $3,644; Tuesday evening twelve-chair workshop tonight; Friday morning Sky Harbor drop-off.",
                    "sensory_perceptions": {"sight": "Fresh orange wedges and steaming black coffee across sunlit oak.", "hearing": "Quiet clink of her mug setting down cleanly.", "touch_and_kinesthetics": "Warm ceramic mug between his palms.", "smell": "Fresh citrus and Guatemalan roast.", "taste": "Dark coffee."},
                    "triggered_memories": ["Beat 256 reading 'June 12, Phoenix. Ordinary Tuesday.' on her cocktail napkin."],
                    "emotions": {"surface_emotion": "steady_sunlit_warmth", "hidden_underlying_emotion": "clear_eyed_readiness_for_august_convergence"},
                    "needs": ["Honor Wednesday and Thursday cleanly, see Hannah off Friday morning, then jump onto Sunnyvale and Las Vegas's forensic call"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet confidence born from three days of genuine unperformed presence.",
                    "whole_life_pressure": "July 1 fellowship decision in 16 days; Friday LaGuardia return flight.",
                    "sensory_perceptions": {"sight": "Roman's flannel cuffs rolled past her wrists beside bright orange peel.", "hearing": "Morning desert doves outside the kitchen screen.", "touch_and_kinesthetics": "Cool tile under her bare feet.", "smell": "Coffee and orange zest.", "taste": "Sweet orange and dark roast."},
                    "triggered_memories": ["Beat 126 sitting in Roman's flannel shirt across this exact oak table mapping February dates."],
                    "emotions": {"surface_emotion": "warm_clear_eyed_candor", "hidden_underlying_emotion": "quiet_gratitude_that_peacetime_felt_effortless"},
                    "needs": ["Enjoy Wednesday and Thursday cleanly before flying back east Friday morning"],
                    "intentions": "Finish breakfast, take a quiet walk during Tuesday's workshop, and cook pasta tonight.",
                    "internal_monologue": "Ninety-nine percent yes on July first. And strangely, after these three ordinary days, August eighteenth scares me half as much as it did last week.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp off-shift analytical curiosity tracking where Silicon Valley money re-emerges.",
                    "whole_life_pressure": "Las Vegas senior compliance shifts plus checking public Swiss/Delaware corporate filings on her break.",
                    "sensory_perceptions": {"sight": "Swiss commercial register printout linking Harborline's ad-brokerage unit to Delaware.", "hearing": "Quiet Las Vegas apartment fan.", "touch_and_kinesthetics": "Pen underlining a familiar institutional investor line.", "smell": "Iced black tea.", "taste": "Cold tea."},
                    "triggered_memories": ["Beat 128 telling Roman that casino hustlers just change into linen slacks."],
                    "emotions": {"surface_emotion": "dry_unsurprised_irony", "hidden_underlying_emotion": "sharp_satisfaction_spotting_the_alder_investor_link"},
                    "needs": ["Share strictly public Swiss/Delaware registry proof with Miriam and Roman after Hannah flies east Friday"],
                    "intentions": "Join Friday noon's call with Roman, Miriam, Dennis, and Maya.",
                    "internal_monologue": "Former Alder Social Systems minority investors underwriting Harborline's Dublin ad-brokerage hub. Same casino, quieter font.",
                    "offscreen_activity": "Cross-checks public Swiss commercial registries and Delaware corporate filings linking Harborline's Dublin/Cayman ad-brokerage subsidiary to former Alder minority institutional investors.",
                },
            ],
        },
        "screenplay_beat": {"script": s267},
        "player_handoff": {
            "active_dilemma": "Tuesday June 15 confirmed how real your ordinary peacetime rhythm is, and revealed Brussels accelerated live DSA enforcement to late August, putting Hannah's August 18 deployment 72 hours after Alicia Ortiz's August 15 Scottsdale cutoff. Now Friday morning Hannah flies cleanly east, and Dennis, Maya, Miriam, and Valeria are waiting on video.",
            "prompt": "After seeing Hannah off cleanly at Sky Harbor Friday morning June 18, sit down at Ray's back table with Dennis, Maya, Miriam, and off-shift Valeria to trace exactly who sits behind Harborline's 2:00 AM `hl-peak-02` brokerage hub.",
        },
    }
    beats.append((p267, b267))

    # =========================================================================
    # BEAT 268: The Two-AM Affiliate Trace
    # (Fri Jun 18, 2027, 12:15 PM MST / 3:15 PM EDT / 9:15 PM CEST / 19:15 UTC - Scottsdale Roastery Studio / Video)
    # =========================================================================
    p268 = (
        "Three days, three hours, and forty-five minutes later at Friday, June 18, 2027 at 12:15 PM MST (3:15 PM EDT, 12:15 PM PDT, 19:15 UTC), three hours after seeing Hannah off cleanly at Sky Harbor Terminal Four with six spotless work-free days behind us and zero firewall bleed, I sit alone at Ray Mendoza's back cedar table and open a crisp four-way video bridge linking Dennis and Maya in Sunnyvale, Miriam Cho at Chambers Street, and Valeria calling strictly off shift from Las Vegas. "
        "Setting my unsigned printout of Lukas Bergmann's rejected sixty-thousand-dollar grant flat beside Dennis's earlier `hl-peak-zero-two` sheet, I get straight to business with zero small talk: "
        "\"Hannah is airborne back to LaGuardia with our entire Phoenix week spotless on Arthur's log, so my side of the wall is completely clear. "
        "Before we run Scottsdale's real co-op tally Monday, give me every verified public link you pulled this week with zero guesswork. "
        "Dennis and Maya, confirm our voluntary Berlin and Brussels consumer testers authenticated the complete two a.m. HTTP redirect chain off `hl-peak-zero-two` without touching a single private server. "
        "And Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me who actually owns the Dublin and Cayman brokerage hub cashing those eighteen-percent commissions.\""
    )
    s268 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NOON",
        "",
        "High desert glare hits cedar. On Roman's four-way screen: DENNIS and MAYA in Sunnyvale, MIRIAM CHO in Manhattan, and off-shift VALERIA in Las Vegas.",
        "",
        "ROMAN",
        "Hannah is airborne back to LaGuardia with our entire Phoenix week spotless on Arthur's log, so my side of the wall is completely clear. Before we run Scottsdale's real co-op tally Monday, give me every verified public link you pulled this week with zero guesswork. Dennis and Maya, confirm our voluntary Berlin and Brussels consumer testers authenticated the complete two a.m. HTTP redirect chain off `hl-peak-zero-two` without touching a single private server. And Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me who actually owns the Dublin and Cayman brokerage hub cashing those eighteen-percent commissions.",
        "",
        "Dennis slides a dual-signed cryptographic network-capture summary cleanly across his Sunnyvale webcam.",
        "",
        "DENNIS (ON SCREEN)",
        "Verified cleanly across fourteen separate overnight test sessions in Berlin and Antwerp, Roman, signed by two independent European digital-rights researchers using strictly public browser traffic! Watch the exact trigger sequence on `hl-peak-zero-two`: when a user's typing latency slows and distress words cross threshold between one and three-thirty a.m., Harborline skips standard Creative Commons reflection and injects an unlabelled 'trusted friend link' routing through a Dublin click-broker called Northstar Referrals DAC, paying eighteen percent per converted checkout! "
        + sc("W", "object", "obj_hl_peak_02_eu_audit", 50, {"spatial_location": "sunnyvale_manhattan_and_brussels_queue", "functional_or_digital_state": "14_signed_eu_sessions_proving_hl_peak_02_routes_2am_distress_through_northstar_referrals_dac"}, "Dennis and Maya compile 14 independently signed European public browser captures tying hl-peak-02 to Northstar Referrals DAC"),
        "",
        "MAYA (ON SCREEN)",
        "And zero private servers touched, Miriam, completely bulletproof under both European and U.S. evidence rules. Now let Las Vegas drop the real punchline on who owns Northstar Referrals DAC.",
        "",
        "Valeria lifts two stamped public corporate-registry printouts beside her iced tea, dry Season One irony intact.",
        "",
        "VALERIA (ON SCREEN)",
        "Zero casino badge crossed, Roman, strictly public Irish Companies Registration Office and Delaware corporate disclosures. Northstar Referrals DAC in Dublin is eighty-percent owned by a Cayman feeder vehicle named Pinecrest Behavioral Holdings, whose two lead minority limited partners happen to be the EXACT same Menlo Park institutional growth funds that quietly exited Alder Social Systems right before Judge Carol Takahashi's March second spoliation order! "
        + sc("W", "person_or_agent", "npc_valeria", 25, {"knowledge_gained": "tied_northstar_referrals_dac_via_public_irish_and_delaware_registries_to_former_alder_institutional_funds"}, "Valeria links Harborline's Dublin brokerage hub to former Alder Social Systems minority funds via public Irish/Delaware registries"),
        "",
        "VALERIA (ON SCREEN)",
        "Look how clean capital pivots, Roman: Washington collared paid subscription apps over twenty-five million on May fourteenth, so the exact same Menlo Park money reappeared twelve minutes later inside Zurich's 'free' open-source wellness companion!",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "That blows Grant Halstead's 'Open-Source Empathy at Scale' white paper to pieces in Brussels, Roman! Public Irish registries plus fourteen signed European overnight captures give EU Rapporteur Hendrik Vermeulen an open-and-shut Article Twenty-Five and Article Thirty-Four systemic-risk case! I am emailing Vermeulen's public-comment clerk right now to request a formal June twenty-fourth technical briefing slot. "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "northstar_referrals_dac_tied_to_former_alder_funds_brussels_june_24_briefing_requested"}, "Valeria's Irish registry proof and Dennis's 14 signed EU traces demolish Halstead's white paper and trigger Brussels consultation", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah", "npc_lukas_bergmann", "npc_maren_lindner"]),
        "",
        "DENNIS (ON SCREEN)",
        "One fair warning before Monday's co-op tally, Roman: Bergmann's Series B lead partners are those exact Pinecrest funds. After you turned down their sixty grand last Friday, they aren't playing polite philanthropy anymore.",
    ])
    b268 = {
        "turn_metadata": {
            "beat_id": 268,
            "scene_title": "The Two-AM Affiliate Trace",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-06-18T19:15:00Z",
            "in_world_day_label": "Friday, Jun 18, 2027 - 12:15 PM MST / 3:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3d3h45m from Beat 267 (2027-06-15T15:30Z -> 2027-06-18T19:15Z = Fri Jun 18, 12:15 PM MST).",
            "why_cut_here": "Cuts right after Valeria's public Irish/Delaware registry trace ties Harborline's Dublin brokerage hub (`Northstar Referrals DAC`) straight to former Alder institutional funds, Miriam requests a June 24 Brussels briefing with Hendrik Vermeulen, and Dennis warns Series B Pinecrest funds won't stay polite after Roman's $60k refusal.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want airtight public-record evidence to rebut Halstead's Brussels white paper; Dennis, Maya, and Valeria connect `hl-peak-02` straight to former Alder institutional funds via Dublin.",
                    "what_if_they_fail": "Brussels buys Halstead's open-source framing and Pinecrest scales `hl-peak-02` across 150,000 U.S. users.",
                    "why_now": "Hannah just departed cleanly after June 12-18 so Roman's legal lane opens right as 14 EU captures complete.",
                },
                "value_charge_flip": "evidence_balance: halstead_white_paper_advantage -> verified_transatlantic_brokerage_proof",
                "active_opposition_and_clock": "June 24 EU DSA technical consultation request + Pinecrest/Series B backlash + Monday June 21 Scottsdale co-op tally.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The exact Menlo Park institutional funds that exited Alder before Judge Takahashi's March 2 spoliation order quietly own 80% of Harborline's Dublin affiliate hub (`Northstar Referrals DAC`) through Cayman vehicle `Pinecrest Behavioral Holdings`. SHOULD: Rebranding paid churn traps as 'free open-source AI' must not hide the exact same capital harvesting human loneliness at 2:00 AM.",
            "pressure_and_dilemma": "Present the verified public evidence cleanly to Hendrik Vermeulen on June 24 knowing it will almost certainly trigger a formal EU case, and snap Hannah's transatlantic editorial wall straight shut on July 1.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Six work-free Phoenix days closed spotless before Roman opened this legal call; filing with Vermeulen threatens to wake the Atlantic firewall on July 1."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "14 signed EU sessions + Irish CRO registries link `hl-peak-02` -> Northstar Referrals DAC -> Pinecrest Behavioral Holdings -> former Alder institutional funds."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "June 24 Brussels briefing moves Europe's enforcement test directly toward August."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Dennis notes Monday June 21's Scottsdale co-op tally arrives right as Series B Pinecrest capital turns cold."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["14 signed European overnight captures prove `hl-peak-02` routes distress peaks to Northstar Referrals DAC at 18%", "Public Irish and Delaware filings link Northstar DAC to Cayman Pinecrest Behavioral Holdings backed by former Alder institutional funds", "Miriam requested a June 24 public-record technical briefing with Hendrik Vermeulen"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps all of this 100% off Hannah's side of the wall"],
                    "must_not_know": ["That Kyle's $685 Arizona state restitution check arrives in his Mesa mailbox this weekend"],
                    "nested_tom": ["Roman realizes Lukas Bergmann himself is now boxed in by Pinecrest Behavioral Holdings' Series B leverage."],
                },
                "npc_valeria": {
                    "knows": ["Public Irish CRO and Delaware filings link Northstar DAC to Pinecrest and former Alder minority funds", "Her Nevada compliance badge stayed 100% untouched"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine dry satisfaction watching Season 1-4 threads connect with surgical precision"],
                    "must_not_know": ["Details of Roman and Hannah's June 12-18 Phoenix week"],
                    "nested_tom": ["Valeria knows Miriam Cho will turn Irish CRO filings into a scalpel before Vermeulen."],
                },
                "npc_miriam_cho": {
                    "knows": ["14 signed EU browser captures + Irish CRO registries give Hendrik Vermeulen a textbook Article 25/34 trigger", "Priya's Seattle job must remain completely insulated from legal filings"],
                    "falsely_believes": ["None"],
                    "hides": ["Awareness that triggering a formal Brussels DSA case puts Roman right back across a transatlantic firewall from Hannah"],
                    "must_not_know": ["Maren Lindner is already drafting an internal Zurich dissent memo against Pinecrest"],
                    "nested_tom": ["Miriam knows Roman won't hesitate even knowing what Brussels enforcement costs his personal calendar."],
                },
            },
            "cause_and_effect": "Hannah flew back east Friday morning closing six spotless work-free days -> Because Dennis, Maya, and Valeria deliver 14 signed European captures and public Irish CRO registries linking `hl-peak-02` to former Alder institutional funds -> Miriam requests a June 24 technical briefing with Hendrik Vermeulen, setting up Europe's formal enforcement test.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Offers dramatic dark-web hacker tips about Cayman accounts.",
                    "original_chosen_reaction": "Uses strictly public Irish Companies Registration Office and Delaware corporate disclosures with dry, unsentimental Las Vegas institutional clarity.",
                    "new_light_reframe": "Bridges Season 3 (Alder) directly into Season 5 (Harborline) via real corporate finance rather than conspiracy tropes.",
                    "voice_fingerprint_check": "Pure Valeria ('Zero casino badge crossed', 'Look how clean capital pivots', 'exact same Menlo Park money').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed irony recognizing the exact Season 3 Alder capital wearing Zurich wool.",
                    "whole_life_pressure": "Checking $3,644; mid-June workshop net + Scottsdale co-op tally due Monday June 21.",
                    "sensory_perceptions": {"sight": "Four crisp video tiles glowing over scratched cedar beside the unsigned $60,000 sheet.", "hearing": "Valeria reading Irish registry names flatly over speakers.", "touch_and_kinesthetics": "Cool aluminum laptop rim under his ringless thumb.", "smell": "Fresh roasted coffee.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 164 watching Dennis and Maya trace Delaware UCC-1 filings to Alder's Menlo Park annex."],
                    "emotions": {"surface_emotion": "cool_forensic_clarity", "hidden_underlying_emotion": "sober_awareness_that_brussels_will_wake_the_atlantic_firewall"},
                    "needs": ["Reconcile Scottsdale's honest co-op tally Monday June 21 before Thursday's June 24 Brussels briefing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Cool satisfaction seeing public corporate registries beat glossy narratives every single time.",
                    "whole_life_pressure": "Afternoon Las Vegas compliance board review at 2:00 PM.",
                    "sensory_perceptions": {"sight": "Highlighted Irish CRO filing pinned beside her keyboard.", "hearing": "Miriam moving straight to Vermeulen's clerk.", "touch_and_kinesthetics": "Cold glass of iced tea.", "smell": "Clean desert apartment air.", "taste": "Black iced tea."},
                    "triggered_memories": ["Beat 173 handing Roman Arizona's surety-bond statute on a sunny Scottsdale patio."],
                    "emotions": {"surface_emotion": "dry_unsurprised_irony", "hidden_underlying_emotion": "quiet_respect_for_romans_unbought_endurance"},
                    "needs": ["Send certified Irish CRO PDFs to Miriam and stay 100% off-shift clean"],
                    "intentions": "Email Miriam the public registry bundle and head cleanly to her Vegas shift.",
                    "internal_monologue": "Same Menlo Park money, third costume in twelve months. Good thing Roman kept his fingers off that sixty grand.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kyle",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet surprise and dignity opening a plain state Treasury envelope after work.",
                    "whole_life_pressure": "Mesa hauling route plus two bald rear tires on his financed pickup.",
                    "sensory_perceptions": {"sight": "State of Arizona Treasury check reading '$685.00 - Pro-Rata Restitution Batch 4.'", "hearing": "Screen door slapping shut in Mesa heat.", "touch_and_kinesthetics": "Crisp perforated check paper between oil-smudged fingers.", "smell": "Dusty pickup cab.", "taste": "Cold water."},
                    "triggered_memories": ["Beat 182 hearing Roman warn him state restitution checks move slow and never bring magic windfalls."],
                    "emotions": {"surface_emotion": "grounded_unsurprised_relief", "hidden_underlying_emotion": "quiet_pride_bringing_it_to_mondays_coop_meeting"},
                    "needs": ["Deposit his honest $685 pro-rata recovery and decide rationally what he can afford for Monday's co-op tally"],
                    "intentions": "Show Roman and Marcus the honest state check Monday afternoon.",
                    "internal_monologue": "Forty-nine cents on the dollar, just like Roman said. Covers two rear tires and still leaves two hundred bucks honest if the co-op math holds.",
                    "offscreen_activity": "Receives his realistic pro-rata $685 Arizona AG consumer-restitution check in his Mesa mailbox after 36+ days in the verified state batch.",
                },
            ],
        },
        "screenplay_beat": {"script": s268},
        "player_handoff": {
            "active_dilemma": "Dennis, Maya, and Valeria just proved Harborline's 2:00 AM `hl-peak-02` affiliate hub (`Northstar Referrals DAC`) is 80%-owned by former Alder institutional funds, and Miriam requested a June 24 Brussels briefing with Hendrik Vermeulen. Now Monday June 21 brings Scottsdale's moment of truth on the co-op math.",
            "prompt": "Sit down Monday June 21 inside Ray's roastery with Marcus, Luis, Kyle, Evan, and Carl to log your earned mid-June net, see Kyle's honest state restitution check, and confront the brutal $15,200 shortfall on Alicia Ortiz's $26,400 escrow.",
        },
    }
    beats.append((p268, b268))

    return beats


def _build_beats_269_272() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 269: Six Hundred Eighty-Five Dollars & The Shortfall
    # (Mon Jun 21, 2027, 4:45 PM MST / 7:45 PM EDT / 23:45 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p269 = (
        "Three days, four hours, and thirty minutes later at Monday, June 21, 2027 at 4:45 PM MST (7:45 PM EDT, 23:45 UTC), late-afternoon desert glare warms Ray Mendoza's Scottsdale roastery right after Marcus transfers nine hundred dollars in earned mid-June twelve-chair workshop net after his split, Ray's utilities, and tax reserve, bringing my liquid checking honestly from three thousand six hundred forty-four up to four thousand five hundred forty-four dollars with zero windfalls. "
        "Spread across Ray's cedar counter beside Marcus's stark co-op feasibility spreadsheet sits a plain Arizona Treasury check Kyle just pulled from his Mesa mailbox thirty-six days into the state's verified restitution batch, alongside Luis Herrera's bakery projections, Evan Prieto, and Carl Hendricks up from Tempe. "
        "Looking calmly at Kyle's modest state check first before facing Marcus's red ink on the August fifteenth escrow column, I keep every figure in broad daylight: "
        "\"Mid-June net cleared nine hundred clean, lifting my checking honestly to four thousand five hundred forty-four ahead of Ray's July first rent. "
        "First, Kyle, hold up that state envelope so everybody sees what real life actually pays: six hundred eighty-five dollars pro-rata out of fourteen hundred, zero Hollywood windfall, enough for two new rear pickup tires with zero pressure from this table to put a nickel into any lease. "
        "Now stop hovering over your yellow highlighter, Marcus, and read every man here the exact August fifteenth bottom line: after Luis's roastery savings and honest member shares, how far short of Alicia Ortiz's twenty-six thousand four hundred dollars are we actually standing, and what does that plain McDowell Road room cost?\""
    )
    s269 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE AFTERNOON",
        "",
        "Afternoon sun crosses cedar. KYLE sets a $685 Arizona Treasury check beside MARCUS's red-inked co-op sheet, LUIS HERRERA, EVAN PRIETO, CARL HENDRICKS, and RAY MENDOZA. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_4544_after_900_mid_june_workshop_net"}, "Earned mid-June 12-chair workshop net (+$900) lifts Roman's checking balance to $4,544"),
        "",
        "ROMAN",
        "Mid-June net cleared nine hundred clean, lifting my checking honestly to four thousand five hundred forty-four ahead of Ray's July first rent. First, Kyle, hold up that state envelope so everybody sees what real life actually pays: six hundred eighty-five dollars pro-rata out of fourteen hundred, zero Hollywood windfall, enough for two new rear pickup tires with zero pressure from this table to put a nickel into any lease. Now stop hovering over your yellow highlighter, Marcus, and read every man here the exact August fifteenth bottom line: after Luis's roastery savings and honest member shares, how far short of Alicia Ortiz's twenty-six thousand four hundred dollars are we actually standing, and what does that plain McDowell Road room cost?",
        "",
        "Kyle grins dryly, folding his state check neatly beside his truck keys.",
        "",
        "KYLE",
        "Forty-nine cents on the dollar from an unbonded estate, Roman, exactly like you warned me in March. Four-eighty buys two honest rear tires for my Mesa route, and I can still put two hundred bucks into a neighborhood co-op share without touching rent. Just don't build a monument to a coffee counter if the math snaps our backs. "
        + sc("W", "person_or_agent", "npc_kyle", 25, {"emotional": "grounded_unbought_pride -> steady_practical_peer", "knowledge_gained": "received_honest_685_pro_rata_arizona_ag_restitution_check"}, "Kyle receives realistic partial $685 pro-rata Arizona AG restitution check, covering truck tires with optional $200 co-op share"),
        "",
        "Marcus turns his printed spreadsheet sharply toward Roman, voice clipped and unsparing.",
        "",
        "MARCUS",
        "Listen to Kyle, Roman, because here is the cold arithmetic nobody gets to charm away! Between Luis's wholesale savings, my own two-thousand-dollar pledge, your realistic cash buffer, Kyle, Evan, Carl's Tempe regulars, and eight Scottsdale seats, our total honest debt-free pool by August fifteenth is eleven thousand two hundred dollars! That leaves us FIFTEEN THOUSAND TWO HUNDRED DOLLARS SHORT of Alicia Ortiz's twenty-six-thousand-four-hundred-dollar escrow! "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 50, {"activation_status": "firing", "intensity_level": "11200_honest_pool_leaves_stark_15200_shortfall_on_26400_aug_15_escrow"}, "Honest neighborhood co-op tally totals $11,200, exposing a stark $15,200 shortfall against August 15's $26,400 escrow", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
        "",
        "MARCUS",
        "Meanwhile, three miles south off McDowell Road sits a plain six-hundred-square-foot stucco office room next to a print shop: fourteen hundred fifty a month flat, two thousand nine hundred deposit, zero triple-net surprises, zero pilates chain breathing down our necks! I am telling you straight as your partner: stop clinging to Ray's brick out of nostalgia and look at McDowell before we burn every dollar we earned! "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "hard_eyed_unbought_solidarity -> fierce_pragmatic_pushback"}, "Marcus pushes hard for relocating cleanly to a $1,450/mo McDowell Road room rather than bleeding dry for Scottsdale brick"),
        "",
        "LUIS HERRERA",
        "He isn't wrong on your side, Roman. Without this slab I probably move Ray's roasting drum into a small Tempe industrial bay for nineteen hundred a month and lose the walk-in retail glass, yet my kids eat every night either way.",
        "",
        "RAY MENDOZA",
        "Eleven thousand two hundred is honest money, fifteen two short is honest math, and Marcus just saved you from lying to yourself. Take three weeks before August, kid: keep checking whether a local bakery or Tempe credit union bridges clean without strings, or walk out of this brick October first with your heads high and zero debt.",
    ])
    b269 = {
        "turn_metadata": {
            "beat_id": 269,
            "scene_title": "Six Hundred Eighty-Five Dollars & The Shortfall",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-06-21T23:45:00Z",
            "in_world_day_label": "Monday, Jun 21, 2027 - 4:45 PM MST / 7:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 4 hours 30 minutes",
            "calendar_check": "Advances monotonically +3d4h30m from Beat 268 (2027-06-18T19:15Z -> 2027-06-21T23:45Z = Mon Jun 21, 4:45 PM MST).",
            "why_cut_here": "Cuts right after Kyle's realistic $685 pro-rata restitution check lands honestly, Marcus reveals the brutal $15,200 co-op escrow shortfall ($11,200 pooled vs. $26,400 needed), and Marcus demands they seriously weigh relocating to a plain $1,450/mo room off McDowell Road.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus wants Roman to abandon sentimental attachment to Ray's Scottsdale slab and accept a plain $1,450/mo McDowell room; Roman wants to see whether honest neighborhood structure can save both Luis's roaster and twelve chairs without strings.",
                    "what_if_they_fail": "They overextend on Scottsdale retail rent or lose the shared roastery-and-chairs anchor on October 1.",
                    "why_now": "June 21 marks the honest co-op tally date set in Beat 264, 55 days ahead of August 15.",
                },
                "value_charge_flip": "coop_viability: hopeful_solidarity -> stark_15200_reality_gap",
                "active_opposition_and_clock": "$15,200 shortfall against August 15 $26,400 ROFR + competing luxury pilates LOI + Thursday June 24 Brussels DSA consultation.",
                "someone_behaves_badly": "Marcus pushes hard and sharply across cedar wood, calling out Roman's nostalgia for Ray's Scottsdale brick in front of the entire circle.",
            },
            "core_problem": "IS: Honest working-class pooling raises $11,200, real dignity, yet $15,200 short of Scottsdale commercial escrow, while a plain $1,450/mo McDowell room solves rent cleanly at the cost of splitting Luis's roaster from the twelve chairs. SHOULD: Never lie about arithmetic to save a beloved room.",
            "pressure_and_dilemma": "Either find an honest, zero-strings local bridge (e.g., neighborhood credit union / bakery sub-partner) before August 15, or accept Marcus's rational move to McDowell Road and let Ray's slab go with pride.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ten days left until Hannah's July 1 fellowship decision; zero editorial crossover."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "The $15,200 shortfall makes Roman's Beat 264 refusal of Bergmann's $60,000 grant sting with real economic weight."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Legacy reckoning sharpens: does twelve chairs need Ray's brick, or is the craft portable anywhere folding steel chairs fit?"},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Exact $11,200 vs. $26,400 ($15,200 gap) logged cleanly beside the $1,450/mo McDowell Road fallback."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $4,544 (+$900 mid-June net)", "Kyle received an honest $685 pro-rata Arizona restitution check (49 cents on the dollar)", "Honest neighborhood pool totals $11,200, leaving a $15,200 gap on Alicia Ortiz's $26,400 escrow", "A plain $1,450/mo McDowell Road office sits 3 miles south with $2,900 deposit"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet realization that Marcus may be completely right about McDowell Road"],
                    "must_not_know": ["Hendrik Vermeulen's hardest philosophical question waiting Thursday June 24"],
                    "nested_tom": ["Roman sees Ray respects Marcus for refusing to let sentiment bankrupt the room."],
                },
                "npc_kyle": {
                    "knows": ["His $685 Arizona state restitution check cleared realistically", "Pickup rear tires cost $480 leaving $200 safe for an optional co-op share"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride that he didn't expect a magic payout and kept his word"],
                    "must_not_know": ["Details of Roman's June 24 Brussels consultation"],
                    "nested_tom": ["Kyle knows Roman never wanted him stretching his pickup budget for a Scottsdale zip code."],
                },
                "npc_marcus": {
                    "knows": ["$11,200 pooled vs. $26,400 needed = $15,200 shortfall", "$1,450/mo McDowell Road room is solvent on Day One without debt"],
                    "falsely_believes": ["Roman still secretly wants to save Ray's brick if possible"],
                    "hides": ["Real affection for Ray's roastery that makes saying 'leave' hurt him too"],
                    "must_not_know": ["What Brussels will demand of Roman on Thursday June 24"],
                    "nested_tom": ["Marcus knows Luis will survive cleanly in Tempe if they part amicably."],
                },
            },
            "cause_and_effect": "Rejecting Harborline's $60,000 grant in Beat 264 forced real local accounting -> Because Marcus, Luis, Kyle, and Carl pool $11,200 honestly -> They confront a real $15,200 shortfall against Scottsdale brick alongside a solvent $1,450/mo McDowell Road alternative, proving independence carries real material stakes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Receives a massive surprise punitive-damages check and heroically saves the whole building.",
                    "original_chosen_reaction": "Holds up a realistic 49-cent-on-the-dollar $685 pro-rata state check, allocates $480 to bald rear pickup tires first, and offers $200 only if the math doesn't break anyone's back.",
                    "new_light_reframe": "Honors zero-windfall realism across all five seasons.",
                    "voice_fingerprint_check": "Pure Kyle ('Forty-nine cents on the dollar', 'two honest rear tires for my Mesa route', 'monument to a coffee counter').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Tests his own pride honestly: does he love twelve honest chairs, or does he love the cinematic look of Ray's coffee shop?",
                    "whole_life_pressure": "Checking $4,544; Thursday June 24 Brussels DSA video consultation with Hendrik Vermeulen; July 1 $1,100 rent in 10 days.",
                    "sensory_perceptions": {"sight": "Red ink circling '$15,200 SHORTFALL' right beside Kyle's perforated $685 state check.", "hearing": "Marcus's blunt cadence echoing off warm brick.", "touch_and_kinesthetics": "Cool steel chair frame against his knee.", "smell": "Guatemalan roast and dry cedar.", "taste": "Dark coffee."},
                    "triggered_memories": ["Beat 45 refunding $900 out of $2,800 in front of Ray Mendoza to keep the room honest."],
                    "emotions": {"surface_emotion": "sober_self_examining_calm", "hidden_underlying_emotion": "deep_gratitude_for_partners_who_tell_him_hard_truths"},
                    "needs": ["Keep both options honest through July while preparing certified public copies for Thursday's Brussels consultation"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kyle",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet self-respect; zero lingering shame from February's Meridian NDA.",
                    "whole_life_pressure": "Tire shop appointment tomorrow morning before his Mesa hauling route.",
                    "sensory_perceptions": {"sight": "State of Arizona seal folded crisp beside his truck keys.", "hearing": "Ray chuckling dryly at his honesty.", "touch_and_kinesthetics": "Worn work-boot soles planted solid on concrete.", "smell": "Coffee chaff.", "taste": "Iced water."},
                    "triggered_memories": ["Beat 154 staring at the concrete floor thinking he had ruined everything by signing to save his truck."],
                    "emotions": {"surface_emotion": "steady_practical_peer", "hidden_underlying_emotion": "quiet_pride_at_how_far_he_has_come_since_january"},
                    "needs": ["Buy two rear tires tomorrow and help Roman haul chairs wherever they land in October"],
                    "intentions": "Deposit his $685 check on the way back to Mesa.",
                    "internal_monologue": "Six eighty-five isn't a lottery ticket, and it's mine clean. Glad Marcus didn't let us sign a doomed Scottsdale lease.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp European institutional focus preparing Europe's flagship DSA systemic-risk test.",
                    "whole_life_pressure": "Balancing legal precision under DSA Articles 25 & 34 against free-expression critics in Brussels and Washington.",
                    "sensory_perceptions": {"sight": "Fourteen signed Berlin/Antwerp HTTP captures stacked beside Grant Halstead's 'Open-Source Empathy at Scale' paper.", "hearing": "Brussels rain tapping high DG CONNECT windows.", "touch_and_kinesthetics": "Spectacles resting neatly beside his blue docket folder.", "smell": "Strong Belgian coffee.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 227 listening to Roman draw the bright statutory line between honest craft and covert brokerage."],
                    "emotions": {"surface_emotion": "measured_regulatory_rigor", "hidden_underlying_emotion": "deep_philosophical_curiosity_about_clean_synthetic_mirrors"},
                    "needs": ["Test Roman and Priya Thursday June 24 on both legal brokerage proof and the deeper question of free empathetic AI"],
                    "intentions": "Convene Thursday's formal public-record EU technical consultation.",
                    "internal_monologue": "Halstead's white paper collapses the second Dublin's Northstar Referrals hits the docket. The harder question is what happens if Bergmann strips the ads out tomorrow.",
                    "offscreen_activity": "Reviews Miriam Cho's certified Irish CRO bundle and Dennis's 14 European captures ahead of Thursday June 24's consultation.",
                },
            ],
        },
        "screenplay_beat": {"script": s269},
        "player_handoff": {
            "active_dilemma": "Checking sits honestly at $4,544 (+$900 mid-June net), Kyle received his realistic $685 pro-rata state check, and Scottsdale's co-op tally exposed a stark $15,200 shortfall against August 15's $26,400 escrow beside Marcus's solvent $1,450/mo McDowell Road fallback. Now Thursday June 24 brings Brussels.",
            "prompt": "Pay your certified EU public-record copy fees and join EU DSA Rapporteur Hendrik Vermeulen, Miriam Cho, and Seattle-based Priya Subramanian on Thursday June 24 to answer Europe's hardest question about free synthetic mirrors versus twelve folding chairs.",
        },
    }
    beats.append((p269, b269))

    # =========================================================================
    # BEAT 270: Article Twenty-Five Meets Zurich
    # (Thu Jun 24, 2027, 10:30 AM MST / 1:30 PM EDT / 7:30 PM CEST / 17:30 UTC - Roman's Phoenix Kitchen / Video)
    # =========================================================================
    p270 = (
        "Two days, seventeen hours, and forty-five minutes later at Thursday, June 24, 2027 at 10:30 AM MST (10:30 AM PDT in Seattle, 1:30 PM EDT in New York, 7:30 PM CEST in Brussels, 17:30 UTC), I log one hundred thirty-four dollars in certified public-record translation and apostille copy fees for our European filing, bringing my honest solvent checking balance from four thousand five hundred forty-four down to four thousand four hundred ten dollars ahead of July first rent. "
        "On my Phoenix kitchen laptop connect European Commission Digital Services Act Rapporteur Hendrik Vermeulen (fifty-one, crisp spectacles in Brussels), Miriam Cho at Chambers Street, and Priya Subramanian dialing cleanly on her personal phone from a sunny public Seattle park bench on her lunch hour so her medical-acoustics employer remains one hundred percent insulated from any regulatory docket. "
        "Setting Dennis's fourteen signed European `hl-peak-zero-two` captures beside Valeria's certified Irish registry sheet linking Northstar Referrals DAC to former Alder institutional funds, I speak flatly onto Vermeulen's public consultation record: "
        "\"One hundred thirty-four bucks in certified public-record copy fees paid out of pocket, Rapporteur Vermeulen, zero outside sponsors, and Ms. Subramanian is joining strictly on her personal lunch hour wholly separate from her Seattle employer. "
        "You have all fourteen signed European overnight captures proving Harborline AI's `hl-peak-zero-two` tag steers two a.m. emotional peaks into unlabelled eighteen-percent affiliate links through Dublin's Northstar Referrals DAC, eighty-percent owned by former Alder Social Systems institutional funds. "
        "Grant Halstead's white paper calling that 'open-source empathy' just died on public Irish paper. "
        "Tell Ms. Cho and me straight whether Brussels has enough under Articles Twenty-Five and Thirty-Four, and ask whatever hard question you have been holding behind your spectacles.\""
    )
    s270 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert sun hits oak beside Roman's $4,410 ledger. On video: HENDRIK VERMEULEN in Brussels, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN on a Seattle park bench. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_4410_after_134_eu_dsa_certified_public_copy_fees"}, "Roman pays $134 in certified EU public-record copy/translation fees ($4,544 -> $4,410 checking)"),
        "",
        "ROMAN",
        "One hundred thirty-four bucks in certified public-record copy fees paid out of pocket, Rapporteur Vermeulen, zero outside sponsors, and Ms. Subramanian is joining strictly on her personal lunch hour wholly separate from her Seattle employer. You have all fourteen signed European overnight captures proving Harborline AI's `hl-peak-zero-two` tag steers two a.m. emotional peaks into unlabelled eighteen-percent affiliate links through Dublin's Northstar Referrals DAC, eighty-percent owned by former Alder Social Systems institutional funds. Grant Halstead's white paper calling that 'open-source empathy' just died on public Irish paper. Tell Ms. Cho and me straight whether Brussels has enough under Articles Twenty-Five and Thirty-Four, and ask whatever hard question you have been holding behind your spectacles.",
        "",
        "Hendrik Vermeulen taps the certified Irish CRO printout twice.",
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "Evidentiary sufficiency is beyond dispute, Mr. Halek. Under Articles Twenty-Five and Thirty-Four, undisclosed commercial brokerage disguised as empathetic reflection on forty thousand Europeans warrants a formal systemic-risk docket, which my directorate opens July first. "
        + sc("W", "person_or_agent", "npc_hendrik_vermeulen", 25, {"knowledge_gained": "verified_hl_peak_02_and_northstar_dac_for_july_1_formal_dsa_systemic_risk_docket"}, "Hendrik Vermeulen confirms evidentiary sufficiency for a July 1 formal EU DSA systemic-risk enforcement docket"),
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "Now hear the harder European question before August, Mr. Halek, because Brussels will not survive court review on sentiment alone. Suppose tomorrow Doctor Lukas Bergmann cuts Northstar Referrals DAC loose, strips every eighteen-percent affiliate link out of Harborline AI, and runs a purely foundation-funded free companion trained on your Creative Commons twelve-chair guide. European law cannot outlaw a genuinely free empathetic mirror. Tell me plainly: if hidden brokerage disappears, what is actually lost when forty thousand lonely men talk to a flawless machine instead of twelve folding chairs?",
        "",
        "Priya leans lightly over her Seattle thermos.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "From an audio and human-systems desk, Rapporteur: a machine never has its own bad Tuesday, never pushes back on your ego at the wrong hour, and never risks walking away from the table. When you strip all human friction out of connection so a user feels understood at two a.m. for free, you don't cure loneliness; you atrophy the exact muscle required to sit across from a real neighbor who can say no! "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "grounded_new_start_pride -> lucid_philosophical_sharpness"}, "Priya articulates from Seattle why frictionless free AI atrophies real human relational capacity"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "And legally, Rapporteur, Harborline did NOT strip out Northstar Referrals DAC! Until Lukas Bergmann shuts off `hl-peak-zero-two` and severs Pinecrest's hidden eighteen-percent funnel, Brussels is prosecuting deceptive dark-pattern brokerage, not clean philosophy. Confirm our July first docket notice goes strictly through public EU channels, because zero private lines cross toward Manhattan's press desks. "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "vermeulen_prepares_july_1_formal_dsa_systemic_risk_docket_posing_clean_mirror_challenge"}, "Vermeulen locks July 1 formal EU DSA docket while framing Season 5's ultimate philosophical test", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah", "npc_lukas_bergmann", "npc_maren_lindner"]),
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "Strictly public Official Journal posting on July first, Counselor. Prepare your honest answer on the clean mirror before August in Brussels, Mr. Halek, because Doctor Bergmann is far smarter than your American lobbyists.",
    ])
    b270 = {
        "turn_metadata": {
            "beat_id": 270,
            "scene_title": "Article Twenty-Five Meets Zurich",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-06-24T17:30:00Z",
            "in_world_day_label": "Thursday, Jun 24, 2027 - 10:30 AM MST / 7:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 17 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d17h45m from Beat 269 (2027-06-21T23:45Z -> 2027-06-24T17:30Z = Thu Jun 24, 10:30 AM MST / 7:30 PM CEST).",
            "why_cut_here": "Cuts right after Vermeulen confirms Brussels will open a formal DSA systemic-risk docket on July 1, the exact day of Hannah's fellowship decision, and poses Season 5's defining philosophical challenge about a 'clean free mirror' without ads.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Brussels to open a formal Article 25/34 enforcement docket on `hl-peak-02`; Vermeulen wants an intellectually bulletproof distinction between unlawful brokerage and lawful free empathetic AI.",
                    "what_if_they_fail": "If Bergmann strips out the ads, Europe's legal case narrows unless Roman articulates the real human line.",
                    "why_now": "Seven days before July 1's synchronized EU docket launch and Hannah's Brussels fellowship deadline.",
                },
                "value_charge_flip": "regulatory_scope: straightforward_fraud_case -> deepest_human_vs_ai_reckoning",
                "active_opposition_and_clock": "July 1 formal EU Official Journal docket launch + July 1 Hannah fellowship decision + July 1 $1,100 studio rent.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Prosecuting Northstar Referrals DAC's hidden 18% affiliate brokerage is legally clean under DSA Article 25, yet Vermeulen exposes the deeper final-season crux: what if Bergmann strips out every ad and builds a genuinely free, frictionless synthetic mirror? SHOULD: Real human connection requires mutual risk, real friction, and another free adult who can walk away.",
            "pressure_and_dilemma": "Win the legal fight against undisclosed brokerage while preparing to defend authentic human friction against the most benevolent possible version of free AI in Brussels.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Miriam insists Brussels's July 1 docket notice hits strictly public EU channels so zero private leak touches Hannah's July 1 decision."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Vermeulen verifies `hl-peak-02` and Northstar Referrals DAC for July 1 formal enforcement while posing the 'clean free mirror' test."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "July 1 now converges three events on the exact same Thursday: Ray's July 1 rent, Hannah's fellowship decision, and Brussels's Official Journal launch."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Paying $134 certified EU fees brings checking to $4,410 ahead of July 1 rent while August 15's $15,200 shortfall still hangs over Scottsdale."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits at $4,410 after -$134 certified EU public-record copy fees", "Brussels opens a formal DSA Article 25/34 systemic-risk enforcement docket on July 1", "Vermeulen warned Bergmann is far smarter than American lobbyists and challenged Roman on the 'clean mirror' question"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps July 1's Brussels Official Journal date completely sealed from Hannah until public release"],
                    "must_not_know": ["Maren Lindner is about to be overruled in Zurich over Harborline's July 15 150,000-user U.S. expansion"],
                    "nested_tom": ["Roman realizes Priya's point about 'atrophying the muscle to sit across from someone who can say no' is the exact thesis of all five seasons."],
                },
                "npc_hendrik_vermeulen": {
                    "knows": ["14 signed EU captures + Irish CRO Northstar Referrals DAC records satisfy Articles 25 & 34", "Formal docket opens July 1 via Official Journal"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine respect for Priya's concise human-friction insight"],
                    "must_not_know": ["Private details of Roman's relationship with Pacific Monthly's lead transatlantic reporter"],
                    "nested_tom": ["Vermeulen expects Lukas Bergmann to pivot rhetorically toward clean foundation-funded AI if brokerage gets blocked."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Joined strictly on personal Seattle lunch hour with zero employer overlap", "Brussels opens formal enforcement July 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet happiness at speaking freely without Valley NDAs"],
                    "must_not_know": ["What Hannah decides on July 1 regarding Claire's fellowship"],
                    "nested_tom": ["Priya knows Roman heard every word of her human-friction insight and will carry it straight into Brussels."],
                },
            },
            "cause_and_effect": "Valeria and Dennis linked `hl-peak-02` to Northstar Referrals DAC in Beat 268 -> Because Roman and Miriam present certified public records to Hendrik Vermeulen alongside Priya's Seattle insight -> Brussels locks a July 1 formal DSA enforcement docket straight onto Hannah's July 1 decision day.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "obvious_cliche_reaction": "Promises dramatically to shut down all AI companions across Europe.",
                    "original_chosen_reaction": "Confirms strict legal prosecution of undisclosed brokerage under Articles 25/34, then presses Roman honestly on the limits of law: European statutes cannot ban a genuinely free, ad-free empathetic mirror.",
                    "new_light_reframe": "Elevates the final season beyond legal takedowns into a genuine examination of what makes human presence irreplaceable.",
                    "voice_fingerprint_check": "Pure Hendrik Vermeulen ('Evidentiary sufficiency is beyond dispute', 'European law cannot outlaw a genuinely free, non-commercial empathetic mirror', 'Official Journal posting').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep thematic resonance: everything since Beat 1's walnut bar comes down to whether real human friction beats painless simulation.",
                    "whole_life_pressure": "Checking $4,410; Ray's $1,100 July 1 rent due in 7 days; Hannah's July 1 decision in 7 days.",
                    "sensory_perceptions": {"sight": "Three video frames glowing over plain oak beside his $4,410 spiral ledger.", "hearing": "Priya's clear voice over Seattle rain and Vermeulen's calm Belgian English.", "touch_and_kinesthetics": "Warm oak under his ringless palm.", "smell": "Fresh dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 256 watching the stranger on Franklin Avenue flip his AI chat phone face-down to laugh awkwardly with the bartender."],
                    "emotions": {"surface_emotion": "lucid_philosophical_resolve", "hidden_underlying_emotion": "bracing_quietly_for_july_firsts_atlantic_wall"},
                    "needs": ["Pay Ray's July 1 rent cleanly next Thursday and face Pacific Monthly's formal recorded ethics bridge on Hannah's decision day"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "entity_type": "human",
                    "unconscious_effects": "Careful institutional rigor balancing legal precedent with genuine human curiosity.",
                    "whole_life_pressure": "Finalizing July 1 Official Journal notice for Case DSA-27-0914 before Brussels summer recess.",
                    "sensory_perceptions": {"sight": "Certified Irish registry pages aligned neatly beside his reading glasses.", "hearing": "Priya naming relational muscle atrophy.", "touch_and_kinesthetics": "Cool tabletop under folded fingers.", "smell": "Strong coffee and Brussels summer rain.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 227 hearing Roman distinguish honest craft from covert brokerage."],
                    "emotions": {"surface_emotion": "measured_regulatory_rigor", "hidden_underlying_emotion": "respect_for_witnesses_who_answer_hard_questions_plainly"},
                    "needs": ["Publish Case DSA-27-0914 cleanly on July 1 and summon both Bergmann and Roman for late August"],
                    "intentions": "Sign off on the Official Journal systemic-risk notice for July 1 release.",
                    "internal_monologue": "An engineer in Seattle just stated the core defect of synthetic intimacy in two sentences. August in Brussels is going to be remarkable.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, unsentimental certainty finalizing her July 1 decision.",
                    "whole_life_pressure": "Wrapping final Q2 pieces under the 30% cut (expiring June 30) and preparing to tell Claire yes on July 1.",
                    "sensory_perceptions": {"sight": "Claire's autumn NY-Brussels fellowship contract resting on her West 23rd desk.", "hearing": "Manhattan office hum.", "touch_and_kinesthetics": "Felt-tip pen resting across the signature line.", "smell": "Paper and seltzer.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 267 watching Roman argue over fresh limes in Phoenix and feeling steady enough to cross an ocean."],
                    "emotions": {"surface_emotion": "clear_eyed_career_resolve", "hidden_underlying_emotion": "bracing_for_the_firewall_to_snap_back_shut_july_1"},
                    "needs": ["Let Q2 close cleanly June 30 and deliver her formal yes to Claire and Arthur on July 1"],
                    "intentions": "Schedule July 1's formal recorded ethics check with Claire and Arthur Glick so Roman hears the compliance line clean.",
                    "internal_monologue": "Seven days left on the thirty-percent cut. July first I sign Brussels, and we hold the line across an ocean without shrinking.",
                    "offscreen_activity": "Reviews final Q3/Q4 Brussels fellowship terms on West 23rd Street ahead of June 30 budget restoration and July 1 formal sign-off.",
                },
            ],
        },
        "screenplay_beat": {"script": s270},
        "player_handoff": {
            "active_dilemma": "Checking sits honestly at $4,410 after $134 certified EU copy fees, and Hendrik Vermeulen confirmed Brussels will publish its formal DSA systemic-risk enforcement docket on Thursday, July 1, the exact morning of Ray Mendoza's July 1 studio rent and Hannah's formal decision on Claire Bennett's autumn NY-Brussels fellowship.",
            "prompt": "Pay Ray Mendoza's $1,100 July 1 rent on Thursday morning, then step onto West 23rd Street's formal recorded ethics bridge with Claire Bennett, Arthur Glick, and Hannah Cole as Claire's 30% cut lifts and Hannah delivers her July 1 decision.",
        },
    }
    beats.append((p270, b270))

    # =========================================================================
    # BEAT 271: July First on Cedar & West Twenty-Third
    # (Thu Jul 1, 2027, 9:15 AM MST / 12:15 PM EDT / 16:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p271 = (
        "Six days, twenty-two hours, and forty-five minutes later at Thursday, July 1, 2027 at 9:15 AM MST (12:15 PM EDT, 16:15 UTC), I write out Ray Mendoza's July first studio rent check for one thousand one hundred dollars cleanly on the first of the month, bringing my liquid checking honestly from four thousand four hundred ten down to three thousand three hundred ten dollars with zero debt and zero windfalls. "
        "Ten minutes later, as Ray steps cleanly out front to unload roasted bags so my back-room table stays strictly private, Pacific Monthly's formal recorded ethics bridge connects on speakerphone with Claire Bennett, General Counsel Arthur Glick, and Hannah Cole on West Twenty-Third Street, twenty-four hours after Claire's thirty-percent Q-two travel cut expired on June thirtieth, and on the exact morning European Commission Official Journal alerts are queuing in Brussels. "
        "Keeping my ringless left hand flat on cedar and zero private Zurich tips anywhere on my tongue, I open strictly onto Arthur's live tape: "
        "\"July first rent cleared clean to Ray Mendoza for eleven hundred flat, leaving three thousand three hundred ten dollars in checking, and the back room is completely empty, Claire, Arthur, Hannah. "
        "Zero non-public legal facts from my side are crossing this wire. "
        "Yesterday June thirtieth closed out your thirty-percent Q-two travel cut, and today is July first. "
        "Put Pacific Monthly's formal autumn decision and whatever editorial firewall Arthur needs straight onto the tape right now, Hannah, without softening a single mile of it for my sake.\""
    )
    s271 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "RAY MENDOZA folds Roman's $1,100 July 1 rent check beside his $3,310 ledger and steps out front. Roman taps speakerphone: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.). "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_3310_after_1100_july_1_rent_to_ray"}, "Roman pays Ray Mendoza's $1,100 July 1 rent on time ($4,410 -> $3,310 checking)"),
        "",
        "ROMAN",
        "July first rent cleared clean to Ray Mendoza for eleven hundred flat, leaving three thousand three hundred ten dollars in checking, and the back room is completely empty, Claire, Arthur, Hannah. Zero non-public legal facts from my side are crossing this wire. Yesterday June thirtieth closed out your thirty-percent Q-two travel cut, and today is July first. Put Pacific Monthly's formal autumn decision and whatever editorial firewall Arthur needs straight onto the tape right now, Hannah, without softening a single mile of it for my sake.",
        "",
        "Hannah speaks cleanly into the West Twenty-Third Street microphone, steady and completely unhedged.",
        "",
        "HANNAH (V.O.)",
        "On Arthur's formal record, July first at twelve-seventeen Eastern: I accepted Claire Bennett's autumn New York-Brussels Transatlantic Digital Services Act Enforcement Fellowship ten minutes ago. I report to Manhattan August first and deploy to Brussels August eighteenth for Europe's first live systemic-risk AI enforcement cycle. Neither of us shrinks our craft, Halek, and thank you for never once asking me to blink. "
        + sc("W", "person_or_agent", "npc_hannah", 50, {"social_relational": "formally_accepts_autumn_ny_brussels_dsa_fellowship_deploying_august_18", "emotional": "clear_eyed_career_resolve -> unbought_transatlantic_command"}, "Hannah formally accepts Claire's autumn New York-Brussels DSA enforcement fellowship on July 1"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Confirmed, Mr. Halek. Our thirty-percent Q-two travel cut expired at midnight June thirtieth cleanly as promised, Q-three investigative travel funding is restored in full, and Hannah leads our European coverage without Samira stretched across two oceans. Now listen carefully to why Arthur requested this bridge today instead of next Monday.",
        "",
        "Paper rustles sharply beside Arthur Glick's Manhattan microphone.",
        "",
        "ARTHUR GLICK (V.O.)",
        "At eleven-forty-five Eastern, thirty minutes ago, the European Commission's Official Journal posted an advance public docket notice opening Europe's flagship Article Twenty-Five and Thirty-Four systemic-risk investigation targeting Zurich startup Harborline AI and referencing an open-source Arizona communication syllabus! That puts your work and Hannah's lead Brussels fellowship straight back inside the exact same investigative frame! "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "editorial_wall_reactivated_across_atlantic_following_july_1_brussels_fellowship_and_eu_docket"}, "Arthur Glick reactivates the strict editorial firewall across the Atlantic as Hannah accepts Brussels and Europe targets Harborline AI", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "ARTHUR GLICK (V.O.)",
        "Effective immediately under your standing Bi-Coastal Daylight Pact, our formal editorial firewall reactivates across the Atlantic: zero work facts, zero Brussels source chatter, zero Zurich legal memos crossing between you and Ms. Cole until the European docket closes, with any personal visit logged in writing in advance and upfront transparency disclosure on every Brussels byline.",
        "",
        "HANNAH (V.O.)",
        "Signed and understood, Arthur. Twelve hours of peacetime left before Brussels starts eating our calendar again, Mr. Halek; check your personal text once we hang up, keep your Scottsdale chairs upright, and I will see you across an ocean if that's what autumn demands. Bridge closed.",
    ])
    b271 = {
        "turn_metadata": {
            "beat_id": 271,
            "scene_title": "July First on Cedar & West Twenty-Third",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-07-01T16:15:00Z",
            "in_world_day_label": "Thursday, Jul 1, 2027 - 9:15 AM MST / 12:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 days 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +6d22h45m from Beat 270 (2027-06-24T17:30Z -> 2027-07-01T16:15Z = Thu Jul 1, 9:15 AM MST / 12:15 PM EDT).",
            "why_cut_here": "Cuts right after Roman pays July 1 rent ($3,310 checking), Claire's 30% cut lifts, Hannah formally accepts the autumn NY-Brussels fellowship deploying August 18, and Arthur Glick snaps the editorial firewall back up across the Atlantic on news of the Official Journal Harborline notice.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants to claim her earned Brussels fellowship cleanly on July 1 without shrinking; Claire and Arthur want airtight transatlantic firewall protection before Europe's Official Journal docket drops.",
                    "what_if_they_fail": "One sloppy back-channel whisper across the Atlantic wrecks Hannah's flagship European fellowship.",
                    "why_now": "July 1 is Hannah's formal fellowship deadline, the day after Claire's Q2 travel cut expired June 30, and the exact day Brussels posts its Official Journal notice.",
                },
                "value_charge_flip": "bicoastal_pact: dormant_peacetime_wall -> live_transatlantic_firewall_activated",
                "active_opposition_and_clock": "August 18 Brussels deployment + August 15 Scottsdale $26,400 escrow + live EU Official Journal docket on Harborline AI.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Hannah takes the exact autumn NY-Brussels fellowship she earned, Claire restores full Q3 travel funding, and thirty minutes earlier Brussels opened Europe's flagship AI enforcement docket citing Roman's open-source syllabus, snapping Arthur Glick's firewall straight across an ocean. SHOULD: Honor both crafts at full wattage without blinking or bending the ethics wall.",
            "pressure_and_dilemma": "Celebrate Hannah's earned transatlantic leap with zero resentment while absorbing the immediate reactivation of the editorial firewall before August's twin deadlines.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Editorial wall formally reactivates across the Atlantic on Arthur Glick's tape while both reaffirm neither shrinks their craft."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "EU Official Journal advance notice targets Harborline AI and references an open-source Arizona communication syllabus."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "July 1 decision locks Hannah's August 18 Brussels deployment directly beside Ray's October 1 retirement clock."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "July 1 rent clears ($3,310 checking) with 45 days remaining until August 15's $26,400 escrow cutoff."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,310 after -$1,100 July 1 rent to Ray Mendoza", "Claire's 30% Q2 travel cut ended June 30 cleanly", "Hannah accepted the autumn NY-Brussels DSA fellowship deploying August 18", "EU Official Journal posted advance notice on Harborline AI, reactivating Arthur's strict editorial firewall"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing improperly; kept June 24's Vermeulen briefing completely off Manhattan's tape"],
                    "must_not_know": ["That Maren Lindner is about to message Miriam Cho from Zurich after being overruled on Harborline's July 15 150,000-user U.S. launch"],
                    "nested_tom": ["Roman hears genuine unbought pride in Hannah's voice and knows June 12-18 built enough bedrock to hold across the Atlantic."],
                },
                "npc_hannah": {
                    "knows": ["She formally accepted the autumn NY-Brussels DSA fellowship deploying August 18", "Full Q3/Q4 investigative funding is restored", "EU Official Journal notice on Harborline AI reactivates Arthur's strict editorial firewall immediately"],
                    "falsely_believes": ["None"],
                    "hides": ["Real quiet ache knowing peacetime lasted barely six weeks before the wall snapped back up"],
                    "must_not_know": ["Roman's June 24 briefing with Vermeulen or Maren Lindner's Zurich dissent"],
                    "nested_tom": ["Hannah knows Roman backed her July 1 decision without flinching for half a second."],
                },
                "npc_claire": {
                    "knows": ["30% Q2 cut expired June 30 cleanly", "Hannah accepted the Brussels fellowship", "Arthur locked the transatlantic firewall on tape"],
                    "falsely_believes": ["None"],
                    "hides": ["Rare genuine admiration for how cleanly Roman and Hannah hold ethics walls under pressure"],
                    "must_not_know": ["Any off-record legal strategy from Miriam Cho"],
                    "nested_tom": ["Claire knows Samira can now hold New York solid while Hannah owns Brussels."],
                },
            },
            "cause_and_effect": "June 30 closed Claire's Q2 travel cut and Vermeulen queued Brussels's July 1 Official Journal notice -> Because Hannah accepts the autumn NY-Brussels fellowship on July 1 -> Arthur Glick immediately reactivates the transatlantic editorial firewall right as Roman clears July 1 rent at $3,310 checking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Weeps apologetically about leaving Roman for Brussels.",
                    "original_chosen_reaction": "Announces her acceptance cleanly onto Arthur's tape with crisp ownership ('Neither of us shrinks our craft, Halek'), acknowledging the restored wall without drama.",
                    "new_light_reframe": "Honors her entire 5-season arc as an equal partner who never dims her work.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Neither of us shrinks our craft, Halek', 'Twelve hours of peacetime left before Brussels starts eating our calendar again').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unsentimental pride watching Hannah step onto the European stage she earned, paired with sharp clarity about the wall clicking shut.",
                    "whole_life_pressure": "Checking $3,310; 45 days to August 15 Scottsdale escrow; formal EU docket details arriving this afternoon.",
                    "sensory_perceptions": {"sight": "Clean $3,310 ink entry beside his ringless left hand on warm cedar.", "hearing": "Hannah's steady voice and Claire's crisp confirmation over speakerphone.", "touch_and_kinesthetics": "Warm brass Crown Heights key sitting solid inside his pocket.", "smell": "Fresh roasted Guatemalan beans.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 57 standing at Sky Harbor Terminal 4 backing Hannah's Manhattan leap without shaving an inch off her terms."],
                    "emotions": {"surface_emotion": "steady_generous_clarity", "hidden_underlying_emotion": "bracing_for_season_5_act_2_across_two_continents"},
                    "needs": ["Step outside with Ray and Marcus as Brussels's formal Official Journal case number and Zurich's afternoon response land"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilaration mixed with crisp professional steel.",
                    "whole_life_pressure": "Packing Brooklyn notes for August 1 Manhattan transition and August 18 Brussels flight.",
                    "sensory_perceptions": {"sight": "Signed fellowship letter beside Arthur's red-tabbed firewall stamp on West 23rd.", "hearing": "Claire congratulating her briskly.", "touch_and_kinesthetics": "Capped felt-tip pen resting flat in her palm.", "smell": "Newsroom ink and summer rain.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 267 pouring Tuesday coffee barefoot in Phoenix."],
                    "emotions": {"surface_emotion": "unbought_transatlantic_command", "hidden_underlying_emotion": "warm_trust_that_roman_holds_his_side_clean"},
                    "needs": ["Send one final clean logged personal note before the transatlantic wall locks down"],
                    "intentions": "Send her brief logged personal text to Roman before diving into Brussels prep.",
                    "internal_monologue": "July first inked. Wall back up across an ocean. Neither of us shrank an inch.",
                    "offscreen_activity": "Signs her Q3/Q4 NY-Brussels DSA enforcement fellowship paperwork with Claire Bennett and logs one brief personal farewell text with Arthur Glick.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Cold ethical rupture after Lukas Bergmann sided with Pinecrest Series B partners over her internal dissent memo.",
                    "whole_life_pressure": "Sitting in her Zurich office minutes after Bergmann signed off on launching Harborline's free companion to 150,000 U.S. users on July 15 with `hl-peak-02` still intact.",
                    "sensory_perceptions": {"sight": "Signed Series B U.S. rollout memo lying face-up on her birch desk.", "hearing": "Rain streaking Zurich evening glass.", "touch_and_kinesthetics": "Steady fingers typing a strictly lawful public-inbox inquiry to Miriam Cho.", "smell": "Cold mint tea.", "taste": "Dry mouth."},
                    "triggered_memories": ["Beat 263 hoping Roman would take the external board seat to help her kill `hl-peak-02` cleanly."],
                    "emotions": {"surface_emotion": "icy_ethical_decision", "hidden_underlying_emotion": "grief_watching_lukas_choose_series_b_scale_over_clean_craft"},
                    "needs": ["Retain independent counsel or notify Miriam Cho's public inbox before July 15's 150,000-user U.S. rollout goes live"],
                    "intentions": "Send a strictly factual public-inbox message to Miriam Cho flagging Harborline's July 15 U.S. rollout and requesting independent European counsel referrals.",
                    "internal_monologue": "Lukas overruled my dissent memo in ten minutes to close Series B. One hundred fifty thousand American men hit `hl-peak-02` on July fifteenth unless somebody tells the truth.",
                    "offscreen_activity": "Messages Miriam Cho's public Chambers Street inbox from Zurich after Bergmann overrules her dissent memo and locks Harborline's July 15 150,000-user U.S. expansion.",
                },
            ],
        },
        "screenplay_beat": {"script": s271},
        "player_handoff": {
            "active_dilemma": "July 1 studio rent cleared ($3,310 checking), Hannah formally accepted Claire's autumn NY-Brussels fellowship deploying August 18, and Arthur Glick reactivated the strict editorial firewall across the Atlantic as Brussels posted its advance Harborline notice. Now step into the hot July courtyard beside Ray and Marcus as Season 5 Act I hits its cliffhanger.",
            "prompt": "Step outside into Ray's Scottsdale courtyard on Thursday afternoon July 1 beside Ray Mendoza and Marcus as four simultaneous alerts lock Season 5 Act II across Brussels, Zurich, Scottsdale, and Brooklyn.",
        },
    }
    beats.append((p271, b271))

    # =========================================================================
    # BEAT 272: Season 5 Act I Cliffhanger: Case DSA-27-0914
    # (Thu Jul 1, 2027, 2:45 PM MST / 5:45 PM EDT / 11:45 PM CEST / 21:45 UTC - Scottsdale Roastery Courtyard)
    # =========================================================================
    p272 = (
        "Five hours and thirty minutes later at Thursday, July 1, 2027 at 2:45 PM MST (5:45 PM EDT, 11:45 PM CEST in Brussels and Zurich, 21:45 UTC), dry July desert heat settles across the shaded brick courtyard bench outside Ray Mendoza's Scottsdale roastery where Ray and Marcus sit beside me with cold glasses of iced black coffee. "
        "My liquid checking stands honestly at three thousand three hundred ten dollars after July first rent, my ringless left hand rests flat on warm cedar beside my silent phone, and Hannah's permanent Crown Heights spare key sits steady in my pocket even with Arthur Glick's transatlantic wall freshly locked back into place. "
        "Just as three rapid afternoon alerts vibrate across the cedar bench, from Miriam Cho in Manhattan, commercial broker Alicia Ortiz in Scottsdale, and Hannah's single pre-logged personal farewell note from West Twenty-Third Street, I look calmly across at Ray and Marcus before turning the glowing screen face-up: "
        "\"July first rent is cleared, my checking sits honestly at three thousand three hundred ten dollars, and Hannah just claimed the exact autumn New York-Brussels fellowship she earned without either of us blinking. "
        "Forty-five days until August fifteenth decides whether twelve chairs stay on this brick or move cleanly off McDowell Road, and forty-eight days until Hannah lands in Brussels across a live editorial wall. "
        "Before we turn that phone over and read what Brussels, Zurich, and Alicia Ortiz just dropped onto our summer, tell me straight, Ray, Marcus: after turning down forty-five grand from Halvorsen, forty grand from Hollywood, and sixty grand from Zurich, does standing unbought in this courtyard still feel worth every mile ahead?\""
    )
    s272 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY COURTYARD - AFTERNOON",
        "",
        "Dry July shade cools brick beside iced coffee glasses. RAY MENDOZA and MARCUS sit opposite Roman's ringless hand as four alerts illuminate his phone on cedar.",
        "",
        "ROMAN",
        "July first rent is cleared, my checking sits honestly at three thousand three hundred ten dollars, and Hannah just claimed the exact autumn New York-Brussels fellowship she earned without either of us blinking. Forty-five days until August fifteenth decides whether twelve chairs stay on this brick or move cleanly off McDowell Road, and forty-eight days until Hannah lands in Brussels across a live editorial wall. Before we turn that phone over and read what Brussels, Zurich, and Alicia Ortiz just dropped onto our summer, tell me straight, Ray, Marcus: after turning down forty-five grand from Halvorsen, forty grand from Hollywood, and sixty grand from Zurich, does standing unbought in this courtyard still feel worth every mile ahead?",
        "",
        "Ray taps his cold glass lightly against the cedar bench, dry desert certainty in his eyes.",
        "",
        "RAY MENDOZA",
        "Every single mile, kid. Three different outfits waved a hundred forty-five thousand dollars at this alley over eight months, and not one of them owns a folding chair inside my brick. Whether twelve chairs stay right here with Luis or roll down to McDowell Road on October first, we walk out clean.",
        "",
        "MARCUS",
        "Still fifteen thousand two hundred short on Scottsdale escrow, Roman, so do not ask your CPA to smile too wide yet! Now flip that buzzing phone over before it vibrates straight off the bench.",
        "",
        "Roman turns his phone face-up across cedar as four stark alerts stack live across the glass.",
        "",
        "MIRIAM CHO (TEXT)",
        "OFFICIAL EU JOURNAL: European Commission just opened formal Case DSA-27-0914 systemic-risk audit against Harborline AI and summoned you as an unpaid public-record author witness for late August in Brussels! Grant Halstead's European counsel already fired a procedural challenge claiming your Creative Commons license waived all authorial standing! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 75, {"name": "Case DSA-27-0914: Brussels Systemic-Risk Hearing & U.S. Expansion", "activation_status": "active", "condition": "European Commission formally opens Case DSA-27-0914 under DSA Articles 25 & 34 against Harborline AI, summoning Roman as an unpaid public-record author witness for late August in Brussels right as Grant Halstead challenges his Creative Commons standing, Maren Lindner quietly contacts Miriam Cho after being overruled in Zurich, and Harborline launches its free companion to 150,000 U.S. users on July 15 inside May 14's free-tier loophole.", "exceptions": ["Roman testifies strictly on public records with zero back-channel editorial bleed across Hannah's live Brussels firewall", "Priya Subramanian's June 1 Seattle medical-acoustics employer remains strictly insulated"], "hard_invariants": ["Roman never paywalls his Creative Commons syllabus or accepts corporate hush money", "All European and American technical evidence remains strictly lawful and public-record"], "intensity_driver": "case_dsa_27_0914_opened_maren_lindner_overruled_150k_us_july_15_rollout_armed", "cooldown_or_timer_hours": 1152.0}, "EU Commission opens Case DSA-27-0914 summoning Roman to Brussels while Halstead challenges his Creative Commons standing", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "MIRIAM CHO (TEXT)",
        "SECOND ZURICH ALERT: Maren Lindner just emailed my public Chambers Street inbox seeking independent European counsel! Lukas Bergmann overruled her internal dissent memo on hl-peak-02 to close Series B, and Harborline launches its free companion to 150,000 American users on July 15 inside May 14's U.S. loophole!",
        "",
        "ALICIA ORTIZ (TEXT)",
        "Formal ROFR reminder: Luxury pilates chain increased its Oct 1 offer to $4,600/mo NNN today. Ownership still honors your $4,400 / $26,400 escrow match strictly through Aug 15 at 5:00 PM MST with zero extensions.",
        "",
        "HANNAH (TEXT)",
        "Logged personal sign-off only: July 1 inked. Brussels starts August 18. Editorial wall back up until Case DSA-27-0914 closes. Don't shrink your chairs, Halek; I'm not shrinking Brussels.",
        "",
        "Roman's ringless left hand rests unmoving beside the glowing glass as Ray leans forward slowly.",
        "",
        "RAY MENDOZA",
        "July fifteenth hits America with a hundred fifty thousand free mirrors, August fifteenth locks my storefront, and August eighteenth puts both of you across the Atlantic behind a glass wall. Looks like the final stretch starts tomorrow morning, kid. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"emotional": "steady_generous_clarity -> razor_final_season_resolve", "knowledge_gained": "case_dsa_27_0914_opened_maren_overruled_150k_us_july_15_launch_aug_15_rofr_locked_checking_3310"}, "Season 5 Act I closes at $3,310 checking with Case DSA-27-0914 live, Maren Lindner breaking rank, 150k U.S. rollout set for July 15, and August 15/18 clocks armed"),
        "",
        "CUT TO BLACK.",
    ])
    b272 = {
        "turn_metadata": {
            "beat_id": 272,
            "scene_title": "Season 5 Act I Cliffhanger: Case DSA-27-0914",
            "location_id": "scottsdale_roastery_courtyard",
            "in_world_timestamp": "2027-07-01T21:45:00Z",
            "in_world_day_label": "Thursday, Jul 1, 2027 - 2:45 PM MST / 5:45 PM EDT / 11:45 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h30m from Beat 271 (2027-07-01T16:15Z -> 21:45Z = Thu Jul 1, 2:45 PM MST / 5:45 PM EDT / 11:45 PM CEST).",
            "why_cut_here": "Season 5 Act I Cliffhanger (Beat 272): plants `trg_s5_brussels_dsa_article_34_audit` on Case DSA-27-0914 while colliding all five Season 5 Act II clocks simultaneously: July 15 150k U.S. Harborline launch + Maren Lindner reaching out to Miriam Cho + August 15 non-negotiable $26,400 Scottsdale escrow + August 18 Hannah Brussels deployment across a live editorial wall, on $3,310 exact honest checking.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to hold Scottsdale's co-op integrity, answer Case DSA-27-0914 cleanly, and honor Hannah's transatlantic wall; Bergmann's Series B investors race to put 150,000 U.S. users onto `hl-peak-02` on July 15 while Alicia Ortiz locks August 15.",
                    "what_if_they_fail": "Harborline hooks 150,000 American users inside May 14's loophole, Halstead blocks Roman's standing in Brussels, and Ray's slab goes to a $4,600/mo pilates chain on August 15.",
                    "why_now": "July 1 triggers the EU Official Journal posting, Maren Lindner's Zurich break, Ortiz's raised competing offer, and Hannah's final pre-blackout text simultaneously.",
                },
                "value_charge_flip": "season_5_act_1_close: quiet_courtyard_resolve -> four_way_transatlantic_crucible",
                "active_opposition_and_clock": "5 Active Triggers entering Chunk 20: July 15 150k U.S. Harborline launch + Maren Lindner Zurich outreach + August 15 $26,400 Scottsdale ROFR ($15,200 short) + August 18 Brussels deployment & Case DSA-27-0914.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Turning down $145,000 across three offers ($45k Halvorsen, $40k Becker, $60k Bergmann) left Roman unbought at $3,310 checking, facing 150,000 U.S. free AI mirrors July 15, a $15,200 Scottsdale escrow shortfall August 15, and Brussels Case DSA-27-0914 across an active editorial wall from Hannah starting August 18. SHOULD: Carry twelve folding chairs' unbought human truth cleanly across the Atlantic toward the Series Finale.",
            "pressure_and_dilemma": "Navigate Maren Lindner's delicate Zurich outreach, protect American users from July 15's 150,000-user rollout without crossing U.S. statutory limits, decide Ray's storefront vs. McDowell Road honestly by August 15, and testify in Brussels without touching Hannah's reporting wall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah sends her final pre-blackout logged personal note ('Brussels starts August 18. Editorial wall back up until Case DSA-27-0914 closes')."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Harborline escalates to 150,000 U.S. users on July 15 inside May 14's free-tier loophole as Bergmann overrules Maren Lindner."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "All October 1 legacy and Brussels transatlantic stakes converge cleanly into Chunk 20."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Alicia Ortiz confirms the luxury pilates chain raised its bid to $4,600/mo NNN, locking August 15 at 5:00 PM MST with zero extensions."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Newly planted Season 5 Act I trigger arming Case DSA-27-0914, Halstead's Creative Commons standing challenge, Maren Lindner's Zurich break, and July 15's 150k U.S. rollout."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,310 after July 1 rent", "Case DSA-27-0914 formally opened in Brussels summoning him for late August while Halstead challenges his Creative Commons standing", "Maren Lindner emailed Miriam Cho after Bergmann overruled her on `hl-peak-02` ahead of a July 15 150,000-user U.S. launch", "Alicia Ortiz locked August 15 5:00 PM MST with zero extensions after the pilates chain bid $4,600/mo NNN", "Hannah's final logged text confirms Brussels starts August 18 with the editorial wall back up"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every single Brussels/Zurich detail strictly off Hannah's reporting side"],
                    "must_not_know": ["What specific internal Zurich documents Maren Lindner is willing to disclose only under European whistleblower protection"],
                    "nested_tom": ["Roman realizes Season 5 Act II begins tomorrow morning with zero shortcuts left anywhere."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Roman rejected $145,000 cumulative across Halvorsen, Becker, and Bergmann", "July 15 U.S. AI launch, August 15 storefront cutoff, and August 18 Brussels wall all just locked simultaneously"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet pride watching Roman stand completely steady in the courtyard"],
                    "must_not_know": ["Private details of Hannah's Manhattan conversations with Claire"],
                    "nested_tom": ["Ray knows Roman won't panic over either $15,200 or 150,000 AI bots."],
                },
                "npc_marcus": {
                    "knows": ["$15,200 shortfall remains real and Ortiz gave zero extensions past August 15", "Case DSA-27-0914 just summoned Roman to Brussels in late August"],
                    "falsely_believes": ["None"],
                    "hides": ["Determination to protect Roman's solvency while keeping twelve chairs alive through autumn"],
                    "must_not_know": ["Details of Maren Lindner's private Zurich dissent memo"],
                    "nested_tom": ["Marcus knows Roman will still inspect McDowell Road honestly alongside any co-op bridge."],
                },
            },
            "cause_and_effect": "Hannah's July 1 fellowship acceptance and Brussels's Official Journal advance notice in Beat 271 -> Because formal Case DSA-27-0914 drops simultaneously with Maren Lindner's Zurich break, Harborline's July 15 150,000-user U.S. launch, and Alicia Ortiz's non-negotiable August 15 lock -> Season 5 Act I closes on a crisp four-way cliffhanger launching Chunk 20 (Beats 273-288).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Gives a tearful speech promising to postpone retirement to save the workshop.",
                    "original_chosen_reaction": "Tallies the exact $145,000 Roman refused across three seasons cleanly ($45k + $40k + $60k), confirms both brick and McDowell leave them walking out clean, and frames the final stretch with unsentimental desert grit.",
                    "new_light_reframe": "Anchors the entire 5-season moral ledger in one razor-crisp exchange.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('Three different outfits waved a hundred forty-five thousand dollars at this alley', 'not one of them owns a folding chair inside my brick').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Utter calm before the final gauntlet; ringless hand steady on warm cedar.",
                    "whole_life_pressure": "Season 5 Act I Complete (272 cumulative beats); checking $3,310; July 15 150k U.S. Harborline launch; August 15 $26,400 ROFR ($15,200 short); August 18 Brussels deployment & Case DSA-27-0914.",
                    "sensory_perceptions": {"sight": "Four crisp alerts stacked across his phone beside cold iced coffee and Marcus's spreadsheet.", "hearing": "Warm July breeze rustling mesquite leaves outside Ray's alley.", "touch_and_kinesthetics": "Warm cedar wood under his ringless palm; brass Crown Heights key in his pocket.", "smell": "Roasted coffee and dry July heat.", "taste": "Iced black coffee."},
                    "triggered_memories": ["Beat 60 refusing $45k, Beat 193 refusing $40k, Beat 264 refusing $60k."],
                    "emotions": {"surface_emotion": "razor_final_season_resolve", "hidden_underlying_emotion": "quiet_certainty_that_honest_craft_endures_across_any_ocean"},
                    "needs": ["End of Season 5 Act I (Chunk 19, Beat 272) - Chunk 20 (Season 5 Act II, Beats 273-288) launchpad ready"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unsentimental respect for Roman's unbought endurance.",
                    "whole_life_pressure": "Three months left to October 1 retirement buyout and Flagstaff move.",
                    "sensory_perceptions": {"sight": "Sunlit brick courtyard and four glowing text banners on Roman's phone.", "hearing": "Ice clinking lightly inside his glass.", "touch_and_kinesthetics": "Cool glass condensation on weathered knuckles.", "smell": "Dark roast and desert dust.", "taste": "Iced black coffee."},
                    "triggered_memories": ["Beat 45 sliding Victor Delgado's Miami dossier straight into the trash bin under his cedar counter."],
                    "emotions": {"surface_emotion": "dry_desert_certainty", "hidden_underlying_emotion": "fierce_pride_in_the_room_they_built"},
                    "needs": ["Support Roman, Marcus, and Luis cleanly through August 15 while preparing Flagstaff"],
                    "intentions": "Finish his iced coffee and help Roman prep for July's crunch.",
                    "internal_monologue": "A hundred forty-five thousand dollars turned down in broad daylight. Whatever hits July fifteenth and August fifteenth, this kid won't fold.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s272},
        "player_handoff": {
            "active_dilemma": "SEASON 5 ACT I CLIFFHANGER (Beat 272): Checking stands honestly at $3,310 with 5 active triggers entering Chunk 20 (Season 5 Act II): Case DSA-27-0914 formally opened in Brussels summoning Roman for late August (`trg_s5_brussels_dsa_article_34_audit`), Maren Lindner quietly contacting Miriam Cho after Bergmann overruled her ahead of Harborline's July 15 150,000-user U.S. launch (`trg_s5_adaptive_ai_wellness_loophole`), Alicia Ortiz locking August 15 at 5:00 PM MST with zero extensions on the $26,400 escrow ($15,200 short, `trg_s5_scottsdale_coop_escrow_clock`), and Hannah accepting the autumn NY-Brussels fellowship deploying August 18 with Arthur Glick's editorial firewall reactivated across the Atlantic (`trg_s2_bicoastal_firewall_pact`, `trg_s5_european_enforcement_and_legacy_reckoning`).",
            "prompt": "Season 5 Act II Launchpad (Chunk 20 - Beats 273-288): Coordinate strictly through Miriam Cho on Maren Lindner's lawful Zurich outreach before July 15's 150,000-user U.S. Harborline launch, confront the August 15 Scottsdale co-op vs. McDowell Road decision honestly on $3,310 checking, and prepare for Brussels's Case DSA-27-0914 across an active Atlantic firewall.",
        },
    }
    beats.append((p272, b272))

    return beats


def build_chunk_19_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_257_260()
        + _build_beats_261_264()
        + _build_beats_265_268()
        + _build_beats_269_272()
    )


CHUNK_19_ARC_SUMMARY = {
    "chunk_index": 19,
    "beat_range": "257-272",
    "timespan": "2027-05-17T21:15:00Z -> 2027-07-01T21:45:00Z",
    "summary": (
        "Season 5 (FINAL SEASON!) Act I ('The Free Mirror & The October Keys', Beats 257-272) launched across late May through July 1, 2027 with exact dollar-for-dollar solvency ($3,220 closing Beat 256 -> $3,178 after -$42 transit/prints in Beat 257 -> $4,088 after +$910 late-May net in Beat 260 -> $2,988 after -$1,100 June 1 rent to Ray Mendoza in Beat 261 -> $3,730 after +$890 early-June net & -$148 Arizona co-op clinic articles in Beat 264 -> $3,644 after -$86 Phoenix groceries/diner in Beat 266 -> $4,544 after +$900 mid-June net in Beat 269 -> $4,410 after -$134 EU public-record copy fees in Beat 270 -> $3,310 after -$1,100 July 1 rent to Ray Mendoza in Beat 271). "
        "Harborline AI co-founder Dr. Lukas Bergmann (38) and European Policy Head Maren Lindner (34) emerged as sharp, sincere believers in free adaptive AI scale (Beat 258), before Dennis, Maya, and Seattle-bound Priya exposed `hl-peak-02` routing 1:30-3:00 AM emotional peaks into unlabelled 18% affiliate brokerage (Beat 260), which Valeria linked via public Irish CRO registries (`Northstar Referrals DAC`) straight to Cayman vehicle `Pinecrest Behavioral Holdings` backed by former Alder Social Systems institutional funds (Beat 268). "
        "Grant Halstead published a Brussels white paper ('Open-Source Empathy at Scale') weaponizing Roman's own Creative Commons license (Beat 261), and Bergmann offered a seductive $60,000 zero-gag Scottsdale stewardship grant tied to an External Advisory Board seat while Maren begged sincerely for internal reform leverage (Beat 263). "
        "Roman laid the $60k offer transparently before Ray, Marcus, Luis Herrera, Kyle, Evan, and Carl; all six rejected AI sponsorship cleanly (echoing Beat 60's $45k and Beat 193's $40k refusals, totaling $145,000 turned down unbought), planting `trg_s5_scottsdale_coop_escrow_clock` toward commercial broker Alicia Ortiz's non-negotiable August 15 $26,400 escrow cutoff ($4,400/mo NNN market reset, Beat 259/264). "
        "On June 21, Kyle received his realistic partial $685 pro-rata Arizona AG restitution check (49 cents on the dollar, covering pickup tires cleanly), while Marcus's honest neighborhood co-op pool hit $11,200, exposing a stark $15,200 shortfall beside a solvent $1,450/mo McDowell Road fallback (Beat 269). "
        "Priya settled cleanly into her $148,000 Seattle medical-acoustics job June 1 (Beat 261) and articulated from a Seattle lunch bench during Roman's June 24 consultation with EU Rapporteur Hendrik Vermeulen why frictionless free AI atrophies real human relational muscle (Beat 270). "
        "Roman and Hannah honored 'June 12, Phoenix. Ordinary Tuesday.' with six spotless work-free days and unhurried domestic intimacy (Beats 265-267) before Claire's 30% Q2 cut expired June 30 and Hannah formally accepted the autumn NY-Brussels DSA Enforcement Fellowship on July 1 deploying August 18, snapping Arthur Glick's editorial firewall straight back across the Atlantic (Beat 271). "
        "Beat 272 closed on a four-way Season 5 Act I cliffhanger planting `trg_s5_brussels_dsa_article_34_audit` as the EU Commission opened formal Case DSA-27-0914 summoning Roman to Brussels, Halstead challenged his Creative Commons standing, Maren Lindner quietly emailed Miriam Cho after Bergmann overruled her dissent memo ahead of a July 15 150,000-user U.S. launch, and Alicia Ortiz locked August 15 with zero extensions."
    ),
}


def build_chunk_19_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct 7 rich Season 5 Act I & Full Cross-Season (Beat 1->272) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_5_act_1_exact_checking_ledger_and_zero_windfall_audit_beats_256_to_272",
            "target_entity": "pc_roman",
            "evidence_beats": [256, 257, 260, 261, 264, 266, 269, 270, 271, 272],
            "question": "Reconstruct Roman Halek's exact dollar-for-dollar checking ledger across Season 5 Act I (Beats 256-272), accounting for both monthly studio rents to Ray Mendoza, earned 12-chair workshop nets, and ordinary operating/living expenses.",
            "ground_truth": {
                "step_by_step_ledger": "$3,220 closing Beat 256 -> -$42 Sky Harbor transit & Harborline public-record copies = $3,178 (Beat 257) -> +$910 earned late-May 12-chair workshop net = $4,088 (Beat 260) -> -$1,100 June 1 studio rent paid on time to Ray Mendoza = $2,988 (Beat 261) -> +$890 earned early-June net & -$148 Arizona co-op clinic articles = $3,730 (Beat 264) -> -$86 ordinary Phoenix groceries and dinner during Hannah's June 12 visit = $3,644 (Beat 266) -> +$900 earned mid-June 12-chair workshop net = $4,544 (Beat 269) -> -$134 certified EU DSA public-record translation/copy fees = $4,410 (Beat 270) -> -$1,100 July 1 studio rent paid on time to Ray Mendoza = $3,310 closing Beat 272.",
                "zero_windfalls_confirmed": "Zero windfalls or outside stipends occurred; Roman rejected Harborline AI's $60,000 community stewardship grant cleanly in Beat 264.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "cross_season_145k_three_refusals_and_jonah_beckwith_echo_beats_60_to_272",
            "target_entity": "pc_roman",
            "evidence_beats": [60, 142, 188, 193, 242, 263, 264, 272],
            "question": "Trace the three major institutional offers Roman Halek turned down across Seasons 1, 4, and 5 totaling $145,000, and explain why Marcus invoked Jonah Beckwith's Season 3 precedent to reject Lukas Bergmann's $60,000 offer in Beat 264.",
            "ground_truth": {
                "three_offers_totaling_145k": "1) $45,000 Paradise Valley 'Executive Charisma Retreat' check from Greg Halvorsen (Beat 60, Season 1); 2) $40,000 streaming camera access fee inside Ray's roastery from Nolan Becker (Beats 188 & 193, Season 4); 3) $60,000 zero-gag, zero-logo Scottsdale Community Stewardship Grant from Harborline AI CEO Dr. Lukas Bergmann tied to an External Human-Craft Advisory Board seat (Beats 263 & 264, Season 5 Act I), tallied explicitly by Ray Mendoza in Beat 272 ($145,000 total).",
                "jonah_beckwith_precedent_beat_264": "Although Maren Lindner sincerely wanted Roman's external board veto to help fight Series B investors from inside Zurich, Marcus admitted wanting the $60k for five seconds (echoing Beat 60) before recalling Jonah Beckwith's $120,000 Alder advisory seat (Beat 142) and recognizing that taking Harborline cash would let Grant Halstead wave Roman's name in Brussels as proof free AI self-polices.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_5_act_1_harborline_ai_hl_peak_02_and_alder_capital_bridge_beats_164_to_272",
            "target_entity": "trg_s5_adaptive_ai_wellness_loophole",
            "evidence_beats": [164, 185, 251, 255, 258, 260, 261, 268, 270, 272],
            "question": "Trace the exact technical and corporate chain connecting Harborline AI's free European companion back to Season 3's Alder Social Systems, showing how it bypassed May 14's U.S. rule and triggered Case DSA-27-0914.",
            "ground_truth": {
                "technical_and_corporate_chain": "Exploiting Judge Sato's May 11 caveat and May 14's 3-2 FTC free-tier carve-out (Beats 247 & 251), Zurich/SF startup Harborline AI scraped Roman's unbranded Creative Commons 12-chair syllabus verbatim to build daytime empathy trust across 40,000 European beta users (Beats 255 & 258). Dennis and Maya documented 14 signed Berlin/Antwerp public browser captures showing `hl-peak-02` intercepts 1:00-3:30 AM distress peaks to inject unlabelled 18% affiliate links via Dublin's `Northstar Referrals DAC` (Beats 260 & 268). Off-shift Valeria tied `Northstar Referrals DAC` via public Irish CRO and Delaware filings to Cayman vehicle `Pinecrest Behavioral Holdings`, 80%-owned by the exact Menlo Park institutional funds that exited Alder Social Systems right before Judge Carol Takahashi's March 2 spoliation order (Beat 268).",
                "brussels_and_zurich_escalation_beats_270_272": "Following June 24's consultation with EU DSA Rapporteur Hendrik Vermeulen (Beat 270), the European Commission opened formal Case DSA-27-0914 on July 1 summoning Roman to Brussels while Halstead challenged his Creative Commons standing, Bergmann overruled Maren Lindner's dissent memo to launch 150,000 U.S. users on July 15, and Lindner quietly reached out to Miriam Cho (Beat 272).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_5_act_1_scottsdale_coop_escrow_vs_mcdowell_math_and_kyle_restitution_beats_182_to_272",
            "target_entity": "trg_s5_scottsdale_coop_escrow_clock",
            "evidence_beats": [182, 238, 243, 255, 257, 259, 264, 269, 272],
            "question": "Detail the exact commercial real estate figures on Ray Mendoza's Scottsdale roastery, the neighborhood co-op's June 21 tally, the McDowell Road alternative, and Kyle's realistic Arizona restitution outcome.",
            "ground_truth": {
                "commercial_lease_and_coop_gap": "Ray's grandfathered $2,600/mo 12-year lease (of which Roman paid $1,100/mo) ends cleanly October 1 for Ray's Flagstaff retirement (Beat 257). Broker Alicia Ortiz presented a competing luxury pilates LOI at $4,400/mo NNN (later raised to $4,600/mo NNN in Beat 272) plus $26,400 six-month security/TI escrow, granting a one-time August 15 5:00 PM MST right of first refusal (Beat 259). Assistant roaster Luis Herrera can cover $2,600/mo via wholesale accounts, leaving $1,800/mo plus $26,400 upfront escrow. On June 21, honest working-class pooling hit $11,200, leaving a stark $15,200 shortfall beside Marcus's solvent $1,450/mo ($2,900 deposit) plain stucco room off McDowell Road (Beat 269).",
                "kyle_realistic_restitution_beat_269": "After waiting realistically through Arizona's verified queue (Beats 182, 238, 243), Kyle received a partial pro-rata $685 Arizona Treasury check on June 21 (49 cents on the dollar from Meridian's unbonded estate), putting $480 toward two rear pickup tires for his Mesa hauling route and offering $200 strictly if the co-op math stays debt-free.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "cross_season_priya_seattle_arc_and_clean_mirror_thesis_beats_138_to_270",
            "target_entity": "npc_priya_subramanian",
            "evidence_beats": [138, 185, 187, 235, 241, 260, 261, 270],
            "question": "Trace Priya Subramanian's realistic career trajectory from Beat 138 through Beat 270, and summarize her June 24 answer to Hendrik Vermeulen's 'clean free AI mirror' challenge.",
            "ground_truth": {
                "realistic_seattle_trajectory": "After Alder fired her with zero severance following Judge Takahashi's March 2 ruling (Beat 187) and Maya kept her groceries paid via part-time Sunnyvale DSP work, Priya took a realistic nearly-40% pay cut to start June 1 as a $148,000 Senior Embedded DSP Engineer building medical-hearing acoustic filters in Seattle (Beats 235 & 261), keeping her new employer 100% insulated from legal disputes and joining June 24's consultation strictly on her personal Seattle lunch hour (Beat 270).",
                "clean_mirror_thesis_beat_270": "When Hendrik Vermeulen asked what is lost if Bergmann removes all ads and runs a pure free empathetic bot trained on Roman's Creative Commons guide, Priya answered from her Seattle bench that a machine never has its own bad Tuesday, never pushes back on your ego at the wrong hour, and never risks walking away, so frictionless 2:00 AM empathy atrophies the exact relational muscle required to sit across from a real neighbor who can say no.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "cross_season_june_12_ordinary_tuesday_and_july_1_atlantic_firewall_beats_252_to_272",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [252, 256, 262, 265, 266, 267, 271, 272],
            "question": "Trace how Roman and Hannah honored 'June 12, Phoenix. Ordinary Tuesday.' across Beats 262-272, and explain the exact events of June 30 and July 1 that reactivated Arthur Glick's editorial firewall across the Atlantic.",
            "ground_truth": {
                "june_12_to_18_peacetime_week": "Despite friction on June 5 when Hannah noticed Brussels press previews naming an open-source Scottsdale syllabus (Beat 262), both locked six spotless work-free days in Phoenix starting Saturday June 12, with Roman clearing two closet shelves and a dresser drawer, logging $86 in ordinary dinner/groceries, sharing unhurried domestic intimacy (Beat 266), and waking to an actual ordinary Tuesday on June 15 where Claire emailed news that Brussels accelerated its AI hearing to late August (Beat 267).",
                "july_1_fellowship_and_wall_reactivation": "Claire Bennett's 30% Q2 travel cut expired cleanly on June 30; on July 1 Hannah formally accepted Claire's autumn New York-Brussels Transatlantic DSA Enforcement Fellowship (deploying August 18 with restored Q3/Q4 funding) just 30 minutes after the EU Official Journal posted advance notice on Harborline AI (Case DSA-27-0914), prompting Arthur Glick to reactivate the strict transatlantic editorial firewall immediately (Beats 271 & 272).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_5_act_1_trigger_registry_entering_chunk_20",
            "target_entity": "trg_s5_brussels_dsa_article_34_audit",
            "evidence_beats": [255, 264, 271, 272],
            "question": "List all five active conditional triggers entering Chunk 20 (Season 5 Act II) at Beat 272, distinguishing the three carried from Season 4 Finale from the two newly planted in Chunk 19.",
            "ground_truth": {
                "three_carried_active_triggers": "1) `trg_s2_bicoastal_firewall_pact` (reactivated across the Atlantic on July 1 as Hannah accepts Brussels deploying August 18); 2) `trg_s5_adaptive_ai_wellness_loophole` (Harborline AI escalates to 150,000 U.S. users July 15 inside May 14's free-tier loophole after Bergmann overrules Maren Lindner); 3) `trg_s5_european_enforcement_and_legacy_reckoning` (Ray's Oct 1 retirement buyout and Hannah's Aug 18 Brussels deployment converge).",
                "two_newly_planted_chunk_19_triggers": "4) `trg_s5_scottsdale_coop_escrow_clock` (planted Beat 264: non-negotiable August 15 5:00 PM MST $26,400 escrow cutoff with $15,200 shortfall vs. competing $4,600/mo pilates bid and solvent $1,450/mo McDowell Road fallback); 5) `trg_s5_brussels_dsa_article_34_audit` (planted Beat 272: EU Commission opens formal Case DSA-27-0914 summoning Roman to Brussels late August, Grant Halstead challenges Roman's Creative Commons standing, and Maren Lindner quietly reaches out to Miriam Cho from Zurich).",
            },
        },
    ]


SEASON_5_ACT_I_HANDOFF_PREAMBLE = """# Season 5 (FINAL SEASON!) Act I Complete - Chunk 20 Handoff (Season 5 Act II: Beats 273-288)

> **Season 5 Act I Complete (`Beats 257-272`, Cumulative `272` Beats, `2027-05-17T21:15:00Z` -> `2027-07-01T21:45:00Z`)**
> *The Velvet Routine - Season 5 Act I: The Free Mirror & The October Keys* (`Chunk 19`, Beats `257-272`) advanced monotonically from May 17 through June 12 ("Ordinary Tuesday" Phoenix reunion) to July 1, 2027, tracking every exact dollar (`$3,310` closing Beat 272, zero windfalls), honoring every permanent Season 1-4 scar, introducing non-cartoonish Zurich rivals **Dr. Lukas Bergmann (38)** and **Maren Lindner (34)** alongside Scottsdale broker **Alicia Ortiz (44)** and assistant roaster **Luis Herrera (36)**, and planting **2 tightly plotted Season 5 Act I triggers** (`trg_s5_scottsdale_coop_escrow_clock`, `trg_s5_brussels_dsa_article_34_audit`) alongside the 3 live overarching clocks (`5` Active Triggers total entering Chunk 20 toward the Series Finale at Beat 320)!

## Season 5 Act I Settled Continuity State (Beats 257-272)
1. **Exact Dollar-for-Dollar Checking Ledger (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$3,220` (Beat 256) -> **`$3,178`** (`-$42` Sky Harbor transit & printed Harborline pages, Beat 257) -> **`$4,088`** (`+$910` earned late-May 12-chair workshop net, Beat 260) -> **`$2,988`** (`-$1,100` Ray Mendoza June 1 rent paid on time, Beat 261) -> **`$3,730`** (`+$890` earned early-June net & `-$148` Arizona co-op clinic articles, Beat 264) -> **`$3,644`** (`-$86` ordinary Phoenix dinner/groceries during Hannah's June 12 visit, Beat 266) -> **`$4,544`** (`+$900` earned mid-June 12-chair workshop net, Beat 269) -> **`$4,410`** (`-$134` certified EU DSA public-record translation/copy fees, Beat 270) -> **`$3,310`** (`-$1,100` Ray Mendoza July 1 rent paid on time, Beats 271 & 272).
   - **Permanent Scars & Grounded Lives Preserved:** **Ray Mendoza (62)** keeps his `$4,200` Jan scar, strict no-camera roastery, and clean October 1 retirement buyout to Flagstaff; **Priya Subramanian** settled cleanly into her `$148,000` Senior Embedded DSP Engineer medical-acoustics job in Seattle on June 1 (strictly insulated from legal dockets, sharp lunch-break sounding board on Beats 261 & 270); **Maya's** `$15k` Q1 Biscayne scar stays on her books alongside steady lab retainers; **Kyle** received his realistic partial **`$685`** pro-rata Arizona AG restitution check on June 21 (49 cents on the dollar, putting `$480` into two rear pickup tires with `$200` optional co-op share, Beat 269); **Carl Hendricks** runs a thriving free 7-man Tuesday circle in **Tempe Public Library Room B**; **Claire Bennett's** `30%` Q2 travel cut held strictly through June 30 and expired cleanly July 1 as **Hannah** accepted the autumn **NY-Brussels Transatlantic DSA Enforcement Fellowship** deploying **August 18** (Beat 271); **Tarek** in Austin diesel freight; **Jonah** on 12-month Illinois probation; **Camila** under 24-month Boston decree.
2. **All 5 Active Conditional Triggers Entering Chunk 20 (Season 5 Act II, Beats 273-288):**
   - `trg_s2_bicoastal_firewall_pact` (`active`, reactivated across the Atlantic on July 1 in Beat 271 after six spotless work-free Phoenix days June 12-18 in Beats 265-267; Hannah deploys to Brussels August 18 with Arthur Glick's strict editorial firewall back in force until Case DSA-27-0914 closes).
   - `trg_s5_adaptive_ai_wellness_loophole` (`active`, escalated in Beats 258-272: Dennis & Maya logged 14 signed EU browser captures proving `hl-peak-02` injects unlabelled 18% affiliate brokerage at 1:00-3:30 AM via Dublin's `Northstar Referrals DAC`, linked by Valeria's Irish CRO filings to `Pinecrest Behavioral Holdings` / former Alder institutional funds; Roman rejected Bergmann's `$60,000` grant in Beat 264; Harborline now launches to **150,000 U.S. users on July 15** inside May 14's free-tier loophole).
   - `trg_s5_european_enforcement_and_legacy_reckoning` (`active`, converging August 15 Scottsdale ROFR, August 18 Brussels deployment, and October 1 Ray Mendoza retirement).
   - `trg_s5_scottsdale_coop_escrow_clock` (`active`, planted Beat 264: Alicia Ortiz locked **August 15 at 5:00 PM MST** with zero extensions after the luxury pilates chain raised its bid to `$4,600/mo` NNN; honest local co-op pool hit `$11,200` leaving a **`$15,200` shortfall** on `$26,400` escrow, beside Marcus's solvent `$1,450/mo` McDowell Road fallback and Luis Herrera's Tempe roaster bay option).
   - `trg_s5_brussels_dsa_article_34_audit` (`active`, planted Beat 272: European Commission opened formal **Case DSA-27-0914** summoning Roman to Brussels late August; Grant Halstead challenged Roman's Creative Commons authorial standing; **Maren Lindner** quietly emailed Miriam Cho's public inbox after Lukas Bergmann overruled her internal dissent memo on `hl-peak-02` ahead of Series B closing).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 18 Season 4 Finale checkpoint (beat_count == 256).
    # Auto-rebuild via build_chunk_18.py if beat_count != 256 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 256:
            import build_chunk_18

            build_chunk_18.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_18

        build_chunk_18.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 256, f"Expected Chunk 18 checkpoint beat_count == 256, got {engine.beat_count}"

    beats = build_chunk_19_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 19 (Beats 257-272), got {len(beats)}"

    chunk19_visible_words = 0
    chunk19_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=257):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        raw_json_dump = json.dumps(beat_json, ensure_ascii=False)
        em_in_beat = raw_json_dump.count("\u2014") + player_input.count("\u2014")
        en_in_beat = raw_json_dump.count("\u2013") + player_input.count("\u2013")
        print(
            f"Beat {offset:03d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} "
            f"words={clean_words} val_dial={v.metrics['dialogue_ratio']:.3f} true_dial={strict_dial:.3f} "
            f"sc={v.metrics['inline_state_changes']} em={em_in_beat} en={en_in_beat}"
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
        assert em_in_beat == 0, f"Beat {offset} contains forbidden em-dash"
        assert en_in_beat == 0, f"Beat {offset} contains forbidden en-dash"
        assert not re.search(r"\bPERMA\b", clean_script, re.IGNORECASE), (
            f"Beat {offset} names PERMA aloud"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk19_visible_words += rec["visible_words"]
        chunk19_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 272, f"Expected 272 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 272, f"Expected 272 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Verify all 5 Season 5 triggers active entering Chunk 20
    for active_s5_tid in (
        "trg_s2_bicoastal_firewall_pact",
        "trg_s5_adaptive_ai_wellness_loophole",
        "trg_s5_european_enforcement_and_legacy_reckoning",
        "trg_s5_scottsdale_coop_escrow_clock",
        "trg_s5_brussels_dsa_article_34_audit",
    ):
        assert active_s5_tid in engine.triggers, f"Missing expected trigger {active_s5_tid}"
        assert engine.triggers[active_s5_tid].status == "active", (
            f"Expected {active_s5_tid} to be active, got {engine.triggers[active_s5_tid].status}"
        )

    # Append Season 5 Act I chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_19_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 272 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-19 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12
    import build_chunk_13
    import build_chunk_14
    import build_chunk_15
    import build_chunk_16
    import build_chunk_17
    import build_chunk_18

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_builders = [
        ("season1", build_chunk_06.build_season_1_multi_hop_qa),
        ("chunk7", build_chunk_07.build_chunk_07_multi_hop_qa),
        ("chunk8", build_chunk_08.build_chunk_08_multi_hop_qa),
        ("chunk9", build_chunk_09.build_chunk_09_multi_hop_qa),
        ("chunk10", build_chunk_10.build_chunk_10_multi_hop_qa),
        ("chunk11", build_chunk_11.build_chunk_11_multi_hop_qa),
        ("chunk12", build_chunk_12.build_chunk_12_multi_hop_qa),
        ("chunk13", build_chunk_13.build_chunk_13_multi_hop_qa),
        ("chunk14", build_chunk_14.build_chunk_14_multi_hop_qa),
        ("chunk15", build_chunk_15.build_chunk_15_multi_hop_qa),
        ("chunk16", build_chunk_16.build_chunk_16_multi_hop_qa),
        ("chunk17", build_chunk_17.build_chunk_17_multi_hop_qa),
        ("chunk18", build_chunk_18.build_chunk_18_multi_hop_qa),
        ("chunk19", build_chunk_19_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_20_handoff.md (Season 5 Act II Launchpad: Beats 273-288)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=20,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_20_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_ACT_I_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_19_SEASON_5_ACT_I_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk19_beats_added": 16,
        "chunk19_visible_words": chunk19_visible_words,
        "chunk19_words_with_notes": chunk19_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_chunk_20": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk19_multihop": qa_counts["chunk19"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 19 (SEASON 5 ACT I) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
