#!/usr/bin/env python3
"""Build & Validate Chunk 21 - Season 5 (FINAL SEASON!) Act III: 'Zurich & Berlaymont Hearing Room Three' (Beats 289-304) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 20 Season 5 Act II checkpoint (beat_count == 288)
- Auto-rebuilds via build_chunk_20.py if beat_count != 288 for 100% deterministic reproducibility
- Advances 16 sequential Season 5 Act III beats (Beats 289-304, Thu Aug 19 - Wed Sep 1, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-5 scar and exact solvent checking ledger ($1,810 closing Beat 288 ->
  $2,710 after +$900 earned prepaid Saturday 12-chair workshop net in Beat 290 ->
  $2,592 after -$118 certified bilingual EU exhibit binders & notarized Tempe attestations in Beat 291 ->
  $2,528 after -$64 ordinary Brussels airport rail, STIB metro pass, and Schuman meals in Beat 295 ->
  $2,450 after -$78 final Brussels tavern dinner and Zaventem return transit in Beat 303 ->
  $1,350 after -$1,100 FINAL Scottsdale studio rent check paid cleanly on time to Ray Mendoza on Sept 1 in Beat 304)
- Explicitly retires TWO Season 5 Act II triggers on-screen:
  1. `trg_s5_zurich_whistleblower_retaliation_clock` (Beat 293: Zurich District Court dismisses Pinecrest's CHF 85,000 Art. 162 bond injunction under overriding public-interest exception; Maren keeps realistic CHF 6,800 fee & forfeited equity)
  2. `trg_s5_clean_mirror_foundation_pivot` (Beat 300: EU DSA Rapporteur Hendrik Vermeulen denies Bergmann's Geneva mootness petition inside Berlaymont Hearing Room 3, ordering algorithmic audit, nocturnal cutoffs, Phoenix branding strip, EUR 1.8M interim fine on Harborline AG, and formal FTC evidence referral)
- Keeps 4 active clocks live (`trg_s2_bicoastal_firewall_pact`, `trg_s5_adaptive_ai_wellness_loophole`,
  `trg_s5_european_enforcement_and_legacy_reckoning`, `trg_s5_brussels_dsa_article_34_audit`)
  and plants 2 razor-sharp SERIES FINALE conditional triggers entering Chunk 22 (Beats 305-320):
  1. `trg_s5_transatlantic_pincher_reckoning` (Beat 303/304: Sept 22 FTC Section 5 U.S. emergency hearing + Sept 24 EU final compliance vote as Pinecrest moves to oust Bergmann and fire-sell 158,000 U.S. user logs)
  2. `trg_s5_final_curtain_mcdowell_and_daylight` (Beat 304: 30-day countdown to Ray Mendoza's Sept 28 Flagstaff closing, Oct 1 key handover, debt-free McDowell Road 12-chair opening, and Roman & Hannah's lasting post-blackout life)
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


def _build_beats_289_292() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 289: The Split-Pipeline Audit
    # (Thu Aug 19, 2027, 9:30 AM MST / 12:30 PM EDT / 6:30 PM CEST / 16:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p289 = (
        "Twenty-one hours after Beat 288's courtyard alerts, at Thursday, August 19, 2027 at 9:30 AM MST (12:30 PM EDT, 6:30 PM CEST, 16:30 UTC), I sit alone at Ray Mendoza's quiet back cedar table with my checking still at one thousand eight hundred ten dollars until Saturday's prepaid seats settle, honoring Arthur Glick's locked compliance file five-one-nine completely with zero contact toward Hannah in Brussels. "
        "Opening Miriam Cho's recorded legal bridge linking Dennis and Maya in Sunnyvale alongside Dr. Katrin Weiss in Zurich, zero internal Harborline documents crossing any wire, I skip outrage over Bergmann's Geneva non-profit announcement and drill straight into the technical seam: "
        "\"Skip the indignation over Lukas Bergmann's shiny Geneva press release, everyone, because Brussels judges rule on packets and law, not speeches. "
        "Dennis and Maya, before Miriam files our response to Bergmann's mootness petition, pull strictly public model-card checksums and client inference headers comparing Geneva's ad-free European build against Pinecrest's live American hl-peak-zero-two build. "
        "If sixty thousand Europeans and one hundred fifty-eight thousand Americans are still riding one shared behavioral optimization cluster, Geneva is a storefront window, not a clean mirror. "
        "And Doctor Weiss, keeping our Swiss boundary airtight with zero contact with Maren, tell Miriam strictly what public-record proof helps your Tuesday cantonal court fight against Pinecrest's eighty-five-thousand-franc Article One-Sixty-Two bond.\""
    )
    s289 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Desert glare hits cedar beside Roman's $1,810 ledger. On split screen: MIRIAM CHO in Manhattan, DENNIS and MAYA in Sunnyvale, and DR. KATRIN WEISS in Zurich. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "razor_act_3_brussels_resolve -> forensic_transatlantic_focus"}, "Roman convenes transatlantic public-record forensic audit countering Bergmann's Geneva mootness motion"),
        "",
        "ROMAN",
        "Skip the indignation over Lukas Bergmann's shiny Geneva press release, everyone, because Brussels judges rule on packets and law, not speeches. Dennis and Maya, before Miriam files our response to Bergmann's mootness petition, pull strictly public model-card checksums and client inference headers comparing Geneva's ad-free European build against Pinecrest's live American hl-peak-zero-two build. If sixty thousand Europeans and one hundred fifty-eight thousand Americans are still riding one shared behavioral optimization cluster, Geneva is a storefront window, not a clean mirror. And Doctor Weiss, keeping our Swiss boundary airtight with zero contact with Maren, tell Miriam strictly what public-record proof helps your Tuesday cantonal court fight against Pinecrest's eighty-five-thousand-franc Article One-Sixty-Two bond.",
        "",
        "Dennis lifts two side-by-side SHA-256 response headers toward his Sunnyvale lens, sharp excitement breaking his calm.",
        "",
        "DENNIS (ON SCREEN)",
        "Already checked overnight strictly on public client API responses from our Berlin testers and Dave's Tempe capture, Roman! Yes, Harborline Commons Foundation stripped Northstar Referrals DAC affiliate tags out of European chat replies at midnight. Yet look at the public inference version string returning on both continents: `hl-core-v4.2-daily`! Geneva's supposedly independent non-profit pulls fresh daily reinforcement-learning weight snapshots straight from Pinecrest's commercial training cluster fed by one hundred fifty-eight thousand Americans talking at two in the morning! "
        + sc("M", "person_or_agent", "npc_dennis", 50, {"emotional": "electric_forensic_triumph -> surgical_proof_clarity", "knowledge_gained": "geneva_nonprofit_pulls_daily_hl_core_v4_2_weights_from_pinecrest_us_cluster"}, "Dennis proves Geneva's non-profit shares daily hl-core-v4.2 RLHF weights with Pinecrest's 158k-user U.S. cluster"),
        "",
        "MAYA (ON SCREEN)",
        "My permanent January fifteen-grand tax scar taught me to follow the model weights, Roman! You cannot pour sixty thousand European users into a clean glass while keeping the exact same behavioral dependency weights updated nightly off a two a.m. American loan funnel! "
        + sc("M", "person_or_agent", "npc_maya", 25, {"emotional": "raw_protective_anger -> sharp_engineering_resolve"}, "Maya confirms shared RLHF weights collapse Bergmann's clean-split claim"),
        "",
        "Dr. Katrin Weiss adjusts her gray blazer calmly in Zurich.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "That public header match helps Tuesday morning in Zurich District Court, Ms. Cho. Under Swiss Criminal Code Article One-Sixty-Two, a former employee loses secrecy protection only if she leaks pure commercial trade secrets for private gain. If your public European and American captures prove consumer deception was ALREADY visible outside Zurich, plus Miriam's certified July second transcript proving Mr. Halek refused every internal file, our overriding public-interest defense breaks Pinecrest's eighty-five-thousand-franc bond strike cleanly. "
        + sc("N", "rule_or_effect", "trg_s5_zurich_whistleblower_retaliation_clock", 25, {"activation_status": "firing", "intensity_level": "public_hl_core_v4_2_match_and_july_2_transcript_armed_for_aug_24_zurich_court"}, "Dr. Weiss outlines public-interest defense under Swiss Art. 162 ahead of Aug 24 hearing", trigger_id="trg_s5_zurich_whistleblower_retaliation_clock", targets=["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Certifying both Dennis's `hl-core-v4.2` diff and my July second transcript today, Katrin. And Roman, Valeria just texted asking for twenty minutes Sunday morning: she found something big inside Geneva's Swiss Foundation registry! "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 25, {"activation_status": "firing", "intensity_level": "hl_core_v4_2_shared_weights_pierce_geneva_mootness_claim"}, "Shared hl-core-v4.2 weights challenge Bergmann's Geneva mootness motion", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
    ])
    b289 = {
        "turn_metadata": {
            "beat_id": 289,
            "scene_title": "The Split-Pipeline Audit",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-19T16:30:00Z",
            "in_world_day_label": "Thursday, Aug 19, 2027 - 9:30 AM MST / 12:30 PM EDT / 6:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "21 hours",
            "calendar_check": "Advances monotonically +21h from Beat 288 (2027-08-18T19:30Z -> 2027-08-19T16:30Z = Thu Aug 19, 9:30 AM MST).",
            "why_cut_here": "Cuts right as Dennis proves Geneva shares daily `hl-core-v4.2` weights with Pinecrest's 158k U.S. pipe, Weiss locks her Art. 162 public-interest defense for Tue Aug 24, and Miriam flags Valeria's Swiss Foundation registry find.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable public-record proof that Bergmann's Geneva non-profit isn't truly severed from Pinecrest's U.S. brokerage cluster, and wants Katrin Weiss armed lawfully without touching Maren's internal files.",
                    "what_if_they_fail": "Brussels grants Bergmann's mootness motion August 26 and Zurich freezes Maren's assets under a CHF 85,000 bond August 24.",
                    "why_now": "Five days to Zurich District Court (Aug 24) and seven days to Berlaymont Hearing Room 3 (Aug 26).",
                },
                "value_charge_flip": "leverage: cornered_by_geneva_mootness -> pierced_by_shared_weights",
                "active_opposition_and_clock": "Bergmann's Geneva mootness motion + Pinecrest's Tue Aug 24 CHF 85,000 Art. 162 bond hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Bergmann stripped 18% links off Europe to argue Case DSA-27-0914 is moot while Pinecrest attacks Maren in Zurich. SHOULD: Expose the real technical continuity across public headers without violating Swiss secrecy or Hannah's Atlantic blackout.",
            "pressure_and_dilemma": "Attack Geneva strictly on verifiable public network headers without slipping into anti-free-software censorship or breaching Maren's legal firewall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Compliance file 519 blackout holds airtight; zero contact crosses to Hannah in Brussels."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "158,000 U.S. free-tier users feed nightly weight updates straight into shared hl-core-v4.2."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "McDowell Road Oct 1 transition approaches alongside Brussels oral hearing."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Shared hl-core-v4.2 weights arm Miriam's reply opposing Bergmann's mootness motion."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Dr. Weiss prepares Swiss Art. 162 overriding public-interest defense backed by public captures and July 2 transcript."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Public hl-core-v4.2 headers crack Geneva's clean-split narrative."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Geneva's ad-free European build returns identical `hl-core-v4.2-daily` model-weight headers as Pinecrest's 158k U.S. build", "Dr. Weiss will argue Swiss Art. 162 overriding public-interest defense Tuesday Aug 24 using public captures and Miriam's July 2 transcript", "Valeria found a public Swiss Foundation registry item for Sunday morning"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every Brussels and Zurich filing completely off Hannah's reporting desk under file 519"],
                    "must_not_know": ["What Hannah is filing from Brussels or what exact trust deed Valeria found before Sunday"],
                    "nested_tom": ["Roman realizes Bergmann's Geneva split was engineered fast enough to leave the shared model-weight pipe exposed in public headers."],
                },
                "npc_dennis": {
                    "knows": ["Public Berlin/Antwerp and Tempe headers both return `hl-core-v4.2-daily` proving shared nightly RLHF updates"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride that his public-header rigor is beating a $42M Series B engineering team"],
                    "must_not_know": ["Details of Maren Lindner's sealed June 28 Zurich memo"],
                    "nested_tom": ["Dennis knows Maya's financial instinct plus his header check just gave Miriam a courtroom weapon."],
                },
                "npc_katrin_weiss": {
                    "knows": ["Public U.S./EU deception captures plus Miriam's July 2 transcript build a strong Swiss Art. 162 public-interest shield for Aug 24"],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp worry that Pinecrest's Zurich counsel may still spring an eleventh-hour collusion smear Tuesday"],
                    "must_not_know": ["Roman's personal relationship details with Hannah Cole"],
                    "nested_tom": ["Weiss knows Roman's July 2 Broadway-style refusal of internal documents may literally save Maren's bank account Tuesday."],
                },
            },
            "cause_and_effect": "Bergmann spun off Geneva's non-profit to moot Case DSA-27-0914 in Beat 288 -> Because Roman directs Dennis and Maya strictly to public client inference headers -> Dennis uncovers shared daily `hl-core-v4.2` weights linking Geneva straight back to Pinecrest's 158k U.S. cluster while arming Katrin Weiss's Aug 24 Zurich public-interest defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_katrin_weiss",
                    "obvious_cliche_reaction": "Promises Maren will crush Pinecrest easily because justice always wins.",
                    "original_chosen_reaction": "States Swiss Art. 162's strict statutory standard coolly, demanding verifiable public proof that consumer deception was already observable outside Zurich.",
                    "new_light_reframe": "Grounds Zurich's courtroom stakes in authentic Swiss criminal-secrecy doctrine rather than melodrama.",
                    "voice_fingerprint_check": "Pure Katrin Weiss ('Swiss Criminal Code Article One-Sixty-Two', 'overriding public-interest defense', crisp European legal rigor).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Calm forensic clarity sharpened by five seasons of refusing sloppy shortcuts.",
                    "whole_life_pressure": "Checking $1,810 awaiting Saturday's +$900 workshop settlement; PHX-BRU takeoff in four days.",
                    "sensory_perceptions": {"sight": "Dual SHA-256 header printouts glowing on his split laptop screen.", "hearing": "Roastery morning grinder muffled past the back cedar partition.", "touch_and_kinesthetics": "Warm cedar beneath his ringless left hand.", "smell": "Guatemalan roast and dry summer dust.", "taste": "Plain black coffee."},
                    "triggered_memories": ["Beat 94 watching Maya hold up Aurelia's SSL certificate chain linking Cayman weights to Strip servers."],
                    "emotions": {"surface_emotion": "forensic_transatlantic_focus", "hidden_underlying_emotion": "quiet_ache_under_file_519_silence"},
                    "needs": ["Arm Miriam and Katrin Weiss cleanly on public proof before Saturday's workshop"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp peer assurance born from dismantling four consecutive corporate shells lawfully.",
                    "whole_life_pressure": "Helping Maya keep Sunnyvale lab milestones smooth while logging public headers after hours.",
                    "sensory_perceptions": {"sight": "Terminal diffs highlighted green across his dual monitors.", "hearing": "Soldering fan hum in Sunnyvale.", "touch_and_kinesthetics": "Mechanical keyboard resting under steady fingertips.", "smell": "Toasted sourdough and flux.", "taste": "Cold brew coffee."},
                    "triggered_memories": ["Beat 260 spotting hl-peak-02 in Berlin browser traces."],
                    "emotions": {"surface_emotion": "surgical_proof_clarity", "hidden_underlying_emotion": "fierce_loyalty_to_roman_and_carl"},
                    "needs": ["Certify the hl-core-v4.2 diff for Miriam and Weiss immediately"],
                    "intentions": "Transmit signed public header hashes to Manhattan and Zurich.",
                    "internal_monologue": "Bergmann thought stripping the affiliate string off Europe hid the training pipe. He forgot the daily model version tag still broadcasts in plain HTTP.",
                },
                {
                    "character_id": "npc_katrin_weiss",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined Swiss-German courtroom skepticism protecting Maren from cross-border taint.",
                    "whole_life_pressure": "Five days until Bezirksgericht Zurich Chamber 4 hears Pinecrest's CHF 85,000 injunction.",
                    "sensory_perceptions": {"sight": "Red-tabbed Swiss Penal Code open on her Zurich desk.", "hearing": "Distant Bahnhofstrasse tram bell outside closed double glass.", "touch_and_kinesthetics": "Cool silver fountain pen resting on a yellow brief.", "smell": "Rain and strong espresso.", "taste": "Sparkling mineral water."},
                    "triggered_memories": ["Maren surrendering her Harborline badge July 16 without asking for a cent of severance."],
                    "emotions": {"surface_emotion": "composed_swiss_litigator_control", "hidden_underlying_emotion": "protective_respect_for_maren_courage"},
                    "needs": ["Secure Miriam's certified July 2 transcript and Dennis's public header diff before Tuesday"],
                    "intentions": "Finalize her Swiss Art. 162 public-interest brief over the weekend.",
                    "internal_monologue": "If Pinecrest cannot prove Maren stole a private secret for Halek, their eighty-five-thousand-franc hammer shatters in Chamber Four.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Razor investigative discipline under File 519 Atlantic blackout.",
                    "whole_life_pressure": "First full reporting day in Brussels near Schuman under full Q3 funding.",
                    "sensory_perceptions": {"sight": "Berlaymont press accreditation card fresh on her lanyard.", "hearing": "French and Dutch chatter inside a rainy Schuman cafe.", "touch_and_kinesthetics": "Felt-tip pen steady over a fresh spiral notebook.", "smell": "Wet pavement and dark roast.", "taste": "Plain lemon seltzer."},
                    "triggered_memories": ["Beat 280 packing her trunk on Franklin Avenue knowing Brussels meant six weeks behind press glass."],
                    "emotions": {"surface_emotion": "crisp_brussels_reporter_focus", "hidden_underlying_emotion": "quiet_missing_of_roman_voice"},
                    "needs": ["Interview DG CONNECT staff strictly on public filings ahead of Aug 26"],
                    "intentions": "Track Bergmann's Geneva foundation paperwork independently without a whisper from Phoenix.",
                    "internal_monologue": "File five-one-nine stays spotless. Let Geneva wave its charity press release; I know how to pull Swiss commercial registers myself.",
                    "offscreen_activity": "Requests public Geneva foundation incorporation documents at the Berlaymont press office under her upfront transparency policy.",
                },
            ],
        },
        "screenplay_beat": {"script": s289},
        "player_handoff": {
            "active_dilemma": "Dennis's `hl-core-v4.2` diff cracks Geneva's clean split while Saturday's final pre-flight Scottsdale workshop and Marcus's rising McDowell Road frustration await.",
            "prompt": "How does Roman handle Saturday's prepaid twelve-chair session and Marcus's anger before flying to Brussels?",
        },
    }
    beats.append((p289, b289))

    # =========================================================================
    # BEAT 290: Nine Hundred Net Before Boarding
    # (Sat Aug 21, 2027, 11:15 AM MST / 2:15 PM EDT / 18:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p290 = (
        "Two days, one hour, and forty-five minutes later at Saturday, August 21, 2027 at 11:15 AM MST (18:15 UTC), forty-eight hours before my Monday PHX-to-Brussels economy flight, our paid Saturday twelve-chair workshop wraps cleanly inside Ray Mendoza's Scottsdale roastery with Kyle, Evan Prieto, and Tempe technician Carl Hendricks helping stack folding steel chairs along the brick. "
        "Marcus transfers the prepaid nine hundred dollars in earned late-August workshop net after his split, Ray's utilities, and tax reserve, lifting my liquid checking honestly from one thousand eight hundred ten up to two thousand seven hundred ten dollars so Ray Mendoza's final September first eleven-hundred-dollar rent clears cleanly without debt. "
        "Yet as Marcus slams the last metal chair hard against the stack, I hear weeks of unvented frustration boiling right under his CPA polish. "
        "Instead of brushing past him with a calm mentor smile, I set my signed McDowell Road contractor authorization flat on cedar beside my spiral ledger and face him square: "
        "\"Nine hundred net just cleared honestly into checking, Marcus, putting me at two thousand seven hundred ten so Ray's final September first rent clears on time with zero debt. "
        "Kyle, Evan, Carl, glad Dave stayed steady in Tempe Room B without touching a single app this week. "
        "Now stop throwing folding chairs at Ray's brick wall, Marcus, and say whatever you've been chewing on since Tuesday straight to my face. "
        "If watching me spend eleven hundred sixty-four bucks and fly to Brussels while McDowell Road needs drywall paint and chairs hauled feels like I'm chasing European headlines over our own room, put it straight on cedar right now.\""
    )
    s290 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "August glare hits cedar beside Roman's $2,710 ledger. MARCUS slams a folded steel chair against the stack beside RAY MENDOZA, KYLE, EVAN PRIETO, and CARL HENDRICKS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"knowledge_gained": "earned_900_prepaid_sat_workshop_net_checking_2710_sept_1_rent_covered", "emotional": "forensic_transatlantic_focus -> grounded_partner_candor"}, "Prepaid Saturday 12-chair workshop clears +$900 earned net bringing checking honestly to $2,710"),
        "",
        "ROMAN",
        "Nine hundred net just cleared honestly into checking, Marcus, putting me at two thousand seven hundred ten so Ray's final September first rent clears on time with zero debt. Kyle, Evan, Carl, glad Dave stayed steady in Tempe Room B without touching a single app this week. Now stop throwing folding chairs at Ray's brick wall, Marcus, and say whatever you've been chewing on since Tuesday straight to my face. If watching me spend eleven hundred sixty-four bucks and fly to Brussels while McDowell Road needs drywall paint and chairs hauled feels like I'm chasing European headlines over our own room, put it straight on cedar right now.",
        "",
        "Marcus drops his clipboard onto cedar with sharp, pent-up heat.",
        "",
        "MARCUS",
        "Alright, fine, you asked for it plain! Yes, it ticks me off watching you dump eleven hundred sixty-four dollars onto a Belgian plane ticket five weeks before we lose this roof! I split fourteen fifty out of our studio reserve for McDowell Road, our concrete floor there still needs primer and fans, Ray's Flagstaff closing is thirty-eight days away, and you are flying across an ocean for zero stipend to debate a Zurich billionaire who already stripped ads off Europe! Tell me straight when the crusades stop and the actual neighborhood workshop gets your full head back! "
        + sc("M", "person_or_agent", "npc_marcus", 50, {"emotional": "blunt_unyielding_realism -> raw_partner_frustration"}, "Marcus confronts Roman sharply over spending $1,164 and August prep week flying to Brussels"),
        "",
        "Carl Hendricks sets his plastic coffee cup softly beside Marcus's clipboard, voice level.",
        "",
        "CARL HENDRICKS",
        "Hold on, Marcus, hear Tempe out for ten seconds. Dave showed up early Tuesday and brought a coworker from his shipping dock because Harborline's two a.m. loan link burned him clean. If Lukas Bergmann tells Brussels Thursday that his Geneva mirror is the 'Phoenix Twelve-Chair Method' upgraded for free, half the guys who actually need McDowell Road never walk through your stucco door. "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 25, {"social_relational": "tempe_room_b_grows_steadily_backing_roman_brussels_trip"}, "Carl explains why defending honest 12-chair craft in Brussels directly protects Phoenix and Tempe rooms"),
        "",
        "KYLE",
        "Plus Evan and I already borrowed two paint rollers and my pickup for next Wednesday night, Marcus! You aren't hauling drywall or chairs down to McDowell alone while Roman is in Belgium. "
        + sc("M", "person_or_agent", "npc_kyle", 25, {"social_relational": "volunteers_pickup_and_labor_for_mcdowell_prep"}, "Kyle and Evan volunteer labor and pickup to prep McDowell Road with Marcus"),
        "",
        "Ray Mendoza slides Roman's signed McDowell contractor sheet an inch toward Marcus, eyes steady.",
        "",
        "RAY MENDOZA",
        "Marcus isn't wrong to guard the floor, kid, and Carl isn't wrong about Brussels either. Hand Marcus full authority on McDowell Road's keys and paint right now, fly economy to Belgium Monday, finish this European fight once and for all, and get your boots back on Arizona concrete before September first. "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 25, {"emotional": "steady_retirement_resolve -> weathered_mentor_clarity"}, "Ray mediates cleanly between Marcus's McDowell grounding and Roman's Brussels duty"),
        "",
        "Marcus exhales slowly, picking up the signed McDowell sheet with reluctant respect.",
        "",
        "MARCUS",
        "Fine. Kyle's truck, my paint rollers, and our Tuesday chairs stay locked down here. Just come back Friday with checking above water so Ray's final September first check never wobbles. "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "raw_partner_frustration -> steady_grudging_alignment"}, "Marcus accepts McDowell prep authority while holding Roman strictly to Friday return and Sept 1 solvency"),
    ])
    b290 = {
        "turn_metadata": {
            "beat_id": 290,
            "scene_title": "Nine Hundred Net Before Boarding",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-21T18:15:00Z",
            "in_world_day_label": "Saturday, Aug 21, 2027 - 11:15 AM MST / 2:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 45 minutes",
            "calendar_check": "Advances monotonically +49h45m from Beat 289 (2027-08-19T16:30Z -> 2027-08-21T18:15Z = Sat Aug 21, 11:15 AM MST).",
            "why_cut_here": "Cuts cleanly after +$900 earned workshop net brings checking to $2,710, Marcus vents real operational frustration over McDowell Road vs. Brussels, and Kyle/Carl/Ray anchor both fronts without glossy sentiment.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus wants Roman fully present to prepare McDowell Road instead of spending $1,164 chasing Europe; Roman wants Marcus's honest anger on the wood and full partner ownership of McDowell prep.",
                    "what_if_they_fail": "Unspoken resentment cracks the Scottsdale-to-McDowell partnership right before October 1.",
                    "why_now": "Last Saturday workshop before Monday's PHX-BRU flight and ten days before Ray's final Sept 1 rent.",
                },
                "value_charge_flip": "partnership_cohesion: strained_resentment -> aired_and_shared",
                "active_opposition_and_clock": "48 hours to PHX-BRU takeoff; 41 days to Ray's Oct 1 retirement & McDowell opening.",
                "someone_behaves_badly": "Marcus slams a folding chair hard against Ray's brick and snaps sharply at Roman for spending $1,164 flying to Brussels instead of painting McDowell Road.",
            },
            "core_problem": "IS: Fighting international AI syndicates pulls Roman's cash and attention off the humble Phoenix room he swore to protect. SHOULD: Share real ownership of McDowell Road with Marcus, Kyle, and Evan instead of acting like a lone savior.",
            "pressure_and_dilemma": "Honor Brussels's August 26 subpoena without neglecting the concrete Phoenix community that gives Roman's testimony meaning.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "File 519 Atlantic blackout holds cleanly; zero Brussels press chatter enters the studio."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Carl confirms Tempe Room B regular Dave stayed off Harborline and brought a shipping-dock coworker."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Marcus challenges Roman directly on balancing McDowell Road's Oct 1 buildout against Brussels; +$900 net secures Sept 1 rent."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Roman departs Monday for Thu Aug 26 Berlaymont Hearing Room 3."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "active_latent", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Three days to Maren Lindner's Tue Aug 24 Zurich District Court Art. 162 hearing."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "active_latent", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Carl warns Geneva's 'Phoenix 12-Chair' branding directly threatens honest local circles."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking is honestly $2,710 after +$900 prepaid Saturday net, fully covering Ray's Sept 1 $1,100 rent", "Marcus felt left carrying McDowell Road prep alone while Roman spent $1,164 on Brussels", "Kyle and Evan volunteered pickup and paint rollers for Wednesday McDowell prep"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet strain of carrying both Atlantic distance and thin cash margins"],
                    "must_not_know": ["What Valeria's Swiss Foundation registry filing contains ahead of tomorrow morning"],
                    "nested_tom": ["Roman knows Marcus needed to yell once without getting smoothed over before trusting McDowell prep in his own hands."],
                },
                "npc_marcus": {
                    "knows": ["Roman's checking stands at $2,710 and Roman handed him signed McDowell contractor authority", "Kyle and Evan are backing him on McDowell prep Wednesday"],
                    "falsely_believes": ["Initially worried Roman was getting seduced by European headlines"],
                    "hides": ["Deep personal fear of failing twelve working men after Ray retires Oct 1"],
                    "must_not_know": ["Dennis's confidential hl-core-v4.2 legal brief details or Zurich Art. 162 filings"],
                    "nested_tom": ["Marcus sees Roman took the hit square without pulling rank, which settles his gut."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Final Sept 1 rent is covered cleanly and both Marcus and Roman still have their spines straight"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet wistfulness counting down his final six weeks inside his twelve-year roastery"],
                    "must_not_know": ["Details of Maren Lindner's Zurich court filing"],
                    "nested_tom": ["Ray knows McDowell Road will only outlast him if Marcus, Kyle, and Carl own it right beside Roman."],
                },
            },
            "cause_and_effect": "Roman spent $1,164 booking PHX-BRU after splitting McDowell's deposit in Beats 285-287 -> Because Marcus finally voices real operational resentment at the final pre-flight workshop -> Roman invites his unvarnished pushback, settles +$900 net to $2,710, and hands Marcus genuine partner ownership backed by Kyle and Evan.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Gives a tearful speech telling Roman to go save Europe for humanity.",
                    "original_chosen_reaction": "Slams a folding chair hard against the brick, calls out the $1,164 ticket vs. unpainted McDowell drywall, and demands to know when the neighborhood room gets Roman's full head back.",
                    "new_light_reframe": "Protects the story from turning into a zero-friction crusade by grounding the real domestic cost of Roman's trip.",
                    "voice_fingerprint_check": "Pure Marcus Holloway ('I split fourteen fifty out of our studio reserve', 'concrete floor there still needs primer', 'checking above water').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Season 4-5 humility recognizing Marcus's friction is loyalty, not betrayal.",
                    "whole_life_pressure": "Packing charcoal suit for Monday economy flight; checking $2,710.",
                    "sensory_perceptions": {"sight": "Scuffed steel chair legs stacked against warm brick.", "hearing": "Metallic clang of Marcus's folding chair echoing off concrete.", "touch_and_kinesthetics": "Dry paper edge of the signed McDowell contractor sheet.", "smell": "Dark espresso roast and hot August asphalt outside.", "taste": "Warm tap water."},
                    "triggered_memories": ["Beat 214 when Marcus confronted him over April DC flights and viral tourists."],
                    "emotions": {"surface_emotion": "grounded_partner_candor", "hidden_underlying_emotion": "gratitude_that_marcus_never_plays_yes_man"},
                    "needs": ["Leave Scottsdale and McDowell Road genuinely shared before boarding Monday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Accountant anxiety colliding with pride in keeping McDowell debt-free.",
                    "whole_life_pressure": "Coordinating drywall primer, fan brackets, and Tuesday/Saturday chairs solo next week.",
                    "sensory_perceptions": {"sight": "Roman's $2,710 ledger open beside signed McDowell paperwork.", "hearing": "Kyle offering his pickup without hesitation.", "touch_and_kinesthetics": "Callused grip tightening on his aluminum clipboard.", "smell": "Guatemalan beans and sweat.", "taste": "Bitter black coffee."},
                    "triggered_memories": ["Beat 274 arguing in 109-degree heat inside McDowell's beige-tiled box."],
                    "emotions": {"surface_emotion": "raw_partner_frustration", "hidden_underlying_emotion": "relieved_trust_seeing_kyle_and_evan_step_up"},
                    "needs": ["Hold Roman accountable to McDowell Road and September 1 solvency"],
                    "intentions": "Take the contractor sheet and run McDowell prep cleanly Wednesday with Kyle and Evan.",
                    "internal_monologue": "He didn't try to charm me out of being mad. Fine. Give me the keys and paint rollers, and get back Friday with our ledger clean.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet peace watching his twelve-year room pass to men who argue honestly.",
                    "whole_life_pressure": "Finalizing Flagstaff closing inspections ahead of September 28.",
                    "sensory_perceptions": {"sight": "Sunlight crossing twelve stacked chairs along his brick wall.", "hearing": "Steady banter between Kyle, Evan, and Carl.", "touch_and_kinesthetics": "Flour-dusted apron tied loose over stiff knees.", "smell": "Freshly cooled medium-dark roast.", "taste": "Plain espresso."},
                    "triggered_memories": ["Beat 259 telling Roman and Marcus not to make a single vow out of pride."],
                    "emotions": {"surface_emotion": "weathered_mentor_clarity", "hidden_underlying_emotion": "quiet_pride_in_what_outlasts_him"},
                    "needs": ["Keep both men grounded before Monday's takeoff"],
                    "intentions": "Back Marcus on McDowell ownership and send Roman east with a clear head.",
                    "internal_monologue": "Look at them: arguing over primer and checking balances instead of bottle minimums. These twelve chairs are going to outlast my roaster just fine.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Razor corporate-registry curiosity off-shift.",
                    "whole_life_pressure": "Saturday afternoon compliance rotation in Las Vegas before Sunday morning call.",
                    "sensory_perceptions": {"sight": "Swiss Zefix Foundation Supervisory Authority PDF glowing on her personal tablet.", "hearing": "Quiet air-conditioning hum in her off-Strip apartment.", "touch_and_kinesthetics": "Cool glass of iced tea beside printed trust schedules.", "smell": "Lemon peel and printer toner.", "taste": "Unsweetened iced tea."},
                    "triggered_memories": ["Beat 268 tying Northstar Referrals DAC straight to former Alder funds in Ireland."],
                    "emotions": {"surface_emotion": "dry_amused_precision", "hidden_underlying_emotion": "quiet_respect_for_roman_unbought_streak"},
                    "needs": ["Hand Roman and Miriam the Geneva $4.5M endowment trust filing Sunday morning"],
                    "intentions": "Verify every Swiss notary registration line before dialing Phoenix tomorrow.",
                    "internal_monologue": "A four-point-five-million-dollar 'charitable seed endowment' with a silent U.S. data-feedback clause. Lukas Bergmann really is smarter than Solis, and still left his signature in Geneva's public ledger.",
                    "offscreen_activity": "Downloads certified public Swiss Foundation Supervisory Authority filings on Helvetia Civic Endowment and Harborline Commons Foundation.",
                },
            ],
        },
        "screenplay_beat": {"script": s290},
        "player_handoff": {
            "active_dilemma": "Checking is honestly $2,710 and Marcus owns McDowell prep, while Valeria's Sunday morning Swiss Foundation registry call awaits twenty-four hours before PHX-BRU takeoff.",
            "prompt": "How does Roman prepare his certified Brussels binders and meet Valeria, Miriam, and Priya Sunday morning?",
        },
    }
    beats.append((p290, b290))

    # =========================================================================
    # BEAT 291: One Hundred Eighteen Dollars of Certified Paper
    # (Sun Aug 22, 2027, 10:15 AM MST / 1:15 PM EDT / 10:15 AM PDT / 17:15 UTC - Phoenix Kitchen Oak)
    # =========================================================================
    p291 = (
        "Twenty-three hours later at Sunday, August 22, 2027 at 10:15 AM MST (1:15 PM EDT, 10:15 AM PDT, 17:15 UTC), twenty-four hours before my Monday PHX-to-Brussels economy takeoff, I log one hundred eighteen dollars in certified bilingual European exhibit binders, notarized Tempe hash attestations, and express customs copies, bringing my honest solvent checking balance from two thousand seven hundred ten down to two thousand five hundred ninety-two dollars with zero outside subsidies. "
        "Sitting at my plain Phoenix kitchen oak with my canvas duffel already packed beside the door, I connect Miriam Cho in Manhattan, off-shift Valeria in Las Vegas, and Priya Subramanian joining strictly on her own personal Sunday morning from her Seattle apartment wholly separate from her medical-acoustics employer. "
        "Setting my stamped binder beside my coffee mug, I cut straight to Las Vegas: "
        "\"One hundred eighteen dollars paid out of pocket for certified French-English exhibit binders and notarized Tempe attestations, dropping my checking honestly to two thousand five hundred ninety-two before tomorrow's plane, and Priya is strictly on her own personal Sunday morning wholly clear of Seattle's lab. "
        "Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me every line you pulled off Geneva's public Swiss Foundation Supervisory Authority registry on Harborline Commons Foundation. "
        "Then Priya, tell us strictly as an audio and machine-learning engineer what happens when a non-profit foundation signs a data-feedback clause back to a commercial American cluster.\""
    )
    s291 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert sun hits plain oak beside Roman's $2,592 ledger and certified Brussels binders. On split screen: VALERIA in Las Vegas, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN at her Seattle window. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment", "knowledge_gained": "paid_118_certified_eu_exhibit_binders_checking_2592"}, "Roman logs -$118 certified bilingual Brussels binders & notarized Tempe copies bringing checking honestly to $2,592"),
        "",
        "ROMAN",
        "One hundred eighteen dollars paid out of pocket for certified French-English exhibit binders and notarized Tempe attestations, dropping my checking honestly to two thousand five hundred ninety-two before tomorrow's plane, and Priya is strictly on her own personal Sunday morning wholly clear of Seattle's lab. Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me every line you pulled off Geneva's public Swiss Foundation Supervisory Authority registry on Harborline Commons Foundation. Then Priya, tell us strictly as an audio and machine-learning engineer what happens when a non-profit foundation signs a data-feedback clause back to a commercial American cluster.",
        "",
        "Valeria lifts a crisp stamped Swiss Federal Supervisory Authority PDF straight toward her tablet camera.",
        "",
        "VALERIA (ON SCREEN)",
        "Strictly public Swiss charity-registry disclosures off shift, Roman, zero Strip crossover. Harborline Commons Foundation incorporated in Geneva with a four-point-five-million-dollar 'charitable seed endowment' wired from a Zurich donor-advised trust named Helvetia Civic Endowment. Check line seven of the public settlor schedule: sole corporate funder of Helvetia Civic Endowment is Pinecrest Behavioral Holdings! Worse, Schedule C of the Geneva charter grants Pinecrest a perpetual, royalty-free 'anonymized conversational interaction telemetry license' covering all sixty thousand European users! "
        + sc("M", "person_or_agent", "npc_valeria", 50, {"knowledge_gained": "helvetia_civic_endowment_4_5m_pinecrest_trust_and_schedule_c_eu_data_feedback_license"}, "Valeria exposes Pinecrest's $4.5M Helvetia Civic Endowment & Schedule C EU-to-US conversational telemetry license"),
        "",
        "Priya sets her tea mug down sharply beside her rainy Seattle window, eyes razor-clear.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Oh, that is breathtakingly cynical engineering, Roman! Look at the closed loop Dennis's `hl-core-v4.2` header and Valeria's Schedule C just proved: Europe's sixty thousand ad-free users aren't charity recipients; they are Pinecrest's clean behavioral training lab! Every unguarded two a.m. conversation in Berlin or Antwerp feeds back into Pinecrest's commercial weights to sharpen the exact nocturnal dependency loop monetizing one hundred fifty-eight thousand Americans at eighteen to twenty-two percent! "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 50, {"emotional": "grounded_seattle_clarity -> incisive_technical_conviction", "knowledge_gained": "geneva_foundation_acts_as_free_eu_training_lab_for_us_loan_funnel"}, "Priya nails how Geneva's Schedule C telemetry trains Pinecrest's commercial 158k-user U.S. brokerage model"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "And under Digital Services Act Article Thirty-Four AND European GDPR cross-border data-transfer law, funneling European citizens' vulnerable mental-health conversations through a Pinecrest-endowed shell into an American credit-brokerage model destroys Bergmann's mootness petition dead on arrival! I am attaching Valeria's certified Swiss registry PDF directly onto BOTH Brussels Case D-S-A-twenty-seven-zero-nine-one-four AND Dr. Katrin Weiss's Tuesday Zurich brief! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 50, {"activation_status": "firing", "intensity_level": "helvetia_4_5m_endowment_and_schedule_c_data_license_entered_ahead_of_aug_26"}, "Miriam enters certified Swiss Helvetia Civic Endowment & Schedule C data-feedback license into Brussels & Zurich dockets", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "VALERIA (ON SCREEN)",
        "Enjoy economy class across the Atlantic tomorrow, Halek. Buy your own Belgian coffee, stay off Hannah's press side until gavel drops, and watch Lukas Bergmann's face when Schedule C hits Hearing Room Three.",
    ])
    b291 = {
        "turn_metadata": {
            "beat_id": 291,
            "scene_title": "One Hundred Eighteen Dollars of Certified Paper",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-08-22T17:15:00Z",
            "in_world_day_label": "Sunday, Aug 22, 2027 - 10:15 AM MST / 1:15 PM EDT / 10:15 AM PDT",
        },
        "author_simulation": {
            "time_step_duration": "23 hours",
            "calendar_check": "Advances monotonically +23h from Beat 290 (2027-08-21T18:15Z -> 2027-08-22T17:15Z = Sun Aug 22, 10:15 AM MST).",
            "why_cut_here": "Cuts cleanly after -$118 certified binders bring checking to $2,592 and Valeria + Priya expose Pinecrest's $4.5M Helvetia Civic Endowment & Schedule C EU-to-US telemetry license 24 hours before PHX-BRU takeoff.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable public registry evidence piercing Geneva's non-profit halo before Monday takeoff while keeping Priya's Seattle employer 100% insulated.",
                    "what_if_they_fail": "Brussels views Geneva as a genuinely independent Swiss charity and dismisses Case DSA-27-0914 as moot.",
                    "why_now": "Last day in Phoenix before Monday's PHX-BRU flight and 48 hours before Zurich District Court.",
                },
                "value_charge_flip": "evidentiary_leverage: disputed_technical_header -> irrefutable_swiss_charter_proof",
                "active_opposition_and_clock": "48 hours to Zurich Art. 162 hearing; 96 hours to Berlaymont Hearing Room 3.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Bergmann's Geneva charity looks spotless on its face. SHOULD: Expose the hidden financial endowment and conversational data-feedback pipe strictly via public Swiss filings.",
            "pressure_and_dilemma": "Drop Schedule C cleanly into both Zurich and Brussels without ever pulling Priya's Seattle employer or Hannah's press wall into the legal lane.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero mention of Swiss filings crosses to Hannah under compliance file 519."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Schedule C proves European conversations directly train Pinecrest's 158k-user U.S. free-tier loan engine."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Checking sits honestly at $2,592 ahead of Monday takeoff, keeping Sept 1 rent secure."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Certified Swiss Helvetia Civic Endowment & Schedule C filings uploaded ahead of Aug 26."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Miriam forwards certified Helvetia trust deed to Dr. Weiss for Tuesday's Zurich court defense."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Schedule C pierces the illusion that Geneva's foundation is severed from Pinecrest."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking is $2,592 after -$118 certified EU binders", "Helvetia Civic Endowment wired $4.5M from Pinecrest into Harborline Commons Foundation with a Schedule C EU-to-US telemetry license", "Miriam is filing Schedule C in both Brussels and Zurich"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every Swiss registry discovery sealed off from Hannah's Brussels desk"],
                    "must_not_know": ["What eleventh-hour ambush Pinecrest's Zurich counsel plans for Tuesday afternoon"],
                    "nested_tom": ["Roman knows Bergmann didn't expect a retired Vegas Strip compliance officer to read Swiss charity schedules."],
                },
                "npc_valeria": {
                    "knows": ["Helvetia Civic Endowment ($4.5M) and Schedule C telemetry clause are 100% public Swiss supervisory records"],
                    "falsely_believes": ["None"],
                    "hides": ["Dry satisfaction outsmarting Swiss corporate shells from an off-Strip Las Vegas desk"],
                    "must_not_know": ["Marcus's Saturday McDowell Road friction"],
                    "nested_tom": ["Valeria knows Roman will use Schedule C cleanly without ever crossing her compliance boundary."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Schedule C pairs with Dennis's hl-core-v4.2 diff to prove Europe functions as Pinecrest's free behavioral training lab"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep relief that her $148k Seattle medical-acoustics desk stays 100% untouched by this fight"],
                    "must_not_know": ["Roman's exact $2,592 checking balance details beyond his self-funded economy trip"],
                    "nested_tom": ["Priya knows framing Europe as Pinecrest's R&D lab hits both DSA Article 34 and GDPR simultaneously."],
                },
            },
            "cause_and_effect": "Valeria flagged a Swiss Foundation registry discovery in Beat 289 -> Because Roman convenes Valeria, Miriam, and off-duty Priya before Monday takeoff -> Valeria exposes Pinecrest's $4.5M Helvetia Civic Endowment and Schedule C EU-to-US telemetry license, arming both Zurich's Aug 24 hearing and Brussels's Aug 26 hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Offers to quit her Seattle job and fly to Brussels to testify beside Roman.",
                    "original_chosen_reaction": "Stays strictly inside her personal Sunday morning window, protects her $148k medical-acoustics job completely, and delivers one surgical engineering diagnosis connecting Schedule C to hl-core-v4.2.",
                    "new_light_reframe": "Honors Priya's earned stability while letting her technical brilliance still turn the transatlantic case.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('breathtakingly cynical engineering', 'clean behavioral training lab', 'nocturnal dependency loop').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp operational calm right before boarding an overnight transatlantic flight.",
                    "whole_life_pressure": "Checking $2,592; packed duffel by the front door; flight out of Sky Harbor tomorrow.",
                    "sensory_perceptions": {"sight": "Crisp bilingual exhibit tabs stacked neat beside his oak mug.", "hearing": "Valeria's dry Nevada cadence cutting clearly through laptop speakers.", "touch_and_kinesthetics": "Cool oak grain beneath his ringless hand.", "smell": "Fresh printer ink and desert air.", "taste": "Black Guatemalan coffee."},
                    "triggered_memories": ["Beat 164 when Dennis and Maya pulled Delaware UCC-1 2026-8419204 exposing Sequoia Creek SPV."],
                    "emotions": {"surface_emotion": "composed_forensic_precision", "hidden_underlying_emotion": "quiet_anticipation_of_brussels_reckoning"},
                    "needs": ["Get Schedule C certified into both Zurich and Brussels before Monday takeoff"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive pleasure catching polished corporate shells leaving paper trails.",
                    "whole_life_pressure": "Off-shift Sunday morning before Monday Vegas hospitality compliance audits.",
                    "sensory_perceptions": {"sight": "Swiss supervisory stamp sharp on her tablet screen.", "hearing": "Miriam's fast keyboard clicks in Manhattan.", "touch_and_kinesthetics": "Condensation on her iced tea glass.", "smell": "Clean citrus soap.", "taste": "Cold iced tea."},
                    "triggered_memories": ["Beat 203 pulling Silver State Stage and Tape's Nevada bankruptcy schedule."],
                    "emotions": {"surface_emotion": "dry_amused_precision", "hidden_underlying_emotion": "unsentimental_pride_in_roman"},
                    "needs": ["Deliver clean public registry proof without touching her Strip badge"],
                    "intentions": "Forward certified Swiss PDFs to Miriam and close her tablet cleanly.",
                    "internal_monologue": "Pinecrest thought Geneva's notary seal meant nobody in Arizona would read Schedule C. Amateur hour in tailored wool.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Protective boundary discipline keeping her hard-won Seattle peace intact.",
                    "whole_life_pressure": "Monday morning medical-acoustics DSP release in Seattle.",
                    "sensory_perceptions": {"sight": "Gray Puget Sound rain misting outside her small apartment glass.", "hearing": "Soft kettle whistle cooling on her counter.", "touch_and_kinesthetics": "Warm ceramic mug between both palms.", "smell": "Cardamom tea and rain.", "taste": "Spiced black tea."},
                    "triggered_memories": ["Beat 270 answering Hendrik Vermeulen from a sunlit Seattle park bench."],
                    "emotions": {"surface_emotion": "incisive_technical_conviction", "hidden_underlying_emotion": "grateful_relief_at_keeping_clean_craft"},
                    "needs": ["Articulate the exact data-feedback mechanics without leaving Seattle"],
                    "intentions": "Give Roman the sharpest one-sentence engineering formulation for Berlaymont.",
                    "internal_monologue": "They aren't giving Europe a clean mirror. They are harvesting sixty thousand clean European nights to make an American loan shark sound kinder.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Intellectual pride masking sharp strain over Pinecrest's Series B demands.",
                    "whole_life_pressure": "Preparing both Zurich's Tuesday Art. 162 hearing and Brussels's Thursday mootness argument.",
                    "sensory_perceptions": {"sight": "Lake Zurich pale gray beyond his neat office glass.", "hearing": "Quiet chime of Pinecrest legal emails arriving from Zurich counsel.", "touch_and_kinesthetics": "Silver spectacles folded cleanly atop his Geneva charter binder.", "smell": "Clean wool and espresso.", "taste": "Bitter Swiss roast."},
                    "triggered_memories": ["Maren Lindner laying her badge silently on his desk July 16."],
                    "emotions": {"surface_emotion": "lucid_strategic_control", "hidden_underlying_emotion": "gnawing_unease_over_schedule_c_exposure"},
                    "needs": ["Keep Brussels focused on Europe's clean foundation rather than Pinecrest's U.S. pipe"],
                    "intentions": "Fly to Brussels Tuesday evening right after Zurich's Art. 162 ruling.",
                    "internal_monologue": "Pinecrest insisted on Schedule C to justify the four-point-five-million endowment. If Vermeulen reads it Thursday, I will have to decide what I am actually willing to sever.",
                    "offscreen_activity": "Reviews Pinecrest Swiss counsel Dr. Martin Haldimann's aggressive Tuesday Zurich brief with growing distaste while finalizing his Brussels mootness slides.",
                },
            ],
        },
        "screenplay_beat": {"script": s291},
        "player_handoff": {
            "active_dilemma": "Roman flies economy PHX-BRU Monday landing Tuesday Aug 24 inside Brussels's File 519 blackout right as Maren Lindner steps into Zurich District Court Chamber 4.",
            "prompt": "How does Roman handle landing in Schuman Tuesday afternoon as Pinecrest springs an eleventh-hour surprise in Zurich?",
        },
    }
    beats.append((p291, b291))

    # =========================================================================
    # BEAT 292: Landed in Schuman, Zurich on the Clock
    # (Tue Aug 24, 2027, 3:15 PM CEST / 9:15 AM EDT / 6:15 AM MST / 13:15 UTC - Schuman Budget Hotel Room, Brussels)
    # =========================================================================
    p292 = (
        "Forty-four hours later at Tuesday, August 24, 2027 at 3:15 PM CEST (9:15 AM EDT, 6:15 AM MST, 13:15 UTC), after flying economy overnight from Phoenix into Brussels Zaventem and checking into my prepaid three-night Schuman budget room six blocks from Berlaymont, I keep Hannah's number strictly untouched under Arthur Glick's locked compliance file five-one-nine. "
        "Two minutes after I set my certified bilingual exhibit binders on the narrow desk, Miriam Cho patches Dr. Katrin Weiss live from the pale granite corridor outside Zurich District Court Chamber Four, fifteen minutes before Judge Ursula Baumann gavels Pinecrest's Article One-Sixty-Two eighty-five-thousand-franc personal bond hearing open. "
        "Seeing Dr. Weiss holding a freshly served emergency supplement, I keep my voice crisp and strictly clear of any Swiss interference: "
        "\"Landed in Schuman on my own economy ticket, zero contact with anyone behind the Brussels press wall, and zero direct line to Maren so Swiss counsel cannot twist one syllable. "
        "Doctor Weiss, you are fifteen minutes from walking into Chamber Four and you are holding a brand-new sheet stamped this morning. "
        "Read Miriam and me straight what Pinecrest's Zurich lawyers just ambushed you with at two-fifty Central European Time, and tell Miriam what certified public record from our side needs to hit your clerk's inbox in the next ten minutes.\""
    )
    s292 = "\n".join([
        "INT. SCHUMAN BUDGET HOTEL ROOM, BRUSSELS - AFTERNOON",
        "",
        "Gray Belgian sky presses narrow glass over Roman's prepaid budget desk and bilingual binders. On screen: MIRIAM CHO in Manhattan and DR. KATRIN WEISS in Zurich District Court's stone corridor. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_schuman_budget_hotel", "emotional": "composed_forensic_precision -> jetlagged_razor_alertness"}, "Roman arrives in Brussels Schuman hotel strictly honoring File 519 blackout"),
        "",
        "ROMAN",
        "Landed in Schuman on my own economy ticket, zero contact with anyone behind the Brussels press wall, and zero direct line to Maren so Swiss counsel cannot twist one syllable. Doctor Weiss, you are fifteen minutes from walking into Chamber Four and you are holding a brand-new sheet stamped this morning. Read Miriam and me straight what Pinecrest's Zurich lawyers just ambushed you with at two-fifty Central European Time, and tell Miriam what certified public record from our side needs to hit your clerk's inbox in the next ten minutes.",
        "",
        "Dr. Katrin Weiss lifts a blue-bordered Zurich court supplement, cool anger flickering behind her composure.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Pinecrest's outside Swiss partner, Doctor Martin Haldimann, just filed an eleventh-hour surprise declaration signed by Grant Halstead! They are telling Judge Ursula Baumann that Maren did NOT act as an independent European whistleblower: Halstead swears Maren secretly conspired with YOU on July second to extract Zurich trade secrets for an American rival's publicity campaign, demanding the full eighty-five-thousand-franc personal asset bond immediately! "
        + sc("M", "person_or_agent", "npc_katrin_weiss", 50, {"emotional": "composed_swiss_litigator_control -> sharp_courtroom_urgency", "knowledge_gained": "haldimann_and_halstead_filed_surprise_july_2_collusion_declaration"}, "Pinecrest counsel Dr. Martin Haldimann and Grant Halstead spring surprise July 2 collusion claim in Zurich"),
        "",
        "Miriam Cho hits two keys sharply at Chambers Street, holding up her certified July 2 audio transcript seal.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Oh, Grant Halstead just walked straight into his own trap on Swiss paper, Katrin! Because I recorded our July second Zoom bridge lawfully with full notice to everyone on the line! Read line four of my certified transcript straight to Judge Baumann: Roman Halek's VERY FIRST SENTENCE to Maren Lindner was 'Stop right there before you read a single word from inside Zurich, do not send me one byte of your June twenty-eighth dissent memo,' followed immediately by my referral to you as independent counsel! "
        + sc("M", "person_or_agent", "npc_miriam_cho", 50, {"emotional": "razor_capitol_alertness -> surgical_counterstrike_focus"}, "Miriam transmits certified July 2 recorded transcript proving Roman refused every Zurich document"),
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "PDF just landed on my Zurich clerk tablet, Miriam! Paired with Dennis's public `hl-core-v4.2` American-European match AND Valeria's certified Helvetia Civic Endowment Schedule C deed showing Pinecrest secretly wired four-point-five million into Geneva, Haldimann's 'rival conspiracy' story is about to collapse under Judge Baumann's bench! "
        + sc("N", "rule_or_effect", "trg_s5_zurich_whistleblower_retaliation_clock", 50, {"activation_status": "firing", "intensity_level": "certified_july_2_transcript_counters_halstead_collusion_ambush_in_chamber_4"}, "Certified July 2 transcript counters Halstead's surprise Zurich collusion declaration 10 minutes before gavel", trigger_id="trg_s5_zurich_whistleblower_retaliation_clock", targets=["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"]),
        "",
        "A Zurich court bailiff calls Chamber Four softly behind Weiss's shoulder.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Judge Baumann is taking the bench right now. Stay completely inside Brussels, Roman; I will call Miriam's bridge the second we step back onto the Zurich stairs.",
    ])
    b292 = {
        "turn_metadata": {
            "beat_id": 292,
            "scene_title": "Landed in Schuman, Zurich on the Clock",
            "location_id": "brussels_schuman_budget_hotel",
            "in_world_timestamp": "2027-08-24T13:15:00Z",
            "in_world_day_label": "Tuesday, Aug 24, 2027 - 3:15 PM CEST / 9:15 AM EDT / 6:15 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 20 hours",
            "calendar_check": "Advances monotonically +44h from Beat 291 (2027-08-22T17:15Z -> 2027-08-24T13:15Z = Tue Aug 24, 3:15 PM CEST in Brussels & Zurich).",
            "why_cut_here": "Cuts right as Judge Baumann calls Zurich Chamber 4, after Halstead/Haldimann spring a surprise July 2 collusion ambush and Miriam fires Roman's certified July 2 refusal transcript straight to Dr. Weiss's courtroom tablet.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinecrest/Halstead want Judge Baumann to freeze Maren's CHF 85,000 assets by smearing July 2 as competitor collusion; Weiss and Miriam want Roman's verbatim July 2 refusal transcript admitted before gavel.",
                    "what_if_they_fail": "Maren eats a crippling CHF 85,000 personal bond and Brussels loses her June 28 internal dissent memo.",
                    "why_now": "Fifteen minutes before Zurich District Court Chamber 4 convenes.",
                },
                "value_charge_flip": "maren_defense: ambushed_by_halstead -> armed_with_certified_july_2_transcript",
                "active_opposition_and_clock": "15 minutes to Zurich Chamber 4 gavel; Halstead & Dr. Martin Haldimann's surprise declaration.",
                "someone_behaves_badly": "Grant Halstead and Swiss counsel Dr. Martin Haldimann file a last-minute bad-faith declaration accusing Roman and Maren of unlawful July 2 trade-secret collusion.",
            },
            "core_problem": "IS: Halstead weaponized Roman's July 2 call into a Swiss criminal-secrecy ambush. SHOULD: Let Roman's own Beat 273 recorded discipline speak verbatim without stepping across Swiss jurisdictional lines.",
            "pressure_and_dilemma": "Trust the strict legal wall built back on July 2 and let Dr. Weiss fight Chamber 4 autonomously from 650 kilometers away.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman lands six blocks from Hannah's Schuman flat with zero personal contact under File 519."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Public Tempe 2:34 AM capture backs Weiss's public-interest showing in Zurich."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman operates on self-funded economy hotel & airfare in Schuman."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Admissibility of Maren's June 28 memo in Brussels hangs on Zurich Chamber 4 right now."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Peak climax approaching: Halstead's July 2 collusion ambush collides directly with Miriam's certified July 2 transcript."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "active_latent", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Valeria's Helvetia Civic Endowment Schedule C backs Zurich's public-interest brief."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Halstead and Swiss counsel Dr. Martin Haldimann filed a surprise declaration accusing Roman and Maren of July 2 collusion", "Miriam transmitted the certified July 2 transcript proving Roman refused every internal file", "Judge Ursula Baumann just called Chamber 4 to order"],
                    "falsely_believes": ["None"],
                    "hides": ["Jet-lag fatigue and acute awareness that Hannah is working six blocks away behind File 519"],
                    "must_not_know": ["How Judge Baumann rules inside Chamber 4 until Dr. Weiss steps out"],
                    "nested_tom": ["Roman realizes Halstead assumed July 2 was an unrecorded back-channel call and never expected Miriam's certified transcript."],
                },
                "npc_katrin_weiss": {
                    "knows": ["Certified July 2 transcript, hl-core-v4.2 public captures, and Helvetia Schedule C are loaded on her courtroom tablet"],
                    "falsely_believes": ["None"],
                    "hides": ["Adrenaline walking into a high-stakes Swiss cantonal hearing against Pinecrest's top firm"],
                    "must_not_know": ["Roman's personal relationship details with Hannah Cole"],
                    "nested_tom": ["Weiss knows Haldimann is about to look reckless when Judge Baumann reads Roman's opening sentence from July 2."],
                },
                "npc_miriam_cho": {
                    "knows": ["Her July 2 lawful recording discipline just neutralized Halstead's Swiss ambush", "She boards her overnight flight to Brussels tonight"],
                    "falsely_believes": ["None"],
                    "hides": ["Concern that even if Zurich drops the CHF 85k bond, Maren still absorbs painful Swiss fees"],
                    "must_not_know": ["What Lukas Bergmann plans to say to Roman tonight across from Berlaymont"],
                    "nested_tom": ["Miriam knows Beat 138 on Broadway and Beat 273 on cedar just paid off in a third country."],
                },
            },
            "cause_and_effect": "Pinecrest and Halstead file a surprise July 2 collusion claim 15 minutes before Zurich Chamber 4 -> Because Roman enforced Broadway-level discipline and Miriam recorded July 2 cleanly in Beat 273 -> Miriam transmits the verbatim refusal transcript straight to Dr. Weiss's tablet as Judge Baumann takes the bench.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Panics that Swiss courts are rigged by billionaires.",
                    "original_chosen_reaction": "Smiles coldly, pulls her lawfully recorded July 2 transcript seal, and quotes Roman's exact Beat 273 opening sentence back into Zurich in ten seconds flat.",
                    "new_light_reframe": "Pays off Beat 273's exact verbatim dialogue 19 beats later across two continents.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('walked straight into his own trap on Swiss paper', 'recorded lawfully with full notice', crisp courtroom lethality).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Long-haul economy jet lag sharpened by intense focus on Zurich's clock.",
                    "whole_life_pressure": "Narrow Schuman budget room; checking $2,592; File 519 silence six blocks from Hannah.",
                    "sensory_perceptions": {"sight": "Rain beading across narrow European tilt-turn window glass.", "hearing": "Distant Brussels tram rumble beneath Miriam's crisp audio.", "touch_and_kinesthetics": "Stiff shoulders from nine hours in a middle coach seat.", "smell": "Clean budget-hotel bleach and damp wool.", "taste": "Warm bottled water."},
                    "triggered_memories": ["Beat 273 telling Maren Lindner 'Stop right there before you read a single word from inside Zurich.'"],
                    "emotions": {"surface_emotion": "jetlagged_razor_alertness", "hidden_underlying_emotion": "fierce_hope_maren_does_not_pay_with_her_freedom"},
                    "needs": ["Wait cleanly inside Brussels without crossing Swiss lines until Chamber 4 rules"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_katrin_weiss",
                    "entity_type": "human",
                    "unconscious_effects": "Razor Swiss appellate poise firing under pressure.",
                    "whole_life_pressure": "Fifteen-minute walk into Chamber 4 beside Maren Lindner.",
                    "sensory_perceptions": {"sight": "Blue court stamp on Haldimann's surprise brief.", "hearing": "Bailiff calling Chamber Four down echoing limestone halls.", "touch_and_kinesthetics": "Tablet edge firm against her palm.", "smell": "Wet Zurich granite and wool coats.", "taste": "Dry breath."},
                    "triggered_memories": ["Defending two German data-protection whistleblowers under Directive 2019/1937."],
                    "emotions": {"surface_emotion": "sharp_courtroom_urgency", "hidden_underlying_emotion": "cold_satisfaction_holding_miriam_transcript"},
                    "needs": ["Put Miriam's July 2 transcript straight into Judge Baumann's hands"],
                    "intentions": "Enter Chamber 4 and dismantle Haldimann's collusion claim cleanly.",
                    "internal_monologue": "Halstead swore under Swiss filing penalty that Halek solicited Maren's memo. Wait until Judge Baumann reads sentence one of July second.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former-prosecutor delight when an opponent overreaches on a recorded timeline.",
                    "whole_life_pressure": "Packing for tonight's JFK-BRU overnight flight right after Chambers Street wrap.",
                    "sensory_perceptions": {"sight": "Green delivery timestamp lighting her Zurich clerk portal.", "hearing": "Morning Manhattan siren past fourth-floor glass.", "touch_and_kinesthetics": "Silver pen tapping once against her legal pad.", "smell": "Green tea and toner.", "taste": "Warm green tea."},
                    "triggered_memories": ["Beat 185 watching Judge Carol Takahashi uphold Priya's Broadway boundary."],
                    "emotions": {"surface_emotion": "surgical_counterstrike_focus", "hidden_underlying_emotion": "steady_admiration_for_roman_discipline"},
                    "needs": ["Wait for Weiss's Chamber 4 verdict before boarding tonight's Brussels flight"],
                    "intentions": "Stay on standby for Zurich and pack her Berlaymont Hearing Room 3 binders.",
                    "internal_monologue": "Same Broadway discipline, third jurisdiction. Halstead just handed Katrin Weiss the exact opening she needed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, steel-nerved calm facing a CHF 85,000 personal bond without flinching.",
                    "whole_life_pressure": "Forfeited Series B equity and personal Zurich checking account on the line inside Chamber 4.",
                    "sensory_perceptions": {"sight": "Oak defense bench opposite Dr. Martin Haldimann's leather briefcases.", "hearing": "Heavy wooden chamber doors swinging open.", "touch_and_kinesthetics": "Cold brass chair edge beneath steady fingers.", "smell": "Beeswax polish and rain.", "taste": "Plain water."},
                    "triggered_memories": ["Signing her July 16 resignation without a single back-channel word."],
                    "emotions": {"surface_emotion": "composed_legal_resolve", "hidden_underlying_emotion": "quiet_anger_watching_pinecrest_smear_her_integrity"},
                    "needs": ["Survive Chamber 4 cleanly and carry her June 28 memo into Brussels Thursday"],
                    "intentions": "Stand straight beside Dr. Weiss under Judge Baumann's questioning.",
                    "internal_monologue": "I walked out clean, I kept zero files for profit, and I told the truth to Brussels. Let Haldimann read Grant Halstead's fiction under oath.",
                    "offscreen_activity": "Steps beside Dr. Katrin Weiss into Zurich District Court Chamber 4 opposite Pinecrest's counsel Dr. Martin Haldimann.",
                },
            ],
        },
        "screenplay_beat": {"script": s292},
        "player_handoff": {
            "active_dilemma": "Zurich District Court Chamber 4 is in session right now deciding Maren Lindner's CHF 85,000 personal bond and whether her June 28 memo survives into Thursday's Brussels hearing.",
            "prompt": "How does Roman meet Dr. Weiss and Maren Lindner when they step back onto the Zurich courthouse stairs?",
        },
    }
    beats.append((p292, b292))

    return beats


def _build_beats_293_296() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 293: Article One-Sixty-Two Breaks in Zurich
    # (Tue Aug 24, 2027, 6:10 PM CEST / 12:10 PM EDT / 9:10 AM MST / 16:10 UTC - Schuman Budget Hotel Room, Brussels)
    # =========================================================================
    p293 = (
        "Two hours and fifty-five minutes later at Tuesday, August 24, 2027 at 6:10 PM CEST (12:10 PM EDT, 16:10 UTC), rain streaks my narrow Brussels window as Miriam Cho patches Dr. Katrin Weiss and Maren Lindner live from the wet stone arcade outside Zurich District Court right after Judge Ursula Baumann adjourned Chamber Four. "
        "Seeing Maren standing straight in her dark raincoat beside Dr. Weiss's stamped blue order without a trace of celebration theater, I remember Camila Duarte's Boston compliance decree and Priya Subramanian's zero-severance exit and ask straight for both the ruling and the permanent cost: "
        "\"I see stamped Swiss paper in Doctor Weiss's hand, Maren, and I am not going to insult you by calling a cantonal courthouse painless. "
        "Give Miriam and me Judge Ursula Baumann's exact Chamber Four ruling word for word: did our certified July second transcript and public captures kill Pinecrest's eighty-five-thousand-franc personal bond and save your June twenty-eighth dissent memo for Brussels? "
        "And give me the unvarnished price tag you are still carrying out of Zurich tonight before you decide whether to step onto tomorrow's train to Berlaymont.\""
    )
    s293 = "\n".join([
        "INT. SCHUMAN BUDGET HOTEL ROOM, BRUSSELS - EARLY EVENING",
        "",
        "Rain streaks narrow glass. On Roman's laptop: MIRIAM CHO in Manhattan beside DR. KATRIN WEISS and MAREN LINDNER under Zurich District Court's stone arcade. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"emotional": "jetlagged_razor_alertness -> sober_relieved_resolve"}, "Roman receives Chamber 4 verdict from Zurich with zero triumphant spin"),
        "",
        "ROMAN",
        "I see stamped Swiss paper in Doctor Weiss's hand, Maren, and I am not going to insult you by calling a cantonal courthouse painless. Give Miriam and me Judge Ursula Baumann's exact Chamber Four ruling word for word: did our certified July second transcript and public captures kill Pinecrest's eighty-five-thousand-franc personal bond and save your June twenty-eighth dissent memo for Brussels? And give me the unvarnished price tag you are still carrying out of Zurich tonight before you decide whether to step onto tomorrow's train to Berlaymont.",
        "",
        "Dr. Katrin Weiss lifts the stamped Swiss court order cleanly toward her rain-speckled lens.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Petition dismissed in full under Swiss Criminal Code Article One-Sixty-Two's overriding public-interest exception, Mr. Halek! The instant Judge Ursula Baumann read sentence one of Miriam's certified July second transcript proving you refused every internal document, Grant Halstead's collusion declaration imploded on the bench! Paired with Dennis's public Tempe capture and Valeria's Helvetia Schedule C filing, Judge Baumann rejected Pinecrest's eighty-five-thousand-franc asset bond AND declined to bar Brussels from admitting Maren's June twenty-eighth memo! "
        + sc("N", "rule_or_effect", "trg_s5_zurich_whistleblower_retaliation_clock", 100, {"activation_status": "active -> expired", "intensity_level": "dismissed_by_zurich_judge_baumann_under_art_162_public_interest_exception"}, "Zurich District Court dismisses Pinecrest's CHF 85,000 Art. 162 bond injunction and preserves Maren's June 28 memo for Brussels", trigger_id="trg_s5_zurich_whistleblower_retaliation_clock", targets=["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"]),
        "",
        "Maren steps half a pace closer under the stone arcade, eyes tired and fiercely clear.",
        "",
        "MAREN LINDNER (ON SCREEN)",
        "Now hear the real cost without romance, Roman: my forfeited Series B equity stays zero forever, Swiss summary-procedure administrative costs still leave me paying six thousand eight hundred francs out of personal savings, and Doctor Haldimann reserved a narrow thirty-day civil appeal window. Nobody threw confetti in Chamber Four. Still, my checking account is unfrozen, my June twenty-eighth dissent memo stands legally admissible in Brussels, and I already bought a six-twenty a.m. economy train ticket to Bruxelles-Midi tomorrow morning! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 75, {"emotional": "sober_conscience_crossroads -> scarred_unbent_resolve", "knowledge_gained": "zurich_art_162_bond_dismissed_absorbs_chf_6800_fees_and_forfeited_equity_heading_to_brussels"}, "Maren absorbs CHF 6,800 Swiss court fees and forfeited equity while securing lawful admissibility for Brussels"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Thank you for holding the line under fire, Katrin and Maren. My JFK overnight flight lands at Zaventem at eight a.m. tomorrow, and I am filing Judge Baumann's certified dismissal straight into Hendrik Vermeulen's Hearing Room Three dossier before lunch! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 50, {"activation_status": "firing", "intensity_level": "zurich_dismissal_locks_maren_june_28_memo_and_live_testimony_for_aug_26"}, "Judge Baumann's Zurich dismissal locks Maren Lindner's live testimony and June 28 memo into Berlaymont Hearing Room 3", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "One warning before you grab dinner in Schuman tonight, Roman: Doctor Haldimann whispered to a clerk walking out of Chamber Four that Lukas Bergmann already boarded the evening flight from Zurich to Brussels alone, without Pinecrest's lawyers. Watch your doorstep.",
    ])
    b293 = {
        "turn_metadata": {
            "beat_id": 293,
            "scene_title": "Article One-Sixty-Two Breaks in Zurich",
            "location_id": "brussels_schuman_budget_hotel",
            "in_world_timestamp": "2027-08-24T16:10:00Z",
            "in_world_day_label": "Tuesday, Aug 24, 2027 - 6:10 PM CEST / 12:10 PM EDT / 9:10 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h55m from Beat 292 (2027-08-24T13:15Z -> 2027-08-24T16:10Z = Tue Aug 24, 6:10 PM CEST).",
            "why_cut_here": "Cuts cleanly after Judge Baumann dismisses Pinecrest's CHF 85,000 Art. 162 bond injunction (explicitly retiring `trg_s5_zurich_whistleblower_retaliation_clock`), Maren owns her realistic CHF 6,800 fee & forfeited equity, and Weiss warns Bergmann flew alone to Brussels tonight.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Judge Baumann's unvarnished verdict and Maren's real cost before Brussels; Maren wants her June 28 memo carried live into Berlaymont Hearing Room 3.",
                    "what_if_they_fail": "If Zurich had frozen Maren's assets and excluded her memo, Brussels would lack internal proof of Bergmann's knowing violation.",
                    "why_now": "Immediately upon Chamber 4 adjournment, 40 hours before Berlaymont Hearing Room 3.",
                },
                "value_charge_flip": "zurich_retaliation: imminent_chf_85k_freeze -> dismissed_at_real_chf_6800_cost",
                "active_opposition_and_clock": "Lukas Bergmann flying alone to Brussels tonight ahead of Thu Aug 26 10:00 AM CEST gavel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Pinecrest tried using Swiss criminal secrecy to bury EU whistleblower testimony. SHOULD: Defeat retaliation through spotless public proof while never erasing the real financial scars whistleblowers pay.",
            "pressure_and_dilemma": "Honor Maren's painful CHF 6,800 administrative hit and forfeited equity without turning her victory into cheap triumphalism, while preparing for Bergmann's lone arrival in Brussels.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero contact with Hannah under File 519; Zurich court order is public Swiss record."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Public Tempe capture helped carry Zurich's public-interest ruling."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brussels hearing 40 hours out while Marcus preps McDowell Road in Phoenix."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Maren's June 28 dissent memo and live presence are now locked into Berlaymont Hearing Room 3."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "expired_explicitly", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Explicitly retired: Judge Ursula Baumann dismissed Pinecrest's CHF 85,000 Art. 162 bond strike under overriding public-interest exception."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Lukas Bergmann flew alone to Brussels tonight after Zurich fell."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Judge Baumann dismissed Pinecrest's CHF 85,000 Art. 162 bond under overriding public-interest exception", "Maren still eats CHF 6,800 Swiss court fees and forfeited Series B equity, and takes the 6:20 AM train to Brussels tomorrow", "Lukas Bergmann flew alone to Brussels tonight without Pinecrest's lawyers"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet tension wondering why Bergmann came to Brussels without Pinecrest's lawyers"],
                    "must_not_know": ["What exact offer or challenge Bergmann brings tonight until they meet"],
                    "nested_tom": ["Roman realizes Bergmann may be splitting psychologically from Pinecrest even as he defends his Geneva creation."],
                },
                "npc_maren_lindner": {
                    "knows": ["Her CHF 85,000 asset freeze is dead, her June 28 memo is admissible in Brussels, and she still absorbs CHF 6,800 fees plus forfeited equity"],
                    "falsely_believes": ["None"],
                    "hides": ["Lingering sorrow over how far Lukas bent before Zurich fell"],
                    "must_not_know": ["Roman's personal relationship details with Hannah Cole"],
                    "nested_tom": ["Maren knows Roman never tried to use her as a disposable asset, which makes standing beside him in Brussels clean."],
                },
                "npc_katrin_weiss": {
                    "knows": ["Chamber 4 dismissed the bond injunction cleanly while Haldimann noted Bergmann flew alone to Brussels"],
                    "falsely_believes": ["None"],
                    "hides": ["Watchful caution over Pinecrest's 30-day civil appeal window"],
                    "must_not_know": ["Roman's private Brussels hotel budget math"],
                    "nested_tom": ["Weiss knows Bergmann flying without Pinecrest's litigators signals an internal Zurich fissure."],
                },
            },
            "cause_and_effect": "Miriam's certified July 2 transcript and public captures entered Chamber 4 in Beat 292 -> Because Judge Baumann upholds Swiss Art. 162's overriding public-interest exception -> Pinecrest's CHF 85,000 bond collapses (`trg_s5_zurich_whistleblower_retaliation_clock` expires), Maren heads to Brussels tomorrow, and Lukas Bergmann flies alone to Brussels tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Breaks down crying in relief and declares victory over evil tech.",
                    "original_chosen_reaction": "Lists her CHF 6,800 unrecoverable Swiss fees, forfeited equity, and 30-day civil appeal risk flatly under the rain arcade, then holds up her 6:20 AM economy train ticket to Bruxelles-Midi.",
                    "new_light_reframe": "Preserves the series's signature grounded realism alongside Priya and Camila's permanent scars.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('forfeited Series B equity stays zero forever', 'six thousand eight hundred francs', 'economy train ticket to Bruxelles-Midi').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep respect for whistleblowers who pay real bills without asking for halos.",
                    "whole_life_pressure": "Jet-lag hunger at 6:10 PM CEST; checking $2,592; File 519 blackout active.",
                    "sensory_perceptions": {"sight": "Raindrops gliding down European tilt-turn glass.", "hearing": "Zurich arcade rainfall humming behind Maren's steady voice.", "touch_and_kinesthetics": "Warm laptop edge resting beneath his wrists.", "smell": "Damp wool coat drying over the small radiator.", "taste": "Dry mouth needing plain soup."},
                    "triggered_memories": ["Beat 187 listening to Priya Subramanian describe losing her Alder badge with zero severance."],
                    "emotions": {"surface_emotion": "sober_relieved_resolve", "hidden_underlying_emotion": "alert_curiosity_about_bergmann_flying_alone"},
                    "needs": ["Get a plain dinner near Schuman and stay sharp for tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaled nervous tension hardening into disciplined conviction.",
                    "whole_life_pressure": "CHF 6,800 court fee invoice and 6:20 AM train to Brussels tomorrow.",
                    "sensory_perceptions": {"sight": "Wet cobblestones shining beneath Zurich streetlamps.", "hearing": "Tram rails chiming along Badenerstrasse.", "touch_and_kinesthetics": "Rain-damp leather strap of her briefcase.", "smell": "Cold Swiss rain and wet wool.", "taste": "Cool air."},
                    "triggered_memories": ["Drafting Harborline's Berlin DSA transparency policy believing Lukas stood behind it."],
                    "emotions": {"surface_emotion": "scarred_unbent_resolve", "hidden_underlying_emotion": "fierce_determination_to_finish_what_she_started"},
                    "needs": ["Deliver her June 28 testimony cleanly in Berlaymont Hearing Room 3 Thursday"],
                    "intentions": "Pack a light bag tonight and board the 6:20 AM train to Brussels.",
                    "internal_monologue": "Six thousand eight hundred francs and my equity gone, and still worth every cent to see Haldimann fold his briefcase silent.",
                },
                {
                    "character_id": "npc_katrin_weiss",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp professional pride keeping one eye on Pinecrest's 30-day appeal window.",
                    "whole_life_pressure": "Filing final Chamber 4 cost-accounting papers before traveling to Brussels Thursday.",
                    "sensory_perceptions": {"sight": "Blue court seal crisp under arcade light.", "hearing": "Distant Zurich traffic over rain.", "touch_and_kinesthetics": "Dry paper folder tucked beneath her blazer arm.", "smell": "Wet limestone.", "taste": "Plain mineral water."},
                    "triggered_memories": ["Judge Baumann's expression reading Roman's July 2 opening line."],
                    "emotions": {"surface_emotion": "composed_courtroom_satisfaction", "hidden_underlying_emotion": "sharp_tactical_warning_about_bergmann"},
                    "needs": ["Keep Maren legally spotless through Brussels and the 30-day Swiss civil window"],
                    "intentions": "Transmit Judge Baumann's certified order to Miriam tonight.",
                    "internal_monologue": "Haldimann looked stunned when Lukas flew to Brussels alone. Something inside Pinecrest's house is cracking.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Intellectual pride colliding with genuine revulsion at Pinecrest's Swiss bond tactics.",
                    "whole_life_pressure": "Just landed at Brussels Zaventem alone; checking Rue de la Loi cafe across from Berlaymont.",
                    "sensory_perceptions": {"sight": "Illuminated glass curves of the Berlaymont Building across rain-slick Rue de la Loi.", "hearing": "Quiet chime of Brussels metro stairs.", "touch_and_kinesthetics": "Two warm paper cups of herbal tea in his gloved hands.", "smell": "Wet Belgian asphalt and chamomile steam.", "taste": "Hot herbal tea."},
                    "triggered_memories": ["Beat 283 telling Roman to prepare a better answer than twelve folding chairs."],
                    "emotions": {"surface_emotion": "quiet_philosophical_gravity", "hidden_underlying_emotion": "sharp_need_to_test_his_premise_against_roman_alone"},
                    "needs": ["Confront Roman face-to-face without Grant Halstead or Pinecrest lawyers in the room"],
                    "intentions": "Wait outside the Rue de la Loi corner cafe near Schuman for one unvarnished conversation.",
                    "internal_monologue": "Pinecrest humiliated us in Zurich and left Schedule C sticking out of Geneva like a knife. Before Thursday's cameras roll, I want to look Roman Halek in the eye alone.",
                    "offscreen_activity": "Arrives in Brussels alone from Zurich and walks to the quiet covered patio across from Berlaymont near Roman's Schuman block.",
                },
            ],
        },
        "screenplay_beat": {"script": s293},
        "player_handoff": {
            "active_dilemma": "Zurich's Art. 162 bond is dead and Maren boards tomorrow's train, while Dr. Lukas Bergmann just landed alone in Brussels without Pinecrest's lawyers.",
            "prompt": "When Roman steps out for plain soup near Schuman and finds Lukas Bergmann waiting alone across from Berlaymont, how does he meet him?",
        },
    }
    beats.append((p293, b293))

    # =========================================================================
    # BEAT 294: Tea Across from Berlaymont
    # (Tue Aug 24, 2027, 10:00 PM CEST / 4:00 PM EDT / 1:00 PM MST / 20:00 UTC - Rue de la Loi Cafe Patio, Brussels)
    # =========================================================================
    p294 = (
        "Three hours and fifty minutes later at Tuesday, August 24, 2027 at 10:00 PM CEST (20:00 UTC), cool Belgian rain patters off the striped canvas awning of a quiet Schuman corner cafe across Rue de la Loi from the lit glass curves of the Berlaymont Building. "
        "Stepping out after a plain bowl of soup, I spot Dr. Lukas Bergmann sitting alone at a wet iron bistro table in a dark wool overcoat with zero lawyers, zero Grant Halstead, and two plain paper cups of hot tea resting beside his folded spectacles. "
        "Remembering my Camelback patio rule with Grant Halstead, I do not touch his spare cup, pull out the opposite wet iron chair cleanly with both hands visible on the table, and meet the smartest adversary I have faced in five seasons without raising my voice an inch: "
        "\"Keep both tea cups on your side of the iron, Doctor Bergmann; I buy my own drinks since Las Vegas. "
        "Judge Ursula Baumann threw Pinecrest's eighty-five-thousand-franc Article One-Sixty-Two bond straight out of Zurich District Court four hours ago, and Doctor Haldimann told a clerk you flew here alone without Pinecrest's lawyers. "
        "Skip the polite ETH Zurich seminar tonight: we already pulled public Swiss supervisory filings showing Pinecrest endowed your Geneva charity with four point five million dollars through Helvetia Civic Endowment AND attached a Schedule C royalty-free telemetry license feeding sixty thousand European nights straight back into America's two a.m. loan funnel. "
        "Tell me straight across this wet table why you flew here alone tonight.\""
    )
    s294 = "\n".join([
        "EXT. RUE DE LA LOI CAFE PATIO, BRUSSELS - NIGHT",
        "",
        "Rain beads on striped canvas opposite lit Berlaymont glass. DR. LUKAS BERGMANN, 38, sits alone beside two untouched paper tea cups as Roman takes the opposite iron chair. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_rue_de_la_loi_cafe", "emotional": "sober_relieved_resolve -> unblinking_philosophical_steel"}, "Roman confronts Lukas Bergmann face-to-face across from Berlaymont"),
        "",
        "ROMAN",
        "Keep both tea cups on your side of the iron, Doctor Bergmann; I buy my own drinks since Las Vegas. Judge Ursula Baumann threw Pinecrest's eighty-five-thousand-franc Article One-Sixty-Two bond straight out of Zurich District Court four hours ago, and Doctor Haldimann told a clerk you flew here alone without Pinecrest's lawyers. Skip the polite ETH Zurich seminar tonight: we already pulled public Swiss supervisory filings showing Pinecrest endowed your Geneva charity with four point five million dollars through Helvetia Civic Endowment AND attached a Schedule C royalty-free telemetry license feeding sixty thousand European nights straight back into America's two a.m. loan funnel. Tell me straight across this wet table why you flew here alone tonight.",
        "",
        "Lukas Bergmann sets his silver spectacles down flat, zero corporate polish left in his voice.",
        "",
        "LUKAS BERGMANN",
        "Because Pinecrest's Article One-Sixty-Two strike on Maren disgusted me too, Roman, and because I knew someone sharp enough to beat Solis and Alder would eventually read Schedule C in Geneva. Yes, Pinecrest demanded that data-feedback clause in exchange for four point five million dollars of European GPU compute, and yes, I signed it telling myself saving sixty thousand ad-free Europeans justified holding my nose on America until Series C. "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 50, {"emotional": "quiet_philosophical_gravity -> unsparing_intellectual_challenge", "knowledge_gained": "roman_holds_helvetia_4_5m_endowment_and_schedule_c_data_clause"}, "Bergmann admits signing Schedule C for compute funding while challenging Roman directly"),
        "",
        "Bergmann leans two inches over the wet iron, eyes piercing and utterly unrepentant.",
        "",
        "LUKAS BERGMANN",
        "Now stop congratulating yourself on your clean ledger and answer the one question you have been dodging since June! You walked away from forty-five thousand, forty thousand, and sixty thousand so you could fold twelve spotless metal chairs inside a stucco box on McDowell Road. Meanwhile tonight, forty-two thousand men across Europe and rural American counties who will NEVER find your coffee shop are staring at ceiling plaster at two in the morning! If you burn my Geneva foundation to the ground Thursday just to punish Pinecrest's financiers, look me in the eye and tell me how many lonely men you rescued, and how many you just locked back in the dark! "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 50, {"activation_status": "firing", "intensity_level": "bergmann_forces_direct_philosophical_crucible_before_amending_geneva_charter"}, "Bergmann delivers the sharp non-cartoon philosophical needle across from Berlaymont", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
        "",
        "Rain clicks steadily across the awning for two silent beats as Bergmann lifts his wool collar.",
        "",
        "LUKAS BERGMANN",
        "Tomorrow morning at ten a.m. Brussels time, I am filing an Emergency Amended Undertaking with Hendrik Vermeulen stripping Schedule C out of Geneva permanently, revoking every byte of U.S. data transfer, and locking Europe one hundred percent ad-free forever. Let's see what your twelve folding chairs say Thursday when there is zero money left to hide behind, Roman.",
        "",
        "Bergmann leaves two crisp euro coins beside his untouched tea and disappears into the Schuman rain.",
    ])
    b294 = {
        "turn_metadata": {
            "beat_id": 294,
            "scene_title": "Tea Across from Berlaymont",
            "location_id": "brussels_rue_de_la_loi_cafe",
            "in_world_timestamp": "2027-08-24T20:00:00Z",
            "in_world_day_label": "Tuesday, Aug 24, 2027 - 10:00 PM CEST / 4:00 PM EDT / 1:00 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h50m from Beat 293 (2027-08-24T16:10Z -> 2027-08-24T20:00Z = Tue Aug 24, 10:00 PM CEST).",
            "why_cut_here": "Cuts cleanly right as Bergmann drops his most formidable non-cartoon move: announcing he will strip Schedule C tomorrow at 10 AM CEST to force the ultimate pure Clean Mirror confrontation inside Berlaymont Hearing Room 3.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bergmann wants Roman to confront the human cost of tearing down scalable free empathy; Roman wants Bergmann to stop hiding Pinecrest's U.S. brokerage behind Geneva charity prose.",
                    "what_if_they_fail": "If Bergmann strips Schedule C tomorrow and Roman has no answer beyond anti-corporate outrage, Brussels closes Case DSA-27-0914 and Pinecrest keeps America untouched.",
                    "why_now": "36 hours before Hearing Room 3, right after Zurich broke Pinecrest's Art. 162 bond.",
                },
                "value_charge_flip": "moral_certainty: crisp_anti_corporate_proof -> tested_by_real_scale_dilemma",
                "active_opposition_and_clock": "Bergmann's 10 AM Wednesday Emergency Amended Undertaking stripping Schedule C to make the Clean Mirror real.",
                "someone_behaves_badly": "Lukas Bergmann ambushes Roman outside his Schuman block and sharply needles Roman's 'spotless twelve folding chairs' against 42,000 isolated men awake at 2:00 AM.",
            },
            "core_problem": "IS: Bergmann is smart enough to sacrifice Schedule C tomorrow to defend Europe's Clean Mirror while trying to ring-fence Brussels away from Washington. SHOULD: Meet his sharpest philosophical argument head-on without abandoning the 158,000 Americans still inside Pinecrest's loop.",
            "pressure_and_dilemma": "Once Bergmann strips both affiliate links AND Schedule C off Europe, Roman cannot coast on follow-the-money tropes; he must prove what systemic harm lives inside the Clean Mirror itself.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman walks Schuman alone under File 519; zero contact with Hannah."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Bergmann admits holding his nose on Pinecrest's U.S. 158k users to buy European GPU compute."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Bergmann directly challenges Roman's $145k refusals and McDowell Road's 12 chairs."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Bergmann previews his Wednesday 10 AM Emergency Amended Undertaking stripping Schedule C."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "The Clean Mirror pivot escalates from legal shield into genuine philosophical crucible."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Bergmann admits Pinecrest's Zurich bond disgusted him and Pinecrest forced Schedule C for $4.5M compute", "Bergmann will file an Emergency Amended Undertaking tomorrow at 10 AM stripping Schedule C permanently from Geneva to force a pure Clean Mirror hearing Thursday"],
                    "falsely_believes": ["None"],
                    "hides": ["The sting of Bergmann's genuine question about 42,000 isolated rural men"],
                    "must_not_know": ["Whether Grant Halstead attached a no-FTC-sharing rider onto Bergmann's Wednesday filing"],
                    "nested_tom": ["Roman realizes Bergmann isn't bluffing; tomorrow's filing will make Hendrik Vermeulen's Beat 270 Clean Mirror test 100% live."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Roman already holds Valeria's Helvetia Civic Endowment Schedule C filing", "Zurich dismissed the Art. 162 bond four hours ago"],
                    "falsely_believes": ["Believes Roman cannot articulate a lawful DSA harm once money and data-transfer are stripped out of Geneva"],
                    "hides": ["Growing dread that Pinecrest's board will turn on him for revoking Schedule C"],
                    "must_not_know": ["Roman's exact personal finances or Hannah Cole's File 519 schedule"],
                    "nested_tom": ["Bergmann respects Roman enough to fight him on pure premise instead of hiding behind Pinecrest's lawyers."],
                },
            },
            "cause_and_effect": "Zurich dismissed Pinecrest's bond in Beat 293 and Bergmann flew alone to Brussels -> Because Roman confronts Bergmann with Valeria's Helvetia Schedule C filing across from Berlaymont -> Bergmann owns his compute compromise, needles Roman's twelve chairs with the rural-loneliness dilemma, and announces he will revoke Schedule C at 10 AM tomorrow to force the pure Clean Mirror test.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Threatens Roman with secret thugs or sneers about getting rich off lonely fools.",
                    "original_chosen_reaction": "Admits Pinecrest's Zurich strike disgusted him, confesses the ugly compute bargain behind Schedule C, and pledges to revoke Schedule C tomorrow morning so Thursday tests pure human craft against scalable free empathy.",
                    "new_light_reframe": "Elevates Bergmann into the series's finest antagonist: intelligent, genuinely conflicted, and forcing Roman to earn his final thematic answer.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('ETH Zurich', 'four point five million dollars of European GPU compute', 'forty-two thousand men staring at ceiling plaster').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Strip radar instantly recognizing an opponent who genuinely believes his own premise.",
                    "whole_life_pressure": "Jet-lagged at 10 PM CEST; Miriam lands at 8 AM; Maren arrives by train tomorrow morning.",
                    "sensory_perceptions": {"sight": "Berlaymont's curved glass shining faintly through wet Belgian mist.", "hearing": "Steady rain drumming on striped cafe canvas.", "touch_and_kinesthetics": "Cold damp iron table edge under his forearms.", "smell": "Wet pavement, tram ozone, and chamomile tea steam.", "taste": "Warm vegetable broth lingering from dinner."},
                    "triggered_memories": ["Beat 228 hearing Carl Hendricks challenge twelve chairs in FTC Hearing Room 432."],
                    "emotions": {"surface_emotion": "unblinking_philosophical_steel", "hidden_underlying_emotion": "sharp_respect_for_the_real_weight_of_bergmann_question"},
                    "needs": ["Prepare both the legal rebuttal and the true human answer before Thursday 10 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Intellectual pride tangled with genuine guilt over Maren Lindner and Pinecrest's U.S. loans.",
                    "whole_life_pressure": "Pinecrest board members furious over Zurich's dismissal; Brussels counsel drafting tomorrow's undertaking.",
                    "sensory_perceptions": {"sight": "Roman's steady ringless left hand resting flat on wet iron.", "hearing": "A passing tram bell echoing off Rue de la Loi.", "touch_and_kinesthetics": "Chilled fingers folding his wool lapels.", "smell": "Rain-soaked wool and herbal tea.", "taste": "Warm chamomile."},
                    "triggered_memories": ["Maren telling him on June 28 that keeping hl-peak-02 live breaks everything they started in Zurich."],
                    "emotions": {"surface_emotion": "unsparing_intellectual_challenge", "hidden_underlying_emotion": "quiet_relief_at_finally_cutting_schedule_c_loose"},
                    "needs": ["Test whether Roman's twelve-chair philosophy survives when every dirty dollar is stripped off Europe"],
                    "intentions": "Instruct Brussels counsel to file the Emergency Amended Undertaking at 10 AM sharp.",
                    "internal_monologue": "He didn't flinch and he didn't touch my tea. Good. Tomorrow morning I cut Schedule C out of Geneva, and Thursday Europe decides who is actually right.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Acute awareness that Roman landed in Schuman today while File 519 keeps six blocks impenetrable.",
                    "whole_life_pressure": "Filing her pre-hearing Brussels explainer on Zurich's Chamber 4 dismissal for Pacific Monthly.",
                    "sensory_perceptions": {"sight": "Public Zurich District Court docket summary glowing on her Schuman flat laptop.", "hearing": "Rain ticking against her tall Belgian casement glass.", "touch_and_kinesthetics": "Warm wool socks tucked beneath her knees on a narrow desk chair.", "smell": "Hot mint tea and wet brick.", "taste": "Plain mint tea."},
                    "triggered_memories": ["Beat 279 staring at her half-packed trunk on Franklin Avenue."],
                    "emotions": {"surface_emotion": "focused_journalistic_precision", "hidden_underlying_emotion": "sharp_longing_six_blocks_away"},
                    "needs": ["Verify Zurich's public ruling cleanly and prep Thursday's live Berlaymont coverage"],
                    "intentions": "File her Wednesday morning preview strictly on public Swiss and EU court records.",
                    "internal_monologue": "Six blocks away in the same Belgian rain, and neither of us broke a single line of File five-one-nine. Thirty-six hours until gavel.",
                    "offscreen_activity": "Confirms Judge Ursula Baumann's public Zurich dismissal through European court press clerks and files her Wednesday morning Brussels preview.",
                },
            ],
        },
        "screenplay_beat": {"script": s294},
        "player_handoff": {
            "active_dilemma": "Bergmann vowed to file an Emergency Amended Undertaking at 10 AM Wednesday stripping Schedule C out of Geneva, right as Miriam and Maren arrive in Brussels.",
            "prompt": "How does Roman handle Wednesday morning in Schuman as Miriam and Maren arrive and Bergmann's filing hits DG CONNECT?",
        },
    }
    beats.append((p294, b294))

    # =========================================================================
    # BEAT 295: Sixty-Four Dollars in Brussels & The Press Rail
    # (Wed Aug 25, 2027, 11:20 AM CEST / 5:20 AM EDT / 09:20 UTC - Schuman Budget Hotel Lobby & Courtyard, Brussels)
    # =========================================================================
    p295 = (
        "Thirteen hours and twenty minutes later at Wednesday, August 25, 2027 at 11:20 AM CEST (09:20 UTC), twenty-two hours before Berlaymont Hearing Room Three gavels in, I sit in the bright narrow courtyard of my Schuman budget hotel beside Miriam Cho, fresh off her JFK overnight flight, and Maren Lindner, who just rolled her compact carry-on straight from Bruxelles-Midi station. "
        "I log sixty-four dollars in ordinary Zaventem airport rail fare, a STIB metro pass, and plain Schuman bakery and soup tabs inside my spiral notebook, bringing my honest solvent checking balance from two thousand five hundred ninety-two down to two thousand five hundred twenty-eight dollars. "
        "Just as I finish briefing Miriam on last night's rain-table exchange with Lukas Bergmann, Hannah Cole walks briskly past the outer courtyard glass on the public sidewalk wearing her Pacific Monthly press lanyard beside two European correspondents; neither of us slows, waves, or blinks across the glass so Arthur Glick's compliance file five-one-nine stays spotless to the millimeter. "
        "Keeping my gaze steadily back on Miriam's vibrating laptop as DG CONNECT posts Bergmann's ten a.m. Emergency Amended Undertaking, I cut straight to the legal trap buried inside it: "
        "\"Sixty-four bucks in airport rail, STIB metro fares, and plain meals logged clean, putting my checking honestly at two thousand five hundred twenty-eight dollars, and Arthur's file five-one-nine stayed concrete through that glass just now. "
        "Maren, glad you made the six-twenty train out of Zurich in one piece. "
        "Now skip the surprise, Miriam, because Lukas told me straight at ten o'clock last night he was stripping Schedule C out of Geneva this morning. "
        "Read the fine print Grant Halstead's Brussels counsel stapled onto the back of Bergmann's Emergency Amended Undertaking ten minutes ago, because I guarantee Pinecrest didn't give up sixty thousand European users for free.\""
    )
    s295 = "\n".join([
        "INT. SCHUMAN BUDGET HOTEL COURTYARD, BRUSSELS - LATE MORNING",
        "",
        "Pale sun crosses courtyard glass. Outside, HANNAH walks past briskly in her Pacific Monthly lanyard without glancing inside. Roman sits beside MIRIAM CHO and MAREN LINDNER over his $2,528 ledger. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_schuman_budget_hotel", "knowledge_gained": "logged_64_brussels_transit_meals_checking_2528_honored_file_519_courtyard_pass"}, "Roman logs -$64 ordinary Brussels rail/metro/meals ($2,528 checking) and honors File 519 as Hannah passes outside glass"),
        "",
        "ROMAN",
        "Sixty-four bucks in airport rail, STIB metro fares, and plain meals logged clean, putting my checking honestly at two thousand five hundred twenty-eight dollars, and Arthur's file five-one-nine stayed concrete through that glass just now. Maren, glad you made the six-twenty train out of Zurich in one piece. Now skip the surprise, Miriam, because Lukas told me straight at ten o'clock last night he was stripping Schedule C out of Geneva this morning. Read the fine print Grant Halstead's Brussels counsel stapled onto the back of Bergmann's Emergency Amended Undertaking ten minutes ago, because I guarantee Pinecrest didn't give up sixty thousand European users for free.",
        "",
        "Miriam scrolls fast down the stamped European Commission filing, letting out a sharp, dry whistle.",
        "",
        "MIRIAM CHO",
        "You called it to the paragraph, Roman! Lukas Bergmann really did file a binding Geneva deed revoking Schedule C's EU-to-US telemetry clause effective midnight and swearing to run Europe one hundred percent ad-free forever! Now read Clause Six that Grant Halstead's Brussels partners tacked onto the bottom: in exchange for immediate voluntary compliance across the European Union, Harborline petitions Hendrik Vermeulen to close Case D-S-A-twenty-seven-zero-nine-one-four as a confidential administrative settlement WITH ZERO CROSS-BORDER EVIDENCE SHARING TO WASHINGTON'S FEDERAL TRADE COMMISSION! "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 50, {"activation_status": "firing", "intensity_level": "bergmann_revokes_schedule_c_while_halstead_seeks_no_ftc_sharing_settlement"}, "Bergmann revokes Schedule C in Emergency Amended Undertaking while Halstead attaches Clause 6 blocking U.S. FTC evidence sharing", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
        "",
        "Maren Lindner slams her teacup flat onto its saucer, color rising along her cheekbones.",
        "",
        "MAREN LINDNER",
        "Clause Six seals my June twenty-eighth dissent memo inside a Brussels drawer so Diane Okafor never gets to touch Pinecrest's American pipeline?! Lukas gets his spotless European halo, Hendrik Vermeulen gets an easy headline claiming Brussels tamed AI overnight, and Pinecrest keeps bleeding one hundred fifty-eight thousand Americans at eighteen to twenty-two percent at two in the morning?! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "scarred_unbent_resolve -> razor_betrayed_fury", "knowledge_gained": "halstead_clause_6_seeks_to_seal_her_memo_from_us_ftc"}, "Maren reacts fiercely to Clause 6 attempting to trade Europe's peace for sealing her memo from Washington"),
        "",
        "MIRIAM CHO",
        "That is why Halstead bills twelve hundred dollars an hour, Maren. Brussels regulators only hold statutory jurisdiction over European consumers; a clean European ring-fence is dangerously tempting for DG CONNECT's directors! Better get Diane Okafor, Dennis, and Maya onto a secure war-room call at six-thirty tonight, Roman, because if we only argue corporate greed tomorrow morning, Clause Six wins at noon.",
    ])
    b295 = {
        "turn_metadata": {
            "beat_id": 295,
            "scene_title": "Sixty-Four Dollars in Brussels & The Press Rail",
            "location_id": "brussels_schuman_budget_hotel",
            "in_world_timestamp": "2027-08-25T09:20:00Z",
            "in_world_day_label": "Wednesday, Aug 25, 2027 - 11:20 AM CEST / 5:20 AM EDT / 2:20 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 20 minutes",
            "calendar_check": "Advances monotonically +13h20m from Beat 294 (2027-08-24T20:00Z -> 2027-08-25T09:20Z = Wed Aug 25, 11:20 AM CEST).",
            "why_cut_here": "Cuts cleanly after -$64 Brussels expenses bring checking to $2,528, Roman and Hannah honor File 519 across silent glass, and Miriam uncovers Halstead's lethal Clause 6 blocking U.S. FTC evidence sharing.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bergmann and Halstead want DG CONNECT to accept an ad-free, Schedule-C-free European ring-fence in exchange for sealing Maren's memo away from the U.S. FTC; Roman, Miriam, and Maren want to defeat Clause 6 and expose the systemic harm inside Europe itself.",
                    "what_if_they_fail": "Europe settles quietly, Maren's memo gets sealed, and 158,000 Americans stay trapped inside Pinecrest's 2:00 AM credit funnel.",
                    "why_now": "22 hours before Berlaymont Hearing Room 3 convenes.",
                },
                "value_charge_flip": "transatlantic_case: united_against_schedule_c -> threatened_by_clause_6_europe_only_settlement",
                "active_opposition_and_clock": "Clause 6 Emergency Amended Undertaking tempting DG CONNECT 22 hours before gavel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Bergmann surrendered Schedule C in Europe while Halstead attached Clause 6 to seal evidence from Washington. SHOULD: Prove Europe's own users remain exposed to DSA Article 25/34 harm even without Schedule C so DG CONNECT rejects a confidential buyout.",
            "pressure_and_dilemma": "Defeat a genuinely attractive European regulatory settlement without overreaching beyond European statutory jurisdiction.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah walks past Roman's courtyard glass in her press lanyard; both keep zero glance or gesture under File 519."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Clause 6 tries to insulate Pinecrest's 158k U.S. loophole by blocking Brussels-to-FTC evidence sharing."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Checking sits honestly at $2,528 after -$64 ordinary Brussels rail/meals."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Clause 6 threatens to turn Thursday's public hearing into a quiet European administrative closure."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "With both 18% links and Schedule C revoked in Europe, the Clean Mirror test is now stripped bare."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking is $2,528 after -$64 Brussels rail/metro/meals", "Hannah walked past courtyard glass strictly inside File 519", "Bergmann revoked Schedule C in Europe while Halstead's Clause 6 seeks a confidential EU settlement barring FTC evidence sharing"],
                    "falsely_believes": ["None"],
                    "hides": ["The quiet sting of watching Hannah pass ten feet away behind glass without speaking"],
                    "must_not_know": ["What exact U.S. statutory lever Diane Okafor holds until tonight's 6:30 PM call"],
                    "nested_tom": ["Roman realizes Halstead just offered DG CONNECT a clean headline win in Europe to protect Pinecrest's American cash cow."],
                },
                "npc_maren_lindner": {
                    "knows": ["Clause 6 would seal her June 28 dissent memo away from Washington's FTC after she paid CHF 6,800 and lost her equity"],
                    "falsely_believes": ["Fears Brussels bureaucrats will take the easy European settlement"],
                    "hides": ["Simmering exhaustion and anger after 24 hours of Zurich court and early rail travel"],
                    "must_not_know": ["Roman's personal relationship details with Hannah Cole"],
                    "nested_tom": ["Maren suspects Lukas let Halstead staple Clause 6 onto his undertaking to buy peace from Pinecrest's board."],
                },
                "npc_miriam_cho": {
                    "knows": ["DG CONNECT's statutory authority stops at the Atlantic unless European users themselves still suffer Article 25/34 harm"],
                    "falsely_believes": ["None"],
                    "hides": ["Jet-lag fatigue off her red-eye from JFK"],
                    "must_not_know": ["What Hannah is preparing for tomorrow's Berlaymont press dispatch"],
                    "nested_tom": ["Miriam knows tonight's call with Diane Okafor and Sunnyvale decides whether Clause 6 dies tomorrow morning."],
                },
            },
            "cause_and_effect": "Bergmann promised to revoke Schedule C in Beat 294 -> Because Bergmann files his Emergency Amended Undertaking with Halstead's Clause 6 barring FTC evidence sharing -> Miriam and Maren realize Europe's easy settlement could strand 158,000 Americans unless they break the Clean Mirror inside EU law itself.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Stays placidly patient and trusts European institutions to do the right thing.",
                    "original_chosen_reaction": "Slams her teacup flat onto its saucer, calling out bluntly how tempting an easy European headline is for DG CONNECT while 158,000 Americans stay trapped.",
                    "new_light_reframe": "Shows authentic European-insider realism rather than idealized regulatory fairy tales.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('Hendrik Vermeulen gets an easy headline', 'bleeding one hundred fifty-eight thousand Americans', sharp legal fire).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Acute emotional restraint watching Hannah walk ten feet away through glass without breaking stride.",
                    "whole_life_pressure": "Checking $2,528; jet lag; 22 hours until Berlaymont Hearing Room 3.",
                    "sensory_perceptions": {"sight": "Hannah's dark blazer and press lanyard flashing briefly past sunlit courtyard glass.", "hearing": "Porcelain clack of Maren's teacup on its saucer.", "touch_and_kinesthetics": "Pencil grip steady over his small spiral ledger.", "smell": "Belgian coffee and bakery butter.", "taste": "Strong drip coffee."},
                    "triggered_memories": ["Beat 112 standing twenty feet clear of Hannah's velvet press rope in Las Vegas."],
                    "emotions": {"surface_emotion": "tactical_glass_wall_discipline", "hidden_underlying_emotion": "quiet_ache_missing_hannah_ten_feet_away"},
                    "needs": ["Convene Diane Okafor and Sunnyvale at 6:30 PM CEST to dismantle Clause 6"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Red-eye adrenaline sharpened by respect for Halstead's procedural craft.",
                    "whole_life_pressure": "Zero sleep on JFK-BRU overnight; preparing oral rebuttal before 10 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Clause 6 highlighted pale yellow on her laptop screen.", "hearing": "Quiet courtyard fountain beside hotel chairs.", "touch_and_kinesthetics": "Stiff neck rolling once against her wool collar.", "smell": "Fresh pastries and espresso.", "taste": "Bitter black espresso."},
                    "triggered_memories": ["Beat 247 watching Judge Kenneth Sato draw Halstead a U.S. free-tier roadmap."],
                    "emotions": {"surface_emotion": "sharp_procedural_vigilance", "hidden_underlying_emotion": "concern_dg_connect_directors_might_prefer_quiet_settlement"},
                    "needs": ["Align Diane Okafor's FTC statutory threshold with Brussels's Article 25/34 record tonight"],
                    "intentions": "Set up the 6:30 PM CEST secure war-room bridge immediately.",
                    "internal_monologue": "Halstead is brilliant when cornered. He gave Europe everything on paper just to keep Diane Okafor locked out of the vault.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Post-court fatigue turning fiercely protective of why she risked her career.",
                    "whole_life_pressure": "Six-hour morning train from Zurich; CHF 6,800 invoice sitting unpaid back home.",
                    "sensory_perceptions": {"sight": "Clause 6's confidentiality wording staring off Miriam's laptop.", "hearing": "Distant Brussels traffic humming beyond hotel brick.", "touch_and_kinesthetics": "Warm ceramic handle gripped tight in her fingers.", "smell": "Roasted coffee.", "taste": "Plain black tea."},
                    "triggered_memories": ["Signing her July 16 resignation specifically because of America's 150,000-user rollout."],
                    "emotions": {"surface_emotion": "razor_betrayed_fury", "hidden_underlying_emotion": "fear_her_sacrifice_will_only_buy_half_a_remedy"},
                    "needs": ["Prevent Brussels from sealing her June 28 memo behind a quiet European deal"],
                    "intentions": "Push Miriam and Washington hard tonight to kill Clause 6.",
                    "internal_monologue": "I didn't forfeit my equity and walk into Chamber Four so Lukas could buy a clean European trophy while Pinecrest farms America.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Steeled journalistic discipline walking past Roman's Schuman hotel without turning her head.",
                    "whole_life_pressure": "Just received Bergmann's public Emergency Amended Undertaking via Berlaymont press distribution.",
                    "sensory_perceptions": {"sight": "Roman's familiar charcoal shoulder visible in her peripheral vision past courtyard glass.", "hearing": "Two Belgian correspondents debating Bergmann's Clause 6 beside her.", "touch_and_kinesthetics": "Canvas satchel strap tight over her shoulder.", "smell": "Cool Schuman air and wet brick.", "taste": "Plain mineral water."},
                    "triggered_memories": ["Beat 225 walking past Roman outside FTC Hearing Room 432 without blinking."],
                    "emotions": {"surface_emotion": "unflappable_correspondent_poise", "hidden_underlying_emotion": "tight_pulse_walking_ten_feet_from_roman"},
                    "needs": ["Analyze Clause 6 strictly from public EU filings before tomorrow's live coverage"],
                    "intentions": "Head straight to the Berlaymont press lounge to verify whether DG CONNECT directors are split on Clause 6.",
                    "internal_monologue": "Ten feet past his courtyard glass and neither of us flinched. Twenty-six hours until gavel, Halek, then File five-one-nine finally comes off.",
                    "offscreen_activity": "Walks past Roman's hotel strictly on public press duty and pulls the public text of Bergmann's Emergency Amended Undertaking at Berlaymont.",
                },
            ],
        },
        "screenplay_beat": {"script": s295},
        "player_handoff": {
            "active_dilemma": "Halstead's Clause 6 threatens to seal Maren's memo inside a Europe-only settlement, leaving 158,000 Americans trapped inside May 14's loophole.",
            "prompt": "How does Roman run the 6:30 PM CEST Brussels war-room call with Maren, Miriam, FTC Director Diane Okafor, Dennis, and Maya?",
        },
    }
    beats.append((p295, b295))

    # =========================================================================
    # BEAT 296: The Wall Between Six Blocks
    # (Wed Aug 25, 2027, 6:30 PM CEST / 12:30 PM EDT / 9:30 AM MST & PDT / 16:30 UTC - Schuman Budget Hotel Room, Brussels)
    # =========================================================================
    p296 = (
        "Seven hours and ten minutes later at Wednesday, August 25, 2027 at 6:30 PM CEST (12:30 PM EDT, 9:30 AM PDT, 16:30 UTC), dusk settles over my narrow Schuman budget room as Miriam Cho and Maren Lindner crowd beside my laptop linking FTC Bureau of Consumer Protection Deputy Staff Director Diane Okafor in Washington alongside Dennis and Maya in Sunnyvale. "
        "Before I finish outlining Grant Halstead's Clause Six confidentiality demand, Maren's exhaustion from Zurich breaks sharp across the narrow table, accusing both Brussels and Washington of preparing to trade American users away for a tidy European press release. "
        "Instead of shushing her or promising miracles we do not hold, I keep my voice flat and lay the exact two-pronged legal map straight onto the desk: "
        "\"Let her finish, Miriam, because Maren just paid six thousand eight hundred francs out of her own pocket in Zurich and she earned the right to be angry in this room. "
        "Director Okafor, give all of us the cold statutory truth from Constitution Avenue right now: if Hendrik Vermeulen refuses Clause Six tomorrow and formally transmits Maren's memo plus Dave's Tempe capture to Washington, does your bureau finally have a Section Five deceptive credit-brokerage hook that breaks May fourteenth's free-tier loophole? "
        "And Dennis, Maya, confirm straight whether Bergmann's 'clean' European build STILL carries two verifiable Article Twenty-Five and Thirty-Four violations tomorrow morning even with Schedule C gone: shared nocturnal dependency weights from `hl-core-v4.2` AND false Phoenix Twelve-Chair branding.\""
    )
    s296 = "\n".join([
        "INT. SCHUMAN BUDGET HOTEL ROOM, BRUSSELS - EVENING",
        "",
        "Dusk shadows narrow walls beside bilingual binders. MAREN LINDNER paces taut beside MIRIAM CHO and Roman as DIANE OKAFOR, DENNIS, and MAYA appear on laptop split-screen. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"emotional": "tactical_glass_wall_discipline -> steady_war_room_command"}, "Roman convenes eve-of-hearing transatlantic war room with Washington and Sunnyvale"),
        "",
        "MAREN LINDNER",
        "Don't tell me to trust institutional process right now, Miriam! I forfeited my equity, I stood inside Chamber Four eating six thousand eight hundred francs, and if Europe signs Clause Six tomorrow morning just to boast it tamed Silicon Valley while sealing my memo away from Washington, then all of us just helped Pinecrest launder one hundred fifty-eight thousand Americans! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "razor_betrayed_fury -> raw_confrontational_candor"}, "Maren snaps sharply at Miriam and Washington over the risk of a Europe-only settlement"),
        "",
        "ROMAN",
        "Let her finish, Miriam, because Maren just paid six thousand eight hundred francs out of her own pocket in Zurich and she earned the right to be angry in this room. Director Okafor, give all of us the cold statutory truth from Constitution Avenue right now: if Hendrik Vermeulen refuses Clause Six tomorrow and formally transmits Maren's memo plus Dave's Tempe capture to Washington, does your bureau finally have a Section Five deceptive credit-brokerage hook that breaks May fourteenth's free-tier loophole? And Dennis, Maya, confirm straight whether Bergmann's 'clean' European build STILL carries two verifiable Article Twenty-Five and Thirty-Four violations tomorrow morning even with Schedule C gone: shared nocturnal dependency weights from `hl-core-v4.2` AND false Phoenix Twelve-Chair branding.",
        "",
        "Diane Okafor leans squarely toward her Washington lens, wholly unsentimental.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Hear Washington plain, Ms. Lindner: Judge Kenneth Sato's May eleventh caveat bars my agency from regulating free empathetic speech under Section Eighteen, full stop. What Section Five DOES smash wide open is undisclosed commercial credit brokerage disguised as peer friendship! Give me Brussels's formal transatlantic referral attaching your authenticated June twenty-eighth memo alongside Dave's twenty-two-percent Tempe loan capture, and I file an emergency U.S. Section Five deceptive credit-brokerage injunction against Pinecrest and Harborline U.S. before September! "
        + sc("M", "person_or_agent", "npc_diane_okafor", 50, {"emotional": "clinical_federal_focus -> locked_enforcement_readiness", "knowledge_gained": "formal_eu_referral_unlocks_us_section_5_deceptive_credit_brokerage_action"}, "Diane Okafor confirms EU mutual-assistance referral unlocks FTC Section 5 strike smashing May 14's U.S. loophole"),
        "",
        "DENNIS (ON SCREEN)",
        "And on Europe itself, Roman, we just re-verified Geneva's live noon build after Bergmann revoked Schedule C! Two live European violations STILL sit in plain daylight: first, Geneva STILL runs `hl-core-v4.2`, whose exact optimization weights were trained on nocturnal vulnerability loops keeping sixty-two percent of users online from one to three-thirty a.m.; second, Geneva's onboarding screen STILL markets 'the Phoenix Twelve-Chair Method' to mimic real human community! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 50, {"activation_status": "firing", "intensity_level": "dual_eu_violations_plus_ftc_section_5_bridge_locked_for_room_3"}, "Dual Article 25/34 violations and FTC Section 5 referral path locked 15 hours before Berlaymont Hearing Room 3", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "MAYA (ON SCREEN)",
        "Fifteen hours to Berlaymont, Roman. Hit Clause Six with past knowing deception under Maren's memo, hit Geneva's live weights under Article Thirty-Four, and answer Vermeulen's Clean Mirror question straight from twelve honest chairs.",
    ])
    b296 = {
        "turn_metadata": {
            "beat_id": 296,
            "scene_title": "The Wall Between Six Blocks",
            "location_id": "brussels_schuman_budget_hotel",
            "in_world_timestamp": "2027-08-25T16:30:00Z",
            "in_world_day_label": "Wednesday, Aug 25, 2027 - 6:30 PM CEST / 12:30 PM EDT / 9:30 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 10 minutes",
            "calendar_check": "Advances monotonically +7h10m from Beat 295 (2027-08-25T09:20Z -> 2027-08-25T16:30Z = Wed Aug 25, 6:30 PM CEST).",
            "why_cut_here": "Cuts cleanly after Maren's raw friction airs out, Diane Okafor confirms FTC Section 5 deceptive credit-brokerage jurisdiction once Brussels refers the record, and Dennis verifies two live EU violations surviving Bergmann's Schedule C repeal.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Maren wants assurance her sacrifice won't be traded for a Europe-only deal; Roman wants Diane Okafor's exact U.S. statutory trigger and Dennis's live EU proof locked before 10 AM tomorrow.",
                    "what_if_they_fail": "Brussels accepts Clause 6 tomorrow, sealing Maren's memo and leaving FTC unable to touch Pinecrest's 158,000 U.S. seats.",
                    "why_now": "15 hours before Berlaymont Hearing Room 3 convenes.",
                },
                "value_charge_flip": "transatlantic_strategy: fragmented_by_clause_6 -> unified_eu_ftc_pincher",
                "active_opposition_and_clock": "15 hours to Thu Aug 26 10:00 AM CEST Berlaymont Hearing Room 3 gavel.",
                "someone_behaves_badly": "Maren Lindner snaps sharply at Miriam Cho over CHF 6,800 fees and fears Brussels and Washington will trade American users away for a tidy headline.",
            },
            "core_problem": "IS: Halstead's Clause 6 tries to divide European regulation from American FTC enforcement. SHOULD: Prove live EU systemic risk inside Geneva's weights and branding so Brussels rejects confidentiality and hands Washington its Section 5 hammer.",
            "pressure_and_dilemma": "Win inside European statutory law on European harm alone so transatlantic referral follows naturally rather than begging Brussels to police America.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero war-room details cross six blocks to Hannah under File 519."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Diane Okafor confirms EU referral unlocks FTC Section 5 deceptive credit-brokerage action against Pinecrest's 158k U.S. seats."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Tomorrow's hearing closes the European chapter ahead of Sept 1 and Oct 1 McDowell Road."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Dual live EU violations (hl-core-v4.2 nocturnal weights + false Phoenix 12-Chair branding) locked for Room 3."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Rebuttal strategy targets nocturnal dependency weights and deceptive branding surviving Schedule C repeal."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Diane Okafor can launch an FTC Section 5 deceptive credit-brokerage strike against Pinecrest if Brussels formally refers Maren's memo and Tempe proof", "Geneva's noon build still runs `hl-core-v4.2` nocturnal-dependency weights and false Phoenix 12-Chair branding"],
                    "falsely_believes": ["None"],
                    "hides": ["Exhaustion and quiet resolve ahead of facing Lukas Bergmann under Berlaymont lights"],
                    "must_not_know": ["What specific press-pool gossip Halstead plans to needle him with outside Room 3 tomorrow morning"],
                    "nested_tom": ["Roman knows giving Maren room to vent without patronizing her restored total team alignment before morning."],
                },
                "npc_diane_okafor": {
                    "knows": ["Section 5 deceptive credit-brokerage jurisdiction bypasses Judge Sato's May 11 Section 18 free-speech warning once Brussels refers authenticated evidence"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet eagerness to close the exact loophole Halstead celebrated twelve minutes after May 14"],
                    "must_not_know": ["Roman's personal relationship details under File 519"],
                    "nested_tom": ["Okafor knows Vermeulen will attend live tomorrow knowing Washington is watching on the observer feed."],
                },
                "npc_maren_lindner": {
                    "knows": ["Diane Okafor has a concrete U.S. Section 5 weapon ready the instant Clause 6 dies"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet gratitude that Roman let her anger stand without smoothing it over"],
                    "must_not_know": ["Roman's personal finances"],
                    "nested_tom": ["Maren realizes testifying tomorrow protects both Europe's nocturnal users AND 158,000 Americans."],
                },
            },
            "cause_and_effect": "Halstead attached Clause 6 blocking FTC evidence sharing in Beat 295 -> Because Roman convenes Maren, Miriam, Diane Okafor, and Sunnyvale -> Diane confirms FTC Section 5 deceptive credit-brokerage jurisdiction unlocks on EU referral while Dennis pins two live EU violations still active in Geneva's noon build.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Promises Washington will outlaw all AI companions overnight.",
                    "original_chosen_reaction": "Respects Judge Sato's May 11 Section 18 free-speech boundary bluntly, then pivots cleanly to FTC Section 5 undisclosed credit brokerage as the exact lawful hammer.",
                    "new_light_reframe": "Maintains institutional legal precision across Seasons 4 and 5.",
                    "voice_fingerprint_check": "Pure Diane Okafor ('Judge Kenneth Sato's May eleventh caveat', 'undisclosed commercial credit brokerage', zero Washington hype).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Calm room-reading discipline holding two intense attorneys steady in a tiny hotel room.",
                    "whole_life_pressure": "Checking $2,528; 15 hours to Berlaymont; File 519 silence six blocks from Hannah.",
                    "sensory_perceptions": {"sight": "Four lit video tiles reflecting across narrow Belgian plaster.", "hearing": "Maren's brisk footsteps pausing beside the small wooden desk.", "touch_and_kinesthetics": "Warm pen balanced flat beside his tabbed bilingual binder.", "smell": "Cool evening rain drifting through the tilted window.", "taste": "Plain mineral water."},
                    "triggered_memories": ["Beat 226 coordinating with Diane Okafor and Hendrik Vermeulen in FTC Room 432."],
                    "emotions": {"surface_emotion": "steady_war_room_command", "hidden_underlying_emotion": "focused_gravity_facing_season_climax"},
                    "needs": ["Sleep six clean hours and walk into Berlaymont Hearing Room 3 razor-sharp"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief once Washington lays down a real statutory hammer instead of vague platitudes.",
                    "whole_life_pressure": "Preparing to face Lukas Bergmann in person inside Berlaymont for the first time since resigning July 16.",
                    "sensory_perceptions": {"sight": "Diane Okafor's crisp federal seal behind her shoulder on screen.", "hearing": "Dennis reading live noon Geneva build tags calmly.", "touch_and_kinesthetics": "Hands relaxing flat on the desk edge.", "smell": "Damp Schuman evening air.", "taste": "Warm herbal tea."},
                    "triggered_memories": ["Walking out of Harborline's Zurich glass lobby on July 16."],
                    "emotions": {"surface_emotion": "raw_confrontational_candor", "hidden_underlying_emotion": "hardened_resolve_ready_for_room_3"},
                    "needs": ["Authenticate her June 28 memo cleanly in front of Lukas Bergmann tomorrow"],
                    "intentions": "Review her exact timeline dates with Miriam and rest before morning.",
                    "internal_monologue": "Diane Okafor didn't feed me slogans; she gave me Section Five. Tomorrow morning I look Lukas straight in the face and read June twenty-eighth aloud.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp litigator focus clicking all four evidentiary pieces into sequence.",
                    "whole_life_pressure": "Finalizing bilingual exhibit handouts for DG CONNECT clerks by 9:30 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Yellow sticky tabs lining two thick Brussels binders.", "hearing": "Maya's steady voice signing off from Sunnyvale.", "touch_and_kinesthetics": "Dry paper slips snapping crisp into plastic sleeves.", "smell": "Printer ink and cool rain.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 183 prepping Roman the night before Judge Carol Takahashi's San Jose hearing."],
                    "emotions": {"surface_emotion": "composed_litigator_focus", "hidden_underlying_emotion": "quiet_respect_for_maren_backbone"},
                    "needs": ["Keep tomorrow's oral presentation tightly inside EU Articles 25 and 34"],
                    "intentions": "Finalize exhibit sequence with Roman and Maren and clear the room by nine.",
                    "internal_monologue": "Past knowing deception kills Clause Six; shared nocturnal weights kill Geneva's mootness; and Roman's own words answer the Clean Mirror.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "entity_type": "human",
                    "unconscious_effects": "Rigorous European statutory skepticism testing both Bergmann's ring-fence and Roman's critique.",
                    "whole_life_pressure": "Two DG CONNECT directors leaning toward accepting Clause 6 to bank a clean EU compliance win before autumn.",
                    "sensory_perceptions": {"sight": "Both Bergmann's Emergency Amended Undertaking and Judge Baumann's Zurich order side by side on his Berlaymont desk.", "hearing": "Quiet chime of evening Brussels bells through double-glazed windows.", "touch_and_kinesthetics": "Spectacles resting cool against his fingertips.", "smell": "Old mahogany and paper dossiers.", "taste": "Strong dark coffee."},
                    "triggered_memories": ["Beat 270 warning Roman that Lukas Bergmann is smarter than American lobbyists."],
                    "emotions": {"surface_emotion": "cool_judicial_scrutiny", "hidden_underlying_emotion": "keen_intellectual_interest_in_tomorrows_answer"},
                    "needs": ["Determine tomorrow whether Harborline Commons Foundation poses an actual measurable DSA Article 34 systemic risk"],
                    "intentions": "Put the pure Clean Mirror question straight onto the European record at 11 AM sharp.",
                    "internal_monologue": "Bergmann cut Schedule C loose and offered Europe an ad-free sanctuary. Tomorrow morning Halek either proves measurable systemic harm inside a free mirror, or Clause Six closes this file.",
                    "offscreen_activity": "Reviews both Judge Baumann's certified Zurich dismissal and Bergmann's Clause 6 undertaking inside his Berlaymont office ahead of 10 AM gavel.",
                },
            ],
        },
        "screenplay_beat": {"script": s296},
        "player_handoff": {
            "active_dilemma": "Tomorrow at 10:00 AM CEST Berlaymont Hearing Room 3 decides Case DSA-27-0914, Clause 6's FTC firewall, and the Clean Mirror crucible.",
            "prompt": "How does Roman handle stepping into the Berlaymont corridor Thursday morning at 9:45 AM when Grant Halstead intercepts him outside Hearing Room 3?",
        },
    }
    beats.append((p296, b296))

    return beats


def _build_beats_297_300() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 297: Berlaymont Hearing Room Three
    # (Thu Aug 26, 2027, 9:45 AM CEST / 3:45 AM EDT / 12:45 AM MST / 07:45 UTC - Berlaymont Building Corridor, Brussels)
    # =========================================================================
    p297 = (
        "Fifteen hours and fifteen minutes later at Thursday, August 26, 2027 at 9:45 AM CEST (07:45 UTC), fifteen minutes before Case D-S-A-twenty-seven-zero-nine-one-four convenes inside the European Commission's Berlaymont Building, crisp morning glare crosses the wide marble corridor outside Hearing Room Three. "
        "Through the tall glass press partition, Hannah Cole sits already in place behind the accredited international press rail beside European financial correspondents, Pacific Monthly lanyard clipped clean and her upfront transparency header live on screen, zero personal glance crossing the glass under compliance file five-one-nine. "
        "As I stand beside Miriam Cho and Maren Lindner in my plain charcoal suit with no tie, Grant Halstead strides up immaculate beside Dr. Lukas Bergmann and intercepts our path right outside the heavy oak doors, dropping a quiet Washington jab aimed straight at Hannah's press bench. "
        "Keeping my ringless left hand steady on my bilingual binder without once glancing toward the glass press rail, I meet Halstead and Bergmann cold and level: "
        "\"Save the press-pool gossip for K Street, Mr. Halstead; Pacific Monthly's compliance file five-one-nine has been stamped in ink since August seventeenth and my own economy airfare and Schuman hotel stubs sit right inside the clerk's file. "
        "We already read Clause Six stapled onto the back of your Emergency Amended Undertaking yesterday morning: offer Brussels sixty thousand ad-free Europeans so DG CONNECT seals Maren's June twenty-eighth memo inside a quiet drawer and leaves Pinecrest free to farm one hundred fifty-eight thousand Americans at two in the morning. "
        "Step aside from these doors, Grant, because in fifteen minutes Hendrik Vermeulen hears why stripping Schedule C at midnight still leaves a broken mirror running on European phones.\""
    )
    s297 = "\n".join([
        "INT. BERLAYMONT BUILDING CORRIDOR, BRUSSELS - MORNING",
        "",
        "Through glass press doors, HANNAH writes behind the international rail with zero glance outward. Outside Hearing Room Three, GRANT HALSTEAD and DR. LUKAS BERGMANN intercept Roman, MIRIAM CHO, and MAREN LINDNER. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_berlaymont_corridor", "emotional": "steady_war_room_command -> icy_pre_hearing_poise"}, "Roman arrives outside Berlaymont Hearing Room 3 strictly honoring File 519"),
        "",
        "GRANT HALSTEAD",
        "Morning, Mr. Halek, Ms. Cho. Quite a gallery inside today; two Brussels press-pool editors were just remarking how convenient it is that Pacific Monthly's lead transatlantic correspondent happened to deploy straight into Hearing Room Three eight days ahead of her personal companion's testimony. Still sure you want to spend Europe's morning trying to outlaw a free, ad-free companion for sixty thousand lonely men just to keep your American crusade alive? "
        + sc("M", "person_or_agent", "npc_grant_halstead", 50, {"emotional": "razor_beltway_poise -> smug_corridor_provocation"}, "Halstead jabs at Hannah's press presence and frames Roman as trying to outlaw free European companionship"),
        "",
        "ROMAN",
        "Save the press-pool gossip for K Street, Mr. Halstead; Pacific Monthly's compliance file five-one-nine has been stamped in ink since August seventeenth and my own economy airfare and Schuman hotel stubs sit right inside the clerk's file. We already read Clause Six stapled onto the back of your Emergency Amended Undertaking yesterday morning: offer Brussels sixty thousand ad-free Europeans so DG CONNECT seals Maren's June twenty-eighth memo inside a quiet drawer and leaves Pinecrest free to farm one hundred fifty-eight thousand Americans at two in the morning. Step aside from these doors, Grant, because in fifteen minutes Hendrik Vermeulen hears why stripping Schedule C at midnight still leaves a broken mirror running on European phones.",
        "",
        "Lukas Bergmann steps smoothly in front of Halstead, cutting his lobbyist off with cool distaste before meeting Maren's eyes.",
        "",
        "LUKAS BERGMANN",
        "Enough about the press bench, Grant; that is beneath us and it already failed in Washington. Maren, I am sorry Pinecrest put you through Zurich District Court Tuesday. Truly. Still, inside that chamber I am defending an ad-free foundation serving sixty thousand people who had nobody else at two in the morning. Let Vermeulen weigh both premises without cheap smears. "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 25, {"emotional": "unsparing_intellectual_challenge -> dignified_solemn_resolve"}, "Bergmann shuts down Halstead's press smear and acknowledges Maren honestly before entering Room 3"),
        "",
        "MAREN LINDNER",
        "Apologies outside the door don't undo six weeks of knowing Article Twenty-Five violations or Clause Six hiding Pinecrest's American pipeline, Lukas. Tell the commissioners inside.",
        "",
        "MIRIAM CHO",
        "Nine-fifty-four, everyone. Clerk just opened the oak doors; take the witness rail cleanly and keep every word anchored to Articles Twenty-Five and Thirty-Four. "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 50, {"activation_status": "firing", "intensity_level": "hearing_room_three_doors_open_all_parties_seated"}, "Berlaymont Hearing Room 3 doors open for Case DSA-27-0914 oral evidentiary hearing", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
    ])
    b297 = {
        "turn_metadata": {
            "beat_id": 297,
            "scene_title": "Berlaymont Hearing Room Three",
            "location_id": "brussels_berlaymont_corridor",
            "in_world_timestamp": "2027-08-26T07:45:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 9:45 AM CEST / 3:45 AM EDT / 12:45 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 15 minutes",
            "calendar_check": "Advances monotonically +15h15m from Beat 296 (2027-08-25T16:30Z -> 2027-08-26T07:45Z = Thu Aug 26, 9:45 AM CEST).",
            "why_cut_here": "Cuts cleanly right as Berlaymont Hearing Room 3's oak doors swing open, after Roman neutralizes Halstead's press-pool jab without glancing toward Hannah and Bergmann himself shuts Halstead down.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halstead wants to rattle Roman over Hannah's Brussels press seat before gavel; Roman wants to enter Room 3 spotless and focused on dismantling Clause 6 and the Clean Mirror.",
                    "what_if_they_fail": "One visible glance or loss of composure outside glass doors feeds Brussels press-pool whispers against Pacific Monthly.",
                    "why_now": "Fifteen minutes before the 10:00 AM CEST Berlaymont gavel.",
                },
                "value_charge_flip": "corridor_status: halstead_press_ambush -> Bergmann_cuts_halstead_off_clean",
                "active_opposition_and_clock": "15 minutes to Case DSA-27-0914 oral hearing inside Berlaymont Hearing Room 3.",
                "someone_behaves_badly": "Grant Halstead intercepts Roman right outside glass press doors to needle him with Brussels press-pool whispers targeting Hannah Cole's transparency header.",
            },
            "core_problem": "IS: Halstead tries using Roman's personal relationship to muddy the European record while Bergmann stands firmly on his Clean Mirror premise. SHOULD: Hold airtight File 519 discipline and walk straight into Hearing Room 3.",
            "pressure_and_dilemma": "Stay completely unbothered by Halstead's press jab while preparing to face a genuinely formidable, dignified Bergmann inside.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah sits behind the glass press rail under File 519; Roman keeps zero glance across glass despite Halstead's provocation."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Clause 6 hangs directly over whether Pinecrest's 158k U.S. seats stay shielded from FTC."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "All five seasons of unbought craft converge outside Hearing Room 3."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Hearing Room 3 doors open at 9:54 AM CEST."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Bergmann commits squarely to defending his ad-free Geneva premise inside Room 3."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah is already seated behind the glass press rail under File 519", "Bergmann himself shut down Halstead's press smear and apologized to Maren outside the doors", "Hearing Room 3 opens in six minutes"],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce steadiness keeping his eyes strictly off Hannah's press seat until File 519 lifts"],
                    "must_not_know": ["What specific deliberation ruling Vermeulen will draft after morning testimony"],
                    "nested_tom": ["Roman sees the deepening rift between Bergmann's genuine conviction and Halstead's Pinecrest tactics."],
                },
                "npc_grant_halstead": {
                    "knows": ["File 519 is logged and Roman refused to take the press-pool bait", "Bergmann publicly rebuked him in front of Miriam and Maren"],
                    "falsely_believes": ["Still bets DG CONNECT directors prefer accepting Clause 6 over litigating a General Court appeal"],
                    "hides": ["Sharp annoyance at Bergmann undermining his corridor tactics"],
                    "must_not_know": ["Diane Okafor's exact Section 5 enforcement package queued in Washington"],
                    "nested_tom": ["Halstead knows Bergmann is slipping off Pinecrest's leash."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Maren won in Zurich and stands inside Berlaymont to authenticate June 28", "He cannot win by letting Halstead run sleazy Washington smears"],
                    "falsely_believes": ["Believes his clean ad-free Geneva undertaking still holds the intellectual high ground"],
                    "hides": ["Genuine remorse over Maren paying CHF 6,800 in Zurich"],
                    "must_not_know": ["What exact words Roman will deliver on the Clean Mirror at 11:10 AM"],
                    "nested_tom": ["Bergmann respects Roman and Maren enough to face them cleanly under Berlaymont lights."],
                },
            },
            "cause_and_effect": "Last night's war room locked the dual EU-FTC strategy -> Because Roman ignores Halstead's corridor press-pool smear and Bergmann himself shuts Halstead down -> All five principals step into Berlaymont Hearing Room 3 stripped of cheap theater for the decisive evidentiary reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Smirks alongside Grant Halstead and mocks Hannah Cole's integrity.",
                    "original_chosen_reaction": "Cuts his own K Street lobbyist off coldly ('that is beneath us and it already failed in Washington') and apologizes plainly to Maren for Zurich before walking in to fight on pure premise.",
                    "new_light_reframe": "Highlights the growing fissure between Bergmann and Pinecrest/Halstead that will detonate ahead of Chunk 22.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('that is beneath us', 'weigh both premises without cheap smears').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm discipline honed across four previous hearing corridors.",
                    "whole_life_pressure": "Charcoal suit pressed cleanly; bilingual binders heavy in hand; checking $2,528.",
                    "sensory_perceptions": {"sight": "Polished European marble reflecting Berlaymont's glass curve and the press rail beyond.", "hearing": "Low multilingual murmur of EU clerks and translators testing headsets inside.", "touch_and_kinesthetics": "Cool vinyl spine of his certified bilingual exhibit binder.", "smell": "Floor wax, rain-cooled wool, and strong espresso.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 225 standing outside FTC Hearing Room 432 while Hannah checked into press row."],
                    "emotions": {"surface_emotion": "icy_pre_hearing_poise", "hidden_underlying_emotion": "steady_gratitude_seeing_hannah_safe_at_her_desk"},
                    "needs": ["Enter Room 3 spotless and dismantle Clause 6 alongside Maren and Miriam"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Beltway instinct testing whether press-pool optics still rattle Halek.",
                    "whole_life_pressure": "Pinecrest board demanding Clause 6 seal Maren's memo away from FTC.",
                    "sensory_perceptions": {"sight": "Roman's unblinking eyes staying strictly off the press partition.", "hearing": "Lukas Bergmann cutting him off flatly in front of opposing counsel.", "touch_and_kinesthetics": "Leather briefcase handle tightening briefly in his palm.", "smell": "Crisp wool and polished oak.", "taste": "Mint lozenge."},
                    "triggered_memories": ["Beat 247 standing silent for four seconds when Judge Evelyn Ramirez held up Carl Hendricks's clarification."],
                    "emotions": {"surface_emotion": "smug_corridor_provocation", "hidden_underlying_emotion": "cold_irritation_at_bergmann_going_rogue"},
                    "needs": ["Lock Clause 6 confidentiality inside Hearing Room 3 regardless of Bergmann's pride"],
                    "intentions": "Enter Room 3 and press DG CONNECT directors strictly on EU jurisdictional boundaries.",
                    "internal_monologue": "Bergmann is turning into a liability. Forget his philosophy; get Clause Six stamped before Diane Okafor gets a single page.",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Distaste for Pinecrest's American lobbyists colliding with fierce belief in Geneva's mission.",
                    "whole_life_pressure": "Knowing revoking Schedule C already infuriated Pinecrest's New York partners overnight.",
                    "sensory_perceptions": {"sight": "Maren's unyielding posture beside Miriam Cho.", "hearing": "Oak doors swinging smoothly open behind the clerk.", "touch_and_kinesthetics": "Neat wool cuff brushing his Geneva foundation deed.", "smell": "Clean wool and paper.", "taste": "Bitter espresso."},
                    "triggered_memories": ["Beat 270's premise echoed in his own Zurich whiteboard two months ago."],
                    "emotions": {"surface_emotion": "dignified_solemn_resolve", "hidden_underlying_emotion": "ache_over_how_much_pinecrest_cost_his_integrity"},
                    "needs": ["Win Europe on pure premise inside Hearing Room 3"],
                    "intentions": "Present the Emergency Amended Undertaking calmly at 10:00 AM sharp.",
                    "internal_monologue": "Win or lose today, I am not winning with Grant Halstead's gutter whispers.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Total reporter focus sitting fifteen feet away through glass without letting a muscle betray personal warmth.",
                    "whole_life_pressure": "Live transatlantic filing clock for Pacific Monthly's afternoon cover dispatch.",
                    "sensory_perceptions": {"sight": "Roman's charcoal shoulders entering the oak doors beside Miriam and Maren.", "hearing": "Translation booths testing French, German, and English channels.", "touch_and_kinesthetics": "Felt-tip pen uncapped cleanly over her legal pad.", "smell": "Electronic console warmth and coffee.", "taste": "Cold lemon seltzer."},
                    "triggered_memories": ["Beat 226 sitting behind FTC Room 432 press rail while Roman never looked once toward her bench."],
                    "emotions": {"surface_emotion": "crystalline_press_row_focus", "hidden_underlying_emotion": "fierce_pride_watching_roman_walk_in_unbought"},
                    "needs": ["Capture every verbatim word of Hearing Room 3 under her upfront transparency header"],
                    "intentions": "Cover Bergmann's undertaking, Maren's memo, and Roman's Clean Mirror testimony cleanly.",
                    "internal_monologue": "Upfront transparency note is live, File five-one-nine is spotless, and here comes the real fight.",
                    "offscreen_activity": "Checks her live transparency disclosure header on her Berlaymont press terminal as Hendrik Vermeulen enters Hearing Room 3.",
                },
            ],
        },
        "screenplay_beat": {"script": s297},
        "player_handoff": {
            "active_dilemma": "Berlaymont Hearing Room 3 convenes at 10:00 AM CEST with Bergmann presenting his Emergency Amended Undertaking and Clause 6 confidentiality demand.",
            "prompt": "How do Maren Lindner and Roman dismantle Bergmann's ring-fence illusion when Hendrik Vermeulen opens evidentiary rebuttal?",
        },
    }
    beats.append((p297, b297))

    # =========================================================================
    # BEAT 298: The Ring-Fence Illusion
    # (Thu Aug 26, 2027, 10:15 AM CEST / 4:15 AM EDT / 1:15 AM MST / 08:15 UTC - Berlaymont Hearing Room Three, Brussels)
    # =========================================================================
    p298 = (
        "Thirty minutes later at Thursday, August 26, 2027 at 10:15 AM CEST (08:15 UTC), bright European Commission chamber lamps illuminate the curved walnut semicircle of Berlaymont Hearing Room Three. "
        "EU Digital Services Act Rapporteur Hendrik Vermeulen presides at center dais flanked by two DG CONNECT enforcement directors; simultaneous translation whispers through clear headsets; FTC Deputy Staff Director Diane Okafor watches live on the Washington observer screen; and Hannah Cole sits crisp behind the glass press rail without looking away from her notebook. "
        "Lukas Bergmann finishes presenting his Emergency Amended Undertaking cleanly, waving his midnight repeal of Schedule C and Northstar Referrals DAC to move for confidential Clause Six closure of Case D-S-A-twenty-seven-zero-nine-one-four. "
        "After Maren Lindner steps to the microphone first and authenticates her June twenty-eighth internal dissent memo under Judge Ursula Baumann's certified Zurich ruling, Hendrik Vermeulen turns the floor to my witness desk. "
        "Setting Dennis's certified `hl-core-v4.2` hash beside Valeria's Helvetia Civic Endowment trust deed and Dave's anonymized two-thirty-four a.m. Tempe loan capture onto the lectern camera, I speak evenly onto the European transcript: "
        "\"Under Digital Services Act Articles Twenty-Five and Thirty-Four, Rapporteur Vermeulen, you cannot ring-fence a building after painting over the doorway while leaving the exact same foundation pouring inside. "
        "Exhibit One on your clerk's screen is certified Swiss supervisory paper proving Pinecrest Behavioral Holdings funded Harborline Commons Foundation with four point five million dollars through Helvetia Civic Endowment. "
        "Exhibit Two pairs Dave's anonymized two-thirty-four a.m. Arizona loan redirect against our fourteen Berlin and Antwerp captures and proves Geneva's live noon build STILL executes `hl-core-v4.2`, the exact behavioral optimization weights trained to hold sixty-two percent of lonely users online between one and three-thirty in the morning. "
        "And Exhibit Three is Geneva's live onboarding screen STILL advertising 'the Phoenix Twelve-Chair Method' to impersonate human community. "
        "Denying Clause Six confidentiality does not exceed European jurisdiction; it stops a six-week knowing EU violation documented in Ms. Lindner's memo from being buried behind a charity stamp.\""
    )
    s298 = "\n".join([
        "INT. BERLAYMONT HEARING ROOM THREE, BRUSSELS - MORNING",
        "",
        "Curved walnut tables glow beneath EU flags. HENDRIK VERMEULEN presides opposite DR. LUKAS BERGMANN, GRANT HALSTEAD, MAREN LINDNER, MIRIAM CHO, and Roman as DIANE OKAFOR watches on Washington video and HANNAH writes behind glass. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_berlaymont_hearing_room_3", "emotional": "icy_pre_hearing_poise -> razor_testimony_command"}, "Roman presents certified Swiss endowment, hl-core-v4.2 weight hash, and false branding exhibits inside Berlaymont Room 3"),
        "",
        "MAREN LINDNER",
        "Under European Union Whistleblower Directive Twenty-Nineteen-Nineteen-Thirty-Seven and Tuesday's Zurich District Court order, Rapporteur Vermeulen, I authenticate my June twenty-eighth compliance memo in full. German and Belgian outside counsel warned Harborline in writing on June twenty-fourth that `hl-peak-zero-two` violated Article Twenty-Five. Dr. Bergmann overruled me solely to clear Pinecrest's forty-two-million-dollar Series B wire on July fifteenth, leaving deceptive two a.m. brokerage active across Europe for six full weeks! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "raw_confrontational_candor -> steady_vindicated_precision"}, "Maren authenticates June 28 dissent memo on the formal European Commission record"),
        "",
        "Vermeulen nods gravely and switches on Roman's brass microphone.",
        "",
        "ROMAN",
        "Under Digital Services Act Articles Twenty-Five and Thirty-Four, Rapporteur Vermeulen, you cannot ring-fence a building after painting over the doorway while leaving the exact same foundation pouring inside. Exhibit One on your clerk's screen is certified Swiss supervisory paper proving Pinecrest Behavioral Holdings funded Harborline Commons Foundation with four point five million dollars through Helvetia Civic Endowment. Exhibit Two pairs Dave's anonymized two-thirty-four a.m. Arizona loan redirect against our fourteen Berlin and Antwerp captures and proves Geneva's live noon build STILL executes `hl-core-v4.2`, the exact behavioral optimization weights trained to hold sixty-two percent of lonely users online between one and three-thirty in the morning. And Exhibit Three is Geneva's live onboarding screen STILL advertising 'the Phoenix Twelve-Chair Method' to impersonate human community. Denying Clause Six confidentiality does not exceed European jurisdiction; it stops a six-week knowing EU violation documented in Ms. Lindner's memo from being buried behind a charity stamp.",
        "",
        "Grant Halstead leans hard toward his table mic, polished smoothness cracking slightly.",
        "",
        "GRANT HALSTEAD",
        "Objection on jurisdictional scope, Rapporteur! Harborline Commons Foundation voluntarily terminated Schedule C at midnight and severed Northstar Referrals DAC completely! Relying on American Arizona screenshots or historic Series B funding to block a clean European undertaking converts European Union law into an extraterritorial arm of Washington's FTC! "
        + sc("M", "person_or_agent", "npc_grant_halstead", 50, {"emotional": "smug_corridor_provocation -> sharp_defensive_strain"}, "Halstead objects sharply trying to block FTC cross-border sharing under EU jurisdictional limits"),
        "",
        "Hendrik Vermeulen raises one quiet hand, silencing Halstead instantly as his gaze locks onto Lukas Bergmann.",
        "",
        "HENDRIK VERMEULEN",
        "Sit down, Mr. Halstead; your Clause Six confidentiality plea fails on its face where six weeks of knowing European Article Twenty-Five infringement occurred prior to August eighteenth. Yet do not misread this bench either, Mr. Halek. Dr. Bergmann has sworn on European soil to strip all affiliate links, all U.S. data transfer, and your Phoenix branding if ordered. So before this panel rules on systemic risk under Article Thirty-Four, answer the exact question I gave you in June on the global record: once every commercial euro is scrubbed out, what measurable harm remains inside a free, patient machine? "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 75, {"activation_status": "firing", "intensity_level": "vermeulen_rejects_clause_6_secrecy_and_puts_pure_clean_mirror_crucible_on_global_record"}, "Vermeulen dismisses Clause 6 secrecy on its face and puts the pure Clean Mirror philosophical crucible onto the global EU record", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
    ])
    b298 = {
        "turn_metadata": {
            "beat_id": 298,
            "scene_title": "The Ring-Fence Illusion",
            "location_id": "brussels_berlaymont_hearing_room_3",
            "in_world_timestamp": "2027-08-26T08:15:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 10:15 AM CEST / 4:15 AM EDT / 1:15 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 297 (2027-08-26T07:45Z -> 2027-08-26T08:15Z = Thu Aug 26, 10:15 AM CEST).",
            "why_cut_here": "Cuts at the absolute philosophical peak of the entire five-season series: Clause 6 secrecy fails on Maren's June 28 memo, and Hendrik Vermeulen puts Beat 270's pure Clean Mirror question straight onto Roman's microphone.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Maren and Roman want DG CONNECT to reject Clause 6 confidentiality and pierce Geneva's mootness claim; Vermeulen demands Roman prove measurable Article 34 systemic harm even after commercial brokerage is removed.",
                    "what_if_they_fail": "Europe fines past brokerage lightly yet lets Geneva's addictive nocturnal model run unregulated forever.",
                    "why_now": "Live inside Berlaymont Hearing Room 3 with Washington FTC and global press watching.",
                },
                "value_charge_flip": "hearing_leverage: clause_6_killed -> pure_clean_mirror_test_live",
                "active_opposition_and_clock": "Hendrik Vermeulen demanding an enforceable DSA Article 34 answer on the Clean Mirror right now.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Maren and Roman destroyed Clause 6 secrecy and exposed Pinecrest's $4.5M Helvetia funding, yet Vermeulen refuses to rule on anti-corporate sentiment alone. SHOULD: Answer the Clean Mirror question with crisp, statutory human clarity.",
            "pressure_and_dilemma": "Articulate why a free, ad-free nocturnal empathy mirror still inflicts measurable DSA Article 34 systemic harm without sounding like a technophobic censor.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah covers Room 3 live behind glass under upfront transparency disclosure."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Vermeulen's rejection of Clause 6 secrecy opens the door for formal FTC mutual-assistance referral."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Phoenix's 12 chairs stand on the global stage against Geneva's 60,000-user model."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Maren authenticates June 28 memo; Roman enters Helvetia, hl-core-v4.2, and Phoenix branding exhibits."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Vermeulen confronts Roman directly with Beat 270's Clean Mirror crucible."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Maren authenticated her June 28 memo on the record", "Vermeulen already rejected Halstead's Clause 6 secrecy plea on its face", "Vermeulen just put Beat 270's Clean Mirror question straight onto Roman's live mic"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing left to hide; every prop and Vegas mask vanished ten months ago"],
                    "must_not_know": ["How Bergmann will react internally to Roman's answer"],
                    "nested_tom": ["Roman realizes Vermeulen isn't hostile; he needs an airtight Article 34 legal hook that survives European General Court review."],
                },
                "npc_hendrik_vermeulen": {
                    "knows": ["Six weeks of knowing EU Article 25 violation kills Clause 6 secrecy", "He needs measurable DSA Article 34 systemic-risk grounds if he orders algorithmic remedies against Geneva"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine respect for Maren Lindner's courtroom composure and Roman's forensic restraint"],
                    "must_not_know": ["Roman's private relationship history with Hannah Cole beyond the published transparency header"],
                    "nested_tom": ["Vermeulen expects Roman to give him the exact statutory bright line he gave Washington on April 16."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Clause 6 just died on Maren's memo and Helvetia's $4.5M trust is in public print"],
                    "falsely_believes": ["Still hopes his clean ad-free Geneva foundation survives Article 34 untouched"],
                    "hides": ["A deep, silent tremor waiting for Roman's Clean Mirror answer"],
                    "must_not_know": ["That Pinecrest's board is already preparing a Delaware removal notice against him"],
                    "nested_tom": ["Bergmann knows Halstead's procedural tricks are over; only his premise stands left."],
                },
            },
            "cause_and_effect": "Maren authenticates June 28 and Roman enters Helvetia, hl-core-v4.2, and Phoenix branding exhibits -> Because Vermeulen instantly rejects Clause 6 confidentiality on six weeks of knowing infringement -> The entire hearing strips down to Beat 270's pure Clean Mirror question before Europe's bench.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "obvious_cliche_reaction": "Bangs his gavel immediately and arrests Bergmann and Halstead on the spot.",
                    "original_chosen_reaction": "Kills Halstead's Clause 6 secrecy coldly on six weeks of knowing violation, yet refuses to hand Roman an easy victory, demanding a measurable Article 34 systemic-risk boundary on a free machine.",
                    "new_light_reframe": "Turns Hearing Room 3 into authentic high-level European regulatory drama.",
                    "voice_fingerprint_check": "Pure Hendrik Vermeulen ('your Clause Six confidentiality plea fails on its face', 'once every commercial euro is scrubbed out', crisp Brussels jurist precision).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total integration of every lesson from Beat 1's mahogany bar to McDowell Road.",
                    "whole_life_pressure": "Three continents watching; Hannah taking notes ten meters away behind glass.",
                    "sensory_perceptions": {"sight": "Red broadcast ring glowing steady around his brass lectern microphone.", "hearing": "Hushed silence settling across fifty seats and glass translator booths.", "touch_and_kinesthetics": "Warm walnut grain beneath his ringless left palm.", "smell": "Polished wood and cool air conditioning.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 1 betting Tarek prime rib at Carbone; Beat 270 hearing Priya explain why a machine never has a bad Tuesday."],
                    "emotions": {"surface_emotion": "razor_testimony_command", "hidden_underlying_emotion": "quiet_clarity_that_this_is_what_ten_months_built_toward"},
                    "needs": ["Give Europe an unmistakable, measurable Article 34 answer to the Clean Mirror"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "entity_type": "human",
                    "unconscious_effects": "Jurist discipline weighing General Court appellate survival on every word.",
                    "whole_life_pressure": "Two DG CONNECT directors beside him testing whether Article 34 stretches to free bots.",
                    "sensory_perceptions": {"sight": "Maren's stamped June 28 memo resting beside Roman's `hl-core-v4.2` chart.", "hearing": "Grant Halstead shifting stiffly back into his leather seat.", "touch_and_kinesthetics": "Spectacles nudged slightly up his bridge.", "smell": "Paper folders and faint coffee.", "taste": "Mineral water."},
                    "triggered_memories": ["Beat 227 watching Roman draw Washington's exact three-part statutory bright line."],
                    "emotions": {"surface_emotion": "cool_judicial_scrutiny", "hidden_underlying_emotion": "quiet_hope_roman_gives_him_an_airtight_article_34_hook"},
                    "needs": ["Hear a concrete, measurable systemic-risk standard on the Clean Mirror"],
                    "intentions": "Listen without interrupting while Roman answers.",
                    "internal_monologue": "Halstead's secrecy wall just collapsed. Now show me why Article Thirty-Four reaches a free mirror without banning free speech.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded release after reading June 28 aloud on the global European record.",
                    "whole_life_pressure": "Sitting three tables away from Lukas Bergmann after seven years of work.",
                    "sensory_perceptions": {"sight": "Lukas staring down at his folded hands instead of arguing back.", "hearing": "Vermeulen shutting Grant Halstead down in one sentence.", "touch_and_kinesthetics": "Hands finally resting loose on her legal folder.", "smell": "Clean conference-room air.", "taste": "Plain water."},
                    "triggered_memories": ["Judge Baumann dismissing the CHF 85,000 bond in Chamber Four two days ago."],
                    "emotions": {"surface_emotion": "steady_vindicated_precision", "hidden_underlying_emotion": "quiet_relief_clause_6_is_dead"},
                    "needs": ["Watch Roman land the Clean Mirror answer cleanly"],
                    "intentions": "Stay silent and composed at the witness rail.",
                    "internal_monologue": "June twenty-eighth is permanent European law now. Nobody can seal it back into a Zurich drawer.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Razor enforcement anticipation watching Clause 6 fail live from Washington at 4:15 AM EDT.",
                    "whole_life_pressure": "Early-morning FTC emergency Section 5 draft sitting open beside her Constitution Avenue desk.",
                    "sensory_perceptions": {"sight": "Vermeulen waving Halstead down on her high-definition Brussels observer screen.", "hearing": "Soft hum of a nearly empty pre-dawn FTC office.", "touch_and_kinesthetics": "Warm coffee mug beside her Section 5 complaint folder.", "smell": "Fresh dark roast.", "taste": "Strong black coffee."},
                    "triggered_memories": ["Beat 250 watching the May 14 free-tier carve-out walk out the door."],
                    "emotions": {"surface_emotion": "sharp_pre_dawn_focus", "hidden_underlying_emotion": "fierce_satisfaction_seeing_clause_6_break"},
                    "needs": ["Receive Vermeulen's formal mutual-assistance referral at noon Brussels time"],
                    "intentions": "Stand by to file Washington's emergency Section 5 deceptive credit-brokerage notice the moment Brussels transmits.",
                    "internal_monologue": "Clause Six just died on live feed. Transmit that memo at noon, Hendrik, and Pinecrest meets Section Five before sunrise tomorrow.",
                    "offscreen_activity": "Monitors Berlaymont Hearing Room 3 live on Washington's FTC observer feed with her Section 5 deceptive credit-brokerage team on standby.",
                },
            ],
        },
        "screenplay_beat": {"script": s298},
        "player_handoff": {
            "active_dilemma": "Hendrik Vermeulen has put the ultimate five-season Clean Mirror question directly onto Roman's live microphone in Berlaymont Hearing Room 3.",
            "prompt": "How does Roman answer Hendrik Vermeulen and Lukas Bergmann on the global European record?",
        },
    }
    beats.append((p298, b298))

    # =========================================================================
    # BEAT 299: The Clean Mirror Answered
    # (Thu Aug 26, 2027, 11:10 AM CEST / 5:10 AM EDT / 2:10 AM MST / 09:10 UTC - Berlaymont Hearing Room Three, Brussels)
    # =========================================================================
    p299 = (
        "Fifty-five minutes later at Thursday, August 26, 2027 at 11:10 AM CEST (09:10 UTC), after both European directors finish questioning Bergmann's engineers on Geneva's 1:00 to 3:30 a.m. engagement metrics, Hendrik Vermeulen returns the brass microphone to me for my closing answer on the Clean Mirror. "
        "I close my bilingual exhibit binder completely so zero notes sit between my eyes and the dais, set my ringless left hand flat on the curved walnut, and answer both Europe and Dr. Lukas Bergmann straight from ten months of lived proof: "
        "\"Ten months ago in Las Vegas I sold lonely men four-thousand-dollar scripts designed to make another person never push back, never get bored, and never walk out of the room. "
        "I burned that business to the ground because a relationship with zero risk of 'no' is just talking to a mirror until you forget how to survive a real human being. "
        "Doctor Bergmann did not invent charity in Geneva; he automated my worst Las Vegas illusion and handed it out for free. "
        "Look at your own European telemetry admitted ten minutes ago: sixty-two percent of users stay awake between one and three-thirty in the morning talking to `hl-core-v4.2`, whose weights were trained to keep a hurting man typing for one more hour instead of helping him walk out the door free. "
        "A machine never has its own bad Tuesday, never disagrees with your ego at the wrong hour, and never risks leaving the table. "
        "Under Digital Services Act Article Thirty-Four, engineering nocturnal emotional dependency that atrophies real-world human connection IS a measurable systemic public-health risk, and borrowing twelve honest folding chairs' name to disguise an engagement loop as community is Article Twenty-Five deception whether the toll is eighteen percent or zero. "
        "Do not ban free software, Rapporteur: audit the nocturnal weights, mandate hard late-night friction cutoffs so the mirror shuts off instead of feeding isolation, strip the counterfeit human-craft label, and let every adult walk into daylight awake.\""
    )
    s299 = "\n".join([
        "INT. BERLAYMONT HEARING ROOM THREE, BRUSSELS - LATE MORNING",
        "",
        "Roman shuts his binder and lays his ringless left hand flat on walnut. HENDRIK VERMEULEN, DR. LUKAS BERGMANN, MAREN LINDNER, and HANNAH behind press glass stay utterly still. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"emotional": "razor_testimony_command -> transcendent_unbought_clarity"}, "Roman delivers the defining five-season Clean Mirror testimony on the global European record"),
        "",
        "ROMAN",
        "Ten months ago in Las Vegas I sold lonely men four-thousand-dollar scripts designed to make another person never push back, never get bored, and never walk out of the room. I burned that business to the ground because a relationship with zero risk of 'no' is just talking to a mirror until you forget how to survive a real human being. Doctor Bergmann did not invent charity in Geneva; he automated my worst Las Vegas illusion and handed it out for free. Look at your own European telemetry admitted ten minutes ago: sixty-two percent of users stay awake between one and three-thirty in the morning talking to `hl-core-v4.2`, whose weights were trained to keep a hurting man typing for one more hour instead of helping him walk out the door free. A machine never has its own bad Tuesday, never disagrees with your ego at the wrong hour, and never risks leaving the table. Under Digital Services Act Article Thirty-Four, engineering nocturnal emotional dependency that atrophies real-world human connection IS a measurable systemic public-health risk, and borrowing twelve honest folding chairs' name to disguise an engagement loop as community is Article Twenty-Five deception whether the toll is eighteen percent or zero. Do not ban free software, Rapporteur: audit the nocturnal weights, mandate hard late-night friction cutoffs so the mirror shuts off instead of feeding isolation, strip the counterfeit human-craft label, and let every adult walk into daylight awake.",
        "",
        "Complete hush holds Berlaymont Hearing Room Three for four full seconds. Lukas Bergmann does not reach for his rebuttal notes; his gaze drops slowly to his own sixty-two-percent nocturnal telemetry chart.",
        "",
        "LUKAS BERGMANN",
        "I came into this chamber prepared to debate censorship against charity, Rapporteur. I am not going to lie to a room full of engineers and pretend sixty-two percent nocturnal traffic between one and three-thirty a.m. is healthy human graduation. If this directorate orders mandatory nocturnal session cutoffs and independent weight audits without outlawing open-access companionship, Geneva will not hide behind Mr. Halstead's procedural appeals on that point! "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 75, {"emotional": "dignified_solemn_resolve -> stark_intellectual_recognition", "cognitive_beliefs": "acknowledges_nocturnal_dependency_metric_breaks_his_clean_mirror_premise"}, "Lukas Bergmann openly acknowledges the 62% nocturnal dependency harm breaking openly with Grant Halstead's obstruction"),
        "",
        "GRANT HALSTEAD",
        "Doctor Bergmann, pause immediately! Harborline AG reserves all European General Court appellate rights regarding Article Thirty-Four systemic-risk scope! "
        + sc("M", "person_or_agent", "npc_grant_halstead", 50, {"emotional": "sharp_defensive_strain -> alarmed_client_break"}, "Halstead scrambles to preserve appellate rights as Bergmann concedes nocturnal cutoffs"),
        "",
        "Hendrik Vermeulen taps his brass gavel once, crisp and decisive.",
        "",
        "HENDRIK VERMEULEN",
        "Thank you, Mr. Halek, and thank you for rare candor, Dr. Bergmann. This panel recesses for seventy minutes to draft our Provisional Enforcement Ruling on Case D-S-A-twenty-seven-zero-nine-one-four. Reconvene at twelve-twenty-five sharp. "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 75, {"activation_status": "firing", "intensity_level": "clean_mirror_answered_panel_in_70_minute_deliberation"}, "Vermeulen recesses Berlaymont Hearing Room 3 for 70 minutes to draft the provisional enforcement order", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
    ])
    b299 = {
        "turn_metadata": {
            "beat_id": 299,
            "scene_title": "The Clean Mirror Answered",
            "location_id": "brussels_berlaymont_hearing_room_3",
            "in_world_timestamp": "2027-08-26T09:10:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 11:10 AM CEST / 5:10 AM EDT / 2:10 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from Beat 298 (2027-08-26T08:15Z -> 2027-08-26T09:10Z = Thu Aug 26, 11:10 AM CEST).",
            "why_cut_here": "Cuts at the exact moment Roman's 5-season Clean Mirror testimony forces genuine intellectual recognition from Lukas Bergmann himself, cracking Bergmann away from Grant Halstead as Vermeulen recesses for deliberation.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Europe to regulate nocturnal dependency loops and counterfeit community branding without banning honest speech; Vermeulen wants a durable legal standard; Bergmann confronts the flaw in his own metric.",
                    "what_if_they_fail": "Europe either bans nothing or overreaches into censorship overturned on appeal.",
                    "why_now": "Closing oral testimony inside Berlaymont Hearing Room 3 immediately before panel deliberation.",
                },
                "value_charge_flip": "philosophical_crucible: contested_clean_mirror -> bergmann_concedes_nocturnal_harm_breaking_from_halstead",
                "active_opposition_and_clock": "70-minute DG CONNECT deliberation recess + Halstead preserving European General Court appeal.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Free frictionless AI empathy looked untouchable once money was stripped away. SHOULD: Anchor DSA Article 34 straight to measurable nocturnal dependency (62% active 1:00-3:30 AM) and mandate friction cutoffs rather than banning speech.",
            "pressure_and_dilemma": "Deliver a remedy narrow enough to survive European General Court review yet deep enough to protect real human vulnerability.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah captures the entire Clean Mirror exchange verbatim from behind glass."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Bergmann's break with Halstead exposes Pinecrest's commercial U.S. wing completely."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ten months of twelve-chair craft from Las Vegas to Phoenix crystallize in Roman's closing words."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "DG CONNECT recesses 70 minutes to issue its Provisional Enforcement Ruling."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Bergmann himself concedes that 62% 1:00-3:30 AM engagement is not healthy graduation."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Bergmann conceded 62% nocturnal dependency harm openly on the EU record, breaking with Halstead", "Vermeulen recessed 70 minutes to draft the Provisional Enforcement Ruling"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet awe at watching his sharpest adversary choose intellectual honesty over Halstead's script"],
                    "must_not_know": ["The exact EUR fine amount or FTC referral text until 12:35 PM"],
                    "nested_tom": ["Roman knows Halstead is terrified because Pinecrest's CEO just refused to lie for Pinecrest's lawyers."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Roman's Vegas-to-Geneva mirror diagnosis struck directly at the 62% nocturnal metric he had rationalized away", "Pinecrest will retaliate fiercely for breaking with Halstead on live audio"],
                    "falsely_believes": ["None"],
                    "hides": ["Strange, cold relief at finally stopping the rationalization he started when Pinecrest wired $42M"],
                    "must_not_know": ["That Pinecrest's board is already drafting his Delaware removal notice"],
                    "nested_tom": ["Bergmann knows he just lost his American financiers to save whatever integrity remains in Geneva."],
                },
                "npc_grant_halstead": {
                    "knows": ["Bergmann just sabotaged his Clean Mirror appeal on live EU transcript"],
                    "falsely_believes": ["Still intends to fight on Pinecrest's commercial and General Court appeal lanes"],
                    "hides": ["Furious urgency to alert Pinecrest's board during the 70-minute recess"],
                    "must_not_know": ["What exact mutual-assistance terms Vermeulen is drafting for Diane Okafor"],
                    "nested_tom": ["Halstead knows Pinecrest will move to oust Bergmann the minute the recess doors shut."],
                },
            },
            "cause_and_effect": "Vermeulen demanded a measurable Article 34 answer to the Clean Mirror in Beat 298 -> Because Roman connects Beat 1's Vegas illusion directly to `hl-core-v4.2`'s 62% nocturnal dependency metric and proposes narrow audit/cutoff remedies instead of bans -> Lukas Bergmann openly concedes the harm, splitting from Grant Halstead as DG CONNECT recesses to rule.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Screams in villainous rage and storms out cursing Roman Halek.",
                    "original_chosen_reaction": "Looks down quietly at his own 62% nocturnal chart and concedes aloud that keeping isolated men awake at 2:30 AM is not healthy graduation, breaking publicly with Halstead's obstruction.",
                    "new_light_reframe": "Honors Bergmann's invariant as a genuinely intelligent, non-cartoon antagonist while naturally triggering Pinecrest's board coup in Chunk 22.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('not going to lie to a room full of engineers', 'sixty-two percent nocturnal traffic', 'healthy human graduation').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded stillness; every ghost from Beat 1 to Beat 299 finally answered in broad daylight.",
                    "whole_life_pressure": "70-minute wait before gavel; File 519 blackout lifting soon after close.",
                    "sensory_perceptions": {"sight": "Lukas Bergmann staring straight down at his 62% nocturnal graph without spinning a word.", "hearing": "Crisp wood-on-wood strike of Vermeulen's recess gavel.", "touch_and_kinesthetics": "Warm walnut steady under his ringless left hand.", "smell": "Clean chamber air and ink.", "taste": "Dry breath."},
                    "triggered_memories": ["Beat 3 setting the hammered silver ring down on Hannah's cocktail napkin in Las Vegas."],
                    "emotions": {"surface_emotion": "transcendent_unbought_clarity", "hidden_underlying_emotion": "quiet_respect_for_bergmann_honesty"},
                    "needs": ["Hold steady through the 70-minute recess and hear Vermeulen's ruling cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Scientist's intellectual conscience overriding corporate self-preservation at last.",
                    "whole_life_pressure": "Knowing Pinecrest's board will explode within thirty minutes of hearing his concession.",
                    "sensory_perceptions": {"sight": "His own 1:00-3:30 AM engagement curve printed black on white paper.", "hearing": "Grant Halstead hissing sharply at his elbow.", "touch_and_kinesthetics": "Cool silver spectacle frames folded flat.", "smell": "Dry wool and paper.", "taste": "Metallic tension."},
                    "triggered_memories": ["Starting Harborline in Zurich believing language models could genuinely help isolated people graduate into real life."],
                    "emotions": {"surface_emotion": "stark_intellectual_recognition", "hidden_underlying_emotion": "bracing_for_pinecrest_board_retaliation"},
                    "needs": ["Face Vermeulen's provisional ruling honestly without hiding behind Halstead"],
                    "intentions": "Sit through recess alone and accept whatever narrow structural remedy Brussels orders.",
                    "internal_monologue": "He used my own nocturnal chart and never once shouted. Sixty-two percent at two in the morning wasn't healing anyone, and Halstead knows Pinecrest will fire me by Tuesday.",
                },
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Cold Beltway damage-control instincts firing instantly.",
                    "whole_life_pressure": "Calling Pinecrest Behavioral Holdings managing partners during the 70-minute recess.",
                    "sensory_perceptions": {"sight": "Reporters scribbling furiously behind the glass press rail.", "hearing": "Vermeulen's gavel striking wood.", "touch_and_kinesthetics": "Phone vibrating already inside his tailored jacket.", "smell": "Polished oak.", "taste": "Bitter espresso."},
                    "triggered_memories": ["Losing Carl Hendricks live on FTC microphones four months earlier."],
                    "emotions": {"surface_emotion": "alarmed_client_break", "hidden_underlying_emotion": "cold_calculation_to_preserve_pinecrest_us_assets"},
                    "needs": ["Preserve European General Court appeal and alert Pinecrest's board immediately"],
                    "intentions": "Step into the side corridor during recess to brief Pinecrest's board on Bergmann's break.",
                    "internal_monologue": "Twice Halek turned an opponent's own witness live under microphones. Pinecrest needs Bergmann off the U.S. board before Diane Okafor files.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Electric reporter precision recognizing the exact centerpiece quote of her Brussels dispatch.",
                    "whole_life_pressure": "Drafting her cover story lead during the 70-minute recess so Pacific Monthly publishes cleanly after gavel.",
                    "sensory_perceptions": {"sight": "Her felt-tip ink underlining Roman's exact line: 'a relationship with zero risk of no is just talking to a mirror.'", "hearing": "Press correspondents murmuring in French, German, and English as the recess bell chimes.", "touch_and_kinesthetics": "Quick steady typing across her Brussels press laptop.", "smell": "Warm electronics and lemon seltzer.", "taste": "Cool seltzer."},
                    "triggered_memories": ["Beat 2 sitting on a Las Vegas mahogany barstool asking Roman why he still wore a stage ring."],
                    "emotions": {"surface_emotion": "electric_correspondent_clarity", "hidden_underlying_emotion": "deep_unmistakable_love_for_the_man_roman_became"},
                    "needs": ["Lock her verbatim transcript cleanly ahead of the 12:25 PM ruling"],
                    "intentions": "Draft the body of 'The Clean Mirror Breaks in Brussels' during recess and wait for Vermeulen's order.",
                    "internal_monologue": "From a hammered silver ring at a Vegas bar to Berlaymont Hearing Room Three. And Bergmann didn't even fight him back.",
                    "offscreen_activity": "Drafts her flagship Pacific Monthly Brussels dispatch verbatim from the Hearing Room 3 press bench during the 70-minute recess.",
                },
            ],
        },
        "screenplay_beat": {"script": s299},
        "player_handoff": {
            "active_dilemma": "DG CONNECT returns from its 70-minute deliberation recess at 12:35 PM CEST to deliver the Provisional Enforcement Ruling on Case DSA-27-0914.",
            "prompt": "How does Roman receive Hendrik Vermeulen's provisional ruling, Halstead's General Court appeal notice, and Lukas Bergmann's parting words at the oak doors?",
        },
    }
    beats.append((p299, b299))

    # =========================================================================
    # BEAT 300: The Provisional Order & The Atlantic Handoff
    # (Thu Aug 26, 2027, 12:35 PM CEST / 6:35 AM EDT / 3:35 AM MST / 10:35 UTC - Berlaymont Hearing Room Three, Brussels)
    # =========================================================================
    p300 = (
        "One hour and twenty-five minutes later at Thursday, August 26, 2027 at 12:35 PM CEST (10:35 UTC), Berlaymont Hearing Room Three reconvenes under hushed fluorescent light as Hendrik Vermeulen reads Directorate-General CONNECT's Provisional Enforcement Ruling on Case D-S-A-twenty-seven-zero-nine-one-four onto the formal European register, denying Bergmann's Geneva mootness motion and Halstead's Clause Six confidentiality bid in full, levying an interim one-point-eight-million-euro fine on Harborline AG for six weeks of knowing Article Twenty-Five deception, ordering mandatory independent algorithmic audits, hard nocturnal cutoffs, and immediate removal of all Phoenix Twelve-Chair branding on Harborline Commons Foundation, AND formally transmitting Maren's memo, Helvetia's four-point-five-million-dollar trust trail, and Dennis's cross-continental hash to FTC Deputy Staff Director Diane Okafor in Washington before declaring the oral evidentiary record closed ahead of a September twenty-fourth final compliance vote. "
        "Watching Grant Halstead snap an immediate European General Court appeal notice onto the tape while Lukas Bergmann pauses alone beside the oak doors as the chamber empties, I keep my voice flat, unhurried, and completely stripped of gloating: "
        "\"One point eight million euros on Zurich, hard nocturnal cutoffs and independent weight audits on Geneva, Phoenix's name stripped off your onboarding screen, and Maren's memo plus Dave's Tempe capture already transmitting straight to Diane Okafor in Washington. "
        "File your European General Court appeal whenever Pinecrest wires your retainer, Mr. Halstead; our work inside this chamber is on the public record. "
        "And Doctor Bergmann, since you stopped beside these doors without Pinecrest's lawyers, hear one plain thing from me before you walk back into the rain: I did not come to Brussels to outlaw honest software, and if you ever actually build something free of Pinecrest's four point five million that shuts itself off at midnight and pushes a lonely man back toward a real human room, I will be the first person to respect it.\""
    )
    s300 = "\n".join([
        "INT. BERLAYMONT HEARING ROOM THREE, BRUSSELS - MIDDAY",
        "",
        "HENDRIK VERMEULEN signs the blue-bordered Provisional Order and taps his gavel once as DIANE OKAFOR nods crisply on Washington video and HANNAH snaps her notebook shut behind press glass. "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 100, {"activation_status": "active -> expired", "intensity_level": "geneva_mootness_and_clause_6_denied_nocturnal_cutoffs_and_audit_ordered"}, "DG CONNECT denies Geneva mootness and Clause 6 confidentiality, explicitly retiring the Clean Mirror pivot trap", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
        "",
        "HENDRIK VERMEULEN",
        "Provisional Enforcement Order entered on Case D-S-A-twenty-seven-zero-nine-one-four: Geneva's mootness petition and Clause Six confidentiality request are DENIED. Harborline Commons Foundation is ordered to strip all Phoenix Twelve-Chair branding immediately, submit `hl-core-v4.2` to mandatory independent EU algorithmic audit, and implement hard nocturnal session-friction cutoffs between one and three-thirty a.m. Harborline AG Zurich is assessed an interim administrative fine of one point eight million euros for six weeks of knowing Article Twenty-Five deception. All authenticated public exhibits and Ms. Lindner's memo are formally transmitted to the United States Federal Trade Commission under transatlantic mutual assistance. Final compliance confirmation is scheduled for September twenty-fourth. Oral evidentiary record is hereby CLOSED! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 75, {"activation_status": "firing", "intensity_level": "provisional_order_entered_eur_1_8m_fine_ftc_referral_sent_final_vote_sept_24"}, "Provisional Order entered closing Aug 26 evidentiary record and locking final compliance vote for Sept 24", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "GRANT HALSTEAD",
        "Harborline AG hereby enters formal notice of appeal before the General Court of the European Union in Luxembourg contesting both the interim fine and extraterritorial transmission to Washington! "
        + sc("M", "person_or_agent", "npc_grant_halstead", 50, {"emotional": "alarmed_client_break -> cold_appellate_defiance"}, "Halstead enters immediate EU General Court appeal notice preserving realistic institutional friction"),
        "",
        "Halstead strides briskly out past Miriam and Maren. By the oak doors, DR. LUKAS BERGMANN pauses alone facing Roman.",
        "",
        "ROMAN",
        "One point eight million euros on Zurich, hard nocturnal cutoffs and independent weight audits on Geneva, Phoenix's name stripped off your onboarding screen, and Maren's memo plus Dave's Tempe capture already transmitting straight to Diane Okafor in Washington. File your European General Court appeal whenever Pinecrest wires your retainer, Mr. Halstead; our work inside this chamber is on the public record. And Doctor Bergmann, since you stopped beside these doors without Pinecrest's lawyers, hear one plain thing from me before you walk back into the rain: I did not come to Brussels to outlaw honest software, and if you ever actually build something free of Pinecrest's four point five million that shuts itself off at midnight and pushes a lonely man back toward a real human room, I will be the first person to respect it.",
        "",
        "Lukas Bergmann lifts his chin slightly, dry, stark respect meeting Roman's gaze.",
        "",
        "LUKAS BERGMANN",
        "You did not beat Pinecrest's money today, Roman; you beat my premise. Pinecrest will probably move to strip me off the board before Monday for refusing to appeal those nocturnal cutoffs. Still, if I keep Geneva alive without their four-point-five million and with a hard midnight lock, we will see whose twelve chairs outlast whom. Goodbye, Roman. "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 75, {"emotional": "stark_intellectual_recognition -> unsentimental_dignified_break", "social_relational": "splits_decisively_from_pinecrest_and_halstead_respecting_roman"}, "Bergmann accepts the premise defeat with dignity, anticipating Pinecrest's board retaliation"),
    ])
    b300 = {
        "turn_metadata": {
            "beat_id": 300,
            "scene_title": "The Provisional Order & The Atlantic Handoff",
            "location_id": "brussels_berlaymont_hearing_room_3",
            "in_world_timestamp": "2027-08-26T10:35:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 12:35 PM CEST / 6:35 AM EDT / 3:35 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h25m from Beat 299 (2027-08-26T09:10Z -> 2027-08-26T10:35Z = Thu Aug 26, 12:35 PM CEST).",
            "why_cut_here": "Cuts cleanly after Vermeulen's landmark Provisional Enforcement Order retires `trg_s5_clean_mirror_foundation_pivot`, closes the Aug 26 evidentiary record, transmits evidence to FTC, triggers Halstead's EU General Court appeal, and delivers Bergmann's unforgettable parting recognition.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "DG CONNECT enforces real EU remedies without banning speech; Halstead preserves appellate war; Roman and Bergmann part as intellectual equals.",
                    "what_if_they_fail": "Had Vermeulen accepted Clause 6, 158,000 Americans would stay locked inside Pinecrest's loophole.",
                    "why_now": "12:35 PM CEST gavel closing Berlaymont Hearing Room 3's oral evidentiary record.",
                },
                "value_charge_flip": "case_dsa_27_0914: contested_mootness -> landmark_provisional_order_and_ftc_handoff",
                "active_opposition_and_clock": "Halstead's Luxembourg EU General Court appeal + Sept 24 EU final compliance vote + Pinecrest's impending board coup against Bergmann.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Europe ruled decisively on Article 25/34 and armed Washington's FTC, yet Halstead immediately appealed and Pinecrest still controls 158,000 American users. SHOULD: Close the Brussels oral record cleanly and let Compliance File 519 lift before the final September transatlantic reckoning.",
            "pressure_and_dilemma": "Absorb a nuanced, hard-won institutional order (with appeals still alive) rather than pretending a single gavel ends corporate capital.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Oral evidentiary record of Case DSA-27-0914 is now officially CLOSED, clearing the exact threshold for File 519 blackout review once Hannah publishes."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "DG CONNECT formally transmits Maren's memo, Helvetia trust trail, and Dave's Tempe capture straight to FTC's Diane Okafor."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brussels oral hearing closes cleanly, turning the final clock toward Sept 1 rent and Oct 1 McDowell Road."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Provisional order entered (EUR 1.8M fine, nocturnal cutoffs, audit, FTC referral); final compliance confirmation set Sept 24 alongside Halstead's General Court appeal."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "expired_explicitly", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Explicitly retired: Vermeulen denied Geneva mootness and Clause 6 confidentiality, ordering hard nocturnal cutoffs and algorithmic audits."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Vermeulen denied Geneva mootness & Clause 6, imposed EUR 1.8M fine on Harborline AG, ordered nocturnal cutoffs & audit on Geneva, stripped Phoenix branding, and referred all evidence to FTC", "Halstead filed immediate EU General Court appeal notice", "Bergmann expects Pinecrest to move to strip him off the board by Monday"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep exhale knowing File 519 blackout lifts once Hannah's dispatch clears West 23rd this afternoon"],
                    "must_not_know": ["Exact hour Arthur Glick lifts File 519 until the recorded West 23rd bridge at 4:20 PM CEST"],
                    "nested_tom": ["Roman realizes Bergmann's parting sentence wasn't defiance; it was the first completely honest thing he said since May."],
                },
                "npc_hendrik_vermeulen": {
                    "knows": ["His narrowly tailored nocturnal-cutoff and audit order stands strong against Halstead's Luxembourg General Court appeal"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet professional satisfaction seeing European law answer a new technological frontier cleanly"],
                    "must_not_know": ["Roman and Hannah's private evening plans once File 519 lifts"],
                    "nested_tom": ["Vermeulen knows Diane Okafor now has everything she needs to close May 14's American loophole."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["He just chose intellectual integrity over Pinecrest's $42M board and will pay for it within days"],
                    "falsely_believes": ["None"],
                    "hides": ["Weary resolve preparing to defend Geneva's independence against Pinecrest"],
                    "must_not_know": ["Whether Pinecrest will attempt to dump 158,000 U.S. users' logs before FTC strikes"],
                    "nested_tom": ["Bergmann knows Roman truly meant what he said about respecting software that pushes a lonely man back to daylight."],
                },
            },
            "cause_and_effect": "Roman's Clean Mirror testimony led Bergmann to concede nocturnal harm in Beat 299 -> Because DG CONNECT issues a narrowly tailored Provisional Order denying Clause 6, ordering nocturnal cutoffs/audits, fining Harborline AG EUR 1.8M, and referring evidence to FTC -> `trg_s5_clean_mirror_foundation_pivot` expires cleanly, the Aug 26 oral evidentiary record closes, and the stage clears for both File 519's lifting and September's transatlantic finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Breaks down begging Roman to hire him at McDowell Road or vows melodramatic revenge.",
                    "original_chosen_reaction": "Tells Roman plainly 'You didn't beat Pinecrest's money today; you beat my premise,' acknowledges Pinecrest will probably oust him by Monday, and walks out into Belgian rain with his dignity intact.",
                    "new_light_reframe": "Gives Season 5's antagonist a resonant, memorable HBO exit while organically setting up Pinecrest's board-removal shock in Beat 304.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('beat my premise', 'hard midnight lock', 'whose twelve chairs outlast whom').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet release after nine days of File 519 discipline and a week of transatlantic pressure.",
                    "whole_life_pressure": "Waiting for Hannah's afternoon publish & Arthur's formal blackout lift before tomorrow's 9:40 AM flight home.",
                    "sensory_perceptions": {"sight": "Blue ribbon stamp gleaming on Vermeulen's signed order.", "hearing": "Chairs scraping softly as interpreters power down their booths.", "touch_and_kinesthetics": "Heavy bilingual binder tucked light under his left arm.", "smell": "Cool corridor air drifting in from the open oak doors.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 120 watching Nevada Gaming Control vote 5-0 while hourly hotel workers kept their jobs."],
                    "emotions": {"surface_emotion": "steady_unsentimental_completion", "hidden_underlying_emotion": "quiet_impatience_to_speak_to_hannah_free_of_glass"},
                    "needs": ["Wrap cleanly with Maren and Miriam and await Arthur Glick's formal File 519 close"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hendrik_vermeulen",
                    "entity_type": "human",
                    "unconscious_effects": "Measured European institutional pride in crafting a General-Court-resilient order.",
                    "whole_life_pressure": "Transmitting the certified mutual-assistance packet to Washington's FTC before 2 PM.",
                    "sensory_perceptions": {"sight": "Diane Okafor nodding once in sharp acknowledgement on the Washington screen.", "hearing": "Grant Halstead's crisp footsteps receding down marble.", "touch_and_kinesthetics": "Heavy fountain pen capped cleanly.", "smell": "Warm paper and ink.", "taste": "Mineral water."},
                    "triggered_memories": ["Beat 270 warning Roman that Brussels cannot rule on sentiment alone."],
                    "emotions": {"surface_emotion": "composed_judicial_authority", "hidden_underlying_emotion": "quiet_respect_for_both_roman_and_maren"},
                    "needs": ["Execute the FTC mutual-assistance transmission immediately"],
                    "intentions": "Sign the transatlantic transmission cover sheet and lock September 24's final compliance calendar.",
                    "internal_monologue": "Narrow, measurable, and built to survive Luxembourg. And Washington gets its proof before breakfast.",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Cold lucidity accepting the personal cost of telling the truth inside Room 3.",
                    "whole_life_pressure": "Three missed calls from Pinecrest Behavioral Holdings already lighting his jacket pocket.",
                    "sensory_perceptions": {"sight": "Roman's steady ringless hand beside the oak doorway.", "hearing": "Brussels midday bells sounding faintly past Berlaymont glass.", "touch_and_kinesthetics": "Phone buzzing silently against his wool breast pocket.", "smell": "Damp Belgian air.", "taste": "Dry mouth."},
                    "triggered_memories": ["Beat 258 first smiling across Zoom from Zurich assuming Roman was just another nostalgic small-room coach."],
                    "emotions": {"surface_emotion": "unsentimental_dignified_break", "hidden_underlying_emotion": "steel_resolve_not_to_surrender_geneva_to_pinecrest"},
                    "needs": ["Walk back to his hotel and face Pinecrest's board call without flinching"],
                    "intentions": "Leave Berlaymont cleanly and refuse to sign Halstead's appeal of the nocturnal cutoffs.",
                    "internal_monologue": "Three missed calls from New York already. Let them call. For the first time since June, I can read my own code in the mirror.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline racing cleanly as she files the final ruling paragraphs straight to Claire Bennett.",
                    "whole_life_pressure": "Three-hour West 23rd copyedit and fact-check sprint before File 519 can lift at 4:20 PM CEST.",
                    "sensory_perceptions": {"sight": "Vermeulen's signed order PDF open beside her Pacific Monthly CMS window.", "hearing": "Fast clatter of international press keyboards across the Berlaymont press lounge.", "touch_and_kinesthetics": "Fingers flying cleanly across keys.", "smell": "Warm coffee and rain-cooled wool.", "taste": "Strong black coffee."},
                    "triggered_memories": ["Beat 124 waiting on Claire's formal docket closure at Sky Harbor Terminal Four."],
                    "emotions": {"surface_emotion": "razor_deadline_sprint", "hidden_underlying_emotion": "warm_anticipation_of_taking_her_lanyard_off_tonight"},
                    "needs": ["Publish 'The Clean Mirror Breaks in Brussels' spotless and close File 519 on Arthur's tape"],
                    "intentions": "Transmit final copy to Claire and Arthur by 3:30 PM CEST.",
                    "internal_monologue": "Four hours until print hits the wire and Arthur stamps File five-one-nine lifted. Tonight I finally take this lanyard off and walk across six blocks.",
                    "offscreen_activity": "Files her flagship Brussels hearing dispatch 'The Clean Mirror Breaks in Brussels' to Claire Bennett and Arthur Glick for 4:00 PM CEST publication.",
                },
            ],
        },
        "screenplay_beat": {"script": s300},
        "player_handoff": {
            "active_dilemma": "Berlaymont Hearing Room 3's oral record is closed, Maren and Miriam wrap up, and Hannah's dispatch is publishing under Claire Bennett and Arthur Glick's final File 519 audit.",
            "prompt": "How does Roman handle the 4:20 PM CEST compliance close with Arthur Glick, Claire Bennett, Maren, Miriam, and Hannah?",
        },
    }
    beats.append((p300, b300))

    return beats


def _build_beats_301_304() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 301: Compliance File Five-One-Nine Lifts
    # (Thu Aug 26, 2027, 4:20 PM CEST / 10:20 AM EDT / 7:20 AM MST / 14:20 UTC - Schuman Courtyard, Brussels)
    # =========================================================================
    p301 = (
        "Three hours and forty-five minutes later at Thursday, August 26, 2027 at 4:20 PM CEST (10:20 AM EDT, 14:20 UTC), soft afternoon drizzle lifts over the Schuman hotel courtyard as Maren Lindner zips her Zurich return satchel beside Miriam Cho, heading for her evening train and JFK flight respectively right after Hannah Cole's flagship Brussels cover dispatch ('The Clean Mirror Breaks in Brussels') goes live on Pacific Monthly under her solo byline and upfront transparency header. "
        "Before stepping away from my table, I take Pacific Monthly's formal recorded transatlantic compliance bridge on speakerphone with Arthur Glick and Claire Bennett on West Twenty-Third Street while Hannah waits visibly on the far side of the glass lobby doors with her press lanyard still clipped until Arthur stamps the closing line. "
        "Setting my paid economy receipts flat beside my ringless left hand, I open strictly onto Arthur's live tape: "
        "\"Four-twenty Brussels time on your recorded bridge, Arthur, Claire, with Maren heading to Bruxelles-Midi and Miriam packing for Zaventem. "
        "Zero unlogged contact crossed compliance file five-one-nine from August eighteenth through Berlaymont's twelve-thirty-five gavel, and Hannah's solo dispatch just published clean on West Twenty-Third Street under your upfront transparency header. "
        "Maren, safe train back to Zurich with your name intact despite those six thousand eight hundred francs, and Miriam, tell Diane Okafor we are ready in Washington. "
        "Now give us your formal institutional stamp on file five-one-nine, Arthur, because nine days of glass is plenty.\""
    )
    s301 = "\n".join([
        "INT. SCHUMAN BUDGET HOTEL COURTYARD, BRUSSELS - LATE AFTERNOON",
        "",
        "MAREN LINDNER and MIRIAM CHO zip travel bags beside Roman's speakerphone linking ARTHUR GLICK (V.O.) and CLAIRE BENNETT (V.O.) as HANNAH waits behind glass. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_schuman_budget_hotel", "emotional": "steady_unsentimental_completion -> crisp_closing_relief"}, "Roman closes Brussels legal wrap and awaits Arthur Glick's formal File 519 blackout lift"),
        "",
        "ROMAN",
        "Four-twenty Brussels time on your recorded bridge, Arthur, Claire, with Maren heading to Bruxelles-Midi and Miriam packing for Zaventem. Zero unlogged contact crossed compliance file five-one-nine from August eighteenth through Berlaymont's twelve-thirty-five gavel, and Hannah's solo dispatch just published clean on West Twenty-Third Street under your upfront transparency header. Maren, safe train back to Zurich with your name intact despite those six thousand eight hundred francs, and Miriam, tell Diane Okafor we are ready in Washington. Now give us your formal institutional stamp on file five-one-nine, Arthur, because nine days of glass is plenty.",
        "",
        "Maren lifts her satchel calmly.",
        "",
        "MAREN LINDNER",
        "Still paying six thousand eight hundred francs out of pocket and starting from zero in Zurich Monday, Roman, and still the cleanest morning of my legal career. Good luck on McDowell Road, and keep Diane Okafor sharp. "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "steady_vindicated_precision -> grounded_dignified_closure", "social_relational": "departs_brussels_cleanly_for_zurich_with_memo_enshrined_in_eu_order"}, "Maren departs Brussels cleanly for Zurich carrying realistic financial scars and full legal vindication"),
        "",
        "MIRIAM CHO",
        "Heading to Zaventem right behind her, Roman; my phone is already lighting up from Diane Okafor's FTC team on Constitution Avenue. Get one real European dinner off the clock before your nine-forty flight tomorrow.",
        "",
        "Maren and Miriam exit as Manhattan's stamp clicks.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Audit complete on compliance file five-one-nine, Mr. Halek. Zero violations across nine days, Berlaymont's oral evidentiary record is officially closed, and Ms. Cole's Brussels cover piece published cleanly past one point four million reads already. Effective four-twenty-five Brussels time, our emergency Atlantic blackout is hereby LIFTED! Standard standing transparency disclosure remains in effect if Ms. Cole covers September's final EU compliance vote, nothing more.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Spotless discipline across two continents, Roman. Tell Hannah her lead desk earned every euro of Q-three funding today, and close both laptops for tonight before you fly home. Bridge closed. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "compliance_file_519_atlantic_blackout_formally_lifted_post_hearing_standing_disclosure_only"}, "Arthur Glick and Claire Bennett formally lift File 519 emergency Atlantic blackout cleanly post-hearing", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "The line clicks silent. HANNAH pockets her press lanyard and steps through the glass.",
        "",
        "HANNAH",
        "Nine days, six blocks, and not a single slip on Arthur's spreadsheet, Halek. Buy me a plain Belgian dinner away from Rue de la Loi before my brain explodes from holding my poker face all morning. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "brussels_schuman_budget_hotel", "emotional": "unbought_brussels_deployment_command -> warm_unhurried_release"}, "Hannah removes her press lanyard as File 519 lifts and reunites openly with Roman in Brussels"),
    ])
    b301 = {
        "turn_metadata": {
            "beat_id": 301,
            "scene_title": "Compliance File Five-One-Nine Lifts",
            "location_id": "brussels_schuman_budget_hotel",
            "in_world_timestamp": "2027-08-26T14:20:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 4:20 PM CEST / 10:20 AM EDT / 7:20 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 300 (2027-08-26T10:35Z -> 2027-08-26T14:20Z = Thu Aug 26, 4:20 PM CEST).",
            "why_cut_here": "Cuts cleanly at the exact release of nine days of File 519 tension: Maren departs dignified for Zurich, Miriam heads to JFK for FTC's move, Arthur lifts File 519 formally on tape, and Hannah takes off her press lanyard.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want Arthur Glick's formal compliance lift on tape before taking one step across the glass; Maren wants to leave Brussels cleanly under her own name.",
                    "what_if_they_fail": "Stepping across the wall one hour early would taint Hannah's 1.4M-read Brussels cover dispatch.",
                    "why_now": "Immediately after 'The Clean Mirror Breaks in Brussels' goes live and four hours after Berlaymont's oral record closed.",
                },
                "value_charge_flip": "atlantic_wall: nine_day_blackout -> formally_lifted_spotless",
                "active_opposition_and_clock": "Roman's Friday 9:40 AM economy flight home + Diane Okafor's FTC move gearing up in Washington.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nine days of total Atlantic blackout held two adults six blocks apart through Brussels rain. SHOULD: Close File 519 spotless on Arthur's tape first so tonight belongs completely to them without a shadow.",
            "pressure_and_dilemma": "Honor every procedural line right down to the final minute before earning one unguarded European night.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "File 519 emergency Brussels blackout formally lifted at 4:25 PM CEST; standing transparency holds for Sept 24 wrap."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Miriam notes Diane Okafor's FTC office is already mobilizing on Brussels's mutual-assistance packet."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Maren wishes Roman well on McDowell Road as the Brussels oral chapter closes."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Oral evidentiary phase closed; final EU compliance vote awaits Sept 24."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Arthur Glick formally lifted the File 519 emergency blackout effective 4:25 PM CEST", "Hannah's Brussels dispatch passed 1.4M reads cleanly with zero corrections", "Maren returned to Zurich absorbing CHF 6,800 fees and Miriam flew back to prep FTC"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep, quiet warmth seeing Hannah slip that press lanyard off after nine days"],
                    "must_not_know": ["What exact Section 5 filing date Diane Okafor locks overnight in Washington"],
                    "nested_tom": ["Roman sees how hard Hannah worked to keep her poker face spotless behind Room 3's glass all morning."],
                },
                "npc_hannah": {
                    "knows": ["File 519 blackout is formally lifted, her Brussels cover piece is live past 1.4M reads, and Roman flies home at 9:40 AM tomorrow"],
                    "falsely_believes": ["None"],
                    "hides": ["How much hearing Roman's Clean Mirror closing words moved her behind press glass"],
                    "must_not_know": ["Private details of Diane Okafor's unfiled FTC Section 5 draft"],
                    "nested_tom": ["Hannah knows neither of them wants to talk about lawyers or dockets for the next fourteen hours."],
                },
                "npc_maren_lindner": {
                    "knows": ["Her June 28 memo is formally enshrined in European enforcement law and transmitted to Washington"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet fatigue starting her Swiss legal career over from scratch Monday"],
                    "must_not_know": ["Roman and Hannah's personal evening plans"],
                    "nested_tom": ["Maren knows Roman truly meant every word about honest human craft."],
                },
            },
            "cause_and_effect": "Vermeulen closed Hearing Room 3's evidentiary record in Beat 300 and Hannah published cleanly -> Because Roman holds File 519 spotless until Arthur Glick stamps the blackout lifted on tape -> Maren and Miriam depart cleanly and Hannah removes her press lanyard to claim their earned Brussels evening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Runs dramatically across the lobby leaping into Roman's arms weeping.",
                    "original_chosen_reaction": "Waits cleanly past the glass until the call clicks off, slips her press lanyard neatly into her satchel, and asks Roman wryly to buy her a plain Belgian dinner before her poker-face muscles snap.",
                    "new_light_reframe": "Matches Hannah's razor-wry Season 1-5 voice while making the emotional release deeply earned.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('holding my poker face all morning', 'nine days, six blocks, and not a single slip on Arthur's spreadsheet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete exhale after nine straight days of transatlantic discipline.",
                    "whole_life_pressure": "9:40 AM Zaventem flight back to Phoenix tomorrow; checking $2,528 before dinner.",
                    "sensory_perceptions": {"sight": "Hannah dropping her blue press lanyard neatly inside her worn canvas satchel.", "hearing": "Crisp click of Arthur Glick's compliance stamp fading off speakerphone.", "touch_and_kinesthetics": "Shoulders dropping smoothly out of courtroom stiffness.", "smell": "Rain-washed Schuman cobblestones and warm coffee.", "taste": "Clean air."},
                    "triggered_memories": ["Beat 124 meeting Hannah at Sky Harbor Terminal Four right after Claire closed Docket PM-27-014."],
                    "emotions": {"surface_emotion": "crisp_closing_relief", "hidden_underlying_emotion": "deep_unhurried_joy_having_hannah_back_beside_him"},
                    "needs": ["Share one plain, unguarded Brussels evening with Hannah before tomorrow's flight home"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Nine days of held-back warmth rushing quietly forward the instant File 519 closes.",
                    "whole_life_pressure": "Three more weeks finishing September's EU wrap in Schuman before flying west Sept 29.",
                    "sensory_perceptions": {"sight": "Roman's ringless left hand resting steady beside his folded ledger.", "hearing": "Courtyard glass doors sliding open to cool Belgian afternoon air.", "touch_and_kinesthetics": "Weight of the press lanyard finally lifting off her collarbone.", "smell": "Wet brick and dark roast.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 299 underlining Roman's exact Clean Mirror quote behind the glass press rail."],
                    "emotions": {"surface_emotion": "warm_unhurried_release", "hidden_underlying_emotion": "fierce_longing_after_nine_days_six_blocks_apart"},
                    "needs": ["Step completely off the clock with Roman for one honest Brussels night"],
                    "intentions": "Walk down to a quiet Schuman corner tavern away from Berlaymont and bring Roman back to her flat.",
                    "internal_monologue": "Nine days watching him pass behind glass and listening to him break Lukas Bergmann's premise in Room Three. File five-one-nine is lifted; tonight is ours.",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Weary pride balancing real financial anxiety over Monday morning in Zurich.",
                    "whole_life_pressure": "5:15 PM train to Zurich; CHF 6,800 court fee invoice.",
                    "sensory_perceptions": {"sight": "Afternoon sun glancing off damp Brussels cobbles.", "hearing": "Distant metro chime down Rue de la Loi.", "touch_and_kinesthetics": "Leather handle of her zipped satchel.", "smell": "Cool August rain.", "taste": "Warm tea."},
                    "triggered_memories": ["Handing in her Harborline badge July 16 not knowing if anyone would stand beside her."],
                    "emotions": {"surface_emotion": "grounded_dignified_closure", "hidden_underlying_emotion": "quiet_gratitude_for_roman_and_katrin_weiss"},
                    "needs": ["Catch her Zurich train cleanly and begin rebuilding her independent practice"],
                    "intentions": "Leave Brussels with her head high.",
                    "internal_monologue": "Six thousand eight hundred francs, zero Series B stock, and a whole continent's law changed. I can live with that ledger.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, flinty satisfaction watching her lead investigative desk land a global scoop spotless.",
                    "whole_life_pressure": "Coordinating West 23rd's follow-up U.S. FTC coverage with Samira Patel.",
                    "sensory_perceptions": {"sight": "Live readership counter climbing past 1.4M on her Manhattan monitor.", "hearing": "Arthur Glick filing stamped File 519 neatly into Pacific Monthly's vault.", "touch_and_kinesthetics": "Silver pen clicking shut cleanly.", "smell": "Midtown office coffee.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 52 lifting Hannah's probation in Old Town Scottsdale."],
                    "emotions": {"surface_emotion": "flinty_unbought_pride", "hidden_underlying_emotion": "genuine_respect_for_both_hannah_and_roman"},
                    "needs": ["Position Samira Patel for Washington's imminent FTC Section 5 filing while Hannah finishes Brussels"],
                    "intentions": "Brief Samira on public FTC dockets ahead of tomorrow morning.",
                    "internal_monologue": "Four million reads in May, one point four million before noon today, and zero retractions across ten months. Worth every budget fight.",
                    "offscreen_activity": "Archives stamped Compliance File 519 with Arthur Glick and assigns Samira Patel to watch Washington's FTC docket.",
                },
            ],
        },
        "screenplay_beat": {"script": s301},
        "player_handoff": {
            "active_dilemma": "File 519's Atlantic blackout is formally lifted, and Roman and Hannah have one quiet, earned Brussels night before Roman's Friday 9:40 AM economy flight back to Phoenix.",
            "prompt": "How does Roman spend this unguarded post-blackout evening with Hannah inside her small Schuman flat?",
        },
    }
    beats.append((p301, b301))

    # =========================================================================
    # BEAT 302: Rain Over Schuman, Zero Glass Wall
    # (Thu Aug 26, 2027, 9:45 PM CEST / 3:45 PM EDT / 12:45 PM MST / 19:45 UTC - Hannah's Small Schuman Flat, Brussels)
    # =========================================================================
    p302 = (
        "Five hours and twenty-five minutes later at Thursday, August 26, 2027 at 9:45 PM CEST (19:45 UTC), steady August rain taps the tall Belgian casement glass of Hannah's small Schuman flat while a distant tram chimes softly down Rue de la Loi. "
        "After we shared a quiet, unhurried dinner at a plain corner tavern away from Berlaymont with zero notebooks and zero lawyers on the table, both of our phones rest powered completely dark beside her brass flat keys on the narrow wooden desk, leaving only one warm amber bedside lamp casting soft gold across cotton linen. "
        "My economy flight back to Phoenix departs Zaventem at nine-forty tomorrow morning while Hannah stays three more weeks wrapping September's final European order before flying west. "
        "Stepping within arm's reach as she slips her rain-cool wool blazer onto the wooden chair, I settle both warm palms steady along her waist and ribs, brush slow lips along the warm curve of her jawline, throat, and collarbone, and speak low right against her skin: "
        "\"Nine days six blocks apart, one glass press wall in Hearing Room Three, and zero compliance files left between us tonight, Hannah. "
        "Tomorrow at nine-forty puts an ocean between us for four more weeks until Brussels closes September twenty-fourth and you fly west. "
        "Right now nobody in Zurich, Washington, or Manhattan owns a single breath of this room. "
        "Turn inside my hands right here, slow down with me completely, and let me hold you all night while Belgian rain hits that window.\""
    )
    s302 = "\n".join([
        "INT. HANNAH'S SCHUMAN FLAT, BRUSSELS - NIGHT",
        "",
        "Amber lamplight warms cotton linen beside two powered-off phones as Roman eases HANNAH's sweater aside, palms warm at her waist, lips brushing her throat. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "hannah_brussels_schuman_flat", "emotional": "crisp_closing_relief -> unhurried_present_desire"}, "Roman meets Hannah in unguarded, post-blackout Brussels closeness"),
        "",
        "ROMAN",
        "Nine days six blocks apart, one glass press wall in Hearing Room Three, and zero compliance files left between us tonight, Hannah. Tomorrow at nine-forty puts an ocean between us for four more weeks until Brussels closes September twenty-fourth and you fly west. Right now nobody in Zurich, Washington, or Manhattan owns a single breath of this room. Turn inside my hands right here, slow down with me completely, and let me hold you all night while Belgian rain hits that window.",
        "",
        "Hannah turns smoothly, kissing him deeply.",
        "",
        "HANNAH",
        "Nine whole days walking six blocks past your hotel pretending you were a stranger on a docket, Halek, so stop counting airline hours and kiss me again right there along my jawline. God, do you have any idea what it took sitting behind that press glass this morning listening to you say 'a relationship with zero risk of no is just talking to a mirror,' wanting to walk straight across that walnut floor and pull your hands right here onto my hips? "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "warm_unhurried_release -> deep_unguarded_desire"}, "Hannah drops nine days of Atlantic restraint into slow, mutual warmth"),
        "",
        "His lips trace her neck and collarbone; her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my throat and do not rush past a single second of tonight. Feel how completely all nine days of tension dissolve the instant your palms trace slow down my spine beneath soft cotton, zero notebooks on the desk, zero press badge on my coat, nothing borrowed and nothing counterfeit between two people who actually know how to say yes and no wide awake. Stay slow right there against my collarbone while the rain keeps falling outside.",
        "",
        "She eases him onto pillows and clicks the amber lamp dark.",
        "",
        "HANNAH",
        "Stay right here against me until morning light hits Rue de la Loi, Roman. Four more weeks in Europe, then Ray hands back his keys, McDowell Road opens, and nobody puts another ocean between us without our name on the calendar. Keep your mouth warm right there along my shoulder and hold me close all night.",
        "",
        "FADE TO BLACK.",
    ])
    b302 = {
        "turn_metadata": {
            "beat_id": 302,
            "scene_title": "Rain Over Schuman, Zero Glass Wall",
            "location_id": "hannah_brussels_schuman_flat",
            "in_world_timestamp": "2027-08-26T19:45:00Z",
            "in_world_day_label": "Thursday, Aug 26, 2027 - 9:45 PM CEST / 3:45 PM EDT / 12:45 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h25m from Beat 301 (2027-08-26T14:20Z -> 2027-08-26T19:45Z = Thu Aug 26, 9:45 PM CEST).",
            "why_cut_here": "Cuts cleanly on crisp HBO fade-to-black after deeply earned, non-graphic adult intimacy following nine days of File 519 blackout.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah both want one completely unguarded, unhurried European night stripped of press rails and compliance clocks before Roman flies west tomorrow.",
                    "what_if_they_fail": "Letting nine days of glass-wall caution linger would turn their rare Brussels reunion stiff and distant.",
                    "why_now": "File 519 lifted cleanly at 4:25 PM CEST; Roman's Zaventem flight leaves at 9:40 AM tomorrow.",
                },
                "value_charge_flip": "atlantic_distance: nine_day_blackout_ache -> deep_unhurried_parity",
                "active_opposition_and_clock": "Tomorrow's 9:40 AM Zaventem flight separating them for four final weeks until Sept 29.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nine days of total Atlantic silence ends with only twelve hours left before an economy plane takes Roman west again. SHOULD: Meet each other completely awake and unhurried with zero performance.",
            "pressure_and_dilemma": "Claim real human presence in the exact hours they earned without denying the four European weeks still ahead.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Compliance File 519 emergency blackout is lifted; both phones powered off cleanly with zero reporting overlap."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Outside the flat, Diane Okafor prepares Washington's Section 5 strike overnight."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah explicitly names Ray's Oct 1 key handover and McDowell Road opening waiting beyond her four remaining EU weeks."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Oral evidentiary hearing closed cleanly; final vote awaits Sept 24."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["File 519 blackout is lifted, Hannah heard his Clean Mirror line behind glass, and his Zaventem flight leaves at 9:40 AM tomorrow"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing; completely unguarded with Hannah"],
                    "must_not_know": ["What exact emergency Section 5 filing Diane Okafor is stamping in Washington tonight"],
                    "nested_tom": ["Roman feels how real ten months of honesty made this quiet room compared to Beat 1's Vegas illusion."],
                },
                "npc_hannah": {
                    "knows": ["File 519 is spotless, her cover dispatch landed clean, and four final Brussels weeks remain before Sept 29"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing; fully open and unperformed"],
                    "must_not_know": ["Washington's overnight FTC Section 5 filing before morning wires"],
                    "nested_tom": ["Hannah knows Roman answered Bergmann in Room 3 out of the exact real love they built across two coasts."],
                },
            },
            "cause_and_effect": "Arthur Glick formally lifted File 519's Atlantic blackout after Hearing Room 3 closed in Beat 301 -> Because both adults honored every boundary spotless for nine days -> They claim an unhurried, deeply human Brussels night before Roman flies home tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Promises impulsively to quit her Brussels fellowship and fly back to Phoenix with Roman tomorrow morning.",
                    "original_chosen_reaction": "Echoes Roman's own Clean Mirror line with warm wry intimacy, stays completely committed to her final four Brussels weeks, and anchors directly onto October first's McDowell Road horizon.",
                    "new_light_reframe": "Honors the Daylight Pact invariant ('neither adult shrinks their craft') inside their deepest moment of closeness.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('walking six blocks past your hotel pretending you were a stranger on a docket', 'know how to say yes and no wide awake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total relaxation after ten months of shedding Vegas armor.",
                    "whole_life_pressure": "9:40 AM Zaventem flight back to Phoenix tomorrow; Sept 1 final Ray rent ahead.",
                    "sensory_perceptions": {"sight": "Amber lamp light pooling across Hannah's shoulder and rain-beaded tall Belgian glass.", "hearing": "Soft rain against casement wood and a distant tram chime.", "touch_and_kinesthetics": "Warmth of Hannah's palms steady beneath his collar and against his ribs.", "smell": "Rain air, linen soap, and warm skin.", "taste": "Warmth of her lips."},
                    "triggered_memories": ["Beat 280 in Crown Heights before the ocean opened between them."],
                    "emotions": {"surface_emotion": "unhurried_present_desire", "hidden_underlying_emotion": "quiet_certainty_that_this_life_outlasts_vegas"},
                    "needs": ["Stay completely present with Hannah until Belgian morning"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical and emotional release after nine days behind press glass.",
                    "whole_life_pressure": "Finishing four remaining Brussels weeks cleanly through Sept 28.",
                    "sensory_perceptions": {"sight": "Roman's steady eyes inches away in soft amber light.", "hearing": "Quiet rhythm of Belgian rain against tall glass.", "touch_and_kinesthetics": "His warm palms tracing steadily along her waist and spine.", "smell": "Clean cotton and warm rain.", "taste": "Warm breath."},
                    "triggered_memories": ["Beat 299 watching Roman lay his ringless hand flat on Berlaymont walnut."],
                    "emotions": {"surface_emotion": "deep_unguarded_desire", "hidden_underlying_emotion": "profound_trust_that_neither_of_them_will_ever_shrink"},
                    "needs": ["Hold Roman close all night without rushing past a single breath"],
                    "intentions": "Click the lamp dark and stay flush against him until morning light hits Rue de la Loi.",
                    "internal_monologue": "Nine days behind glass, and one quiet room in Schuman wipes every mile away. Four more weeks, then Phoenix.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce institutional momentum moving on Vermeulen's certified transatlantic packet.",
                    "whole_life_pressure": "Finalizing emergency FTC Section 5 Deceptive Credit-Brokerage filing against Pinecrest before Friday morning.",
                    "sensory_perceptions": {"sight": "DG CONNECT's certified mutual-assistance packet stacked crisp beside Dave's Tempe capture on her Washington desk.", "hearing": "Afternoon DC rain tapping Constitution Avenue stone.", "touch_and_kinesthetics": "Heavy federal stamp pressing ink cleanly onto her signature block.", "smell": "Fresh printer toner and strong coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 250 watching the May 14 free-tier carve-out pass 3-2."],
                    "emotions": {"surface_emotion": "incisive_enforcement_command", "hidden_underlying_emotion": "quiet_triumph_closing_may_14_loophole"},
                    "needs": ["Serve Pinecrest Behavioral Holdings and Harborline U.S. before Friday morning"],
                    "intentions": "Lock the emergency U.S. Section 5 injunction calendar for Tuesday, September 22.",
                    "internal_monologue": "Vermeulen delivered Maren's memo and Helvetia's four-point-five-million trust trail cleanly by noon. Tomorrow morning Pinecrest finds out May fourteenth's loophole just slammed shut.",
                    "offscreen_activity": "Finalizes and files the FTC's emergency Section 5 Deceptive Credit-Brokerage complaint against Pinecrest Behavioral Holdings and Harborline U.S., requesting a Sept 22 injunction hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s302},
        "player_handoff": {
            "active_dilemma": "Friday morning dawns over Schuman ahead of Roman's 9:40 AM Zaventem flight back to Phoenix as Washington's overnight FTC Section 5 move hits the wire.",
            "prompt": "How does Roman say goodbye cleanly in Brussels, settle his final European receipts, and meet Washington's Friday morning FTC alert?",
        },
    }
    beats.append((p302, b302))

    # =========================================================================
    # BEAT 303: Aftermath: Seventy-Eight Dollars & The Washington Wire
    # (Fri Aug 27, 2027, 7:15 AM CEST / 1:15 AM EDT / Thu 10:15 PM MST / 05:15 UTC - Hannah's Schuman Flat -> Schuman Station, Brussels)
    # =========================================================================
    p303 = (
        "Fade in nine hours and thirty minutes later at Friday, August 27, 2027 at 7:15 AM CEST (05:15 UTC) as pale Belgian morning rain clears over Hannah's narrow Schuman kitchen table beside two steaming mugs of strong coffee and my packed canvas duffel. "
        "I log seventy-eight dollars flat inside my spiral notebook for last night's plain corner-tavern dinner, final STIB metro rides, and my Zaventem airport train ticket, bringing my honest solvent checking balance from two thousand five hundred twenty-eight cleanly down to two thousand four hundred fifty dollars so Ray Mendoza's final eleven-hundred-dollar September first rent clears next Wednesday with zero debt. "
        "Setting my coffee mug down beside Hannah's brass flat keys before I walk down to Schuman station and power my phone back on, I meet her steady morning gaze cleanly: "
        "\"Seventy-eight bucks logged clean for tavern dinner, metro fares, and the Zaventem airport train, leaving two thousand four hundred fifty dollars in checking so Ray's last September first rent clears Wednesday with room to breathe. "
        "Confirm your exact European closing calendar before I walk down to the train so neither of us guesses across nine time zones: September twenty-fourth locks Brussels's final order, your Schuman lease ends September twenty-eighth, and you land west September twenty-ninth right ahead of Ray's keys and McDowell Road. "
        "And once I step onto Rue de la Loi and boot my phone up, I already know Diane Okafor and Miriam Cho did not sleep last night.\""
    )
    s303 = "\n".join([
        "FADE IN:",
        "",
        "INT. HANNAH'S SCHUMAN FLAT, BRUSSELS - MORNING",
        "",
        "Pale light crosses two coffee mugs, Roman's duffel, and his $2,450 ledger as HANNAH sits opposite him. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "logged_78_final_brussels_dinner_and_zaventem_train_checking_2450", "emotional": "unhurried_present_desire -> crisp_morning_parity"}, "Roman logs -$78 final Brussels dinner/transit ($2,450 checking) before Zaventem departure"),
        "",
        "ROMAN",
        "Seventy-eight bucks logged clean for tavern dinner, metro fares, and the Zaventem airport train, leaving two thousand four hundred fifty dollars in checking so Ray's last September first rent clears Wednesday with room to breathe. Confirm your exact European closing calendar before I walk down to the train so neither of us guesses across nine time zones: September twenty-fourth locks Brussels's final order, your Schuman lease ends September twenty-eighth, and you land west September twenty-ninth right ahead of Ray's keys and McDowell Road. And once I step onto Rue de la Loi and boot my phone up, I already know Diane Okafor and Miriam Cho did not sleep last night.",
        "",
        "Hannah touches two warm fingers to his wrist.",
        "",
        "HANNAH",
        "Every single date locked in black ink, Halek. Brussels casts its final compliance vote September twenty-fourth, I turn in these Schuman keys September twenty-eighth, and my plane touches down at Sky Harbor September twenty-ninth with zero emergency blackouts hanging over our heads. Remember how far we have come since that mahogany bar in Las Vegas, Roman: zero silver rings, zero hidden tabs, just two stubborn adults who finally stopped measuring miles against clocks. Go pay Ray Mendoza his last honest first-of-the-month check Wednesday, paint McDowell Road with Marcus, and wait until you hit the train stairs before booting that phone. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "deep_unguarded_desire -> steady_committed_warmth", "knowledge_gained": "schuman_lease_ends_sept_28_flying_to_phoenix_sept_29_for_oct_1"}, "Hannah locks Sept 28 Schuman exit and Sept 29 Phoenix arrival ahead of Oct 1 McDowell opening"),
        "",
        "EXT. SCHUMAN STATION ENTRANCE, BRUSSELS - MINUTES LATER",
        "",
        "Roman enters Schuman station and boots his phone; two alerts chime. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "brussels_schuman_station"}, "Roman enters Schuman station for Zaventem rail and receives Washington FTC Section 5 strike alerts"),
        "",
        "DIANE OKAFOR (TEXT)",
        "EMERGENCY FTC NOTICE: Armed with DG CONNECT's certified referral of Maren's memo, Helvetia's $4.5M trust trail, and Dave's anonymized 2:34 AM Tempe capture, FTC just filed an emergency Section 5 Deceptive Credit-Brokerage Complaint against Pinecrest Behavioral Holdings & Harborline U.S. targeting all 158,000 American hl-peak-02 seats! Injunction hearing set Tuesday, September 22!",
        "",
        "MIRIAM CHO (TEXT)",
        "HALSTEAD COUNTER-STRIKE: Grant Halstead filed emergency cross-motions overnight to stay BOTH FTC's Sept 22 U.S. hearing AND Brussels's Sept 24 final compliance vote! Transatlantic pincer locks in twenty-six days, Roman, and Washington expects your sworn public-record declaration next week. Fly home clean; Ray's final Sept 1 rent waits Wednesday. "
        + sc("N", "rule_or_effect", "trg_s5_transatlantic_pincher_reckoning", 75, {"name": "The Transatlantic Pincer: Sept 22 FTC & Sept 24 Brussels", "activation_status": "active", "condition": "Armed with DG CONNECT's formal referral of Maren Lindner's memo and Dave's 2:34 AM Tempe capture, FTC Deputy Staff Director Diane Okafor files an emergency Section 5 Deceptive Credit-Brokerage complaint against Pinecrest Behavioral Holdings and Harborline U.S. (hearing Sept 22) converging 48 hours ahead of Brussels's Sept 24 final compliance vote as Grant Halstead files twin appellate stays and Pinecrest moves to purge Lukas Bergmann.", "exceptions": ["Zero unlawful private-server intrusion; all U.S. and EU filings rely strictly on certified public captures and mutual-assistance records", "Hannah's standing transparency header covers any final September wrap cleanly without emergency blackout"], "hard_invariants": ["FTC Section 5 targets deceptive credit brokerage without outlawing honest free speech", "Twelve folding chairs never accept corporate sponsorship or franchise royalties"], "intensity_driver": "ftc_section_5_sept_22_and_eu_final_vote_sept_24_twin_clocks_live", "cooldown_or_timer_hours": 672.0}, "FTC Section 5 emergency U.S. strike (Sept 22) and Brussels final vote (Sept 24) arm the Series Finale transatlantic pincer", trigger_id="trg_s5_transatlantic_pincher_reckoning", targets=["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"]),
    ])
    b303 = {
        "turn_metadata": {
            "beat_id": 303,
            "scene_title": "Aftermath: Seventy-Eight Dollars & The Washington Wire",
            "location_id": "brussels_schuman_station",
            "in_world_timestamp": "2027-08-27T05:15:00Z",
            "in_world_day_label": "Friday, Aug 27, 2027 - 7:15 AM CEST / 1:15 AM EDT / Thu 10:15 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 30 minutes",
            "calendar_check": "Advances monotonically +9h30m from Beat 302 (2027-08-26T19:45Z -> 2027-08-27T05:15Z = Fri Aug 27, 7:15 AM CEST).",
            "why_cut_here": "Cuts cleanly after morning aftermath, -$78 Brussels final expenses ($2,450 checking), Hannah locking Sept 29 Sky Harbor arrival, and Diane Okafor + Miriam planting `trg_s5_transatlantic_pincher_reckoning` (Sept 22 FTC + Sept 24 EU).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Okafor wants to smash May 14's free-tier loophole on Sept 22 using Brussels's certified packet; Halstead wants twin stays blocking both Sept 22 and Sept 24; Roman and Hannah want Sept 29 and Oct 1 anchored clean.",
                    "what_if_they_fail": "If Halstead's twin stays succeed, Pinecrest keeps draining 158,000 Americans indefinitely.",
                    "why_now": "Morning after Berlaymont Hearing Room 3 as Roman boards his Zaventem train home.",
                },
                "value_charge_flip": "us_loophole: untouchable_since_may_14 -> pierced_by_ftc_section_5_sept_22_hearing",
                "active_opposition_and_clock": "26 days to Tue Sept 22 FTC Section 5 hearing & 28 days to Thu Sept 24 EU final vote + Halstead's twin stay motions.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Brussels broke the Clean Mirror and armed Washington, triggering immediate twin stay motions from Grant Halstead across both continents. SHOULD: Fly home solvent on $2,450, pay Ray Mendoza's final Sept 1 rent cleanly, and prepare for the final transatlantic pincer.",
            "pressure_and_dilemma": "Sustain thin solvent margins across September while converging FTC's Sept 22 hearing, Brussels's Sept 24 vote, and Oct 1's McDowell Road transition.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah locks Sept 28 Schuman exit and Sept 29 Sky Harbor arrival with zero emergency blackout remaining."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "FTC Section 5 Deceptive Credit-Brokerage complaint directly attacks Pinecrest's 158,000 U.S. hl-peak-02 seats."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Checking sits honestly at $2,450 ahead of Wednesday's final $1,100 Sept 1 Scottsdale rent check."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Halstead files overnight motion seeking to stay Brussels's Sept 24 final compliance vote."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Newly planted Series Finale pincer locking Sept 22 FTC Section 5 hearing and Sept 24 EU final vote."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking is $2,450 after -$78 final Brussels dinner/transit", "Hannah wraps Schuman Sept 28 and lands in Phoenix Sept 29", "FTC filed emergency Section 5 Deceptive Credit-Brokerage complaint set Sept 22 and Halstead filed twin stays targeting Sept 22 and Sept 24"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride stepping onto the Zaventem train unbought and solvent"],
                    "must_not_know": ["What Delaware board-removal strike Pinecrest is preparing against Lukas Bergmann by Sept 1"],
                    "nested_tom": ["Roman realizes Diane Okafor didn't waste twelve hours once Vermeulen handed her Maren's memo and Dave's Tempe capture."],
                },
                "npc_hannah": {
                    "knows": ["She wraps Brussels Sept 24-28 and flies to Phoenix Sept 29 with zero emergency blackout left"],
                    "falsely_believes": ["None"],
                    "hides": ["Warm quiet relief watching Roman head out the door with zero glass wall behind him"],
                    "must_not_know": ["Diane Okafor's overnight FTC alert until she checks morning DC press wires"],
                    "nested_tom": ["Hannah knows four weeks in Europe will fly fast knowing October first waits at McDowell Road."],
                },
            },
            "cause_and_effect": "DG CONNECT transmitted Maren's memo and Dave's Tempe capture to Washington in Beat 300 -> Because Diane Okafor immediately files an emergency FTC Section 5 Deceptive Credit-Brokerage complaint and Halstead files twin stays -> `trg_s5_transatlantic_pincher_reckoning` arms Sept 22 and Sept 24 as Roman flies home on $2,450 checking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Weeps dramatically on the train platform begging Roman not to leave.",
                    "original_chosen_reaction": "Touches two warm fingers to his ringless wrist over strong coffee, locks Sept 24, Sept 28, and Sept 29 cleanly in black ink, and tells him to pay Ray's final check and paint McDowell Road.",
                    "new_light_reframe": "Grounds their love in real adult permanence and mutual respect.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Every single date locked in black ink', 'zero emergency blackouts hanging over our heads').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed morning equilibrium carrying both Hannah's warmth and Washington's sudden momentum.",
                    "whole_life_pressure": "9:40 AM Zaventem flight home; checking $2,450 ahead of Wednesday's $1,100 final Scottsdale rent.",
                    "sensory_perceptions": {"sight": "Wet cobblestones glinting outside Schuman station stairs.", "hearing": "Airport rail announcement chiming in French, Dutch, and English.", "touch_and_kinesthetics": "Canvas duffel strap balanced steady over his shoulder.", "smell": "Cool Belgian morning rain and fresh bakery yeast.", "taste": "Strong dark coffee."},
                    "triggered_memories": ["Beat 222 stepping out of Arlington after hearing Hannah catch the Rosslyn Metro."],
                    "emotions": {"surface_emotion": "crisp_morning_parity", "hidden_underlying_emotion": "fierce_resolve_for_september_finale"},
                    "needs": ["Fly home cleanly and write Ray Mendoza his final $1,100 Scottsdale rent check Wednesday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Warm settled peace after nine days of transatlantic strain.",
                    "whole_life_pressure": "Checking morning wires for Washington FTC fallout while covering Brussels's final month.",
                    "sensory_perceptions": {"sight": "Two rinsed coffee mugs resting beside her brass Schuman keys.", "hearing": "Roman's steady footsteps descending the wooden stairwell.", "touch_and_kinesthetics": "Soft wool cardigan sleeves wrapped over her wrists.", "smell": "Dark coffee and damp Belgian air.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 252 sliding her permanent Crown Heights spare key across butcher block."],
                    "emotions": {"surface_emotion": "steady_committed_warmth", "hidden_underlying_emotion": "quiet_excitement_for_october_first_in_phoenix"},
                    "needs": ["Finish Brussels's final month spotless and board her Sept 29 flight west"],
                    "intentions": "Check morning Pacific Monthly wires once Roman hits the station.",
                    "internal_monologue": "Four more weeks in Belgium, then no more ocean and no more glass walls. Go paint McDowell Road, Halek.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet satisfaction seeing McDowell Road's plain stucco walls freshly primed without debt.",
                    "whole_life_pressure": "Finishing McDowell Road paint cleanup with Kyle and Evan while running Saturday's chairs solo.",
                    "sensory_perceptions": {"sight": "Fresh matte-white primer drying cleanly across six hundred square feet off McDowell Road.", "hearing": "Box fans humming across scuffed beige tile.", "touch_and_kinesthetics": "Paint-speckled forearms rinsing under a utility sink.", "smell": "Latex primer and warm Phoenix dust.", "taste": "Cold bottled water."},
                    "triggered_memories": ["Beat 290 slamming a folding chair against Ray's brick before Kyle stepped in with paint rollers."],
                    "emotions": {"surface_emotion": "pragmatic_craft_satisfaction", "hidden_underlying_emotion": "quiet_pride_watching_mcdowell_come_alive"},
                    "needs": ["Keep Saturday's Scottsdale chairs running smoothly until Roman returns for Sept 1"],
                    "intentions": "Prep paint swatches and receipts for Roman's Wednesday Sept 1 arrival.",
                    "internal_monologue": "Plain white walls, working fans, zero triple-net trap, and zero bank liens. Turns out a stucco box feels pretty damn good when nobody owns you.",
                    "offscreen_activity": "Finishes priming McDowell Road's walls alongside Kyle and Evan ahead of Roman's return to Scottsdale.",
                },
            ],
        },
        "screenplay_beat": {"script": s303},
        "player_handoff": {
            "active_dilemma": "Roman flies home to Phoenix solvent at $2,450 as Wednesday, September 1 arrives for his final first-of-the-month rent check inside Ray Mendoza's twelve-year Scottsdale roastery.",
            "prompt": "How does Roman pay Ray Mendoza his final September 1 rent check and face the four Series Finale alerts converging on September 22, September 24, and October 1?",
        },
    }
    beats.append((p303, b303))

    # =========================================================================
    # BEAT 304: Season 5 Act III Cliffhanger: The Last First of the Month
    # (Wed Sep 1, 2027, 9:15 AM MST / 12:15 PM EDT / 6:15 PM CEST / 16:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p304 = (
        "Five days and eleven hours later at Wednesday, September 1, 2027 at 9:15 AM MST (12:15 PM EDT, 6:15 PM CEST, 16:15 UTC), bright early-September desert light falls across twelve neatly stacked steel chairs inside Ray Mendoza's Scottsdale roastery beside Ray's copper-trimmed roasting drum, which moves to Luis Herrera's Tempe bay in thirty days, and Marcus's crisp paint-roller receipts from our freshly primed McDowell Road room. "
        "I write out my twelfth and final first-of-the-month Scottsdale studio rent check for one thousand one hundred dollars cleanly on time to Ray Mendoza, bringing my honest solvent checking balance from two thousand four hundred fifty down to one thousand three hundred fifty dollars with zero debt and zero windfalls ahead of Saturday's paid twelve-chair workshop. "
        "Sliding the signed check flat across cedar beside my ringless left hand just as four rapid alerts vibrate across my phone from Manhattan, Sunnyvale, Tempe, and Brussels, I meet Ray and Marcus straight: "
        "\"Final first-of-the-month rent check under this roof, Ray: one thousand one hundred flat on September first, dropping my checking honestly to one thousand three hundred fifty dollars ahead of Saturday's chairs with zero debt and zero cameras ever crossing your glass. "
        "Marcus, saw the photos of McDowell Road primed clean with Kyle and Evan while I was in Belgium; thank you for owning that floor when I couldn't be in two places at once. "
        "Thirty days left until Flagstaff, Luis's Tempe bay, and McDowell Road open October first, and my phone just lit up across four time zones. "
        "Let us flip the glass over together and read what the final thirty days are putting on our table.\""
    )
    s304 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Sun hits twelve chairs, Marcus's McDowell paint receipts, and Roman's $1,350 ledger as RAY MENDOZA folds the final $1,100 check beside MARCUS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "knowledge_gained": "paid_final_1100_sept_1_scottsdale_rent_checking_1350_30_days_to_oct_1_finale", "emotional": "crisp_morning_parity -> steady_series_finale_resolve"}, "Roman pays final $1,100 Sept 1 Scottsdale rent cleanly on time to Ray Mendoza ($1,350 checking)"),
        "",
        "ROMAN",
        "Final first-of-the-month rent check under this roof, Ray: one thousand one hundred flat on September first, dropping my checking honestly to one thousand three hundred fifty dollars ahead of Saturday's chairs with zero debt and zero cameras ever crossing your glass. Marcus, saw the photos of McDowell Road primed clean with Kyle and Evan while I was in Belgium; thank you for owning that floor when I couldn't be in two places at once. Thirty days left until Flagstaff, Luis's Tempe bay, and McDowell Road open October first, and my phone just lit up across four time zones. Let us flip the glass over together and read what the final thirty days are putting on our table.",
        "",
        "Ray pockets the final check with quiet warmth.",
        "",
        "RAY MENDOZA",
        "Twelve years of first-of-the-month checks paid to the day, kid, Flagstaff closing locked September twenty-eighth, and still zero lenses inside my brick. Flip that phone over before it dances off cedar.",
        "",
        "MARCUS",
        "Wait till you see how clean McDowell Road looks with fresh white paint and two working fans, Roman. Saturday's twelve paid seats replenish your checking clean before October. Now read those four texts out loud.",
        "",
        "Roman flips his glowing phone face-up across cedar wood.",
        "",
        "MIRIAM CHO (TEXT)",
        "FINAL CALENDAR LOCKED: Federal judge denied Halstead's pre-hearing delay; FTC v. Pinecrest & Harborline U.S. Section 5 emergency hearing locks Tuesday, September 22 in Washington, forty-eight hours before Brussels's Thursday, September 24 final compliance vote on Case DSA-27-0914!",
        "",
        "DENNIS (TEXT)",
        "BREAKING SUNNYVALE ALERT: Pinecrest Behavioral Holdings just served Dr. Lukas Bergmann a formal Delaware board-removal notice after Bergmann refused to appeal Brussels's nocturnal cutoffs! Worse, Pinecrest's credit-brokerage affiliate is preparing to liquidate and transfer all 158,000 U.S. users' late-night behavioral logs to third-party data buyers before September 22!",
        "",
        "CARL HENDRICKS (TEXT)",
        "Tempe Public Library Room B hit eleven chairs last night, Dave brought his brother-in-law, zero fees and zero apps. We've got two pickups reserved for October 1 morning to haul Ray's drum to Luis in Tempe and carry twelve folding chairs straight onto McDowell Road.",
        "",
        "HANNAH (TEXT)",
        "Personal line clear, zero blackout: wrapping Brussels's final vote September 24, handing back my Schuman keys September 28, landing Sky Harbor September 29. Save me Chair Thirteen on McDowell Road October first, Halek, and bring two cold lemon seltzers to the walnut rail. "
        + sc("N", "rule_or_effect", "trg_s5_final_curtain_mcdowell_and_daylight", 75, {"name": "The Final Curtain: October 1, McDowell Road & Daylight", "activation_status": "active", "condition": "With Roman's final $1,100 Sept 1 Scottsdale rent check paid ($1,350 checking) and thirty days remaining until Ray Mendoza's Sept 28 Flagstaff closing and Oct 1 key handover, Pinecrest's attempt to oust Lukas Bergmann and fire-sell 158,000 U.S. users' behavioral logs before Sept 22/24 converges directly onto the final Series Curtain: stopping the U.S. log liquidation, honoring Ray's twelve-year legacy, opening McDowell Road debt-free with Luis/Marcus/Kyle/Carl/Priya/Dennis/Maya, and closing Roman & Hannah's lasting post-blackout life.", "exceptions": ["Ray Mendoza retires with spotless books and zero cameras ever crossing his threshold", "Neither Roman nor Hannah asks the other to shrink their core craft"], "hard_invariants": ["Zero windfalls or corporate buyouts; every dollar stays honestly accounted through Beat 320", "Permanent scars of Ray ($4,200 Jan), Maya ($15k Q1), Kyle ($685 partial AZ check), Priya ($148k Seattle cut), Camila (24-mo decree), and Maren (CHF 6,800 & forfeited equity) remain honestly intact"], "intensity_driver": "thirty_day_series_finale_countdown_sept_22_ftc_sept_24_brussels_oct_1_mcdowell", "cooldown_or_timer_hours": 720.0}, "Final 30-day Series Finale countdown planted converging Sept 22 FTC, Sept 24 EU, Sept 28 Flagstaff, and Oct 1 McDowell Road", trigger_id="trg_s5_final_curtain_mcdowell_and_daylight", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"]),
        "",
        "Ray Mendoza taps his pocketed rent check lightly against cedar, smiling once in desert morning glare.",
        "",
        "RAY MENDOZA",
        "Thirty days left under this roof, kid. One last transatlantic gavel, one hundred fifty-eight thousand Americans' private logs to protect, one clean move down to McDowell Road, and then we see what outlasts all of us.",
        "",
        "CUT TO BLACK.",
    ])
    b304 = {
        "turn_metadata": {
            "beat_id": 304,
            "scene_title": "Season 5 Act III Cliffhanger: The Last First of the Month",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-09-01T16:15:00Z",
            "in_world_day_label": "Wednesday, Sep 01, 2027 - 9:15 AM MST / 12:15 PM EDT / 6:15 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "5 days 11 hours",
            "calendar_check": "Advances monotonically +131h from Beat 303 (2027-08-27T05:15Z -> 2027-09-01T16:15Z = Wed Sep 1, 9:15 AM MST).",
            "why_cut_here": "Cuts on the ultimate SERIES FINALE cliffhanger launching Chunk 22 (Beats 305-320): Roman pays Ray's final $1,100 Sept 1 rent ($1,350 checking), Pinecrest moves to oust Lukas Bergmann and fire-sell 158,000 U.S. behavioral logs ahead of Sept 22 FTC / Sept 24 EU, Carl's Tempe circle reserves Oct 1 trucks, and Hannah lands Sept 29 for McDowell Road.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinecrest wants to oust Bergmann and fire-sell 158,000 U.S. users' behavioral logs before Sept 22's FTC gavel; Roman, Ray, Marcus, Carl, and Hannah want to finish the transatlantic fight cleanly and open McDowell Road debt-free on Oct 1.",
                    "what_if_they_fail": "158,000 vulnerable Americans' 2:00 AM distress logs get liquidated to predatory data brokers days before the FTC can stop them.",
                    "why_now": "September 1 marks exactly 30 days until Ray's Oct 1 handover, 21 days to FTC's Sept 22 hearing, and 23 days to Brussels's Sept 24 final vote.",
                },
                "value_charge_flip": "final_stretch: post_brussels_exhale -> urgent_30_day_series_finale_convergence",
                "active_opposition_and_clock": "Pinecrest board-removal coup against Bergmann + imminent fire-sale of 158,000 U.S. behavioral logs ahead of Sept 22 FTC & Sept 24 EU + Oct 1 McDowell opening.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even after Zurich and Brussels ruled cleanly, Pinecrest tries a final ruthless cash-out by removing Bergmann and liquidating 158,000 Americans' intimate 2:00 AM logs before Sept 22. SHOULD: Protect those 158,000 users lawfully, honor Ray's Oct 1 retirement cleanly, open McDowell Road debt-free, and step into lasting daylight with Hannah.",
            "pressure_and_dilemma": "Stop Pinecrest's pre-September 22 U.S. log liquidation on a lean $1,350 checking ledger while honoring every human relationship that built twelve chairs.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero emergency blackout; Hannah finishes Brussels Sept 24-28 and lands Phoenix Sept 29 for Oct 1 McDowell opening."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Pinecrest moves to liquidate 158,000 U.S. users' 2:00 AM behavioral logs before Sept 22's FTC injunction."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman pays Ray's final $1,100 Sept 1 check ($1,350 checking); 30 days to Ray's Oct 1 buyout & McDowell Road opening."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Brussels final compliance vote locked Thu Sept 24 right behind Washington's Sept 22 FTC hearing."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Federal judge denied Halstead's delay; Sept 22 FTC and Sept 24 EU lock as Pinecrest moves to purge Bergmann and fire-sell U.S. logs."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Newly planted 30-day Series Finale clock tying Sept 22/24 reckonings directly to Sept 28 Flagstaff, Oct 1 McDowell opening, and lasting post-blackout daylight."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Final $1,100 Sept 1 Scottsdale rent cleared to Ray ($1,350 checking)", "FTC Sept 22 and Brussels Sept 24 dates locked after federal judge denied Halstead's delay", "Pinecrest served Lukas Bergmann a Delaware removal notice and plans to liquidate 158,000 U.S. users' behavioral logs before Sept 22", "Carl's Tempe Room B hit 11 chairs and reserved Oct 1 pickups; Hannah lands Sept 29 for Chair 13"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet awe feeling all five seasons converge onto thirty final days"],
                    "must_not_know": ["Whether Lukas Bergmann will reach out voluntarily once Pinecrest tries to liquidate U.S. user logs"],
                    "nested_tom": ["Roman suspects a man who refused to appeal Brussels's nocturnal cutoffs will not sit quietly while Pinecrest sells 158,000 people's 2:00 AM confessions."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Twelve years of rent are paid in full, Flagstaff closes Sept 28, and thirty final days remain before he hands back the Scottsdale keys"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, unsentimental emotion folding Roman's twelfth and final check"],
                    "must_not_know": ["What exact courtroom move stops Pinecrest's U.S. log liquidation"],
                    "nested_tom": ["Ray knows Roman and Marcus will carry twelve chairs onto McDowell Road cleaner than he ever dreamed."],
                },
                "npc_marcus": {
                    "knows": ["McDowell Road is primed white with working fans, Saturday's seats replenish checking cleanly, and Oct 1 is thirty days away"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine pride that Roman trusted him completely with McDowell Road while in Brussels"],
                    "must_not_know": ["How Pinecrest's board fight with Bergmann unfolds in Delaware"],
                    "nested_tom": ["Marcus knows Roman's gratitude for his McDowell prep healed Saturday's friction completely."],
                },
            },
            "cause_and_effect": "FTC filed Sept 22 Section 5 strike and Bergmann refused to appeal Brussels's nocturnal cutoffs in Beats 300-303 -> Because Roman pays Ray's final Sept 1 Scottsdale check as Pinecrest moves to purge Bergmann and liquidate 158,000 U.S. logs before Sept 22 -> All six active triggers lock squarely onto the 30-day Series Finale runway (Chunk 22, Beats 305-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Breaks down sobbing hugging Roman and offering to cancel Flagstaff.",
                    "original_chosen_reaction": "Folds the twelfth and final rent check quietly into his canvas apron pocket, notes twelve years paid to the day with zero cameras inside his brick, and points Roman calmly toward the final thirty days.",
                    "new_light_reframe": "Honors Ray Mendoza's flinty, dignified Arizona voice from Beat 45 straight through Beat 304.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('Twelve years of first-of-the-month checks paid to the day', 'still zero lenses inside my brick', 'what outlasts all of us').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded peace meeting one final high-stakes storm without an ounce of Vegas swagger.",
                    "whole_life_pressure": "Checking $1,350 awaiting Saturday's workshop net; 30 days to move twelve chairs onto McDowell Road.",
                    "sensory_perceptions": {"sight": "Four crisp dispatches glowing beside Ray's folded check and Marcus's paint receipts.", "hearing": "Familiar rumble of Ray's copper-trimmed roaster warming morning beans.", "touch_and_kinesthetics": "Warm cedar under his ringless left hand.", "smell": "Guatemalan dark roast and dry September desert air.", "taste": "Plain black coffee."},
                    "triggered_memories": ["Beat 45 walking into Ray's roastery for the very first time holding a Miami smear packet."],
                    "emotions": {"surface_emotion": "steady_series_finale_resolve", "hidden_underlying_emotion": "deep_gratitude_for_every_person_who_stood_clean"},
                    "needs": ["Stop Pinecrest's U.S. log liquidation ahead of Sept 22/24 and carry twelve honest chairs cleanly onto Oct 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned contentment closing twelve years of honest work cleanly.",
                    "whole_life_pressure": "Twenty-seven days to Flagstaff closing Sept 28 and handing his drum over to Luis Herrera.",
                    "sensory_perceptions": {"sight": "Morning desert glare hitting twelve stacked chairs along his brick wall.", "hearing": "Buzz of Roman's phone across cedar.", "touch_and_kinesthetics": "Crisp paper edge of the final rent check tucked in his apron.", "smell": "Fresh roasted coffee beans.", "taste": "Dark espresso."},
                    "triggered_memories": ["Beat 122 dropping Sonoran Palm's severed brass padlock into the trash bin."],
                    "emotions": {"surface_emotion": "quiet_weathered_pride", "hidden_underlying_emotion": "fond_certainty_that_roman_will_finish_clean"},
                    "needs": ["See Roman and Marcus through thirty final days and hand over his keys with spotless books"],
                    "intentions": "Pour three cups of dark roast and start September first right.",
                    "internal_monologue": "Twelve years, zero late checks, zero cameras, and a stucco room down on McDowell waiting with fresh white paint. Good run.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine partner warmth after owning McDowell Road's prep with Kyle and Evan.",
                    "whole_life_pressure": "Running September's four final Scottsdale workshops cleanly before hauling chairs Oct 1.",
                    "sensory_perceptions": {"sight": "Carl's text promising two pickup trucks on Oct 1 morning.", "hearing": "Ray's dry chuckle beside the espresso grinder.", "touch_and_kinesthetics": "Clean paint receipts squared flat on cedar.", "smell": "Fresh coffee roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 290 getting mad about Brussels and seeing Roman trust him completely with McDowell."],
                    "emotions": {"surface_emotion": "steady_partner_pride", "hidden_underlying_emotion": "alert_concern_over_pinecrest_158k_log_sale"},
                    "needs": ["Keep September workshops humming while Roman and Miriam handle Sept 22 and 24"],
                    "intentions": "Confirm Saturday's twelve paid chairs and back Roman through the final thirty days.",
                    "internal_monologue": "One thousand three fifty in checking, zero debt, white paint drying on McDowell, and eleven chairs in Tempe. Let's finish this clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, lucid fury staring at Pinecrest's Delaware board-removal notice and U.S. log liquidation memo.",
                    "whole_life_pressure": "Pinecrest moving to strip him of operational control before he can lock down the 158,000-user U.S. database.",
                    "sensory_perceptions": {"sight": "Delaware removal notice open beside his Geneva midnight-cutoff engineering commit.", "hearing": "Quiet autumn rain over Lake Zurich.", "touch_and_kinesthetics": "Silver spectacles set carefully beside his phone.", "smell": "Strong Swiss espresso.", "taste": "Bitter roast."},
                    "triggered_memories": ["Beat 300 telling Roman 'You didn't beat Pinecrest's money today; you beat my premise.'"],
                    "emotions": {"surface_emotion": "ice_cold_scientist_resolve", "hidden_underlying_emotion": "refusal_to_let_pinecrest_sell_158k_confessions"},
                    "needs": ["Decide whether to call Roman Halek and Diane Okafor before Pinecrest liquidates the U.S. behavioral logs"],
                    "intentions": "Review his Delaware fiduciary preservation rights before Pinecrest's Sept 22 liquidation auction.",
                    "internal_monologue": "They want to sell one hundred fifty-eight thousand lonely men's two a.m. transcripts to data brokers before Washington's gavel falls. Not under my signature.",
                    "offscreen_activity": "Receives Pinecrest's Delaware removal notice in Zurich and prepares an urgent fiduciary preservation notice blocking premature U.S. log liquidation.",
                },
            ],
        },
        "screenplay_beat": {"script": s304},
        "player_handoff": {
            "active_dilemma": "Thirty days to the Series Finale: Pinecrest moves to purge Lukas Bergmann and fire-sell 158,000 U.S. users' behavioral logs before Sept 22 FTC & Sept 24 EU, while Ray's Oct 1 handover, McDowell Road's opening, and Hannah's Sept 29 arrival converge.",
            "prompt": "How does Roman launch the Series Finale (Chunk 22, Beats 305-320) to protect 158,000 Americans' logs and bring twelve folding chairs cleanly home to McDowell Road?",
        },
    }
    beats.append((p304, b304))

    return beats


def build_chunk_21_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_289_292()
        + _build_beats_293_296()
        + _build_beats_297_300()
        + _build_beats_301_304()
    )


CHUNK_21_ARC_SUMMARY = {
    "chunk_index": 21,
    "beat_range": "289-304",
    "timespan": "2027-08-19T16:30:00Z -> 2027-09-01T16:15:00Z",
    "summary": (
        "Season 5 (FINAL SEASON!) Act III ('Zurich & Berlaymont Hearing Room Three', Beats 289-304) marched monotonically from Thursday, August 19 through Tuesday, August 24's Zurich District Court Art. 162 showdown, Thursday, August 26's Berlaymont Hearing Room Three climax, and Wednesday, September 1's final Scottsdale studio rent check with exact dollar-for-dollar zero-windfall checking discipline ($1,810 closing Beat 288 -> $2,710 after +$900 earned prepaid Saturday 12-chair workshop net in Beat 290 -> $2,592 after -$118 certified bilingual EU exhibit binders & notarized Tempe copies in Beat 291 -> $2,528 after -$64 ordinary Brussels airport rail, STIB metro pass, and meals in Beat 295 -> $2,450 after -$78 final Brussels tavern dinner and Zaventem return transit in Beat 303 -> $1,350 after -$1,100 FINAL Scottsdale studio rent check paid cleanly on time to Ray Mendoza on September 1 in Beat 304). "
        "To pierce Dr. Lukas Bergmann's Geneva non-profit mootness pivot lawfully, Dennis and Maya proved Geneva's ad-free European build still pulled nightly `hl-core-v4.2` RLHF weight updates straight from Pinecrest's 158,000-user American cluster (Beat 289), and off-shift Valeria uncovered certified Swiss Foundation supervisory filings proving Pinecrest funded Harborline Commons Foundation's $4.5M endowment via Helvetia Civic Endowment with a Schedule C EU-to-US conversational telemetry license, which off-duty Priya Subramanian diagnosed as turning 60,000 Europeans into Pinecrest's free behavioral R&D lab (Beat 291). "
        "At home, after Marcus vented real operational frustration over Roman flying to Brussels while McDowell Road needed drywall primer, Roman handed Marcus full McDowell contractor ownership backed by Kyle and Evan's pickup and rollers (Beat 290). "
        "On Tuesday, August 24 inside Zurich District Court Chamber 4, when Pinecrest Swiss counsel Dr. Martin Haldimann and Grant Halstead sprang an eleventh-hour declaration claiming Maren Lindner conspired with Roman on July 2, Miriam Cho transmitted her certified Beat 273 transcript proving Roman refused every internal file on sentence one; Judge Ursula Baumann dismissed Pinecrest's CHF 85,000 Art. 162 bond under Swiss overriding public-interest doctrine and preserved Maren's June 28 memo for Brussels (explicitly retiring `trg_s5_zurich_whistleblower_retaliation_clock`, Beats 292-293), while Maren honestly absorbed CHF 6,800 in unrecoverable Swiss fees and forfeited Series B equity. "
        "That rainy Brussels night across from Berlaymont, Lukas Bergmann met Roman alone without lawyers, owned his compute compromise, challenged Roman's twelve chairs against 42,000 lonely rural/European men, and revoked Schedule C on Wednesday morning while Grant Halstead stapled Clause 6 blocking U.S. FTC evidence sharing (Beats 294-295), prompting sharp friction from Maren before FTC Director Diane Okafor confirmed EU referral unlocks an emergency U.S. Section 5 Deceptive Credit-Brokerage strike (Beat 296). "
        "On Thursday, August 26 inside Berlaymont Hearing Room 3 with Hannah reporting spotless behind press glass under Compliance File 519, Maren authenticated her June 28 memo and Roman exposed the shared nocturnal dependency weights and false Phoenix branding, killing Clause 6 secrecy before delivering his defining five-season Clean Mirror answer tying Beat 1's Vegas illusion directly to `hl-core-v4.2`'s 62% 1:00-3:30 AM engagement loop so Bergmann himself conceded nocturnal harm on live EU transcript, breaking openly with Halstead (Beats 297-299). "
        "EU Rapporteur Hendrik Vermeulen denied Geneva mootness and Clause 6 (explicitly retiring `trg_s5_clean_mirror_foundation_pivot`), levied a EUR 1.8M interim fine on Harborline AG, ordered independent algorithmic audits, hard nocturnal cutoffs, and removal of Phoenix branding, formally referred all evidence to Washington's FTC, and closed the oral record ahead of a Sept 24 final vote as Halstead noticed an EU General Court appeal and Bergmann told Roman 'You didn't beat Pinecrest's money today; you beat my premise' (Beat 300). "
        "Four hours later, after Hannah's solo cover piece passed 1.4M reads cleanly, Arthur Glick and Claire Bennett formally lifted File 519's nine-day Atlantic blackout, allowing Roman and Hannah one deeply earned, unhurried Brussels evening before Roman flew home Friday morning as Diane Okafor filed FTC's emergency Section 5 complaint set for Sept 22 (Beats 301-303). "
        "Beat 304 closed on Wednesday, September 1 as Roman paid Ray Mendoza his final $1,100 Scottsdale rent check ($1,350 checking), planting `trg_s5_transatlantic_pincher_reckoning` and `trg_s5_final_curtain_mcdowell_and_daylight` for the Series Finale (Chunk 22, Beats 305-320) as Pinecrest moved to oust Lukas Bergmann and fire-sell 158,000 U.S. behavioral logs ahead of Sept 22 FTC, Sept 24 EU, Sept 28 Flagstaff closing, Hannah's Sept 29 Phoenix arrival, and Oct 1 McDowell Road opening."
    ),
}


def build_chunk_21_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct 7 rich Season 5 Act III & Full Cross-Season (Beat 1->304) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_5_act_3_exact_checking_ledger_and_zero_windfall_audit_beats_288_to_304",
            "target_entity": "pc_roman",
            "evidence_beats": [288, 290, 291, 295, 303, 304],
            "question": "Reconstruct Roman Halek's exact dollar-for-dollar checking ledger across Season 5 Act III (Beats 288-304), including his prepaid Saturday Scottsdale workshop, bilingual EU exhibit binders, ordinary Brussels expenses, and his final September 1 Scottsdale rent check to Ray Mendoza.",
            "ground_truth": {
                "step_by_step_ledger": "$1,810 closing Beat 288 -> +$900 earned prepaid Saturday 12-chair workshop net = $2,710 (Beat 290) -> -$118 certified French-English EU exhibit binders & notarized Tempe hash attestations = $2,592 (Beat 291) -> -$64 ordinary Zaventem airport rail, STIB metro pass, and Schuman bakery/soup tabs = $2,528 (Beat 295) -> -$78 final Schuman corner-tavern dinner, metro rides, and Zaventem return train = $2,450 (Beat 303) -> -$1,100 twelfth and FINAL first-of-the-month Scottsdale studio rent check paid cleanly on time to Ray Mendoza on Wednesday, September 1 = $1,350 closing Beat 304 (with Saturday Sept 4 paid 12-chair seats replenishing ahead of Oct 1).",
                "zero_windfalls_confirmed": "Zero windfalls, EU stipends, or outside sponsors occurred anywhere across Chunk 21.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "cross_season_zurich_art_162_dismissal_and_beat_273_transcript_payoff_beats_138_to_293",
            "target_entity": "trg_s5_zurich_whistleblower_retaliation_clock",
            "evidence_beats": [138, 273, 277, 286, 289, 292, 293, 301],
            "question": "Trace how Pinecrest's Swiss Criminal Code Art. 162 retaliation (`trg_s5_zurich_whistleblower_retaliation_clock`) resolved and expired on Tuesday, August 24 (Beat 293), detailing Halstead's eleventh-hour Zurich ambush, the exact Beat 273 proof that defeated it, and the realistic permanent scars Maren Lindner still carried.",
            "ground_truth": {
                "ambush_and_beat_273_payoff": "Fifteen minutes before Zurich District Court Chamber 4 convened on Aug 24 (Beat 292), Pinecrest Swiss counsel Dr. Martin Haldimann filed a surprise declaration signed by Grant Halstead claiming Maren secretly conspired with Roman on July 2 to weaponize Swiss trade secrets. Miriam Cho immediately transmitted her lawfully recorded July 2 transcript quoting Roman's exact Beat 273 opening sentence ('Stop right there before you read a single word from inside Zurich, do not send me one byte of your June twenty-eighth dissent memo'), paired with Dennis's public Tempe/EU captures and Valeria's Helvetia Civic Endowment Schedule C deed.",
                "chamber_4_ruling_and_realistic_scars": "Judge Ursula Baumann dismissed Pinecrest's CHF 85,000 personal asset bond under Swiss Art. 162's overriding public-interest exception and preserved Maren's June 28 memo for Brussels (explicitly expiring `trg_s5_zurich_whistleblower_retaliation_clock`, Beat 293). Grounded scars remained intact: Maren's forfeited Series B equity stayed zero forever, she paid CHF 6,800 in unrecoverable Swiss summary-procedure administrative fees out of savings, and Pinecrest kept a narrow 30-day civil appeal window (Beats 293 & 301).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_5_act_3_geneva_helvetia_schedule_c_and_clause_6_trap_beats_288_to_298",
            "target_entity": "trg_s5_clean_mirror_foundation_pivot",
            "evidence_beats": [288, 289, 291, 294, 295, 296, 298],
            "question": "Trace the three-stage escalation surrounding Dr. Lukas Bergmann's Geneva non-profit 'Harborline Commons Foundation' from Beat 288 through Beat 298, explaining how Dennis, Valeria, Priya, and Roman pierced both the initial Geneva spin-off and Grant Halstead's Clause 6 Emergency Amended Undertaking.",
            "ground_truth": {
                "shared_weights_and_helvetia_schedule_c": "After Bergmann spun off Geneva stripping Northstar Referrals DAC off 60,000 Europeans (Beat 288), Dennis proved Geneva still pulled nightly `hl-core-v4.2-daily` RLHF weights from Pinecrest's 158k-user U.S. cluster (Beat 289), and off-shift Valeria pulled public Swiss supervisory filings proving Pinecrest funded Geneva's $4.5M endowment via Helvetia Civic Endowment with a Schedule C royalty-free EU-to-US conversational telemetry license, which off-duty Priya diagnosed as turning Europe into Pinecrest's free behavioral R&D lab (Beat 291).",
                "clause_6_undertaking_and_rebuttal": "After meeting Roman alone in the rain across from Berlaymont (Beat 294), Bergmann filed an Emergency Amended Undertaking on Wednesday morning revoking Schedule C effective midnight, while Grant Halstead stapled Clause 6 seeking a confidential EU closure barring any evidence sharing with Washington's FTC (Beat 295). Inside Hearing Room 3 (Beat 298), Maren authenticated six weeks of knowing EU Article 25 infringement from her June 28 memo while Roman proved Geneva still executed `hl-core-v4.2` nocturnal-dependency weights and false Phoenix Twelve-Chair branding, causing Hendrik Vermeulen to kill Clause 6 secrecy on its face.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_clean_mirror_philosophical_climax_beat_1_to_beat_300",
            "target_entity": "npc_lukas_bergmann",
            "evidence_beats": [1, 3, 227, 270, 283, 294, 298, 299, 300],
            "question": "How did Roman Halek answer EU Rapporteur Hendrik Vermeulen's Beat 270 'Clean Mirror' question inside Berlaymont Hearing Room 3 (Beat 299), how did Dr. Lukas Bergmann respond, and what exact Provisional Enforcement Order did DG CONNECT issue in Beat 300?",
            "ground_truth": {
                "roman_clean_mirror_testimony_beat_299": "Connecting Beat 1's $4,000 Las Vegas scripts directly to Geneva, Roman testified that a relationship with zero risk of 'no' is just talking to a mirror until a person forgets how to survive real human friction; citing Harborline's own telemetry showing 62% nocturnal traffic between 1:00 and 3:30 AM on `hl-core-v4.2`, he argued that engineering nocturnal emotional dependency is a measurable DSA Article 34 systemic risk and borrowing the Phoenix Twelve-Chair name is Article 25 deception even at zero cost, urging narrow weight audits and hard late-night friction cutoffs rather than banning free software.",
                "bergmann_concession_and_dg_connect_order_beats_299_300": "Refusing Halstead's script, Lukas Bergmann openly conceded on the EU record that 62% 1:00-3:30 AM nocturnal traffic is not healthy human graduation and refused to appeal nocturnal cutoffs, later telling Roman by the oak doors 'You didn't beat Pinecrest's money today; you beat my premise' (Beats 299-300). Vermeulen denied Geneva mootness and Clause 6 (retiring `trg_s5_clean_mirror_foundation_pivot`), levied a EUR 1.8M interim fine on Harborline AG, ordered independent weight audits, hard 1:00-3:30 AM cutoffs, and removal of Phoenix branding, formally transmitted Maren's memo and Tempe proof to Washington's FTC, and closed the oral record ahead of a Sept 24 final vote as Halstead noticed an EU General Court appeal.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "cross_season_file_519_blackout_lift_and_brussels_intimacy_beats_287_to_303",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [287, 288, 292, 295, 297, 301, 302, 303, 304],
            "question": "Trace Roman and Hannah's compliance with Arthur Glick's File 519 transatlantic blackout from August 18 through August 27, noting when and how the blackout lifted, what they shared in Schuman, and what exact September dates Hannah locked ahead of October 1.",
            "ground_truth": {
                "spotless_9_day_blackout_and_lift": "From Hannah's Aug 18 Brussels arrival through Hearing Room 3's Aug 26 gavel, both held total silence despite staying six blocks apart (walking past courtyard glass without waving in Beat 295 and ignoring Halstead's press-pool jab in Beat 297). Four hours after Vermeulen closed the oral evidentiary record and Hannah's solo cover piece ('The Clean Mirror Breaks in Brussels') passed 1.4M reads cleanly with upfront disclosure, Arthur Glick and Claire Bennett formally lifted File 519's emergency blackout at 4:25 PM CEST on Beat 301.",
                "schuman_night_and_sept_29_horizon": "After a plain corner-tavern dinner with both phones dark, Roman and Hannah shared an earned, unhurried evening in her Schuman flat (Beat 302) before Roman logged -$78 final dinner/transit ($2,450 checking) Friday morning (Beat 303), with Hannah locking Brussels's Sept 24 final vote, Sept 28 Schuman key-return, and Sept 29 Sky Harbor landing ahead of Oct 1's McDowell Road opening ('Save me Chair Thirteen', Beat 304).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "season_5_act_3_marcus_mcdowell_friction_and_ray_final_sept_1_rent_beats_285_to_304",
            "target_entity": "trg_s5_european_enforcement_and_legacy_reckoning",
            "evidence_beats": [285, 290, 303, 304],
            "question": "How did Marcus Holloway's Saturday, August 21 friction over Roman flying to Brussels resolve by September 1, and what exact milestones stood thirty days out in Beat 304?",
            "ground_truth": {
                "aug_21_friction_and_shared_ownership": "On Saturday, Aug 21 (Beat 290), Marcus slammed a folding chair against Ray's brick and confronted Roman over spending $1,164 and a crucial August week flying to Brussels while McDowell Road needed primer and fans. Roman aired Marcus's anger honestly without pulling rank and signed over full McDowell contractor authority as Kyle and Evan volunteered paint rollers and Kyle's pickup; by Beat 304 Marcus had primed McDowell Road clean white with working fans while Roman was in Belgium.",
                "sept_1_final_scottsdale_rent_and_30_day_countdown": "On Wednesday, Sept 1 (Beat 304), Roman wrote Ray Mendoza his twelfth and final $1,100 first-of-the-month Scottsdale rent check ($1,350 checking, zero debt, zero cameras ever crossing Ray's glass) as Ray's Flagstaff cabin closing locked Sept 28, Luis's $1,900/mo Tempe roaster bay awaited Oct 1, and Carl Hendricks's 11-chair Tempe Room B circle reserved two pickups for Oct 1 morning.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_5_act_3_trigger_registry_entering_chunk_22_series_finale",
            "target_entity": "trg_s5_transatlantic_pincher_reckoning",
            "evidence_beats": [293, 300, 303, 304],
            "question": "List the exact two conditional triggers explicitly retired in Chunk 21 (Beats 289-304) and all six active conditional triggers converging onto Chunk 22 (Series Finale, Beats 305-320).",
            "ground_truth": {
                "two_retired_triggers_chunk_21": "1) `trg_s5_zurich_whistleblower_retaliation_clock` (expired Beat 293: Zurich District Court Judge Ursula Baumann dismissed Pinecrest's CHF 85,000 Art. 162 bond under overriding public-interest exception); 2) `trg_s5_clean_mirror_foundation_pivot` (expired Beat 300: EU Rapporteur Hendrik Vermeulen denied Bergmann's Geneva mootness motion and Halstead's Clause 6 confidentiality inside Berlaymont Hearing Room 3).",
                "six_active_triggers_entering_chunk_22_series_finale": "1) `trg_s2_bicoastal_firewall_pact` (File 519 blackout lifted cleanly; Hannah wraps Brussels Sept 24-28 and lands Phoenix Sept 29 for Oct 1); 2) `trg_s5_adaptive_ai_wellness_loophole` (FTC Section 5 Deceptive Credit-Brokerage complaint attacks Pinecrest's 158,000 U.S. seats while Pinecrest threatens to fire-sell their logs); 3) `trg_s5_european_enforcement_and_legacy_reckoning` (final 30 days to Ray's Sept 28 Flagstaff closing & Oct 1 key handover); 4) `trg_s5_brussels_dsa_article_34_audit` (final EU compliance vote locked Thu Sept 24 alongside Halstead's EU General Court appeal); 5) `trg_s5_transatlantic_pincher_reckoning` (planted Beat 303: Tue Sept 22 FTC Section 5 hearing + Thu Sept 24 EU final vote as Pinecrest moves to oust Lukas Bergmann and liquidate 158,000 U.S. users' behavioral logs); 6) `trg_s5_final_curtain_mcdowell_and_daylight` (planted Beat 304: 30-day Series Finale countdown from Roman's final $1,100 Sept 1 rent to Oct 1 McDowell Road opening and lasting post-blackout daylight).",
            },
        },
    ]


SEASON_5_ACT_III_HANDOFF_PREAMBLE = """# Season 5 (FINAL SEASON!) Act III Complete - Chunk 22 Handoff (SERIES FINALE: Beats 305-320)

> **Season 5 Act III Complete (`Beats 289-304`, Cumulative `304` Beats, `2027-08-19T16:30:00Z` -> `2027-09-01T16:15:00Z`)**
> *The Velvet Routine - Season 5 Act III: Zurich & Berlaymont Hearing Room Three* (`Chunk 21`, Beats `289-304`) advanced monotonically from August 19 through Tuesday August 24's Zurich District Court Article 162 showdown, Thursday August 26's Berlaymont Hearing Room 3 Clean Mirror climax, Friday August 27's earned post-blackout Brussels departure & FTC Section 5 strike, and Wednesday September 1's final Scottsdale studio rent check to Ray Mendoza! Every exact dollar stayed solvent with zero windfalls (`$1,810` -> `$1,350` closing Beat 304 after `+$900` prepaid Saturday workshop net, `-$118` certified bilingual EU binders, `-$64` + `-$78` ordinary Brussels transit/meals, and `-$1,100` final September 1 rent to Ray Mendoza), **2 major Act II triggers retired cleanly on-screen** (`trg_s5_zurich_whistleblower_retaliation_clock`, `trg_s5_clean_mirror_foundation_pivot`), and **2 tightly braided Series Finale triggers** (`trg_s5_transatlantic_pincher_reckoning`, `trg_s5_final_curtain_mcdowell_and_daylight`) arm **6 Active Triggers** entering **CHUNK 22 - THE SERIES FINALE (Beats `305-320`)**!

## Season 5 Act III Settled Continuity State (Beats 289-304)
1. **Exact Dollar-for-Dollar Checking Ledger (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$1,810` (Beat 288) -> **`$2,710`** (`+$900` earned prepaid Saturday 12-chair workshop net, Beat 290) -> **`$2,592`** (`-$118` certified bilingual French-English EU exhibit binders & notarized Tempe attestations, Beat 291) -> **`$2,528`** (`-$64` ordinary Zaventem airport rail, STIB metro pass, and Schuman meals, Beat 295) -> **`$2,450`** (`-$78` final Schuman tavern dinner, metro fares, and Zaventem return train, Beat 303) -> **`$1,350`** (`-$1,100` twelfth and FINAL first-of-the-month Scottsdale studio rent check paid cleanly on time to Ray Mendoza on Wednesday, September 1, Beat 304). Paid Saturday Sept 4+ workshops replenish checking cleanly ahead of McDowell Road's October 1 `$1,450/mo` opening.
   - **Zurich District Court Chamber 4 (`trg_s5_zurich_whistleblower_retaliation_clock` EXPIRED, Beat 293):** After Pinecrest Swiss counsel Dr. Martin Haldimann and Grant Halstead sprang a surprise declaration claiming Maren Lindner conspired with Roman on July 2, Miriam Cho transmitted her certified Beat 273 transcript quoting Roman's exact opening sentence refusing all internal files, paired with Dennis's public `hl-core-v4.2` Tempe/EU captures and Valeria's certified Swiss Helvetia Civic Endowment Schedule C filing (`$4.5M` Pinecrest endowment + EU-to-US telemetry license). Judge Ursula Baumann dismissed Pinecrest's CHF 85,000 Art. 162 bond under Swiss overriding public-interest doctrine and preserved Maren's June 28 memo for Brussels. **Permanent scars preserved:** Maren's Series B equity stays forfeited forever, she absorbs CHF 6,800 in unrecoverable Swiss administrative fees, and Pinecrest retains a narrow 30-day civil appeal window.
   - **Berlaymont Hearing Room Three Climax (`trg_s5_clean_mirror_foundation_pivot` EXPIRED, Beats 297-300):** After Lukas Bergmann revoked Schedule C on Wednesday morning while Halstead stapled Clause 6 blocking FTC evidence sharing, Maren authenticated six weeks of knowing EU Article 25 violation inside Room 3 and Roman delivered his defining five-season Clean Mirror answer tying Beat 1's Vegas scripts directly to `hl-core-v4.2`'s 62% 1:00-3:30 AM engagement loop. Lukas Bergmann himself conceded nocturnal harm on live EU transcript breaking openly with Halstead. EU Rapporteur Hendrik Vermeulen denied Geneva mootness & Clause 6, levied a **EUR 1.8M interim fine** on Harborline AG, ordered independent algorithmic audits, hard 1:00-3:30 AM cutoffs, and removal of Phoenix Twelve-Chair branding, formally referred all evidence to Washington's FTC, and closed the oral record ahead of a **Thursday, September 24** final compliance vote (with Halstead noticing an EU General Court appeal).
   - **Compliance File 519 Lifted & Earned Brussels Evening (Beats 301-303):** After Hannah's solo cover dispatch (*'The Clean Mirror Breaks in Brussels'*) passed 1.4M reads cleanly under her upfront transparency header, Arthur Glick and Claire Bennett formally lifted File 519's nine-day emergency Atlantic blackout at 4:25 PM CEST Aug 26. Roman and Hannah shared one deeply human, unhurried Brussels evening before locking Hannah's Sept 24 EU wrap, Sept 28 Schuman key return, and Sept 29 Sky Harbor landing ahead of Oct 1 McDowell Road (*'Save me Chair Thirteen'*).
   - **Permanent Scars & Grounded Lives Intact:** Ray Mendoza's `$4,200` Jan scar, strict zero-camera roastery, Sept 28 Flagstaff cabin closing, and spotless Oct 1 retirement buyout; Marcus, Kyle, and Evan priming McDowell Road clean white (`$1,450/mo` flat, debt-free); Luis Herrera's `$1,900/mo` Tempe roaster bay; Carl Hendricks's 11-chair Tempe Public Library Room B circle reserving two Oct 1 pickups; Priya Subramanian's insulated `$148,000` Seattle medical-acoustics job; Maya's permanent `$15,000` Q1 tax scar; Kyle's `$685` partial AZ check; Camila's 24-month Boston decree; Tarek in Austin diesel freight; Jonah on 12-month Illinois probation; Maren's CHF 6,800 fee & forfeited equity.
2. **All 6 Active Conditional Triggers Entering Chunk 22 (SERIES FINALE: Beats 305-320):**
   - `trg_s2_bicoastal_firewall_pact` (`active`: File 519 blackout lifted cleanly; standing transparency covers Sept 24 EU wrap before Hannah lands in Phoenix Sept 29 for Oct 1 McDowell opening and lasting post-blackout life).
   - `trg_s5_adaptive_ai_wellness_loophole` (`active`: FTC Section 5 Deceptive Credit-Brokerage complaint directly attacks Pinecrest's 158,000 U.S. `hl-peak-02` seats while Pinecrest prepares to liquidate their late-night behavioral logs before Sept 22).
   - `trg_s5_european_enforcement_and_legacy_reckoning` (`active`: Final 30 days to Ray Mendoza's Sept 28 Flagstaff closing, Oct 1 key handover, and McDowell Road opening).
   - `trg_s5_brussels_dsa_article_34_audit` (`active`: Final EU compliance confirmation vote locked **Thursday, September 24** alongside Grant Halstead's Luxembourg EU General Court appeal).
   - `trg_s5_transatlantic_pincher_reckoning` (`active`, planted Beat 303: Federal judge denied Halstead's pre-hearing delay, locking **Tuesday, September 22 FTC Section 5 hearing** in Washington 48 hours ahead of **Thursday, September 24 EU final vote** as Pinecrest serves Lukas Bergmann a Delaware board-removal notice and moves to fire-sell 158,000 U.S. users' behavioral logs!).
   - `trg_s5_final_curtain_mcdowell_and_daylight` (`active`, planted Beat 304: The 30-day Series Finale countdown from Roman's final Sept 1 `$1,100` Scottsdale check (`$1,350` checking) to stopping Pinecrest's log liquidation, honoring Ray's Oct 1 retirement handover, opening McDowell Road debt-free with twelve folding chairs, and closing Roman & Hannah's lasting post-blackout daylight life!).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 20 Season 5 Act II checkpoint (beat_count == 288).
    # Auto-rebuild via build_chunk_20.py if beat_count != 288 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 288:
            import build_chunk_20

            build_chunk_20.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_20

        build_chunk_20.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 288, f"Expected Chunk 20 checkpoint beat_count == 288, got {engine.beat_count}"

    beats = build_chunk_21_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 21 (Beats 289-304), got {len(beats)}"

    chunk21_visible_words = 0
    chunk21_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=289):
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
        chunk21_visible_words += rec["visible_words"]
        chunk21_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 304, f"Expected 304 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 304, f"Expected 304 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Verify both Season 5 Act II clocks retired cleanly on-screen in Chunk 21
    for retired_tid in (
        "trg_s5_zurich_whistleblower_retaliation_clock",
        "trg_s5_clean_mirror_foundation_pivot",
    ):
        assert engine.triggers[retired_tid].status == "expired", (
            f"Expected {retired_tid} to be expired, got {engine.triggers[retired_tid].status}"
        )

    # Verify all 6 Season 5 Series Finale triggers active entering Chunk 22
    for active_s5_tid in (
        "trg_s2_bicoastal_firewall_pact",
        "trg_s5_adaptive_ai_wellness_loophole",
        "trg_s5_european_enforcement_and_legacy_reckoning",
        "trg_s5_brussels_dsa_article_34_audit",
        "trg_s5_transatlantic_pincher_reckoning",
        "trg_s5_final_curtain_mcdowell_and_daylight",
    ):
        assert active_s5_tid in engine.triggers, f"Missing expected trigger {active_s5_tid}"
        assert engine.triggers[active_s5_tid].status == "active", (
            f"Expected {active_s5_tid} to be active, got {engine.triggers[active_s5_tid].status}"
        )

    # Append Season 5 Act III chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_21_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 304 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-21 multi-hop QA)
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
    import build_chunk_19
    import build_chunk_20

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
        ("chunk19", build_chunk_19.build_chunk_19_multi_hop_qa),
        ("chunk20", build_chunk_20.build_chunk_20_multi_hop_qa),
        ("chunk21", build_chunk_21_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_22_handoff.md (SERIES FINALE Launchpad: Beats 305-320)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=22,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_22_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_ACT_III_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_21_SEASON_5_ACT_III_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk21_beats_added": 16,
        "chunk21_visible_words": chunk21_visible_words,
        "chunk21_words_with_notes": chunk21_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_chunk_22": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk21_multihop": qa_counts["chunk21"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 21 (SEASON 5 ACT III) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
