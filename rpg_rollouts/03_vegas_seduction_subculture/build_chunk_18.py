#!/usr/bin/env python3
"""Build & Validate Chunk 18 - Season 4 Finale: 'Bright Lines & Ordinary Tuesdays' (Beats 241-256) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 17 Season 4 Act III checkpoint (beat_count == 240)
- Auto-rebuilds via build_chunk_17.py if beat_count != 240 for 100% deterministic reproducibility
- Advances 16 sequential Season 4 Finale beats (Beats 241-256, Tue Apr 27 - Sun May 16, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-4 scar and exact solvent checking ledger ($3,950 baseline Beat 240 ->
  $2,850 after -$1,100 Ray Mendoza May 1 rent in Beat 243 -> $3,730 after +$880 earned early-May 12-chair
  workshop net in Beat 245 -> $3,318 after -$412 self-funded PHX-NYC economy round-trip in Beat 246 ->
  $3,220 after -$98 ordinary NYC transit, groceries, and public-library syllabus copies in Beat 254)
- Explicitly resolves and retires ALL FOUR Season 4 triggers to `expired` on-screen:
  1. `trg_s4_documentary_spotlight_temptation` (Beat 242: Roman rejects Becker's vanity final-word camera)
  2. `trg_s4_premiere_cut_and_scottsdale_reckoning` (Beat 248: May 12 global premiere lands with mixed noise;
     Ray's roastery stays camera-free and Carl's Tempe Library circle stays independent)
  3. `trg_s4_may_nprm_injunction_and_hill_rider` (Beat 250: May 11 D.C. Circuit stay denied 2-1; May 13
     House Appropriations Section 614 rider defeated 19-14 via Novak's Suite 820 LDA probe + Samira's PAC trail)
  4. `trg_s4_federal_behavioral_rulemaking` (Beat 251: May 14 joint FTC 3-2 + EU DSA Article 25 final rule
     passes with realistic compromise carving out free/ad-supported adaptive AI companions and 180-day grace)
- Evolves `trg_s2_bicoastal_firewall_pact` honestly on Saturday May 15 (Beat 252) into an adult peacetime
  quarterly cadence, followed by earned consensual intimacy (Beat 253 -> Beat 254 morning fade-in aftermath)
- Plants 2 crisp, grounded Season 5 (FINAL SEASON!) hooks in Beat 255 (`trg_s5_adaptive_ai_wellness_loophole`
  and `trg_s5_european_enforcement_and_legacy_reckoning`) and closes Beat 256 echoing Beats 1, 64, 128, and 192.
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


def _build_beats_241_244() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 241: The Safe-Harbor Bait
    # (Tue Apr 27, 2027, 10:15 AM MST / 1:15 PM EDT / 17:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p241 = (
        "Fourteen hours and forty-five minutes after Beat 240's walnut bar alerts, at Tuesday, April 27, 2027 at 10:15 AM MST (1:15 PM EDT, 17:15 UTC), bright morning glare hits my plain Phoenix kitchen oak as I join Miriam Cho's recorded legal bridge linking Priya Subramanian in Sunnyvale directly opposite ICPA Senior Policy Counsel Grant Halstead on K Street. "
        "Last night Halstead emailed Miriam offering a voluntary 'industry behavioral safe harbor' if Priya and I endorse softening Section Eighteen's binding enforcement teeth before May eleventh's D.C. Circuit oral argument. "
        "Keeping my ringless left hand flat beside my coffee mug and refusing to play beltway statesman for K Street's forty-two platforms, I open directly onto Miriam's tape: "
        "\"Skip the polite policy prose, Mr. Halstead; you are on Ms. Cho's recorded line with Priya and me right here. "
        "Yesterday afternoon Carl Hendricks stamped a notarized FTC clarification repudiating page nine of your D.C. Circuit brief, Sharon Novak opened a bipartisan Lobbying Disclosure Act review on Suite eight-twenty, and suddenly K Street wants to shake hands on a voluntary safe harbor before May eleventh. "
        "Put every syllable of your compromise straight on the tape so Priya can hear what you are actually trading: are you offering to pull your court stay and Section Six-Fourteen only if we let forty-two platforms police their own billing-cycle throttling without statutory teeth?\""
    )
    s241 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert glare crosses plain oak. On split video: GRANT HALSTEAD on K Street, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN in Sunnyvale.",
        "",
        "ROMAN",
        "Skip the polite policy prose, Mr. Halstead; you are on Ms. Cho's recorded line with Priya and me right here. Yesterday afternoon Carl Hendricks stamped a notarized FTC clarification repudiating page nine of your D.C. Circuit brief, Sharon Novak opened a bipartisan Lobbying Disclosure Act review on Suite eight-twenty, and suddenly K Street wants to shake hands on a voluntary safe harbor before May eleventh. Put every syllable of your compromise straight on the tape so Priya can hear what you are actually trading: are you offering to pull your court stay and Section Six-Fourteen only if we let forty-two platforms police their own billing-cycle throttling without statutory teeth?",
        "",
        "Grant Halstead folds his hands smoothly over a bound red draft, unbothered by Novak's probe.",
        "",
        "GRANT HALSTEAD (ON SCREEN)",
        "Read the room like a pragmatist instead of an evangelist, Mr. Halek. Even if our emergency stay loses on May eleventh, circuit litigation ties Diane Okafor's rule up for thirty-six months while platforms keep shipping code. Sign a joint comment supporting our voluntary Industry Behavioral Safe Harbor today, and ICPA withdraws the stay petition, pulls support from Section Six-Fourteen, drops Brent Gallagher's coalition permanently, and gives Ms. Subramanian a quiet June first onboarding in Seattle with zero appellate subpoenas chasing her new employer!",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Stop using my Seattle offer as your bargaining chip, Mr. Halstead! I took a forty-percent pay cut to write honest medical-acoustics code at one hundred forty-eight thousand dollars specifically so nobody on K Street or Sand Hill Road can dangle my paycheck over my head ever again! Your safe harbor lets platforms audit their own retention weights behind trade-secret NDAs, which is literally how Alder hid Schedule D and firmware two-point-four-point-one! My answer is no. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "grounded_pride -> flinty_unbought_resolve", "social_relational": "rejects_halstead_seattle_leverage_flatly_on_recorded_line"}, "Priya rejects Grant Halstead's attempt to leverage her June 1 Seattle job into endorsing a toothless safe harbor"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "You heard both witnesses on tape, Grant. A voluntary safe harbor without statutory exit freedom or independent audit enforcement is just Meridian's 'Clinical Ethics Charter' dressed in Washington wool. Neither Mr. Halek nor Ms. Subramanian is softening one line ahead of May eleventh. "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 50, {"activation_status": "firing", "intensity_level": "halstead_safe_harbor_rejected_full_may_11_to_13_litigation_and_hill_clash_locked"}, "Roman and Priya reject Halstead's voluntary safe-harbor bait, locking full May 11 D.C. Circuit and May 13 Section 614 showdown", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "GRANT HALSTEAD (ON SCREEN)",
        "Suit yourselves. Just remember when three D.C. Circuit judges grill FTC counsel on the Major Questions Doctrine on May eleventh that you turned down an immediate nationwide charter to gamble on an all-or-nothing rule. See you in appellate court, Counselor.",
        "",
        "Halstead's video tile snaps dark. Miriam checks her watch cleanly.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "He wasn't bluffing about the D.C. Circuit panel, Roman. Two conservative circuit judges drew the May eleventh wheel this morning. Now go answer Nolan Becker's Friday picture-lock text before Burbank puts cameras back on your sidewalk.",
    ])
    b241 = {
        "turn_metadata": {
            "beat_id": 241,
            "scene_title": "The Safe-Harbor Bait",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-04-27T17:15:00Z",
            "in_world_day_label": "Tuesday, Apr 27, 2027 - 10:15 AM MST / 1:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 45 minutes",
            "calendar_check": "Advances monotonically +14h45m from Beat 240 (2027-04-27T02:30Z -> 17:15Z = Tue Apr 27, 10:15 AM MST / 1:15 PM EDT).",
            "why_cut_here": "Cuts right after Roman and Priya reject Halstead's tempting safe harbor and Miriam reveals two tough Major Questions judges drew the May 11 D.C. Circuit panel.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Halstead wants Roman and Priya to endorse a toothless voluntary safe harbor to neutralize May 11-14; Roman and Priya want binding statutory exit freedom without falling for a K Street trap.",
                    "what_if_they_fail": "Accepting guts Section 18 permanently; refusing forces a genuine high-stakes fight before two skeptical D.C. Circuit judges.",
                    "why_now": "Carl's notarized FTC clarification and Novak's Suite 820 LDA review just squeezed Halstead into offering his only pre-May-11 off-ramp.",
                },
                "value_charge_flip": "regulatory_leverage: safe_harbor_temptation -> unbought_high_risk_litigation",
                "active_opposition_and_clock": "May 11 D.C. Circuit oral argument before two skeptical appellate judges + May 13 Section 614 markup + Halstead's veiled Seattle subpoena pressure.",
                "someone_behaves_badly": "Grant Halstead slickly invokes Priya's June 1 Seattle employer to pressure her into endorsing industry self-policing, prompting Priya to cut straight through his beltway charm.",
            },
            "core_problem": "IS: Halstead offers immediate peace (dropping the stay, Section 614, Gallagher, and any Seattle drag) in exchange for gutting enforcement teeth. SHOULD: Real consumer protection cannot be policed behind the exact trade-secret NDAs that hid Schedule D and v2.4.1.",
            "pressure_and_dilemma": "Take a hollow quick win that leaves platforms self-policing, or reject it and risk losing the entire rule on Major Questions Doctrine on May 11.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero private FTC legal strategy crosses toward Hannah's West 23rd desk."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Rejecting the voluntary safe harbor commits both witnesses fully to May 11-14's statutory gauntlet."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Miriam flags Becker's Friday picture-lock screening offer as the next immediate trap."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's safe harbor fails; two tough Major Questions judges draw the May 11 D.C. Circuit wheel."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "May 12 premiere remains 15 days away while Burbank awaits Roman's answer."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Halstead tried leveraging Priya's June 1 Seattle job to push a toothless safe harbor", "Both Roman and Priya rejected it cleanly", "Two skeptical conservative judges drew the May 11 D.C. Circuit panel"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing on the call"],
                    "must_not_know": ["What specific edit Nolan Becker still holds open before Friday picture lock"],
                    "nested_tom": ["Roman sees Halstead respects pragmatism and will now fight purely on constitutional Major Questions grounds."],
                },
                "npc_grant_halstead": {
                    "knows": ["Roman and Priya refused his safe-harbor deal on tape", "Carl's notarized FTC clarification damaged page 9 of his brief", "Two favorable circuit judges sit on May 11"],
                    "falsely_believes": ["Strict constitutional Major Questions review can still freeze or narrow the rule even without Carl"],
                    "hides": ["Backup plan with ICPA/Alder investors to exploit any free-tier carve-out if the rule survives"],
                    "must_not_know": ["Exact contents of Samira Patel's forthcoming Section 614 PAC story"],
                    "nested_tom": ["Halstead knows Miriam will not blink on safe-harbor wording and pivots wholly to appellate law."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Halstead tried using her Seattle job as leverage", "Her $148k medical-acoustics offer gives her freedom to say no"],
                    "falsely_believes": ["None"],
                    "hides": ["Small real nervousness about moving to Seattle on June 1"],
                    "must_not_know": ["What Samira Patel is publishing on Section 614 sponsors next week"],
                    "nested_tom": ["Priya knows Roman stood back and let her reject Halstead in her own voice."],
                },
            },
            "cause_and_effect": "Carl's notarized FTC clarification and Sharon Novak's Suite 820 LDA probe cornered K Street -> Because Halstead offers a tempting voluntary safe harbor dangling Priya's Seattle peace -> Roman and Priya reject self-policing outright, locking a fierce May 11 D.C. Circuit clash before two skeptical appellate judges.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halstead",
                    "obvious_cliche_reaction": "Yells threats like a cartoon villain when his deal gets rejected.",
                    "original_chosen_reaction": "Stays razor-smooth and pragmatically warns them about 36 months of circuit litigation and Major Questions Doctrine, then disconnects cleanly.",
                    "new_light_reframe": "Makes May 11 feel genuinely perilous rather than a foregone victory.",
                    "voice_fingerprint_check": "Pure Grant Halstead ('Read the room like a pragmatist instead of an evangelist', 'thirty-six months while platforms keep shipping code').",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Waits passively for Roman to protect her career.",
                    "original_chosen_reaction": "Cuts in directly citing her own 40% pay cut to $148k as the exact reason K Street has zero leverage over her.",
                    "new_light_reframe": "Turns her realistic Season 4 pay cut into concrete moral armor.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('forty-percent pay cut to write honest medical-acoustics code', 'trade-secret NDAs').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizes the exact structure of every past velvet buyout, from Greg Halvorsen's $45k to Delgado's $18k/month.",
                    "whole_life_pressure": "Checking at $3,950 with Ray's $1,100 May 1 rent due in four days; Becker's Friday picture lock looming.",
                    "sensory_perceptions": {"sight": "Three video tiles glowing across plain oak beside his black coffee.", "hearing": "Priya's sharp voice cutting across Halstead's smooth cadence.", "touch_and_kinesthetics": "Cool grain of the kitchen table under his ringless left hand.", "smell": "Fresh dark roast.", "taste": "Bitter black coffee."},
                    "triggered_memories": ["Beat 76 rejecting Victor Delgado's $18,000 monthly licensing offer on Miriam's bridge."],
                    "emotions": {"surface_emotion": "flat_unblinking_resolve", "hidden_underlying_emotion": "quiet_respect_for_priyas_backbone"},
                    "needs": ["Hold line through May 11 and answer Nolan Becker before Friday picture lock"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic chess-player mindset; zero personal anger, pure institutional calculation.",
                    "whole_life_pressure": "Novak's bipartisan Suite 820 LDA probe + two Appropriations sponsors getting nervous + 42 tech CEOs watching May 11.",
                    "sensory_perceptions": {"sight": "Red draft safe-harbor binder closed on polished mahogany.", "hearing": "Miriam comparing his charter to Meridian.", "touch_and_kinesthetics": "Smooth fountain pen resting beside his cuff.", "smell": "Clean K Street office air.", "taste": "Sparkling water."},
                    "triggered_memories": ["Beat 201 realizing on the Camelback patio that Roman does not fold on ordinary leverage."],
                    "emotions": {"surface_emotion": "unruffled_beltway_pragmatism", "hidden_underlying_emotion": "cold_calculation_pivoting_to_circuit_panel"},
                    "needs": ["Win Major Questions stay or carve out free-tier AI platforms before May 14"],
                    "intentions": "Brief appellate counsel immediately for May 11 oral argument.",
                    "internal_monologue": "Stubborn pair. Fine. Let Diane Okafor defend statutory authority before two judges who already distrust agency overreach.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce relief that her lower-paid medical-acoustics job stripped K Street of its sharpest lever.",
                    "whole_life_pressure": "Packing Sunnyvale boxes for June 1 Seattle move while finishing Maya's DSP sprint.",
                    "sensory_perceptions": {"sight": "Oscilloscope green trace humming beside her desk.", "hearing": "Halstead invoking Seattle.", "touch_and_kinesthetics": "Warm ceramic mug under her knuckles.", "smell": "Solder flux and cardamom tea.", "taste": "Cardamom tea."},
                    "triggered_memories": ["Beat 198 reading the paused Seattle interview email after Halstead's first filing."],
                    "emotions": {"surface_emotion": "flinty_unbought_resolve", "hidden_underlying_emotion": "quiet_gratitude_for_choosing_clean_work"},
                    "needs": ["Keep May 11-14 spotless and start fresh in Seattle June 1"],
                    "intentions": "Finish Maya's commercial DSP code and stay available strictly for public court filings.",
                    "internal_monologue": "He thought mentioning Seattle would make me flinch. Taking a forty-percent cut just paid for itself in ten seconds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Focused discipline keeping West 23rd wholly walled off from Roman's legal calls.",
                    "whole_life_pressure": "Prepping solo economy DC-Brussels logistics under Claire's 30% Q2 travel cut.",
                    "sensory_perceptions": {"sight": "Manhattan desk covered in Brussels DSA drafts.", "hearing": "Subway rumble below West 23rd.", "touch_and_kinesthetics": "Worn felt-tip pen between fingers.", "smell": "Office drip coffee.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 239 locking May 15 in black ink."],
                    "emotions": {"surface_emotion": "wired_professional_focus", "hidden_underlying_emotion": "counting_days_to_may_15"},
                    "needs": ["Keep May 11-14 coverage airtight without blowing her Q2 budget"],
                    "intentions": "Coordinate with Samira on the Section 614 PAC timeline.",
                    "internal_monologue": "Eighteen days until May fifteenth. Keep every footnote bulletproof until the last gavel drops.",
                    "offscreen_activity": "Checks economy rail fares to Washington and verifies Brussels DSA voting times with Hendrik Vermeulen's press office.",
                },
            ],
        },
        "screenplay_beat": {"script": s241},
        "player_handoff": {
            "active_dilemma": "You and Priya rejected Grant Halstead's safe harbor flatly, locking a genuine high-stakes May 11 D.C. Circuit fight, and Nolan Becker's Friday picture-lock screening offer is waiting.",
            "prompt": "Answer Nolan Becker cleanly on Thursday April 29 before Friday's picture lock without trading your twelve chairs or chasing a vanity final word on camera.",
        },
    }
    beats.append((p241, b241))

    # =========================================================================
    # BEAT 242: Picture Lock Without a Lens
    # (Thu Apr 29, 2027, 11:30 AM MST / 2:30 PM EDT / 18:30 UTC - Scottsdale Roastery Alley)
    # =========================================================================
    p242 = (
        "Two days, one hour, and fifteen minutes later at Thursday, April 29, 2027 at 11:30 AM MST (2:30 PM EDT, 18:30 UTC), twenty-four hours before Nolan Becker's Friday Burbank picture lock for May twelfth's global premiere of 'The Velvet Trap,' I step outside into Ray Mendoza's sun-baked back alley beside an empty crate of burlap sacks and take Becker's video call strictly on public pavement so zero lens ever crosses Ray's glass. "
        "Becker is sitting inside a dark Burbank editing bay with a paused Episode Three frame of Carl Hendricks's Tempe corridor challenge glowing behind his shoulder, offering me ten unedited minutes on camera with zero fee and zero students just to deliver my 'final word' to ten million viewers. "
        "Seeing straight through the last polished mirror Hollywood can hold up to a former Vegas stage coach, I keep my voice dry and unhurried: "
        "\"Nice lighting in that Burbank edit bay, Nolan, and clever framing putting Carl's hallway question right over your left shoulder. "
        "First you offered forty thousand dollars to put cameras inside Ray's roastery, then you tried cutting Rafael Moura's zero-NDA receipt into hush money, and now you are offering the sharpest bait left on the shelf: ten free minutes for my own ego to look noble in front of ten million subscribers. "
        "My answer is still no. "
        "You already know where my unbranded twelve-page Creative Commons guide sits online, and Carl Hendricks already booked Tempe Public Library Room B Tuesday night without a single boom mic in the room. "
        "Lock your picture tomorrow however you see fit, and stop pitching me a chair under your lights.\""
    )
    s242 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY ALLEY - LATE MORNING",
        "",
        "Desert heat shimmers off brick behind RAY MENDOZA's closed storage door. On Roman's phone screen, NOLAN BECKER sits in a dim Burbank edit bay beside a frozen frame of Carl Hendricks.",
        "",
        "ROMAN",
        "Nice lighting in that Burbank edit bay, Nolan, and clever framing putting Carl's hallway question right over your left shoulder. First you offered forty thousand dollars to put cameras inside Ray's roastery, then you tried cutting Rafael Moura's zero-NDA receipt into hush money, and now you are offering the sharpest bait left on the shelf: ten free minutes for my own ego to look noble in front of ten million subscribers. My answer is still no. You already know where my unbranded twelve-page Creative Commons guide sits online, and Carl Hendricks already booked Tempe Public Library Room B Tuesday night without a single boom mic in the room. Lock your picture tomorrow however you see fit, and stop pitching me a chair under your lights.",
        "",
        "Nolan Becker leans back in his swivel chair, smiling thinly with genuine, stung amusement.",
        "",
        "NOLAN BECKER (ON SCREEN)",
        "Careful, Roman; turning down forty grand looks principled, turning down a free microphone starts looking like reverse vanity! You think standing in an alley saying no makes you pure, when half the country watching May twelfth is still going to hear your twenty twenty-four Leblon quote right beside Carl asking why twelve chairs weren't enough! Give me ten minutes and you walk out of Episode Three looking like a philosopher instead of a footnote.",
        "",
        "Becker pauses two crisp seconds as Roman does not move an inch toward the bait.",
        "",
        "NOLAN BECKER (ON SCREEN)",
        "Not even a flicker. Unbelievable. Five months covering a former Vegas pickup coach and you never once sat under my lights, never took a nickel, and never let a boom mic inside your friend's coffee shop. Fine. Picture locks at five p.m. Pacific tomorrow without your sit-down, and I am putting one plain line of white title text at the end of Episode Three noting that you declined to be interviewed and released your twelve-page workshop syllabus free under Creative Commons. "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_roman_refuses_final_picture_lock_camera_vanity_trap"}, "Roman refuses Nolan Becker's final-word screening camera temptation cleanly ahead of Friday picture lock, permanently retiring the spotlight trap", trigger_id="trg_s4_documentary_spotlight_temptation", targets=["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"]),
        "",
        "NOLAN BECKER (ON SCREEN)",
        "Do not expect a love letter on May twelfth, though, Halek. Episode Three still keeps your Constitution Avenue sidewalk walk with Hannah Cole, still keeps Carl's raw critique, and ten million people are going to argue over both of you forty-eight hours before the FTC votes. Good luck with twelve chairs.",
        "",
        "The Burbank screen clicks dark. Ray Mendoza leans briefly out the steel alley door holding two cold waters. "
        + sc("M", "person_or_agent", "npc_nolan_becker", 25, {"emotional": "disarmed_curiosity -> unsentimental_grudging_respect", "social_relational": "locks_picture_friday_without_roman_camera_sitdown"}, "Nolan Becker accepts Roman's final camera refusal and locks Episode Three with a plain Creative Commons end-card"),
        "",
        "RAY MENDOZA",
        "Heard the last thirty seconds through the screen door, kid. Hollywood finally hung up without stepping over my threshold. Come inside out of the sun; May first rent hits Saturday morning and Marcus wants to check the ledger.",
    ])
    b242 = {
        "turn_metadata": {
            "beat_id": 242,
            "scene_title": "Picture Lock Without a Lens",
            "location_id": "scottsdale_roastery_alley",
            "in_world_timestamp": "2027-04-29T18:30:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 - 11:30 AM MST / 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 15 minutes",
            "calendar_check": "Advances monotonically +49h15m from Beat 241 (2027-04-27T17:15Z -> 2027-04-29T18:30Z = Thu Apr 29, 11:30 AM MST / 2:30 PM EDT).",
            "why_cut_here": "Cuts on Nolan Becker hanging up to lock Episode Three without Roman's sit-down, explicitly retiring `trg_s4_documentary_spotlight_temptation` while leaving May 12's real public noise intact.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nolan Becker wants Roman's ego to accept 10 free camera minutes to crown Episode Three; Roman wants permanent freedom from Hollywood stagecraft without spinning his own myth.",
                    "what_if_they_fail": "Accepting puts Roman back on a stage chasing applause; refusing means ten million viewers debate him without his closing speech.",
                    "why_now": "Picture locks permanently in Burbank at 5:00 PM PDT tomorrow, Friday April 30.",
                },
                "value_charge_flip": "spotlight_temptation: live_ego_bait -> retired_cleanly",
                "active_opposition_and_clock": "Becker's final picture-lock ultimatum + May 12 streaming premiere still carrying Hannah's public street clip and Carl's critique + May 1 $1,100 rent in 48 hours.",
                "someone_behaves_badly": "Nolan Becker probes Roman sharply with a sharp accusation of 'reverse vanity' trying to sting Roman's pride into defending himself on camera.",
            },
            "core_problem": "IS: Becker replaced $40,000 cash with purer vanity bait, shaping your own legacy for ten million viewers. SHOULD: Honest craft does not need a final-word rebuttal under studio lighting.",
            "pressure_and_dilemma": "Sit for ten minutes to shield his reputation ahead of May 14, or accept messy public judgment on May 12 to keep his craft completely unperformed.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Becker confirms Hannah's public street clip stays in Episode Three; Roman refuses to cut any side bargain over it."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 12 premiere remains 48 hours before May 14's final vote."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Explicitly retired as Roman refuses Becker's final picture-lock camera offer; Becker locks picture Friday without Roman or Ray's roastery."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "May 11 appellate briefs and Novak's Suite 820 LDA notices build off-screen."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Picture lock locks in May 12's real unvarnished premiere test including the Creative Commons end-card, Carl's critique, and the sidewalk shot."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Becker locks picture Friday at 5 PM PDT without a Roman sit-down", "Episode Three adds a plain Creative Commons end-card while keeping Carl's critique and Hannah's public street clip"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["How critics and social feeds will actually react on May 12"],
                    "nested_tom": ["Roman realizes Becker genuinely respects his refusal even while keeping the film sharp."],
                },
                "npc_nolan_becker": {
                    "knows": ["Roman refused both $40k and free final-word ego bait", "His film is sharper without a polished closing speech"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet admiration that one subject across twenty years of documentaries actually meant no"],
                    "must_not_know": ["What Roman and Hannah plan for May 15"],
                    "nested_tom": ["Becker knows Roman spotted the vanity hook instantly."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Hollywood never crossed his threshold", "May 1 rent ($1,100) comes due Saturday"],
                    "falsely_believes": ["None"],
                    "hides": ["Early quiet thoughts about his October commercial lease renewal after twelve years roasting"],
                    "must_not_know": ["What Grant Halstead is preparing for May 11"],
                    "nested_tom": ["Ray trusts Roman's boundary completely now."],
                },
            },
            "cause_and_effect": "Roman refused both $40,000 and Becker's ego-bait final-word sit-down -> Because Becker respects an unbought boundary and locks Friday picture without him -> `trg_s4_documentary_spotlight_temptation` retires permanently while Episode Three locks with a plain Creative Commons end-card and real unresolved friction for May 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nolan_becker",
                    "obvious_cliche_reaction": "Threatens to smear Roman maliciously out of spite.",
                    "original_chosen_reaction": "Needles him sharply about 'reverse vanity,' then accepts the boundary cleanly, adds a fair Creative Commons title card, and still warns him Episode Three won't be a love letter.",
                    "new_light_reframe": "Elevates Becker into a real prestige-drama filmmaker rather than a hack.",
                    "voice_fingerprint_check": "Pure Nolan Becker ('turning down a free microphone starts looking like reverse vanity', 'one plain line of white title text').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Beat 1 impulse to win an audience is finally dead; feels clean desert air instead of stage heat.",
                    "whole_life_pressure": "$3,950 checking with $1,100 May 1 rent due in 48 hours.",
                    "sensory_perceptions": {"sight": "Sunlit red brick and stacked burlap crates.", "hearing": "Roaster exhaust fan humming steadily inside.", "touch_and_kinesthetics": "Warm steel railing near the alley door.", "smell": "Freshly roasted Guatemalan beans.", "taste": "Cold water."},
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 check back across cedar."],
                    "emotions": {"surface_emotion": "dry_unhurried_certainty", "hidden_underlying_emotion": "quiet_relief_closing_hollywood_door"},
                    "needs": ["Pay Ray's May 1 rent cleanly Saturday and prepare for May 11-14"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Professional respect warring briefly with director's hunger for one final close-up.",
                    "whole_life_pressure": "5 PM Friday Burbank picture-lock delivery deadline for May 12 global streaming release.",
                    "sensory_perceptions": {"sight": "Paused Episode Three timeline glowing across dual monitors.", "hearing": "Arizona alley wind over Roman's phone mic.", "touch_and_kinesthetics": "Leather armrest under his elbows.", "smell": "Cool edit-bay air conditioning.", "taste": "Iced americano."},
                    "triggered_memories": ["Beat 218 Merit Entertainment Bond pulling his Episode One hush-money edit."],
                    "emotions": {"surface_emotion": "stung_amusement", "hidden_underlying_emotion": "grudging_professional_respect"},
                    "needs": ["Finish color grade and title cards before 5 PM Friday lock"],
                    "intentions": "Insert the plain Creative Commons end-card and lock Episode Three cleanly.",
                    "internal_monologue": "Never once blinked for forty grand or ten million viewers. Honestly, the empty chair makes a better ending anyway.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of quiet pride guarding his roastery peace.",
                    "whole_life_pressure": "May 1 wholesale deliveries and quiet calculations about his October lease renewal.",
                    "sensory_perceptions": {"sight": "Roman pocketing his phone cleanly outside the steel door.", "hearing": "Cooling tray stirring roasted beans.", "touch_and_kinesthetics": "Condensation on two cold water bottles.", "smell": "Warm coffee chaff.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 122 throwing Sonoran Palm's cut brass padlock into the metal bin."],
                    "emotions": {"surface_emotion": "weathered_approval", "hidden_underlying_emotion": "quiet_fatigue_after_twelve_years_at_the_roaster"},
                    "needs": ["Collect May 1 rent Saturday and keep cameras off his glass"],
                    "intentions": "Hand Roman cold water and walk back to his cooling tray.",
                    "internal_monologue": "Kid kept his word on my glass. One more month paid honest, then I need to tell him about October once Washington finishes.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s242},
        "player_handoff": {
            "active_dilemma": "Nolan Becker's camera temptation is permanently retired; Saturday May 1 brings Ray Mendoza's $1,100 studio rent out of your $3,950 checking balance plus word from Carl's first Tempe library circle.",
            "prompt": "Pay Ray Mendoza's $1,100 May 1 rent cleanly on Saturday morning, check in honestly with Marcus and Kyle, and hear how Carl Hendricks's first Tuesday night at Tempe Public Library Room B went.",
        },
    }
    beats.append((p242, b242))

    # =========================================================================
    # BEAT 243: May First on Cedar
    # (Sat May 1, 2027, 9:20 AM MST / 12:20 PM EDT / 16:20 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p243 = (
        "One day, twenty-one hours, and fifty minutes later at Saturday, May 1, 2027 at 9:20 AM MST (12:20 PM EDT, 16:20 UTC), crisp morning light falls across twelve metal folding chairs inside Ray Mendoza's Scottsdale roastery before our Saturday workshop opens. "
        "I write out Ray's May first studio rent check for one thousand one hundred dollars on the cedar counter, bringing my honest solvent checking balance from three thousand nine hundred fifty down to two thousand eight hundred fifty dollars with zero debt and zero windfalls. "
        "Beside the espresso grinder sit Marcus reviewing May's plain waitlist sheet and Kyle unloading two canvas crates of roasted beans for Ray before his afternoon Mesa truck shift, while Carl Hendricks connects briefly on speakerphone from his Tempe hospital parking lot between infusion-pump calls. "
        "Sliding the signed rent check cleanly to Ray first, I face the room without glossing over the thin checking margin: "
        "\"May first rent in full on the first of the month, Ray, one thousand one hundred flat, which drops my checking honestly to two thousand eight hundred fifty until early-May seats settle next Saturday. "
        "Kyle, tell me straight whether Arizona's thirty-to-forty-five-day restitution batch moved an inch yet, Marcus, put whatever May cashflow worry you're sitting on straight on cedar, and Carl, give us the unvarnished report on Tuesday night inside Tempe Public Library Room B.\""
    )
    s243 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Morning sun crosses twelve chairs. Roman slides a $1,100 rent check across cedar to RAY MENDOZA beside MARCUS and KYLE as CARL HENDRICKS (V.O.) connects on speaker.",
        "",
        "ROMAN",
        "May first rent in full on the first of the month, Ray, one thousand one hundred flat, which drops my checking honestly to two thousand eight hundred fifty until early-May seats settle next Saturday. Kyle, tell me straight whether Arizona's thirty-to-forty-five-day restitution batch moved an inch yet, Marcus, put whatever May cashflow worry you're sitting on straight on cedar, and Carl, give us the unvarnished report on Tuesday night inside Tempe Public Library Room B. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "paid_1100_may_1_rent_to_ray_checking_now_2850"}, "Roman pays Ray Mendoza's $1,100 May 1 studio rent on time, moving checking from $3,950 to $2,850"),
        "",
        "RAY MENDOZA",
        "Rent logged clean on May first, kid. Still eating my forty-two hundred from January on my own books, still keeping cameras off my brick, and twelve honest chairs stay unlocked.",
        "",
        "KYLE",
        "Portal still reads 'verified batch, twenty-five to forty days,' Roman, so zero surprise check in my mailbox yet. Mesa hauling route cleared full Friday though, and honestly, showing up here without worrying about collections feels better than any refund anyway.",
        "",
        "CARL HENDRICKS (V.O.)",
        "Six ordinary guys showed up at Tempe Public Library Room B Tuesday at seven, Roman, zero wristbands, zero monthly draft, just folding plastic tables and your unbranded twelve-page printout. Fair warning so nobody turns this into a fairy tale: one guy walked out after twenty minutes saying he wanted tactical dating lines instead of listening to divorced mechanics talk straight. The other five already booked Room B for next Tuesday and brought a thermos of cheap coffee. "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 25, {"emotional": "grounded_autonomous_dignity -> wry_steady_ownership", "social_relational": "runs_independent_five_man_free_circle_at_tempe_public_library_room_b"}, "Carl's first free Tempe Public Library Room B circle retains five ordinary men cleanly without branding or hype"),
        "",
        "Carl clicks off cleanly to start his hospital shift. Marcus taps Roman's open spiral ledger with blunt, unvarnished candor.",
        "",
        "MARCUS",
        "Good for Carl, genuinely. Now hear my ugly accountant worry since you asked for it plain: twenty-eight hundred fifty in your checking account is thin ice if May twelfth's streaming premiere brings another wave of viral tourists or spooked regulars before June! I am all in on our free PDF, Roman, just do not tell me to relax when our entire margin depends on twelve chairs staying steady while you fly east for May fifteenth. "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "relieved_partner_conviction -> sharp_cpa_realism"}, "Marcus voices honest financial anxiety over Roman's thin $2,850 cushion ahead of May 12 premiere noise"),
        "",
        "RAY MENDOZA",
        "He is a CPA, Roman; worrying about margin is literally why you keep him beside the ledger. Twelve paid names are inked for ten o'clock today, so pour your coffee and earn next Saturday's split honestly.",
    ])
    b243 = {
        "turn_metadata": {
            "beat_id": 243,
            "scene_title": "May First on Cedar",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-01T16:20:00Z",
            "in_world_day_label": "Saturday, May 1, 2027 - 9:20 AM MST / 12:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 21 hours 50 minutes",
            "calendar_check": "Advances monotonically +45h50m from Beat 242 (2027-04-29T18:30Z -> 2027-05-01T16:20Z = Sat May 1, 9:20 AM MST / 12:20 PM EDT).",
            "why_cut_here": "Cuts after exact $1,100 May 1 rent drops checking to $2,850, Carl reports a realistic imperfect 5-of-6 Tuesday library circle, and Marcus voices honest CPA anxiety over summer margin.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his May 1 obligations settled and honest room temperatures from Ray, Kyle, Carl, and Marcus; Marcus wants realistic cashflow honesty rather than stoic calm.",
                    "what_if_they_fail": "Ignoring real cashflow risk or pretending open-source altruism pays rent would hollow out the studio's realism.",
                    "why_now": "May 1 rent clears today, dropping checking to $2,850 ten days before May 11-15.",
                },
                "value_charge_flip": "financial_cushion: $3,950 -> thin_solvent_$2,850",
                "active_opposition_and_clock": "Thin $2,850 checking margin + May 11 D.C. Circuit + May 12 global streaming premiere + Ray's unspoken October lease horizon.",
                "someone_behaves_badly": "Marcus pushes back sharply on Roman's calm checking balance ('do not tell me to relax when our entire margin depends on twelve chairs staying steady while you fly east').",
            },
            "core_problem": "IS: Paying honest May 1 rent leaves Roman at $2,850 while giving away his syllabus free and refusing $40k camera money. SHOULD: Real grounded craft lives on thin, honest margins without fairy-tale checks.",
            "pressure_and_dilemma": "Stay disciplined on honest modest tuition while funding an upcoming economy flight east for Hannah's May 15 reckoning without dipping into shortcuts.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Marcus notes Roman still needs to budget for his self-funded May 15 trip east."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Ten days until May 11-14 federal gauntlet."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Suite 820 LDA probe and Appropriations markup build in Washington."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Carl's independent Tempe circle holds 5 of 6 men cleanly while Marcus sweats May 12 streaming noise."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $2,850 after $1,100 May 1 rent", "Kyle's Arizona restitution batch stands at 25-40 days", "Carl kept 5 of 6 ordinary guys in Tempe Library Room B while 1 walked out wanting dating lines"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Ray's quiet intention to weigh retirement when his October lease expires", "Exact timing of Sharon Novak's formal Suite 820 notice Tuesday"],
                    "nested_tom": ["Roman appreciates Marcus pushing back honestly like a real partner instead of nodding."],
                },
                "npc_marcus": {
                    "knows": ["Roman's balance is $2,850 and May 12 premiere publicity hits in eleven days"],
                    "falsely_believes": ["Roman might be underestimating how fragile thin summer margins feel"],
                    "hides": ["Genuine loyalty beneath his CPA sharpness"],
                    "must_not_know": ["Details of Washington's May 11 judicial wheel"],
                    "nested_tom": ["Marcus knows Ray backs Roman's integrity while still respecting CPA math."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Five ordinary men booked Room B again next Tuesday", "One guy walked out wanting canned scripts"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet satisfaction running a real room without gurus"],
                    "must_not_know": ["Exact wording of Becker's Episode Three edit"],
                    "nested_tom": ["Carl knows Roman will laugh at the one guy walking out rather than spinning it."],
                },
            },
            "cause_and_effect": "May 1 arrives right after Becker's Friday picture lock -> Because Roman pays Ray's $1,100 rent cleanly without windfalls and hears Carl's imperfect 5-of-6 Tempe debut -> Checking drops honestly to $2,850, anchoring Season 4's grounded financial stakes before the May 4-14 Washington climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Reports that twenty men attended and all had life-changing breakthroughs.",
                    "original_chosen_reaction": "Reports six regular guys showed up, one walked out after twenty minutes wanting tactical dating lines, and five booked next Tuesday with a thermos of cheap coffee.",
                    "new_light_reframe": "Makes the open-source craft feel 100% real and unromanticized.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('divorced mechanics talk straight', 'thermos of cheap coffee').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded satisfaction paying ordinary rent on the first of the month with zero debt.",
                    "whole_life_pressure": "Liquid checking at $2,850; 10:00 AM workshop opening in forty minutes; May 11-15 looming.",
                    "sensory_perceptions": {"sight": "Blue ink drying on his $1,100 check beside twelve aligned steel chairs.", "hearing": "Carl's dry laugh over hospital parking-lot static.", "touch_and_kinesthetics": "Warm cedar counter under his elbow.", "smell": "Fresh dark Guatemalan roast.", "taste": "Black drip coffee."},
                    "triggered_memories": ["Beat 63 balancing his first solvent December ledger on this exact counter."],
                    "emotions": {"surface_emotion": "steady_grounded_realism", "hidden_underlying_emotion": "quiet_pride_in_ordinary_solvency"},
                    "needs": ["Run a clean Saturday circle and track Washington's Suite 820 and PAC developments"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective CPA instinct guarding both his family's budget and the studio.",
                    "whole_life_pressure": "Daughter's orthodontist payments + reconciling May utility splits.",
                    "sensory_perceptions": {"sight": "Roman's $2,850 balance written cleanly in the spiral notebook.", "hearing": "Kyle stacking burlap bags neatly.", "touch_and_kinesthetics": "Ballpoint pen tapping notebook paper.", "smell": "Espresso steam.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 60 watching $45,000 walk out the door."],
                    "emotions": {"surface_emotion": "sharp_cpa_realism", "hidden_underlying_emotion": "fierce_commitment_to_keeping_the_room_solvent"},
                    "needs": ["Keep May attendance full so both partners clear June cleanly"],
                    "intentions": "Lock today's twelve chairs and verify early-May net payout for next Saturday.",
                    "internal_monologue": "Twenty-eight fifty is real thin if May twelfth turns our sidewalk into a circus again. Better make sure every paid seat stays solid.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Steady working-class pride alongside quiet awareness that twelve years at the roaster is a long run.",
                    "whole_life_pressure": "Wholesale bakery orders + weighing October commercial lease renewal.",
                    "sensory_perceptions": {"sight": "Clean check tucked inside his canvas apron pocket.", "hearing": "Kyle whistling faintly by the burlap stack.", "touch_and_kinesthetics": "Warm brass portafilter handle.", "smell": "Roasted coffee oil.", "taste": "Plain espresso."},
                    "triggered_memories": ["Beat 117 staring at $4,200 in canceled bakery orders."],
                    "emotions": {"surface_emotion": "calm_weathered_steadiness", "hidden_underlying_emotion": "quiet_certainty_he_will_tell_roman_about_october_after_may_14"},
                    "needs": ["Keep his roastery camera-free and profitable through May"],
                    "intentions": "Pour coffee for the ten o'clock group.",
                    "internal_monologue": "Good men in a clean room. Once Washington settles down, I will sit him down over plain coffee and talk straight about October.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s243},
        "player_handoff": {
            "active_dilemma": "May 1 rent cleared cleanly ($2,850 checking), Carl's free Tempe circle is up and running, and Tuesday May 4 brings Sharon Novak's Suite 820 LDA move alongside Samira Patel's Section 614 PAC publication.",
            "prompt": "Connect with Miriam Cho and off-shift Valeria on Tuesday, May 4 as Washington's Suite 820 LDA notice and Pacific Monthly's Section 614 money-trail story hit Capitol Hill one week before May 11.",
        },
    }
    beats.append((p243, b243))

    # =========================================================================
    # BEAT 244: Suite Eight-Twenty Under Oath
    # (Tue May 4, 2027, 12:00 PM MST / 3:00 PM EDT / 19:00 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p244 = (
        "Three days, two hours, and forty minutes later at Tuesday, May 4, 2027 at 12:00 PM MST (3:00 PM EDT, 19:00 UTC), exactly one week before May eleventh's D.C. Circuit oral argument, noon glare crosses my plain Phoenix kitchen oak as Pacific Monthly publishes Samira Patel's verified FEC and PAC exposé on House Appropriations Section Six-Fourteen right beside a formal Rayburn bipartisan press notice from House Oversight Counsel Sharon Novak. "
        "Zero off-record contact touched West Twenty-Third Street; I sit strictly on my own legal bridge with Miriam Cho at Chambers Street and Valeria calling off-shift from Las Vegas over her lunch break. "
        "Scanning both public headlines without letting a single drop of premature celebration blur the May eleventh appellate map, I put two razor-direct questions on speakerphone: "
        "\"Two public bombs hit Capitol Hill before three o'clock Eastern without a single private leak crossing my phone, Miriam, Valeria. "
        "Samira Patel just printed the exact FEC bundles linking two Appropriations Section Six-Fourteen sponsors straight to ICPA platforms and Brent Gallagher's 'community roundtable' checks, and Sharon Novak just issued formal bipartisan Lobbying Disclosure Act inquiry notices onto Suite eight-twenty, Seventeen-Hundred K Street Northwest. "
        "Skip the victory toast and give me the cold legal math seven days out: does Brent Gallagher actually take a hit for unregistered lobbying, and what still makes Grant Halstead dangerous next Tuesday before those three D.C. Circuit judges?\""
    )
    s244 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NOON",
        "",
        "Midday glare strikes plain oak beside printed public press releases. Speakerphone links MIRIAM CHO (V.O.) in Manhattan and VALERIA (V.O.) off-shift in Las Vegas.",
        "",
        "ROMAN",
        "Two public bombs hit Capitol Hill before three o'clock Eastern without a single private leak crossing my phone, Miriam, Valeria. Samira Patel just printed the exact FEC bundles linking two Appropriations Section Six-Fourteen sponsors straight to ICPA platforms and Brent Gallagher's 'community roundtable' checks, and Sharon Novak just issued formal bipartisan Lobbying Disclosure Act inquiry notices onto Suite eight-twenty, Seventeen-Hundred K Street Northwest. Skip the victory toast and give me the cold legal math seven days out: does Brent Gallagher actually take a hit for unregistered lobbying, and what still makes Grant Halstead dangerous next Tuesday before those three D.C. Circuit judges?",
        "",
        "MIRIAM CHO (V.O.)",
        "First, give Samira Patel and Sharon Novak their exact due: neither leaned on a whisper from us. Samira matched public FEC filings to Gallagher's coalition checks, and Novak served a formal bipartisan LDA referral notice onto Suite eight-twenty attaching Valeria's public Arizona LLC delinquency stamp and blank Senate lobbying registry! Two swing Republicans on House Appropriations already told Capitol reporters ten minutes ago they are reviewing their Section Six-Fourteen co-sponsorship ahead of May thirteenth!",
        "",
        "VALERIA (V.O.)",
        "Now let me pour cold Nevada water over your lunch before you smile, Roman, strictly off-shift on public filings. Brent Gallagher already retained a Beltway lobbying-compliance lawyer who filed a 'curative administrative lag' notice twenty minutes ago blaming a junior Arizona clerk for the missed publication and unregistered Hill meetings. Under federal LDA rules, civil curing takes months, which means Gallagher probably eats a fine and vanishes back into corporate consulting rather than wearing handcuffs. "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 25, {"emotional": "exposed_scrambling_defensiveness -> cornered_beltway_damage_control", "social_relational": "hires_lda_compliance_counsel_as_appropriations_sponsors_distance_themselves"}, "Brent Gallagher scrambles behind a beltway LDA compliance lawyer as Appropriations sponsors recoil from Suite 820"),
        "",
        "VALERIA (V.O.)",
        "Worse, stop staring at Gallagher when Grant Halstead is holding the real knife! Halstead cut Gallagher's coalition off ICPA's website at two-fifteen Eastern clean as a surgical amputation. Next Tuesday at nine-thirty Eastern, Halstead walks into the D.C. Circuit without Gallagher's baggage, arguing pure Major Questions Doctrine to two circuit judges who already hate broad federal rulemaking! "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"emotional": "dry_predatory_amusement -> razor_institutional_realism"}, "Valeria delivers crisp, unsentimental realism about Gallagher's LDA dodge and Halstead's appellate threat"),
        "",
        "MIRIAM CHO (V.O.)",
        "Valeria nailed it cold, Roman. Section Six-Fourteen is bleeding hard on Capitol Hill, yet Diane Okafor's appellate lawyers still have to hold two skeptical D.C. Circuit judges next Tuesday morning using Judge Takahashi's spoliation order and Carl Hendricks's notarized clarification. Keep your Saturday workshop clean, save your airfare pennies, and brace for May eleventh.",
    ])
    b244 = {
        "turn_metadata": {
            "beat_id": 244,
            "scene_title": "Suite Eight-Twenty Under Oath",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-05-04T19:00:00Z",
            "in_world_day_label": "Tuesday, May 4, 2027 - 12:00 PM MST / 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 2 hours 40 minutes",
            "calendar_check": "Advances monotonically +74h40m from Beat 243 (2027-05-01T16:20Z -> 2027-05-04T19:00Z = Tue May 4, 12:00 PM MST / 3:00 PM EDT).",
            "why_cut_here": "Cuts on the realistic double truth: Section 614 is bleeding after Novak's Suite 820 LDA probe and Samira's PAC exposé, yet Halstead cleanly amputated Gallagher and still poses a real Major Questions threat on May 11.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unvarnished legal reality on whether Suite 820 actually stops K Street; Valeria and Miriam want him focused on Halstead's constitutional court fight instead of Gallagher's downfall.",
                    "what_if_they_fail": "Underestimating Halstead's surgical amputation of Gallagher would blindside them when D.C. Circuit judges narrow Section 18.",
                    "why_now": "One week to May 11; Samira's PAC story and Novak's Suite 820 LDA notice just dropped back-to-back.",
                },
                "value_charge_flip": "hill_rider_threat: surging -> bleeding_while_appellate_risk_sharpens",
                "active_opposition_and_clock": "Grant Halstead cleanly cutting Gallagher loose ahead of May 11's tough D.C. Circuit panel + May 12 premiere + May 13 Section 614 markup.",
                "someone_behaves_badly": "Grant Halstead amputates Brent Gallagher's coalition off ICPA's website inside fifteen minutes without blinking, while Gallagher hides behind a 'junior Arizona clerk' filing excuse.",
            },
            "core_problem": "IS: Public accountability just fractured Section 614's congressional cover, yet federal appellate law and LDA civil cures never work like clean Hollywood jail sentences. SHOULD: Stay clear-eyed about real institutional mechanics.",
            "pressure_and_dilemma": "Roman has no gavel and no lobbying budget; everything now rides on whether certified public records hold up under hostile judicial scrutiny on May 11.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Samira's PAC piece published completely independently with zero firewall bleed from Roman."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 11 appellate battle sharpens into pure Major Questions statutory scope."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Novak's bipartisan Suite 820 LDA notice and Samira's PAC trail rattle Section 614 co-sponsors while Halstead pivots cleanly to the D.C. Circuit."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Eight days until May 12 streaming premiere."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Novak issued bipartisan Suite 820 LDA notices using Valeria's registries", "Samira published the Section 614 PAC trail", "Two Appropriations co-sponsors are wavering", "Halstead dumped Gallagher immediately to keep May 11 clean"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["What specific compromise FTC commissioners might craft if D.C. Circuit judges question non-paid AI scope"],
                    "nested_tom": ["Roman appreciates Valeria's cold institutional realism keeping him grounded."],
                },
                "npc_valeria": {
                    "knows": ["Gallagher hired beltway compliance counsel citing 'administrative lag'", "Halstead scrubbed Gallagher from ICPA's site in fifteen minutes"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine quiet pride seeing her public registry work actually move Capitol Hill"],
                    "must_not_know": ["Roman and Hannah's private May 15 plans"],
                    "nested_tom": ["Valeria knows Roman prefers cold math over cheerleading."],
                },
                "npc_miriam_cho": {
                    "knows": ["FTC appellate briefs rest heavily on Judge Takahashi's spoliation record and Carl's notarized filing"],
                    "falsely_believes": ["None"],
                    "hides": ["Real worry over the two conservative circuit judges on May 11"],
                    "must_not_know": ["What Hannah and Claire will discuss on Monday's ethics bridge"],
                    "nested_tom": ["Miriam knows Roman is saving every dollar for his economy flight east."],
                },
            },
            "cause_and_effect": "Valeria's public Arizona delinquency catch and Samira's FEC trail converge on Capitol Hill -> Because Sharon Novak serves formal bipartisan Suite 820 LDA notices -> Two Section 614 co-sponsors waver while Halstead ruthlessly amputates Gallagher to keep his May 11 Major Questions argument spotless.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Celebrates Gallagher going to federal prison immediately.",
                    "original_chosen_reaction": "Pours cold Nevada water on celebration, explaining realistically that federal LDA civil cures take months and Halstead already amputated Gallagher cleanly before May 11.",
                    "new_light_reframe": "Grounds Season 4 in real Washington institutional physics rather than melodrama.",
                    "voice_fingerprint_check": "Pure Valeria ('pour cold Nevada water over your lunch', 'clean as a surgical amputation').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Calm analytical detachment recognizing real legal limits without losing resolve.",
                    "whole_life_pressure": "Checking $2,850 until Saturday's workshop net settles; May 11-15 seven days out.",
                    "sensory_perceptions": {"sight": "Printed Rayburn notice and Samira's PAC headline side by side on oak.", "hearing": "Valeria's crisp dry cadence from Las Vegas.", "touch_and_kinesthetics": "Warm porcelain mug beside his fingers.", "smell": "Dry desert air through the cracked screen.", "taste": "Iced tea."},
                    "triggered_memories": ["Beat 116 Valeria reading Coral Gables's bond wire off Boulder Highway."],
                    "emotions": {"surface_emotion": "cool_unsentimental_clarity", "hidden_underlying_emotion": "respect_for_institutional_craft"},
                    "needs": ["Keep Scottsdale solvent Saturday and prepare for Monday's flight booking"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp compliance instincts always scanning for the next exit door.",
                    "whole_life_pressure": "Nevada gaming audit shift resuming at 12:30 PM PDT.",
                    "sensory_perceptions": {"sight": "Las Vegas sun glaring off compliance plaza glass.", "hearing": "Miriam confirming Appropriations swing votes.", "touch_and_kinesthetics": "Cool stainless water flask in hand.", "smell": "Desert wind and dry sage.", "taste": "Cold water."},
                    "triggered_memories": ["Beat 58 clearing her own compliance desk on NGC-26-4092."],
                    "emotions": {"surface_emotion": "razor_institutional_realism", "hidden_underlying_emotion": "quiet_amusement_at_gallaghers_scramble"},
                    "needs": ["Finish lunch break strictly off-shift and keep her Nevada badge clean"],
                    "intentions": "Disconnect before 12:25 PM PDT and return to her office.",
                    "internal_monologue": "Gallagher always blamed the clerk. Halstead is the one who matters Tuesday morning.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran litigator focus preparing for appellate uncertainty.",
                    "whole_life_pressure": "Coordinating public amicus filings while keeping her own boutique docket afloat.",
                    "sensory_perceptions": {"sight": "Yellow highlighter across D.C. Circuit oral argument rules.", "hearing": "Midtown siren fading outside Chambers Street.", "touch_and_kinesthetics": "Heavy silver pen resting on legal pad.", "smell": "Old case binders.", "taste": "Black tea."},
                    "triggered_memories": ["Beat 185 watching Judge Takahashi issue the FTC referral."],
                    "emotions": {"surface_emotion": "taut_litigator_focus", "hidden_underlying_emotion": "cautious_hope_for_may_13_markup"},
                    "needs": ["Track both May 11 oral argument and May 13 markup cleanly"],
                    "intentions": "Monitor D.C. Circuit public filings through the weekend.",
                    "internal_monologue": "Section 614 is finally wobbling. Now let us see if Diane's appellate team survives Judge Sato.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s244},
        "player_handoff": {
            "active_dilemma": "Sharon Novak's bipartisan Suite 820 probe and Samira Patel's PAC trail have Section 614 bleeding, yet Halstead surgically cut Gallagher loose ahead of May 11's tough D.C. Circuit panel.",
            "prompt": "Reconcile Saturday May 8's Scottsdale workshop net with Marcus and Ray, then check in with Dennis, Maya, and Priya in Sunnyvale before booking your economy flight east.",
        },
    }
    beats.append((p244, b244))

    return beats


def _build_beats_245_248() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 245: Twelve Chairs Before the Storm
    # (Sat May 8, 2027, 11:10 AM MST / 2:10 PM EDT / 18:10 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p245 = (
        "Three days, twenty-three hours, and ten minutes later at Saturday, May 8, 2027 at 11:10 AM MST (2:10 PM EDT, 18:10 UTC), warm May sun pours across twelve folding chairs inside Ray Mendoza's Scottsdale roastery right after our paid Saturday workshop wraps cleanly with zero tourists outside the glass and Marcus transfers eight hundred eighty dollars in earned early-May workshop net after his split, Ray's utilities, and tax reserve, lifting my liquid checking honestly from two thousand eight hundred fifty up to three thousand seven hundred thirty dollars. "
        "Before I close the back-room laptop, I open a brief Sunnyvale split-screen call with Dennis, Maya, and Priya Subramanian beside stacked cardboard Seattle moving boxes in Maya's acoustics lab while Ray wipes cedar behind me. "
        "Setting my plain spiral ledger flat beside my ringless left hand, I check in across both rooms without a single grand speech: "
        "\"Eight hundred eighty net cleared clean after Marcus's split and Ray's utilities, putting my checking honestly back to three thousand seven hundred thirty ahead of Monday's economy ticket east. "
        "Marcus, confirm Tuesday and Saturday next week stay covered while I fly to Brooklyn Friday night after the FTC vote. "
        "And Sunnyvale, skip Washington for thirty seconds: Priya, tell us how packing for June first in Seattle actually feels, Maya, confirm your lab is steady even with that permanent January fifteen-grand hole on your books, and Dennis, tell me whether anyone besides Tempe actually downloaded our unbranded free syllabus.\""
    )
    s245 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun warms twelve stacked chairs beside Roman's $3,730 ledger. MARCUS and RAY MENDOZA stand behind Roman's laptop showing PRIYA SUBRAMANIAN, MAYA, and DENNIS beside Seattle moving boxes.",
        "",
        "ROMAN",
        "Eight hundred eighty net cleared clean after Marcus's split and Ray's utilities, putting my checking honestly back to three thousand seven hundred thirty ahead of Monday's economy ticket east. Marcus, confirm Tuesday and Saturday next week stay covered while I fly to Brooklyn Friday night after the FTC vote. And Sunnyvale, skip Washington for thirty seconds: Priya, tell us how packing for June first in Seattle actually feels, Maya, confirm your lab is steady even with that permanent January fifteen-grand hole on your books, and Dennis, tell me whether anyone besides Tempe actually downloaded our unbranded free syllabus. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "received_880_earned_early_may_workshop_net_checking_now_3730"}, "Roman receives +$880 earned early-May 12-chair workshop net after splits and utilities, raising checking from $2,850 to $3,730"),
        "",
        "MARCUS",
        "Tuesday and Saturday both have twelve paid ordinary names inked on the clipboard, Roman, zero viral sightseers on the sidewalk all week. Go buy your economy flight east Monday without sweating this room; Ray and I have Scottsdale locked.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Taped up four boxes of textbooks and two soldering irons this morning, Roman. Taking one hundred forty-eight thousand dollars in Seattle means a smaller apartment than Cupertino and zero free cafeteria kombucha, and I swear I slept eight straight hours last night for the first time since February. Just get through Tuesday's D.C. Circuit argument cleanly so Alder's lawyers stay in my rearview mirror.",
        "",
        "MAYA (ON SCREEN)",
        "My January fifteen-thousand-dollar Biscayne scar is still sitting right there on our Q-one tax ledger, zero fairy godmothers, yet both April Sunnyvale retainers cleared full and our May acoustic chamber test booked solid. We are hosting Priya's cheap taco send-off next week once May fourteenth closes.",
        "",
        "DENNIS (ON SCREEN)",
        "Now look at the public checksum server where we hosted your unbranded twelve-page Creative Commons syllabus, Roman: three hundred ten clean PDF downloads across fourteen public library systems in nine states, zero logos, zero email capture, zero upsells! Half the downloads came from ordinary guys reading about Tempe Public Library Room B on local forums! Remember October in Nevada when I paid four grand to memorize a jealous-girlfriend line? Three hundred ten strangers just got honest notes for the cost of a library printer. "
        + sc("W", "group_or_faction", "grp_velvet_cohort", 25, {"cohesion": "twelve_chairs_solvent_and_unbranded_creative_commons_guide_reaches_310_library_downloads"}, "Open-source unbranded 12-chair syllabus reaches 310 organic downloads across 14 public libraries with zero branding or royalties"),
        "",
        "RAY MENDOZA",
        "Good work, kids. Now go rest up before Monday, Roman, because Tuesday through Friday is going to test every single nail we hammered since autumn.",
    ])
    b245 = {
        "turn_metadata": {
            "beat_id": 245,
            "scene_title": "Twelve Chairs Before the Storm",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-08T18:10:00Z",
            "in_world_day_label": "Saturday, May 8, 2027 - 11:10 AM MST / 2:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 23 hours 10 minutes",
            "calendar_check": "Advances monotonically +95h10m from Beat 244 (2027-05-04T19:00Z -> 2027-05-08T18:10Z = Sat May 8, 11:10 AM MST / 2:10 PM EDT).",
            "why_cut_here": "Cuts on quiet earned warmth across Scottsdale and Sunnyvale (checking honestly rebuilt to $3,730, Priya packing for Seattle, 310 unbranded library downloads) right before the May 10-14 gauntlet.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his Scottsdale floor covered, his ledger balanced, and an honest check on Sunnyvale before May 11-14; his allies want him steady heading east.",
                    "what_if_they_fail": "Unchecked fatigue or ungrounded expectations would crack morale right before four brutal days in court, Congress, streaming, and rulemaking.",
                    "why_now": "Last calm Saturday before May 11 D.C. Circuit, May 12 premiere, May 13 Section 614 markup, and May 14 final vote.",
                },
                "value_charge_flip": "community_solvency: thin_$2,850 -> steady_$3,730_with_310_organic_downloads",
                "active_opposition_and_clock": "Three days to May 11 D.C. Circuit oral argument + four days to May 12 premiere + five days to May 13 Section 614 markup + six days to May 14 vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Ordinary honest craft is quietly multiplying across 14 public libraries without Roman's face or royalties attached. SHOULD: Hold that exact ground without turning pompous as the May 11-14 storm breaks.",
            "pressure_and_dilemma": "Balancing real financial modesty ($3,730 checking, $15k Q1 scar on Maya's books, 40% cut for Priya) against the sudden national spotlight arriving Tuesday through Friday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman prepares to book his self-funded economy ticket east Monday for May 15's ordinary-Tuesday table."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Six days until May 14 joint FTC-EU final vote."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Three days until May 11 D.C. Circuit oral argument."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Four days until May 12 global streaming premiere; Scottsdale sidewalk stayed quiet all week."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,730 after +$880 early-May net", "Marcus and Ray have next week's Scottsdale chairs locked", "Unbranded Creative Commons PDF reached 310 downloads across 14 libraries", "Priya is packing calmly for Seattle June 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["That an offshore free-tier AI startup will later scrape his Creative Commons PDF"],
                    "nested_tom": ["Roman feels genuine peer warmth hearing Dennis measure progress against Beat 1."],
                },
                "npc_dennis": {
                    "knows": ["310 clean PDF downloads logged across 14 public libraries in 9 states"],
                    "falsely_believes": ["The open-source syllabus is purely a force for good with zero downside"],
                    "hides": ["Quiet pride in how far he has come since Beat 1"],
                    "must_not_know": ["That Harborline AI is already preparing to ingest open-source facilitation guides"],
                    "nested_tom": ["Dennis knows Roman never wanted his own name on that PDF."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her Seattle lease starts June 1 on honest $148k pay", "May 11-14 closes the last federal cloud over her old employer"],
                    "falsely_believes": ["None"],
                    "hides": ["Small flutter of nerves about moving north alone"],
                    "must_not_know": ["What exact compromise FTC commissioners will weigh Thursday night"],
                    "nested_tom": ["Priya knows Maya's quiet solidarity carried her through spring."],
                },
            },
            "cause_and_effect": "Early-May twelve-chair workshops settle cleanly -> Because Marcus reconciles +$880 net and Dennis checks the public mirror -> Roman's checking honestly reaches $3,730 ahead of buying his Monday flight east while 310 library downloads prove unbranded craft travels without franchising.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Roman for saving her career.",
                    "original_chosen_reaction": "Jokes dryly about a smaller Seattle apartment and zero free cafeteria kombucha while noting she finally slept eight straight hours.",
                    "new_light_reframe": "Keeps Priya grounded, witty, and real.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('smaller apartment than Cupertino and zero free cafeteria kombucha').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, unhurried contentment seeing twelve ordinary chairs and 310 unbranded library downloads exist without his face on a billboard.",
                    "whole_life_pressure": "Checking $3,730; booking Monday's economy ticket east; four-day Washington gauntlet starts Tuesday.",
                    "sensory_perceptions": {"sight": "Cardboard Seattle boxes behind Priya on screen; twelve clean chairs behind him.", "hearing": "Dennis laughing softly over the speaker.", "touch_and_kinesthetics": "Warm wooden table edge beneath his knuckles.", "smell": "Fresh roasted coffee beans.", "taste": "Warm drip coffee."},
                    "triggered_memories": ["Beat 1 Dennis standing damp-collared on the Vegas staircase."],
                    "emotions": {"surface_emotion": "grounded_quiet_warmth", "hidden_underlying_emotion": "steady_readiness_for_may_11_to_15"},
                    "needs": ["Book Monday's self-funded economy ticket east and stay clear-eyed through Tuesday's court stream"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep peer fulfillment seeing his old Beat 1 self replaced by someone helping strangers for free.",
                    "whole_life_pressure": "Helping Priya load her Sunnyvale storage unit next weekend.",
                    "sensory_perceptions": {"sight": "Clean green download counter on his second monitor.", "hearing": "Maya tapping tape across a moving carton.", "touch_and_kinesthetics": "Mechanical keyboard keys cool under his fingertips.", "smell": "Cardboard and solder.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 1 freezing on the Bellagio-style mahogany bar stool."],
                    "emotions": {"surface_emotion": "quiet_peer_pride", "hidden_underlying_emotion": "deep_gratitude_for_honest_friends"},
                    "needs": ["Keep the public PDF mirror spotless and support Priya's move"],
                    "intentions": "Monitor May 11 court filings cleanly from San Jose.",
                    "internal_monologue": "Three hundred ten library downloads without one dime of upsell. That beats every script Tarek ever printed.",
                },
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Tough small-business pragmatism paired with genuine warmth for her team.",
                    "whole_life_pressure": "Permanent $15k Q1 tax hole balanced against May acoustic-chamber deliverables.",
                    "sensory_perceptions": {"sight": "Stacked tape gun and invoice folder beside the oscilloscope.", "hearing": "Ray's dry voice from Arizona.", "touch_and_kinesthetics": "Packing tape sticky on her thumb.", "smell": "Lab solder and warm tea.", "taste": "Black tea."},
                    "triggered_memories": ["Beat 114 losing her Palo Alto retainer over Bradford Keene's Delaware caption."],
                    "emotions": {"surface_emotion": "unsentimental_practical_warmth", "hidden_underlying_emotion": "pride_in_keeping_her_lab_unbought"},
                    "needs": ["Deliver May acoustic work on time and send Priya north with good tacos"],
                    "intentions": "Wrap weekend lab work and follow Tuesday's D.C. Circuit stream.",
                    "internal_monologue": "Still ate fifteen grand in January, still standing on our own feet in May. Fair enough.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s245},
        "player_handoff": {
            "active_dilemma": "Early-May workshop net rebuilt checking to $3,730; Monday May 10 brings your economy flight booking east and West 23rd Street's final pre-gauntlet recorded ethics bridge.",
            "prompt": "Book your $412 economy flight east out of pocket on Monday, May 10 and join Pacific Monthly's formal recorded bridge ahead of May 11-14.",
        },
    }
    beats.append((p245, b245))

    # =========================================================================
    # BEAT 246: Four Hundred Twelve Dollars East
    # (Mon May 10, 2027, 2:30 PM MST / 5:30 PM EDT / 21:30 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p246 = (
        "Two days, three hours, and twenty minutes later at Monday, May 10, 2027 at 2:30 PM MST (5:30 PM EDT, 21:30 UTC), eighteen hours before the D.C. Circuit convenes on Constitution Avenue, I click confirm on a four-hundred-twelve-dollar Phoenix-to-LaGuardia economy round-trip departing Friday afternoon May fourteenth right after the FTC-EU final vote so I can sit across Hannah's kitchen table Saturday May fifteenth, bringing my honest solvent checking balance from three thousand seven hundred thirty down to three thousand three hundred eighteen dollars with zero outside stipends. "
        "Two minutes later I join Pacific Monthly's final pre-gauntlet recorded ethics bridge on speakerphone with Claire Bennett, General Counsel Arthur Glick, Samira Patel on West Twenty-Third Street, and Hannah Cole calling over the metallic rattle of an economy Amtrak car heading south to Washington under Claire's locked thirty-percent Q-two travel cut. "
        "Logging my flight receipt cleanly onto Arthur's tape without crossing a single legal boundary, I open flatly: "
        "\"Four hundred twelve dollars economy round-trip booked out of my own three-thousand-seven-hundred-thirty checking balance, leaving three thousand three hundred eighteen dollars, departing Phoenix Friday afternoon strictly after the FTC-EU vote closes, Arthur, so stamp that itinerary onto your compliance log right now. "
        "Zero FTC legal chatter crossing your wall today. "
        "Give me West Twenty-Third Street's exact institutional temperature heading into tomorrow morning: Claire, confirm your thirty-percent cut still holds Hannah solo on economy trains through Friday, Samira, tell us straight whether Appropriations swing votes are actually moving off Section Six-Fourteen, and Hannah, tell me whether Becker's May twelfth press screeners already hit Washington.\""
    )
    s246 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon glare crosses Roman's $412 flight confirmation and $3,318 balance. Speakerphone links CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) over Amtrak clatter.",
        "",
        "ROMAN",
        "Four hundred twelve dollars economy round-trip booked out of my own three-thousand-seven-hundred-thirty checking balance, leaving three thousand three hundred eighteen dollars, departing Phoenix Friday afternoon strictly after the FTC-EU vote closes, Arthur, so stamp that itinerary onto your compliance log right now. Zero FTC legal chatter crossing your wall today. Give me West Twenty-Third Street's exact institutional temperature heading into tomorrow morning: Claire, confirm your thirty-percent cut still holds Hannah solo on economy trains through Friday, Samira, tell us straight whether Appropriations swing votes are actually moving off Section Six-Fourteen, and Hannah, tell me whether Becker's May twelfth press screeners already hit Washington. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "booked_412_economy_phx_nyc_flight_for_may_14_checking_now_3318"}, "Roman pays $412 out of pocket for a Friday afternoon PHX-NYC economy round-trip, moving checking from $3,730 to $3,318"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Itinerary stamped cleanly onto compliance file four-eighteen, Mr. Halek. Zero personal contact until after Friday's joint FTC-EU roll call adjourns, and log your Saturday dinner receipt in Brooklyn strictly as a precaution until our Sunday print wrap locks.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Thirty-percent Q-two travel cut stays locked straight through June thirtieth, Roman, zero magic bailout from our corporate board. Hannah rides economy rail into Union Station tonight, covers D.C. Circuit tomorrow, covers Section Six-Fourteen Thursday, and takes the Brussels live-wire desk Friday.",
        "",
        "SAMIRA PATEL (V.O.)",
        "Good news on the Hill though, strictly public count: after my PAC and roundtable piece ran alongside Sharon Novak's bipartisan Suite eight-twenty inquiry, three moderate Appropriations members quietly informed leadership they will NOT carry water for Brent Gallagher's unregistered coalition on Thursday! Section Six-Fourteen's margin just shrank to two votes.",
        "",
        "Sharp rail brakes squeal over Hannah's line before she cuts in, voice frayed and razor-edged.",
        "",
        "HANNAH (V.O.)",
        "Arthur, I swear if I have to email you one more Brooklyn deli receipt after living out of a forty-two-dollar train seat while Nolan Becker's press screeners are ALREADY trending on media Twitter, I am going to scream! Two Beltway gossip newsletters clipped my Constitution Avenue sidewalk walk ten minutes ago calling our transparency note 'cozy,' and I haven't even stepped off Amtrak yet! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "raw_unsentimental_vulnerability -> razor_frayed_defiance", "knowledge_gained": "may_12_press_screeners_already_trending_sidewalk_clip_ahead_of_premiere"}, "Hannah snaps under the exhaustion of solo economy travel and trending May 12 press-screener chatter over her sidewalk clip"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Let gossip newsletters chew on our transparency note all night, Hannah; our factual record is bulletproof. Catch your taxi from Union Station, sleep six hours, and put four days of clean reporting into print. Bridge closed cleanly, Mr. Halek.",
    ])
    b246 = {
        "turn_metadata": {
            "beat_id": 246,
            "scene_title": "Four Hundred Twelve Dollars East",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-05-10T21:30:00Z",
            "in_world_day_label": "Monday, May 10, 2027 - 2:30 PM MST / 5:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 20 minutes",
            "calendar_check": "Advances monotonically +51h20m from Beat 245 (2027-05-08T18:10Z -> 2027-05-10T21:30Z = Mon May 10, 2:30 PM MST / 5:30 PM EDT).",
            "why_cut_here": "Cuts on Hannah snapping sharply at Arthur over trending May 12 screener clips while Claire holds the line, real exhaustion and friction right before May 11-14 opens.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his May 14 flight cleanly logged and an honest read on May 11-14; Hannah wants to finish four brutal days without being nickeled-and-dimed by compliance optics and media-gossip clips.",
                    "what_if_they_fail": "One sloppy slip under exhaustion hands Beltway critics ammunition against Pacific Monthly's reporting right before the final vote.",
                    "why_now": "Eighteen hours before May 11 D.C. Circuit oral argument; May 12 press screeners just leaked onto Beltway Twitter.",
                },
                "value_charge_flip": "pre_gauntlet_poise: composed -> frayed_under_screener_noise",
                "active_opposition_and_clock": "May 11 D.C. Circuit in 18 hours + May 12 premiere screeners trending + 30% Q2 travel cut + razor-thin 2-vote Section 614 margin.",
                "someone_behaves_badly": "Hannah loses patience right on Arthur Glick's recorded ethics bridge, snapping at having to log Brooklyn deli receipts while Beltway newsletters already sneer at her Constitution Avenue sidewalk clip.",
            },
            "core_problem": "IS: Even with a spotless firewall and $412 self-funded airfare, media gossip and budget cuts still grind down real human nerves. SHOULD: Endure the noise cleanly without blinking for four final days.",
            "pressure_and_dilemma": "Roman cannot comfort Hannah privately on Arthur's recorded bridge; both have to sit behind separate walls through Friday afternoon before May 15 arrives.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman logs his $412 Friday afternoon flight strictly post-vote; total off-docket silence holds until Friday evening."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "All four final days (May 11-14) now run back to back."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Samira's PAC exposé narrows Section 614 to a 2-vote razor edge ahead of Thursday."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Press screeners of Episode Three already spark Beltway newsletter sniping at Hannah's sidewalk clip."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $3,318 after $412 PHX-NYC economy round-trip", "Appropriations Section 614 margin narrowed to 2 votes", "May 12 screener clips of Hannah's sidewalk walk are already trending in Beltway newsletters"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine worry over how bone-tired Hannah sounds on that train"],
                    "must_not_know": ["How Judge Kenneth Sato will interrogate FTC counsel tomorrow morning"],
                    "nested_tom": ["Roman hears Hannah's snap at Arthur for what it is: six months of exhaustion finally showing through armor."],
                },
                "npc_hannah": {
                    "knows": ["Beltway newsletters are mocking her sidewalk clip ahead of May 12", "Roman paid $412 out of pocket to fly east strictly after Friday's vote"],
                    "falsely_believes": ["None"],
                    "hides": ["Real sting at being called 'cozy' after sacrificing so much for spotless ethics"],
                    "must_not_know": ["What Grant Halstead offered Roman on April 27"],
                    "nested_tom": ["Hannah knows Roman caught the fatigue behind her snap and will hold Saturday May 15 steady."],
                },
                "npc_claire": {
                    "knows": ["30% Q2 budget cut stays locked through June 30", "Samira's PAC piece shifted three Appropriations swing votes"],
                    "falsely_believes": ["None"],
                    "hides": ["Early plans to offer Hannah an autumn New York-Brussels DSA fellowship once Q2 closes"],
                    "must_not_know": ["What Roman and Hannah decide for their long-term bicoastal calendar"],
                    "nested_tom": ["Claire sees Hannah is running on fumes and is already proud of her grit."],
                },
            },
            "cause_and_effect": "Roman books his self-funded $412 Friday flight ($3,318 checking) and logs it cleanly -> Because May 12 press screeners hit Beltway newsletters while Hannah rides economy rail -> Tension peaks cleanly right before Tuesday's D.C. Circuit oral argument opens the May 11-14 gauntlet.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Stays endlessly serene and heroic about Beltway gossip and economy travel.",
                    "original_chosen_reaction": "Snaps bluntly at Arthur over having to log Brooklyn deli receipts while Beltway newsletters already mock her sidewalk clip before she even steps off Amtrak.",
                    "new_light_reframe": "Makes her human cost unmistakably real and raises the emotional stakes of May 15.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('living out of a forty-two-dollar train seat', 'calling our transparency note cozy').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective impulse instantly checked by firewall discipline; honors her professionalism by not coddling her on Claire's line.",
                    "whole_life_pressure": "Checking $3,318; May 11 D.C. Circuit livestream opens at 6:30 AM MST tomorrow.",
                    "sensory_perceptions": {"sight": "Printed flight confirmation ($412) beside his ringless left hand.", "hearing": "Amtrak steel brakes screeching behind Hannah's clipped voice.", "touch_and_kinesthetics": "Cool oak grain under his palm.", "smell": "Warm desert afternoon air.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 216 hearing Hannah snap across nine time zones from a cramped Brussels desk."],
                    "emotions": {"surface_emotion": "steady_disciplined_restraint", "hidden_underlying_emotion": "quiet_fierce_determination_to_make_may_15_real"},
                    "needs": ["Follow May 11 D.C. Circuit oral argument cleanly tomorrow morning"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Bone-deep travel fatigue colliding with pride after six months of spotless ethics.",
                    "whole_life_pressure": "Four-day Washington/Brussels sprint on economy rail; Beltway newsletters mocking her sidewalk shot.",
                    "sensory_perceptions": {"sight": "Rain-streaked Maryland trees blurring past Car Four coach glass.", "hearing": "Claire's dry steady command cutting through rail clatter.", "touch_and_kinesthetics": "Canvas satchel strap digging into her shoulder.", "smell": "Amtrak snack-car coffee.", "taste": "Warm seltzer."},
                    "triggered_memories": ["Beat 239 promising Saturday May 15 with zero dockets left."],
                    "emotions": {"surface_emotion": "razor_frayed_defiance", "hidden_underlying_emotion": "exhausted_longing_for_saturday_quiet"},
                    "needs": ["Check into her plain D.C. hotel, sleep six hours, and crush Tuesday's D.C. Circuit report"],
                    "intentions": "Take the Union Station cab line and file sharp tomorrow morning.",
                    "internal_monologue": "Four more days. Four more days of economy trains and smug newsletters, then nobody gets to touch Saturday.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Hard-earned newsroom steel protecting her lead reporter without coddling her.",
                    "whole_life_pressure": "Q2 30% cut locked through June 30; preparing autumn transatlantic fellowship pitch for the board.",
                    "sensory_perceptions": {"sight": "Printed layout of Samira's Section 614 follow-up on mahogany.", "hearing": "Arthur clicking his pen beside the recorder.", "touch_and_kinesthetics": "Smooth brass lamp pull.", "smell": "Old print galleys.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 207 killing Becker's $180,000 licensing deal to protect masthead independence."],
                    "emotions": {"surface_emotion": "flinty_unbought_resolve", "hidden_underlying_emotion": "deep_pride_in_hannah_and_samira"},
                    "needs": ["Keep May 11-14 coverage spotless and win the autumn fellowship budget"],
                    "intentions": "Review Hannah's D.C. Circuit lead tomorrow afternoon.",
                    "internal_monologue": "She is exhausted and still sharper than half of Washington. She earned Brussels this fall.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s246},
        "player_handoff": {
            "active_dilemma": "Your $412 Friday flight east is logged ($3,318 checking), May 12 press screeners are already stirring noise, and tomorrow morning Tuesday May 11 brings the D.C. Circuit Major Questions oral argument.",
            "prompt": "Follow the live May 11 D.C. Circuit oral argument and join Miriam Cho and Diane Okafor right after the three-judge panel issues its emergency stay ruling.",
        },
    }
    beats.append((p246, b246))

    # =========================================================================
    # BEAT 247: Three Judges on Constitution Avenue
    # (Tue May 11, 2027, 9:45 AM MST / 12:45 PM EDT / 16:45 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p247 = (
        "Nineteen hours and fifteen minutes later at Tuesday, May 11, 2027 at 9:45 AM MST (12:45 PM EDT, 16:45 UTC), the public D.C. Circuit Court of Appeals live audio stream fades out across my Phoenix kitchen oak after ninety scorching minutes of oral argument on ICPA's Major Questions Doctrine stay petition, followed immediately by a crisp two-to-one per curiam bench ruling read from the panel chair. "
        "Two minutes later Miriam Cho dials in from Chambers Street beside FTC Deputy Staff Director Diane Okafor stepping into a quiet hallway alcove outside the E. Barrett Prettyman Courthouse on Constitution Avenue. "
        "Having just listened to Judge Kenneth Sato grill FTC appellate counsel raw on Section Eighteen statutory scope before Judge Evelyn Ramirez pinned Grant Halstead straight onto Carl Hendricks's notarized supplemental clarification and Judge Takahashi's spoliation order, I skip every cheer and cut straight to the appellate scar embedded inside paragraph two of the bench order: "
        "\"We survived the emergency stay two to one, Director Okafor, Miriam, so Friday's joint FTC-EU vote is still alive. "
        "Now stop celebrating for thirty seconds and read Judge Kenneth Sato's sharp concurring caveat back to me plain. "
        "Judge Ramirez nailed Grant Halstead cold using Carl Hendricks's notarized Tempe clarification and Judge Takahashi's firmware spoliation record, which killed his emergency stay. "
        "Yet Judge Sato explicitly warned from the bench that if Friday's final rule stretches beyond paid commercial billing fraud into free or ad-supported conversational software, this same circuit stays enforcement on post-enactment review. "
        "Tell me straight what that judicial warning just did to your Commission majority heading into Thursday and Friday.\""
    )
    s247 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "D.C. Circuit public audio clicks silent beside Roman's yellow legal pad. Speakerphone connects MIRIAM CHO (V.O.) and DIANE OKAFOR (V.O.) outside the Prettyman Courthouse.",
        "",
        "ROMAN",
        "We survived the emergency stay two to one, Director Okafor, Miriam, so Friday's joint FTC-EU vote is still alive. Now stop celebrating for thirty seconds and read Judge Kenneth Sato's sharp concurring caveat back to me plain. Judge Ramirez nailed Grant Halstead cold using Carl Hendricks's notarized Tempe clarification and Judge Takahashi's firmware spoliation record, which killed his emergency stay. Yet Judge Sato explicitly warned from the bench that if Friday's final rule stretches beyond paid commercial billing fraud into free or ad-supported conversational software, this same circuit stays enforcement on post-enactment review. Tell me straight what that judicial warning just did to your Commission majority heading into Thursday and Friday.",
        "",
        "DIANE OKAFOR (V.O.)",
        "Sharp ear, Mr. Halek. First, credit where it is due: when Grant Halstead stood at that lectern claiming Section Eighteen destroys ordinary blue-collar social clubs, Judge Evelyn Ramirez literally held up Carl Hendricks's notarized two-page Tempe clarification and asked counsel why ICPA deleted Carl's ten-fifty-eight repudiation of K Street! Halstead went dead silent for four full seconds, and the emergency stay died two to one on the spot! "
        + sc("M", "person_or_agent", "npc_grant_halstead", 25, {"emotional": "cold_calculation_pivoting_to_circuit_panel -> rattled_then_recalculating", "knowledge_gained": "dc_circuit_denied_emergency_stay_2_to_1_using_carls_clarification_yet_reserved_free_tier_review"}, "D.C. Circuit denies ICPA's emergency stay 2-1 after Judge Ramirez confronts Halstead with Carl's notarized filing, while Judge Sato reserves free-tier review"),
        "",
        "DIANE OKAFOR (V.O.)",
        "Now hear the real Washington blood price sitting inside Judge Sato's caveat: our swing third commissioner already texted my chief of staff walking down the marble steps! To bulletproof Friday's final rule against post-enactment Major Questions reversal, the Commission majority is demanding we anchor final enforcement strictly to paid commercial subscriptions and paid biometric exit contracts, leaving free or ad-supported adaptive AI companions outside Section Eighteen for now! "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "dc_circuit_stay_denied_2_to_1_commission_majority_weighing_narrowed_paid_scope_compromise"}, "May 11 stay fails 2-1, yet Judge Sato's caveat forces FTC commissioners to narrow final rule toward paid subscriptions ahead of May 14", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "MIRIAM CHO (V.O.)",
        "And notice who smiled once walking out the revolving doors past the cameras two minutes ago, Roman: Grant Halstead! He lost his emergency stay today, yet Judge Sato just drew him a bright neon map showing exactly how Silicon Valley can route around Friday's rule using 'free' ad-supported wellness AI!",
        "",
        "DIANE OKAFOR (V.O.)",
        "Imperfect statute beats a dead statute overturned by three judges, Miriam, and Brussels still enforces Article Twenty-Five across Europe regardless. Tomorrow night Nolan Becker's docuseries drops globally, Thursday morning House Appropriations marks up Section Six-Fourteen, and forty-eight hours later we find out what survives. Stay steady in Phoenix.",
    ])
    b247 = {
        "turn_metadata": {
            "beat_id": 247,
            "scene_title": "Three Judges on Constitution Avenue",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-05-11T16:45:00Z",
            "in_world_day_label": "Tuesday, May 11, 2027 - 9:45 AM MST / 12:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 15 minutes",
            "calendar_check": "Advances monotonically +19h15m from Beat 246 (2027-05-10T21:30Z -> 2027-05-11T16:45Z = Tue May 11, 9:45 AM MST / 12:45 PM EDT).",
            "why_cut_here": "Cuts on the quintessential HBO institutional reversal: ICPA's stay fails 2-1 thanks to Carl's notarized filing, YET Judge Sato's Major Questions caveat forces an imperfect narrowing compromise that hands Halstead his next loophole.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Okafor wants Friday's rule to survive D.C. Circuit review; Grant Halstead wants either an immediate stay or a constitutional boundary carving out free-tier AI.",
                    "what_if_they_fail": "Overreaching invites total Major Questions invalidation; narrowing saves the paid-subscription rule while leaving a real free-tier AI loophole open.",
                    "why_now": "May 11 oral argument just closed with a live 2-1 per curiam ruling.",
                },
                "value_charge_flip": "appellate_stay: blocked_2_to_1 -> yes_but_narrowed_scope_loophole_opened",
                "active_opposition_and_clock": "Judge Kenneth Sato's Major Questions boundary + May 12 global streaming premiere tomorrow + May 13 Section 614 markup in 48 hours.",
                "someone_behaves_badly": "Grant Halstead is caught omitting Carl's 10:58 AM repudiation in open appellate court, then immediately smiles walking out the courthouse doors upon spotting Judge Sato's free-tier loophole.",
            },
            "core_problem": "IS: Winning a 2-1 stay denial in real administrative law still exacts a steep statutory compromise. SHOULD: Take the real, durable win on paid billing traps without deluding yourself that K Street stopped innovating.",
            "pressure_and_dilemma": "Diane Okafor must narrow Section 18 to paid commercial subscriptions to hold her 3rd commissioner vote and survive post-enactment review, creating the exact real-world seam Season 5 will inherit.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah covers the Prettyman Courthouse argument strictly from the press gallery with zero private contact."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 11 stay denied 2-1; FTC majority begins drafting narrowed paid-subscription scope to survive post-enactment review."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Half of the trigger (D.C. Circuit stay) is defeated 2-1; House Appropriations Section 614 markup on May 13 remains live."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "May 12 streaming premiere drops globally tomorrow evening."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["D.C. Circuit denied ICPA's stay 2-1 after Judge Ramirez confronted Halstead with Carl's notarized filing", "Judge Sato's caveat pushes FTC's 3rd swing commissioner toward narrowing the rule to paid subscriptions/clubs", "Halstead spotted the free/ad-supported AI loophole walking out"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["That an offshore startup called Harborline AI is already funded to exploit that exact free-tier loophole"],
                    "nested_tom": ["Roman understands instantly why Diane Okafor chose an imperfect surviving rule over a noble dead one."],
                },
                "npc_diane_okafor": {
                    "knows": ["Swing commissioner insists on paid-subscription scope to bulletproof against Sato's caveat", "Section 614 still looms Thursday"],
                    "falsely_believes": ["None"],
                    "hides": ["Private frustration that free-tier AI companions slip past Section 18 for now"],
                    "must_not_know": ["Roman's personal May 15 Brooklyn plans"],
                    "nested_tom": ["Diane respects that Roman grasped the constitutional math without lecturing her."],
                },
                "npc_grant_halstead": {
                    "knows": ["Stay denied 2-1, Carl's filing stung badly in open court", "Judge Sato just drew a constitutional shield around free/ad-supported AI platforms"],
                    "falsely_believes": ["Section 614 still has an outside shot Thursday if leadership whips hard"],
                    "hides": ["Quiet advisory emails already moving to Zurich/San Francisco free-companion founders"],
                    "must_not_know": ["Exact count of Novak's bipartisan LDA committee whip"],
                    "nested_tom": ["Halstead knows Miriam saw him smile on the courthouse steps."],
                },
            },
            "cause_and_effect": "Carl's notarized Tempe filing and Judge Takahashi's spoliation order defeat ICPA's emergency stay 2-1 -> Because Judge Kenneth Sato warns against stretching Section 18 into non-paid software -> FTC's swing commissioner pushes a narrowed paid-subscription compromise, giving Halstead a glimpse of the free-tier loophole ahead of May 14.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Declares total historic triumph over Silicon Valley.",
                    "original_chosen_reaction": "Celebrates Carl's filing for five seconds, then bluntly states the hard institutional trade-off: narrowing the rule to paid subscriptions beats getting vacated by three appellate judges.",
                    "new_light_reframe": "Delivers genuine *The Wire* / HBO institutional maturity, real rules are won in inches, not clean sweeps.",
                    "voice_fingerprint_check": "Pure Diane Okafor ('Imperfect statute beats a dead statute overturned by three judges').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed recognition that real power always looks for the next legal seam rather than surrendering.",
                    "whole_life_pressure": "Checking $3,318; May 12 premiere tomorrow night; May 13 Section 614 markup Thursday.",
                    "sensory_perceptions": {"sight": "Yellow legal pad scribbled with Judge Sato's caveat.", "hearing": "D.C. street traffic behind Diane Okafor's cell mic.", "touch_and_kinesthetics": "Cool ballpoint pen rolling between his fingers.", "smell": "Morning coffee.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 128 Valeria noting hustlers trade velvet ropes for linen slacks whenever one market closes."],
                    "emotions": {"surface_emotion": "sharp_unsentimental_realism", "hidden_underlying_emotion": "quiet_gratitude_for_carls_notarized_courage"},
                    "needs": ["Hold Scottsdale steady through tomorrow night's May 12 premiere"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Weary institutional pragmatism balancing statutory ambition against judicial survival.",
                    "whole_life_pressure": "Drafting the narrowed manager's amendment before Thursday's Commission briefing while tracking Section 614.",
                    "sensory_perceptions": {"sight": "White marble steps of Prettyman Courthouse glowing in noon sun.", "hearing": "Press shutters clicking down the sidewalk near Hannah's row.", "touch_and_kinesthetics": "Heavy leather federal briefcase tugging her left hand.", "smell": "Warm DC pavement and spring pollen.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 229 Carl pushing K Street's talking-point card away from his microphone."],
                    "emotions": {"surface_emotion": "clipped_institutional_pragmatism", "hidden_underlying_emotion": "genuine_relief_stay_failed_2_to_1"},
                    "needs": ["Lock her 3rd commissioner vote cleanly before Friday's roll call"],
                    "intentions": "Head straight back to 600 Pennsylvania Avenue to draft the narrowed scope language.",
                    "internal_monologue": "We won the stay and paid for it with the free-tier carve-out. Still beats watching the whole rule get vacated in August.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic vigilance spotting Halstead's smile on the steps immediately.",
                    "whole_life_pressure": "Tracking House Appropriations markup text ahead of Thursday.",
                    "sensory_perceptions": {"sight": "Live appellate docket printout on her Chambers Street desk.", "hearing": "Diane's footsteps echoing across DC stone.", "touch_and_kinesthetics": "Silver pen tapping yellow margin notes.", "smell": "Fresh printer toner.", "taste": "Oolong tea."},
                    "triggered_memories": ["Beat 88 watching Rafael Solis spin weights offshore the moment NY AG moved."],
                    "emotions": {"surface_emotion": "alert_veteran_caution", "hidden_underlying_emotion": "admiration_for_carl_hendricks"},
                    "needs": ["Monitor Thursday's Section 614 markup and Friday's final rule text"],
                    "intentions": "Send Roman a crisp one-page summary of Judge Sato's caveat.",
                    "internal_monologue": "Halstead smiled walking past the doors. That means the next battle is already written in free-tier software.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s247},
        "player_handoff": {
            "active_dilemma": "The D.C. Circuit denied ICPA's emergency stay 2-1 using Carl's notarized filing while forcing a narrowed paid-subscription compromise; tomorrow evening Wednesday May 12 brings the global streaming premiere of 'The Velvet Trap.'",
            "prompt": "Meet Ray Mendoza, Marcus, and Carl Hendricks at the Scottsdale roastery on Wednesday evening, May 12 as 'The Velvet Trap' premieres globally and public noise hits Arizona and Washington.",
        },
    }
    beats.append((p247, b247))

    # =========================================================================
    # BEAT 248: The Velvet Trap Premieres
    # (Wed May 12, 2027, 8:15 PM MST / 11:15 PM EDT / Thu 03:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p248 = (
        "One day, ten hours, and thirty minutes later at Wednesday, May 12, 2027 at 8:15 PM MST (11:15 PM EDT, Thursday 03:15 UTC), two hours after Glass House Pictures dropped all three episodes of 'The Velvet Trap' globally to millions of streaming screens, warm overhead bulbs glow quiet over twelve empty folding chairs inside Ray Mendoza's locked, dark-windowed Scottsdale roastery. "
        "Outside on Scottsdale Road, two curious slow-rolling sedans brake briefly beside Ray's plain printed window card reading 'Roastery Closed 5 PM - Public Library Discussion Guide Free Online,' find zero cameras, zero neon sign, and zero celebrity coach standing on the curb, and drift away into ordinary traffic. "
        "Inside beside Ray and Marcus sits Carl Hendricks holding a paper cup of decaf after driving straight up from his third weekly circle at Tempe Public Library Room B, while Tarek Haddad's dry Austin text sits face-up beside mixed press reviews praising Carl's dignity, hammering my twenty twenty-four Leblon quote all over again, and nitpicking Hannah's Constitution Avenue sidewalk clip despite Pacific Monthly's upfront transparency note. "
        "Setting my phone face-down beside my ringless left hand without flinching at the noisy reviews, I look across at Ray, Marcus, and Carl: "
        "\"Ten million streaming screens just got three hours of my worst twenty twenty-four Vegas quotes, Carl's honest corridor indictment of twelve chairs, and two media columnists sniping at Hannah's sidewalk walk, and look out Ray's front window: two slow cars rolled past, read a plain black-and-white paper sign, and drove right home without one phone gimbal touching this alley. "
        "Read Tarek's text from Texas if you want a laugh: 'Watched Episode One in a truck stop. Glad I skipped 7B. Still think you're crazy.' "
        "Give me the unvarnished verdict across this cedar right now, Ray, Marcus, Carl: did May twelfth turn our rooms into a circus, or can we finally bury Hollywood tonight?\""
    )
    s248 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NIGHT",
        "",
        "Outside dark glass, two slow sedans pass Ray's plain printed window notice and vanish. Inside, RAY MENDOZA, MARCUS, and CARL HENDRICKS sit beside Roman's face-down phone.",
        "",
        "ROMAN",
        "Ten million streaming screens just got three hours of my worst twenty twenty-four Vegas quotes, Carl's honest corridor indictment of twelve chairs, and two media columnists sniping at Hannah's sidewalk walk, and look out Ray's front window: two slow cars rolled past, read a plain black-and-white paper sign, and drove right home without one phone gimbal touching this alley. Read Tarek's text from Texas if you want a laugh: 'Watched Episode One in a truck stop. Glad I skipped 7B. Still think you're crazy.' Give me the unvarnished verdict across this cedar right now, Ray, Marcus, Carl: did May twelfth turn our rooms into a circus, or can we finally bury Hollywood tonight?",
        "",
        "RAY MENDOZA",
        "Not a single lens crossed my threshold from March to May, kid, and two bored drivers looking at a closed coffee shop ain't a circus. Tomorrow morning I fire up the Guatemalan roast at six like nobody in Burbank exists. Still hate seeing your ugly twenty twenty-four Leblon line trending on Twitter again, though; good reminder why you keep your mouth shut and sweep floors.",
        "",
        "MARCUS",
        "Check the server counter Dennis just texted me five minutes after Episode Three's Creative Commons title card rolled, Roman: zero VIP franchise brokers emailed our inbox tonight because Becker showed in plain white text that the whole guide is free! Instead, fourteen hundred ordinary downloads hit our public PDF mirror in two hours, and every single Scottsdale seat for Saturday stayed confirmed without one tourist begging for selfies! "
        + sc("N", "rule_or_effect", "trg_s4_premiere_cut_and_scottsdale_reckoning", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_may_12_premiere_lands_with_mixed_nuance_ray_stays_camera_free_and_tempe_stays_independent"}, "The Velvet Trap premieres globally with real nuance and mixed press noise while Ray's roastery stays camera-free, open-source PDFs surge organically, and Carl's Tempe circle holds independent, retiring the premiere trigger cleanly", trigger_id="trg_s4_premiere_cut_and_scottsdale_reckoning", targets=["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"]),
        "",
        "Carl sets his empty paper cup squarely beside the cedar counter, grinning wryly.",
        "",
        "CARL HENDRICKS",
        "Funny thing happened in Tempe Public Library Room B an hour ago, Roman: two new guys walked in holding phones saying they watched Episode Three and expected some shiny charismatic guru running the room. When they saw six tired working guys in folding chairs drinking thermos coffee with zero branding and zero fees, one guy looked disappointed and the other guy actually sat down and stayed ninety minutes. Plus Judge Ramirez using my notarized page yesterday to knock Halstead's stay sideways felt pretty damn good. "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 25, {"emotional": "wry_steady_ownership -> grounded_quiet_pride", "knowledge_gained": "tempe_library_room_b_stays_independent_after_may_12_premiere_with_six_regulars"}, "Carl confirms Tempe Public Library Room B stayed grounded and independent through premiere night"),
        "",
        "RAY MENDOZA",
        "Hollywood is done, kid. Turn off your lights, get six hours of sleep, and watch Congress vote on Section Six-Fourteen in the morning.",
    ])
    b248 = {
        "turn_metadata": {
            "beat_id": 248,
            "scene_title": "The Velvet Trap Premieres",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-13T03:15:00Z",
            "in_world_day_label": "Wednesday, May 12, 2027 - 8:15 PM MST / 11:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 10 hours 30 minutes",
            "calendar_check": "Advances monotonically +34h30m from Beat 247 (2027-05-11T16:45Z -> 2027-05-13T03:15Z = Wed May 12, 8:15 PM MST / 11:15 PM EDT).",
            "why_cut_here": "Cuts right after May 12's global streaming premiere lands with real mixed noise (old 2024 Leblon flames + Beltway sniping + organic PDF downloads + camera-free roastery + independent Tempe room), explicitly retiring `trg_s4_premiere_cut_and_scottsdale_reckoning`.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to see if his open-source boundary and Ray's no-camera wall survive ten million streaming viewers; Ray, Marcus, and Carl want ordinary craft untouched by fame.",
                    "what_if_they_fail": "Viral fame turns twelve honest chairs into another Scottsdale spectacle.",
                    "why_now": "Two hours after the global premiere of 'The Velvet Trap' on Wednesday May 12, 48 hours before May 14's final vote.",
                },
                "value_charge_flip": "public_spotlight: looming_circus -> absorbed_cleanly_with_mixed_noise",
                "active_opposition_and_clock": "Mixed online backlash on Roman's 2024 Rio past + media-columnist sniping at Hannah's street clip + House Appropriations Section 614 markup in 12 hours.",
                "someone_behaves_badly": "Ray bluntly reminds Roman that seeing his 2024 Leblon line trending again is a healthy reminder to keep sweeping floors instead of buying his own press, and a premiere tourist in Tempe walks out disappointed not to find a charismatic guru.",
            },
            "core_problem": "IS: Ten million viewers now hold a messy, nuanced, unvarnished portrait of Roman, Carl, Hannah, and K Street. SHOULD: Absorb mixed public judgment without chasing applause or defending your image.",
            "pressure_and_dilemma": "No magic triumph, the old Rio quote still stings online and media columnists still poke at Hannah, yet twelve chairs, Ray's glass, and Tempe Room B survive intact.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman keeps zero private contact with Hannah despite columnists sniping at her street clip; Arthur's transparency note holds."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Premiere's Episode Three contrast of Gallagher vs. Carl builds real public tailwind ahead of May 13-14."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Twelve hours until House Appropriations Section 614 markup Thursday morning."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "expired_explicitly", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Explicitly retired as May 12's premiere drops globally with mixed nuance, zero cameras enter Ray's roastery, VIP franchise inquiries vanish, and Carl's Tempe circle stays independent."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["The Velvet Trap landed with nuanced critical praise for Carl alongside recurring online flames over 2024 Rio and media sniping at Hannah's street clip", "Ray's glass stayed camera-free and 1,400 clean PDF downloads hit in two hours", "Tarek watched Episode One in Texas and stayed glad he skipped 7B"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet sting on Hannah's behalf over media snipers"],
                    "must_not_know": ["Exact vote count waiting in Rayburn Room 2359 tomorrow morning"],
                    "nested_tom": ["Roman knows Ray's blunt jab about sweeping floors is genuine affection."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Hollywood never filmed inside his shop", "The premiere passed without wrecking his neighborhood block"],
                    "falsely_believes": ["None"],
                    "hides": ["Decision to bring up his October lease renewal once Roman finishes May 14"],
                    "must_not_know": ["What exact compromise FTC commissioners are drafting"],
                    "nested_tom": ["Ray sees Roman didn't even blink at the viral noise."],
                },
                "npc_carl_hendricks": {
                    "knows": ["One premiere viewer walked out wanting a guru while another stayed ninety minutes", "Judge Ramirez used his notarized filing to sink Halstead's stay"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride that his Tempe circle survived national TV unchanged"],
                    "must_not_know": ["Details of Roman's checking ledger"],
                    "nested_tom": ["Carl respects Roman as an equal, not a celebrity."],
                },
            },
            "cause_and_effect": "The Velvet Trap premieres globally with Becker's Creative Commons title card and unvarnished Episode Three -> Because Ray keeps cameras off his brick, Roman stripped his branding off the guide, and Carl holds Tempe Room B plain -> Viral franchise brokers vanish, 1,400 organic library downloads land, mixed press noise washes harmlessly past Scottsdale, and `trg_s4_premiere_cut_and_scottsdale_reckoning` retires cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Toasts Roman as a folk hero while the whole town applauds.",
                    "original_chosen_reaction": "Notes coolly that two slow cars ain't a circus, and jabs Roman about his ugly 2024 Leblon line trending again being a good reminder to sweep floors.",
                    "new_light_reframe": "Keeps the premiere grounded in real, messy human scale.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('two bored drivers looking at a closed coffee shop ain't a circus', 'good reminder why you keep your mouth shut and sweep floors').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, unsentimental calm; zero urge to check Twitter mentions or chase approval.",
                    "whole_life_pressure": "Checking $3,318; May 13 Section 614 markup in 12 hours; Friday flight east.",
                    "sensory_perceptions": {"sight": "Tail lights fading past Ray's plain black-and-white window card.", "hearing": "Quiet hum of the roaster cooling fan.", "touch_and_kinesthetics": "Warm cedar under his ringless left hand.", "smell": "Roasted coffee beans and dry desert night air.", "taste": "Clean air."},
                    "triggered_memories": ["Beat 54 reading his verbatim 2024 Leblon pull-quote at midnight in a Camelback motel."],
                    "emotions": {"surface_emotion": "steady_unflinching_calm", "hidden_underlying_emotion": "quiet_relief_closing_the_hollywood_chapter"},
                    "needs": ["Get six hours of sleep before House Appropriations convenes at 8:30 AM MST"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Enormous CPA relief seeing VIP franchise emails stop while real paid Saturday seats hold 100%.",
                    "whole_life_pressure": "Running Saturday's workshop solo while Roman is in Brooklyn.",
                    "sensory_perceptions": {"sight": "Dennis's green PDF download tally glowing on his screen.", "hearing": "Carl chuckling over decaf.", "touch_and_kinesthetics": "Plastic clipboard snug under his elbow.", "smell": "Cooling espresso.", "taste": "Decaf drip."},
                    "triggered_memories": ["Beat 234 waving a 30-city Paradise Valley franchise pitch angrily over this same counter."],
                    "emotions": {"surface_emotion": "relieved_partner_grin", "hidden_underlying_emotion": "pride_that_giving_it_away_worked"},
                    "needs": ["Lock Saturday's room cleanly while Roman flies east"],
                    "intentions": "Help Ray latch the alley door and head home.",
                    "internal_monologue": "Fourteen hundred clean downloads and zero franchise sharks. Giving away the PDF really was the smartest move we ever made.",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned confidence seeing his own Tempe circle survive a streaming premiere unchanged.",
                    "whole_life_pressure": "Hospital shift at 7 AM; $2,800 still in Arizona restitution queue.",
                    "sensory_perceptions": {"sight": "Empty paper decaf cup beside Roman's phone.", "hearing": "Cars rolling quietly down Scottsdale Road.", "touch_and_kinesthetics": "Worn denim jacket cuffs.", "smell": "Roasted beans.", "taste": "Decaf coffee."},
                    "triggered_memories": ["Beat 230 challenging Roman in the FTC marble corridor."],
                    "emotions": {"surface_emotion": "grounded_quiet_pride", "hidden_underlying_emotion": "warm_peer_respect_for_roman"},
                    "needs": ["Drive back to Tempe and sleep before his 7 AM hospital shift"],
                    "intentions": "Say good night cleanly and head out to his truck.",
                    "internal_monologue": "One guy walked out looking for a guru, the other stayed ninety minutes. That is how you know a room is real.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s248},
        "player_handoff": {
            "active_dilemma": "May 12's global premiere passed cleanly with Ray's roastery camera-free and Carl's Tempe room independent (`trg_s4_premiere_cut_and_scottsdale_reckoning` retired); Thursday morning May 13 brings the razor-thin House Appropriations markup on Section 614.",
            "prompt": "Watch the live House Appropriations Section 614 markup in Rayburn Room 2359 on Thursday morning, May 13 alongside Miriam Cho as Sharon Novak's Suite 820 LDA referral hits the floor.",
        },
    }
    beats.append((p248, b248))

    return beats


def _build_beats_249_252() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 249: Rayburn Room 2359: Section Six-Fourteen
    # (Thu May 13, 2027, 8:40 AM MST / 11:40 AM EDT / 15:40 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p249 = (
        "Twelve hours and twenty-five minutes later at Thursday, May 13, 2027 at 8:40 AM MST (11:40 AM EDT, 15:40 UTC), morning sun crosses my plain Phoenix kitchen oak beside the live House Appropriations markup webcast from Rayburn Room 2359, while Miriam Cho holds a crisp audio line from Chambers Street. "
        "For twenty tense minutes the subcommittee chair has defended Section Six-Fourteen fiercely as necessary to stop unelected FTC staff from copying European tech regulation, and Grant Halstead's K Street whip team still looks within one vote of keeping the defunding rider alive inside the omnibus bill. "
        "Then two moderate committee members request recognition simultaneously, holding printed copies of Sharon Novak's formal bipartisan House Oversight Lobbying Disclosure Act referral on Suite eight-twenty alongside Samira Patel's verified FEC and roundtable money trail, while Hannah Cole sits visible along the back press bench taking steady notes under her transparency header. "
        "Watching the subcommittee chair stiffen behind his gavel as the ranking member reads Brent Gallagher's unregistered Suite eight-twenty address straight into the Congressional Record, I lean toward Miriam's speakerphone with zero triumphalism: "
        "\"Turn up the committee audio one notch, Miriam, because the chair did not expect Sharon Novak's bipartisan Suite eight-twenty referral to hit Rayburn Room Twenty-Three-Fifty-Nine in the middle of markup. "
        "Twenty minutes ago K Street had the votes to bury Diane Okafor's budget before Friday, and now two swing members are waving Samira Patel's FEC roundtable checks right across the dais. "
        "Tell me straight off your Hill wire before they call the roll: did Novak's clerk actually transmit formal House Oversight referral notices to the clerk of the House this morning, and how close is this vote really going to land?\""
    )
    s249 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "On Roman's laptop webcast of Rayburn Room 2359, HANNAH writes on the press bench as the subcommittee chair grips his gavel. MIRIAM CHO (V.O.) holds speakerphone.",
        "",
        "ROMAN",
        "Turn up the committee audio one notch, Miriam, because the chair did not expect Sharon Novak's bipartisan Suite eight-twenty referral to hit Rayburn Room Twenty-Three-Fifty-Nine in the middle of markup. Twenty minutes ago K Street had the votes to bury Diane Okafor's budget before Friday, and now two swing members are waving Samira Patel's FEC roundtable checks right across the dais. Tell me straight off your Hill wire before they call the roll: did Novak's clerk actually transmit formal House Oversight referral notices to the clerk of the House this morning, and how close is this vote really going to land?",
        "",
        "On screen, the subcommittee chair pounds his gavel sharply across raised objections.",
        "",
        "APPROPRIATIONS CHAIR (ON SCREEN)",
        "The gentleman will suspend! Section Six-Fourteen concerns statutory jurisdiction over American technology platforms, NOT an outside trade coalition's Arizona LLC paperwork! I will not turn a federal funding markup into a television replay of last night's streaming documentary!",
        "",
        "MODERATE REPRESENTATIVE (ON SCREEN)",
        "Respectfully, Mr. Chairman, House Energy and Commerce bipartisan oversight counsel Sharon Novak formally transmitted an unregistered-lobbying referral on Suite eight-twenty, Seventeen-Hundred K Street Northwest at ten-fifteen this morning! The exact director whose coalition paid 'community roundtable' fees to sponsors of Section Six-Fourteen never filed under the federal Lobbying Disclosure Act and failed to post an Arizona consumer bond! I move to strike Section Six-Fourteen from the bill and request a recorded roll call!",
        "",
        "A wave of murmured conferrals erupts along the dais. Miriam speaks crisp over Chambers Street static.",
        "",
        "MIRIAM CHO (V.O.)",
        "Sharon Novak kept her exact Row One word, Roman: oversight cut both ways! Her bipartisan clerk stamped the Suite eight-twenty LDA referral into the House clerk's office at ten-fifteen Eastern, and paired with Samira Patel's verified FEC table, nobody on that dais wants their name tied to Brent Gallagher's unregistered coalition on C-SPAN! "
        + sc("M", "person_or_agent", "npc_sharon_novak", 25, {"emotional": "crisp_bipartisan_accountability -> quiet_institutional_vindication", "knowledge_gained": "bipartisan_suite_820_lda_referral_transmitted_to_house_clerk_ahead_of_section_614_roll_call"}, "Sharon Novak transmits formal bipartisan Suite 820 LDA referral to House Clerk right before Section 614 markup"),
        "",
        "MIRIAM CHO (V.O.)",
        "Still do not blink yet: leadership just called a two-hour recess to whip votes behind closed doors before the roll call hits at three o'clock Eastern! Stay near your phone at Ray's shop; this lands within five votes either way.",
    ])
    b249 = {
        "turn_metadata": {
            "beat_id": 249,
            "scene_title": "Rayburn Room 2359: Section Six-Fourteen",
            "location_id": "roman_phoenix_kitchen",
            "in_world_timestamp": "2027-05-13T15:40:00Z",
            "in_world_day_label": "Thursday, May 13, 2027 - 8:40 AM MST / 11:40 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 25 minutes",
            "calendar_check": "Advances monotonically +12h25m from Beat 248 (2027-05-13T03:15Z -> 15:40Z = Thu May 13, 8:40 AM MST / 11:40 AM EDT).",
            "why_cut_here": "Cuts on leadership calling an emergency two-hour whip recess after Sharon Novak's 10:15 AM bipartisan Suite 820 LDA referral and Samira's FEC table blow open the Section 614 markup floor.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Appropriations sponsors want Section 614 passed quietly inside the omnibus; moderate members armed with Novak's LDA referral and Samira's FEC table want a recorded roll-call strike.",
                    "what_if_they_fail": "If Section 614 survives markup, tomorrow's May 14 FTC behavioral-design vote loses funding authority overnight.",
                    "why_now": "Live House Appropriations markup in Rayburn Room 2359 twenty-four hours before May 14's vote.",
                },
                "value_charge_flip": "section_614_rider: near_passage -> forced_into_emergency_whip_recess",
                "active_opposition_and_clock": "Two-hour closed-door Appropriations leadership whip recess before 3:00 PM EDT roll call + Grant Halstead working Capitol phones.",
                "someone_behaves_badly": "The Appropriations Chair slams his gavel to cut off debate, dismissing unregistered K Street lobbying and unbonded consumer fraud as 'Arizona LLC paperwork' and 'streaming documentary' theater.",
            },
            "core_problem": "IS: K Street nearly buried Section 18 inside a midnight funding rider until independent bipartisan oversight (Novak) and independent journalism (Samira) collided on the floor. SHOULD: Watch how real democratic friction decides a razor-thin vote.",
            "pressure_and_dilemma": "Roman cannot call a single member of Congress; everything built across four seasons from Valeria's off-shift Arizona search to Carl's Tempe dignity now stands or falls on a 3:00 PM EDT roll call.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah covers Rayburn Room 2359 strictly from the press bench; Roman stays silent on his side of the country."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Tomorrow's FTC funding authority hangs on the 3:00 PM EDT roll call."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Novak's 10:15 AM bipartisan Suite 820 LDA referral and Samira's FEC trail force a recorded strike vote on Section 614."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Novak transmitted the formal bipartisan Suite 820 LDA referral at 10:15 AM EDT", "A recorded roll-call motion to strike Section 614 forced a two-hour whip recess until 3:00 PM EDT"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Exact final roll-call tally or the exact text of the FTC Commission's midnight narrowing compromise"],
                    "nested_tom": ["Roman realizes Sharon Novak's integrity in Beat 230 ('oversight cuts both ways') just paid off in broad daylight."],
                },
                "npc_sharon_novak": {
                    "knows": ["Her bipartisan Suite 820 LDA referral entered the House Clerk's docket cleanly", "Both West 23rd and K Street were held to the exact same statutory standard"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet professional satisfaction seeing former-DOJ evenhandedness work"],
                    "must_not_know": ["Roman's personal plans for Saturday May 15"],
                    "nested_tom": ["Novak knows Appropriations sponsors cannot defend unregistered K Street lobbying on live C-SPAN."],
                },
                "npc_miriam_cho": {
                    "knows": ["Roll call happens at 3:00 PM EDT within a five-vote margin"],
                    "falsely_believes": ["None"],
                    "hides": ["Tension waiting for both Capitol Hill and FTC's final manager's amendment"],
                    "must_not_know": ["That Harborline AI is already preparing its Friday press release"],
                    "nested_tom": ["Miriam knows Roman won't jinx a roll call before the clerk counts."],
                },
            },
            "cause_and_effect": "Sharon Novak transmits her bipartisan Suite 820 LDA referral at 10:15 AM EDT paired with Samira Patel's FEC trail -> Because Appropriations sponsors refuse to wear Gallagher's unregistered coalition on live C-SPAN -> Moderate members force a recorded motion to strike Section 614, pushing leadership into a tense two-hour whip recess.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Declares Congress has seen the light and Section 614 is doomed.",
                    "original_chosen_reaction": "Notes sharply that leadership immediately called a two-hour closed-door whip recess and the roll call still lands within five votes either way.",
                    "new_light_reframe": "Preserves real legislative suspense and avoids cartoon Hill melodrama.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('leadership just called a two-hour recess to whip votes behind closed doors', 'lands within five votes either way').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet fascination watching real institutional checks work without him pulling a single hidden string.",
                    "whole_life_pressure": "Checking $3,318; packing light duffel tonight for tomorrow's $412 economy flight east.",
                    "sensory_perceptions": {"sight": "Hannah's silhouette writing steadily on the back press bench of the webcast.", "hearing": "Gavel banging crisply over C-SPAN speakers.", "touch_and_kinesthetics": "Warm ceramic coffee mug in his right palm.", "smell": "Fresh dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 223 standing on Rayburn marble handing Sharon Novak his $388 and $342 economy stubs."],
                    "emotions": {"surface_emotion": "taut_attentive_stillness", "hidden_underlying_emotion": "deep_respect_for_novak_and_samira"},
                    "needs": ["Head to Ray's shop and await the 3:00 PM EDT roll call"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate calm keeping expectations razor-realistic.",
                    "whole_life_pressure": "Tracking both Capitol Hill markup and Diane Okafor's final rule text.",
                    "sensory_perceptions": {"sight": "Two legislative trackers open side by side on Chambers Street glass.", "hearing": "Committee clerk announcing the two-hour recess.", "touch_and_kinesthetics": "Silver pen resting beside yellow legal pad.", "smell": "Warm tea and paper.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 230 hearing Sharon Novak say oversight cuts both ways."],
                    "emotions": {"surface_emotion": "razor_alert_focus", "hidden_underlying_emotion": "cautious_hope"},
                    "needs": ["Monitor the 3:00 PM EDT roll call and brief Roman cleanly"],
                    "intentions": "Keep her Hill wire open through the recess.",
                    "internal_monologue": "Two hours behind closed doors. If four moderates hold their spines, Section 614 dies before three-twenty.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s249},
        "player_handoff": {
            "active_dilemma": "House Appropriations is in a tense two-hour closed-door whip recess ahead of the 3:00 PM EDT recorded roll call on striking Section 614.",
            "prompt": "Wait out the 3:00 PM EDT roll call at Ray Mendoza's Scottsdale roastery beside Ray and Marcus as Miriam Cho and Diane Okafor deliver both the Capitol Hill vote and the Commission's midnight narrowing compromise.",
        },
    }
    beats.append((p249, b249))

    # =========================================================================
    # BEAT 250: Nineteen to Fourteen
    # (Thu May 13, 2027, 12:20 PM MST / 3:20 PM EDT / 19:20 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p250 = (
        "Three hours and forty minutes later at Thursday, May 13, 2027 at 12:20 PM MST (3:20 PM EDT, 19:20 UTC), bright noon light pours through Ray Mendoza's Scottsdale roastery glass as the Rayburn Room 2359 webcast finishes calling the recorded roll: nineteen ayes, fourteen nays, striking Section Six-Fourteen out of the omnibus appropriations bill cleanly. "
        "Before Marcus even finishes letting out a breath beside Ray's espresso grinder, my phone rings with Miriam Cho patching FTC Deputy Staff Director Diane Okafor live straight off Constitution Avenue. "
        "Knowing Washington never hands out a victory without attaching an institutional receipt to the bottom line, I set my phone cleanly on cedar beside my ringless left hand and ask Diane straight for the exact final text going to tomorrow's joint U.S.-E.U. vote: "
        "\"Nineteen to fourteen on live C-SPAN, Director Okafor, Miriam: Section Six-Fourteen is dead in markup, the D.C. Circuit stay died Tuesday two to one, and Sharon Novak's Suite eight-twenty probe broke K Street's cover clean. "
        "Now do not hand Ray and Marcus a press release; give us the unvarnished final rule text your Commission majority just circulated for tomorrow's two p.m. Eastern joint vote with Brussels. "
        "Tell me straight what your swing third commissioner demanded to survive Judge Kenneth Sato's Major Questions warning, and tell me exact words on what slipped outside your bright line.\""
    )
    s250 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NOON",
        "",
        "C-SPAN flashes 'AMENDMENT TO STRIKE SEC. 614: ADOPTED 19-14.' RAY MENDOZA and MARCUS lean beside Roman's speakerphone linking DIANE OKAFOR (V.O.) and MIRIAM CHO (V.O.).",
        "",
        "ROMAN",
        "Nineteen to fourteen on live C-SPAN, Director Okafor, Miriam: Section Six-Fourteen is dead in markup, the D.C. Circuit stay died Tuesday two to one, and Sharon Novak's Suite eight-twenty probe broke K Street's cover clean. Now do not hand Ray and Marcus a press release; give us the unvarnished final rule text your Commission majority just circulated for tomorrow's two p.m. Eastern joint vote with Brussels. Tell me straight what your swing third commissioner demanded to survive Judge Kenneth Sato's Major Questions warning, and tell me exact words on what slipped outside your bright line.",
        "",
        "DIANE OKAFOR (V.O.)",
        "First, put one clean fact in the ledger: both ICPA's D.C. Circuit stay AND House Appropriations Section Six-Fourteen are officially dead, which means nothing blocks tomorrow's joint Washington-Brussels vote! "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_dc_circuit_denied_stay_2_to_1_and_house_appropriations_struck_section_614_19_to_14"}, "Both the May 11 D.C. Circuit stay (denied 2-1) and May 13 House Appropriations Section 614 rider (struck 19-14 via Novak's Suite 820 referral and Samira's PAC trail) are defeated, retiring the trigger cleanly", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "DIANE OKAFOR (V.O.)",
        "Now hear the real compromise baked into our final manager's amendment circulated ten minutes ago so we hold a three-to-two Commission majority AND survive Judge Sato's circuit review. Tomorrow's binding rule codifies your exact three-part bright line: mandatory disclosure of cross-platform churn brokerage, a strict bar on billing-cycle scarcity throttling, and unconditional exit freedom without biometric penalty scoring. However, statutory coverage applies strictly to paid commercial subscription platforms over twenty-five million dollars in annual revenue and paid biometric-penalty membership clubs, with a one-hundred-eighty-day compliance grace period.",
        "",
        "MIRIAM CHO (V.O.)",
        "Say the last line out loud for Ray and Marcus too, Diane: to satisfy Judge Sato's Major Questions boundary, free or ad-supported 'adaptive AI wellness companions' are explicitly carved out of tomorrow's Section Eighteen rule pending a separate technical docket! That means paid apps like Alder and paid clubs like Meridian are collared for good, while Silicon Valley's free-tier AI companions walk out of tomorrow's room untouched under U.S. law!",
        "",
        "MARCUS",
        "Wait a second, after four months of subpoenas, Priya losing her job, and Maya eating fifteen grand, Washington STILL left a free-tier AI loophole wide open?!",
        "",
        "RAY MENDOZA",
        "Welcome to real law, Marcus. They collared twenty-five-million-dollar subscription traps and biometric exit cages across fifty states and Europe, and left the next crooked alley for autumn. Nothing in real life cleans the whole street in one afternoon.",
        "",
        "DIANE OKAFOR (V.O.)",
        "Mr. Mendoza understands federal rulemaking better than half of K Street. Brussels Rapporteur Hendrik Vermeulen confirmed Europe's Digital Services Act Article Twenty-Five still covers systemic-risk free platforms across the EU regardless. Two p.m. Eastern tomorrow, Mr. Halek; catch your plane cleanly afterward.",
    ])
    b250 = {
        "turn_metadata": {
            "beat_id": 250,
            "scene_title": "Nineteen to Fourteen",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-05-13T19:20:00Z",
            "in_world_day_label": "Thursday, May 13, 2027 - 12:20 PM MST / 3:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h40m from Beat 249 (2027-05-13T15:40Z -> 19:20Z = Thu May 13, 12:20 PM MST / 3:20 PM EDT).",
            "why_cut_here": "Cuts right after Section 614 dies 19-14 (retiring `trg_s4_may_nprm_injunction_and_hill_rider`) AND Diane Okafor reveals the hard, unvarnished institutional compromise narrowing tomorrow's FTC rule to paid subscriptions >$25M + 180-day grace while carving out free/ad-supported AI companions.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unvarnished truth on what tomorrow's rule actually covers; Diane Okafor wants him to understand why a surviving narrowed rule beats a vacated sweeping one.",
                    "what_if_they_fail": "Refusing the compromise would lose the 3rd commissioner vote or trigger D.C. Circuit vacatur under Judge Sato.",
                    "why_now": "Twenty minutes after the 19-14 markup vote; FTC majority just circulated tomorrow's final text.",
                },
                "value_charge_flip": "hill_rider: defeated_19_to_14 -> real_imperfect_statutory_compromise",
                "active_opposition_and_clock": "Judge Sato's post-enactment threat + 180-day compliance window + free/ad-supported AI companion carve-out + Friday 2:00 PM EDT joint vote.",
                "someone_behaves_badly": "Marcus flares sharply at hearing a free-tier AI loophole survived after everything Priya and Maya sacrificed, until Ray Mendoza grounds the room with plain working-class realism.",
            },
            "core_problem": "IS: Winning on Capitol Hill (19-14) and the D.C. Circuit (2-1) still yields an imperfect federal rule with a $25M paid threshold, 180-day grace, and free-AI carve-out. SHOULD: Honor a genuine landmark victory without pretending Washington ever solves the world in one stroke.",
            "pressure_and_dilemma": "Accept a real, durable statutory barrier against paid churn traps and biometric exit cages while watching the exact seam where Silicon Valley will pivot next.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero private contact until tomorrow's 2:00 PM EDT vote finishes and Roman boards his 1:15 PM MST / 4:15 PM EDT flight east."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Final manager's amendment locked for tomorrow's 2:00 PM EDT joint FTC-EU vote (3-2 majority expected)."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "expired_explicitly", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Explicitly retired as May 11 D.C. Circuit stay (denied 2-1) and May 13 Section 614 rider (struck 19-14) are both defeated."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Section 614 died 19-14 in Appropriations markup", "Tomorrow's final FTC rule codifies all 3 bright-line rules for paid platforms >$25M and paid biometric clubs with 180-day grace", "Free/ad-supported adaptive AI companions are carved out under U.S. law while EU DSA Article 25 still reaches systemic-risk platforms"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["That Harborline AI is already queued to drop its launch announcement 12 minutes after tomorrow's vote"],
                    "nested_tom": ["Roman respects Ray Mendoza's instinct that real progress is built in inches, never clean sweeps."],
                },
                "npc_diane_okafor": {
                    "knows": ["Section 614 is dead", "Three commissioners are locked on the narrowed paid-platform text", "Brussels Rapporteur Hendrik Vermeulen aligns on Article 25"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride that a year of bruising work will actually become federal law tomorrow"],
                    "must_not_know": ["About Harborline AI's exact launch timing"],
                    "nested_tom": ["Diane appreciates Ray's plain realism validating her hard statutory trade-off."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Paid churn traps and biometric exit cages are finally getting federal law tomorrow", "The next loophole is already waiting in autumn"],
                    "falsely_believes": ["None"],
                    "hides": ["His own October commercial lease renewal decision waiting for quiet coffee Monday"],
                    "must_not_know": ["What Claire Bennett is offering Hannah for autumn"],
                    "nested_tom": ["Ray knows Marcus needed a blunt reality check rather than polite sympathy."],
                },
            },
            "cause_and_effect": "Novak's Suite 820 LDA referral and Samira's FEC trail defeat Section 614 19-14 -> Because Judge Sato's May 11 caveat still governs appellate survival -> `trg_s4_may_nprm_injunction_and_hill_rider` retires cleanly while FTC locks a real, imperfect 3-2 compromise text ahead of Friday's joint vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Cheering wildly and pouring champagne over the coffee counter.",
                    "original_chosen_reaction": "Calms Marcus's anger at the free-tier loophole with weathered realism ('Nothing in real life cleans the whole street in one afternoon').",
                    "new_light_reframe": "Elevates the Season 4 climax into pure prestige drama, earned, imperfect, and deeply human.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('collared twenty-five-million-dollar subscription traps', 'Nothing in real life cleans the whole street in one afternoon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, unsentimental awe at how far twelve plain folding chairs carried an idea without ever turning into a lobby.",
                    "whole_life_pressure": "Checking $3,318; packing light duffel tonight for Friday afternoon's $412 flight east.",
                    "sensory_perceptions": {"sight": "Green 19-14 tally glowing on the laptop screen beside mugs of dark roast.", "hearing": "Ray's gravelly calm settling Marcus down.", "touch_and_kinesthetics": "Warm cedar slab under his forearms.", "smell": "Fresh roasted Guatemalan beans.", "taste": "Warm drip coffee."},
                    "triggered_memories": ["Beat 134 reading Trevor O'Malley's Clause Nine-B buyout sheet on Bedford Avenue."],
                    "emotions": {"surface_emotion": "grounded_clear_eyed_steadiness", "hidden_underlying_emotion": "quiet_pride_in_every_ordinary_ally"},
                    "needs": ["Watch Friday's 2:00 PM EDT vote cleanly from Sky Harbor Terminal 4 and board his flight to Hannah"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective anger flaring at corporate loopholes before yielding to Ray's perspective.",
                    "whole_life_pressure": "Covering Saturday's 12-chair circle solo while Roman visits Brooklyn.",
                    "sensory_perceptions": {"sight": "Twelve stacked steel chairs catching bright Scottsdale noon sun.", "hearing": "Diane Okafor thanking Ray over speakerphone.", "touch_and_kinesthetics": "Knuckles resting flat beside his spiral ledger.", "smell": "Espresso steam.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 181 watching Williamsburg reject Meridian 7-0 on this exact counter."],
                    "emotions": {"surface_emotion": "frustrated_then_grounded_realism", "hidden_underlying_emotion": "genuine_pride_in_what_survived"},
                    "needs": ["Keep Saturday's workshop sharp while Roman flies east"],
                    "intentions": "Confirm Saturday's 12-chair check-in list and wish Roman a good trip.",
                    "internal_monologue": "Ray is right. Collaring paid clubs and twenty-five-million-dollar apps across two continents is no small afternoon.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet seasoned perspective of a 62-year-old small business owner.",
                    "whole_life_pressure": "Afternoon bakery deliveries + deciding how to tell Roman about his October lease next week.",
                    "sensory_perceptions": {"sight": "Clean sunlit concrete floor free of cameras or padlocks.", "hearing": "Miriam and Diane signing off cleanly.", "touch_and_kinesthetics": "Worn canvas apron strings tied snug.", "smell": "Guatemalan roast.", "taste": "Dark espresso."},
                    "triggered_memories": ["Beat 119 watching Judge Okafor deny Sonoran Palm's lockout."],
                    "emotions": {"surface_emotion": "weathered_unsentimental_wisdom", "hidden_underlying_emotion": "quiet_gratitude_for_roman_and_marcus"},
                    "needs": ["Roast the afternoon batch and hold Scottsdale steady while Roman sees Hannah"],
                    "intentions": "Send Roman home to pack for his Friday flight.",
                    "internal_monologue": "Paid exit traps dead across fifty states and Europe. Not a bad year for twelve steel chairs.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s250},
        "player_handoff": {
            "active_dilemma": "Section 614 died 19-14 (`trg_s4_may_nprm_injunction_and_hill_rider` retired); tomorrow Friday May 14 brings the 2:00 PM EDT joint FTC-EU final rulemaking vote right before your economy flight east to Hannah.",
            "prompt": "Watch the Friday May 14 joint FTC-EU final vote from Sky Harbor Terminal 4 Gate B12 with Miriam Cho, Priya, Dennis, and Maya patched in before boarding your $412 flight to New York.",
        },
    }
    beats.append((p250, b250))

    # =========================================================================
    # BEAT 251: Three to Two Across the Atlantic
    # (Fri May 14, 2027, 11:10 AM MST / 2:10 PM EDT / 8:10 PM CEST / 18:10 UTC - Sky Harbor Terminal 4 Gate)
    # =========================================================================
    p251 = (
        "Twenty-two hours and fifty minutes later at Friday, May 14, 2027 at 11:10 AM MST (2:10 PM EDT in Washington, 8:10 PM CEST in Brussels, 18:10 UTC), midday glare crosses the tall windows of Phoenix Sky Harbor Terminal Four Gate B12 forty minutes before my four-hundred-twelve-dollar economy flight to LaGuardia boards. "
        "Balanced on my knee beside my worn canvas duffel, my tablet finishes streaming the historic joint Washington-Brussels roll call: the Federal Trade Commission adopts the narrowed Behavioral-Design Consumer Protection Rule on a razor three-to-two vote right as European Commission Digital Services Act Rapporteur Hendrik Vermeulen formally signs synchronized Article Twenty-Five enforcement guidance in Brussels. "
        "Two dissenting FTC commissioners immediately read a blunt warning onto the tape that free-tier AI platforms will race through the carved-out gap inside ninety days, and Grant Halstead's crisp wire statement vows 'targeted compliance adjustments alongside next-generation free-tier innovation.' "
        "Tapping my earbuds onto our closing audio bridge with Miriam Cho at Chambers Street and Priya Subramanian, Dennis, and Maya in Sunnyvale before boarding begins, I keep my tone dry and clear-eyed: "
        "\"Three to two in Washington and synchronized Article Twenty-Five guidance in Brussels, everyone: cross-platform churn brokerage disclosure, billing-cycle throttling bans, and unconditional exit freedom without biometric penalties are law on paid platforms and paid clubs across two continents. "
        "No victory speeches, because we all heard both dissenting commissioners warn about the one-hundred-eighty-day clock and the free-tier AI carve-out. "
        "Priya, tell me how it feels walking into Seattle on June first with Judge Takahashi's order cemented into federal law, Miriam, confirm every single docket touching my name is officially closed, and Dennis, stop typing furiously in the background and tell me what press release just hit your Sunnyvale feed twelve minutes after the gavel.\""
    )
    s251 = "\n".join([
        "INT. SKY HARBOR AIRPORT, TERMINAL 4 GATE B12 - LATE MORNING",
        "",
        "Runway sun flashes across boarding windows beside Roman's canvas duffel. On his tablet, DIANE OKAFOR and HENDRIK VERMEULEN close the 3-2 joint vote. Earbuds link MIRIAM CHO (V.O.), PRIYA SUBRAMANIAN (V.O.), MAYA (V.O.), and DENNIS (V.O.).",
        "",
        "ROMAN",
        "Three to two in Washington and synchronized Article Twenty-Five guidance in Brussels, everyone: cross-platform churn brokerage disclosure, billing-cycle throttling bans, and unconditional exit freedom without biometric penalties are law on paid platforms and paid clubs across two continents. No victory speeches, because we all heard both dissenting commissioners warn about the one-hundred-eighty-day clock and the free-tier AI carve-out. Priya, tell me how it feels walking into Seattle on June first with Judge Takahashi's order cemented into federal law, Miriam, confirm every single docket touching my name is officially closed, and Dennis, stop typing furiously in the background and tell me what press release just hit your Sunnyvale feed twelve minutes after the gavel.",
        "",
        "MIRIAM CHO (V.O.)",
        "Every federal, state, and rulemaking docket carrying your name is officially closed as of two-oh-eight Eastern, Roman! Three to two is real, messy, imperfect law, and you walked out of four seasons without taking a bribe, without letting a camera into Ray's roastery, and without breaking one promise to a witness. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_may_14_joint_ftc_3_to_2_and_eu_dsa_article_25_final_rule_adopted_with_paid_scope_compromise"}, "Joint FTC (3-2) and EU DSA Article 25 behavioral-design final rule passes cleanly with realistic $25M paid-platform scope and 180-day grace, retiring the Season 4 rulemaking trigger", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "PRIYA SUBRAMANIAN (V.O.)",
        "Feels like breathing clean rain already, Roman. Four minutes and forty seconds on Broadway, a forty-percent pay cut, Maya keeping my rent paid through spring, and Schedule D plus firmware two-point-four-point-one just became transatlantic law. I am packing my last box for Seattle tonight without looking back once.",
        "",
        "MAYA (V.O.)",
        "Still eating my permanent fifteen-thousand-dollar January scar on my tax sheet, still worth every penny today! Now listen to Dennis for ten seconds before they call Group Three boarding, Roman, because Grant Halstead didn't even wait fifteen minutes.",
        "",
        "DENNIS (V.O.)",
        "Twelve minutes after the three-to-two gavel dropped, a brand-new Zurich and San Francisco venture called Harborline AI dropped a glossy launch wire announcing a 'one hundred percent free, sponsor-supported adaptive voice and text wellness companion' targeting divorced and lonely men, listing Grant Halstead's policy shop on its regulatory advisory board! They literally jumped straight into Judge Sato's free-tier loophole before the ink dried! "
        + sc("M", "person_or_agent", "pc_roman", 25, {"emotional": "grounded_clear_eyed_steadiness -> lucid_unsentimental_closure", "knowledge_gained": "ftc_rule_passed_3_to_2_and_harborline_ai_launched_free_tier_companion_12_minutes_later"}, "Roman learns the 3-2 FTC-EU rule passed cleanly while Harborline AI immediately launched into the free-tier loophole"),
        "",
        "DENNIS (V.O.)",
        "Do NOT touch a single server log on that plane, Roman! Enjoy Saturday with Hannah in Brooklyn first; Maya and I will inspect Harborline's public privacy manifest over the weekend and call you Sunday afternoon. Go board your flight!",
    ])
    b251 = {
        "turn_metadata": {
            "beat_id": 251,
            "scene_title": "Three to Two Across the Atlantic",
            "location_id": "sky_harbor_terminal_4_gate",
            "in_world_timestamp": "2027-05-14T18:10:00Z",
            "in_world_day_label": "Friday, May 14, 2027 - 11:10 AM MST / 2:10 PM EDT / 8:10 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 50 minutes",
            "calendar_check": "Advances monotonically +22h50m from Beat 250 (2027-05-13T19:20Z -> 2027-05-14T18:10Z = Fri May 14, 11:10 AM MST / 2:10 PM EDT / 8:10 PM CEST).",
            "why_cut_here": "Cuts right after the historic 3-2 FTC + EU DSA Article 25 vote retires the final Season 4 trigger (`trg_s4_federal_behavioral_rulemaking`) AND Dennis catches Harborline AI jumping into the free-tier loophole 12 minutes after the gavel.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clean closure on all four Season 4 dockets before flying east to Hannah; Sunnyvale wants to honor the win while flagging K Street's instant pivot without ruining Saturday.",
                    "what_if_they_fail": "Letting Harborline AI hijack Saturday May 15 would betray the exact peacetime boundary Roman promised Hannah.",
                    "why_now": "Ten minutes after the May 14 2:00 PM EDT vote; forty minutes before Roman's $412 economy flight boards.",
                },
                "value_charge_flip": "season_4_docket: active_conflict -> won_3_to_2_and_closed_with_new_loophole_glimpsed",
                "active_opposition_and_clock": "Harborline AI's instant free-tier launch 12 minutes post-vote + Roman's boarding call + Saturday May 15 ordinary-Tuesday table awaiting in Brooklyn.",
                "someone_behaves_badly": "Grant Halstead's policy shop doesn't even wait fifteen minutes after losing 3-2 before appearing on Harborline AI's free-tier regulatory advisory launch wire.",
            },
            "core_problem": "IS: All four Season 4 triggers are now honestly resolved and retired with a landmark 3-2 transatlantic rule, yet the market immediately mutates into free-tier adaptive AI. SHOULD: Close the folder cleanly for forty-eight hours and show up fully present in Brooklyn.",
            "pressure_and_dilemma": "Resist chasing the shiny new Silicon Valley loophole at an airport gate so he can finally meet Hannah on Saturday May 15 with zero crisis armor.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "All overlapping federal dockets close at 2:08 PM EDT; Roman boards his self-funded flight east for Saturday May 15's peacetime reckoning."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Explicitly retired as FTC adopts the narrowed paid-platform behavioral-design rule 3-2 synchronized with EU DSA Article 25."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Joint FTC (3-2) and EU DSA Article 25 final rule passed and every docket touching Roman closed at 2:08 PM EDT", "Priya is moving cleanly to Seattle June 1", "Harborline AI launched a free, sponsor-supported adaptive companion 12 minutes after the vote advised by Halstead's shop"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Yet that Harborline AI scraped his own Creative Commons 12-chair syllabus text", "What Claire Bennett will offer Hannah for autumn"],
                    "nested_tom": ["Roman appreciates Dennis ordering him not to open a single server log until Sunday afternoon."],
                },
                "npc_dennis": {
                    "knows": ["Harborline AI launched 12 minutes after the 3-2 vote targeting lonely/divorced men for free"],
                    "falsely_believes": ["It's just another standard ad-supported chatbot until he inspects its manifest this weekend"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Yet that Harborline's prompt weights scraped Roman's Creative Commons PDF"],
                    "nested_tom": ["Dennis knows Roman deserves Saturday untouched with Hannah."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Schedule D and v2.4.1 are now transatlantic law", "Her June 1 Seattle move is completely free of legal clouds"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet emotion finally closing the Alder chapter"],
                    "must_not_know": ["What Harborline AI is built on"],
                    "nested_tom": ["Priya knows Roman will keep his phone away from work tomorrow."],
                },
            },
            "cause_and_effect": "FTC passes the narrowed behavioral-design rule 3-2 synchronized with EU DSA Article 25 -> Because every Season 4 trigger (`trg_s4_federal_behavioral_rulemaking`) is now genuinely resolved and retired -> Roman boards his $412 flight east with zero active dockets, while Harborline AI's instant free-tier launch plants the first tremor of Season 5.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Demands Roman cancel his flight to fight the new AI startup immediately.",
                    "original_chosen_reaction": "Reports Harborline AI crisply, then firmly tells Roman not to touch a single server log on the plane and go enjoy Saturday with Hannah first.",
                    "new_light_reframe": "Shows Dennis's four-season maturation into a protective, balanced peer.",
                    "voice_fingerprint_check": "Pure Dennis ('Do NOT touch a single server log on that plane, Roman! Enjoy Saturday with Hannah in Brooklyn first').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "First complete exhale in seven months; zero legal clocks ticking against his chest.",
                    "whole_life_pressure": "Checking $3,318; Group Three boarding in twenty minutes for LaGuardia.",
                    "sensory_perceptions": {"sight": "Desert sunlight glaring across jet wings through Terminal 4 glass.", "hearing": "Priya's quiet warm voice in his earbuds above gate boarding chimes.", "touch_and_kinesthetics": "Worn canvas strap resting across his knee.", "smell": "Airport coffee and jet fuel.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 57 standing outside Terminal 4 curb when Hannah took West 23rd Street."],
                    "emotions": {"surface_emotion": "lucid_unsentimental_closure", "hidden_underlying_emotion": "quiet_anticipation_for_ordinary_saturday"},
                    "needs": ["Board his flight cleanly and meet Hannah on Saturday May 15 with zero armor"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Deep veteran satisfaction closing four straight seasons of impossible litigation cleanly.",
                    "whole_life_pressure": "Filing final administrative closing memos before taking a rare weekend off.",
                    "sensory_perceptions": {"sight": "Closed manila binders stacked neatly along her Chambers Street credenza.", "hearing": "Priya and Maya cheering quietly from Sunnyvale.", "touch_and_kinesthetics": "Heavy silver pen clicked shut.", "smell": "Warm tea.", "taste": "Oolong tea."},
                    "triggered_memories": ["Beat 73 scolding Roman about Delaware Chancery on his very first visit to Chambers Street."],
                    "emotions": {"surface_emotion": "dry_satisfied_closure", "hidden_underlying_emotion": "genuine_fondness_for_an_unbought_client"},
                    "needs": ["Close the FTC binder cleanly and take Saturday off"],
                    "intentions": "Sign off cleanly and let Roman catch his flight.",
                    "internal_monologue": "Four seasons, zero bribes, zero retractions, and three-to-two in Washington. Not bad for a twelve-chair coffee shop.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s251},
        "player_handoff": {
            "active_dilemma": "All four Season 4 triggers are cleanly retired with the 3-2 FTC-EU final vote in the books; Saturday May 15 arrives in Hannah's Crown Heights kitchen with zero active dockets and zero excuses left to dodge the ordinary-Tuesday bicoastal question.",
            "prompt": "Sit across Hannah's scarred butcher-block table in Crown Heights on Saturday, May 15 for your honest ordinary-Tuesday bicoastal peacetime reckoning.",
        },
    }
    beats.append((p251, b251))

    # =========================================================================
    # BEAT 252: Ordinary Tuesday on Franklin Avenue
    # (Sat May 15, 2027, 12:30 PM EDT / 9:30 AM MST / 16:30 UTC - Crown Heights Kitchen, Brooklyn)
    # =========================================================================
    p252 = (
        "Twenty-two hours and twenty minutes later at Saturday, May 15, 2027 at 12:30 PM EDT (9:30 AM MST, 16:30 UTC), bright May sun pours through the open fire-escape window of Hannah's Crown Heights apartment onto her scarred butcher-block table, where two ceramic mugs of black coffee from the battered aluminum moka pot steam beside an open paper calendar and zero legal binders. "
        "Every federal docket closed yesterday, Claire Bennett already cleared Hannah's final Washington-Brussels wrap onto Pacific Monthly's front page, and for the first time since October neither of us is standing behind an editorial wall or racing an airport clock. "
        "Yet Hannah looks worn down to the bone in an old grey crewneck from carrying thirty percent less budget solo across two continents, and the second I start floating an easy 'let's play June and July by ear while things settle,' I see her jaw set with sharp, familiar skepticism. "
        "Catching myself mid-dodge before she even has to call it out, I lay my ringless left hand flat beside the open calendar and put real adult math on the wood instead of smooth patience: "
        "\"Stop me before I finish saying 'play summer by ear,' Hannah, because both of us know that sounds suspiciously like a watch-glance exit wearing nicer shoes. "
        "You carried Washington and Brussels solo on forty-two-dollar trains until your shoulders are locked solid, every docket is closed, and you told me on April twenty-sixth not to dodge this wooden table on May fifteenth. "
        "So here is my concrete ordinary-Tuesday offer with zero hedging: Marcus can co-lead Scottsdale one full week every month so I commit to ten straight days here in Brooklyn every six weeks, paired with your quarterly West Coast weeks in Phoenix, a real drawer in your dresser, a real shelf in my closet, and zero pretending either of us should shrink our craft. "
        "Now put whatever Claire just floated for autumn straight on this butcher block too, because I can tell you've been sitting on it since morning.\""
    )
    s252 = "\n".join([
        "INT. CROWN HEIGHTS KITCHEN, BROOKLYN - AFTERNOON",
        "",
        "Spring breeze lifts thin curtains over butcher block, two steaming coffee mugs, and an open paper calendar. HANNAH sits across from Roman in a worn grey crewneck.",
        "",
        "ROMAN",
        "Stop me before I finish saying 'play summer by ear,' Hannah, because both of us know that sounds suspiciously like a watch-glance exit wearing nicer shoes. You carried Washington and Brussels solo on forty-two-dollar trains until your shoulders are locked solid, every docket is closed, and you told me on April twenty-sixth not to dodge this wooden table on May fifteenth. So here is my concrete ordinary-Tuesday offer with zero hedging: Marcus can co-lead Scottsdale one full week every month so I commit to ten straight days here in Brooklyn every six weeks, paired with your quarterly West Coast weeks in Phoenix, a real drawer in your dresser, a real shelf in my closet, and zero pretending either of us should shrink our craft. Now put whatever Claire just floated for autumn straight on this butcher block too, because I can tell you've been sitting on it since morning.",
        "",
        "Hannah sets her mug down sharply, smiling dryly.",
        "",
        "HANNAH",
        "Good catch, Halek, because if you had finished that 'play summer by ear' sentence after six months of me sleeping over Belgian tram tracks, I would have poured cold moka pot straight into your lap! You don't get to survive federal courtrooms and then turn vague over an ordinary Tuesday calendar!",
        "",
        "She taps June twelfth, July twenty-fourth, and September fourth with her pen.",
        "",
        "HANNAH",
        "Ten straight days every six weeks in Brooklyn, my quarterly weeks west in Phoenix, my spare key permanently on your ring instead of that brass hook, and a real drawer right beside my sweaters. Not hotel stays logged on Arthur's spreadsheet, actual groceries and laundry and boring Tuesday nights where nobody is subpoenaing anyone. Yes, Roman. That is an actual adult answer.",
        "",
        "She lays a folded West Twenty-Third Street memo face-up beside her saucer.",
        "",
        "HANNAH",
        "Now here is my hard half so zero shadows sit on this table: our thirty-percent Q-two travel cut expires June thirtieth, and Claire just formally offered me an autumn transatlantic investigative fellowship rotating between Manhattan and Brussels to cover Europe's first live Digital Services Act AI enforcement tests starting in September! I haven't said yes yet, Roman, and I am NOT turning down Brussels if the beat is real, which means autumn puts an ocean between us again for six weeks at a stretch. Tell me straight right now if ten days every six weeks still holds when Brussels enters the calendar. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "active", "intensity_level": "evolved_into_peacetime_quarterly_cadence_ten_days_every_six_weeks_with_editorial_wall_dormant_until_autumn_brussels_test"}, "Roman and Hannah evolve their Bi-Coastal Daylight Pact into a concrete peacetime quarterly cadence while confronting Claire's autumn NY-Brussels fellowship honestly", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "She slides her spare brass key against his ringless hand. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "razor_frayed_defiance -> grounded_unguarded_certainty", "social_relational": "gives_roman_permanent_crown_heights_key_and_locks_peacetime_quarterly_cadence"}, "Hannah hands Roman a permanent Crown Heights key and locks their concrete peacetime schedule alongside full honesty about autumn Brussels"),
        "",
        "HANNAH",
        "Take the key first, think about autumn wide awake, and close that calendar before we waste our first clean Saturday in seven months talking about September. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "crown_heights_brooklyn_kitchen", "emotional": "lucid_unsentimental_closure -> grounded_unguarded_warmth"}, "Roman arrives in Hannah's Crown Heights kitchen for their Saturday May 15 peacetime reckoning and receives her permanent spare key"),
    ])
    b252 = {
        "turn_metadata": {
            "beat_id": 252,
            "scene_title": "Ordinary Tuesday on Franklin Avenue",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-05-15T16:30:00Z",
            "in_world_day_label": "Saturday, May 15, 2027 - 12:30 PM EDT / 9:30 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 20 minutes",
            "calendar_check": "Advances monotonically +22h20m from Beat 251 (2027-05-14T18:10Z -> 2027-05-15T16:30Z = Sat May 15, 12:30 PM EDT / 9:30 AM MST).",
            "why_cut_here": "Cuts on Hannah sliding her permanent Crown Heights brass key onto Roman's ringless hand after locking concrete peacetime cadence AND putting Claire's autumn NY-Brussels fellowship honestly on the table.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants concrete ordinary-Tuesday permanence rather than polite vagueness; Roman wants full honesty on both their summer calendar and what Claire just floated for autumn.",
                    "what_if_they_fail": "Vagueness turns their relationship into a polite post-crisis slow fade.",
                    "why_now": "Saturday May 15, the exact peacetime reckoning date Hannah locked in Beat 239 once May 14 closed every docket.",
                },
                "value_charge_flip": "bicoastal_pact: crisis_driven_hotels -> permanent_key_and_concrete_peacetime_cadence",
                "active_opposition_and_clock": "Real geographic distance + Claire's autumn NY-Brussels DSA fellowship putting an ocean back on the calendar in September.",
                "someone_behaves_badly": "Hannah calls out Roman's near-dodge ('play summer by ear') with blunt fire ('I would have poured cold moka pot straight into your lap!'), refusing polite romantic fuzziness.",
            },
            "core_problem": "IS: Without an active courtroom crisis forcing them into the same city, two fiercely independent adults must invent real ordinary-Tuesday permanence without shrinking either craft. SHOULD: Put exact dates, keys, drawers, and autumn truths on the wood in broad daylight.",
            "pressure_and_dilemma": "Commit to real structural permanence (10 days every 6 weeks + spare key + shared drawers) while accepting upfront that Claire's autumn Brussels fellowship will test them across an ocean again.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Evolves cleanly from crisis-hotel compliance into concrete peacetime adult boundaries (10 days every 6 weeks, permanent key, dormant editorial wall until/unless autumn Brussels collides again)."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah handed him a permanent Crown Heights key and locked June 12, July 24, Sept 4", "Claire's 30% Q2 cut ends June 30 and Claire formally offered Hannah an autumn NY-Brussels DSA AI fellowship"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeping Harborline AI off the Saturday kitchen table per Dennis's good advice until Sunday"],
                    "must_not_know": ["Yet that Harborline AI scraped his own Creative Commons PDF", "Ray's exact October lease decision"],
                    "nested_tom": ["Roman realizes Hannah laying the Brussels memo beside her spare key is total adult trust."],
                },
                "npc_hannah": {
                    "knows": ["Roman caught himself dodging and committed to 10 straight days every 6 weeks plus shared drawers", "Every active docket is closed and Arthur's wall is dormant for the weekend"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep exhausted relief finally sitting across from him with zero subpoenas"],
                    "must_not_know": ["About Harborline AI's Friday press release or Ray's October lease"],
                    "nested_tom": ["Hannah knows Roman won't flinch at autumn Brussels even if it costs real miles."],
                },
            },
            "cause_and_effect": "May 14 closes every active docket and Roman flies east on his own $412 ticket -> Because Roman catches himself dodging vague summer talk and puts 10-day alternating cycles on paper while Hannah puts Claire's autumn Brussels fellowship beside her spare key -> `trg_s2_bicoastal_firewall_pact` evolves honestly into durable peacetime permanence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Quits Manhattan to move to Phoenix or melts into a soft montage speech.",
                    "original_chosen_reaction": "Threatens to pour cold moka pot in his lap if he stays vague, locks concrete dates and hands him a permanent key, then lays Claire's autumn NY-Brussels fellowship straight on the table.",
                    "new_light_reframe": "Honors the core invariant ('neither adult asks the other to shrink their craft') while deepening real emotional intimacy.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('poured cold moka pot straight into your lap', 'actual groceries and laundry and boring Tuesday nights').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Warm shock of recognition feeling the cool brass key touch his ringless left hand, zero Vegas theater, pure permanence.",
                    "whole_life_pressure": "Checking $3,318 before weekend NYC groceries; Harborline AI waiting cleanly until Sunday.",
                    "sensory_perceptions": {"sight": "Warm afternoon sunlight striping the brass apartment key beside his coffee mug.", "hearing": "Brooklyn sparrows and distant avenue traffic through the open window.", "touch_and_kinesthetics": "Cool brass edge against his ringless left fingers.", "smell": "Dark moka-pot coffee and May breeze.", "taste": "Rich black coffee."},
                    "triggered_memories": ["Beat 28 Hannah writing her Noe Valley address on the back of Marcus's card."],
                    "emotions": {"surface_emotion": "grounded_unguarded_warmth", "hidden_underlying_emotion": "deep_quiet_gratitude_for_her_honesty"},
                    "needs": ["Pocket the key cleanly, spend an unhurried Saturday evening with zero clocks, and face autumn honestly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Six months of protective guard finally loosening in her own sunlit kitchen.",
                    "whole_life_pressure": "Recovering from 30% Q2 travel sprint; deciding on Claire's autumn NY-Brussels fellowship by July.",
                    "sensory_perceptions": {"sight": "Black ink circles on June 12, July 24, and September 4.", "hearing": "Radiator wholly silent in May warmth.", "touch_and_kinesthetics": "Warm ceramic mug resting between both palms.", "smell": "Fresh coffee and warm wood.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 62 sitting on taped Noe Valley moving boxes drawing their original Daylight Pact."],
                    "emotions": {"surface_emotion": "grounded_unguarded_certainty", "hidden_underlying_emotion": "deep_unperformed_love_for_this_unbought_man"},
                    "needs": ["Close the calendar, cook an ordinary dinner, and stay close to Roman tonight with zero alarms"],
                    "intentions": "Walk down to Franklin Avenue with him for groceries and leave every notebook shut.",
                    "internal_monologue": "Ten days every six weeks, a real drawer, and he didn't even blink at Brussels. That is the man I waited for.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s252},
        "player_handoff": {
            "active_dilemma": "Hannah handed you her permanent Crown Heights key and locked concrete peacetime dates alongside honest candor about Claire's autumn Brussels fellowship; Saturday evening settles quiet over Franklin Avenue with zero dockets and zero morning alarms.",
            "prompt": "Spend Saturday evening, May 15 in Hannah's quiet Crown Heights bedroom with zero clocks, zero curfews, and nothing left to defend.",
        },
    }
    beats.append((p252, b252))

    return beats


def _build_beats_253_256() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 253: Nothing Left to Defend
    # (Sat May 15, 2027, 7:45 PM EDT / 4:45 PM MST / 23:45 UTC - Crown Heights Bedroom, Brooklyn)
    # =========================================================================
    p253 = (
        "Seven hours and fifteen minutes later at Saturday, May 15, 2027 at 7:45 PM EDT (4:45 PM MST, 23:45 UTC), warm May twilight drifts across Brooklyn brownstone brick through the open bedroom window after we cooked plain pasta on Franklin Avenue, washed two bowls side by side, and left both phones silenced on the kitchen counter with zero legal embargo and zero six a.m. alarm waiting for morning. "
        "For the first time since October in Las Vegas, neither of us owes a courtroom, an ombudsman, a documentary lens, or a morning boarding gate a single minute of the next twelve hours. "
        "In the soft gold pool of Hannah's paper bedside lamp, I step close behind her beside the low cotton quilt, ease her soft grey crewneck gently over her shoulders onto the wooden chair, and let both warm palms settle along her waist as my lips brush slowly along the warm line of her neck and collarbone, speaking low against her skin: "
        "\"No airport alarm, no Arthur Glick curfew, no radiator fighting January sleet, and your spare key is finally sitting right beside my own on the dresser, Hannah. "
        "Seven months of glass walls and stolen ten-hour hotel rooms, and tonight we don't have to rush past a single second before morning. "
        "Turn around and let me hold you slow right here in your own room, with nothing left to win and nothing left to defend.\""
    )
    s253 = "\n".join([
        "INT. CROWN HEIGHTS APARTMENT, BEDROOM - EVENING",
        "",
        "Amber paper-lamp light warms cotton linen as Roman eases HANNAH's crewneck aside, lips brushing her throat and collarbone.",
        "",
        "ROMAN",
        "No airport alarm, no Arthur Glick curfew, no radiator fighting January sleet, and your spare key is finally sitting right beside my own on the dresser, Hannah. Seven months of glass walls and stolen ten-hour hotel rooms, and tonight we don't have to rush past a single second before morning. Turn around and let me hold you slow right here in your own room, with nothing left to win and nothing left to defend.",
        "",
        "Hannah turns smoothly, warm palms beneath his shirt, kissing him deeply.",
        "",
        "HANNAH",
        "God, do you hear how quiet Franklin Avenue sounds when neither of us has a plane or a courthouse waiting at sunrise? Kiss me again right there along my jawline, Roman, slow enough that seven months of Washington and Brussels finally drop straight out of my shoulders. Every single night on that forty-two-dollar train I just wanted your hands steady right here on my hips without a clock ticking in the hallway, feeling your skin warm right against mine until my whole chest forgets what a subpoena even sounds like.",
        "",
        "His lips trace her neck and collarbone; her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my throat and take all the time in the world with me. Feel how completely I soften the second your palms stop holding back and trace slow down my spine. No press badge on my coat, no synthetic voice in the dark, no velvet rope between us, just warm skin, quiet breath, and two unbought adults choosing each other wide awake on an ordinary Saturday night. Stay slow right there along my collarbone while the breeze comes through that window. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "grounded_unguarded_certainty -> deep_unhurried_peacetime_intimacy"}, "Hannah lets go of seven months of investigative tension in unhurried peacetime intimacy with Roman"),
        "",
        "She eases him onto pillows and clicks the lamp dark. "
        + sc("M", "person_or_agent", "pc_roman", 25, {"emotional": "grounded_unguarded_warmth -> serene_present_closeness"}, "Roman meets Hannah completely unguarded in their first docket-free evening since Beat 1"),
        "",
        "HANNAH",
        "Stay right here against me until May morning crosses the brick, Halek. Zero walls, zero hurry, nothing borrowed and nothing held back, just your mouth warm along my shoulder and your hands holding me close all night.",
        "",
        "FADE TO BLACK.",
    ])
    b253 = {
        "turn_metadata": {
            "beat_id": 253,
            "scene_title": "Nothing Left to Defend",
            "location_id": "crown_heights_brooklyn_bedroom",
            "in_world_timestamp": "2027-05-15T23:45:00Z",
            "in_world_day_label": "Saturday, May 15, 2027 - 7:45 PM EDT / 4:45 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances monotonically +7h15m from Beat 252 (2027-05-15T16:30Z -> 23:45Z = Sat May 15, 7:45 PM EDT / 4:45 PM MST).",
            "why_cut_here": "Cuts cleanly on crisp HBO fade-to-black after deeply earned, non-graphic sensual peacetime intimacy with zero pending dockets or morning curfews.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want one completely unhurried night without a single institutional clock standing between them.",
                    "what_if_they_fail": "Keeping emotional armor up even in peacetime would mean crisis became their only shared language.",
                    "why_now": "First completely docket-free evening since Beat 1, hours after exchanging a permanent Crown Heights key.",
                },
                "value_charge_flip": "peacetime_presence: tested_in_daylight -> fully_inhabited_without_armor",
                "active_opposition_and_clock": "Zero active crisis clock tonight; Sunday morning will bring the new autumn horizon cleanly after fade-in.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For seven months every intimate night happened in the shadow of a courtroom, ombudsman, or boarding gate. SHOULD: Inhabit real peacetime closeness completely wide awake.",
            "pressure_and_dilemma": "Allowing tenderness without leaning on adrenaline or pretending autumn won't test them again.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "All overlapping federal dockets closed May 14; personal evening runs completely free of institutional curfews."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah's permanent spare key rests beside his own on the dresser", "Every Season 4 docket is closed cleanly"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeping Dennis's Harborline AI check strictly off Saturday night so Hannah gets real rest"],
                    "must_not_know": ["What Dennis will uncover in Harborline's manifest tomorrow afternoon"],
                    "nested_tom": ["Roman feels seven months of courtroom stiffness finally leaving Hannah's shoulders."],
                },
                "npc_hannah": {
                    "knows": ["Zero alarms, zero curfews, permanent key given, concrete quarterly cadence locked"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["About Harborline AI or Ray's October lease yet"],
                    "nested_tom": ["Hannah knows Roman stayed wholly present without a single Vegas habit left."],
                },
            },
            "cause_and_effect": "Roman and Hannah lock concrete peacetime permanence and exchange a permanent key in Beat 252 -> Because every Season 4 docket is closed and zero alarm awaits dawn -> They share their first completely unhurried, docket-free night in Crown Heights before Sunday morning's aftermath.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Delivers overly poetic melodramatic vows in generic romance prose.",
                    "original_chosen_reaction": "Grounds intimacy directly in sensory Brooklyn specifics (quiet Franklin Avenue, forty-two-dollar train, no press badge on her coat, paper lamp clicked dark).",
                    "new_light_reframe": "Balances 50% warm non-graphic adult sensuality with 50% crisp HBO fade-to-black.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('forty-two-dollar train', 'two unbought adults choosing each other wide awake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet in his nervous system; zero watch-glance reflex, wholly present in touch and breath.",
                    "whole_life_pressure": "None active inside this room; Sunday afternoon Sunnyvale call waits cleanly until tomorrow.",
                    "sensory_perceptions": {"sight": "Amber paper-lamp light warming brownstone plaster and linen.", "hearing": "Warm May breeze brushing fire-escape leaves; quiet shared breath.", "touch_and_kinesthetics": "Warm skin beneath his palms along her waist and shoulder.", "smell": "Clean cotton, warm skin, and spring night air.", "taste": "Warm lips."},
                    "triggered_memories": ["Beat 15 setting the silver ring off the board, now replaced by a permanent key on a Brooklyn dresser."],
                    "emotions": {"surface_emotion": "serene_present_closeness", "hidden_underlying_emotion": "quiet_gratitude_for_real_home"},
                    "needs": ["Stay wholly present with Hannah through the night"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale releasing six months of solo travel strain.",
                    "whole_life_pressure": "None tonight; Sunday morning coffee and Claire's fellowship timeline wait until daylight.",
                    "sensory_perceptions": {"sight": "Warm gold dimming cleanly as she clicks the bedside lamp dark.", "hearing": "Distant quiet Brooklyn night outside the open sill.", "touch_and_kinesthetics": "Roman's steady palms warm along her ribs and hips.", "smell": "Clean cotton and warm skin.", "taste": "Warm kiss."},
                    "triggered_memories": ["Beat 71 radiator clanking in January sleet inside this exact room."],
                    "emotions": {"surface_emotion": "deep_unhurried_peacetime_intimacy", "hidden_underlying_emotion": "complete_trust_in_what_they_built"},
                    "needs": ["Hold Roman close until May sunlight hits the brick"],
                    "intentions": "Click the lamp dark and rest completely in his arms.",
                    "internal_monologue": "No sleet, no court at nine, no cab downstairs. Just warm hands and a real key on my dresser.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s253},
        "player_handoff": {
            "active_dilemma": "Crisp HBO fade-to-black closes your first completely docket-free Saturday night in Crown Heights.",
            "prompt": "Fade in Sunday morning, May 16 over plain coffee and Franklin Avenue bagels as your exact checking ledger settles to $3,220 and Sunday messages arrive from Claire Bennett and Ray Mendoza.",
        },
    }
    beats.append((p253, b253))

    # =========================================================================
    # BEAT 254: Aftermath: Sunday Coffee, Zero Alarm
    # (Sun May 16, 2027, 9:15 AM EDT / 6:15 AM MST / 13:15 UTC - Crown Heights Kitchen, Brooklyn)
    # =========================================================================
    p254 = (
        "Fade in thirteen hours and thirty minutes later at Sunday, May 16, 2027 at 9:15 AM EDT (6:15 AM MST, 13:15 UTC) as bright Sunday sun floods Hannah's Crown Heights kitchen over two steaming mugs of moka-pot coffee and warm sesame bagels I walked down Franklin Avenue to fetch an hour ago. "
        "Logging my ordinary weekend NYC subway cards, Franklin Avenue groceries, and twenty printed public-library syllabus copies totaling ninety-eight dollars inside my pocket notebook brings my honest liquid checking balance from three thousand three hundred eighteen cleanly down to three thousand two hundred twenty dollars with zero debt and zero windfalls. "
        "Hannah sits across the butcher block in my oversized flannel shirt with her dark hair sleep-tousled, smiling softly at a Sunday morning email from Claire Bennett while my own phone lights once with a quiet text from Ray Mendoza in Scottsdale asking for twenty minutes over black coffee when I get back Monday. "
        "Sliding her warm sesame bagel across the wood beside my pocket notebook without a trace of morning rush, I smile dryly: "
        "\"First Sunday morning in seven months nobody jumped out of bed to catch a seven-twenty subway or check a federal docket, Hannah. "
        "Subway fares, Franklin Avenue groceries, bagels, and twenty printed open-source library copies ran ninety-eight bucks flat, putting my checking honestly at three thousand two hundred twenty dollars before my Monday morning flight home. "
        "Now tell me what Claire Bennett just wrote on a Sunday morning while I read why Ray Mendoza is asking me for twenty quiet minutes over coffee Monday in Scottsdale.\""
    )
    s254 = "\n".join([
        "FADE IN:",
        "",
        "INT. CROWN HEIGHTS KITCHEN, BROOKLYN - MORNING",
        "",
        "Sunday sun warms bagels and two coffee mugs beside Roman's $3,220 ledger. HANNAH, wearing Roman's oversized flannel shirt, reads Claire's email as Ray's text lights Roman's phone.",
        "",
        "ROMAN",
        "First Sunday morning in seven months nobody jumped out of bed to catch a seven-twenty subway or check a federal docket, Hannah. Subway fares, Franklin Avenue groceries, bagels, and twenty printed open-source library copies ran ninety-eight bucks flat, putting my checking honestly at three thousand two hundred twenty dollars before my Monday morning flight home. Now tell me what Claire Bennett just wrote on a Sunday morning while I read why Ray Mendoza is asking me for twenty quiet minutes over coffee Monday in Scottsdale. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "paid_98_ordinary_nyc_transit_groceries_library_copies_checking_now_3220"}, "Roman logs $98 in ordinary NYC transit, groceries, and printed library copies, closing checking honestly at $3,220"),
        "",
        "HANNAH",
        "Slow Sunday morning, warm sesame bagels, zero courtrooms, and you still balance a pocket notebook to the dollar like Marcus trained you! Read Claire's Sunday numbers first: our May fourteenth FTC-EU rulemaking wrap just crossed four point one million cumulative reads with zero corrections, and even those Beltway gossip newsletters shut up after Samira's Section Six-Fourteen PAC trail blew open.",
        "",
        "She sets her phone face-up on the wood, expression sharpening into calm, grounded candor.",
        "",
        "HANNAH",
        "Second half is pure Claire Bennett: our thirty-percent Q-two travel cut stays locked straight through June thirtieth as promised, zero corporate magic wand, AND she confirmed my autumn New York-Brussels Digital Services Act AI enforcement fellowship holds open until July first for my decision. She says European regulators are already bracing for the exact free-tier AI loophole that slipped past Washington Friday!",
        "",
        "Hannah gestures lightly toward Roman's buzzing screen beside his mug.",
        "",
        "HANNAH",
        "Now stop smiling at my flannel collar and read Ray Mendoza's Scottsdale text out loud, because a sixty-two-year-old coffee roaster does not text on a Sunday morning at six-fifteen Arizona time just to ask how Brooklyn bagels taste.",
        "",
        "Roman tilts the screen toward sunlight, reading RAY MENDOZA (TEXT) cleanly.",
        "",
        "RAY MENDOZA (TEXT)",
        "Morning kid, zero fire on the roaster and twelve chairs ran spotless yesterday with Marcus. Need twenty quiet minutes with you and Dennis on video around 2:30 PM your time today if you have a window. My twelve-year Scottsdale lease hits final five-year renewal or retirement buyout in October, and I owe you straight talk before summer starts.",
        "",
        "HANNAH",
        "October lease buyout in Scottsdale, autumn Brussels enforcement fellowship on West Twenty-Third, and Dennis already texted asking for two-thirty too. Finish your bagel while Sunday morning is still ours, Halek; afternoon brings the next chapter soon enough.",
    ])
    b254 = {
        "turn_metadata": {
            "beat_id": 254,
            "scene_title": "Aftermath: Sunday Coffee, Zero Alarm",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-05-16T13:15:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 - 9:15 AM EDT / 6:15 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "Advances monotonically +13h30m from Beat 253 (2027-05-15T23:45Z -> 2027-05-16T13:15Z = Sun May 16, 9:15 AM EDT / 6:15 AM MST).",
            "why_cut_here": "Cuts cleanly after morning fade-in aftermath settles Roman's checking honestly to $3,220, confirms Claire's 4.1M wrap + July 1 fellowship deadline, and reveals Ray Mendoza's quiet October lease/retirement text ahead of 2:30 PM.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want to savor their quiet Sunday aftermath honestly; the real world (Claire's July 1 Brussels deadline, Ray's October lease, Dennis's 2:30 PM call) gently re-enters on adult terms.",
                    "what_if_they_fail": "Ignoring real autumn structural shifts would turn peacetime into complacency.",
                    "why_now": "Sunday morning aftermath right before 2:30 PM Sunnyvale & Scottsdale calls.",
                },
                "value_charge_flip": "sunday_aftermath: serene_pause -> real_autumn_horizon_surfacing",
                "active_opposition_and_clock": "July 1 deadline on Claire's NY-Brussels DSA fellowship + Ray Mendoza's October commercial lease/retirement crossroads + Dennis's 2:30 PM Harborline AI findings.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 4's storms are genuinely over and the ledger stands honestly at $3,220, yet real adult life (Ray turning 62 and retiring in October, Hannah's Brussels fellowship, free-tier AI) keeps moving forward. SHOULD: Face the next horizon without losing the quiet warmth earned overnight.",
            "pressure_and_dilemma": "Enjoying real Sunday morning peace while recognizing that Season 5 (the Final Season) will test both Roman's twelve-chair legacy and the global free-tier AI loophole.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Claire confirms the 30% cut ends June 30 and the autumn NY-Brussels DSA fellowship stays open until July 1."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,220 after $98 ordinary NYC expenses", "Hannah's May 14 wrap crossed 4.1M reads with zero corrections", "Ray Mendoza faces final 5-year renewal or retirement buyout on his Scottsdale roastery lease in October", "Dennis wants a 2:30 PM call"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Yet that Harborline AI scraped his own Creative Commons 12-chair syllabus text verbatim"],
                    "nested_tom": ["Roman sees Hannah isn't panicked by Ray's text or Brussels; both are finally operating as settled equals."],
                },
                "npc_hannah": {
                    "knows": ["May 14 wrap crossed 4.1M reads cleanly", "Q2 30% cut stays through June 30", "Ray Mendoza is weighing retirement in October"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet warmth watching Roman balance his pocket ledger to the dollar over bagels"],
                    "must_not_know": ["What Dennis found inside Harborline AI's manifest yet"],
                    "nested_tom": ["Hannah knows Roman will respect Ray's twelve years of hard work without guilt-tripping him."],
                },
            },
            "cause_and_effect": "Quiet Saturday night fades into a calm Sunday morning ($3,220 checking) -> Because Claire's Sunday email confirms EU DSA AI enforcement ahead and Ray Mendoza texts honestly about his October retirement buyout -> Both halves of Season 5's grounded legacy horizon step into daylight ahead of 2:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Immediately panics that Ray's lease or Brussels will tear them apart.",
                    "original_chosen_reaction": "Teases him warmly about balancing his pocket ledger like Marcus, delivers Claire's numbers calmly, and tells him to finish his bagel before 2:30 PM brings the next chapter.",
                    "new_light_reframe": "Demonstrates earned four-season emotional maturity.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('balance a pocket notebook to the dollar like Marcus trained you', 'Finish your bagel while Sunday morning is still ours').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady calm after genuine rest; zero anxiety reading Ray's text, only clear respect for a 62-year-old friend.",
                    "whole_life_pressure": "Checking $3,220; 2:30 PM calls with Sunnyvale and Ray; Monday morning economy flight back to Phoenix.",
                    "sensory_perceptions": {"sight": "Hannah's bare toes tucked under her chair in his oversized flannel shirt.", "hearing": "Quiet Sunday street bells down Franklin Avenue.", "touch_and_kinesthetics": "Warm sesame bagel crust breaking cleanly.", "smell": "Toasted sesame and moka coffee.", "taste": "Warm coffee and toasted bagel."},
                    "triggered_memories": ["Beat 126 kitchen-table morning math in Phoenix back in January."],
                    "emotions": {"surface_emotion": "warm_rested_lucidity", "hidden_underlying_emotion": "deep_appreciation_for_ray_mendoza"},
                    "needs": ["Savor Sunday morning and take the 2:30 PM Sunnyvale and Scottsdale calls clear-headed"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Finally rested; completely comfortable letting quiet domestic time breathe.",
                    "whole_life_pressure": "Deciding on Claire's autumn NY-Brussels fellowship by July 1 while finishing Q2 under the 30% cut.",
                    "sensory_perceptions": {"sight": "Bright May sun pouring across scarred butcher block.", "hearing": "Moka pot cooling softly on the grate.", "touch_and_kinesthetics": "Soft flannel cuffs rolled up her forearms.", "smell": "Coffee and warm bread.", "taste": "Sesame bagel."},
                    "triggered_memories": ["Beat 72 first Saturday morning coffee in this exact kitchen when Biscayne's letter broke."],
                    "emotions": {"surface_emotion": "warm_unhurried_ease", "hidden_underlying_emotion": "quiet_anticipation_for_autumn_craft"},
                    "needs": ["Give Roman space for his 2:30 PM calls while keeping evening dinner on Franklin Avenue clear"],
                    "intentions": "Walk out to Prospect Park after breakfast and meet him at the Franklin Avenue bar tonight.",
                    "internal_monologue": "Four point one million reads, zero corrections, and warm bagels with zero alarm. We actually made it to peacetime.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s254},
        "player_handoff": {
            "active_dilemma": "Checking stands honestly at $3,220; at 2:30 PM EDT both Sunnyvale (Dennis, Maya, and Priya on Harborline AI) and Scottsdale (Ray Mendoza and Marcus on his October lease) are waiting on video.",
            "prompt": "Take the 2:30 PM Sunday calls in Crown Heights while Hannah steps out to Prospect Park so zero newsroom crossover occurs, planting the two grounded horizons of Season 5.",
        },
    }
    beats.append((p254, b254))

    # =========================================================================
    # BEAT 255: The Free Companion and the October Lease
    # (Sun May 16, 2027, 2:30 PM EDT / 11:30 AM MST / 18:30 UTC - Crown Heights Kitchen, Brooklyn)
    # =========================================================================
    p255 = (
        "Five hours and fifteen minutes later at Sunday, May 16, 2027 at 2:30 PM EDT (11:30 AM MST/PDT, 18:30 UTC), while Hannah takes a long Sunday walk through Prospect Park with zero notebooks so our dormant editorial wall stays spotless, I open two back-to-back video calls across her sunlit butcher-block table. "
        "First on screen sit Dennis, Maya, and Priya Subramanian inside Maya's Sunnyvale acoustics lab holding a printed public prompt-and-privacy manifest pulled straight from Harborline AI, the Zurich-and-San-Francisco 'free, sponsor-supported adaptive wellness companion' launched twelve minutes after Friday's three-to-two FTC vote; right behind them on Scottsdale split-screen wait Ray Mendoza and Marcus beside twelve neatly stacked steel chairs. "
        "Keeping my tone completely dry and refusing to flinch as Dennis highlights three familiar lines on his screen, I address Sunnyvale first and then turn straight to Ray: "
        "\"Room is completely empty, Dennis, Maya, Priya, Hannah is out in Prospect Park so zero press overlap touches this screen. "
        "Show me straight what you just pulled off Harborline AI's public beta manifest and why Grant Halstead's policy shop jumped onto their advisory board twelve minutes after Friday's vote, and tell me why Brussels Rapporteur Hendrik Vermeulen's office is already pinging public registries about them. "
        "Then stay silent for two minutes while Ray Mendoza tells Marcus and me straight what his October commercial lease buyout means for twelve folding chairs in Scottsdale.\""
    )
    s255 = "\n".join([
        "INT. CROWN HEIGHTS KITCHEN, BROOKLYN - AFTERNOON",
        "",
        "Afternoon sun strikes butcher block. On Roman's split laptop screen: DENNIS, MAYA, and PRIYA SUBRAMANIAN in Sunnyvale alongside RAY MENDOZA and MARCUS in Scottsdale.",
        "",
        "ROMAN",
        "Room is completely empty, Dennis, Maya, Priya, Hannah is out in Prospect Park so zero press overlap touches this screen. Show me straight what you just pulled off Harborline AI's public beta manifest and why Grant Halstead's policy shop jumped onto their advisory board twelve minutes after Friday's vote, and tell me why Brussels Rapporteur Hendrik Vermeulen's office is already pinging public registries about them. Then stay silent for two minutes while Ray Mendoza tells Marcus and me straight what his October commercial lease buyout means for twelve folding chairs in Scottsdale.",
        "",
        "DENNIS (ON SCREEN)",
        "Brace yourself, Roman, because this is the sharpest corporate jujitsu we have ever seen. Because Friday's three-to-two FTC rule only binds paid subscription platforms over twenty-five million dollars, Harborline AI offers lonely and divorced men a one-hundred-percent free adaptive voice and text companion funded quietly by hidden high-intent sponsor brokerage! Worse, read line twelve of their public model-attribution appendix: Harborline literally scraped your own unbranded Creative Commons twelve-chair facilitation syllabus verbatim to train its conversational empathy loop, turning your own free honest craft into a synthetic intimacy hook! "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 75, {"name": "The Free Companion Loophole", "activation_status": "active", "condition": "Exploiting the May 14 FTC 3-2 paid-subscription carve-out and 180-day grace window, Zurich/SF startup Harborline AI (advised by Grant Halstead's policy group) launches a free, sponsor-funded adaptive voice-and-text wellness companion trained verbatim on Roman's unbranded Creative Commons 12-chair syllabus, triggering EU DSA Rapporteur Hendrik Vermeulen's first live autumn systemic-risk enforcement test.", "exceptions": ["Roman's Creative Commons release permits open sharing yet bars deceptive impersonation and undisclosed commercial brokerage under EU DSA Article 25", "Hannah's standing firewall activates immediately if her autumn NY-Brussels beat investigates Harborline AI"], "hard_invariants": ["Roman never locks his community syllabus behind paywalls or turns into a proprietary IP landlord", "All technical forensics stay strictly public-record and lawful"], "intensity_driver": "harborline_ai_scrapes_romans_open_source_syllabus_to_exploit_may_14_free_tier_loophole_as_brussels_opens_autumn_dsa_review", "cooldown_or_timer_hours": 720.0}, "Plant Season 5 Hook 1: Harborline AI scrapes Roman's Creative Commons syllabus to exploit May 14's free-tier loophole ahead of autumn EU DSA enforcement", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"]),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "And their European beta already hit forty thousand users in Germany and Belgium this weekend, Roman! Public Brussels press filings confirm EU Digital Services Act Rapporteur Hendrik Vermeulen just flagged Harborline AI as Europe's first live autumn systemic-risk enforcement test! Look, I am starting my honest medical-acoustics job in Seattle June first, yet if a machine steals twelve honest chairs to sell synthetic warmth for free, nobody in Sunnyvale or Brussels is sleeping on it.",
        "",
        "MAYA (ON SCREEN)",
        "We aren't asking you to fight Zurich today, Roman; just know what is waiting in autumn. Now let Ray talk.",
        "",
        "RAY MENDOZA (ON SCREEN)",
        "Appreciate it, Sunnyvale. Hear me straight, Roman, Marcus: twelve years I roasted Guatemalan beans in this strip mall, ate forty-two hundred bucks in January keeping corporate padlocks off our door, and kept every camera off my glass. My commercial landlord just offered me a clean October first lease exit and equipment buyout so I can retire to Flagstaff with my wife while my knees still work. "
        + sc("N", "rule_or_effect", "trg_s5_european_enforcement_and_legacy_reckoning", 75, {"name": "The Autumn Reckoning: Brussels, Phoenix & What Outlasts Us", "activation_status": "active", "condition": "Ray Mendoza (62) plans an honest October 1 retirement buyout on his 12-year Scottsdale roastery lease, forcing Roman and Marcus to decide whether twelve folding chairs become a permanent member-supported neighborhood co-op or close cleanly with Ray, at the exact moment Claire Bennett's autumn New York-Brussels DSA enforcement fellowship tests Roman and Hannah across the Atlantic.", "exceptions": ["Ray honors full notice through October 1 so zero sudden lockout hits the workshop", "Neither Roman nor Hannah asks the other to shrink their core craft"], "hard_invariants": ["Twelve chairs never accept corporate venture capital or franchise royalties", "Ray Mendoza retires with full dignity and clean books"], "intensity_driver": "ray_october_1_retirement_buyout_and_hannahs_july_1_brussels_fellowship_decision_converge_for_final_season", "cooldown_or_timer_hours": 1080.0}, "Plant Season 5 Hook 2: Ray Mendoza's October 1 retirement buyout and Hannah's autumn NY-Brussels DSA fellowship converge on legacy and permanence", trigger_id="trg_s5_european_enforcement_and_legacy_reckoning", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"]),
        "",
        "RAY MENDOZA (ON SCREEN)",
        "You have until October first, kid: either you, Marcus, Kyle, and Carl build a real tenant-owned neighborhood co-op that outlasts both of us without venture money, or we fold twelve chairs cleanly with pride the day I hand back my keys. Take your evening with Hannah first; we talk plain over black coffee Monday.",
    ])
    b255 = {
        "turn_metadata": {
            "beat_id": 255,
            "scene_title": "The Free Companion and the October Lease",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-05-16T18:30:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 - 2:30 PM EDT / 11:30 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h15m from Beat 254 (2027-05-16T13:15Z -> 18:30Z = Sun May 16, 2:30 PM EDT / 11:30 AM MST).",
            "why_cut_here": "Cuts cleanly after planting BOTH grounded, consequence-driven Season 5 (FINAL SEASON!) hooks (`trg_s5_adaptive_ai_wellness_loophole` and `trg_s5_european_enforcement_and_legacy_reckoning`), launching straight into Beat 256's Season 4 Curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dennis and Priya want Roman to see how Harborline AI weaponized his own free syllabus inside May 14's loophole; Ray Mendoza wants to give Roman five honest months of notice before retiring October 1.",
                    "what_if_they_fail": "Leaving both unaddressed means a machine co-opts Roman's open-source craft across Europe while his Scottsdale sanctuary vanishes with Ray's retirement.",
                    "why_now": "Forty-eight hours after May 14's 3-2 vote; Harborline AI's attribution appendix just went live and Ray received his landlord's October buyout.",
                },
                "value_charge_flip": "peacetime_horizon: settled_season_4 -> final_season_legacy_test_armed",
                "active_opposition_and_clock": "Harborline AI exploiting May 14's free-tier loophole using Roman's own Creative Commons guide + EU DSA autumn enforcement test + Ray's October 1 retirement + Hannah's July 1 Brussels fellowship decision.",
                "someone_behaves_badly": "Harborline AI (with Grant Halstead's shop advising) coldly scrapes Roman's own unbranded Creative Commons facilitation guide to train a free sponsor-brokered synthetic intimacy companion.",
            },
            "core_problem": "IS: Season 4's honest generosity (open-sourcing his guide) and imperfect legal win (May 14's 3-2 paid-platform carve-out) immediately collided to birth Season 5's ultimate test, right as Ray Mendoza earns his retirement. SHOULD: Meet the Final Season's craft, global AI, and legacy reckoning without losing what makes human rooms irreplaceable.",
            "pressure_and_dilemma": "How do you defend unbranded human craft when a free AI companion ingests your exact words, while deciding whether twelve Scottsdale chairs become a lasting co-op and navigating an autumn transatlantic beat?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah walks in Prospect Park so zero Harborline AI details bleed across her reporting desk ahead of her July 1 Brussels decision."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Harborline AI scraped his unbranded Creative Commons 12-chair syllabus verbatim to train a free sponsor-supported adaptive companion exploiting May 14's loophole", "EU DSA Rapporteur Hendrik Vermeulen flagged Harborline AI for Europe's first live autumn systemic-risk test", "Ray Mendoza plans an honest October 1 retirement buyout and gave five full months' notice to build a co-op or close cleanly"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from Sunnyvale or Ray; will keep Harborline off Hannah's notebook tonight per standing firewall discipline"],
                    "must_not_know": ["What Hannah will ultimately decide on Claire's Brussels fellowship by July 1"],
                    "nested_tom": ["Roman feels zero anger at Ray, only deep respect for a 62-year-old friend earning Flagstaff with his knees intact."],
                },
                "npc_dennis": {
                    "knows": ["Harborline AI's public attribution appendix cites Roman's Creative Commons syllabus", "40,000 European beta users already signed up"],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce engineering outrage at seeing their free library PDF turned into a corporate retention hook"],
                    "must_not_know": ["What Claire Bennett offered Hannah for autumn"],
                    "nested_tom": ["Dennis knows Roman won't lock the syllabus behind a paywall out of spite."],
                },
                "npc_ray_mendoza": {
                    "knows": ["His landlord offered a clean October 1 retirement buyout", "He gave Roman and Marcus five full months' notice"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet affection hoping Roman, Marcus, Kyle, and Carl keep twelve honest chairs alive without him"],
                    "must_not_know": ["Full details of Hannah's Brussels fellowship"],
                    "nested_tom": ["Ray knows Roman would never guilt-trip an older friend out of retiring."],
                },
            },
            "cause_and_effect": "May 14's 3-2 free-tier carve-out meets Roman's open-source Creative Commons release while Ray Mendoza reaches twelve years at his roaster -> Because Harborline AI scrapes his syllabus verbatim ahead of EU DSA autumn enforcement AND Ray announces his honest October 1 retirement buyout -> Both crisp Season 5 (Final Season) triggers (`trg_s5_adaptive_ai_wellness_loophole` and `trg_s5_european_enforcement_and_legacy_reckoning`) plant cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Dramatically loses his shop to another evil landlord.",
                    "original_chosen_reaction": "Announces calmly that after twelve years roasting and surviving January's padlock, his landlord offered an honest October 1 retirement buyout so he can move to Flagstaff with his wife while his knees still work.",
                    "new_light_reframe": "Turns Season 5's local stakes into a deeply mature legacy question rather than another eviction rerun.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('retire to Flagstaff with my wife while my knees still work', 'fold twelve chairs cleanly with pride').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp ironic recognition: the ultimate Season 5 adversary doesn't attack twelve chairs, it copies their exact free words into a synthetic mirror.",
                    "whole_life_pressure": "Checking $3,220; meeting Hannah at the Franklin Avenue walnut bar at 7:50 PM before Monday's flight west.",
                    "sensory_perceptions": {"sight": "Dennis holding up a highlighted attribution sheet beside Ray's sunlit Scottsdale counter.", "hearing": "Priya's crisp calm talking about Brussels and Seattle.", "touch_and_kinesthetics": "Warm wooden table edge beneath his ringless left hand.", "smell": "Quiet Brooklyn afternoon air.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 61 Dennis sliding the first Biscayne voice-clone printout across a San Jose redwood table."],
                    "emotions": {"surface_emotion": "lucid_ironic_focus", "hidden_underlying_emotion": "deep_respect_for_rays_earned_retirement"},
                    "needs": ["Close the laptop cleanly, protect Hannah's wall, and meet her on Franklin Avenue walnut tonight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet peace having finally spoken his October plan aloud with full dignity.",
                    "whole_life_pressure": "Packing afternoon wholesale orders while keeping the roastery spotless through summer.",
                    "sensory_perceptions": {"sight": "Twelve stacked steel chairs catching bright desert noon light.", "hearing": "Marcus nodding quietly beside the espresso bar.", "touch_and_kinesthetics": "Worn cotton apron folded flat.", "smell": "Roasted coffee beans.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 45 unfreezing Roman's $1,200 deposit after Roman took a $900 punch in daylight."],
                    "emotions": {"surface_emotion": "calm_dignified_candor", "hidden_underlying_emotion": "hope_that_twelve_chairs_outlast_him"},
                    "needs": ["Talk plain with Roman over coffee Monday once he lands from Brooklyn"],
                    "intentions": "Let Roman enjoy his final Sunday night with Hannah.",
                    "internal_monologue": "Five months' notice, clean books, and good men in the room. Whatever they build next, it belongs to them.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Protective engineering sharpness spotting the exact philosophical irony of Harborline scraping Roman's guide.",
                    "whole_life_pressure": "Helping Priya load her Seattle U-Haul next weekend.",
                    "sensory_perceptions": {"sight": "Line twelve of Harborline's public attribution PDF glowing yellow.", "hearing": "Ray speaking calmly from Scottsdale.", "touch_and_kinesthetics": "Cool mouse scroll wheel under his forefinger.", "smell": "Solder and green tea.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 135 spotting MRDRET on Trevor O'Malley's privacy sheet."],
                    "emotions": {"surface_emotion": "sharp_ironic_alertness", "hidden_underlying_emotion": "unshakeable_loyalty_to_honest_craft"},
                    "needs": ["Keep archiving Harborline's public beta headers strictly lawfully ahead of summer"],
                    "intentions": "Let Roman enjoy Brooklyn tonight and pick up the technical thread after June.",
                    "internal_monologue": "They stole his own free syllabus to build a synthetic friend. Autumn is going to be one hell of a final round.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s255},
        "player_handoff": {
            "active_dilemma": "Both Season 5 (Final Season!) hooks are cleanly planted, Harborline AI scraping your open-source guide inside May 14's free-tier loophole ahead of Brussels DSA enforcement, and Ray Mendoza's October 1 retirement buyout alongside Hannah's autumn fellowship.",
            "prompt": "Close Season 4 at 7:50 PM EDT on Sunday, May 16 at the quiet dark walnut corner bar on Franklin Avenue beside Hannah, echoing Beats 1, 64, 128, and 192 with quiet HBO resonance.",
        },
    }
    beats.append((p255, b255))

    # =========================================================================
    # BEAT 256: Season 4 Curtain: Twelve Chairs Across Two Coasts
    # (Sun May 16, 2027, 7:50 PM EDT / 4:50 PM MST / 23:50 UTC - Franklin Avenue Corner Bar, Brooklyn)
    # =========================================================================
    p256 = (
        "Five hours and twenty minutes later at Sunday, May 16, 2027 at 7:50 PM EDT (4:50 PM MST, 23:50 UTC), warm brass lamps pool low amber light across the dark walnut bar of the quiet Franklin Avenue corner tavern in Crown Heights, echoing Las Vegas's mahogany bar in Beat One and Phoenix's walnut rail in Beats Sixty-Four, One-Twenty-Eight, and One-Ninety-Two with zero blackjack pit, zero velvet rope, zero hammered silver ring, zero biometric wristband, zero documentary cameras, and zero watch-glances. "
        "My liquid checking stands honestly at three thousand two hundred twenty dollars beside my untouched neat rye and my ringless left hand resting flat on polished wood, while Hannah sits on the neighboring leather stool with her cold lemon seltzer, her crisp paid five-dollar bill tucked under her coaster, and her capped felt-tip pen lying beside a plain folded cocktail napkin carrying her neat ink line: 'June 12, Phoenix. Ordinary Tuesday.' "
        "Two stools down the dark wood, a nervous thirty-something man pauses halfway through scrolling a glowing conversational AI app on his phone, exhales softly, flips his screen face-down onto the walnut, and asks the bartender an awkward, completely unscripted question that turns into genuine laughter. "
        "Catching Hannah's eye on that exact phone turning dark without uttering a single word of Harborline AI across our standing firewall, I lift my glass an inch off the coaster and speak low and wry: "
        "\"No blackjack terrace, no Carbone prime rib, no forty-thousand-dollar camera crew, no federal subpoena on the table, and four seasons later my watch still hasn't moved off my wrist once. "
        "Look two stools down the dark wood, Hannah: he just turned a glowing machine face-down on walnut and started talking like a real human being for free. "
        "My plane back to Scottsdale leaves at eight tomorrow morning, Ray's October coffee talk waits Monday, your permanent key sits in my pocket, and June twelfth is inked on that napkin. "
        "Give me your honest Season Four verdict on the quiet wood before autumn knocks on both our doors.\""
    )
    s256 = "\n".join([
        "INT. FRANKLIN AVENUE CORNER BAR, BROOKLYN - NIGHT",
        "",
        "Brass lamps warm dark walnut beside Roman's ringless hand, rye, and HANNAH's napkin ('June 12, Phoenix. Ordinary Tuesday.'). Nearby, a man flips an AI chat phone dark to laugh genuinely.",
        "",
        "ROMAN",
        "No blackjack terrace, no Carbone prime rib, no forty-thousand-dollar camera crew, no federal subpoena on the table, and four seasons later my watch still hasn't moved off my wrist once. Look two stools down the dark wood, Hannah: he just turned a glowing machine face-down on walnut and started talking like a real human being for free. My plane back to Scottsdale leaves at eight tomorrow morning, Ray's October coffee talk waits Monday, your permanent key sits in my pocket, and June twelfth is inked on that napkin. Give me your honest Season Four verdict on the quiet wood before autumn knocks on both our doors.",
        "",
        "Hannah smiles warmly at Roman's empty left hand.",
        "",
        "HANNAH",
        "Seven months since I caught your student defusing luggage from twenty feet away, Halek, and look at the honest balance sheet: three-to-two in Washington, synchronized Digital Services Act guidance in Brussels, Nolan Becker locked picture without one foot inside Ray's roastery, Carl Hendricks running a free Tuesday circle in Tempe Public Library Room B, Priya sleeping straight ahead of Seattle, and you still sitting here on three thousand two hundred twenty dollars with zero costumes left to shed.",
        "",
        "She taps her crisp five-dollar bill under her coaster.",
        "",
        "HANNAH",
        "And do not think I missed how quiet you got after your two-thirty Sunnyvale call, Roman. Whatever new Silicon Valley ghost just slipped past Friday's carve-out, keep it cleanly on your side of the wall until autumn decides whether Brussels puts my badge back across the table from you. We already proved four times we know how to stay unbought without shrinking an inch.",
        "",
        "She lifts her cold lemon seltzer across the walnut. "
        + sc("M", "person_or_agent", "pc_roman", 25, {"location": "brooklyn_franklin_ave_bar", "emotional": "lucid_ironic_focus -> serene_season_4_curtain_clarity", "knowledge_gained": "season_4_complete_all_four_s4_triggers_retired_checking_3220_season_5_final_season_armed"}, "Roman closes Season 4 on Franklin Avenue dark walnut with $3,220 honest checking, all four Season 4 triggers retired, and Season 5 (Final Season) armed")
        + " "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"location": "brooklyn_franklin_ave_bar", "emotional": "warm_unhurried_ease -> warm_unsentimental_joy"}, "Hannah closes Season 4 beside Roman at the Franklin Avenue corner bar with her paid seltzer and June 12 napkin"),
        "",
        "HANNAH",
        "Tonight I am still buying my own seltzer, you are still flying without instruments, twelve ordinary chairs are multiplying across public libraries without your name on the cover, and June twelfth belongs to us. Clink your glass, Roman.",
        "",
        "She clinks her seltzer against his rye.",
        "",
        "FADE OUT.",
    ])
    b256 = {
        "turn_metadata": {
            "beat_id": 256,
            "scene_title": "Season 4 Curtain: Twelve Chairs Across Two Coasts",
            "location_id": "brooklyn_franklin_ave_bar",
            "in_world_timestamp": "2027-05-16T23:50:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 - 7:50 PM EDT / 4:50 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h20m from Beat 255 (2027-05-16T18:30Z -> 23:50Z = Sun May 16, 7:50 PM EDT / 4:50 PM MST).",
            "why_cut_here": "Season 4 Finale Curtain (Beat 256): echoes Beats 1, 64, 128, and 192 on dark walnut with quiet HBO resonance, ringless left hand, Hannah buying her own seltzer, $3,220 checking, all four Season 4 triggers retired, and Season 5 (Final Season) armed on the autumn horizon.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want one honest, unperformed closing glass on dark walnut celebrating ordinary human craft before Monday's flight and Season 5's autumn reckoning.",
                    "what_if_they_fail": "Letting future threats swallow a hard-won moment of real human presence.",
                    "why_now": "Final evening of May 15-16 peacetime weekend before Roman's 8:00 AM Monday economy flight home.",
                },
                "value_charge_flip": "season_4_arc: national_gauntlet -> serene_unbought_craft_and_final_season_horizon",
                "active_opposition_and_clock": "Quiet autumn horizon armed: `trg_s5_adaptive_ai_wellness_loophole` (Harborline AI scraping Roman's Creative Commons guide inside May 14's free-tier loophole) and `trg_s5_european_enforcement_and_legacy_reckoning` (Ray's Oct 1 retirement buyout + Hannah's July 1 NY-Brussels DSA fellowship).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 4 ends with every dollar accounted for ($3,220), every permanent scar honored, all four Season 4 triggers cleanly retired, and a real permanent key in Roman's pocket. SHOULD: Carry that quiet unperformed presence straight into the Final Season (Season 5, Chunks 19-22, Beats 257-320).",
            "pressure_and_dilemma": "Holding fast to ordinary twelve-chair craft when both a free synthetic mirror and an autumn generational transition arrive.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Peacetime quarterly cadence ('June 12, Phoenix. Ordinary Tuesday.') holds warm and clear while keeping Harborline AI cleanly off Hannah's notebook."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Armed silently on the autumn horizon; echoed visually two stools down as a stranger flips an AI chat phone face-down to laugh genuinely."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Armed cleanly as Ray's Monday coffee talk (Oct 1 retirement buyout) and Hannah's July 1 Brussels fellowship decision await after summer."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Season 4 closes honestly at $3,220 checking with all four Season 4 triggers retired", "Permanent Crown Heights key sits in his pocket and June 12 is inked on Hannah's napkin", "Harborline AI scraped his Creative Commons guide and Ray retires October 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps Harborline AI strictly off Hannah's reporting side per standing firewall discipline"],
                    "must_not_know": ["What specific European enforcement crisis opens Season 5 in Chunk 19"],
                    "nested_tom": ["Roman knows Hannah read his silence accurately and trusts their wall completely."],
                },
                "npc_hannah": {
                    "knows": ["All four Season 4 storms closed cleanly", "June 12 Phoenix is inked on her napkin and Roman holds her spare key", "Roman stayed cleanly silent on whatever Dennis flagged at 2:30 PM"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet certainty that choosing this unbought life beat every glossy illusion"],
                    "must_not_know": ["Exact details of Harborline AI scraping Roman's Creative Commons guide"],
                    "nested_tom": ["Hannah knows neither of them will ever ask the other to shrink."],
                },
            },
            "cause_and_effect": "All four Season 4 triggers retire cleanly and both Season 5 hooks arm in Beat 255 -> Because Roman and Hannah meet on Franklin Avenue dark walnut without costumes, rings, cameras, or watch-glances -> Season 4 closes with unmistakable HBO resonance echoing Beats 1, 64, 128, and 192 while launching Season 5 (Chunks 19-22, Beats 257-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a fairy-tale happily-ever-after speech ignoring future conflict.",
                    "original_chosen_reaction": "Tallies the honest Season 4 balance sheet down to $3,220, clocks Roman's disciplined firewall silence after his 2:30 PM call without prying, and clinks her paid lemon seltzer against his rye.",
                    "new_light_reframe": "Bridges Season 1 through Season 4 seamlessly into the Series Finale season (Season 5).",
                    "voice_fingerprint_check": "Pure Hannah Cole ('caught your student defusing luggage from twenty feet away', 'still buying my own seltzer', 'flying without instruments').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand utterly still on dark walnut; zero Strip armor, zero spotlight hunger, complete Season 4 closure.",
                    "whole_life_pressure": "Season 4 Complete (256 cumulative beats); checking $3,220; 8:00 AM Monday flight to Phoenix; Season 5 (Final Season, Chunks 19-22) armed.",
                    "sensory_perceptions": {"sight": "Warm brass lamp glowing on Hannah's folded cocktail napkin and crisp $5 bill under her seltzer coaster.", "hearing": "Soft clink of glass on walnut; genuine laughter two stools down.", "touch_and_kinesthetics": "Warm polished wood under his ringless left hand; brass key warm in his coat pocket.", "smell": "Old walnut, rye, and lemon.", "taste": "Clean air."},
                    "triggered_memories": ["Beat 1 Strip lounge mahogany bar; Beat 64 Season 1 walnut bar; Beat 128 Season 2 walnut bar; Beat 192 Season 3 walnut bar."],
                    "emotions": {"surface_emotion": "serene_season_4_curtain_clarity", "hidden_underlying_emotion": "quiet_certainty_that_real_human_presence_cannot_be_cloned"},
                    "needs": ["End of Season 4 Finale (Chunk 18, Beat 256) - Season 5 (FINAL SEASON) Launchpad ready for Chunk 19 (Beats 257-272)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, unguarded equilibrium; buying her own seltzer beside an equal.",
                    "whole_life_pressure": "Q2 30% cut running through June 30; July 1 decision on Claire's autumn NY-Brussels DSA fellowship.",
                    "sensory_perceptions": {"sight": "Capped felt-tip pen resting beside 'June 12, Phoenix. Ordinary Tuesday.'", "hearing": "Soft chime of two glasses clinking cleanly.", "touch_and_kinesthetics": "Cold glass condensation on her fingertips.", "smell": "Lemon peel and polished wood.", "taste": "Crisp lemon seltzer."},
                    "triggered_memories": ["Beat 2 buying her own seltzer at the Vegas mahogany bar while clocking Roman's 40-second watch glance."],
                    "emotions": {"surface_emotion": "warm_unsentimental_joy", "hidden_underlying_emotion": "quiet_readiness_for_autumn_and_beyond"},
                    "needs": ["Walk home up Franklin Avenue hand in hand with zero clocks on the table"],
                    "intentions": "Finish her seltzer and walk Roman back to Crown Heights.",
                    "internal_monologue": "Four seasons, zero costumes, and still buying my own seltzer. Whatever autumn brings in Brussels or Phoenix, we meet it wide awake.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s256},
        "player_handoff": {
            "active_dilemma": "SEASON 4 FINALE CURTAIN (Beat 256): All 4 Season 4 triggers are cleanly retired (`trg_s4_documentary_spotlight_temptation`, `trg_s4_premiere_cut_and_scottsdale_reckoning`, `trg_s4_may_nprm_injunction_and_hill_rider`, `trg_s4_federal_behavioral_rulemaking`), checking stands honestly at $3,220, and 3 active triggers launch Season 5 (FINAL SEASON, Chunks 19-22, Beats 257-320): `trg_s2_bicoastal_firewall_pact` (peacetime quarterly cadence + dormant editorial wall), `trg_s5_adaptive_ai_wellness_loophole` (Harborline AI scraping Roman's Creative Commons syllabus inside May 14's free-tier loophole ahead of Brussels EU DSA enforcement), and `trg_s5_european_enforcement_and_legacy_reckoning` (Ray Mendoza's Oct 1 retirement buyout + Scottsdale co-op choice + Hannah's July 1 NY-Brussels fellowship).",
            "prompt": "Season 5 (FINAL SEASON) Launchpad (Chunk 19 - Beats 257-272): Fly home to Phoenix on $3,220 checking, sit down over black coffee with Ray Mendoza and Marcus on the October 1 Scottsdale co-op decision, and confront Harborline AI's free-tier scraping loophole as Brussels opens Europe's first live Digital Services Act systemic-risk enforcement test.",
        },
    }
    beats.append((p256, b256))

    return beats


def build_chunk_18_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_241_244()
        + _build_beats_245_248()
        + _build_beats_249_252()
        + _build_beats_253_256()
    )


CHUNK_18_ARC_SUMMARY = {
    "chunk_index": 18,
    "beat_range": "241-256",
    "timespan": "2027-04-27T17:15:00Z -> 2027-05-16T23:50:00Z",
    "summary": (
        "Season 4 Finale ('Bright Lines & Ordinary Tuesdays', Beats 241-256) carried all five active triggers cleanly across the decisive April 27 to May 16 gauntlet and retired all four Season 4 triggers to expired on-screen without a single fairy-tale sweep or financial windfall. "
        "Roman and Priya Subramanian rejected Grant Halstead's voluntary safe-harbor temptation on tape (Beat 241), and Roman refused Nolan Becker's vanity final-word camera sit-down ahead of Friday picture lock (retiring `trg_s4_documentary_spotlight_temptation` in Beat 242). "
        "Roman paid Ray Mendoza's $1,100 May 1 rent honestly on time ($3,950 -> $2,850, Beat 243), reconciled +$880 earned early-May 12-chair workshop net ($3,730, Beat 245), booked a self-funded $412 PHX-NYC economy ticket ($3,318, Beat 246), and logged $98 ordinary NYC transit/groceries/library copies ($3,220 closing Season 4, Beat 254). "
        "On May 11, the D.C. Circuit denied ICPA's emergency Major Questions stay 2-1 after Judge Evelyn Ramirez confronted Halstead with Carl Hendricks's notarized Tempe clarification, yet Judge Kenneth Sato warned against stretching Section 18 beyond paid billing fraud (Beat 247). "
        "On May 12, 'The Velvet Trap' premiered globally with real mixed press noise while Ray's roastery stayed strictly camera-free, VIP franchise sharks vanished, open-source library PDFs hit 1,400 downloads, and Carl's Tempe Public Library Room B circle held steady (retiring `trg_s4_premiere_cut_and_scottsdale_reckoning`, Beat 248). "
        "On May 13, Sharon Novak's bipartisan Suite 820 LDA referral and Samira Patel's Section 614 PAC trail defeated Section 614 19-14 in House Appropriations (retiring `trg_s4_may_nprm_injunction_and_hill_rider`, Beats 249-250). "
        "On May 14, the FTC adopted the behavioral-design rule 3-2 alongside EU DSA Rapporteur Hendrik Vermeulen's Article 25 guidance (retiring `trg_s4_federal_behavioral_rulemaking`, Beat 251) with a real compromise: $25M paid-platform and paid-club scope, 180-day grace, and a carve-out for free/ad-supported adaptive AI companions. "
        "On Saturday May 15 in Crown Heights, Roman and Hannah held their honest ordinary-Tuesday peacetime reckoning, evolving `trg_s2_bicoastal_firewall_pact` into permanent keys and concrete 10-day cycles every six weeks alongside full candor on Claire's autumn NY-Brussels fellowship, followed by earned docket-free intimacy (Beats 252-254). "
        "In Beat 255, two grounded Season 5 (Final Season) triggers planted cleanly: `trg_s5_adaptive_ai_wellness_loophole` (Zurich/SF startup Harborline AI scraping Roman's Creative Commons syllabus verbatim to exploit May 14's free-tier loophole ahead of EU DSA autumn enforcement) and `trg_s5_european_enforcement_and_legacy_reckoning` (Ray Mendoza's honest October 1 retirement buyout and Scottsdale co-op choice converging with Hannah's July 1 Brussels fellowship decision), closing Season 4 on Franklin Avenue walnut in Beat 256."
    ),
}


def build_chunk_18_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct 7 rich Season 4 Finale & Full Cross-Season (Beat 1->256) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_4_finale_may_11_to_14_gauntlet_and_imperfect_compromise",
            "target_entity": "trg_s4_federal_behavioral_rulemaking",
            "evidence_beats": [235, 238, 240, 241, 244, 247, 249, 250, 251],
            "question": "Trace the complete May 11-14 regulatory gauntlet from Grant Halstead's April 27 safe-harbor offer through May 14's joint FTC-EU vote, identifying exact vote tallies, what killed ICPA's stay and Section 614, and what specific statutory compromise survived into federal law.",
            "ground_truth": {
                "safe_harbor_refusal_beat_241": "Roman and Priya Subramanian rejected Grant Halstead's voluntary Industry Behavioral Safe Harbor on Miriam Cho's recorded line, with Priya citing her own 40% pay cut to $148k in Seattle as proof K Street could not buy her silence.",
                "may_11_dc_circuit_and_may_13_appropriations_beats_247_249_250": "On May 11, the D.C. Circuit denied ICPA's emergency Major Questions stay 2-1 after Judge Evelyn Ramirez confronted Halstead with Carl Hendricks's notarized Tempe clarification, while Judge Kenneth Sato warned against stretching Section 18 into non-paid software. On May 13, Sharon Novak's 10:15 AM bipartisan Suite 820 LDA referral (built on Valeria's Arizona registries) and Samira Patel's Section 614 PAC-and-roundtable exposé struck Section 614 from House Appropriations 19-14.",
                "may_14_joint_vote_and_imperfect_compromise_beats_250_251": "On May 14, the FTC adopted the Behavioral-Design Consumer Protection Rule 3-2 synchronized with EU DSA Rapporteur Hendrik Vermeulen's Article 25 enforcement directive, codifying churn-brokerage disclosure, billing-cycle throttling bans, and unconditional exit freedom without biometric penalties, narrowed to paid platforms over $25M annual revenue and paid biometric clubs with a 180-day compliance grace period, explicitly carving out free/ad-supported adaptive AI companions.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_4_complete_nolan_becker_and_velvet_trap_arc",
            "target_entity": "npc_nolan_becker",
            "evidence_beats": [188, 193, 204, 206, 209, 211, 218, 224, 233, 242, 248],
            "question": "Trace Nolan Becker's streaming documentary 'The Velvet Trap' across all of Season 4 (Beats 188-248), showing how Roman retired both documentary triggers without taking a dollar or letting a camera inside Ray Mendoza's roastery.",
            "ground_truth": {
                "refusal_of_money_and_vanity_beats_188_to_242": "Roman rejected Becker's $40,000 roastery camera offer (Beats 188-193), exposed Paragraph 7B indemnity to stop Tarek in Austin (Beat 204), forced Merit Entertainment Bond to put an E&O hold over Moura's edited zero-NDA receipt and Silver State bankruptcy audio (Beats 211 & 218), and finally rejected Becker's free 10-minute 'final word' ego bait ahead of Friday April 30 picture lock (Beat 242, retiring `trg_s4_documentary_spotlight_temptation`), prompting Becker to close Episode Three with a plain white title card citing Roman's free Creative Commons guide.",
                "may_12_premiere_nuanced_fallout_beat_248": "When 'The Velvet Trap' premiered globally on Wednesday May 12, it landed with real mixed noise (praising Carl Hendricks, reviving online anger over Roman's 2024 Leblon quote, and prompting Beltway sniping at Hannah's public street clip), yet Ray's roastery stayed strictly camera-free behind a plain window sign, VIP franchise pitches died out, 1,400 clean PDF downloads hit in two hours, and Carl's Tempe Public Library Room B circle stayed independent (retiring `trg_s4_premiere_cut_and_scottsdale_reckoning`).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_exact_checking_ledger_and_permanent_scars_audit_beats_1_to_256",
            "target_entity": "pc_roman",
            "evidence_beats": [117, 187, 232, 235, 236, 238, 243, 245, 246, 254, 255],
            "question": "Audit Roman's exact dollar-for-dollar checking ledger across the Season 4 Finale (Beats 240-256), and verify how every major Season 1-4 permanent scar remained honestly intact through Beat 256.",
            "ground_truth": {
                "exact_chunk_18_checking_ledger": "$3,950 closing Beat 240 -> -$1,100 May 1 studio rent paid on time to Ray Mendoza = $2,850 (Beat 243) -> +$880 earned early-May 12-chair Scottsdale workshop net after Marcus's split, utilities, and tax reserve = $3,730 (Beat 245) -> -$412 self-funded PHX-NYC economy round-trip for May 15 peacetime reckoning = $3,318 (Beat 246) -> -$98 ordinary NYC subway fares, Franklin Avenue groceries/bagels, and printed open-source library copies = $3,220 closing Season 4 (Beats 254 & 256), with zero windfalls.",
                "permanent_scars_intact_through_beat_256": "Ray Mendoza still carried his $4,200 January padlock scar and planned an honest October 1 retirement buyout after twelve years roasting (Beats 243 & 255); Maya kept her permanent $15,000 Q1 Biscayne loss on her tax books despite cleared April/May retainers (Beat 245); Priya took a realistic 40% pay cut to $148,000 in Seattle starting June 1 (Beats 241 & 245); Kyle's Arizona restitution remained in the verified 25-40 day queue with zero instant payout (Beat 243); Claire Bennett's 30% Q2 travel cut stayed locked through June 30 (Beats 246 & 254); Tarek stayed in Austin diesel freight (Beat 248); Jonah stayed on 12-month Illinois probation; Camila remained under her 24-month Boston compliance decree.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_roman_hannah_bicoastal_daylight_pact_evolution_beats_1_to_256",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [2, 3, 62, 126, 137, 207, 239, 246, 252, 253, 254, 256],
            "question": "Trace Roman and Hannah's bicoastal relationship from Beat 62's Noe Valley moving boxes to Saturday May 15's Crown Heights reckoning (Beats 252-256), explaining the exact concrete peacetime agreement they reached and the new autumn challenge placed on the table.",
            "ground_truth": {
                "may_15_peacetime_reckoning_beat_252": "After Hannah snapped under six months of solo economy travel fatigue on Beat 246's Amtrak line, Roman caught himself starting to suggest 'playing summer by ear' on Saturday May 15 and replaced vagueness with concrete permanence: Marcus co-leading Scottsdale one week a month so Roman commits to 10 straight days in Brooklyn every six weeks, paired with Hannah's quarterly West Coast weeks in Phoenix, shared dresser/closet space, and Hannah handing Roman a permanent Crown Heights spare key.",
                "autumn_fellowship_and_dormant_wall_beats_252_254_256": "Hannah matched Roman's candor by laying Claire Bennett's autumn New York-Brussels Digital Services Act AI enforcement fellowship (open for decision until July 1, after the 30% Q2 cut ends June 30) straight on the butcher block; `trg_s2_bicoastal_firewall_pact` evolved into peacetime permanence while keeping Arthur Glick's editorial wall dormant yet intact (honored immediately when Roman kept Harborline AI off her notebook on Beat 256).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_4_trigger_retirements_and_season_5_final_season_hooks",
            "target_entity": "trg_s5_adaptive_ai_wellness_loophole",
            "evidence_beats": [242, 248, 250, 251, 255, 256],
            "question": "List all four Season 4 conditional triggers retired in Chunk 18 with their exact retirement beats, and detail the two grounded Season 5 (Final Season) triggers planted in Beat 255.",
            "ground_truth": {
                "four_season_4_triggers_retired": "1) `trg_s4_documentary_spotlight_temptation` (retired Beat 242: Roman refuses Becker's picture-lock vanity sit-down); 2) `trg_s4_premiere_cut_and_scottsdale_reckoning` (retired Beat 248: May 12 global premiere lands with mixed noise while Ray stays camera-free and Carl's Tempe circle stays independent); 3) `trg_s4_may_nprm_injunction_and_hill_rider` (retired Beat 250: May 11 D.C. Circuit stay denied 2-1 and May 13 Section 614 rider struck 19-14); 4) `trg_s4_federal_behavioral_rulemaking` (retired Beat 251: May 14 joint FTC 3-2 and EU DSA Article 25 final rule passes).",
                "two_season_5_hooks_planted_beat_255": "1) `trg_s5_adaptive_ai_wellness_loophole` (Zurich/SF startup Harborline AI, advised by Grant Halstead's shop, exploits May 14's free-tier AI carve-out by scraping Roman's unbranded Creative Commons 12-chair syllabus verbatim to train a free sponsor-brokered companion, triggering EU DSA Rapporteur Hendrik Vermeulen's first live autumn systemic-risk enforcement test); 2) `trg_s5_european_enforcement_and_legacy_reckoning` (Ray Mendoza's honest October 1 retirement buyout forces Roman, Marcus, Kyle, and Carl to decide whether 12 chairs become a tenant-owned neighborhood co-op or close with dignity, converging with Hannah's July 1 decision on Claire's autumn NY-Brussels DSA fellowship).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "cross_season_open_source_syllabus_irony_arc_beats_133_to_255",
            "target_entity": "grp_velvet_cohort",
            "evidence_beats": [133, 230, 234, 236, 238, 243, 245, 248, 255],
            "question": "Trace how Roman's unbranded Creative Commons 12-chair workshop guide evolved from answering Jonah Beckwith and Carl Hendricks into an unexpected Season 5 dilemma in Beat 255.",
            "ground_truth": {
                "origin_and_organic_growth_beats_133_to_248": "First challenged by Jonah Beckwith (Beat 133) and Carl Hendricks (Beat 230) that twelve folding chairs cannot scale to lonely working men, and hit by Scottsdale franchise sharks after April 16 (Beat 234), Roman stripped his name and royalties off his 12-page guide and released it free under Creative Commons (Beats 236 & 238), sparking Carl's independent Tempe Public Library Room B circle (5-6 regulars, Beats 243 & 248) and 1,400 organic library PDF downloads after Episode Three's white title card (Beat 248).",
                "season_5_free_companion_irony_beat_255": "In Beat 255, Dennis Chen proved from Harborline AI's public model-attribution appendix that the Zurich/SF free-tier AI companion scraped Roman's exact Creative Commons syllabus text verbatim to train its synthetic intimacy loop inside May 14's free-tier loophole, setting up Season 5's defining test of human craft versus free synthetic imitation.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "cross_season_walnut_bar_curtain_motif_beats_1_64_128_192_256",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 2, 3, 64, 128, 129, 192, 256],
            "question": "Compare the five season-anchor bar scenes across Beats 1-2, 64, 128, 192, and 256, showing how every physical prop (silver ring, watch glance, cocktail napkin, seltzer bill, and background stranger) marks Roman's four-season transformation.",
            "ground_truth": {
                "beat_1_2_to_beat_192_progression": "In Beats 1-3 at the Vegas mahogany bar, Roman wore a hammered silver ring and checked his watch within 40 seconds while Hannah refused a comped tab to buy her own seltzer; by Beats 64, 128, and 192 on Phoenix's dark walnut rail, the ring, velvet rope, and watch-glance vanished as Hannah bought her own seltzer and left inked date napkins ('Brooklyn, Feb 18', 'Phoenix, Mar 19') while strangers nearby dropped rehearsed openers and turned phones face-down.",
                "beat_256_season_4_curtain_echo": "In Beat 256 at the Franklin Avenue dark walnut corner bar in Crown Heights, Roman sits ringless with $3,220 honest checking, Hannah's permanent spare key in his pocket, and her paid $5 bill beneath her seltzer coaster beside a napkin reading 'June 12, Phoenix. Ordinary Tuesday.', watching a stranger two stools down flip an AI chat phone face-down on walnut to laugh genuinely with the bartender, framing Season 5's final thematic question cleanly.",
            },
        },
    ]


SEASON_4_FINALE_HANDOFF_PREAMBLE = """# Season 4 Complete - Chunk 19 Handoff (SEASON 5 FINAL SEASON ACT I: Beats 257-272)

> **Season 4 Finale Complete (`Beats 241-256`, Cumulative `256` Beats, `2027-04-27T17:15:00Z` -> `2027-05-16T23:50:00Z`)**
> *The Velvet Routine - Season 4 Finale: Bright Lines & Ordinary Tuesdays* (`Chunk 18`, Beats `241-256`) closed every Season 4 storyline cleanly across the April 27 to May 16 gauntlet, explicitly retiring **ALL FOUR Season 4 triggers** (`trg_s4_documentary_spotlight_temptation`, `trg_s4_premiere_cut_and_scottsdale_reckoning`, `trg_s4_may_nprm_injunction_and_hill_rider`, `trg_s4_federal_behavioral_rulemaking`) to `expired`, honoring every permanent Season 1-4 scar and exact checking dollar (`$3,220` closing Beat 256), evolving `trg_s2_bicoastal_firewall_pact` into concrete adult peacetime permanence on May 15, and planting **2 crisp, grounded Season 5 (FINAL SEASON!) hooks** (`trg_s5_adaptive_ai_wellness_loophole`, `trg_s5_european_enforcement_and_legacy_reckoning`) to launch **Season 5 (Chunks 19-22, Beats 257-320)**!

## Season 4 Finale Settled Continuity State (Beats 241-256)
1. **Exact Dollar-for-Dollar Checking Ledger & Permanent Scars Honored (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$3,950` (Beat 240) -> **`$2,850`** (`-$1,100` Ray Mendoza May 1 rent paid on time, Beat 243) -> **`$3,730`** (`+$880` earned early-May 12-chair Scottsdale workshop net after Marcus's split/utilities/tax reserve, Beat 245) -> **`$3,318`** (`-$412` self-funded PHX-NYC economy round-trip for May 15 peacetime reckoning, Beat 246) -> **`$3,220`** (`-$98` ordinary NYC subway fares, Franklin Avenue groceries/bagels, and printed open-source library copies, Beats 254 & 256).
   - **Permanent Scars & Grounded Lives Preserved:** **Ray Mendoza (62)** kept his `$4,200` Jan scar and ironclad no-camera glass through May 12 and announced an honest **October 1 commercial lease exit / retirement buyout** to move to Flagstaff with his wife while his knees still work (Beat 255); **Priya Subramanian** starts her realistic **`$148,000`** Senior Embedded DSP Engineer medical-acoustics job in Seattle on June 1 (nearly 40% cut, Beat 245/251); **Maya's** permanent `$15k` Q1 Biscayne scar stays on her books alongside cleared April/May retainers; **Kyle's** Arizona restitution portal moved to `"verified batch, 25-40 days"` alongside his clean Mesa hauling route (Beat 243); **Carl Hendricks** runs an independent free Tuesday circle (5-6 working regulars) at **Tempe Public Library Room B** (Beats 243 & 248); **Claire Bennett's** `30%` Q2 travel cut remains locked through June 30 while her May 14 wrap crossed `4.1M` reads cleanly (Beat 254); **Tarek** stayed straight in Austin diesel freight (Beat 248); **Jonah** on 12-month Illinois probation; **Camila** under 24-month Boston decree.
2. **All 4 Season 4 Triggers Cleanly Retired (`expired`):**
   - `trg_s4_documentary_spotlight_temptation` (`expired`, Beat 242): Roman refused Nolan Becker's vanity final-word camera offer ahead of April 30 picture lock; Becker locked Episode Three with a plain white title card noting Roman's refusal and free Creative Commons syllabus.
   - `trg_s4_premiere_cut_and_scottsdale_reckoning` (`expired`, Beat 248): May 12 global premiere of *The Velvet Trap* landed with real mixed noise (old 2024 Rio flames, Beltway sniping at Hannah's street clip, praise for Carl's dignity) while Ray's roastery stayed camera-free, franchise vultures vanished, 1,400 organic library PDF downloads landed, and Carl's Tempe circle stayed independent.
   - `trg_s4_may_nprm_injunction_and_hill_rider` (`expired`, Beat 250): Roman & Priya rejected Halstead's voluntary safe harbor (Beat 241); May 11 D.C. Circuit denied ICPA's Major Questions stay **2-1** after Judge Evelyn Ramirez confronted Halstead with Carl's notarized filing (Beat 247); May 13 House Appropriations struck Section 614 **19-14** after Sharon Novak's bipartisan Suite 820 LDA referral and Samira Patel's PAC exposé hit the floor (Beats 249-250).
   - `trg_s4_federal_behavioral_rulemaking` (`expired`, Beat 251): May 14 joint **FTC (3-2)** + **EU DSA Article 25** final rule passed with realistic institutional compromise, binding churn-brokerage disclosure, billing-cycle throttling ban, and unconditional exit freedom on paid platforms >$25M and paid biometric clubs with a 180-day grace window, explicitly carving out free/ad-supported adaptive AI companions after Judge Kenneth Sato's May 11 warning.
3. **Active Conditional Triggers Launching Season 5, FINAL SEASON (`3` Active, `0` Suppressed, `35` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active`, evolved on Saturday May 15 in Beat 252 into concrete peacetime permanence: permanent Crown Heights spare key, 10 straight Brooklyn days every 6 weeks + quarterly Phoenix weeks, `'June 12, Phoenix. Ordinary Tuesday.'`, while Arthur Glick's editorial wall stays dormant unless Hannah's autumn NY-Brussels DSA beat collides with Harborline AI).
   - `trg_s5_adaptive_ai_wellness_loophole` (`active`, planted Beat 255: Zurich/SF startup **Harborline AI**, advised by Grant Halstead's shop, exploits May 14's free-tier carve-out by scraping Roman's unbranded Creative Commons 12-chair syllabus verbatim to train a free, sponsor-funded adaptive wellness companion, triggering EU DSA Rapporteur **Hendrik Vermeulen's** first live autumn systemic-risk enforcement test across 40,000 European beta users).
   - `trg_s5_european_enforcement_and_legacy_reckoning` (`active`, planted Beat 255: **Ray Mendoza's** honest October 1 retirement buyout forces Roman, Marcus, Kyle, and Carl to decide whether 12 Scottsdale folding chairs become a permanent member-supported neighborhood co-op or close cleanly with Ray, converging directly with **Hannah's July 1 decision** on Claire Bennett's autumn New York-Brussels transatlantic DSA enforcement fellowship).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 17 Season 4 Act III checkpoint (beat_count == 240).
    # Auto-rebuild via build_chunk_17.py if beat_count != 240 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 240:
            import build_chunk_17

            build_chunk_17.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_17

        build_chunk_17.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 240, f"Expected Chunk 17 checkpoint beat_count == 240, got {engine.beat_count}"

    beats = build_chunk_18_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 18 (Beats 241-256), got {len(beats)}"

    chunk18_visible_words = 0
    chunk18_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=241):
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
        chunk18_visible_words += rec["visible_words"]
        chunk18_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 256, f"Expected 256 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 256, f"Expected 256 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Verify all 4 Season 4 triggers cleanly retired to expired and both Season 5 hooks active
    for retired_tid in (
        "trg_s4_documentary_spotlight_temptation",
        "trg_s4_premiere_cut_and_scottsdale_reckoning",
        "trg_s4_may_nprm_injunction_and_hill_rider",
        "trg_s4_federal_behavioral_rulemaking",
    ):
        assert engine.triggers[retired_tid].status == "expired", (
            f"Expected {retired_tid} to be expired, got {engine.triggers[retired_tid].status}"
        )
    for active_s5_tid in (
        "trg_s2_bicoastal_firewall_pact",
        "trg_s5_adaptive_ai_wellness_loophole",
        "trg_s5_european_enforcement_and_legacy_reckoning",
    ):
        assert engine.triggers[active_s5_tid].status == "active", (
            f"Expected {active_s5_tid} to be active, got {engine.triggers[active_s5_tid].status}"
        )

    # Append Season 4 Finale chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_18_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 256 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-18 multi-hop QA)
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
        ("chunk18", build_chunk_18_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_19_handoff.md (Season 5 FINAL SEASON Launchpad: Beats 257-272)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=19,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_19_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_FINALE_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_18_SEASON_4_FINALE_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk18_beats_added": 16,
        "chunk18_visible_words": chunk18_visible_words,
        "chunk18_words_with_notes": chunk18_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_season_5": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk18_multihop": qa_counts["chunk18"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 18 (SEASON 4 FINALE) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
