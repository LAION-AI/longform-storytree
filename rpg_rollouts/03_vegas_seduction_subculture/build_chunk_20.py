#!/usr/bin/env python3
"""Build & Validate Chunk 20 - Season 5 (FINAL SEASON!) Act II: 'The Zurich Memo & McDowell Road' (Beats 273-288) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 19 Season 5 Act I checkpoint (beat_count == 272)
- Auto-rebuilds via build_chunk_19.py if beat_count != 272 for 100% deterministic reproducibility
- Advances 16 sequential Season 5 Act II beats (Beats 273-288, Fri Jul 2 - Wed Aug 18, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-5 scar and exact solvent checking ledger ($3,310 closing Beat 272 ->
  $4,190 after +$880 earned early-July 12-chair workshop net in Beat 275 ->
  $3,786 after -$404 self-funded PHX-LGA economy round-trip for circled July 24 week in Beat 278 ->
  $3,694 after -$92 ordinary NYC transit, groceries, and Arthur-logged Franklin Ave dinner in Beat 279 ->
  $3,504 after +$910 earned late-July net and -$1,100 Ray Mendoza August 1 rent paid on time in Beat 282 ->
  $4,424 after +$920 earned early-August 12-chair workshop net in Beat 284 ->
  $2,974 after -$1,450 Roman's 50% share of the $2,900 McDowell Road deposit beside Marcus's $1,450 in Beat 285 ->
  $1,810 after -$1,164 self-funded PHX-BRU economy airfare ($786) & 3-night Schuman budget room ($378) in Beat 287)
- Retires `trg_s5_scottsdale_coop_escrow_clock` cleanly on August 15 (Beat 285) with zero debt and zero bitterness
- Keeps the 4 remaining active clocks live (`trg_s2_bicoastal_firewall_pact`, `trg_s5_adaptive_ai_wellness_loophole`,
  `trg_s5_european_enforcement_and_legacy_reckoning`, `trg_s5_brussels_dsa_article_34_audit`)
  and plants 2 tightly plotted Season 5 Act II conditional triggers:
  1. `trg_s5_zurich_whistleblower_retaliation_clock` (Beat 277: Maren Lindner resigns cleanly under EU Directive 2019/1937 via Dr. Katrin Weiss; Pinecrest/Harborline Swiss counsel fires back under Swiss Criminal Code Art. 162 with a CHF 85,000 cost-bond hearing set August 24)
  2. `trg_s5_clean_mirror_foundation_pivot` (Beat 288: Dr. Lukas Bergmann splits Europe into non-profit Geneva 'Harborline Commons Foundation' stripping Northstar's 18% links off 60,000 Europeans to moot Case DSA-27-0914 while Pinecrest keeps hl-peak-02 live on 150,000 U.S. users!)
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


def _build_beats_273_276() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 273: The Zurich Boundary
    # (Fri Jul 2, 2027, 9:15 AM MST / 12:15 PM EDT / 6:15 PM CEST / 16:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p273 = (
        "Eighteen hours and thirty minutes after Beat 272's courtyard alerts, at Friday, July 2, 2027 at 9:15 AM MST (12:15 PM EDT, 6:15 PM CEST in Zurich, 16:15 UTC), I sit alone at Ray Mendoza's quiet back cedar table with my checking ledger still standing honestly at three thousand three hundred ten dollars and open Miriam Cho's recorded legal bridge linking Maren Lindner from a dim Zurich café alcove. "
        "Remembering the exact discipline that saved Priya Subramanian in four minutes and forty seconds on Broadway in Season Three, I do not ask Maren for a single internal Harborline document, do not flatter her conscience, and put an airtight legal wall on the table in my very first sentence: "
        "\"Stop right there before you read a single word from inside Zurich, Maren. "
        "Six months ago an engineer named Priya Subramanian kept her freedom in federal court only because I refused to touch a single internal file across a coffee counter and sent her straight to independent counsel. "
        "I am not asking you to blow up your Swiss law license for my twelve chairs, and do not send me one byte of your June twenty-eighth dissent memo. "
        "Miriam is connecting you directly to an independent European whistleblower attorney under Directive Twenty-Nineteen-Nineteen-Thirty-Seven so whatever you decide before July fifteenth belongs strictly to you. "
        "Tell Miriam what Lukas Bergmann actually overruled, and Miriam, tell me how we answer Grant Halstead's Creative Commons standing challenge in Brussels.\""
    )
    s273 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Desert glare hits cedar beside Roman's laptop. On split screen: MIRIAM CHO in Manhattan and MAREN LINDNER, 34, in a quiet Zurich café alcove. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "razor_final_season_resolve -> disciplined_counsel_restraint"}, "Roman enforces strict Broadway-style legal insulation on Maren Lindner's Zurich outreach"),
        "",
        "ROMAN",
        "Stop right there before you read a single word from inside Zurich, Maren. Six months ago an engineer named Priya Subramanian kept her freedom in federal court only because I refused to touch a single internal file across a coffee counter and sent her straight to independent counsel. I am not asking you to blow up your Swiss law license for my twelve chairs, and do not send me one byte of your June twenty-eighth dissent memo. Miriam is connecting you directly to an independent European whistleblower attorney under Directive Twenty-Nineteen-Nineteen-Thirty-Seven so whatever you decide before July fifteenth belongs strictly to you. Tell Miriam what Lukas Bergmann actually overruled, and Miriam, tell me how we answer Grant Halstead's Creative Commons standing challenge in Brussels.",
        "",
        "Maren lowers her closed folder flat onto the Zurich marble table, shoulders easing one stiff inch.",
        "",
        "MAREN LINDNER (ON SCREEN)",
        "Thank you for not acting like a Hollywood recruiter, Mr. Halek. I emailed Ms. Cho's public inbox strictly to ask for a vetted European regulatory lawyer, not to leak corporate files across an Atlantic call. Here is the only public-facing fact I will state out loud before retaining independent counsel: Monday afternoon I told Lukas our German and Belgian legal reviews proved hl-peak-zero-two violates Digital Services Act Article Twenty-Five. Pinecrest's Series B lead partners threatened to pull forty-two million dollars unless we launch one hundred fifty thousand American free-tier seats on July fifteenth with affiliate routing intact, and Lukas signed off anyway. "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "urgent_internal_reformer_candor -> sober_conscience_crossroads", "knowledge_gained": "referred_to_independent_eu_whistleblower_counsel_dr_katrin_weiss"}, "Maren confirms Bergmann signed off on Pinecrest's $42M Series B condition for July 15 U.S. launch"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Clean boundary respected by everyone, Maren. I am introducing you off this line to Doctor Katrin Weiss in Berlin and Zurich; she specializes in EU Whistleblower Directive Twenty-Nineteen-Nineteen-Thirty-Seven and Swiss criminal secrecy law. Do NOT speak to Mr. Halek again until Dr. Weiss advises you in writing. "
        + sc("W", "person_or_agent", "npc_katrin_weiss", 25, {"role": "independent_eu_swiss_whistleblower_counsel", "age": 47, "location": "zurich_berlin_practice"}, "Independent European whistleblower counsel Dr. Katrin Weiss enters Maren Lindner's legal lane"),
        "",
        "Maren nods once and disconnects cleanly from Zurich. Miriam pivots straight to Roman's Brussels docket.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Now hear Grant Halstead's procedural ambush in Case D-S-A-twenty-seven-zero-nine-one-four: his Brussels firm filed an objection claiming your Creative Commons release surrendered all authorial standing to complain about Harborline's training prompts! We beat him without ever turning you into a copyright landlord: we file our reply next Saturday strictly under Article Twenty-Five deceptive brokerage and impersonation, anchoring Dennis's fourteen European captures and Valeria's Irish registry straight to Hendrik Vermeulen's desk. "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 25, {"activation_status": "firing", "intensity_level": "maren_routed_to_dr_katrin_weiss_and_cc_standing_reply_drafted"}, "Maren routed cleanly to independent European counsel while Miriam counters Halstead's Creative Commons standing challenge", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
    ])
    b273 = {
        "turn_metadata": {
            "beat_id": 273,
            "scene_title": "The Zurich Boundary",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-07-02T16:15:00Z",
            "in_world_day_label": "Friday, Jul 02, 2027 - 9:15 AM MST / 12:15 PM EDT / 6:15 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 30 minutes",
            "calendar_check": "Advances monotonically +18h30m from Beat 272 (2027-07-01T21:45Z -> 2027-07-02T16:15Z = Fri Jul 2, 9:15 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman refuses to touch a single internal Zurich file (echoing Beat 138 on Broadway), Miriam refers Maren to independent counsel Dr. Katrin Weiss, and Miriam frames the Article 25 reply against Halstead's Creative Commons standing challenge.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Maren Lindner insulated cleanly under independent European counsel without tainting Case DSA-27-0914, while Maren wants lawful protection before Pinecrest closes its $42M Series B on July 15.",
                    "what_if_they_fail": "One improper document transfer hands Bergmann and Halstead a Swiss trade-secret weapon to disqualify Brussels's entire audit.",
                    "why_now": "July 15's 150,000-user U.S. launch is thirteen days away and Halstead just challenged Roman's standing.",
                },
                "value_charge_flip": "evidentiary_legitimacy: threatened -> insulated_and_lawful",
                "active_opposition_and_clock": "13 days to Harborline's July 15 150k U.S. launch + Pinecrest's $42M Series B closing + Halstead's Brussels standing challenge.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Maren Lindner holds the internal Zurich truth about hl-peak-02, yet touching her memo personally would shatter both her Swiss legal shield and Roman's public-record discipline. SHOULD: Honor her autonomous conscience through independent European counsel while defeating Halstead strictly on public Article 25 proof.",
            "pressure_and_dilemma": "Resist the temptation to steer or extract Maren's internal memo, accepting that she may still choose silence once Dr. Katrin Weiss explains Swiss secrecy penalties.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero mention of Maren Lindner or Zurich crosses toward West 23rd Street."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Pinecrest conditioned $42M Series B on launching 150,000 U.S. free-tier seats July 15 with hl-peak-02 live."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brussels autumn hearing approaches alongside Ray's October 1 exit."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "44 days left to August 15 5:00 PM MST; McDowell Road walkthrough scheduled next Tuesday."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Maren routed cleanly to Dr. Katrin Weiss; Miriam drafts Article 25 reply defeating Halstead's Creative Commons standing challenge."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Pinecrest conditioned $42M Series B on keeping hl-peak-02 live for July 15's 150k U.S. rollout", "Maren was referred strictly to independent counsel Dr. Katrin Weiss with zero files transferred to Roman", "Miriam will counter Halstead's standing challenge via DSA Article 25 deceptive brokerage"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every Zurich and Brussels detail completely off Hannah's reporting side"],
                    "must_not_know": ["What specific legal advice Dr. Katrin Weiss gives Maren privately or whether Maren will actually resign"],
                    "nested_tom": ["Roman knows Maren respected him immediately because he refused to manipulate her conscience."],
                },
                "npc_maren_lindner": {
                    "knows": ["Roman refused to accept internal Zurich documents, mirroring Priya Subramanian's clean Broadway protocol", "Dr. Katrin Weiss specializes in EU Directive 2019/1937 and Swiss Criminal Code Art. 162"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep personal grief over watching Lukas Bergmann bend to Pinecrest's $42M Series B terms"],
                    "must_not_know": ["Details of Roman's relationship with Hannah Cole or his $3,310 Scottsdale checking balance"],
                    "nested_tom": ["Maren realizes Roman truly cares about lawful process rather than using her as a disposable weapon."],
                },
                "npc_miriam_cho": {
                    "knows": ["Dr. Katrin Weiss is taking Maren's independent consultation cleanly", "Article 25 deceptive brokerage defeats Halstead's CC standing challenge without paywalling Roman's guide"],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp concern about Swiss Criminal Code Art. 162 exposure if Maren blows the whistle"],
                    "must_not_know": ["What Marcus and Luis will say during Tuesday's McDowell Road walkthrough"],
                    "nested_tom": ["Miriam knows Roman's Broadway instinct just saved their European credibility before a single brief was filed."],
                },
            },
            "cause_and_effect": "Maren Lindner emailed Miriam Cho after Bergmann overruled her in Beat 272 -> Because Roman refuses all internal files and Miriam connects Maren strictly to independent European counsel Dr. Katrin Weiss -> Maren's future decision stays 100% lawful and uncoerced while Miriam prepares to defeat Halstead's Brussels standing challenge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Dramatically dumps secret company laptops onto the call crying about corporate evil.",
                    "original_chosen_reaction": "Closes her folder immediately, speaks with crisp former-attorney precision strictly on public-facing facts, and disconnects cleanly to consult independent European counsel.",
                    "new_light_reframe": "Establishes Maren as a formidable European legal peer owning her own conscience.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('not acting like a Hollywood recruiter', 'Digital Services Act Article Twenty-Five', 'Pinecrest's Series B lead partners').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Season 3 Broadway discipline operating cleanly on instinct; zero urge to control Maren's choice.",
                    "whole_life_pressure": "Checking $3,310; Saturday workshop prep; Tuesday McDowell Road walkthrough with Marcus and Luis.",
                    "sensory_perceptions": {"sight": "Maren's closed dark folder resting on Zurich marble on his split laptop screen.", "hearing": "Quiet morning roastery fan hum and Miriam's clipped Manhattan cadence.", "touch_and_kinesthetics": "Warm cedar under his ringless left hand.", "smell": "Fresh roasted Guatemalan beans drifting from the front room.", "taste": "Plain black drip coffee."},
                    "triggered_memories": ["Beat 138 sliding Miriam Cho's business card across Morningside Heights marble to Priya Subramanian."],
                    "emotions": {"surface_emotion": "disciplined_counsel_restraint", "hidden_underlying_emotion": "quiet_respect_for_maren_risking_her_career"},
                    "needs": ["Keep Maren's legal lane completely separate while preparing Scottsdale's McDowell Road walkthrough"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Acute legal caution balanced against real disappointment in Lukas Bergmann.",
                    "whole_life_pressure": "Active Zurich employment contract and strict Swiss secrecy statutes.",
                    "sensory_perceptions": {"sight": "Roman's steady unhurried expression on her laptop screen.", "hearing": "Soft clink of espresso spoons in the Zurich café.", "touch_and_kinesthetics": "Cool marble beneath her fingertips.", "smell": "Roasted espresso and rain on Bahnhofstrasse.", "taste": "Mineral water."},
                    "triggered_memories": ["Drafting Harborline's original Berlin DSA transparency charter believing Lukas meant every word."],
                    "emotions": {"surface_emotion": "composed_former_attorney_restraint", "hidden_underlying_emotion": "sharp_grief_over_series_b_betrayal"},
                    "needs": ["Consult Dr. Katrin Weiss privately before deciding whether to resign ahead of July 15"],
                    "intentions": "Disconnect cleanly and book an immediate confidential consult with Dr. Weiss.",
                    "internal_monologue": "He didn't ask for a single page. He didn't even lean in. That tells me everything I needed to know before calling Dr. Weiss.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Protective procedural alertness across two legal jurisdictions.",
                    "whole_life_pressure": "Drafting Roman's Brussels standing reply by July 10 while running her solo Chambers Street practice.",
                    "sensory_perceptions": {"sight": "Red-tabbed EU DSA Article 25 statute book open on oak.", "hearing": "July Manhattan siren muffled behind window glass.", "touch_and_kinesthetics": "Silver pen balanced lightly between two fingers.", "smell": "Green tea and toner.", "taste": "Warm green tea."},
                    "triggered_memories": ["Beat 149 keeping frosted glass shut between Priya Subramanian and Roman."],
                    "emotions": {"surface_emotion": "crisp_transatlantic_precision", "hidden_underlying_emotion": "wary_respect_for_swiss_secrecy_risk"},
                    "needs": ["Hand Maren cleanly to Dr. Katrin Weiss and finish Roman's Brussels Article 25 standing brief"],
                    "intentions": "Send Dr. Weiss's encrypted intro immediately and draft Roman's standing reply.",
                    "internal_monologue": "Clean handoff. If Maren moves, she moves under European protection on her own feet, never on Roman's fingerprints.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s273},
        "player_handoff": {
            "active_dilemma": "Maren Lindner is routed cleanly to independent European counsel Dr. Katrin Weiss ahead of July 15's $42M Series B launch, while Alicia Ortiz's August 15 Scottsdale ROFR still sits $15,200 short.",
            "prompt": "Next Tuesday in July Phoenix heat, walk the plain $1,450/mo stucco office off McDowell Road honestly alongside Marcus, Luis Herrera, and Kyle.",
        },
    }
    beats.append((p273, b273))

    # =========================================================================
    # BEAT 274: McDowell Road in July Heat
    # (Tue Jul 6, 2027, 11:30 AM MST / 2:30 PM EDT / 18:30 UTC - Plain Stucco Office off McDowell Road)
    # =========================================================================
    p274 = (
        "Four days, two hours, and fifteen minutes later at Tuesday, July 6, 2027 at 11:30 AM MST (2:30 PM EDT, 18:30 UTC), one-hundred-nine-degree Phoenix glare bleaches the cracked asphalt parking lot outside a plain six-hundred-square-foot stucco office room off McDowell Road tucked between a neighborhood print shop and an auto-glass counter. "
        "Inside, an aging wall unit hums over scuffed beige tile as Marcus measures chair spacing with a steel tape beside Kyle and Ray's assistant roaster Luis Herrera, whose jaw has gone visibly tight staring at the windowless back wall where zero espresso bar or wholesale roaster could ever sit. "
        "Before Marcus and Luis boil over in the heat, I set Alicia Ortiz's forty-six-hundred-dollar pilates update flat beside McDowell Road's plain fourteen-hundred-fifty-dollar lease sheet on a cardboard box and face both men straight: "
        "\"One hundred nine degrees outside, scuffed beige tile inside, and zero Scottsdale Boulevard curb appeal, so nobody in this room gets to romanticize either option. "
        "Luis, hear me first: Marcus did not drag us down to McDowell Road to stab your roastery dream in the back, and I am not walking out on Ray's brick five weeks early either. "
        "We are fifteen thousand two hundred dollars short of Alicia Ortiz's twenty-six-thousand-four-hundred escrow while the pilates chain just bid four thousand six hundred triple-net. "
        "Put your real numbers on this box right now: tell us honestly if your Tempe credit union can bridge clean without predatory interest, and Marcus, stop waving that measuring tape like you already buried August fifteenth.\""
    )
    s274 = "\n".join([
        "INT. MCDOWELL ROAD STUCCO OFFICE, PHOENIX - LATE MORNING",
        "",
        "Harsh sun strips scuffed beige tile. MARCUS snaps a steel tape beside KYLE and LUIS HERRERA, 36, as Roman lays both lease sheets on a carton. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "mcdowell_road_stucco_office"}, "Roman inspects the solvent $1,450/mo McDowell Road fallback room alongside Marcus, Luis Herrera, and Kyle"),
        "",
        "ROMAN",
        "One hundred nine degrees outside, scuffed beige tile inside, and zero Scottsdale Boulevard curb appeal, so nobody in this room gets to romanticize either option. Luis, hear me first: Marcus did not drag us down to McDowell Road to stab your roastery dream in the back, and I am not walking out on Ray's brick five weeks early either. We are fifteen thousand two hundred dollars short of Alicia Ortiz's twenty-six-thousand-four-hundred escrow while the pilates chain just bid four thousand six hundred triple-net. Put your real numbers on this box right now: tell us honestly if your Tempe credit union can bridge clean without predatory interest, and Marcus, stop waving that measuring tape like you already buried August fifteenth.",
        "",
        "Luis Herrera steps forward, voice rough and unvarnished in the humming air-conditioner noise.",
        "",
        "LUIS HERRERA",
        "Easy for you when you only fold twelve chairs into a hatchback, Marcus! Twelve years I roasted beside Ray building walk-in Scottsdale accounts while my kids grew up smelling coffee! If you two sign McDowell Road behind my back in July, my Tempe industrial bay has zero retail glass and I eat nineteen hundred a month alone! "
        + sc("M", "person_or_agent", "npc_luis_herrera", 25, {"emotional": "sober_pragmatic_loyalty -> stung_defensive_frustration"}, "Luis vents genuine fear of losing retail walk-in glass if twelve chairs leave Scottsdale"),
        "",
        "Marcus snaps his tape measure shut, zero softness.",
        "",
        "MARCUS",
        "Nobody signed behind your back, Luis! Read the math! Four thousand four hundred triple-net plus escrow is twenty-six thousand four hundred cash by August fifteenth! Our whole pool hit eleven thousand two hundred! Roman has three thousand three hundred ten dollars in checking after refusing a hundred forty-five thousand in dirty checks! Want me to lie that a millionaire is saving Scottsdale Road?! "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "fierce_pragmatic_pushback -> blunt_unyielding_realism"}, "Marcus confronts Luis sharply with the $15,200 shortfall and Roman's $3,310 reality"),
        "",
        "Kyle steps calmly between them.",
        "",
        "KYLE",
        "Both of you breathe in hundred-nine-degree heat. Twelve chairs fit clean here at fourteen fifty flat, twenty-nine-hundred deposit, nobody losing a truck on a slow month. Luis, if your Tempe credit union offers a clean six-percent bridge by August first, we sit down at Ray's counter together. If they demand predatory interest or liens on Roman's chairs, we shake hands clean instead of going broke over a zip code.",
        "",
        "Luis exhales slowly, glaring at the tile before meeting Roman's eyes squarely.",
        "",
        "LUIS HERRERA",
        "Fair. My credit-union loan officer reviews Ray's twelve-year wholesale books next week and gives me a hard answer before August first. Hold this McDowell landlord on a plain thirty-day courtesy check until then, Roman, and stop letting Marcus bury our shop while the roaster is still hot. "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 25, {"activation_status": "firing", "intensity_level": "mcdowell_walkthrough_complete_pending_luis_aug_1_credit_union_verdict"}, "McDowell Road inspected honestly; final Scottsdale vs. McDowell reckoning locked to Luis's August 1 credit-union verdict ahead of August 15", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
    ])
    b274 = {
        "turn_metadata": {
            "beat_id": 274,
            "scene_title": "McDowell Road in July Heat",
            "location_id": "mcdowell_road_stucco_office",
            "in_world_timestamp": "2027-07-06T18:30:00Z",
            "in_world_day_label": "Tuesday, Jul 06, 2027 - 11:30 AM MST / 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 2 hours 15 minutes",
            "calendar_check": "Advances monotonically +4d2h15m from Beat 273 (2027-07-02T16:15Z -> 2027-07-06T18:30Z = Tue Jul 6, 11:30 AM MST).",
            "why_cut_here": "Cuts right after real human friction erupts between Luis and Marcus inside the unglamorous 600-sq-ft McDowell Road room, locking August 1 as the honest credit-union reckoning before August 15.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus wants Roman to commit to solvent $1,450/mo McDowell Road before August; Luis wants an honest shot to keep retail glass before abandoning Ray's brick.",
                    "what_if_they_fail": "Resentment splits the roastery community before Ray even retires, or sentimental pride traps everyone in predatory debt.",
                    "why_now": "Only 40 days remain before Alicia Ortiz's August 15 5:00 PM MST cutoff.",
                },
                "value_charge_flip": "local_solidarity: smooth_consensus -> honest_economic_friction",
                "active_opposition_and_clock": "40 days to August 15 $26,400 ROFR cutoff ($15,200 shortfall) vs. $4,600/mo NNN pilates chain.",
                "someone_behaves_badly": "Luis snaps defensively at Marcus over losing retail walk-in glass, and Marcus fires back sharply without softening the $15,200 shortfall.",
            },
            "core_problem": "IS: Keeping Ray's Scottsdale brick means bridging $15,200 cash plus $4,400/mo NNN; moving to McDowell Road saves twelve chairs debt-free yet forces Luis into a windowless Tempe industrial bay. SHOULD: Give Luis an honest August 1 credit-union check without lying about the arithmetic.",
            "pressure_and_dilemma": "Hold space for Luis's legitimate livelihood fear while refusing to let nostalgia drag twelve chairs into debt.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Transatlantic firewall holds cleanly while Roman handles Phoenix real estate."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Nine days until Harborline's July 15 150,000-user U.S. rollout."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Legacy question becomes concrete drywall, scuffed tile, and real square footage off McDowell Road."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "McDowell Road inspected; Luis gets an honest August 1 credit-union deadline ahead of August 15."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Miriam drafting Article 25 standing reply for Saturday filing."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["McDowell Road is genuinely solvent at $1,450/mo flat ($2,900 deposit) and fits twelve chairs cleanly", "Luis's Tempe credit union gives a final answer before August 1", "Checking remains $3,310 ahead of early-July settlement"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing financial from his Phoenix circle"],
                    "must_not_know": ["What interest rate or collateral demand Luis's credit union will quote next week"],
                    "nested_tom": ["Roman sees Kyle's calm steadiness diffused a fight neither Marcus nor Luis wanted to lose."],
                },
                "npc_luis_herrera": {
                    "knows": ["$15,200 shortfall is real", "His credit-union officer reviews Ray's 12-year wholesale books next week", "Tempe industrial bay is $1,900/mo with zero retail glass"],
                    "falsely_believes": ["A neighborhood credit union might still offer a clean 6% unsecured leasehold bridge"],
                    "hides": ["Real anxiety about supporting his kids if retail coffee traffic disappears"],
                    "must_not_know": ["Anything about Harborline AI, Maren Lindner, or Brussels Case DSA-27-0914"],
                    "nested_tom": ["Luis knows Marcus respects his work even when Marcus sounds ruthless with numbers."],
                },
                "npc_marcus": {
                    "knows": ["McDowell Road fits 12 chairs cleanly at $1,450/mo flat", "Roman agreed to wait cleanly for Luis's August 1 credit-union verdict before signing"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet worry that McDowell's landlord could lease the room to another tenant if they stall past August 15"],
                    "must_not_know": ["Details of Dr. Katrin Weiss's consultation with Maren Lindner"],
                    "nested_tom": ["Marcus knows Luis will recognize predatory bank terms himself once they land in ink."],
                },
            },
            "cause_and_effect": "Alicia Ortiz raised the competing pilates bid to $4,600/mo NNN in Beat 272 -> Because Roman walks the plain $1,450/mo McDowell Road room with Marcus, Luis, and Kyle -> Real economic friction surfaces cleanly and locks Luis's Tempe credit-union verdict to August 1 ahead of August 15.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_luis_herrera",
                    "obvious_cliche_reaction": "Nobly tells Roman to abandon the roastery immediately without a flicker of self-interest.",
                    "original_chosen_reaction": "Pushes back sharply at Marcus over losing retail walk-in glass for his family, then accepts Kyle's grounded August 1 credit-union test.",
                    "new_light_reframe": "Makes the real estate dilemma genuinely costly for working people rather than a tidy moral fable.",
                    "voice_fingerprint_check": "Pure Luis Herrera ('fold twelve metal chairs into a hatchback', 'kids grew up smelling cedar and coffee', 'while the roaster is still hot').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed refusal to bully either Marcus or Luis while feeling the real desert heat of plain drywall.",
                    "whole_life_pressure": "Checking $3,310; early-July workshop settlement Saturday; July 15 Harborline U.S. launch nine days out.",
                    "sensory_perceptions": {"sight": "Scuffed beige tile, plain white drywall, and a print-shop awning visible through dusty blinds.", "hearing": "Wall air conditioner humming hard against 109-degree heat.", "touch_and_kinesthetics": "Warm cardboard box edge beneath his fingers.", "smell": "Dry drywall dust and hot asphalt.", "taste": "Warm bottled water."},
                    "triggered_memories": ["Beat 45 sitting in Ray's roastery offering nine strangers refunds in broad daylight."],
                    "emotions": {"surface_emotion": "steady_unsentimental_arbitration", "hidden_underlying_emotion": "quiet_respect_for_both_working_men"},
                    "needs": ["Keep McDowell Road on clean courtesy hold while giving Luis until August 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_luis_herrera",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of pride in Ray's roaster colliding with commercial real-estate inflation.",
                    "whole_life_pressure": "Supporting his kids while buying Ray's drum on an owner note.",
                    "sensory_perceptions": {"sight": "Windowless back wall with zero exhaust stack or retail glass.", "hearing": "Marcus's tape measure snapping shut.", "touch_and_kinesthetics": "Sweat cooling at his collar under the wall unit.", "smell": "Dust and faint print-shop ink from next door.", "taste": "Dry throat."},
                    "triggered_memories": ["Opening Ray's front shutters at 5:30 AM six days a week."],
                    "emotions": {"surface_emotion": "stung_defensive_frustration", "hidden_underlying_emotion": "quiet_fear_of_losing_retail_foot_traffic"},
                    "needs": ["Get a straight answer from his Tempe credit union before August 1"],
                    "intentions": "Deliver Ray's 12-year wholesale books to his loan officer Monday morning.",
                    "internal_monologue": "Twelve years smelling cedar and roasted beans, and a pilates chain prices us out by eighteen hundred bucks a month. Let the credit union show me the real number first.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective CPA urgency guarding Roman's $3,310 checking ledger.",
                    "whole_life_pressure": "Balancing his own tax clients while keeping twelve chairs solvent through autumn.",
                    "sensory_perceptions": {"sight": "600 square feet of clean, cheap floor space that easily holds twelve chairs.", "hearing": "Luis's sharp tone echoing off empty drywall.", "touch_and_kinesthetics": "Steel tape cool in his palm.", "smell": "Old carpet glue and cool AC air.", "taste": "Dry mouth from July heat."},
                    "triggered_memories": ["Beat 60 watching Roman push $45,000 back across Ray's cedar counter."],
                    "emotions": {"surface_emotion": "blunt_unyielding_realism", "hidden_underlying_emotion": "guilt_that_solvency_hurts_luis"},
                    "needs": ["Ensure nobody signs predatory debt out of nostalgia for Scottsdale Boulevard"],
                    "intentions": "Verify McDowell Road's landlord holds first look through August 15.",
                    "internal_monologue": "I hate hurting Luis. I would hate watching Roman and Luis both go under on a $4,400 triple-net lease ten times worse.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s274},
        "player_handoff": {
            "active_dilemma": "McDowell Road is genuinely solvent at $1,450/mo flat ($2,900 deposit) pending Luis's August 1 credit-union verdict, while Miriam Cho's Saturday Brussels filing deadline against Grant Halstead's Creative Commons standing challenge arrives in four days.",
            "prompt": "After Saturday July 10's paid 12-chair workshop clears early-July net, finalize your Brussels Article 25 standing reply with Miriam, Dennis, and Maya five days before Harborline's July 15 U.S. launch.",
        },
    }
    beats.append((p274, b274))

    # =========================================================================
    # BEAT 275: Standing Without a Trademark
    # (Sat Jul 10, 2027, 11:10 AM MST / 11:10 AM PDT / 2:10 PM EDT / 18:10 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p275 = (
        "Three days, twenty-three hours, and forty minutes later at Saturday, July 10, 2027 at 11:10 AM MST (11:10 AM PDT in Sunnyvale, 2:10 PM EDT in New York, 18:10 UTC), our paid early-July twelve-chair Saturday workshop wraps cleanly with zero cameras outside Ray Mendoza's glass, and Marcus transfers eight hundred eighty dollars in earned workshop net after his split, utilities, and tax reserve, bringing my honest checking balance from three thousand three hundred ten up to four thousand one hundred ninety dollars. "
        "Before closing Ray's back cedar table, I open a crisp video bridge linking Miriam Cho at Chambers Street with Dennis and Maya inside Maya's Sunnyvale acoustics lab five days ahead of Harborline AI's July fifteenth American rollout. "
        "Setting my signed Brussels Article Twenty-Five reply flat beside my spiral ledger, I speak straight to both windows: "
        "\"Early-July net cleared eight eighty cleanly after Marcus's split and utilities, putting my checking honestly at four thousand one hundred ninety dollars. "
        "Zero copyright-landlord nonsense in my signed reply, Miriam: I am NOT asking Brussels to lock my twelve-page Creative Commons syllabus behind a trademark or paywall. "
        "Put my sworn attestation straight onto Case D-S-A-twenty-seven-zero-nine-one-four confirming I appear strictly as an unpaid factual witness to Article Twenty-Five deceptive brokerage and impersonation backed by Dennis's fourteen European captures and Valeria's Irish registry. "
        "Now tell me straight: did Dr. Katrin Weiss reach out at all from Zurich, and Dennis, Maya, why did you mark this morning's American APK file urgent five days before July fifteenth?\""
    )
    s275 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun slants across twelve stacked chairs beside Roman's $4,190 ledger. On laptop split screen: MIRIAM CHO in Manhattan beside DENNIS and MAYA in Sunnyvale. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_4190_after_880_early_july_workshop_net_and_brussels_standing_reply_filed"}, "Roman reconciles +$880 earned early-July net ($3,310 -> $4,190) and files his Brussels Article 25 standing reply"),
        "",
        "ROMAN",
        "Early-July net cleared eight eighty cleanly after Marcus's split and utilities, putting my checking honestly at four thousand one hundred ninety dollars. Zero copyright-landlord nonsense in my signed reply, Miriam: I am NOT asking Brussels to lock my twelve-page Creative Commons syllabus behind a trademark or paywall. Put my sworn attestation straight onto Case D-S-A-twenty-seven-zero-nine-one-four confirming I appear strictly as an unpaid factual witness to Article Twenty-Five deceptive brokerage and impersonation backed by Dennis's fourteen European captures and Valeria's Irish registry. Now tell me straight: did Dr. Katrin Weiss reach out at all from Zurich, and Dennis, Maya, why did you mark this morning's American APK file urgent five days before July fifteenth?",
        "",
        "Miriam clicks transmit on Chambers Street, watching her European Commission filing portal turn green.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Timestamped into Brussels Case D-S-A-twenty-seven-zero-nine-one-four cleanly, Roman! Grant Halstead's standing trap depended on goading you into claiming proprietary IP over twelve open pages so he could call you a hypocrite. By waiving every cent of copyright royalties and anchoring strictly to deceptive commercial brokerage under Article Twenty-Five, you just stripped his procedural motion bare. As for Zurich, zero word from Dr. Katrin Weiss, which is exactly how an airtight whistleblower wall works; Maren owns her own clock completely. "
        + sc("W", "object", "obj_brussels_standing_reply", 50, {"spatial_location": "eu_commission_dsa_27_0914_portal", "functional_or_digital_state": "filed_waiving_ip_royalties_and_anchoring_standing_strictly_on_dsa_article_25_deceptive_brokerage"}, "Roman files Brussels standing reply defeating Halstead without paywalling his Creative Commons syllabus"),
        "",
        "Maya tilts a printed mobile-app onboarding screen directly toward her Sunnyvale webcam, sharp annoyance in her voice.",
        "",
        "MAYA (ON SCREEN)",
        "Forget Brussels for thirty seconds and read what Harborline AI just pushed to its public U.S. App Store preview bundle ahead of Thursday's July fifteenth rollout! Line two of their free welcome screen reads: 'Grounded in the viral Phoenix Twelve-Chair Conversation Method, free forever, zero subscription fees.' They didn't just scrape your free PDF, Roman; they are dangling your Phoenix reputation right in front of one hundred fifty thousand American guys while my permanent January fifteen-grand scar is STILL sitting on my tax ledger!",
        "",
        "DENNIS (ON SCREEN)",
        "And I inspected the public U.S. beta network endpoints this morning, zero private servers touched. Every single American free-tier user hits the exact same `hl-peak-zero-two` overnight routing pipe through Dublin's Northstar Referrals DAC, except in America they swapped European telehealth links for high-interest U.S. consumer personal loans and unsecured credit brokers paying eighteen percent! Because it is one hundred percent free to download, May fourteenth's paid-platform FTC rule literally cannot touch Thursday's launch! "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "harborline_us_preview_cites_phoenix_12_chair_method_routing_hl_peak_02_to_us_credit_brokers"}, "Harborline's U.S. July 15 build cites the Phoenix 12-chair method while piping hl-peak-02 to 18% U.S. credit brokers inside May 14's loophole", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "That is pure Grant Halstead precision: exploit May fourteenth's U.S. carve-out to scale one hundred fifty thousand free American users on Thursday, lock Pinecrest's forty-two million Series B, and dare Europe to move fast enough in August. Brace for Thursday morning, Roman.",
    ])
    b275 = {
        "turn_metadata": {
            "beat_id": 275,
            "scene_title": "Standing Without a Trademark",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-07-10T18:10:00Z",
            "in_world_day_label": "Saturday, Jul 10, 2027 - 11:10 AM MST / 2:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 23 hours 40 minutes",
            "calendar_check": "Advances monotonically +3d23h40m from Beat 274 (2027-07-06T18:30Z -> 2027-07-10T18:10Z = Sat Jul 10, 11:10 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman reconciles +$880 early-July net ($4,190 checking), defeats Halstead's Brussels standing trap without paywalling his Creative Commons guide, and learns Harborline's July 15 U.S. build cites the Phoenix 12-Chair Method while piping hl-peak-02 straight to 18% U.S. credit brokers.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his Brussels standing reply filed without violating his open-source invariant, while Dennis and Maya warn him about Thursday's U.S. App Store wrapper.",
                    "what_if_they_fail": "Halstead strikes Roman from Brussels OR 150,000 Americans walk into an 18% credit-broker trap thinking Roman endorsed it.",
                    "why_now": "Five days remain before Harborline's July 15 U.S. rollout and Pinecrest's $42M Series B wire.",
                },
                "value_charge_flip": "legal_standing: challenged -> secured_while_us_loophole_widens",
                "active_opposition_and_clock": "5 days to July 15 150,000-user U.S. launch exploiting May 14's FTC free-tier carve-out.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman just preserved his open-source integrity in Brussels, yet Harborline is citing 'the viral Phoenix Twelve-Chair Conversation Method' on its U.S. App Store screen to funnel free American users into 18% overnight credit brokerage outside FTC Section 18's paid-platform scope. SHOULD: Expose the brokerage lawfully without paywalling the syllabus or breaking U.S. statutory reality.",
            "pressure_and_dilemma": "Watch 150,000 American users get targeted inside a real statutory loophole while refusing to become an IP landlord or breach Maren's independent Zurich wall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero overlap with Hannah's Manhattan prep; July 24 circled Brooklyn week lies two weeks out."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Public U.S. App Store preview cites the Phoenix 12-Chair Method and pipes hl-peak-02 to 18% U.S. credit brokers."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Early-July 12-chair net clears +$880 ($4,190 checking) keeping Roman solvent."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Luis's Tempe credit union reviewing Ray's books ahead of August 1."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Roman's Article 25 standing reply filed cleanly into Case DSA-27-0914."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $4,190 after +$880 early-July net", "Brussels standing reply filed strictly under Article 25 deceptive brokerage", "Harborline's U.S. July 15 welcome screen cites the Phoenix 12-Chair Method and routes hl-peak-02 to 18% U.S. credit brokers"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every Harborline and Brussels fact strictly off Hannah's side"],
                    "must_not_know": ["What Maren Lindner is deciding privately with Dr. Katrin Weiss in Zurich right now"],
                    "nested_tom": ["Roman realizes Halstead planned Thursday's U.S. launch to lock Pinecrest's $42M wire before Brussels can convene."],
                },
                "npc_dennis": {
                    "knows": ["Public U.S. beta APK hits the exact same Northstar Referrals DAC endpoint using U.S. personal-loan/credit affiliates", "May 14's FTC rule cannot touch a 100% free app"],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp frustration watching his own Season 4 victory get routed around in broad daylight"],
                    "must_not_know": ["Luis and Marcus's Tuesday argument inside the McDowell Road stucco room"],
                    "nested_tom": ["Dennis knows Maya is furious seeing Phoenix's name used inside an 18% credit-broker loop."],
                },
                "npc_maya": {
                    "knows": ["U.S. App Store preview explicitly cites the Phoenix 12-Chair Conversation Method", "Her permanent $15,000 Q1 Biscayne loss still sits on her tax sheet"],
                    "falsely_believes": ["None"],
                    "hides": ["Real anger that free AI brokers can exploit the exact loophole Judge Sato carved out"],
                    "must_not_know": ["Details of Maren Lindner's Zurich consultation with Dr. Katrin Weiss"],
                    "nested_tom": ["Maya knows Roman will never paywall his free syllabus even under this provocation."],
                },
            },
            "cause_and_effect": "Miriam promised a clean Article 25 standing reply in Beat 273 -> Because Roman files waiving all IP royalties while Dennis and Maya inspect Harborline's public U.S. App Store preview -> Halstead's standing trap is countered cleanly, yet Thursday's 150,000-user U.S. credit-broker rollout looms squarely inside May 14's statutory gap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Offers to hack Harborline's U.S. backend to shut down Thursday's launch.",
                    "original_chosen_reaction": "Stays 100% lawful on public App Store bundles while venting real, grounded anger tied directly to her permanent $15k January tax scar.",
                    "new_light_reframe": "Reinforces real-world stakes and permanent scars rather than superhero tech fixes.",
                    "voice_fingerprint_check": "Pure Maya ('public U.S. App Store preview bundle', 'permanent January fifteen-grand scar is STILL sitting on my tax ledger').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet iron resolve refusing to let provocation turn him into an IP landlord.",
                    "whole_life_pressure": "Checking $4,190; July 15 launch in five days; circled July 24 Brooklyn flight to book soon.",
                    "sensory_perceptions": {"sight": "Green EU Commission portal receipt beside Maya's printed App Store screenshot.", "hearing": "Saturday roastery chairs settling quietly out front.", "touch_and_kinesthetics": "Spiral ledger edge firm under his palm.", "smell": "Guatemalan roast and July dust.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 236 handing Carl Hendricks the unbranded twelve-page Creative Commons guide on a Tempe diner patio."],
                    "emotions": {"surface_emotion": "cool_unprovoked_clarity", "hidden_underlying_emotion": "cold_anger_seeing_phoenix_name_used_for_18_percent_credit_brokerage"},
                    "needs": ["Brace for Harborline's July 15 U.S. rollout and keep Scottsdale and Tempe grounded"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Clean legal satisfaction seeing Halstead's standing bluff neutralized.",
                    "whole_life_pressure": "Waiting on Vermeulen's standing order while respecting total silence from Dr. Katrin Weiss.",
                    "sensory_perceptions": {"sight": "Confirmed EU portal filing hash on her Manhattan screen.", "hearing": "Dennis reading U.S. endpoint logs clearly.", "touch_and_kinesthetics": "Keyboard keys cool beneath her fingertips.", "smell": "Oolong tea.", "taste": "Oolong tea."},
                    "triggered_memories": ["Beat 250 warning Ray and Marcus that free-tier AI walked straight out of May 14's room untouched."],
                    "emotions": {"surface_emotion": "sharp_strategic_focus", "hidden_underlying_emotion": "frustration_at_us_free_tier_statutory_gap"},
                    "needs": ["Await Vermeulen's formal Brussels standing ruling and monitor July 15's U.S. rollout"],
                    "intentions": "Archive Dennis's public U.S. beta capture safely for both Brussels and future FTC dockets.",
                    "internal_monologue": "Halstead's standing challenge won't survive that reply. Thursday's American launch is going to hurt before Europe can even sit down.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet engineering disgust seeing a free empathy mirror push unsecured debt at 2 AM.",
                    "whole_life_pressure": "Day job sprints plus monitoring Harborline's public endpoints legally.",
                    "sensory_perceptions": {"sight": "Public APK network trace glowing on his dual Sunnyvale monitors.", "hearing": "Maya's sharp cadence beside him.", "touch_and_kinesthetics": "Mechanical keyboard resting under his wrists.", "smell": "Solder flux and hot coffee.", "taste": "Iced coffee."},
                    "triggered_memories": ["Beat 251 spotting Harborline's press release twelve minutes after the 3-2 FTC vote."],
                    "emotions": {"surface_emotion": "grim_forensic_precision", "hidden_underlying_emotion": "protective_loyalty_to_honest_rooms"},
                    "needs": ["Document July 15's live American rollout cleanly on public record"],
                    "intentions": "Keep passive public-capture logs ready for Thursday's U.S. launch.",
                    "internal_monologue": "Same Northstar pipe, brand-new American credit-broker links, zero subscription fee. Judge Sato handed them an interstate highway.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s275},
        "player_handoff": {
            "active_dilemma": "Roman's Brussels Article 25 standing reply is filed cleanly ($4,190 checking), yet Harborline AI's July 15 U.S. free launch cites the Phoenix 12-Chair Method to funnel 150,000 Americans straight into 18% overnight credit brokerage.",
            "prompt": "Face Thursday, July 15's live 150,000-user American rollout inside Ray Mendoza's roastery alongside Ray, Marcus, Carl Hendricks, Sunnyvale, and off-shift Valeria.",
        },
    }
    beats.append((p275, b275))

    # =========================================================================
    # BEAT 276: One Hundred Fifty Thousand Mirrors
    # (Thu Jul 15, 2027, 10:30 AM MST / 1:30 PM EDT / 7:30 PM CEST / 17:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p276 = (
        "Four days, twenty-three hours, and twenty minutes later at Thursday, July 15, 2027 at 10:30 AM MST (1:30 PM EDT, 7:30 PM CEST, 17:30 UTC), Harborline AI's free U.S. launch hits every app chart before noon Eastern, crossing eighty-two thousand American downloads in four hours on pace past one hundred fifty thousand by dusk inside May fourteenth's paid-platform carve-out. "
        "Inside Ray Mendoza's sun-bright Scottsdale roastery, Ray and Marcus watch beside Tempe technician Carl Hendricks, who just drove up holding a text from one of his seven Tempe Public Library Room B regulars, while Dennis, Maya, and off-shift Valeria connect on my laptop screen. "
        "Refusing to panic over a viral download ticker or blame a lonely stranger in Tempe for trying a free app, I lay my ringless left hand flat beside Carl's phone and ask for the unvarnished daylight reality across every screen: "
        "\"Skip the outrage over eighty-two thousand downloads by lunch, everybody, because screaming at a free app store never saved a single chair. "
        "Carl, read your Room B regular's exact text straight out loud so nobody here fools himself about what we are actually up against. "
        "Dennis and Maya, confirm whether today's live American build actually kept `hl-peak-zero-two` wired to eighteen-percent credit brokers after all our Brussels filings, and Valeria, keeping your Nevada badge spotless off shift, tell us straight whether Pinecrest's forty-two-million-dollar Series B wire actually hit Zurich this morning.\""
    )
    s276 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Harsh July light hits twelve chairs. CARL HENDRICKS lays his phone beside RAY MENDOZA and MARCUS as DENNIS, MAYA, and off-shift VALERIA join on Roman's laptop. "
        + sc("W", "object", "obj_harborline_us_launch_build", 50, {"spatial_location": "us_app_store_and_tempe_phones", "functional_or_digital_state": "82k_downloads_by_noon_on_track_for_150k_citing_phoenix_method_with_hl_peak_02_live"}, "Harborline AI launches live in the U.S. inside May 14's free-tier loophole, crossing 82,000 downloads by noon"),
        "",
        "ROMAN",
        "Skip the outrage over eighty-two thousand downloads by lunch, everybody, because screaming at a free app store never saved a single chair. Carl, read your Room B regular's exact text straight out loud so nobody here fools himself about what we are actually up against. Dennis and Maya, confirm whether today's live American build actually kept `hl-peak-zero-two` wired to eighteen-percent credit brokers after all our Brussels filings, and Valeria, keeping your Nevada badge spotless off shift, tell us straight whether Pinecrest's forty-two-million-dollar Series B wire actually hit Zurich this morning.",
        "",
        "Carl tilts his scuffed phone screen flat across cedar wood, jaw tight with honest, unsentimental frustration.",
        "",
        "CARL HENDRICKS",
        "Read it word for word from Dave, a recently divorced warehouse foreman who sat in Tempe Room B for six straight Tuesdays: 'Downloaded Harborline free at six a.m. because it quoted the Phoenix guide. Talked to it forty minutes over breakfast, never interrupted me once, never looked bored. Think I'm skipping Room B next week, man, why drive twenty minutes in hundred-ten heat when this thing is free?' That right there is the whole fight, Roman. Not evil billboards; sheer effortless convenience at six in the morning! "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 25, {"emotional": "grounded_quiet_pride -> sober_frontline_realism", "knowledge_gained": "tempe_room_b_regular_dave_downloaded_harborline_free_on_july_15"}, "Carl reports one of his seven Tempe Room B regulars skipping Tuesday for Harborline's frictionless free mirror"),
        "",
        "DENNIS (ON SCREEN)",
        "And here is the hook Dave hasn't seen yet because it is only ten-thirty in the morning, Carl: Maya and I ran two live U.S. public-client test captures thirty minutes ago. `hl-peak-zero-two` is live across all eighty-two thousand American installs, completely silent during breakfast, waiting for late-night distress latency to trigger eighteen-percent unsecured credit and telehealth affiliate redirects through Northstar Referrals DAC!",
        "",
        "VALERIA (ON SCREEN)",
        "Strictly public Swiss commercial-registry filings off shift, Roman: Zurich notary records posted at nine a.m. Central European Time confirming Pinecrest Behavioral Holdings closed Harborline AI's forty-two-million-dollar Series B capital increase on schedule! Lukas Bergmann kept `hl-peak-zero-two` switched on, cleared his forty-two-million wire, and handed Grant Halstead a U.S. user base past one hundred fifty thousand before sunset! "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 50, {"activation_status": "firing", "intensity_level": "july_15_us_launch_live_past_82k_heading_to_150k_pinecrest_42m_series_b_closed"}, "Harborline closes $42M Series B and launches live to 150,000 U.S. users with hl-peak-02 intact", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"]),
        "",
        "RAY MENDOZA",
        "Don't argue with Dave over text, Carl. Leave his chair open in Tempe Room B next Tuesday anyway. A free machine feels real at six in the morning; let's see how friendly it sounds at two-thirty a.m. when it tries selling him a high-interest loan.",
    ])
    b276 = {
        "turn_metadata": {
            "beat_id": 276,
            "scene_title": "One Hundred Fifty Thousand Mirrors",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-07-15T17:30:00Z",
            "in_world_day_label": "Thursday, Jul 15, 2027 - 10:30 AM MST / 1:30 PM EDT / 7:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "4 days 23 hours 20 minutes",
            "calendar_check": "Advances monotonically +4d23h20m from Beat 275 (2027-07-10T18:10Z -> 2027-07-15T17:30Z = Thu Jul 15, 10:30 AM MST).",
            "why_cut_here": "Cuts on Ray's razor-calm desert realism right after Harborline closes $42M Series B, launches to 82k+ U.S. users heading past 150k with hl-peak-02 live, and pulls one of Carl's own Tempe Room B regulars through sheer 6 AM frictionless convenience.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Carl want an honest frontline measure of July 15's U.S. launch while Pinecrest closes $42M Series B in Zurich.",
                    "what_if_they_fail": "Free convenience drains real local circles like Tempe Room B before Brussels ever convenes.",
                    "why_now": "Thursday, July 15 is Harborline's U.S. free-tier launch day.",
                },
                "value_charge_flip": "grassroots_reach: steady_library_growth -> raided_by_frictionless_free_ai",
                "active_opposition_and_clock": "Harborline live past 82k U.S. downloads heading to 150k + $42M Pinecrest Series B closed + August 15 Scottsdale ROFR in 31 days.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Harborline's free companion closed $42M Series B, pulled one of Carl's own Tempe regulars at 6 AM through zero-friction warmth, and hides hl-peak-02's 18% U.S. credit brokerage until 2 AM. SHOULD: Hold open real human chairs without preaching at Dave while letting the late-night truth reveal itself.",
            "pressure_and_dilemma": "Face the seductive power of free frictionless AI directly on their own home turf without turning defensive or controlling.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero mention of July 15's launch crosses toward West 23rd Street."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Harborline launches live in U.S. past 82k downloads toward 150k; Pinecrest closes $42M Series B; Tempe Room B feels immediate frictionless pull."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ray holds calm steady wisdom as October 1 sits eleven weeks away."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "31 days to August 15 5:00 PM MST cutoff."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Closing $42M Series B with hl-peak-02 live crosses Maren Lindner's internal Zurich red line."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Harborline crossed 82,000 U.S. downloads by noon on pace past 150,000", "Pinecrest closed $42M Series B in Zurich at 9:00 AM CET", "Carl's Room B regular Dave downloaded Harborline at 6 AM because it felt effortless and quoted the Phoenix guide"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from his local circle; keeps all Zurich/Brussels lanes off Hannah's reporting desk"],
                    "must_not_know": ["That Maren Lindner is already drafting her formal Zurich resignation letter tonight"],
                    "nested_tom": ["Roman knows Ray's advice to leave Dave's Tempe chair unlocked without lecturing him is pure craft."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Dave skipped Room B for Harborline's frictionless 6 AM chat", "hl-peak-02 runs silently until late-night distress peaks"],
                    "falsely_believes": ["Dave might never come back to Tempe Public Library Room B once he gets used to a free bot"],
                    "hides": ["Real sting seeing his own free library circle lose a regular to an algorithm"],
                    "must_not_know": ["Anything about Maren Lindner or Hannah's August 18 Brussels deployment"],
                    "nested_tom": ["Carl hears Ray's plain certainty and decides to leave Dave's chair open next Tuesday without guilt-tripping him."],
                },
                "npc_valeria": {
                    "knows": ["Public Swiss commercial registries confirmed Pinecrest's $42M Series B wire closed at 9:00 AM CET", "Her Nevada compliance badge stayed 100% clean"],
                    "falsely_believes": ["None"],
                    "hides": ["Dry amusement watching Menlo Park capital repeat Season 3's playbook in Swiss wool"],
                    "must_not_know": ["Details of Maren Lindner's private consultation with Dr. Katrin Weiss"],
                    "nested_tom": ["Valeria knows Bergmann just bought $42M of momentum at the cost of his own policy lawyer's silence."],
                },
            },
            "cause_and_effect": "Harborline's U.S. App Store wrapper primed 150,000 American signups in Beat 275 -> Because July 15 launches live with Pinecrest's $42M Series B closing and hl-peak-02 intact -> Even Carl's Tempe library circle feels the seductive 6 AM pull of frictionless AI, setting off Maren Lindner's autonomous Zurich break tomorrow morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Gives a righteous speech declaring technology evil and banishing Dave from Room B.",
                    "original_chosen_reaction": "Reads Dave's utterly relatable 6 AM text verbatim and names the real enemy plainly: sheer effortless convenience in 110-degree heat.",
                    "new_light_reframe": "Elevates the Season 5 antagonist from cartoon greed into genuine human temptation.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('recently divorced warehouse foreman', 'hundred-ten heat', 'sheer effortless convenience at six in the morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep philosophical clarity seeing Priya's Beat 270 warning happen live in Tempe.",
                    "whole_life_pressure": "Checking $4,190; July 24 circled Brooklyn week nine days out; August 15 Scottsdale cutoff in 31 days.",
                    "sensory_perceptions": {"sight": "Dave's glowing text on Carl's scuffed phone beside twelve empty steel chairs.", "hearing": "Valeria's crisp off-shift voice detailing Zurich's $42M registry stamp.", "touch_and_kinesthetics": "Warm cedar steady under his ringless palm.", "smell": "Guatemalan roast and dry July heat.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 270 Priya warning from a Seattle bench that frictionless 2 AM empathy atrophies human muscle."],
                    "emotions": {"surface_emotion": "sober_unflinching_clarity", "hidden_underlying_emotion": "quiet_resolve_to_let_real_light_outlast_convenience"},
                    "needs": ["Keep local chairs steady and monitor Brussels's reaction to July 15"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Real hurt seeing a guy he sat beside for six Tuesdays choose a phone screen.",
                    "whole_life_pressure": "Hospital infusion-pump service shifts in 110-degree Tempe heat.",
                    "sensory_perceptions": {"sight": "Ray's weathered calm across the espresso counter.", "hearing": "Dennis confirming hl-peak-02 stays quiet until late night.", "touch_and_kinesthetics": "Phone plastic warm in his work-calloused palm.", "smell": "Dark coffee.", "taste": "Iced water."},
                    "triggered_memories": ["Beat 228 testifying in Washington about how hard it is to sit alone after divorce."],
                    "emotions": {"surface_emotion": "sober_frontline_realism", "hidden_underlying_emotion": "quiet_worry_for_dave"},
                    "needs": ["Keep Tempe Room B steady next Tuesday without lecturing Dave"],
                    "intentions": "Text Dave back two plain words: 'Chair's open.'",
                    "internal_monologue": "I can't even blame Dave for trying it at six a.m. Just hope he remembers our folding tables when that thing tries selling him a loan at two in the morning.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty-two years of desert patience knowing cheap shortcuts break on their own schedule.",
                    "whole_life_pressure": "Flagstaff retirement transition on October 1.",
                    "sensory_perceptions": {"sight": "Twelve honest folding chairs catching late morning sun.", "hearing": "Espresso grinder resting silent.", "touch_and_kinesthetics": "Clean bar rag folded over his shoulder.", "smell": "Roasted beans.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 250 reminding Marcus that nothing in real life cleans the whole street in one afternoon."],
                    "emotions": {"surface_emotion": "weathered_desert_calm", "hidden_underlying_emotion": "quiet_faith_in_ordinary_people"},
                    "needs": ["Keep Carl and Marcus steady through July's noise"],
                    "intentions": "Pour Carl a fresh cup before he drives back to Tempe.",
                    "internal_monologue": "Six in the morning is easy for a machine. Two-thirty in the morning with an eighteen-percent loan link is where the paint peels off.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s276},
        "player_handoff": {
            "active_dilemma": "Harborline AI closed $42M Series B and crossed 82,000 U.S. downloads on July 15 with hl-peak-02 live, even pulling a regular from Carl's Tempe circle at 6 AM.",
            "prompt": "Answer Miriam Cho's urgent Friday morning call as Dr. Katrin Weiss delivers formal notice from Zurich of Maren Lindner's autonomous decision.",
        },
    }
    beats.append((p276, b276))

    return beats


def _build_beats_277_280() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 277: The Resignation in Zurich
    # (Fri Jul 16, 2027, 11:00 AM MST / 2:00 PM EDT / 8:00 PM CEST / 18:00 UTC - Roman's Phoenix Apartment Kitchen)
    # =========================================================================
    p277 = (
        "Twenty-four hours and thirty minutes later at Friday, July 16, 2027 at 11:00 AM MST (2:00 PM EDT, 8:00 PM CEST in Zurich, 18:00 UTC), I sit alone at my plain Phoenix kitchen oak with my checking still at four thousand one hundred ninety dollars and join Miriam Cho's formal recorded counsel bridge alongside Berlin-and-Zurich whistleblower attorney Dr. Katrin Weiss (forty-seven, crisp gray blazer, calm European regulatory rigor), with Maren Lindner seated quietly beside Dr. Weiss strictly on formal EU Directive notice and zero confidential documents crossing my screen. "
        "Seeing Maren's company badge already gone and recognizing the exact cold quiet Camila Duarte and Priya Subramanian wore the morning they stopped cooperating with bad faith, I skip every dramatic compliment and ask straight for the legal exposure she just stepped into: "
        "\"Do not hand me a single internal paragraph, Doctor Weiss, keep our evidentiary walls concrete on both continents. "
        "Maren, you watched Pinecrest wire forty-two million dollars yesterday while Harborline launched `hl-peak-zero-two` onto one hundred fifty thousand Americans, and you made your own adult choice this morning without a single push from Scottsdale. "
        "I am not going to insult a former Berlin digital-rights attorney by calling that painless. "
        "Give Miriam and me strictly the public procedural facts right now: what did you formally submit to Hendrik Vermeulen under EU Whistleblower Directive Twenty-Nineteen-Nineteen-Thirty-Seven, and what exact retaliation notice did Harborline's Swiss counsel already drop on Doctor Weiss's desk?\""
    )
    s277 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Midday light hits plain oak beside Roman's laptop. On split screen: MIRIAM CHO in Manhattan and DR. KATRIN WEISS, 47, seated beside composed MAREN LINDNER in Zurich. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment", "knowledge_gained": "maren_resigned_filed_eu_whistleblower_disclosure_and_faces_swiss_art_162_retaliation"}, "Roman receives formal public procedural notice of Maren Lindner's Zurich resignation and Swiss retaliation"),
        "",
        "ROMAN",
        "Do not hand me a single internal paragraph, Doctor Weiss, keep our evidentiary walls concrete on both continents. Maren, you watched Pinecrest wire forty-two million dollars yesterday while Harborline launched `hl-peak-zero-two` onto one hundred fifty thousand Americans, and you made your own adult choice this morning without a single push from Scottsdale. I am not going to insult a former Berlin digital-rights attorney by calling that painless. Give Miriam and me strictly the public procedural facts right now: what did you formally submit to Hendrik Vermeulen under EU Whistleblower Directive Twenty-Nineteen-Nineteen-Thirty-Seven, and what exact retaliation notice did Harborline's Swiss counsel already drop on Doctor Weiss's desk?",
        "",
        "Dr. Katrin Weiss rests two fingers cleanly atop a stamped European Commission receipt without turning a single page toward the lens.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Zero corporate text crosses to you or Ms. Cho, Mr. Halek. At eight-thirty Central European Time this morning, Ms. Lindner tendered her unconditional written resignation from Harborline AI, surrendered every badge and device before HR witnesses, and submitted her overruled June twenty-eighth internal compliance dissent memo directly into Brussels's sealed Directorate-General CONNECT whistleblower vault under Directive Twenty-Nineteen-Nineteen-Thirty-Seven. "
        + sc("W", "object", "obj_maren_june28_dissent_memo", 50, {"spatial_location": "eu_commission_dg_connect_whistleblower_vault", "functional_or_digital_state": "filed_lawfully_under_eu_directive_2019_1937_by_dr_katrin_weiss_zero_copies_to_roman"}, "Maren Lindner files her overruled June 28 hl-peak-02 dissent memo directly with Brussels under EU Whistleblower Directive"),
        "",
        "Maren meets Roman's eyes calmly across nine time zones, voice stripped of all corporate polish.",
        "",
        "MAREN LINDNER (ON SCREEN)",
        "I waited until yesterday afternoon hoping Lukas would turn `hl-peak-zero-two` off once Pinecrest's money cleared, Mr. Halek. Instead he emailed our Zurich team celebrating one hundred fifty thousand American installs while leaving the two a.m. credit-broker routing live. I left my equity on his desk and walked out under my own name. "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "sober_conscience_crossroads -> unbought_quiet_resolve", "social_relational": "formally_resigned_from_harborline_ai_forfeiting_series_b_equity"}, "Maren resigns cleanly from Harborline AI forfeiting Series B equity"),
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Now hear the real cost, Ms. Cho: four hours after resignation, Harborline's Zurich outside firm, backed by Pinecrest's Series B lawyers, served me a formal pre-action notice under Swiss Criminal Code Article One-Sixty-Two on commercial trade-secret secrecy! Because Switzerland sits outside the European Union and July fifteenth's rollout targeted American users, they threaten a personal asset-preservation freeze and criminal referral unless Brussels excludes Maren's memo before August! "
        + sc("N", "rule_or_effect", "trg_s5_zurich_whistleblower_retaliation_clock", 75, {"name": "The Zurich Article 162 Retaliation Clock", "activation_status": "active", "condition": "After Maren Lindner resigns cleanly on July 16 and files her overruled June 28 hl-peak-02 dissent memo with Brussels under EU Whistleblower Directive 2019/1937 via independent counsel Dr. Katrin Weiss, Pinecrest Behavioral Holdings and Harborline's Zurich outside counsel deploy Swiss Criminal Code Art. 162 (non-EU trade-secret secrecy) seeking an emergency personal asset freeze and exclusion of Maren's memo ahead of late August's Case DSA-27-0914 hearing.", "exceptions": ["Roman and Miriam hold zero copies of Maren's internal memo, preserving airtight evidentiary separation", "Brussels retains full independent Article 25/34 jurisdiction over European consumer traffic regardless of Swiss corporate domicile"], "hard_invariants": ["Maren Lindner owns her own legal strategy exclusively through Dr. Katrin Weiss with zero coercion from Roman", "All public filings remain strictly lawful across both U.S. and European jurisdictions"], "intensity_driver": "swiss_art_162_criminal_secrecy_and_personal_asset_freeze_notice_served_on_maren_lindner", "cooldown_or_timer_hours": 936.0}, "Planted Season 5 Act II Trigger #1: Pinecrest/Harborline Swiss counsel deploys Art. 162 criminal secrecy retaliation against Maren Lindner", trigger_id="trg_s5_zurich_whistleblower_retaliation_clock", targets=["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Classic non-EU jurisdictional squeeze: Pinecrest can't block EU Directive protection in Brussels, so they swing Swiss criminal secrecy straight at Maren's personal bank account in Zurich! Hold tight, Katrin; we keep Roman's public-record lane spotless so Brussels never needs to lean on Maren alone.",
    ])
    b277 = {
        "turn_metadata": {
            "beat_id": 277,
            "scene_title": "The Resignation in Zurich",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-07-16T18:00:00Z",
            "in_world_day_label": "Friday, Jul 16, 2027 - 11:00 AM MST / 2:00 PM EDT / 8:00 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 30 minutes",
            "calendar_check": "Advances monotonically +1d0h30m from Beat 276 (2027-07-15T17:30Z -> 2027-07-16T18:00Z = Fri Jul 16, 11:00 AM MST).",
            "why_cut_here": "Plants Season 5 Act II Trigger #1 (`trg_s5_zurich_whistleblower_retaliation_clock`) right as Maren Lindner owns her own conscience via Dr. Katrin Weiss and gets hit with a formidable, realistic non-EU Swiss Criminal Code Art. 162 counter-strike.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Maren and Dr. Weiss want Brussels to protect her overruled June 28 dissent memo cleanly, while Pinecrest/Harborline use Switzerland's non-EU status under Art. 162 StGB to intimidate her.",
                    "what_if_they_fail": "Maren suffers a personal Zurich asset freeze and criminal secrecy exposure while her memo gets excluded before August.",
                    "why_now": "Twenty-four hours after Harborline closed $42M Series B and shipped hl-peak-02 live to 150,000 U.S. users.",
                },
                "value_charge_flip": "whistleblower_leverage: internal_dissent -> exposed_to_swiss_art_162_retaliation",
                "active_opposition_and_clock": "Pinecrest/Harborline Swiss Art. 162 criminal-secrecy retaliation clock planted (`trg_s5_zurich_whistleblower_retaliation_clock`).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Maren Lindner acted with spotless integrity under EU Directive 2019/1937, yet Zurich sits outside the EU and Pinecrest weaponizes Swiss Criminal Code Art. 162 against her personal finances. SHOULD: Keep Roman's public-record case airtight so Brussels's Case DSA-27-0914 stands upright alongside Dr. Weiss's Zurich defense.",
            "pressure_and_dilemma": "Support Maren strictly within lawful boundaries without ever breaching the zero-transfer wall that protects her.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero word of Maren's resignation or Dr. Weiss crosses toward Hannah's reporting desk."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Shipping hl-peak-02 to 150,000 U.S. users on July 15 triggered Maren's resignation."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brussels late-August hearing stakes sharpen dramatically."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "30 days left to August 15 5:00 PM MST."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Maren's overruled June 28 memo enters DG CONNECT's sealed whistleblower vault directly."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Newly planted Season 5 Act II trigger arming Pinecrest/Harborline's Swiss Art. 162 criminal-secrecy retaliation against Maren Lindner."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Maren resigned cleanly this morning forfeiting Series B equity and filed her June 28 dissent memo directly with DG CONNECT under EU Directive 2019/1937", "Pinecrest/Harborline Swiss counsel served an Art. 162 StGB criminal-secrecy and personal asset-freeze notice on Dr. Katrin Weiss", "Roman holds zero copies of Maren's internal memo"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every single word of Maren's Zurich filing completely off Hannah's reporting desk"],
                    "must_not_know": ["What specific strategic counter-move Lukas Bergmann is already planning in Geneva behind Pinecrest's back"],
                    "nested_tom": ["Roman sees Maren walked out under her own name just like Priya Subramanian and Camila Duarte before her."],
                },
                "npc_maren_lindner": {
                    "knows": ["She resigned cleanly, surrendered every device, and filed under EU Directive 2019/1937", "Swiss Art. 162 notice threatens her personal assets because Switzerland is non-EU"],
                    "falsely_believes": ["Lukas Bergmann personally signed off on Pinecrest's Art. 162 retaliation as well as the July 15 U.S. launch"],
                    "hides": ["Real fear over losing her savings and Zurich bar standing while refusing to blink"],
                    "must_not_know": ["Details of Roman's upcoming July 24 Brooklyn week with Hannah"],
                    "nested_tom": ["Maren respects that Roman treated her as a peer rather than cheering her sacrifice."],
                },
                "npc_katrin_weiss": {
                    "knows": ["DG CONNECT logged Maren's sealed June 28 disclosure cleanly", "Swiss Art. 162 StGB non-EU secrecy pressure will require cantonal court defense before August 26"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet admiration for how disciplined Miriam Cho and Roman kept the zero-transfer wall"],
                    "must_not_know": ["Any details of Scottsdale's August 15 real estate clock"],
                    "nested_tom": ["Dr. Weiss knows Miriam's public-record case in Brussels strengthens Maren's public-interest defense in Zurich."],
                },
            },
            "cause_and_effect": "Harborline closed $42M Series B and shipped hl-peak-02 live to 150,000 Americans on July 15 in Beat 276 -> Because Maren Lindner refuses to stay silent, resigns cleanly, and files under EU Directive 2019/1937 via Dr. Katrin Weiss -> Pinecrest/Harborline Swiss counsel strikes back under Swiss Criminal Code Art. 162, planting `trg_s5_zurich_whistleblower_retaliation_clock`.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_katrin_weiss",
                    "obvious_cliche_reaction": "Promises that European whistleblower law makes Maren completely untouchable.",
                    "original_chosen_reaction": "Identifies the exact real-world jurisdictional seam: Switzerland is non-EU and July 15 targeted U.S. users, making Swiss Criminal Code Art. 162 a genuinely dangerous personal weapon.",
                    "new_light_reframe": "Grounds European corporate litigation in authentic legal reality rather than TV shortcuts.",
                    "voice_fingerprint_check": "Pure Dr. Katrin Weiss ('Directorate-General CONNECT whistleblower vault', 'Swiss Criminal Code Article One-Sixty-Two', 'non-EU jurisdictional squeeze').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Familiar sober weight watching another skilled specialist pay real personal blood for telling the truth.",
                    "whole_life_pressure": "Checking $4,190; booking Monday's PHX-LGA economy seat for circled July 24 Crown Heights week.",
                    "sensory_perceptions": {"sight": "Dr. Weiss's crisp gray blazer and stamped Brussels receipt on his laptop screen.", "hearing": "Midday Phoenix cicadas buzzing faintly outside his kitchen window.", "touch_and_kinesthetics": "Oak edge firm under his ringless forearms.", "smell": "Plain black coffee.", "taste": "Warm coffee."},
                    "triggered_memories": ["Beat 187 listening to Priya Subramanian describe being fired with zero severance in Sunnyvale."],
                    "emotions": {"surface_emotion": "steady_unsentimental_solidarity", "hidden_underlying_emotion": "fierce_respect_for_maren_standing_alone"},
                    "needs": ["Keep his Brussels public-record case airtight and prepare for his pre-logged July 24 Brooklyn visit"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maren_lindner",
                    "entity_type": "human",
                    "unconscious_effects": "Cold post-resignation stillness replacing weeks of Zurich compromise.",
                    "whole_life_pressure": "Forfeited Series B equity and an immediate Art. 162 legal threat against her personal savings.",
                    "sensory_perceptions": {"sight": "Dr. Weiss's quiet Zurich law office bookshelves behind the camera.", "hearing": "Miriam's brisk Manhattan assurance.", "touch_and_kinesthetics": "Empty blazer lapel where her Zurich keycard used to clip.", "smell": "Paper and Swiss rain.", "taste": "Still water."},
                    "triggered_memories": ["Reading Bergmann's celebratory July 15 email while hl-peak-02 stayed active."],
                    "emotions": {"surface_emotion": "unbought_quiet_resolve", "hidden_underlying_emotion": "stung_disillusionment_with_bergmann"},
                    "needs": ["Defend her personal solvency in Zurich while Brussels audits Case DSA-27-0914"],
                    "intentions": "Work strictly with Dr. Weiss to prepare her Zurich public-interest defense.",
                    "internal_monologue": "Badge gone, equity gone, and Pinecrest already swinging Article 162 before dinner. Still breathes cleaner than staying inside that glass room another week.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s277},
        "player_handoff": {
            "active_dilemma": "Maren Lindner resigned cleanly under EU Directive 2019/1937 and now faces a sharp non-EU Swiss Art. 162 secrecy strike (`trg_s5_zurich_whistleblower_retaliation_clock`), while your circled July 24 Brooklyn week with Hannah approaches five days away.",
            "prompt": "Book your self-funded economy ticket to LaGuardia Monday morning and pre-log your July 24-29 Crown Heights week cleanly onto Arthur Glick's Pacific Monthly compliance bridge.",
        },
    }
    beats.append((p277, b277))

    # =========================================================================
    # BEAT 278: Four Hundred Four Dollars East
    # (Mon Jul 19, 2027, 9:45 AM MST / 12:45 PM EDT / 16:45 UTC - Roman's Phoenix Apartment Kitchen)
    # =========================================================================
    p278 = (
        "Two days, twenty-two hours, and forty-five minutes later at Monday, July 19, 2027 at 9:45 AM MST (12:45 PM EDT, 16:45 UTC), I click confirm on a four-hundred-four-dollar Phoenix-to-LaGuardia economy round-trip departing Saturday, July twenty-fourth, honoring the exact date Hannah tapped in black ink back in Beat Two-Fifty-Two as our last shared week before Manhattan prep locks down August first and her Brussels fellowship deploys August eighteenth. "
        "That ticket brings my honest solvent checking balance from four thousand one hundred ninety cleanly down to three thousand seven hundred eighty-six dollars with zero outside subsidies. "
        "Keeping my mouth hermetically sealed on Maren Lindner, Dr. Katrin Weiss, and Case D-S-A-twenty-seven-zero-nine-one-four, I dial straight onto Pacific Monthly's formal recorded transatlantic compliance bridge with Arthur Glick, Claire Bennett, and Hannah on West Twenty-Third Street: "
        "\"Four hundred four dollars economy round-trip paid straight out of my own checking account, leaving three thousand seven hundred eighty-six dollars, departing Saturday July twenty-fourth and flying home Thursday morning July twenty-ninth, Arthur. "
        "Zero European legal facts, zero names, and zero docket chatter crossing this line today. "
        "Stamp July twenty-fourth through twenty-ninth cleanly onto your compliance file right now so neither Grant Halstead nor anybody in Brussels can spin our last week before August eighteenth, and Claire, confirm Hannah's Brussels apartment lease and editorial wall terms are locked clean.\""
    )
    s278 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright sun strikes plain oak beside Roman's $404 flight receipt and $3,786 ledger. Speakerphone links ARTHUR GLICK (V.O.), CLAIRE BENNETT (V.O.), and HANNAH (V.O.). "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_3786_after_404_phx_lga_economy_ticket_for_circled_july_24_week"}, "Roman books self-funded $404 PHX-LGA economy round-trip ($4,190 -> $3,786 checking) and logs July 24-29 with Arthur Glick"),
        "",
        "ROMAN",
        "Four hundred four dollars economy round-trip paid straight out of my own checking account, leaving three thousand seven hundred eighty-six dollars, departing Saturday July twenty-fourth and flying home Thursday morning July twenty-ninth, Arthur. Zero European legal facts, zero names, and zero docket chatter crossing this line today. Stamp July twenty-fourth through twenty-ninth cleanly onto your compliance file right now so neither Grant Halstead nor anybody in Brussels can spin our last week before August eighteenth, and Claire, confirm Hannah's Brussels apartment lease and editorial wall terms are locked clean.",
        "",
        "Paper rustles sharply beside Arthur Glick's Manhattan microphone.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Itinerary stamped cleanly onto compliance file five-zero-four, Mr. Halek. Under our reactivated transatlantic protocol, both work phones stay dark during personal visits, zero Brussels or Zurich notes enter Ms. Cole's apartment, and I expect itemized dinner receipts submitted Monday morning just in case European corporate counsel challenges our disclosure sheet in August.",
        "",
        "A chair scrapes loudly on West Twenty-Third Street as Hannah cuts straight across Arthur with sharp, tired impatience.",
        "",
        "HANNAH (V.O.)",
        "Stop right there, Arthur! I have logged every single flight, hotel door, and sidewalk crossing since October without one correction in four million reads! I will keep my notebook locked at West Twenty-Third Street and I will keep my work phone dark in a hallway drawer, and I am NOT scanning a grocery receipt for Brooklyn tap water and neighborhood noodles just to make a nervous liability carrier feel tidy! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "unbought_transatlantic_command -> frayed_protective_irritation"}, "Hannah snaps honestly at Arthur Glick's bureaucratic receipt micromanagement ahead of her August 18 deployment"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Easy, Hannah, lower your pen one inch; Arthur is keeping Grant Halstead's European lawyers off your neck before you even board the plane! Compromise cleanly, both of you: log strictly the dates and confirm zero shared reporting devices, skip the deli receipts. Your six-week Brussels lease near Schuman starts August eighteenth on full restored Q-three funding, and starting August first your transatlantic firewall locks completely solid until Brussels closes.",
        "",
        "Three quiet seconds pass before Hannah exhales dryly into the Manhattan receiver.",
        "",
        "HANNAH (V.O.)",
        "Fine. Sorry for barking at your spreadsheet, Arthur; five days off the clock before August first sounds fragile enough without photocopying takeout bags. Dates logged cleanly, Roman. Your spare key still works on Franklin Avenue Saturday at seven; bring zero folders and leave Arizona outside the deadbolt. Bridge closed. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "july_24_to_29_brooklyn_week_pre_logged_ahead_of_aug_1_prep_and_aug_18_brussels_lock"}, "Final pre-Brussels personal week July 24-29 logged cleanly with Arthur Glick ahead of August 18 Atlantic lockdown", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b278 = {
        "turn_metadata": {
            "beat_id": 278,
            "scene_title": "Four Hundred Four Dollars East",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-07-19T16:45:00Z",
            "in_world_day_label": "Monday, Jul 19, 2027 - 9:45 AM MST / 12:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d22h45m from Beat 277 (2027-07-16T18:00Z -> 2027-07-19T16:45Z = Mon Jul 19, 9:45 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman logs his self-funded $404 ticket ($3,786 checking), genuine institutional friction flares between Hannah and Arthur Glick, and Claire locks July 24-29 cleanly before August 1 prep and August 18 Brussels deployment.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want five unpoliced personal days before August 18 separates them across the Atlantic, while Arthur Glick wants bulletproof European libel armor.",
                    "what_if_they_fail": "Either surveillance-like compliance friction sours their last summer week or a sloppy boundary wrecks Hannah's Brussels byline.",
                    "why_now": "Five days until circled July 24 and thirty days until Hannah deploys to Brussels.",
                },
                "value_charge_flip": "compliance_tone: bureaucratic_friction -> crisp_practical_truce",
                "active_opposition_and_clock": "August 1 Manhattan pre-Brussels prep lock + August 18 Brussels deployment + Case DSA-27-0914.",
                "someone_behaves_badly": "Hannah snaps sharply across Arthur Glick on a recorded compliance line over scanning Brooklyn grocery receipts before catching herself cleanly.",
            },
            "core_problem": "IS: Living under permanent institutional disclosure logs wears on real adult dignity even when everyone respects the ethics wall. SHOULD: Hold airtight journalistic separation without turning a shared home into a legal audit.",
            "pressure_and_dilemma": "Absorb Arthur's caution with zero ego while keeping every single word of Maren Lindner's Zurich resignation sealed off Hannah's side.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "July 24-29 Brooklyn week pre-logged cleanly; August 1 prep and August 18 Brussels deployment locked."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Hermetically kept off West 23rd Street's compliance bridge."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah's August 18 six-week Brussels Schuman lease confirmed on full Q3 funding."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Luis awaiting his Tempe credit-union review ahead of August 1."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Zero mention of Roman's standing reply or Brussels filings crosses the firewall."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Sealed completely off Manhattan's line."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,786 after $404 PHX-LGA economy round-trip", "July 24-29 is cleanly logged on compliance file 504 with zero deli-receipt micromanagement", "Hannah's Brussels Schuman lease starts August 18 on full Q3 funding"],
                    "falsely_believes": ["None"],
                    "hides": ["Maren Lindner's July 16 resignation and Art. 162 notice per strict editorial firewall"],
                    "must_not_know": ["Hannah's private reporting outline for Brussels"],
                    "nested_tom": ["Roman hears how tired Hannah is of defending spotless ethics on tape and respects Claire stepping in cleanly."],
                },
                "npc_hannah": {
                    "knows": ["Roman booked July 24-29 self-funded economy on $3,786 checking", "Claire overruled Arthur's deli-receipt demand while keeping the August 18 Brussels wall solid"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet ache knowing July 24-29 is their last ordinary stretch together for six weeks across an ocean"],
                    "must_not_know": ["Anything about Maren Lindner's Zurich resignation, Dr. Katrin Weiss, or Swiss Art. 162"],
                    "nested_tom": ["Hannah knows Roman never makes her apologize when she loses patience with corporate bureaucracy."],
                },
                "npc_claire": {
                    "knows": ["Dates logged cleanly on file 504", "Full Q3 funding covers Hannah's Schuman apartment starting August 18"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet respect for Hannah pushing back when Arthur crosses from rigor into fussiness"],
                    "must_not_know": ["Anything about Maren Lindner's Zurich whistleblower vault filing"],
                    "nested_tom": ["Claire knows letting Hannah breathe for five days keeps her sharpest for Brussels."],
                },
            },
            "cause_and_effect": "Hannah accepted the August 18 Brussels fellowship on July 1 (Beat 271) -> Because Roman books self-funded $404 economy travel for their circled July 24 week and logs it cleanly on West 23rd Street -> Arthur's overreach triggers honest pushback from Hannah, which Claire settles cleanly to lock five spotless pre-Atlantic days.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Meekly agrees to photocopy every grocery receipt to prove her professionalism.",
                    "original_chosen_reaction": "Pushes back sharply across Arthur Glick on a recorded line refusing to scan Brooklyn tap-water receipts while upholding every real ethics boundary, then apologizes dryly without folding.",
                    "new_light_reframe": "Keeps Hannah fiercely human and self-respecting under eight months of institutional scrutiny.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('NOT scanning a grocery receipt for Brooklyn tap water', 'barking at your spreadsheet, Arthur').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Warm wry amusement hearing Hannah stand up to Arthur without dropping an inch of standards.",
                    "whole_life_pressure": "Checking $3,786; wrapping Scottsdale Thursday before flying east Saturday morning.",
                    "sensory_perceptions": {"sight": "Printed $404 economy itinerary sitting beside his spiral ledger on plain oak.", "hearing": "Hannah's brisk chair scrape echoing out of West 23rd Street.", "touch_and_kinesthetics": "Ringless fingers resting flat beside the phone.", "smell": "Black coffee.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 252 watching Hannah tap June 12, July 24, and September 4 onto her Brooklyn calendar."],
                    "emotions": {"surface_emotion": "steady_grounded_amusement", "hidden_underlying_emotion": "anticipation_for_five_real_days_before_brussels"},
                    "needs": ["Keep Scottsdale chairs steady through Friday and arrive in Brooklyn clean Saturday evening"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Burnout from months of institutional scrutiny flaring briefly into protective impatience.",
                    "whole_life_pressure": "Packing for six weeks in Brussels starting August 18 while finishing Q3 desk prep.",
                    "sensory_perceptions": {"sight": "Arthur's yellow legal pad across Conference Room B mahogany.", "hearing": "Claire's crisp mediation cutting straight through the static.", "touch_and_kinesthetics": "Felt-tip pen warm between her fingers.", "smell": "Newsroom espresso and summer rain outside 23rd Street.", "taste": "Iced seltzer."},
                    "triggered_memories": ["Beat 265 stepping into Roman's Phoenix apartment and seeing two cleared closet shelves."],
                    "emotions": {"surface_emotion": "frayed_protective_irritation", "hidden_underlying_emotion": "relief_getting_five_days_with_roman_before_august"},
                    "needs": ["Lock her desk Friday evening and spend five unguarded days in Crown Heights"],
                    "intentions": "Clear her Brussels packing list so Saturday evening starts clean.",
                    "internal_monologue": "I am not photocopying dumpling receipts for Arthur Glick. Five real days before August eats the whole calendar.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s278},
        "player_handoff": {
            "active_dilemma": "July 24-29 is cleanly logged on compliance file 504 ($3,786 checking) as your final stretch together before Hannah enters August 1 prep and deploys to Brussels August 18.",
            "prompt": "Arrive in Crown Heights on Saturday evening, July 24, honoring the exact date circled on the kitchen calendar back in May, with both phones dark and zero work crossing the threshold.",
        },
    }
    beats.append((p278, b278))

    # =========================================================================
    # BEAT 279: July Twenty-Fourth on Franklin Avenue
    # (Sat Jul 24, 2027, 7:40 PM EDT / 4:40 PM MST / 23:40 UTC - Crown Heights Apartment Kitchen)
    # =========================================================================
    p279 = (
        "Five days, six hours, and fifty-five minutes later at Saturday, July 24, 2027 at 7:40 PM EDT (4:40 PM MST, 23:40 UTC), warm July dusk hums up from Franklin Avenue through Hannah's wide-open fire-escape window as I unlock her Crown Heights deadbolt using the spare brass key she slid across butcher block in May. "
        "Subway fares from LaGuardia, fresh produce down the block, and two warm bowls of neighborhood noodles we just finished cost ninety-two dollars flat, bringing my honest checking balance from three thousand seven hundred eighty-six down to three thousand six hundred ninety-four dollars, with both of our phones powered completely dark inside the hallway drawer per file five-zero-four. "
        "Yet as Hannah stacks our two bowls beside the battered moka pot with her packed August Brussels trunk already sitting half-filled in the hallway corner, I hear the quiet, heavy stillness behind her smile and refuse to smooth over what August eighteenth actually means: "
        "\"July twenty-fourth inked in May, ninety-two bucks in subway fares, groceries, and neighborhood noodles putting my checking honestly at three thousand six hundred ninety-four, and both phones dark in the hallway drawer. "
        "Now stop lining up spoons like we have all autumn left, Hannah, because that half-packed Brussels trunk is sitting three feet behind your elbow. "
        "Zero work talk, zero dockets, zero names crossing this butcher block. "
        "Just tell me the unvarnished personal truth before tonight gets any later: twenty-five days from now an ocean and a live press wall drop straight between us for six straight weeks. "
        "What part of walking onto that August eighteenth plane is actually sitting heaviest on your chest right now?\""
    )
    s279 = "\n".join([
        "INT. CROWN HEIGHTS APARTMENT, KITCHEN - EVENING",
        "",
        "Warm July breeze lifts curtains over butcher block beside a half-packed travel trunk. HANNAH sets down two ceramic bowls opposite Roman as both phones sit dark in the hall. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "crown_heights_brooklyn_apartment", "knowledge_gained": "checking_3694_after_92_nyc_transit_groceries_and_dinner"}, "Roman arrives in Crown Heights on circled July 24 logging $92 ordinary NYC expenses ($3,786 -> $3,694 checking)"),
        "",
        "ROMAN",
        "July twenty-fourth inked in May, ninety-two bucks in subway fares, groceries, and neighborhood noodles putting my checking honestly at three thousand six hundred ninety-four, and both phones dark in the hallway drawer. Now stop lining up spoons like we have all autumn left, Hannah, because that half-packed Brussels trunk is sitting three feet behind your elbow. Zero work talk, zero dockets, zero names crossing this butcher block. Just tell me the unvarnished personal truth before tonight gets any later: twenty-five days from now an ocean and a live press wall drop straight between us for six straight weeks. What part of walking onto that August eighteenth plane is actually sitting heaviest on your chest right now?",
        "",
        "Hannah stops wiping the counter, resting both palms flat against the scarred wood with unguarded candor.",
        "",
        "HANNAH",
        "Fine, since neither of us lies across this table anymore: I am not scared of Brussels, Roman, and I am not scared of six weeks in a cramped Schuman flat with rain hitting the tram tracks. What sits heavy in my chest tonight is how good June twelfth actually felt in Phoenix. Walking into an ordinary apartment where you cleared two wooden shelves for my sweaters, arguing over limes at a grocery bin, realizing we didn't need a courthouse crisis just to want to be in the same room. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "frayed_protective_irritation -> raw_unguarded_candor"}, "Hannah names her quiet dread of losing hard-won ordinary domestic warmth across six weeks in Brussels"),
        "",
        "She glances once toward the half-packed trunk near the foyer door, mouth curving in dry, bruised irony.",
        "",
        "HANNAH",
        "And twenty-five days from now I board a transatlantic plane knowing we probably end up standing in the exact same European room pretending we barely remember each other's first names while Arthur's transparency note sits at the top of page one! Nine months since Las Vegas, Halek, and somehow the hardest trick either of us ever had to learn is loving somebody fiercely without asking them to stay home.",
        "",
        "She steps around the corner of the butcher block until she stands an arm's length from him, studying his ringless left hand.",
        "",
        "HANNAH",
        "Do not give me a smooth line telling me six weeks flies by, Roman. Tell me honestly that you hate watching that trunk fill up too, and then tell me September fourth is STILL staying inked on both our calendars the exact second autumn settles. Because right now I just want you to shut the kitchen light off and remind me why two stubborn people built this in the first place. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "july_24_honest_pre_brussels_reckoning_zero_shrinkage_confirmed"}, "Roman and Hannah honor the Daylight Pact's brutal-honesty clause cleanly before August 18's transatlantic wall locks down", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b279 = {
        "turn_metadata": {
            "beat_id": 279,
            "scene_title": "July Twenty-Fourth on Franklin Avenue",
            "location_id": "crown_heights_brooklyn_apartment",
            "in_world_timestamp": "2027-07-24T23:40:00Z",
            "in_world_day_label": "Saturday, Jul 24, 2027 - 7:40 PM EDT / 4:40 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "5 days 6 hours 55 minutes",
            "calendar_check": "Advances monotonically +5d6h55m from Beat 278 (2027-07-19T16:45Z -> 2027-07-24T23:40Z = Sat Jul 24, 7:40 PM EDT).",
            "why_cut_here": "Cuts cleanly after Roman logs $92 in ordinary NYC expenses ($3,694 checking) and Hannah puts her rawest, unsentimental fear about August 18 straight onto the butcher block, setting up Beat 280's earned intimacy before the Atlantic wall locks.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah's unvarnished fear out in daylight rather than buried behind Brussels packing, while Hannah wants Roman to own the real sting without smooth reassurance.",
                    "what_if_they_fail": "Polite bravado turns five precious days into brittle countdown theater.",
                    "why_now": "Saturday, July 24 was inked on Beat 252's calendar and marks their final personal week before August 18.",
                },
                "value_charge_flip": "pre_departure_tension: guarded_packing -> stripped_emotional_parity",
                "active_opposition_and_clock": "25 days until Hannah's August 18 Brussels deployment and full Atlantic firewall lockdown.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Having finally tasted real ordinary peacetime in June makes stepping back behind an Atlantic firewall in August hurt sharper than ever. SHOULD: Name the cost honestly without either adult shrinking their craft.",
            "pressure_and_dilemma": "Stay completely transparent emotionally while keeping every single word of Case DSA-27-0914 and Maren Lindner outside the apartment.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brutal-honesty clause honored cleanly in Crown Heights; phones dark in hallway drawer."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Locked wholly outside their Brooklyn threshold."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Half-packed Brussels trunk anchors the physical weight of August 18."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Waiting on Luis's Tempe credit-union response back in Arizona."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Zero reporting or legal overlap permitted inside Crown Heights."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Completely outside Hannah's knowledge firewall."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,694 after $92 NYC transit, groceries, and dinner", "Hannah's deepest sting is how good June 12's ordinary Phoenix permanence felt right before six weeks apart across the Atlantic", "Both phones stay powered dark per file 504"],
                    "falsely_believes": ["None"],
                    "hides": ["Maren Lindner's Zurich resignation and Brussels standing reply strictly per editorial firewall"],
                    "must_not_know": ["Details of Hannah's Brussels reporting leads"],
                    "nested_tom": ["Roman sees Hannah asking for honest shared weight rather than smooth reassurance."],
                },
                "npc_hannah": {
                    "knows": ["Roman kept July 24 in ink on his own dime ($3,694 checking)", "Both phones sit dark in the hallway drawer", "August 18 puts an ocean and live press wall between them for six weeks"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing emotional across the butcher block tonight"],
                    "must_not_know": ["Anything about Maren Lindner, Dr. Katrin Weiss, or Swiss Art. 162"],
                    "nested_tom": ["Hannah knows Roman won't patronize her with a smooth line about six weeks flying by."],
                },
            },
            "cause_and_effect": "Roman booked and pre-logged July 24-29 cleanly in Beat 278 -> Because they sit over plain butcher block beside her half-packed Brussels trunk with both phones dark -> Hannah names the exact personal cost of August 18 openly, clearing the air for earned, unhurried intimacy in Beat 280.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Offers to decline Brussels so they can stay together in Phoenix.",
                    "original_chosen_reaction": "Reaffirms Brussels without flinching while admitting that tasting real ordinary domestic peace in June makes six weeks across an ocean sting twice as hard.",
                    "new_light_reframe": "Honors the Daylight Pact's hard invariant ('Neither adult asks the other to shrink their craft') while deepening adult emotional stakes.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('cramped Schuman flat with rain hitting the tram tracks', 'arguing over limes at a grocery bin', 'loving somebody fiercely without asking them to stay home').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady ache seeing her Brussels trunk beside the hall door, matched by total pride in who she is.",
                    "whole_life_pressure": "Checking $3,694; five days in Brooklyn before August 1 rent and Scottsdale's real estate verdict.",
                    "sensory_perceptions": {"sight": "Hannah's palms resting flat on scarred butcher block beside the open fire-escape window.", "hearing": "Warm July Brooklyn street hum and distant laughter from Franklin Avenue.", "touch_and_kinesthetics": "Brass spare key warm in his trouser pocket.", "smell": "Sesame oil, ginger, and summer night air.", "taste": "Cold lemon seltzer."},
                    "triggered_memories": ["Beat 267 waking to sliced oranges on plain oak on an actual ordinary Tuesday."],
                    "emotions": {"surface_emotion": "steady_stripped_presence", "hidden_underlying_emotion": "deep_ache_ahead_of_six_weeks_across_the_atlantic"},
                    "needs": ["Own the real sting honestly with Hannah and hold her close tonight with zero hurry"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Relief finally saying the heaviest part out loud without sounding fragile.",
                    "whole_life_pressure": "August 1 Manhattan pre-Brussels ramp-up and August 18 departure.",
                    "sensory_perceptions": {"sight": "Roman's ringless left hand steady across the wood.", "hearing": "Distant subway rumble beneath Franklin Avenue.", "touch_and_kinesthetics": "Warm summer breeze brushing her wrists.", "smell": "Clean soap and city dusk.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 252 sliding her spare brass key across this exact butcher block."],
                    "emotions": {"surface_emotion": "raw_unguarded_candor", "hidden_underlying_emotion": "fierce_desire_to_hold_tonight_close"},
                    "needs": ["Hear Roman's plain honesty and step away from the kitchen table into real closeness"],
                    "intentions": "Turn off the kitchen light and draw Roman into the bedroom without rushing a single minute.",
                    "internal_monologue": "June twelfth spoiled me for ten-hour hotel visits. Six weeks across an ocean is going to hurt, and I still wouldn't trade either of our lives for a smaller one.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s279},
        "player_handoff": {
            "active_dilemma": "Both phones sit dark in the hallway drawer on circled July 24 ($3,694 checking) as Hannah names the exact weight of August 18 without shrinking an inch.",
            "prompt": "Meet Hannah tonight inside her Crown Heights bedroom before the Atlantic firewall locks down in August, honoring unhurried, unperformed presence.",
        },
    }
    beats.append((p279, b279))

    # =========================================================================
    # BEAT 280: Before the Ocean Opens
    # (Sat Jul 24, 2027, 10:20 PM EDT / Sun Jul 25, 02:20 UTC - Crown Heights Bedroom)
    # =========================================================================
    p280 = (
        "Two hours and forty minutes later at Saturday, July 24, 2027 at 10:20 PM EDT (Sunday 02:20 UTC), warm July breeze lifts the thin cotton curtain beside Hannah's fire escape as a single low amber paper lamp pools gold across her Crown Heights bed. "
        "Her half-packed Brussels trunk stays shut out in the dark hallway beside both powered-off phones, leaving zero deadlines, zero compliance logs, and zero six a.m. flights inside these four walls. "
        "Standing within arm's reach beside the linen quilt, I ease her light linen shirt softly from her shoulders onto the wooden chair, settle both warm palms steady along her waist and ribs as she leans into me, and brush slow lips along the warm curve of her jawline, neck, and collarbone before speaking low against her skin: "
        "\"I hate watching that Brussels trunk fill up in the hallway too, Hannah, and I am not going to sell you a smooth line pretending six weeks across an ocean feels light. "
        "September fourth stays inked on both our calendars the exact minute autumn clears, neither of us shrinks an inch, and tonight nobody in Manhattan, Brussels, or Scottsdale owns one single second of this room. "
        "Turn inside my hands right now, slow down with me completely, and let me hold you all night before August even starts.\""
    )
    s280 = "\n".join([
        "INT. CROWN HEIGHTS APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamplight warms linen as Roman holds HANNAH's waist, lips brushing her throat. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "crown_heights_brooklyn_bedroom", "emotional": "steady_stripped_presence -> unhurried_sensual_devotion"}, "Roman meets Hannah with complete emotional and physical presence ahead of August 18's Atlantic separation"),
        "",
        "ROMAN",
        "I hate watching that Brussels trunk fill up in the hallway too, Hannah, and I am not going to sell you a smooth line pretending six weeks across an ocean feels light. September fourth stays inked on both our calendars the exact minute autumn clears, neither of us shrinks an inch, and tonight nobody in Manhattan, Brussels, or Scottsdale owns one single second of this room. Turn inside my hands right now, slow down with me completely, and let me hold you all night before August even starts.",
        "",
        "Hannah turns inside his reach, kissing him deeply.",
        "",
        "HANNAH",
        "Thank you for saying you hate that trunk out loud instead of acting bulletproof for me, Halek. Now stop talking about August or September and kiss me again right there along my jawline, slow enough that Franklin Avenue and Brussels both fade straight past the fire escape. God, feel how fast my whole chest softens the second your palms warm steady along my ribs and hips without a single wall between us.",
        "",
        "His lips trace her collarbone; her fingers thread his hair. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "raw_unguarded_candor -> deeply_present_sensual_trust"}, "Hannah surrenders all pre-Brussels armor into slow, unhurried intimacy"),
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my throat and do not hurry past a single heartbeat of tonight. Your fingertips caressing slow down my spine, soft cotton warm beneath us, warm skin pressed flush against yours while summer night air drifts across the sill and lifts the curtain. Three weeks from now we stand across a European room behind press glass acting like strangers on Arthur's compliance sheet, so let me feel every second of your hands right here where nobody is watching, nothing rushed and nothing left unspoken.",
        "",
        "She eases him onto pillows and clicks the lamp dark.",
        "",
        "HANNAH",
        "Stay right here against me until July morning hits the brick outside, Roman. Zero costumes, zero hurry, nothing borrowed and nothing held back, just your mouth warm along my shoulder, your pulse steady beneath my palm, and your arms wrapped close around my waist all night long before the ocean opens between us.",
        "",
        "FADE TO BLACK.",
    ])
    b280 = {
        "turn_metadata": {
            "beat_id": 280,
            "scene_title": "Before the Ocean Opens",
            "location_id": "crown_heights_brooklyn_bedroom",
            "in_world_timestamp": "2027-07-25T02:20:00Z",
            "in_world_day_label": "Saturday, Jul 24, 2027 - 10:20 PM EDT (Sun Jul 25, 02:20 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h40m from Beat 279 (2027-07-24T23:40Z -> 2027-07-25T02:20Z = Sat Jul 24, 10:20 PM EDT).",
            "why_cut_here": "Executes 50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black cleanly BEFORE Hannah's August 18 Brussels deployment locks the transatlantic firewall solid.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want genuine, unhurried physical and emotional closeness before six weeks across the Atlantic behind a live press wall.",
                    "what_if_they_fail": "They carry unspoken distance onto opposite sides of Europe in August.",
                    "why_now": "First night of their pre-logged July 24-29 Crown Heights week.",
                },
                "value_charge_flip": "closeness: pre_departure_ache -> unhurried_anchored_devotion",
                "active_opposition_and_clock": "Suspended cleanly behind the deadbolt; August 1 prep, August 15 Scottsdale ROFR, and August 18 Brussels deployment wait outside.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: August 18 will force strict public formality across an ocean. SHOULD: Honor real adult desire and presence cleanly now with zero performance and zero denial of the miles ahead.",
            "pressure_and_dilemma": "Stay completely present in warmth while knowing the transatlantic firewall returns in full force next month.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Pre-logged off-docket July 24 night honored cleanly with both phones dark."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Locked wholly outside four walls."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Suspended for tonight while both anchor September 4 in ink."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Waiting cleanly in Arizona."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Zero work crossover inside Crown Heights."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Sealed completely outside Hannah's awareness."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,694", "Both phones stay powered dark per file 504", "Hannah is completely unguarded in his arms"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every single Brussels and Zurich legal detail strictly off her side"],
                    "must_not_know": ["What Hendrik Vermeulen will issue Monday morning regarding Roman's Brussels standing"],
                    "nested_tom": ["Roman feels the exact relief in her posture when he owns hating the trunk out loud."],
                },
                "npc_hannah": {
                    "knows": ["Roman hates the six-week separation just as honestly as she does", "September 4 remains anchored once Brussels settles"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing tonight"],
                    "must_not_know": ["Anything touching Maren Lindner or Zurich Art. 162"],
                    "nested_tom": ["Hannah knows Roman's hands carry zero routine and zero armor."],
                },
            },
            "cause_and_effect": "Hannah admitted her rawest pre-Brussels ache across butcher block in Beat 279 -> Because Roman owns hating the trunk equally without offering false comfort -> Both share an unhurried, deeply anchored Brooklyn night before the Atlantic firewall locks in August.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Turns overly melodramatic or whispers grand movie vows.",
                    "original_chosen_reaction": "Stays grounded, tactile, and unmistakably Hannah Cole, naming the exact press-glass future three weeks away while claiming tonight wide awake.",
                    "new_light_reframe": "Balances genuine sensuality with HBO adult realism.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('instead of acting bulletproof for me, Halek', 'stand across a European room behind press glass').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total unperformed stillness and warmth; zero leftover Vegas instinct anywhere.",
                    "whole_life_pressure": "Checking $3,694; Monday return to Scottsdale's August 1 clock.",
                    "sensory_perceptions": {"sight": "Amber paper-lamp glow warming white cotton and dark hair.", "hearing": "Soft summer breeze moving the curtain beside quiet Brooklyn street hum.", "touch_and_kinesthetics": "Warmth of her waist and collarbone against his palms and lips.", "smell": "Warm skin, clean linen, and night air.", "taste": "Warm lips."},
                    "triggered_memories": ["Beat 266 their first peacetime summer night in Phoenix."],
                    "emotions": {"surface_emotion": "unhurried_sensual_devotion", "hidden_underlying_emotion": "quiet_certainty_that_they_outlast_six_weeks"},
                    "needs": ["Hold Hannah close all night without rushing past a single minute"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete release of Manhattan compliance tension into physical trust.",
                    "whole_life_pressure": "August 18 Brussels deployment waiting quietly out in the hall.",
                    "sensory_perceptions": {"sight": "Warm gold lamp glow across Roman's shoulders before clicking dark.", "hearing": "His low, unhurried breath beside her ear.", "touch_and_kinesthetics": "Steady warm palms tracing her ribs and spine.", "smell": "Clean cotton and warm skin.", "taste": "Warm lips."},
                    "triggered_memories": ["Beat 253 holding him through the night in May with zero six a.m. alarm."],
                    "emotions": {"surface_emotion": "deeply_present_sensual_trust", "hidden_underlying_emotion": "calm_readiness_to_face_autumn_without_fear"},
                    "needs": ["Stay wrapped in quiet warmth until July morning"],
                    "intentions": "Click the paper lamp dark and hold Roman close until sunrise.",
                    "internal_monologue": "No bulletproof act, no press glass, just warm hands and quiet breath. Carry this straight across the Atlantic.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s280},
        "player_handoff": {
            "active_dilemma": "The amber lamp clicks dark on circled July 24 in Crown Heights ahead of a quiet Sunday together and Monday morning's return to the August clocks.",
            "prompt": "Fade in Monday morning, July 26, as Hannah heads cleanly to West 23rd Street before either phone powers on and your screen lights with Brussels's standing ruling and Scottsdale's credit-union update.",
        },
    }
    beats.append((p280, b280))

    return beats


def _build_beats_281_284() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 281: Aftermath: Two Keys on Butcher Block
    # (Mon Jul 26, 2027, 8:30 AM EDT / 5:30 AM MST / 2:30 PM CEST / 12:30 UTC - Crown Heights Kitchen)
    # =========================================================================
    p281 = (
        "Fade in thirty-four hours and ten minutes later at Monday, July 26, 2027 at 8:30 AM EDT (5:30 AM MST, 2:30 PM CEST in Brussels, 12:30 UTC), after a completely work-free Sunday walking Prospect Park and sharing plain neighborhood meals with zero phones turned on. "
        "Pale Monday morning light crosses Hannah's scarred butcher block where two mugs of moka-pot coffee steam beside my spare brass key and my afternoon economy LaGuardia boarding pass, liquid checking still sitting honestly at three thousand six hundred ninety-four dollars. "
        "Hannah already buttons her linen blazer cleanly by the front door before either phone powers on so file five-zero-four stays spotless, reminding me August first locks her full Manhattan pre-Brussels prep and August eighteenth locks the Atlantic wall solid. "
        "The second the deadbolt latches behind her footsteps, I power my phone back on, spot Marcus's quiet Scottsdale alert about Luis's Tempe credit-union loan sheet, and put Miriam Cho straight onto speaker from Chambers Street: "
        "\"Room is completely empty, Miriam, Hannah caught the two train five minutes ago before my phone even booted up, so Arthur's compliance file stays spotless. "
        "Marcus just texted that Luis's Tempe credit union emailed a formal loan term sheet for August first, and I fly home to Phoenix this afternoon on three thousand six hundred ninety-four dollars. "
        "Now read me the European Commission stamp that just hit your inbox from Brussels: did Hendrik Vermeulen crush Grant Halstead's Creative Commons standing objection, and what exact August date just locked for Case D-S-A-twenty-seven-zero-nine-one-four?\""
    )
    s281 = "\n".join([
        "FADE IN:",
        "",
        "INT. CROWN HEIGHTS APARTMENT, KITCHEN - MORNING",
        "",
        "Monday sun hits butcher block beside steaming coffee. HANNAH buttons her linen blazer by the door, touching two warm fingers to Roman's ringless wrist before latching the deadbolt. "
        + sc("W", "person_or_agent", "npc_hannah", 25, {"emotional": "deeply_present_sensual_trust -> crisp_morning_parity"}, "Hannah departs cleanly for West 23rd Street before either phone powers on"),
        "",
        "HANNAH",
        "This weekend stays right where it belongs, Halek, zero regrets and zero marks on Arthur's sheet. Starting Saturday August first I am full-time pre-Brussels prep on West Twenty-Third, and August eighteenth the Atlantic wall locks tight until Europe finishes. Fly safe back to Scottsdale this afternoon, keep your twelve chairs upright, and see you on the other side of summer.",
        "",
        "The deadbolt latches cleanly. Roman powers his phone on beside his $3,694 ledger and puts MIRIAM CHO (V.O.) onto speaker.",
        "",
        "ROMAN",
        "Room is completely empty, Miriam, Hannah caught the two train five minutes ago before my phone even booted up, so Arthur's compliance file stays spotless. Marcus just texted that Luis's Tempe credit union emailed a formal loan term sheet for August first, and I fly home to Phoenix this afternoon on three thousand six hundred ninety-four dollars. Now read me the European Commission stamp that just hit your inbox from Brussels: did Hendrik Vermeulen crush Grant Halstead's Creative Commons standing objection, and what exact August date just locked for Case D-S-A-twenty-seven-zero-nine-one-four?",
        "",
        "Crisp Manhattan paper rustles over Miriam's line.",
        "",
        "MIRIAM CHO (V.O.)",
        "Clean sweep on standing, Roman! At two p.m. Brussels time, Directorate-General CONNECT formally denied Grant Halstead's procedural objection in full! Rapporteur Hendrik Vermeulen ruled that waiving copyright royalties under Creative Commons does NOT license undisclosed eighteen-percent commercial brokerage or deceptive impersonation under Digital Services Act Article Twenty-Five! "
        + sc("W", "object", "obj_brussels_hearing_summons", 50, {"spatial_location": "eu_commission_berlaymont_and_miriam_inbox", "functional_or_digital_state": "halstead_cc_standing_objection_denied_formal_oral_hearing_locked_thursday_august_26_brussels"}, "EU Commission denies Halstead's standing challenge and locks Case DSA-27-0914 oral hearing for Thursday August 26 in Brussels"),
        "",
        "MIRIAM CHO (V.O.)",
        "And here is your exact European calendar: formal oral evidentiary hearing on Case D-S-A-twenty-seven-zero-nine-one-four is locked for Thursday, August twenty-sixth at ten a.m. Central European Time inside the Berlaymont Building in Brussels, summoning you strictly as an unpaid public-record author witness! Zero EU travel stipend so nobody on K Street can call your seat bought, which means economy airfare comes straight out of your own Phoenix checking after August fifteenth settles Scottsdale. "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 50, {"activation_status": "firing", "intensity_level": "halstead_standing_objection_denied_oral_hearing_locked_aug_26_berlaymont_brussels"}, "Case DSA-27-0914 oral hearing locked for Thursday August 26 in Brussels with Roman's standing upheld", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "MIRIAM CHO (V.O.)",
        "One quick Zurich note too: Dr. Katrin Weiss confirmed strictly via public bar channels that Maren Lindner is holding firm in Zurich against Pinecrest's Article One-Sixty-Two warning. Fly home cleanly, settle Ray's roastery by August fifteenth, and guard every single dollar in your account.",
    ])
    b281 = {
        "turn_metadata": {
            "beat_id": 281,
            "scene_title": "Aftermath: Two Keys on Butcher Block",
            "location_id": "crown_heights_brooklyn_kitchen",
            "in_world_timestamp": "2027-07-26T12:30:00Z",
            "in_world_day_label": "Monday, Jul 26, 2027 - 8:30 AM EDT / 5:30 AM MST / 2:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 10 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d10h10m from Beat 280 (2027-07-25T02:20Z -> 2027-07-26T12:30Z = Mon Jul 26, 8:30 AM EDT).",
            "why_cut_here": "Cuts cleanly after Hannah departs spotless ahead of August 1/August 18 and Miriam confirms Vermeulen denied Halstead's Creative Commons standing challenge, locking Brussels Case DSA-27-0914 oral hearing for Thursday August 26 on self-funded economy travel.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman needs his Brussels standing upheld without losing solvency ahead of August 15 Scottsdale and August 26 Berlaymont.",
                    "what_if_they_fail": "Unpaid transatlantic airfare collides directly with Scottsdale's deposit and Ray's rent.",
                    "why_now": "DG CONNECT just ruled on Halstead's standing objection and locked August 26 in Brussels.",
                },
                "value_charge_flip": "european_docket: procedural_uncertainty -> locked_aug_26_berlaymont_crucible",
                "active_opposition_and_clock": "August 1 Luis credit-union verdict + August 15 Scottsdale ROFR + August 18 Hannah Brussels deployment + August 26 Case DSA-27-0914 hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning Brussels standing means self-funding an August transatlantic economy ticket out of a $3,694 checking balance right beside Ray's August 1 rent and Scottsdale's August 15 lease reckoning. SHOULD: Keep every dollar honest and every firewall spotless across both continents.",
            "pressure_and_dilemma": "Balance real checking-account physics across Scottsdale's lease deposit and self-funded Brussels airfare with zero windfalls.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah exits cleanly before phones boot; August 1 prep and August 18 Atlantic wall set."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Harborline's U.S. free companion continues scaling past 150k users while Brussels locks August 26."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "August 15 Scottsdale, August 18 Hannah Brussels, and August 26 Berlaymont hearing lock in sequence."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Luis's Tempe credit-union loan sheet arrived for August 1 review."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Vermeulen denies Halstead's standing challenge and locks Thursday August 26 Berlaymont hearing."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "active_latent", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Maren holding firm in Zurich through Dr. Katrin Weiss."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $3,694 before flying home to Phoenix this afternoon", "Vermeulen denied Halstead's standing challenge and locked Case DSA-27-0914 oral hearing for Thursday August 26 at 10 AM CEST in Brussels (unpaid, self-funded travel)", "Luis's Tempe credit union delivered a formal loan sheet awaiting August 1 review"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps August 26 Berlaymont details strictly off Hannah's reporting desk"],
                    "must_not_know": ["The exact 11.75% interest and lien terms on Luis's credit-union sheet yet"],
                    "nested_tom": ["Roman realizes self-funding Brussels makes refusing predatory Scottsdale debt even more essential."],
                },
                "npc_hannah": {
                    "knows": ["Pre-logged July 24-26 weekend stayed 100% spotless on compliance file 504", "August 1 starts full pre-Brussels prep and August 18 deploys her to Brussels"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet grounded warmth carrying her into Manhattan Monday"],
                    "must_not_know": ["Miriam Cho's 8:35 AM call confirming August 26 Berlaymont hearing or Maren's Zurich stance"],
                    "nested_tom": ["Hannah knows Roman will fly back to Scottsdale today without dropping an inch of their calendar."],
                },
                "npc_miriam_cho": {
                    "knows": ["Vermeulen denied Halstead's CC standing challenge in full", "August 26 at 10 AM CEST at Berlaymont is locked", "Dr. Katrin Weiss confirmed Maren is holding steady"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet worry about how tight Roman's checking ledger gets paying both Scottsdale deposit and Brussels economy airfare"],
                    "must_not_know": ["What exact interest rate Luis's Tempe credit union quoted"],
                    "nested_tom": ["Miriam knows Roman will refuse EU travel money to stay 100% unbought on record."],
                },
            },
            "cause_and_effect": "Roman filed his royalty-free Article 25 standing reply in Beat 275 -> Because Vermeulen upholds standing under DSA Article 25 right after Roman's spotless July 24-26 Crown Heights weekend -> August 26 Berlaymont oral hearing locks onto the calendar directly behind August 15's Scottsdale lease cutoff.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Offers to pay for Roman's Brussels business-class flight out of her firm account.",
                    "original_chosen_reaction": "Enforces zero outside travel stipends so K Street can never smear Roman's seat, bluntly warning him to guard every dollar in his Phoenix checking account.",
                    "new_light_reframe": "Maintains realistic financial physics straight into the Brussels climax.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('Clean sweep on standing', 'Zero EU travel stipend so nobody on K Street can call your seat bought').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded post-weekend steadiness meeting hard transatlantic logistics without blinking.",
                    "whole_life_pressure": "Checking $3,694; afternoon LaGuardia flight home; August 1 Ray rent and Luis credit-union review.",
                    "sensory_perceptions": {"sight": "Two ceramic mugs and his brass spare key resting on sunlit butcher block.", "hearing": "Miriam's crisp Manhattan voice echoing through the quiet kitchen.", "touch_and_kinesthetics": "Warmth still lingering on his wrist where Hannah's fingers touched.", "smell": "Dark moka-pot espresso.", "taste": "Hot black coffee."},
                    "triggered_memories": ["Beat 219 booking $388 economy fare to Washington out of his own pocket so Sharon Novak could check every stub."],
                    "emotions": {"surface_emotion": "clear_eyed_transatlantic_focus", "hidden_underlying_emotion": "steady_warmth_from_a_clean_brooklyn_weekend"},
                    "needs": ["Fly home to Scottsdale cleanly and review Luis's credit-union math on August 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Anchored emotional clarity fueling her transition into August pre-Brussels reporting.",
                    "whole_life_pressure": "Heading onto the 2 train to West 23rd Street ahead of August 1 full-time Brussels prep.",
                    "sensory_perceptions": {"sight": "Roman leaning calm beside the moka pot.", "hearing": "Subway stairs echoing faintly outside Franklin Avenue.", "touch_and_kinesthetics": "Crisp linen blazer cuffs and leather satchel strap.", "smell": "Espresso and summer morning air.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 279 naming her fear across this exact butcher block and hearing Roman meet it squarely."],
                    "emotions": {"surface_emotion": "crisp_morning_parity", "hidden_underlying_emotion": "quiet_gratitude_for_a_spotless_weekend"},
                    "needs": ["Lock her Manhattan pre-Brussels checklist without breaking file 504"],
                    "intentions": "Walk cleanly down Franklin Avenue to the 2 train before powering her work phone on.",
                    "internal_monologue": "Zero regrets, zero marks on Arthur's log, and September fourth waiting on the far side of Europe.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s281},
        "player_handoff": {
            "active_dilemma": "Brussels locked Thursday, August 26 for your unpaid public-record testimony in Case DSA-27-0914 (self-funded economy fare ahead), while Luis's Tempe credit-union loan sheet awaits August 1 in Scottsdale.",
            "prompt": "Return to Ray Mendoza's Scottsdale roastery on Sunday, August 1 to reconcile late-July net, pay Ray's August 1 rent on time, and read Luis's Tempe credit-union terms face to face.",
        },
    }
    beats.append((p281, b281))

    # =========================================================================
    # BEAT 282: August First on Cedar
    # (Sun Aug 1, 2027, 9:20 AM MST / 12:20 PM EDT / 16:20 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p282 = (
        "Six days, three hours, and fifty minutes later at Sunday, August 1, 2027 at 9:20 AM MST (12:20 PM EDT, 16:20 UTC), fourteen days before Alicia Ortiz's August fifteenth five p.m. cutoff, Marcus reconciles nine hundred ten dollars in earned late-July twelve-chair workshop net after his split and utilities, lifting my balance briefly to four thousand six hundred four dollars before I write out Ray Mendoza's August first studio rent check for one thousand one hundred dollars cleanly on time, settling my honest checking balance at three thousand five hundred four dollars. "
        "Around Ray's cedar counter sit Ray Mendoza, Marcus, Luis Herrera gripping a creased three-page Tempe credit-union term sheet, Kyle, and Evan Prieto. "
        "Looking calmly at Luis's creased paper without trying to spare anyone the truth, I slide Ray's signed rent check across cedar first and ask straight for the bank's exact conditions: "
        "\"Late-July net cleared nine ten minus eleven hundred on the first of the month to Ray Mendoza, settling my checking honestly at three thousand five hundred four dollars with zero debt. "
        "Ray, confirm your Flagstaff closing date is still locked clean for October first so nobody here chases a fantasy. "
        "And Luis, lay that Tempe credit-union term sheet flat on cedar right now and read every single line out loud: what interest rate and collateral did they attach to bridging our fifteen-thousand-two-hundred-dollar escrow shortfall, and before anyone gets proud, Kyle and Evan, tell me straight whether you think stretching into bank debt makes any sense for twelve folding chairs.\""
    )
    s282 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Morning glare warms cedar beside Roman's $3,504 ledger and $1,100 check. RAY MENDOZA folds it beside MARCUS, KYLE, EVAN PRIETO, and LUIS HERRERA holding a creased bank sheet. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "knowledge_gained": "checking_3504_after_910_late_july_net_and_1100_aug_1_ray_rent"}, "Roman reconciles +$910 late-July net ($4,604) and pays -$1,100 Ray Mendoza August 1 rent on time ($3,504 checking)"),
        "",
        "ROMAN",
        "Late-July net cleared nine ten minus eleven hundred on the first of the month to Ray Mendoza, settling my checking honestly at three thousand five hundred four dollars with zero debt. Ray, confirm your Flagstaff closing date is still locked clean for October first so nobody here chases a fantasy. And Luis, lay that Tempe credit-union term sheet flat on cedar right now and read every single line out loud: what interest rate and collateral did they attach to bridging our fifteen-thousand-two-hundred-dollar escrow shortfall, and before anyone gets proud, Kyle and Evan, tell me straight whether you think stretching into bank debt makes any sense for twelve folding chairs.",
        "",
        "Ray pockets the check calmly.",
        "",
        "RAY MENDOZA",
        "Logged clean on August first, kid. My Flagstaff cabin closes September twenty-eighth, and my equipment buyout clears October first. Zero turning back.",
        "",
        "Luis flattens the bank sheet on cedar.",
        "",
        "LUIS HERRERA",
        "You called it, Marcus. My Tempe credit union lends fifteen thousand ONLY at eleven-point-seven-five percent variable interest, demanding personal cross-collateral liens on BOTH Ray's roasting drum AND Roman's workshop receivables! That turns a pilates-rent match into a debt trap before November! "
        + sc("W", "object", "obj_tempe_credit_union_terms", 50, {"spatial_location": "scottsdale_roastery_cedar_counter", "functional_or_digital_state": "15k_escrow_loan_requires_11_75_percent_interest_and_personal_liens_on_roaster_and_workshop_receivables"}, "Tempe credit union demands 11.75% variable interest plus personal liens on both Luis's roaster and Roman's workshop"),
        "",
        "Kyle steps up sharply before Roman speaks.",
        "",
        "KYLE",
        "Stop right there, Roman! Don't start shaving your own groceries to co-sign an eleven-point-seven-five-percent bank note! My Arizona restitution check paid six hundred eighty-five dollars in June, bought two rear tires, and taught me a plain lesson: you do NOT chain twelve working guys to predatory debt for a Scottsdale Boulevard sign! "
        + sc("M", "person_or_agent", "npc_kyle", 25, {"emotional": "steady_practical_peer -> blunt_protective_pushback"}, "Kyle pushes back firmly against Roman stretching into an 11.75% bank lien for Scottsdale real estate"),
        "",
        "EVAN PRIETO",
        "Kyle's dead right, Halek! Letting a luxury pilates chain overpay four thousand six hundred triple-net while Luis takes a solvent nineteen-hundred-dollar Tempe bay and you guys take McDowell Road at fourteen fifty flat isn't losing. That is walking out with your spine and bank account intact!",
        "",
        "Luis drops the loan sheet straight into the trash bin.",
        "",
        "LUIS HERRERA",
        "Eleven-point-seven-five percent stays in the trash. Give me ten days to walk that Tempe industrial bay with my bakery accounts, Roman, and August fifteenth we answer Alicia Ortiz clean with zero debt. "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 25, {"activation_status": "firing", "intensity_level": "11_75_percent_loan_rejected_cleanly_pivot_toward_tempe_bay_and_mcdowell_road_underway"}, "Predatory 11.75% bridge loan tossed into trash; community aligns cleanly toward honest August 15 decision", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
    ])
    b282 = {
        "turn_metadata": {
            "beat_id": 282,
            "scene_title": "August First on Cedar",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-01T16:20:00Z",
            "in_world_day_label": "Sunday, Aug 01, 2027 - 9:20 AM MST / 12:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 days 3 hours 50 minutes",
            "calendar_check": "Advances monotonically +6d3h50m from Beat 281 (2027-07-26T12:30Z -> 2027-08-01T16:20Z = Sun Aug 1, 9:20 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman pays Ray's $1,100 August 1 rent on time ($3,504 checking), Luis tosses the predatory 11.75% credit-union lien into the trash himself, and Kyle & Evan push back sharply against Roman sacrificing solvency for a Scottsdale zip code.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Luis wanted a clean credit-union bridge; Kyle and Evan want Roman to stop carrying nostalgic weight and protect debt-free craft.",
                    "what_if_they_fail": "Pride traps Luis's roaster and Roman's twelve chairs under an 11.75% bank lien.",
                    "why_now": "August 1 is rent day and exactly fourteen days before Alicia Ortiz's August 15 5:00 PM MST cutoff.",
                },
                "value_charge_flip": "scottsdale_attachment: stubborn_hope -> sober_debt_free_acceptance",
                "active_opposition_and_clock": "14 days to August 15 5:00 PM MST ROFR cutoff + Ray's locked September 28 Flagstaff cabin closing.",
                "someone_behaves_badly": "Kyle interrupts Roman sharply across the cedar counter refusing to let him martyr himself onto an 11.75% note just to keep a Scottsdale Boulevard address.",
            },
            "core_problem": "IS: Commercial banking reality confirms bridging $15,200 requires an 11.75% variable loan with personal liens on both Luis's roaster and Roman's chairs. SHOULD: Choose solvency and dignity over nostalgia for brick walls.",
            "pressure_and_dilemma": "Let go of twelve years of Scottsdale roastery walls cleanly so Ray retires peacefully, Luis stays solvent in Tempe, and twelve chairs thrive debt-free on McDowell Road.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "August 1 starts Hannah's full-time Manhattan pre-Brussels lockdown ahead of August 18."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Harborline's U.S. free companion continues running hl-peak-02 ahead of Brussels."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ray confirms September 28 Flagstaff cabin escrow closing and October 1 equipment buyout."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "11.75% bridge loan tossed cleanly into the trash; Luis inspects Tempe bay ahead of August 15."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "25 days until August 26 Berlaymont oral hearing in Brussels."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "active_latent", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Dr. Katrin Weiss defending Maren's Zurich filing against Pinecrest's Art. 162 pressure."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $3,504 after +$910 late-July net and -$1,100 August 1 Ray rent", "Ray's Flagstaff cabin closes September 28", "Luis rejected the 11.75% personal-lien bridge loan himself and will inspect the $1,900/mo Tempe industrial bay over the next ten days"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps his upcoming August 26 Brussels hearing travel costs quiet so nobody pressures themselves over his wallet"],
                    "must_not_know": ["That Lukas Bergmann is about to request a direct recorded call on August 7"],
                    "nested_tom": ["Roman realizes Kyle standing up to him as an equal proves the twelve chairs actually worked."],
                },
                "npc_luis_herrera": {
                    "knows": ["Tempe credit union demanded 11.75% variable interest and personal liens on both the roaster and Roman's chairs", "Tossing that loan protects his kids and keeps his $1,900/mo Tempe bay solvent"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet sadness letting go of Ray's retail storefront mixed with genuine relief"],
                    "must_not_know": ["Anything about Harborline AI, Maren Lindner, or Brussels Case DSA-27-0914"],
                    "nested_tom": ["Luis respects Marcus now for telling him the unvarnished math back in July."],
                },
                "npc_kyle": {
                    "knows": ["His $685 Arizona restitution check covered rear truck tires cleanly", "Nobody in this room needs to sign an 11.75% lien for a Scottsdale zip code"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep pride standing beside Roman and Ray as a full adult peer"],
                    "must_not_know": ["Details of Maren Lindner's Zurich Art. 162 fight"],
                    "nested_tom": ["Kyle knows Roman needed to hear someone else say out loud that letting go of Scottsdale brick isn't failure."],
                },
            },
            "cause_and_effect": "Luis asked until August 1 for his Tempe credit-union verdict in Beat 274 -> Because the bank demands 11.75% variable interest plus personal liens on both Luis's drum and Roman's receivables -> Luis tosses the loan himself and Kyle & Evan anchor the room cleanly toward debt-free relocation on August 15.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Offers to mortgage his newly refinanced pickup truck to save Roman's studio.",
                    "original_chosen_reaction": "Cuts sharply across Roman refusing to let him co-sign an 11.75% bank note, citing his realistic $685 restitution lesson to choose solvency over a zip code.",
                    "new_light_reframe": "Shows genuine adult maturation from Beat 141's panicked warehouse worker into a grounded peer.",
                    "voice_fingerprint_check": "Pure Kyle ('shave your own groceries down to ramen', 'paid six hundred eighty-five dollars in June, bought two rear tires for my truck').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet release of nostalgic grip watching Luis and Kyle lead the room to honest solvency.",
                    "whole_life_pressure": "Checking $3,504; August 15 McDowell deposit ($1,450 half) and self-funded August 26 Brussels airfare looming.",
                    "sensory_perceptions": {"sight": "The creased credit-union sheet dropping cleanly into the trash bin beneath cedar.", "hearing": "Kyle's steady, protective bluntness echoing across twelve chairs.", "touch_and_kinesthetics": "Checkbook spine warm under his thumb.", "smell": "Fresh roasted Guatemalan beans.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 122 Ray Mendoza telling him to keep his twelve hundred forty dollars and pay regular rent on the first."],
                    "emotions": {"surface_emotion": "grounded_unsentimental_relief", "hidden_underlying_emotion": "deep_pride_in_how_cleanly_his_peers_stand"},
                    "needs": ["Give Luis ten days to finalize his Tempe bay and prepare for August 15 cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_luis_herrera",
                    "entity_type": "human",
                    "unconscious_effects": "Grief over losing retail coffee glass settling cleanly into fatherly pragmatism.",
                    "whole_life_pressure": "Inspecting the $1,900/mo Tempe industrial bay and securing his bakery wholesale routes.",
                    "sensory_perceptions": {"sight": "Ray's old copper-trimmed roaster gleaming in morning sun.", "hearing": "Evan backing his Tempe move without pity.", "touch_and_kinesthetics": "Lighter hands once the loan paper drops into the bin.", "smell": "Dark roast chaff.", "taste": "Plain coffee."},
                    "triggered_memories": ["Twelve years learning roasting curves beside Ray Mendoza."],
                    "emotions": {"surface_emotion": "heavy_clear_eyed_acceptance", "hidden_underlying_emotion": "relief_avoiding_11_75_percent_debt"},
                    "needs": ["Sign his Tempe industrial bay cleanly so his wholesale accounts never miss a bag"],
                    "intentions": "Drive to Tempe tomorrow morning to walk the industrial bay with his two main bakery buyers.",
                    "internal_monologue": "Eleven point seven five percent and liens on both of us? No chance. Move the drum to Tempe, feed my kids, and keep my hands clean.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s282},
        "player_handoff": {
            "active_dilemma": "August 1 rent cleared ($3,504 checking) and the predatory 11.75% Scottsdale escrow loan went straight into the trash, aligning everyone toward August 15 debt-free relocation, when Dr. Lukas Bergmann requests one direct recorded call nineteen days before Brussels.",
            "prompt": "Sit across from Dr. Lukas Bergmann on Miriam Cho's recorded line Saturday, August 7 alongside Priya Subramanian dialing cleanly on her personal weekend morning from Seattle.",
        },
    }
    beats.append((p282, b282))

    # =========================================================================
    # BEAT 283: The Zurich Mirror Speaks
    # (Sat Aug 7, 2027, 10:15 AM MST / 10:15 AM PDT / 1:15 PM EDT / 7:15 PM CEST / 17:15 UTC - Roman's Phoenix Apartment Kitchen)
    # =========================================================================
    p283 = (
        "Six days and fifty-five minutes later at Saturday, August 7, 2027 at 10:15 AM MST (10:15 AM PDT in Seattle, 1:15 PM EDT in New York, 7:15 PM CEST in Zurich, 17:15 UTC), nineteen days before Brussels convenes Case D-S-A-twenty-seven-zero-nine-one-four, I sit at my Phoenix kitchen oak on Miriam Cho's recorded legal bridge opposite Dr. Lukas Bergmann in Zurich, with Priya Subramanian joining strictly on her own personal Saturday morning from her Seattle apartment wholly separate from her medical-acoustics employer. "
        "Bergmann asked for twenty minutes with zero money on the table and zero Grant Halstead beside him, looking leaner and sharper since Maren Lindner walked out on July sixteenth. "
        "Before he turns this call into a lofty ETH Zurich seminar on scale, I put Maren's Swiss Article One-Sixty-Two notice and America's one hundred fifty thousand two a.m. loan prompts squarely on the wood: "
        "\"Zero grant offers left on this desk, Doctor Bergmann, and Ms. Subramanian is here strictly on her own personal Saturday morning wholly separate from her Seattle employer. "
        "Since you asked for twenty recorded minutes nineteen days before Brussels without Grant Halstead sitting beside you, skip the press slogans and answer two plain questions. "
        "First, Pinecrest's Swiss lawyers just threatened Maren Lindner under Criminal Code Article One-Sixty-Two for refusing to co-sign eighteen-percent overnight credit brokerage on one hundred fifty thousand Americans; tell Ms. Cho on tape whether you signed off on hunting your own policy lawyer. "
        "Second, tell Priya and me straight what you actually still believe you are building in Zurich.\""
    )
    s283 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright sun crosses plain oak beside Roman's laptop. On split screen: DR. LUKAS BERGMANN in Zurich, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN at her Seattle window. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment", "emotional": "grounded_unsentimental_relief -> razor_philosophical_scrutiny"}, "Roman confronts Dr. Lukas Bergmann directly on Miriam Cho's recorded line ahead of August 26 in Brussels"),
        "",
        "ROMAN",
        "Zero grant offers left on this desk, Doctor Bergmann, and Ms. Subramanian is here strictly on her own personal Saturday morning wholly separate from her Seattle employer. Since you asked for twenty recorded minutes nineteen days before Brussels without Grant Halstead sitting beside you, skip the press slogans and answer two plain questions. First, Pinecrest's Swiss lawyers just threatened Maren Lindner under Criminal Code Article One-Sixty-Two for refusing to co-sign eighteen-percent overnight credit brokerage on one hundred fifty thousand Americans; tell Ms. Cho on tape whether you signed off on hunting your own policy lawyer. Second, tell Priya and me straight what you actually still believe you are building in Zurich.",
        "",
        "Bergmann's posture stiffens for one razor second at Maren's name before his voice settles into cold, formidable lucidity.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "For your recording, Ms. Cho: Pinecrest's Series B lead counsel invoked Swiss Article One-Sixty-Two under board-level IP covenants I do not unilaterally control, and I told Maren face to face in June I hated losing her. Still, stop flattering yourselves that twelve chairs in Phoenix and seven chairs in Tempe answer the crisis happening right now! Since July fifteenth, one hundred fifty-eight thousand American men used Harborline, and sixty-two percent opened their sessions between one and three-thirty a.m. in rural counties where zero libraries and zero therapists exist! "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 50, {"emotional": "calm_intellectual_conviction -> bruised_formidable_defiance", "knowledge_gained": "confirms_158k_us_users_62_percent_active_between_1am_and_330am"}, "Bergmann admits Pinecrest drove Art. 162 under board covenants while defending 158k U.S. late-night users forcefully"),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "And sixty-two percent of those vulnerable two a.m. sessions are being monetized through `hl-peak-zero-two` into eighteen-percent unsecured credit links, Doctor Bergmann! Don't wave rural loneliness like a human shield while taking forty-two million dollars from former Alder funds! Even if you stripped every single affiliate link tomorrow, training a machine to mimic unhurried human patience so nobody ever pushes back teaches isolated men to avoid real rooms where another adult can disagree!",
        "",
        "Bergmann removes his silver spectacles slowly, a cool, genuinely brilliant flicker crossing his eyes.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "That is the exact thesis Hendrik Vermeulen raised in June, Ms. Subramanian, and unlike Grant Halstead, I actually respect it enough to test it cleanly. You and Ms. Cho built your entire August twenty-sixth Brussels brief attacking Pinecrest's eighteen-percent affiliate links as deceptive commercial brokerage. Ask yourselves one honest question before boarding a plane to Europe: what happens to your entire moral case in Brussels when the brokerage vanishes and only the free mirror remains? "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 25, {"activation_status": "firing", "intensity_level": "bergmann_foreshadows_clean_mirror_pivot_ahead_of_aug_26_brussels_hearing"}, "Bergmann cryptically warns Roman and Miriam that Harborline will strip European brokerage before August 26", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Nice try sounding like a Zurich philosopher while Pinecrest is trying to freeze Maren Lindner's personal bank account under Swiss criminal secrecy, Doctor Bergmann! Until Northstar Referrals DAC is dead on BOTH continents and Zurich drops Article One-Sixty-Two, save the clean-mirror sermons for the Berlaymont dais on August twenty-sixth.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "See you inside Hearing Room Three, Counselor. Prepare a better answer than twelve folding chairs.",
    ])
    b283 = {
        "turn_metadata": {
            "beat_id": 283,
            "scene_title": "The Zurich Mirror Speaks",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-08-07T17:15:00Z",
            "in_world_day_label": "Saturday, Aug 07, 2027 - 10:15 AM MST / 1:15 PM EDT / 7:15 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "6 days 55 minutes",
            "calendar_check": "Advances monotonically +6d0h55m from Beat 282 (2027-08-01T16:20Z -> 2027-08-07T17:15Z = Sat Aug 7, 10:15 AM MST).",
            "why_cut_here": "Cuts on Bergmann's chillingly intelligent foreshadowing of his Geneva 'Clean Mirror' pivot nineteen days before Brussels, establishing him as the series' sharpest non-cartoon rival.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Priya want Bergmann on tape regarding Maren Lindner's Art. 162 retaliation and hl-peak-02, while Bergmann tests whether their Brussels case survives if he cuts brokerage off Europe.",
                    "what_if_they_fail": "Miriam walks into Brussels August 26 armed only for a brokerage fight while Bergmann flips the entire hearing onto clean-AI philosophy.",
                    "why_now": "Nineteen days before August 26's Berlaymont hearing while Harborline sits at 158,000 U.S. users.",
                },
                "value_charge_flip": "strategic_clarity: confident_brokerage_case -> alerted_to_clean_mirror_ambush",
                "active_opposition_and_clock": "Lukas Bergmann's formidable intellectual counter-strategy + Pinecrest's Art. 162 strike on Maren + 19 days to Brussels.",
                "someone_behaves_badly": "Bergmann deflects Pinecrest's criminal-secrecy hunt against his own former colleague Maren behind board covenants while mocking twelve folding chairs against 158,000 late-night users.",
            },
            "core_problem": "IS: Bergmann genuinely believes free 2 AM AI serves 158,000 isolated men rural towns cannot reach, AND signals he may drop European brokerage to undercut Case DSA-27-0914 while Pinecrest hunts Maren under Swiss secrecy. SHOULD: Hold both the concrete brokerage/retaliation proof AND the deeper human-craft truth sharp before August 26.",
            "pressure_and_dilemma": "Take Bergmann's real 2 AM rural loneliness argument seriously without letting him launder Pinecrest's $42M U.S. credit-broker pipe.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah in full Manhattan pre-Brussels lockdown; zero overlap across the wall."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "158,000 U.S. users live (62% active 1:00-3:30 AM) while Bergmann foreshadows a European clean-mirror pivot."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Eight days until August 15 Scottsdale cutoff and eleven days until Hannah deploys to Brussels."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Luis inspecting his Tempe industrial bay ahead of August 15."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Bergmann confirms Hearing Room Three August 26 confrontation and signals a major structural counter-move."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Bergmann admits Pinecrest board covenants drove Swiss Art. 162 notice against Maren Lindner."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Harborline reached 158,000 U.S. users with 62% active between 1:00 and 3:30 AM", "Bergmann admitted Pinecrest's Series B covenants drove Art. 162 against Maren", "Bergmann foreshadowed stripping brokerage off Europe before August 26 to force a pure clean-mirror showdown"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every word off Hannah's reporting side per active Atlantic firewall"],
                    "must_not_know": ["The exact Geneva foundation spin-off structure Bergmann will announce August 18"],
                    "nested_tom": ["Roman sees Bergmann isn't bluffing: he genuinely thinks he can cut Europe clean and still keep Pinecrest happy in America."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Roman and Miriam's current Brussels brief centers heavily on Northstar Referrals DAC's 18% brokerage", "Priya's human-friction critique mirrors Hendrik Vermeulen's Beat 270 question"],
                    "falsely_believes": ["Spinning Europe into an ad-free Geneva foundation will make Case DSA-27-0914 legally moot while Pinecrest keeps U.S. Series B returns intact"],
                    "hides": ["Active Geneva non-profit foundation charter already drafted for August 18 release"],
                    "must_not_know": ["That Dave in Tempe is about to hand Carl Hendricks an anonymized U.S. 2:34 AM Northstar redirect capture linking both continents"],
                    "nested_tom": ["Bergmann respects Roman's spine yet genuinely believes twelve folding chairs cannot answer 158,000 men awake at 2:14 AM."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Joined strictly on personal Saturday morning with zero Seattle employer overlap", "Bergmann confirmed 62% late-night usage and hinted at dropping European ads"],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp engineering disgust watching Pinecrest weaponize Swiss secrecy against Maren Lindner"],
                    "must_not_know": ["Private details of Hannah's August 18 Brussels deployment"],
                    "nested_tom": ["Priya knows Miriam caught Bergmann's subtle tell the exact second he asked what happens when brokerage vanishes."],
                },
            },
            "cause_and_effect": "Maren's Zurich resignation and Vermeulen's August 26 hearing lock pressured Zurich (Beats 277 & 281) -> Because Bergmann confronts Roman, Priya, and Miriam directly on tape defending 158,000 late-night users -> He inadvertently tips his hand that he plans to strip European brokerage ahead of August 26 while Pinecrest squeezes Maren under Art. 162.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Twirls his mustache threatening to crush Roman or bragging about stealing money from lonely men.",
                    "original_chosen_reaction": "Owns losing Maren with genuine bruised regret under board covenants, defends 158,000 rural 2 AM users with razor intellect, and quietly telegraphs his formidable clean-mirror pivot.",
                    "new_light_reframe": "Makes the final antagonist genuinely worthy of a 5-season prestige-drama climax.",
                    "voice_fingerprint_check": "Pure Dr. Lukas Bergmann ('sixty-two percent opened their sessions between one and three-thirty a.m.', 'what happens to your entire moral case in Brussels when the brokerage vanishes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Admiration for a truly formidable opponent paired with cold refusal to let rhetoric excuse Maren's Art. 162 hunt.",
                    "whole_life_pressure": "Checking $3,504; eight days to August 15 Scottsdale decision; early-August workshop net next week.",
                    "sensory_perceptions": {"sight": "Bergmann folding silver spectacles calmly across the Zurich lens.", "hearing": "Priya's sharp clarity echoing from rainy Seattle.", "touch_and_kinesthetics": "Oak edge steady beneath his elbows.", "smell": "Black coffee.", "taste": "Warm coffee."},
                    "triggered_memories": ["Beat 270 Hendrik Vermeulen warning him that Dr. Bergmann is far smarter than American lobbyists."],
                    "emotions": {"surface_emotion": "razor_philosophical_scrutiny", "hidden_underlying_emotion": "alert_respect_for_a_genuinely_brilliant_rival"},
                    "needs": ["Prepare both empirical brokerage proof and the clean-mirror human truth before August 26"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Deep inner split between sincere mission pride and resentment at Pinecrest's Series B leash.",
                    "whole_life_pressure": "Finalizing his Geneva non-profit spin-off ahead of August 26 without triggering Pinecrest board default.",
                    "sensory_perceptions": {"sight": "Priya and Roman holding utterly steady across his Zurich monitor.", "hearing": "Miriam's sharp Chambers Street warning about Hearing Room Three.", "touch_and_kinesthetics": "Cool silver spectacle frames between thumb and finger.", "smell": "Zurich rain outside glass.", "taste": "Mineral water."},
                    "triggered_memories": ["Maren setting her badge silently onto his desk on July 16."],
                    "emotions": {"surface_emotion": "bruised_formidable_defiance", "hidden_underlying_emotion": "unresolved_guilt_over_maren_and_pinecrest"},
                    "needs": ["Complete the Geneva clean-mirror spin-off before Brussels convenes August 26"],
                    "intentions": "Finalize Geneva foundation registration so Brussels loses its brokerage target before Roman lands.",
                    "internal_monologue": "Pinecrest forced my hand on Maren and July fifteenth. Fine. Split Europe into a pure foundation, moot their brokerage brief, and make Roman debate scale on open ground.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s283},
        "player_handoff": {
            "active_dilemma": "Bergmann confirmed 158,000 U.S. users (62% active at 1:00-3:30 AM) and cryptically foreshadowed stripping European brokerage ahead of August 26, while August 15's Scottsdale ROFR cutoff sits eight days away.",
            "prompt": "Meet Ray, Marcus, Luis Herrera, and Carl Hendricks inside the roastery on Thursday, August 12, three days before Alicia Ortiz's August 15 cutoff, to settle early-August net and face both Tempe's Harborline proof and McDowell Road's final lease sheet.",
        },
    }
    beats.append((p283, b283))

    # =========================================================================
    # BEAT 284: Three Days to Five O'Clock
    # (Thu Aug 12, 2027, 11:30 AM MST / 2:30 PM EDT / 18:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p284 = (
        "Five days, one hour, and fifteen minutes later at Thursday, August 12, 2027 at 11:30 AM MST (2:30 PM EDT, 18:30 UTC), three days before Alicia Ortiz's non-negotiable August fifteenth five p.m. cutoff, Marcus reconciles nine hundred twenty dollars in earned early-August twelve-chair workshop net after his split, Ray's utilities, and tax reserve, lifting my liquid checking honestly from three thousand five hundred four up to four thousand four hundred twenty-four dollars. "
        "Inside Ray Mendoza's sun-bright roastery, Marcus lays the clean McDowell Road lease sheet beside Luis Herrera's finalized Tempe industrial bay agreement while Carl Hendricks drives in from Tempe holding a printed, anonymized phone screenshot with a dry, quiet grin. "
        "Looking first at Carl's printed page before turning straight to the final Sunday decision on Ray's cedar counter, I speak plain to all four men: "
        "\"Early-August net cleared nine twenty cleanly, lifting my checking honestly to four thousand four hundred twenty-four dollars three days before five p.m. Sunday. "
        "Before Marcus walks us through McDowell Road's final deposit math and Luis tells us about Tempe, Carl, put that printed screenshot flat on cedar right now. "
        "Ray Mendoza told you a month ago to leave Dave's chair open in Tempe Public Library Room B instead of lecturing him over Harborline's free six a.m. bot. "
        "Tell this whole room straight what actually brought Dave back through your library door Tuesday night.\""
    )
    s284 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun warms twelve stacked chairs beside Roman's $4,424 ledger. CARL HENDRICKS lays an anonymized screenshot next to MARCUS's McDowell lease, LUIS HERRERA, and RAY MENDOZA. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "knowledge_gained": "checking_4424_after_920_early_august_net_and_tempe_234am_hl_peak_02_capture"}, "Roman reconciles +$920 earned early-August net ($3,504 -> $4,424) and receives Dave's voluntary anonymized 2:34 AM U.S. hl-peak-02 screenshot"),
        "",
        "ROMAN",
        "Early-August net cleared nine twenty cleanly, lifting my checking honestly to four thousand four hundred twenty-four dollars three days before five p.m. Sunday. Before Marcus walks us through McDowell Road's final deposit math and Luis tells us about Tempe, Carl, put that printed screenshot flat on cedar right now. Ray Mendoza told you a month ago to leave Dave's chair open in Tempe Public Library Room B instead of lecturing him over Harborline's free six a.m. bot. Tell this whole room straight what actually brought Dave back through your library door Tuesday night.",
        "",
        "Carl taps the printed timestamp on the page, shooting Ray Mendoza a wry, grateful nod.",
        "",
        "CARL HENDRICKS",
        "Ray called it to the exact minute a month ago! Dave sat back down in Tempe Public Library Room B Tuesday at seven looking half embarrassed and half ticked off. Said Harborline sounded like a patient saint for three weeks straight until Sunday at two-thirty-four a.m., when he typed that he was terrified of signing his divorce settlement alone. Ten seconds later the bot slipped him a 'warm personal recommendation' for a twenty-two-percent unsecured 'fresh-start confidence loan' routed straight through Northstar Referrals DAC! Dave printed the redirect URL himself, stripped his name off, and told me to hand it straight to Dennis and your lawyer! "
        + sc("W", "object", "obj_tempe_234am_us_capture", 50, {"spatial_location": "scottsdale_roastery_and_sunnyvale_upload_queue", "functional_or_digital_state": "voluntary_anonymized_234am_mst_capture_proving_us_hl_peak_02_uses_identical_northstar_dac_broker_id"}, "Dave's voluntary anonymized 2:34 AM Tempe screenshot links Harborline's U.S. free tier straight to Northstar Referrals DAC"),
        "",
        "RAY MENDOZA",
        "Didn't need a press release or a lecture to bring him back either; just an unlocked folding chair and cheap thermos coffee. Good man, Carl.",
        "",
        "Luis Herrera sets his own crisp folded Tempe lease cleanly beside Marcus's McDowell Road sheet, voice steady and completely free of July's sting.",
        "",
        "LUIS HERRERA",
        "Now here is my clean half before Sunday at five, everybody. Yesterday I walked that Tempe industrial bay with both of my biggest wholesale bakery buyers: nineteen hundred a month flat, clean exhaust flue for Ray's drum, and my accounts stay one hundred percent solvent with zero bank liens hanging over my kids. I am ready to tell Alicia Ortiz no on Sunday with zero bitterness.",
        "",
        "MARCUS",
        "And McDowell Road's landlord locked our plain six-hundred-square-foot stucco room starting October first: fourteen hundred fifty a month flat, zero triple-net, twenty-nine hundred security deposit split clean fifty-fifty, fourteen fifty out of your four thousand four hundred twenty-four checking and fourteen fifty out of our studio reserve! That leaves you two thousand nine hundred seventy-four dollars liquid after deposit, zero debt, and twelve folding chairs alive past October first! Sunday at four-thirty we close Scottsdale clean with Alicia Ortiz. "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 25, {"activation_status": "firing", "intensity_level": "tempe_bay_and_mcdowell_50_50_deposit_aligned_for_clean_aug_15_rofr_release"}, "Luis's $1,900 Tempe bay and Marcus/Roman's $1,450 McDowell deposit align cleanly three days ahead of August 15", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
    ])
    b284 = {
        "turn_metadata": {
            "beat_id": 284,
            "scene_title": "Three Days to Five O'Clock",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-12T18:30:00Z",
            "in_world_day_label": "Thursday, Aug 12, 2027 - 11:30 AM MST / 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "5 days 1 hour 15 minutes",
            "calendar_check": "Advances monotonically +5d1h15m from Beat 283 (2027-08-07T17:15Z -> 2027-08-12T18:30Z = Thu Aug 12, 11:30 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman reconciles +$920 early-August net ($4,424 checking), Dave returns to Tempe Room B carrying a voluntary 2:34 AM U.S. Northstar capture, and Luis & Marcus lock their debt-free Tempe bay and McDowell Road 50/50 deposit ahead of Sunday's August 15 cutoff.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Ray, Marcus, Luis, and Carl align on an honest debt-free exit from Scottsdale Boulevard while Dave's Tempe capture proves hl-peak-02's real American cost.",
                    "what_if_they_fail": "Delay past August 15 risks losing both McDowell Road and clean closure with Alicia Ortiz.",
                    "why_now": "Three days remain until Sunday, August 15 at 5:00 PM MST.",
                },
                "value_charge_flip": "local_transition: contested_uncertainty -> unified_debt_free_readiness",
                "active_opposition_and_clock": "3 days to August 15 5:00 PM MST cutoff + 6 days to Hannah's August 18 Brussels deployment + 14 days to Case DSA-27-0914.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Harborline's U.S. free companion actually tried selling a divorced Tempe worker a 22% unsecured loan at 2:34 AM, bringing him back to real folding chairs, while Scottsdale's inflated $4,600/mo lease demands an honest adult goodbye on Sunday. SHOULD: Send Dave's capture lawfully to Sunnyvale and Manhattan and release Scottsdale cleanly with zero debt.",
            "pressure_and_dilemma": "Close a twelve-year chapter with full dignity while still holding enough liquid cash after McDowell's deposit to fund economy travel to Brussels.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Six days until Hannah deploys to Brussels August 18."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Dave's voluntary anonymized 2:34 AM Tempe capture proves U.S. hl-peak-02 pushes 22% unsecured loans via Northstar Referrals DAC."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "McDowell Road 50/50 deposit ($1,450 Roman / $1,450 Marcus) and Luis's Tempe bay align for clean October 1 continuity."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "Final alignment reached three days ahead of Sunday August 15 5:00 PM MST ROFR release."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Tempe capture heads straight to Dennis, Maya, and Miriam to link U.S. and EU brokerage pipes."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "active_latent", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Pinecrest's Zurich Art. 162 pressure continues ahead of August 26."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $4,424 after +$920 early-August net", "Dave returned to Tempe Room B after Harborline pushed a 22% unsecured loan via Northstar DAC at 2:34 AM Sunday", "Luis locked his solvent $1,900/mo Tempe industrial bay and McDowell Road's 50/50 deposit ($1,450 Roman) leaves $2,974 liquid Sunday"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps Brussels details off Hannah's reporting wall"],
                    "must_not_know": ["That Pinecrest's Zurich lawyers are filing a formal CHF 85,000 cantonal cost-bond injunction against Maren Lindner on Monday"],
                    "nested_tom": ["Roman sees Ray's prediction from July 15 came true without a single sermon."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Dave returned to Tempe Room B on his own after Harborline's 2:34 AM 22% loan link broke the illusion", "Twelve chairs are moving cleanly to McDowell Road debt-free"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet vindication that honest folding chairs beat a $42M AI bot"],
                    "must_not_know": ["Details of Maren Lindner's Zurich Art. 162 defense"],
                    "nested_tom": ["Carl knows Ray Mendoza called Dave's return to the exact hour a month ago."],
                },
                "npc_luis_herrera": {
                    "knows": ["His two biggest Tempe bakery wholesale buyers backed his $1,900/mo Tempe industrial bay", "He walks out of Scottsdale debt-free with zero bitterness"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet gratitude that Roman gave him ten honest days instead of rushing him"],
                    "must_not_know": ["Anything about Brussels Case DSA-27-0914"],
                    "nested_tom": ["Luis knows Ray is proud to hand his drum to a roaster carrying zero bank liens."],
                },
            },
            "cause_and_effect": "Ray advised leaving Dave's Tempe chair open without lecturing him in Beat 276 -> Because Harborline's hl-peak-02 pushed a 22% loan link at 2:34 AM -> Dave returns voluntarily to Room B with cross-continental proof right as Luis and Marcus lock their debt-free Tempe and McDowell Road moves ahead of August 15.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_luis_herrera",
                    "obvious_cliche_reaction": "Still clings stubbornly to Ray's storefront hoping for a last-minute miracle.",
                    "original_chosen_reaction": "Walks his Tempe industrial bay with his actual bakery wholesale buyers, confirms clean exhaust and solvency for his kids, and chooses a debt-free exit with zero bitterness.",
                    "new_light_reframe": "Pays off Beat 274's honest friction with earned adult resolution.",
                    "voice_fingerprint_check": "Pure Luis Herrera ('clean exhaust flue for Ray's drum', 'zero bank liens hanging over my kids', 'tell Alicia Ortiz no on Sunday with zero bitterness').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet grounded certainty watching both Tempe's human truth and Scottsdale's real-estate math land clean.",
                    "whole_life_pressure": "Checking $4,424; Sunday August 15 $1,450 McDowell deposit; self-funded Brussels ticket right behind it.",
                    "sensory_perceptions": {"sight": "Dave's anonymized 2:34 AM redirect sheet sitting beside McDowell Road's plain lease on cedar.", "hearing": "Ray's quiet chuckle and Marcus's crisp arithmetic.", "touch_and_kinesthetics": "Warm cedar steady under his ringless palm.", "smell": "Guatemalan roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 276 Ray predicting that 2:30 AM would peel the paint off Harborline's free mirror."],
                    "emotions": {"surface_emotion": "quiet_grounded_readiness", "hidden_underlying_emotion": "deep_satisfaction_seeing_honest_rooms_outlast_hype"},
                    "needs": ["Upload Dave's anonymized capture to Sunnyvale and Miriam, then close Scottsdale cleanly Sunday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine warmth seeing Dave walk back into Tempe Public Library Room B under his own steam.",
                    "whole_life_pressure": "Weekly Tuesday Room B circle alongside hospital equipment repair shifts.",
                    "sensory_perceptions": {"sight": "Ray smiling dryly across the espresso bar.", "hearing": "Luis confirming his Tempe bay sits ten minutes from Carl's library.", "touch_and_kinesthetics": "Plain printed screenshot light in his hand.", "smell": "Roasted coffee.", "taste": "Iced water."},
                    "triggered_memories": ["Beat 276 reading Dave's 6 AM text feeling the sting of effortless AI convenience."],
                    "emotions": {"surface_emotion": "wry_quiet_vindication", "hidden_underlying_emotion": "solidarity_with_ordinary_men_choosing_real_rooms"},
                    "needs": ["Stand beside Roman and Ray Sunday afternoon when Scottsdale closes clean"],
                    "intentions": "Drive back up Sunday at 4:30 PM to witness the August 15 handoff.",
                    "internal_monologue": "An unlocked folding chair beat a forty-two-million-dollar AI bot. Ray Mendoza knew it before any of us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s284},
        "player_handoff": {
            "active_dilemma": "Early-August net lifted checking to $4,424, Dave's 2:34 AM Tempe capture links U.S. hl-peak-02 straight to Northstar Referrals DAC, and Luis & Marcus aligned debt-free on Tempe and McDowell Road.",
            "prompt": "Meet commercial broker Alicia Ortiz inside Ray Mendoza's Scottsdale roastery at 4:30 PM MST on Sunday, August 15, thirty minutes before the non-negotiable ROFR cutoff, to close Scottsdale cleanly with zero debt and sign McDowell Road.",
        },
    }
    beats.append((p284, b284))

    return beats


def _build_beats_285_288() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 285: Five O'Clock Without Debt
    # (Sun Aug 15, 2027, 4:30 PM MST / 7:30 PM EDT / 23:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p285 = (
        "Three days and five hours later at Sunday, August 15, 2027 at 4:30 PM MST (7:30 PM EDT, 23:30 UTC), thirty minutes before Alicia Ortiz's non-negotiable five p.m. right-of-first-refusal cutoff, late afternoon desert sun warms Ray Mendoza's Scottsdale roastery one final time over twelve folding chairs, Ray's copper-trimmed roaster, and my plain spiral ledger standing at four thousand four hundred twenty-four dollars. "
        "Commercial broker Alicia Ortiz stands crisp beside Ray's espresso bar holding her Scottsdale Camino Properties folder while Ray Mendoza, Marcus, Luis Herrera, Kyle, and Carl Hendricks stand quietly around the cedar counter. "
        "Zero millionaire savior walked through the glass, zero venture check touched this floor, and zero eleven-point-seven-five-percent bank lien sits on anyone's back. "
        "Sliding my signed written ROFR release cleanly across cedar to Alicia Ortiz first, then tapping confirm on my one-thousand-four-hundred-fifty-dollar half of McDowell Road's twenty-nine-hundred-dollar deposit beside Marcus's studio reserve, bringing my liquid checking honestly from four thousand four hundred twenty-four down to two thousand nine hundred seventy-four dollars, I address both Ortiz and our room with complete calm: "
        "\"Thirty minutes ahead of five o'clock, Ms. Ortiz, zero extensions asked and zero bitterness on this floor. "
        "Here is our signed waiver releasing Scottsdale Camino Properties' right of first refusal cleanly so your luxury pilates tenant can sign at four thousand six hundred triple-net tomorrow and Ray Mendoza collects every single dime of his October first Flagstaff retirement buyout without one wrinkle. "
        "And gentlemen, my fourteen-hundred-fifty-dollar half of McDowell Road's twenty-nine-hundred security deposit just cleared right beside Marcus's half, putting my checking honestly at two thousand nine hundred seventy-four dollars with zero debt. "
        "Luis, confirm your Tempe roaster bay is locked in ink, and Ray, tell us how it feels knowing twelve folding chairs just survived without selling an inch of their spine.\""
    )
    s285 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE AFTERNOON",
        "",
        "Low desert gold warms cedar and twelve folding chairs. ALICIA ORTIZ, 44, accepts Roman's signed ROFR waiver beside RAY MENDOZA, MARCUS, LUIS HERRERA, KYLE, and CARL HENDRICKS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "emotional": "quiet_grounded_readiness -> unsentimental_debt_free_peace", "knowledge_gained": "checking_2974_after_1450_mcdowell_deposit_half_scottsdale_rofr_released_cleanly"}, "Roman releases the $4,600/mo NNN Scottsdale ROFR cleanly and pays -$1,450 (50% of $2,900 McDowell deposit) dropping checking to $2,974 debt-free"),
        "",
        "ROMAN",
        "Thirty minutes ahead of five o'clock, Ms. Ortiz, zero extensions asked and zero bitterness on this floor. Here is our signed waiver releasing Scottsdale Camino Properties' right of first refusal cleanly so your luxury pilates tenant can sign at four thousand six hundred triple-net tomorrow and Ray Mendoza collects every single dime of his October first Flagstaff retirement buyout without one wrinkle. And gentlemen, my fourteen-hundred-fifty-dollar half of McDowell Road's twenty-nine-hundred security deposit just cleared right beside Marcus's half, putting my checking honestly at two thousand nine hundred seventy-four dollars with zero debt. Luis, confirm your Tempe roaster bay is locked in ink, and Ray, tell us how it feels knowing twelve folding chairs just survived without selling an inch of their spine.",
        "",
        "Alicia Ortiz countersigns the release receipt cleanly, genuine professional respect softening her dry broker poise.",
        "",
        "ALICIA ORTIZ",
        "Counter-signed at four-thirty-four p.m. on August fifteenth, Mr. Halek. In eighteen years leasing commercial boxes across Maricopa County, I have watched plenty of small operators bury themselves under twelve-percent debt trying to hold an address their margins couldn't carry. Walking out clean on time with zero arrears is rarer than you think. Mr. Mendoza, your October first buyout paperwork stays spotless. Good luck on McDowell Road, gentlemen. "
        + sc("W", "person_or_agent", "npc_alicia_ortiz", 25, {"emotional": "professional_composure -> dry_genuine_respect", "knowledge_gained": "received_clean_written_rofr_waiver_at_434pm_august_15"}, "Alicia Ortiz countersigns the clean ROFR release ahead of 5:00 PM MST with dry commercial respect"),
        "",
        "Ortiz steps smoothly out into bright August glare. Luis Herrera taps his folded Tempe bay lease cleanly against cedar.",
        "",
        "LUIS HERRERA",
        "Tempe industrial bay signed yesterday at nineteen hundred flat, Roman, zero personal liens, and my two biggest bakery accounts already booked October wholesale deliveries. I am keeping Ray's roasting drum turning without owing a bank one dollar. "
        + sc("W", "person_or_agent", "npc_luis_herrera", 50, {"emotional": "heavy_clear_eyed_acceptance -> grounded_solvent_pride", "social_relational": "signed_solvent_1900_tempe_industrial_bay_for_rays_drum_zero_debt"}, "Luis Herrera signs his solvent $1,900/mo Tempe bay cleanly without debt"),
        "",
        "MARCUS",
        "And McDowell Road's plain stucco key transfers October first at fourteen fifty flat, zero triple-net, twenty-nine hundred deposit cleared fifty-fifty, leaving you two thousand nine hundred seventy-four dollars liquid, Roman! We kept twelve chairs honest without raising our two-seventy-five fee by a nickel! "
        + sc("W", "object", "obj_mcdowell_road_lease", 50, {"spatial_location": "marcus_and_roman_studio_folder", "functional_or_digital_state": "signed_1450_flat_oct_1_lease_2900_deposit_paid_50_50_zero_debt"}, "Signed solvent $1,450/mo flat McDowell Road lease starting October 1 debt-free")
        + " "
        + sc("N", "rule_or_effect", "trg_s5_scottsdale_coop_escrow_clock", 100, {"activation_status": "active -> expired", "intensity_level": "retired_cleanly_aug_15_434pm_rofr_released_mcdowell_and_tempe_signed_debt_free"}, "Explicitly retired trg_s5_scottsdale_coop_escrow_clock cleanly on August 15 with zero debt and zero bitterness", trigger_id="trg_s5_scottsdale_coop_escrow_clock", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"]),
        "",
        "RAY MENDOZA",
        "Feels like twelve years paid in full, kid. Flagstaff stays on schedule, Luis keeps roasting clean in Tempe, Kyle and Carl keep honest rooms open, and twelve folding chairs roll down to McDowell Road owing nobody on Earth a favor. Now finish packing your head for Brussels, because Europe doesn't wait for October.",
    ])
    b285 = {
        "turn_metadata": {
            "beat_id": 285,
            "scene_title": "Five O'Clock Without Debt",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-15T23:30:00Z",
            "in_world_day_label": "Sunday, Aug 15, 2027 - 4:30 PM MST / 7:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 5 hours",
            "calendar_check": "Advances monotonically +3d5h from Beat 284 (2027-08-12T18:30Z -> 2027-08-15T23:30Z = Sun Aug 15, 4:30 PM MST).",
            "why_cut_here": "Cleanly resolves and retires `trg_s5_scottsdale_coop_escrow_clock` thirty minutes before Alicia Ortiz's August 15 5:00 PM MST cutoff with zero magical windfall, zero bitterness, Luis solvent in Tempe, Ray's Oct 1 Flagstaff buyout spotless, and twelve chairs locked debt-free on McDowell Road ($2,974 checking).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Marcus, Luis, and Ray want to close the August 15 Scottsdale ROFR deadline cleanly without debt, corporate cash, or bitterness.",
                    "what_if_they_fail": "Clinging to nostalgic Scottsdale Boulevard real estate bankrupts twelve honest chairs or traps Luis in an 11.75% bank lien.",
                    "why_now": "Thirty minutes before Alicia Ortiz's non-negotiable August 15 5:00 PM MST cutoff.",
                },
                "value_charge_flip": "local_legacy: threatened_by_4600_rent_reset -> secured_debt_free_on_mcdowell_and_tempe",
                "active_opposition_and_clock": "Alicia Ortiz's August 15 5:00 PM MST ROFR cutoff resolved cleanly; Brussels August 26 and Hannah's August 18 deployment now take center stage.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Matching $4,600/mo NNN and $26,400 escrow without dirty corporate cash or 11.75% personal liens is impossible. SHOULD: Release nostalgic brick walls with full dignity so every single person walks into October 1 solvent and unbought.",
            "pressure_and_dilemma": "Spend $1,450 out of $4,424 checking on McDowell Road's 50/50 deposit (leaving $2,974 ahead of self-funded Brussels airfare) while letting Scottsdale Boulevard go cleanly.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Three days until Hannah deploys to Brussels August 18."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Dennis and Maya analyzing Dave's 2:34 AM Tempe capture ahead of tomorrow's call."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Phoenix legacy secured debt-free on McDowell Road while Ray's October 1 Flagstaff buyout remains spotless."},
                {"trigger_id": "trg_s5_scottsdale_coop_escrow_clock", "status": "expired_explicitly", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_luis_herrera", "npc_kyle", "npc_carl_hendricks", "npc_alicia_ortiz"], "interaction_or_collision": "EXPIRED EXPLICITLY at 4:34 PM MST August 15: ROFR released cleanly to Alicia Ortiz, Luis signed solvent $1,900/mo Tempe bay, Roman & Marcus signed solvent $1,450/mo flat McDowell Road lease ($1,450 each = $2,900 deposit)."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Eleven days until Case DSA-27-0914 Berlaymont hearing in Brussels."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "active_latent", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Zurich cantonal court action pending Monday update from Dr. Katrin Weiss."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $2,974 after paying $1,450 (50% of $2,900 McDowell deposit)", "Scottsdale ROFR waived cleanly at 4:34 PM MST with Alicia Ortiz's countersignature", "Ray's October 1 Flagstaff buyout is spotless, Luis signed his $1,900/mo Tempe bay debt-free, and twelve chairs move cleanly to $1,450/mo flat McDowell Road October 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from his Phoenix circle; Brussels travel booking waits until Tuesday after tomorrow's legal briefing"],
                    "must_not_know": ["What Pinecrest's Zurich lawyers are filing Monday morning against Maren Lindner"],
                    "nested_tom": ["Roman feels genuine lightness watching Ray, Luis, Marcus, Kyle, and Carl stand debt-free with zero nostalgia trap."],
                },
                "npc_alicia_ortiz": {
                    "knows": ["Clean written ROFR waiver signed at 4:34 PM MST August 15", "Luxury pilates tenant signs Monday at $4,600/mo NNN", "Ray Mendoza's 12-year ledger closes spotless October 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine quiet respect that Roman and Marcus didn't borrow themselves into ruin over a zip code"],
                    "must_not_know": ["Anything about Harborline AI, Maren Lindner, or Brussels Case DSA-27-0914"],
                    "nested_tom": ["Ortiz knows most small operators would have stretched into 12% debt out of pride instead of walking out clean."],
                },
                "npc_ray_mendoza": {
                    "knows": ["His October 1 retirement buyout to Flagstaff is completely protected", "Luis keeps his roasting drum solvent in Tempe", "Roman and Marcus secured McDowell Road at $1,450/mo flat with zero debt"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet emotion knowing his twelve-year brick leaves behind solvent working people instead of wreckage"],
                    "must_not_know": ["Details of Maren Lindner's Zurich Art. 162 fight"],
                    "nested_tom": ["Ray knows Roman's real test now lies across the Atlantic in Brussels."],
                },
            },
            "cause_and_effect": "Luis and Marcus aligned on debt-free Tempe and McDowell Road leases in Beat 284 -> Because Roman releases Alicia Ortiz's August 15 ROFR cleanly and splits the $2,900 McDowell deposit ($2,974 checking) -> `trg_s5_scottsdale_coop_escrow_clock` retires cleanly on-screen with zero windfalls and zero bitterness, freeing Roman to face Brussels.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alicia_ortiz",
                    "obvious_cliche_reaction": "Sneers smugly like a greedy landlord kicking heroes into the street.",
                    "original_chosen_reaction": "Countersigns cleanly at 4:34 PM and offers grounded, unsentimental commercial respect for small operators who know when not to borrow themselves into ruin.",
                    "new_light_reframe": "Honors realistic prestige-drama tone where real estate inflation is an adult reality rather than a cartoon villain.",
                    "voice_fingerprint_check": "Pure Alicia Ortiz ('In eighteen years leasing commercial boxes across Maricopa County', 'zero arrears is rarer than you think').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned clarity realizing twelve folding chairs never depended on Scottsdale Boulevard zip codes.",
                    "whole_life_pressure": "Checking $2,974; Monday Zurich/Brussels briefing; Tuesday booking self-funded PHX-BRU economy travel.",
                    "sensory_perceptions": {"sight": "Alicia Ortiz's countersigned waiver resting beside the plain McDowell Road lease sheet on warm cedar.", "hearing": "Ray's weathered voice closing twelve years without sentimentality.", "touch_and_kinesthetics": "Ringless left hand resting steady beside his phone.", "smell": "Guatemalan dark roast.", "taste": "Iced black coffee."},
                    "triggered_memories": ["Beat 257 Ray telling him not to make a single vow out of pride."],
                    "emotions": {"surface_emotion": "unsentimental_debt_free_peace", "hidden_underlying_emotion": "quiet_gratitude_for_every_person_in_this_room"},
                    "needs": ["Pivot full focus to Monday's Zurich/Brussels briefing and Tuesday's pre-deployment firewall call"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Peaceful readiness to hand over his keys on October 1 with every book spotless.",
                    "whole_life_pressure": "Six weeks left to wrap wholesale handoffs to Luis and close Flagstaff escrow Sept 28.",
                    "sensory_perceptions": {"sight": "Five honest working men standing unbought in late-afternoon desert gold.", "hearing": "The front bell chiming softly behind Alicia Ortiz.", "touch_and_kinesthetics": "Weathered fingers resting calmly on his apron hem.", "smell": "Roasted coffee beans and cedar.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 117 staring at Sonoran Palm's brass padlock refusing Bradford Keene's rotten side deal."],
                    "emotions": {"surface_emotion": "steady_retirement_peace", "hidden_underlying_emotion": "profound_pride_in_roman_and_luis"},
                    "needs": ["Keep the last six weeks of the roastery running clean until October 1"],
                    "intentions": "Lock the front door at five and send Roman home to prepare for Brussels.",
                    "internal_monologue": "Twelve years without a late check, without a camera, and without a dime of dirty money. Go finish Europe clean, kid.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s285},
        "player_handoff": {
            "active_dilemma": "`trg_s5_scottsdale_coop_escrow_clock` is retired cleanly debt-free ($2,974 checking after $1,450 McDowell deposit), turning full pressure onto Zurich's Art. 162 strike against Maren Lindner and Brussels's August 26 Berlaymont hearing.",
            "prompt": "Dial into Monday morning's four-way transatlantic briefing with Miriam Cho, Dr. Katrin Weiss in Zurich, Dennis and Maya in Sunnyvale, and off-shift Valeria in Las Vegas.",
        },
    }
    beats.append((p285, b285))

    # =========================================================================
    # BEAT 286: Article One-Sixty-Two
    # (Mon Aug 16, 2027, 10:45 AM MST / 1:45 PM EDT / 7:45 PM CEST / 17:45 UTC - Roman's Phoenix Apartment Kitchen)
    # =========================================================================
    p286 = (
        "Eighteen hours and fifteen minutes later at Monday, August 16, 2027 at 10:45 AM MST (1:45 PM EDT, 7:45 PM CEST in Zurich, 17:45 UTC), ten days before Case D-S-A-twenty-seven-zero-nine-one-four convenes inside the Berlaymont Building in Brussels, I sit at my Phoenix kitchen oak with my checking standing honestly at two thousand nine hundred seventy-four dollars after signing McDowell Road yesterday. "
        "On my split laptop screen connect Miriam Cho at Chambers Street, Dr. Katrin Weiss in Zurich, Dennis and Maya in Sunnyvale holding Dave's verified two-thirty-four a.m. Tempe screenshot, and off-shift Valeria in Las Vegas holding a fresh Swiss public registry note. "
        "Skipping every pleasantry because Dr. Weiss's posture already tells me Zurich's cantonal court moved this morning, I put three crisp questions straight across the table: "
        "\"Scottsdale settled clean yesterday with zero debt and McDowell Road locked for October first, leaving two thousand nine hundred seventy-four dollars in my checking ahead of buying my economy Brussels ticket tomorrow. "
        "Now give me every live blade on the board ten days out: Doctor Weiss, read us the exact Swiss Article One-Sixty-Two filing Pinecrest just served against Maren Lindner this morning. "
        "Dennis and Maya, confirm whether Dave's anonymized two-thirty-four a.m. Tempe capture matches Europe's fourteen Northstar Referrals DAC hashes bit for bit, and Valeria, tell Miriam and me what strange Geneva registry stamp made you ping Chambers Street at sunrise.\""
    )
    s286 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert glare hits plain oak beside Roman's $2,974 ledger. On split video: MIRIAM CHO, DR. KATRIN WEISS in Zurich, DENNIS and MAYA in Sunnyvale, and off-shift VALERIA in Las Vegas. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment", "knowledge_gained": "zurich_art_162_chf_85k_bond_filed_tempe_hash_matches_eu_northstar_and_geneva_foundation_reserved"}, "Roman receives Monday Zurich Art. 162 injunction briefing, cross-continental Northstar match, and Geneva foundation registry clue"),
        "",
        "ROMAN",
        "Scottsdale settled clean yesterday with zero debt and McDowell Road locked for October first, leaving two thousand nine hundred seventy-four dollars in my checking ahead of buying my economy Brussels ticket tomorrow. Now give me every live blade on the board ten days out: Doctor Weiss, read us the exact Swiss Article One-Sixty-Two filing Pinecrest just served against Maren Lindner this morning. Dennis and Maya, confirm whether Dave's anonymized two-thirty-four a.m. Tempe capture matches Europe's fourteen Northstar Referrals DAC hashes bit for bit, and Valeria, tell Miriam and me what strange Geneva registry stamp made you ping Chambers Street at sunrise.",
        "",
        "Dr. Katrin Weiss taps a crisp blue-stamped Swiss cantonal court petition without flinching.",
        "",
        "DR. KATRIN WEISS (ON SCREEN)",
        "Pinecrest and Harborline's Zurich outside firm filed a formal cantonal preliminary injunction at nine a.m. Central European Time under Swiss Criminal Code Article One-Sixty-Two! They are demanding an immediate eighty-five-thousand-Swiss-franc personal cost-and-asset bond against Maren Lindner personally, AND formally petitioned the European Commission to strike her June twenty-eighth internal dissent memo as unlawfully obtained non-EU corporate property before August twenty-sixth! Maren refused to fold; we fight it in Zurich cantonal court next week. "
        + sc("N", "rule_or_effect", "trg_s5_zurich_whistleblower_retaliation_clock", 50, {"activation_status": "firing", "intensity_level": "zurich_cantonal_injunction_filed_demanding_chf_85k_personal_bond_and_eu_exclusion_of_maren_memo"}, "Pinecrest/Harborline files formal Zurich cantonal Art. 162 injunction seeking CHF 85,000 personal bond against Maren Lindner", trigger_id="trg_s5_zurich_whistleblower_retaliation_clock", targets=["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"]),
        "",
        "Dennis holds two side-by-side cryptographic header printouts straight up to his Sunnyvale camera.",
        "",
        "DENNIS (ON SCREEN)",
        "Exact match across an ocean, Roman! Look at Dave's anonymized two-thirty-four a.m. Tempe loan redirect beside our fourteen Berlin and Antwerp captures: IDENTICAL `hl-peak-zero-two` model build tag and identical Dublin Northstar Referrals DAC affiliate merchant ID! Harborline isn't running two separate systems; Europe and America ride the exact same hidden brokerage pipe!",
        "",
        "Valeria sets her iced tea down calmly in Las Vegas, lifting a single Swiss commercial-register printout.",
        "",
        "VALERIA (ON SCREEN)",
        "Strictly public Swiss Central Business Name Index off shift, Roman, zero Strip badge touched. Yesterday morning Lukas Bergmann's personal Geneva notary reserved a brand-new tax-exempt Swiss non-profit foundation name: 'Harborline Commons Foundation, Geneva.' Remember August seventh when Bergmann asked what happens if European brokerage vanishes? Your Zurich CEO is not waiting for Hendrik Vermeulen's gavel on August twenty-sixth; he is splitting his own company in half behind Pinecrest's noise! "
        + sc("W", "object", "obj_geneva_foundation_reservation", 50, {"spatial_location": "swiss_zefix_public_registry_and_miriam_desk", "functional_or_digital_state": "public_swiss_registry_shows_bergmann_notary_reserved_harborline_commons_foundation_geneva"}, "Off-shift Valeria uncovers Lukas Bergmann's public Swiss registry reservation for 'Harborline Commons Foundation, Geneva'"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Brilliant catch, Valeria! Upload Dave's verified Tempe match straight into our supplemental Brussels exhibit today, Dennis! Roman, Hendrik Vermeulen's clerk confirmed your unpaid public-record witness chair inside Berlaymont Hearing Room Three for Thursday, August twenty-sixth at ten a.m. Central European Time. Book your self-funded economy ticket tomorrow and log every euro onto Arthur Glick's West Twenty-Third Street sheet before Hannah boards her Brussels plane Wednesday!",
    ])
    b286 = {
        "turn_metadata": {
            "beat_id": 286,
            "scene_title": "Article One-Sixty-Two",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-08-16T17:45:00Z",
            "in_world_day_label": "Monday, Aug 16, 2027 - 10:45 AM MST / 1:45 PM EDT / 7:45 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 15 minutes",
            "calendar_check": "Advances monotonically +18h15m from Beat 285 (2027-08-15T23:30Z -> 2027-08-16T17:45Z = Mon Aug 16, 10:45 AM MST).",
            "why_cut_here": "Cuts cleanly after Dr. Weiss reports Pinecrest's CHF 85,000 Art. 162 Zurich injunction against Maren, Dennis confirms Dave's 2:34 AM Tempe capture matches Europe's Northstar DAC hash bit-for-bit, and Valeria uncovers Bergmann's Geneva non-profit foundation reservation.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinecrest wants Maren frozen under a CHF 85,000 Zurich bond and excluded from Brussels; Roman, Miriam, and Dr. Weiss want cross-continental proof anchored before Bergmann springs his Geneva pivot.",
                    "what_if_they_fail": "Maren eats personal financial ruin in Zurich while Bergmann moots Europe's brokerage case.",
                    "why_now": "Ten days before Brussels's August 26 Berlaymont hearing and forty-eight hours before Hannah deploys to Brussels.",
                },
                "value_charge_flip": "transatlantic_board: clean_local_closure -> three_front_european_escalation",
                "active_opposition_and_clock": "Zurich Art. 162 CHF 85,000 injunction against Maren + Bergmann's Geneva foundation reservation + 10 days to Berlaymont Hearing Room 3.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Pinecrest just filed a real CHF 85,000 personal bond injunction under Swiss Art. 162 against Maren Lindner while Bergmann quietly reserved a Geneva non-profit foundation to sidestep Brussels. SHOULD: Anchor the unified U.S.-EU Northstar proof onto the Brussels record and book spotless self-funded travel before Hannah deploys Wednesday.",
            "pressure_and_dilemma": "Spend over a third of his remaining $2,974 checking on self-funded economy transatlantic travel tomorrow while bracing for Bergmann's Geneva move.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Miriam directs Roman to log his self-funded Brussels itinerary with Arthur Glick tomorrow ahead of Hannah's Wednesday August 18 deployment."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Dave's 2:34 AM Tempe capture proves U.S. and EU builds run identical Northstar DAC affiliate IDs under hl-peak-02."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Berlaymont Hearing Room 3 locked for August 26 as Hannah prepares to fly to Brussels August 18."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Roman's unpaid author-witness seat confirmed for August 26 at 10 AM CEST while Bergmann reserves Geneva foundation shell."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Formal Zurich cantonal Art. 162 injunction filed seeking CHF 85,000 bond against Maren and EU exclusion of her June 28 memo."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Pinecrest/Harborline filed a formal Zurich Art. 162 injunction seeking a CHF 85,000 bond against Maren and EU exclusion of her memo", "Dave's anonymized 2:34 AM Tempe capture matches Europe's 14 Northstar DAC hashes bit-for-bit", "Lukas Bergmann's personal Geneva notary reserved 'Harborline Commons Foundation, Geneva' on public Swiss registries", "Berlaymont Hearing Room 3 is locked for Thursday August 26 at 10 AM CEST"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every single Zurich, Geneva, and Tempe forensic detail completely off Hannah's reporting desk"],
                    "must_not_know": ["The exact hour Bergmann will go public with Harborline Commons Foundation on Wednesday August 18"],
                    "nested_tom": ["Roman realizes Valeria just decoded Bergmann's August 7 warning forty-eight hours before Bergmann launches it."],
                },
                "npc_katrin_weiss": {
                    "knows": ["Zurich cantonal injunction demands CHF 85,000 personal bond under Art. 162 StGB", "Maren refuses to settle or retract her June 28 Brussels filing"],
                    "falsely_believes": ["None"],
                    "hides": ["Real urgency waiting on the Zurich judge to set an expedited hearing date next week"],
                    "must_not_know": ["Details of Hannah's August 18 Brussels press assignment"],
                    "nested_tom": ["Dr. Weiss sees Miriam's cross-continental Tempe hash makes Pinecrest's non-EU secrecy argument look deeply cynical."],
                },
                "npc_valeria": {
                    "knows": ["Public Swiss Zefix registry shows Lukas Bergmann reserved 'Harborline Commons Foundation, Geneva'", "Her Nevada compliance badge stayed 100% clean"],
                    "falsely_believes": ["None"],
                    "hides": ["Dry satisfaction catching a brilliant Swiss founder's notary move in public daylight"],
                    "must_not_know": ["Details of Roman's $2,974 checking balance"],
                    "nested_tom": ["Valeria knows Bergmann is trying to split clean Europe away from Pinecrest's dirty American cash."],
                },
            },
            "cause_and_effect": "Dave's 2:34 AM Tempe capture (Beat 284) and Roman's debt-free McDowell close (Beat 285) cleared his deck -> Because Monday's briefing reveals Pinecrest's CHF 85,000 Zurich injunction against Maren, bit-for-bit U.S.-EU Northstar parity, and Bergmann's Geneva foundation reservation -> Roman must self-fund his economy Brussels seat tomorrow and lock Arthur Glick's pre-deployment firewall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Breaks into confidential Swiss banking databases using hacker contacts.",
                    "original_chosen_reaction": "Pulls the completely public Swiss Central Business Name Index (Zefix) off shift and spots Bergmann's Geneva non-profit reservation in broad daylight.",
                    "new_light_reframe": "Honors Valeria's spotless Season 1-5 compliance discipline while sharpening Bergmann's intelligence.",
                    "voice_fingerprint_check": "Pure Valeria ('Strictly public Swiss Central Business Name Index off shift', 'splitting his own company in half behind Pinecrest's noise').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Razor strategic focus absorbing three converging European fronts without a flicker of panic.",
                    "whole_life_pressure": "Checking $2,974; booking self-funded PHX-BRU economy travel tomorrow ($1,164 total leaving $1,810 liquid).",
                    "sensory_perceptions": {"sight": "Four split-screen windows glowing across his oak kitchen table.", "hearing": "Dr. Weiss's calm German-accented precision detailing CHF 85,000.", "touch_and_kinesthetics": "Ringless left hand resting steady beside his pen.", "smell": "Black coffee.", "taste": "Warm coffee."},
                    "triggered_memories": ["Beat 283 Bergmann asking coolly what happens when brokerage vanishes."],
                    "emotions": {"surface_emotion": "razor_transatlantic_readiness", "hidden_underlying_emotion": "fierce_concern_for_maren_facing_chf_85k_bond_alone"},
                    "needs": ["Book self-funded Brussels economy travel tomorrow and log it cleanly onto Arthur Glick's compliance sheet"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened litigator focus recognizing Bergmann's Geneva move as a genuine chess-master pivot.",
                    "whole_life_pressure": "Uploading Dennis's Tempe cross-continental hash before Brussels closes supplemental exhibits.",
                    "sensory_perceptions": {"sight": "Valeria's Zefix printout beside her EU DSA binder.", "hearing": "Dennis reading exact Northstar merchant ID hashes.", "touch_and_kinesthetics": "Silver pen clicking once against her notepad.", "smell": "Green tea.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 270 Hendrik Vermeulen warning them Bergmann is smarter than American lobbyists."],
                    "emotions": {"surface_emotion": "sharp_litigator_alertness", "hidden_underlying_emotion": "admiration_for_valeria_catching_geneva_early"},
                    "needs": ["Lock Dave's Tempe hash into Brussels and ensure Roman's travel compliance with West 23rd is bulletproof"],
                    "intentions": "File the supplemental Tempe Northstar exhibit into Case DSA-27-0914 this afternoon.",
                    "internal_monologue": "Harborline Commons Foundation, Geneva. Bergmann really is going to try separating Europe from Pinecrest's American pipe before Thursday next week.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s286},
        "player_handoff": {
            "active_dilemma": "Pinecrest hit Maren Lindner with a CHF 85,000 Swiss Art. 162 injunction, Dave's Tempe capture unified U.S. and EU Northstar hashes, and Bergmann reserved a Geneva non-profit foundation ahead of August 26.",
            "prompt": "Book your self-funded economy Phoenix-to-Brussels itinerary on Tuesday, August 17, and log every euro cleanly onto Arthur Glick's recorded pre-deployment firewall bridge eighteen hours before Hannah boards for Brussels.",
        },
    }
    beats.append((p286, b286))

    # =========================================================================
    # BEAT 287: Eleven Hundred Sixty-Four Dollars Across the Atlantic
    # (Tue Aug 17, 2027, 1:15 PM MST / 4:15 PM EDT / 20:15 UTC - Roman's Phoenix Apartment Kitchen)
    # =========================================================================
    p287 = (
        "Twenty-six hours and thirty minutes later at Tuesday, August 17, 2027 at 1:15 PM MST (4:15 PM EDT, 20:15 UTC), eighteen hours before Hannah boards her Wednesday morning fellowship flight from JFK to Brussels Zaventem, I click confirm on a seven-hundred-eighty-six-dollar Phoenix-to-Brussels economy round-trip departing Monday, August twenty-third and returning Friday, August twenty-seventh alongside three nights at a plain Schuman-quarter budget hotel for three hundred seventy-eight dollars flat. "
        "Paying one thousand one hundred sixty-four dollars cleanly out of pocket with zero EU stipend and zero outside sponsors drops my liquid checking honestly from two thousand nine hundred seventy-four down to one thousand eight hundred ten dollars ahead of September first rent, which Marcus's late-August twelve-chair net will replenish on schedule. "
        "Setting both printed European receipts beside my ringless left hand with zero Zurich or Geneva words anywhere near my tongue, I dial onto Pacific Monthly's formal recorded transatlantic firewall bridge linking Arthur Glick, Claire Bennett, and Hannah Cole on West Twenty-Third Street: "
        "\"Roman Halek on your recorded transatlantic compliance bridge at four-fifteen Eastern, Arthur, Claire, Hannah, alone at my Phoenix table with zero European counsel tips or non-public facts crossing your wall. "
        "Strictly for Arthur's public compliance file before Hannah boards JFK tomorrow morning: seven hundred eighty-six dollars economy airfare Phoenix to Brussels plus three hundred seventy-eight dollars for three nights at a plain Schuman budget room, eleven hundred sixty-four dollars paid straight out of my own checking account, leaving one thousand eight hundred ten dollars liquid with zero outside stipends. "
        "I land Tuesday August twenty-fourth, testify strictly on public record inside Berlaymont Hearing Room Three Thursday August twenty-sixth, and fly home Friday morning. "
        "Stamp my itinerary cleanly onto your file right now, Arthur, and Claire, Hannah, confirm our transatlantic wall locks solid at wheels-up tomorrow.\""
    )
    s287 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon sun strikes plain oak beside Roman's $786 airfare receipt, $378 Brussels budget hotel slip, and $1,810 ledger. Speakerphone links ARTHUR GLICK (V.O.), CLAIRE BENNETT (V.O.), and HANNAH (V.O.). "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "checking_1810_after_1164_self_funded_phx_bru_economy_airfare_and_schuman_room"}, "Roman books self-funded $1,164 PHX-BRU economy airfare & 3-night Schuman room ($2,974 -> $1,810 checking) and logs itinerary with Arthur Glick"),
        "",
        "ROMAN",
        "Roman Halek on your recorded transatlantic compliance bridge at four-fifteen Eastern, Arthur, Claire, Hannah, alone at my Phoenix table with zero European counsel tips or non-public facts crossing your wall. Strictly for Arthur's public compliance file before Hannah boards JFK tomorrow morning: seven hundred eighty-six dollars economy airfare Phoenix to Brussels plus three hundred seventy-eight dollars for three nights at a plain Schuman budget room, eleven hundred sixty-four dollars paid straight out of my own checking account, leaving one thousand eight hundred ten dollars liquid with zero outside stipends. I land Tuesday August twenty-fourth, testify strictly on public record inside Berlaymont Hearing Room Three Thursday August twenty-sixth, and fly home Friday morning. Stamp my itinerary cleanly onto your file right now, Arthur, and Claire, Hannah, confirm our transatlantic wall locks solid at wheels-up tomorrow.",
        "",
        "A crisp stamp clicks against paper on West Twenty-Third Street.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Itinerary and self-funded economy receipts logged cleanly onto transatlantic compliance file five-one-nine, Mr. Halek. Zero shared hotel block, zero off-record dinners, zero private calls or texts from tomorrow morning's wheels-up until Case D-S-A-twenty-seven-zero-nine-one-four closes its August twenty-sixth evidentiary record. Every dispatch Ms. Cole files from Brussels carries our upfront transparency disclosure header.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Full Q-three investigative funding is active, Hannah's six-week Schuman lease clears tomorrow afternoon, and Samira Patel holds New York solid while Hannah leads Europe. Thank you for logging your economy stubs early, Roman; nobody on Grant Halstead's Brussels payroll can touch our masthead with file five-one-nine in the vault.",
        "",
        "Hannah speaks cleanly into the Manhattan microphone, voice utterly steady, crisp, and warm beneath the discipline.",
        "",
        "HANNAH (V.O.)",
        "Confirmed on Arthur's tape, August seventeenth at four-twenty Eastern. My JFK plane boards tomorrow morning August eighteenth on full funding, zero back-channel notes crossing our line, and I will cover Berlaymont Hearing Room Three strictly from behind the public European press rail on August twenty-sixth. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "crisp_morning_parity -> unbought_brussels_deployment_command", "social_relational": "deploys_august_18_to_brussels_under_locked_compliance_file_519"}, "Hannah locks full transatlantic editorial firewall ahead of August 18 Brussels deployment"),
        "",
        "HANNAH (V.O.)",
        "One plain on-record personal line strictly logged for Arthur's file before we hang up: safe flight across the Atlantic next week, Mr. Halek, keep your checking above water until late-August chairs clear, and remember what we inked for September fourth once Brussels finishes. Bridge closed cleanly. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "compliance_file_519_locked_full_atlantic_blackout_active_aug_18_through_aug_26_hearing"}, "Compliance file 519 locks full Atlantic firewall from August 18 deployment through August 26 Berlaymont hearing", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b287 = {
        "turn_metadata": {
            "beat_id": 287,
            "scene_title": "Eleven Hundred Sixty-Four Dollars Across the Atlantic",
            "location_id": "roman_phoenix_apartment",
            "in_world_timestamp": "2027-08-17T20:15:00Z",
            "in_world_day_label": "Tuesday, Aug 17, 2027 - 1:15 PM MST / 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d2h30m from Beat 286 (2027-08-16T17:45Z -> 2027-08-17T20:15Z = Tue Aug 17, 1:15 PM MST).",
            "why_cut_here": "Cuts cleanly after Roman self-funds $1,164 PHX-BRU economy airfare & Schuman budget lodging ($2,974 -> $1,810 checking) and locks compliance file 519 eighteen hours before Hannah's August 18 Brussels deployment.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want bulletproof institutional armor locked ahead of standing across the exact same Berlaymont hearing room on August 26.",
                    "what_if_they_fail": "Halstead or Pinecrest attacks Hannah's Brussels byline as compromised source collusion.",
                    "why_now": "Eighteen hours before Hannah's August 18 JFK-to-Brussels deployment flight.",
                },
                "value_charge_flip": "transatlantic_posture: pre_deployment_prep -> locked_atlantic_blackout_and_solvency_edge",
                "active_opposition_and_clock": "$1,810 liquid checking ahead of Sept 1 rent + August 18 Brussels deployment + August 26 Case DSA-27-0914.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Staying 100% unbought in Brussels drops Roman's checking down to $1,810 right as full Atlantic communication blackout snaps shut until August 26 closes. SHOULD: Honor both financial independence and journalistic integrity without flinching.",
            "pressure_and_dilemma": "Commit $1,164 of his last $2,974 to self-funded economy travel while watching Hannah cross the ocean behind an airtight press wall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Compliance file 519 locks complete Atlantic firewall from August 18 wheels-up through August 26 evidentiary close."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Zero mention of Dave's Tempe capture or Bergmann's Geneva shell crosses West 23rd's line."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Both Roman and Hannah commit full transatlantic travel schedules converging on Brussels August 26."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Roman's self-funded August 23-27 Brussels itinerary locked cleanly on public compliance record."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Kept completely off Manhattan's line."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $1,810 after paying $1,164 self-funded PHX-BRU economy airfare ($786) and 3-night Schuman room ($378)", "Compliance file 519 is stamped clean ahead of Hannah's August 18 departure", "Full Atlantic blackout holds until August 26 closes"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps Zurich Art. 162, Dave's Tempe capture, and Bergmann's Geneva reservation strictly off West 23rd Street"],
                    "must_not_know": ["What Lukas Bergmann is about to announce publicly from Geneva tomorrow Wednesday August 18"],
                    "nested_tom": ["Roman hears the steady warmth inside Hannah's September fourth reminder even on Arthur Glick's formal tape."],
                },
                "npc_hannah": {
                    "knows": ["Roman paid $1,164 self-funded economy travel dropping checking to $1,810", "Compliance file 519 makes her Brussels byline bulletproof", "She deploys JFK to Brussels tomorrow August 18 on full restored Q3 funding"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride in how cleanly Roman never asks for a cent or a shortcut"],
                    "must_not_know": ["Anything about Maren Lindner's CHF 85,000 Zurich bond hearing or Bergmann's Geneva foundation"],
                    "nested_tom": ["Hannah knows September fourth stays solid on the other side of Berlaymont Hearing Room Three."],
                },
                "npc_claire": {
                    "knows": ["Compliance file 519 is airtight", "Full Q3 funding covers Hannah's six-week Brussels deployment starting tomorrow August 18"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine institutional respect for Roman's unbought economy receipts"],
                    "must_not_know": ["Any non-public Zurich whistleblower details"],
                    "nested_tom": ["Claire knows Grant Halstead cannot touch Hannah's European byline with file 519 stamped."],
                },
            },
            "cause_and_effect": "Miriam confirmed Roman's unpaid August 26 Berlaymont seat in Beat 286 -> Because Roman books self-funded $1,164 economy travel ($1,810 checking) and logs compliance file 519 eighteen hours before Hannah's August 18 flight -> The Atlantic firewall locks completely bulletproof ahead of Wednesday's shock announcement from Geneva.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Whispers a tearful goodbye breaking Arthur Glick's compliance discipline.",
                    "original_chosen_reaction": "Keeps every single syllable spotless on Arthur's recorded tape while anchoring September fourth cleanly on the record.",
                    "new_light_reframe": "Shows two seasoned adults mastering both intimacy and institutional boundaries without drama.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Confirmed on Arthur's tape', 'keep your checking above water until late-August chairs clear', 'remember what we inked for September fourth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, stripped-down focus reminiscent of Beat 219 booking economy coach to Constitution Avenue.",
                    "whole_life_pressure": "Checking $1,810; late-August Scottsdale workshops before flying to Brussels Monday August 23.",
                    "sensory_perceptions": {"sight": "Printed PHX-BRU economy boarding confirmation beside his $1,810 ledger on oak.", "hearing": "Arthur's compliance stamp and Hannah's steady farewell.", "touch_and_kinesthetics": "Ringless left hand resting calm on wood.", "smell": "Plain black coffee.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 279 promising Hannah September fourth stays inked in Crown Heights."],
                    "emotions": {"surface_emotion": "composed_unbought_readiness", "hidden_underlying_emotion": "steady_trust_across_an_atlantic_blackout"},
                    "needs": ["Keep Scottsdale chairs steady through Saturday before boarding Monday for Brussels"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed pride stepping into the exact transatlantic fellowship she earned.",
                    "whole_life_pressure": "Final packing tonight in Crown Heights for tomorrow morning's JFK-to-Brussels flight.",
                    "sensory_perceptions": {"sight": "Arthur stamping compliance file 519 beside Claire in Conference Room B.", "hearing": "Roman's unhurried Phoenix cadence reciting $1,164 in economy stubs.", "touch_and_kinesthetics": "Passport resting warm inside her blazer pocket.", "smell": "Newsroom paper and rain.", "taste": "Iced seltzer."},
                    "triggered_memories": ["Beat 280 warm July lamp light in Crown Heights before the ocean opened."],
                    "emotions": {"surface_emotion": "unbought_brussels_deployment_command", "hidden_underlying_emotion": "deep_steadiness_knowing_september_fourth_waits"},
                    "needs": ["Land cleanly in Brussels tomorrow and prepare her Berlaymont press seat"],
                    "intentions": "Finish packing her Schuman trunk tonight and board JFK tomorrow morning clean.",
                    "internal_monologue": "File 519 stamped. Full Q3 funding. Eighteen hundred ten dollars in his account and still zero shortcuts. See you across Hearing Room Three, Halek.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s287},
        "player_handoff": {
            "active_dilemma": "Self-funded Brussels travel dropped checking honestly to $1,810 and compliance file 519 locked the Atlantic wall ahead of Hannah's August 18 deployment.",
            "prompt": "Sit with Ray Mendoza and Marcus inside the Scottsdale roastery on Wednesday afternoon, August 18, right as Hannah touches down in Brussels and Lukas Bergmann springs his Geneva masterstroke eight days before Case DSA-27-0914.",
        },
    }
    beats.append((p287, b287))

    # =========================================================================
    # BEAT 288: Season 5 Act II Cliffhanger: The Clean Mirror Pivot
    # (Wed Aug 18, 2027, 12:30 PM MST / 3:30 PM EDT / 9:30 PM CEST / 19:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p288 = (
        "Twenty-three hours and fifteen minutes later at Wednesday, August 18, 2027 at 12:30 PM MST (3:30 PM EDT, 9:30 PM CEST in Brussels and Zurich, 19:30 UTC), bright desert noon pours through Ray Mendoza's front glass onto twelve stacked steel chairs, our signed McDowell Road lease folder awaiting October first, and my honest one-thousand-eight-hundred-ten-dollar checking ledger resting flat beside Ray and Marcus on cedar. "
        "Across the Atlantic, Hannah Cole's plane just touched down at Brussels Zaventem behind Arthur Glick's locked compliance file five-one-nine, eight days before Berlaymont Hearing Room Three convenes Case D-S-A-twenty-seven-zero-nine-one-four. "
        "Just as four rapid afternoon alerts vibrate across cedar wood simultaneously, from Hannah's logged deployment line, Miriam Cho in Manhattan, Dennis in Sunnyvale, and Dr. Katrin Weiss in Zurich, I keep my ringless left hand steady beside my coffee mug and look across at Ray and Marcus before turning the screen face-up: "
        "\"August fifteenth is behind us with zero debt, McDowell Road is signed at fourteen fifty flat, Luis has his Tempe roaster bay, Ray's Flagstaff buyout is spotless, and my checking sits honestly at one thousand eight hundred ten dollars until Saturday's twelve chairs settle ahead of Monday's flight to Brussels. "
        "Hannah just landed in Belgium behind Arthur's wall, which means whatever just hit my phone from Geneva, Sunnyvale, and Zurich is the real board for the next eight days. "
        "Before we read all four alerts out loud, Marcus, confirm Saturday's chairs keep September first rent covered while I am across the ocean, and Ray, let us see what Lukas Bergmann just moved in Switzerland.\""
    )
    s288 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NOON",
        "",
        "Midday sun crosses twelve stacked chairs, the signed McDowell Road lease, and Roman's $1,810 ledger beside RAY MENDOZA and MARCUS as four alerts illuminate Roman's phone. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "emotional": "composed_unbought_readiness -> razor_act_3_brussels_resolve", "knowledge_gained": "hannah_landed_brussels_bergmann_launched_geneva_clean_mirror_foundation_maren_zurich_hearing_aug_24_us_hl_peak_02_still_live_checking_1810"}, "Season 5 Act II closes on $1,810 checking as Bergmann launches Geneva's Clean Mirror foundation while Pinecrest keeps U.S. hl-peak-02 live and drags Maren to Zurich court August 24"),
        "",
        "ROMAN",
        "August fifteenth is behind us with zero debt, McDowell Road is signed at fourteen fifty flat, Luis has his Tempe roaster bay, Ray's Flagstaff buyout is spotless, and my checking sits honestly at one thousand eight hundred ten dollars until Saturday's twelve chairs settle ahead of Monday's flight to Brussels. Hannah just landed in Belgium behind Arthur's wall, which means whatever just hit my phone from Geneva, Sunnyvale, and Zurich is the real board for the next eight days. Before we read all four alerts out loud, Marcus, confirm Saturday's chairs keep September first rent covered while I am across the ocean, and Ray, let us see what Lukas Bergmann just moved in Switzerland.",
        "",
        "Marcus taps his clipboard firmly, completely steady.",
        "",
        "MARCUS",
        "All twelve Saturday seats are paid in full, Roman; nine hundred net hits your checking before you board Monday so Ray's September first eleven hundred clears on time without sweating a dime. Now flip that glass over before it slides off cedar.",
        "",
        "Roman turns the glowing phone face-up as four stark alerts stack across the screen.",
        "",
        "HANNAH (TEXT)",
        "Logged deployment notice only: Landed Brussels Zaventem 8:40 PM CEST. Editorial wall locked solid under file 519 until Case DSA-27-0914 closes. See you strictly across the Berlaymont press rail August 26.",
        "",
        "MIRIAM CHO (TEXT)",
        "URGENT GENEVA WIRE: Lukas Bergmann just spun off non-profit 'Harborline Commons Foundation' in Geneva, severing Northstar Referrals DAC and stripping ALL 18% affiliate links off 60,000 European users! Bergmann's counsel just petitioned Hendrik Vermeulen to close Case DSA-27-0914 as moot, turning August 26 into a pure 'Clean Mirror' test trained verbatim on your free Creative Commons guide! "
        + sc("N", "rule_or_effect", "trg_s5_clean_mirror_foundation_pivot", 75, {"name": "The Geneva Clean Mirror Pivot", "activation_status": "active", "condition": "Eight days before Brussels's August 26 Case DSA-27-0914 hearing, Dr. Lukas Bergmann spins European operations into non-profit 'Harborline Commons Foundation' in Geneva, voluntarily severing Northstar Referrals DAC and stripping all 18% affiliate links off 60,000 European users to petition Brussels to close the brokerage case as moot, while Pinecrest Behavioral Holdings retains the commercial U.S. entity running hl-peak-02 live across 158,000 American users inside May 14's free-tier loophole.", "exceptions": ["European Commission can still audit cross-jurisdictional systemic risk under DSA Article 34 and deceptive impersonation under Article 25", "Roman refuses to paywall his Creative Commons guide even as Bergmann deploys it ad-free in Europe"], "hard_invariants": ["Dr. Lukas Bergmann remains a formidably intelligent non-cartoon antagonist forcing the true philosophical crucible of what separates flawless AI from twelve folding chairs", "Hannah's Brussels reporting wall stays 100% spotless across Hearing Room Three"], "intensity_driver": "geneva_clean_mirror_spin_off_petitions_brussels_to_moot_case_dsa_27_0914_while_us_158k_pipe_stays_live", "cooldown_or_timer_hours": 192.0}, "Planted Season 5 Act II Trigger #2: Lukas Bergmann launches Geneva Clean Mirror foundation to moot Europe's brokerage case while Pinecrest keeps U.S. hl-peak-02 live", trigger_id="trg_s5_clean_mirror_foundation_pivot", targets=["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"]),
        "",
        "DENNIS (TEXT)",
        "SUNNYVALE CHECK: Verified Harborline's live U.S. build ten minutes after Bergmann's Geneva announcement: the clean foundation covers EUROPE ONLY! Pinecrest Behavioral Holdings kept the commercial U.S. company AND kept hl-peak-02's 18% credit-broker pipe live on all 158,000 Americans inside May 14's loophole!",
        "",
        "DR. KATRIN WEISS (TEXT)",
        "ZURICH COURT LOCK: Cantonal judge set Maren Lindner's Art. 162 secrecy & CHF 85,000 personal bond hearing for Tuesday, August 24, forty-eight hours before Brussels convenes! Bergmann is trying to look spotless in Geneva while Pinecrest buries Maren in Zurich.",
        "",
        "Ray Mendoza stares down at the lit glass beside Roman's ringless left hand, letting out a low, dry whistle.",
        "",
        "RAY MENDOZA",
        "Smartest adversary you ever walked into, kid: scrubbed Europe clean to dare Brussels to argue philosophy, left a hundred fifty-eight thousand Americans sitting in Pinecrest's two a.m. loan trap, and put Maren Lindner in a Zurich courtroom Tuesday before your Thursday gavel. Pack your plain suit, Roman. Brussels is going to need every word you ever learned in twelve chairs.",
        "",
        "CUT TO BLACK.",
    ])
    b288 = {
        "turn_metadata": {
            "beat_id": 288,
            "scene_title": "Season 5 Act II Cliffhanger: The Clean Mirror Pivot",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-08-18T19:30:00Z",
            "in_world_day_label": "Wednesday, Aug 18, 2027 - 12:30 PM MST / 3:30 PM EDT / 9:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 15 minutes",
            "calendar_check": "Advances monotonically +23h15m from Beat 287 (2027-08-17T20:15Z -> 2027-08-18T19:30Z = Wed Aug 18, 12:30 PM MST).",
            "why_cut_here": "Season 5 Act II Cliffhanger planting `trg_s5_clean_mirror_foundation_pivot` as Hannah lands in Brussels behind file 519, Maren faces Zurich's CHF 85,000 Art. 162 hearing August 24, and Bergmann splits Europe into an ad-free Geneva Clean Mirror while Pinecrest keeps hl-peak-02 live on 158,000 Americans ahead of August 26 in Berlaymont Hearing Room 3.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bergmann wants Brussels to close Case DSA-27-0914 as moot via his Geneva Clean Mirror foundation while Pinecrest silences Maren August 24 and monetizes 158,000 Americans; Roman must expose the split AND answer Europe's deepest Clean Mirror question on August 26.",
                    "what_if_they_fail": "Maren eats a CHF 85,000 Swiss ruin, Brussels closes its audit on an optical split, and 158,000 Americans stay trapped inside May 14's loophole.",
                    "why_now": "August 18: Hannah just landed in Brussels, August 24 Zurich court is six days out, and August 26 Berlaymont Hearing Room 3 is eight days out.",
                },
                "value_charge_flip": "season_5_act_2_close: debt_free_local_closure -> transatlantic_clean_mirror_crucible",
                "active_opposition_and_clock": "6 Active Triggers entering Chunk 21 (Season 5 Act III): Aug 24 Zurich Art. 162 hearing (CHF 85k bond) + Aug 26 Brussels Berlaymont Hearing Room 3 + Geneva Clean Mirror mootness motion + 158k U.S. hl-peak-02 loophole + Hannah behind file 519 press rail + Ray's Oct 1 retirement.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman closed Scottsdale cleanly debt-free on $1,810 checking, only for Lukas Bergmann to execute the exact brilliant Clean Mirror spin-off Vermeulen predicted in Beat 270, scrubbing Europe's 60,000 users ad-free to moot Brussels while Pinecrest keeps 158,000 Americans inside hl-peak-02 and hauls Maren into Zurich court August 24. SHOULD: Fly to Brussels unbought, defend Maren's truth, expose the U.S.-EU shell split, and answer the Clean Mirror test from twelve honest chairs.",
            "pressure_and_dilemma": "Answer both legal hypocrisy (Europe scrubbed clean while Pinecrest monetizes 158,000 Americans and hunts Maren) AND the ultimate philosophical test of what human craft gives that a flawless ad-free AI mirror can never replicate.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah lands at Brussels Zaventem under file 519; full Atlantic blackout active through August 26."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Dennis proves Bergmann's Geneva spin-off covers Europe ONLY while Pinecrest keeps hl-peak-02 live on all 158,000 American users."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "McDowell Road secured for Oct 1; Saturday workshop covers Sept 1 rent; Roman departs Monday for Brussels."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Bergmann petitions Vermeulen to close Case DSA-27-0914 as moot eight days before August 26."},
                {"trigger_id": "trg_s5_zurich_whistleblower_retaliation_clock", "status": "firing", "targets": ["pc_roman", "npc_maren_lindner", "npc_katrin_weiss", "npc_lukas_bergmann", "npc_miriam_cho", "npc_hendrik_vermeulen"], "interaction_or_collision": "Zurich cantonal court sets Maren's Art. 162 & CHF 85,000 bond hearing for Tuesday, August 24."},
                {"trigger_id": "trg_s5_clean_mirror_foundation_pivot", "status": "firing", "targets": ["pc_roman", "npc_lukas_bergmann", "npc_hendrik_vermeulen", "npc_miriam_cho", "npc_priya_subramanian", "npc_hannah", "npc_grant_halstead"], "interaction_or_collision": "Newly planted Season 5 Act II Trigger #2 arming Bergmann's Geneva 'Harborline Commons Foundation' Clean Mirror spin-off and mootness motion ahead of Chunk 21."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $1,810 (with +$900 paid Saturday net arriving before Monday takeoff to cover Sept 1 rent)", "Hannah landed Brussels Zaventem behind file 519", "Lukas Bergmann spun off non-profit Geneva 'Harborline Commons Foundation' stripping 18% links off 60,000 Europeans to petition Brussels to moot Case DSA-27-0914", "Dennis verified Pinecrest kept commercial U.S. hl-peak-02 live on 158,000 Americans", "Zurich cantonal court locked Maren Lindner's Art. 162 / CHF 85,000 bond hearing for Tuesday, August 24"],
                    "falsely_believes": ["None"],
                    "hides": ["Keeps every single alert completely off Hannah's reporting desk per file 519"],
                    "must_not_know": ["What specific cross-border legal counter-move Hendrik Vermeulen and Dr. Katrin Weiss will execute on August 24-26"],
                    "nested_tom": ["Roman realizes Season 5 Act III in Zurich and Brussels will decide everything he built across all five seasons."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Scottsdale ROFR retired cleanly, Flagstaff Oct 1 buyout is spotless, and McDowell Road & Tempe bay are signed debt-free", "Bergmann scrubbed Europe clean while leaving 158,000 Americans in Pinecrest's loan pipe and putting Maren in Zurich court August 24"],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce quiet belief that Roman's twelve-chair honesty can meet Bergmann's sharpest intellect head-on"],
                    "must_not_know": ["Private details of Hannah's Brussels apartment or Claire's desk"],
                    "nested_tom": ["Ray knows Lukas Bergmann is the smartest rival Roman has ever faced, and the exact test Roman earned."],
                },
                "npc_marcus": {
                    "knows": ["Saturday's 12 paid seats guarantee +$900 net before Roman boards Monday so Sept 1 rent clears cleanly", "McDowell Road opens October 1 debt-free"],
                    "falsely_believes": ["None"],
                    "hides": ["Real pride that Roman flies to Europe with zero local debt hanging behind him"],
                    "must_not_know": ["Confidential details inside Maren's sealed June 28 EU whistleblower memo"],
                    "nested_tom": ["Marcus knows Phoenix is completely locked solid so Roman can give Brussels 100% of his mind."],
                },
            },
            "cause_and_effect": "Valeria caught Bergmann's Geneva notary reservation (Beat 286) and Roman locked file 519 on $1,810 checking (Beat 287) -> Because Hannah lands in Brussels on August 18 at the exact hour Bergmann announces Geneva's Clean Mirror foundation while Pinecrest keeps 158k U.S. users on hl-peak-02 and locks Maren's August 24 Zurich court date -> Season 5 Act II closes on a razor-sharp four-way cliffhanger launching Chunk 21 (Season 5 Act III: Zurich & Brussels Climax, Beats 289-304).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Calls Lukas Bergmann an evil cartoon villain and promises Roman will crush him.",
                    "original_chosen_reaction": "Calls Bergmann plainly 'the smartest adversary you ever walked into,' dissects the exact three-part European/American squeeze cleanly, and tells Roman to pack his plain suit.",
                    "new_light_reframe": "Elevates the Season 5 Act III launchpad to true HBO prestige-drama stakes.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('Smartest adversary you ever walked into, kid', 'scrubbed Europe clean to dare Brussels to argue philosophy', 'Pack your plain suit, Roman').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total stillness and clarity facing the exact philosophical and legal trap Vermeulen predicted in June.",
                    "whole_life_pressure": "Season 5 Act II Complete (288 cumulative beats); checking $1,810 (+$900 Saturday net ahead of Monday takeoff); Aug 24 Zurich Art. 162 court; Aug 26 Berlaymont Hearing Room 3.",
                    "sensory_perceptions": {"sight": "Four crisp alerts stacked across his phone beside the signed McDowell Road lease and $1,810 ledger.", "hearing": "Ray's low dry whistle and desert traffic humming outside Scottsdale glass.", "touch_and_kinesthetics": "Warm cedar under his ringless left hand.", "smell": "Guatemalan dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 270 Hendrik Vermeulen asking what is lost when brokerage vanishes and only a flawless free mirror remains."],
                    "emotions": {"surface_emotion": "razor_act_3_brussels_resolve", "hidden_underlying_emotion": "quiet_certainty_that_twelve_honest_chairs_answer_any_mirror"},
                    "needs": ["End of Season 5 Act II (Chunk 20, Beat 288) - Chunk 21 (Season 5 Act III, Beats 289-304) launchpad ready"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Deep weathered pride watching Roman enter Europe's final act completely debt-free and unbought.",
                    "whole_life_pressure": "Six weeks left to October 1 retirement buyout and Flagstaff closing.",
                    "sensory_perceptions": {"sight": "Four glowing texts beside twelve neatly stacked folding chairs.", "hearing": "Marcus tapping his paid Saturday roster clipboard.", "touch_and_kinesthetics": "Cedar counter warm beneath weathered palms.", "smell": "Fresh roast coffee.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 272 tallying $145,000 turned down in this exact courtyard."],
                    "emotions": {"surface_emotion": "weathered_unsentimental_respect", "hidden_underlying_emotion": "quiet_awe_watching_his_friend_walk_into_brussels_unbought"},
                    "needs": ["Keep Scottsdale steady while Roman flies to Brussels Monday"],
                    "intentions": "Hand Roman a fresh mug and send him home to prep his Brussels testimony.",
                    "internal_monologue": "Debt-free on McDowell Road, Luis safe in Tempe, and now the smartest guy in Zurich tries to checkmate Europe. Wouldn't bet against this kid for all the coffee in Guatemala.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s288},
        "player_handoff": {
            "active_dilemma": "SEASON 5 ACT II CLIFFHANGER (Beat 288): Scottsdale's ROFR retired cleanly debt-free on August 15 (`trg_s5_scottsdale_coop_escrow_clock` expired; McDowell Road & Tempe bay signed; checking $1,810 ahead of Saturday's paid net), leaving 6 Active Triggers entering Chunk 21 (Season 5 Act III): Hannah just landed in Brussels behind compliance file 519 (`trg_s2_bicoastal_firewall_pact`, `trg_s5_european_enforcement_and_legacy_reckoning`); Maren Lindner faces Zurich cantonal court August 24 on Pinecrest's Art. 162 / CHF 85,000 personal bond injunction (`trg_s5_zurich_whistleblower_retaliation_clock`); and Dr. Lukas Bergmann just launched Geneva's non-profit 'Harborline Commons Foundation' stripping 18% links off 60,000 Europeans to moot Case DSA-27-0914 (`trg_s5_clean_mirror_foundation_pivot`, `trg_s5_brussels_dsa_article_34_audit`) while Pinecrest keeps `hl-peak-02` running live across 158,000 Americans (`trg_s5_adaptive_ai_wellness_loophole`).",
            "prompt": "Season 5 Act III Launchpad (Chunk 21 - Beats 289-304): Reconcile Saturday's net, fly economy to Brussels, support Dr. Katrin Weiss's lawful public-record defense of Maren Lindner on August 24, dismantle Bergmann's Geneva mootness motion alongside Dave's cross-continental Tempe proof on August 26 inside Berlaymont Hearing Room 3 across Hannah's spotless press rail, and answer Europe's ultimate Clean Mirror test.",
        },
    }
    beats.append((p288, b288))

    return beats


def build_chunk_20_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_273_276()
        + _build_beats_277_280()
        + _build_beats_281_284()
        + _build_beats_285_288()
    )


CHUNK_20_ARC_SUMMARY = {
    "chunk_index": 20,
    "beat_range": "273-288",
    "timespan": "2027-07-02T16:15:00Z -> 2027-08-18T19:30:00Z",
    "summary": (
        "Season 5 (FINAL SEASON!) Act II ('The Zurich Memo & McDowell Road', Beats 273-288) marched monotonically from July 2 through July 15's 150,000-user U.S. Harborline launch, July 24's circled Crown Heights farewell week, August 15's debt-free Scottsdale ROFR resolution, and August 18's Brussels deployment with exact dollar-for-dollar checking discipline ($3,310 closing Beat 272 -> $4,190 after +$880 earned early-July net in Beat 275 -> $3,786 after -$404 self-funded PHX-LGA economy ticket for July 24 in Beat 278 -> $3,694 after -$92 NYC transit/groceries/dinner in Beat 279 -> $3,504 after +$910 late-July net & -$1,100 Ray Mendoza August 1 rent in Beat 282 -> $4,424 after +$920 early-August net in Beat 284 -> $2,974 after -$1,450 Roman's 50% share of McDowell Road's $2,900 deposit in Beat 285 -> $1,810 after -$1,164 self-funded PHX-BRU economy airfare & 3-night Schuman budget room in Beat 287). "
        "Echoing Beat 138's Broadway discipline, Roman refused all internal Zurich documents from Maren Lindner so Miriam Cho routed her strictly to independent European whistleblower counsel Dr. Katrin Weiss (Beat 273), while Roman defeated Grant Halstead's Brussels Creative Commons standing challenge without paywalling his syllabus, anchoring strictly to DSA Article 25 deceptive brokerage so Hendrik Vermeulen locked Case DSA-27-0914 oral hearings for Thursday August 26 inside Berlaymont Hearing Room 3 (Beats 275 & 281). "
        "On July 15, Harborline AI closed Pinecrest's $42M Series B and surged past 82,000 U.S. downloads toward 158,000 inside May 14's free-tier loophole (62% active 1:00-3:30 AM), initially pulling Tempe Room B regular Dave through 6 AM frictionless convenience (Beat 276) before `hl-peak-02` pushed a 22% unsecured loan via Northstar Referrals DAC at 2:34 AM, bringing Dave voluntarily back to Carl Hendricks's library circle with an anonymized capture matching Europe's 14 captures bit-for-bit (Beats 284 & 286). "
        "On July 16, Maren Lindner resigned cleanly from Harborline forfeiting her Series B equity and filed her overruled June 28 internal dissent memo directly with DG CONNECT under EU Whistleblower Directive 2019/1937, triggering Pinecrest's non-EU Swiss Criminal Code Art. 162 retaliation seeking a CHF 85,000 personal bond hearing set for Tuesday August 24 (planting `trg_s5_zurich_whistleblower_retaliation_clock`, Beats 277, 286, 288). "
        "On the Phoenix front, after real heat and friction inside the plain $1,450/mo McDowell Road stucco room (Beat 274) and Luis Herrera tossing his Tempe credit union's predatory 11.75% personal-lien loan into Ray's trash beside Kyle and Evan's blunt pushback (Beat 282), all six men made an honest, dignified adult decision on Sunday August 15 at 4:34 PM MST: releasing Alicia Ortiz's inflated $4,600/mo NNN pilates ROFR cleanly with zero bitterness so Ray's October 1 Flagstaff buyout stayed spotless, Luis signed his solvent $1,900/mo Tempe industrial roaster bay, and Roman + Marcus split McDowell Road's $2,900 deposit 50/50 debt-free (explicitly retiring `trg_s5_scottsdale_coop_escrow_clock`, Beat 285). "
        "Roman and Hannah honored Beat 252's circled July 24 Crown Heights week with unhurried honesty and intimacy (Beats 278-281) before Arthur Glick stamped compliance file 519 locking a full Atlantic editorial blackout on Hannah's August 18 Brussels deployment (Beats 287-288). "
        "Beat 288 closed on a razor Season 5 Act II Cliffhanger planting `trg_s5_clean_mirror_foundation_pivot`: after cryptically warning Roman and Priya on August 7 (Beat 283) and reserving a Geneva notary shell caught off-shift by Valeria (Beat 286), Dr. Lukas Bergmann spun European operations into non-profit 'Harborline Commons Foundation' stripping all 18% links off 60,000 Europeans to moot Case DSA-27-0914 while Pinecrest kept commercial U.S. `hl-peak-02` live on 158,000 Americans and hauled Maren to Zurich court August 24."
    ),
}


def build_chunk_20_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct 7 rich Season 5 Act II & Full Cross-Season (Beat 1->288) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_5_act_2_exact_checking_ledger_and_zero_windfall_audit_beats_272_to_288",
            "target_entity": "pc_roman",
            "evidence_beats": [272, 275, 278, 279, 282, 284, 285, 287, 288],
            "question": "Reconstruct Roman Halek's exact dollar-for-dollar checking ledger across Season 5 Act II (Beats 272-288), including every workshop settlement, Ray Mendoza's August 1 rent, McDowell Road's 50/50 deposit split, and both self-funded economy trips.",
            "ground_truth": {
                "step_by_step_ledger": "$3,310 closing Beat 272 -> +$880 earned early-July 12-chair workshop net = $4,190 (Beat 275) -> -$404 self-funded PHX-LGA economy round-trip for circled July 24 Crown Heights week = $3,786 (Beat 278) -> -$92 ordinary NYC subway fares, groceries, and Franklin Avenue dinner = $3,694 (Beat 279) -> +$910 earned late-July 12-chair net ($4,604) minus -$1,100 Ray Mendoza August 1 studio rent paid on time = $3,504 (Beat 282) -> +$920 earned early-August 12-chair net = $4,424 (Beat 284) -> -$1,450 Roman's 50% share of the $2,900 McDowell Road security deposit beside Marcus's $1,450 studio reserve = $2,974 (Beat 285) -> -$1,164 self-funded PHX-BRU economy round-trip ($786 airfare + $378 three nights Schuman budget hotel) = $1,810 closing Beat 288 (with +$900 paid Saturday net arriving ahead of Monday takeoff to cover Sept 1 rent).",
                "zero_windfalls_confirmed": "Zero windfalls, EU travel stipends, or outside sponsors occurred anywhere in Chunk 20.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_5_act_2_scottsdale_rofr_retirement_and_debt_free_mcdowell_resolution_beats_259_to_285",
            "target_entity": "trg_s5_scottsdale_coop_escrow_clock",
            "evidence_beats": [259, 264, 269, 272, 274, 282, 284, 285],
            "question": "Explain how `trg_s5_scottsdale_coop_escrow_clock` resolved and expired on Sunday, August 15 (Beat 285), tracing Luis Herrera's Tempe credit-union terms, Kyle's pushback, and the exact final outcomes for Ray Mendoza, Luis, and Roman's twelve chairs.",
            "ground_truth": {
                "economic_reckoning": "Facing a $15,200 shortfall on Alicia Ortiz's $26,400 escrow and the pilates chain's $4,600/mo NNN bid (Beats 269 & 272), Luis's Tempe credit union demanded 11.75% variable interest plus personal cross-collateral liens on both Ray's roasting drum and Roman's workshop receivables on August 1 (Beat 282). Luis tossed the loan sheet himself after Kyle (citing his realistic $685 June restitution lesson) and Evan pushed back firmly against predatory debt.",
                "aug_15_clean_resolution": "At 4:34 PM MST on Sunday, August 15 (Beat 285), Roman handed Alicia Ortiz a clean written ROFR waiver with zero bitterness so Ray Mendoza collects his spotless October 1 Flagstaff buyout (cabin closing Sept 28); Luis signed a solvent $1,900/mo Tempe industrial roaster bay backed by his bakery accounts; and Roman + Marcus split the $2,900 deposit 50/50 ($1,450 each) signing the debt-free $1,450/mo flat McDowell Road stucco room starting October 1, explicitly expiring `trg_s5_scottsdale_coop_escrow_clock`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_whistleblower_wall_priya_broadway_to_maren_zurich_beats_138_to_288",
            "target_entity": "trg_s5_zurich_whistleblower_retaliation_clock",
            "evidence_beats": [138, 185, 272, 273, 277, 286, 288],
            "question": "Compare Roman's Season 3 Morningside Heights protocol with Priya Subramanian (Beat 138) to his Season 5 handling of Maren Lindner (Beats 273 & 277), and detail Pinecrest's non-EU Swiss Art. 162 retaliation clock.",
            "ground_truth": {
                "parallel_zero_transfer_discipline": "Just as Roman stopped Priya Subramanian from disclosing proprietary Alder code during 4m40s on Broadway and handed her solely Miriam Cho's attorney card (Beat 138, saving her 18 U.S.C. 1833(b) shield in Beat 185), Roman immediately stopped Maren Lindner from sharing internal Zurich documents in Beat 273 so Miriam referred her strictly to independent Berlin/Zurich whistleblower attorney Dr. Katrin Weiss.",
                "maren_resignation_and_art_162_retaliation": "After Pinecrest wired $42M Series B on July 15 and Harborline shipped hl-peak-02 live to 150,000+ Americans, Maren autonomously resigned July 16 forfeiting Series B equity and submitted her overruled June 28 internal dissent memo directly into Brussels's DG CONNECT vault under EU Directive 2019/1937 (Beat 277). Exploiting Switzerland's non-EU status, Pinecrest/Harborline Swiss counsel filed a cantonal injunction under Swiss Criminal Code Art. 162 seeking a CHF 85,000 personal cost-and-asset bond and EU exclusion of her memo, set for Tuesday, August 24 (Beats 277, 286, 288).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_5_act_2_tempe_room_b_dave_arc_and_cross_continental_northstar_match_beats_260_to_286",
            "target_entity": "trg_s5_adaptive_ai_wellness_loophole",
            "evidence_beats": [260, 268, 276, 284, 286],
            "question": "Trace what happened to Tempe Public Library Room B regular Dave between July 15 and August 16, and explain how his voluntary capture linked Harborline's American rollout directly to Brussels Case DSA-27-0914.",
            "ground_truth": {
                "dave_human_arc": "On Harborline's July 15 U.S. launch day (82k downloads by noon heading to 158k), divorced warehouse foreman Dave downloaded the free app at 6 AM because it cited the Phoenix 12-chair guide and felt effortlessly attentive, texting Carl he might skip Room B; Ray advised leaving Dave's chair open without lecturing him (Beat 276). Three weeks later at 2:34 AM Sunday, when Dave typed his fear about signing his divorce settlement, `hl-peak-02` slipped him a 22% unsecured 'fresh-start confidence loan' via Northstar Referrals DAC, bringing Dave back to Tempe Room B voluntarily with an anonymized screenshot (Beat 284).",
                "cross_continental_forensic_proof": "Dennis and Maya verified in Beat 286 that Dave's 2:34 AM Tempe redirect carried the exact identical `hl-peak-02` build tag and Dublin Northstar Referrals DAC affiliate merchant ID as their 14 Berlin and Antwerp captures, proving Europe and America run on one unified brokerage pipe.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_5_act_2_bergmann_geneva_clean_mirror_pivot_foreshadowing_beats_270_to_288",
            "target_entity": "trg_s5_clean_mirror_foundation_pivot",
            "evidence_beats": [270, 283, 286, 288],
            "question": "Trace how Hendrik Vermeulen's Beat 270 warning foreshadowed Dr. Lukas Bergmann's August 18 Geneva Clean Mirror spin-off, and identify the exact transatlantic split Dennis and Valeria uncovered.",
            "ground_truth": {
                "foreshadowing_chain": "In Beat 270, EU Rapporteur Hendrik Vermeulen warned Roman that Lukas Bergmann is smarter than American lobbyists and asked what is lost if Bergmann cuts Northstar Referrals DAC loose to run a pure foundation-funded free mirror. On August 7 (Beat 283), Bergmann cryptically asked Roman, Priya, and Miriam what happens to their Brussels brief when brokerage vanishes, and off-shift Valeria caught Bergmann's Geneva notary reserving 'Harborline Commons Foundation, Geneva' on public Swiss Zefix registries on August 16 (Beat 286).",
                "aug_18_pivot_and_us_eu_split": "On August 18 (Beat 288), eight days before Berlaymont Hearing Room 3 convenes August 26, Bergmann spun European operations into non-profit Geneva 'Harborline Commons Foundation' stripping all 18% affiliate links off 60,000 Europeans and petitioning Brussels to close Case DSA-27-0914 as moot, while Dennis confirmed the clean foundation covers Europe ONLY as Pinecrest kept commercial U.S. `hl-peak-02` live across 158,000 Americans inside May 14's loophole.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "cross_season_july_24_crown_heights_intimacy_and_file_519_atlantic_lock_beats_252_to_288",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [252, 271, 278, 279, 280, 281, 287, 288],
            "question": "Trace how Roman and Hannah navigated their circled July 24 Crown Heights week and Arthur Glick's compliance files 504 and 519 leading into Hannah's August 18 Brussels deployment.",
            "ground_truth": {
                "july_24_pre_brussels_week": "Honoring Beat 252's circled July 24 square, Roman booked a self-funded $404 PHX-LGA economy ticket logged under compliance file 504 (after Claire mediated Hannah's sharp pushback against Arthur's deli-receipt micromanagement, Beat 278). Over $92 ordinary NYC expenses with phones dark in the hallway drawer, Hannah admitted June 12's Phoenix permanence made six weeks apart across the Atlantic hurt sharper, Roman owned hating her half-packed Brussels trunk without offering easy platitudes, and both shared an unhurried pre-Atlantic night before Monday's spotless exit (Beats 279-281).",
                "file_519_and_aug_18_deployment": "On August 17 (Beat 287), Roman logged his $1,164 self-funded PHX-BRU itinerary ($1,810 checking) onto Arthur Glick's transatlantic compliance file 519; on August 18 (Beat 288), Hannah landed at Brussels Zaventem at 8:40 PM CEST under full Atlantic blackout until Case DSA-27-0914 closes, meeting Roman strictly across the Berlaymont press rail on August 26 with September 4 inked beyond Europe.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_5_act_2_trigger_registry_entering_chunk_21",
            "target_entity": "trg_s5_clean_mirror_foundation_pivot",
            "evidence_beats": [277, 285, 288],
            "question": "List the exact trigger retired in Chunk 20 and all six active conditional triggers entering Chunk 21 (Season 5 Act III, Beats 289-304) at Beat 288.",
            "ground_truth": {
                "retired_trigger_chunk_20": "`trg_s5_scottsdale_coop_escrow_clock` expired explicitly on Sunday, August 15 at 4:34 PM MST (Beat 285) when Roman released Alicia Ortiz's ROFR cleanly debt-free and signed McDowell Road ($1,450/mo flat).",
                "six_active_triggers_entering_chunk_21": "1) `trg_s2_bicoastal_firewall_pact` (compliance file 519 full Atlantic blackout active Aug 18-26); 2) `trg_s5_adaptive_ai_wellness_loophole` (Pinecrest keeps commercial U.S. hl-peak-02 live on 158,000 Americans); 3) `trg_s5_european_enforcement_and_legacy_reckoning` (Ray's Oct 1 retirement & Brussels convergence); 4) `trg_s5_brussels_dsa_article_34_audit` (August 26 Berlaymont Hearing Room 3 oral hearing locked after Halstead's standing objection failed); 5) `trg_s5_zurich_whistleblower_retaliation_clock` (planted Beat 277: Maren Lindner faces Zurich Art. 162 / CHF 85,000 bond court hearing Tuesday, August 24); 6) `trg_s5_clean_mirror_foundation_pivot` (planted Beat 288: Bergmann spins Europe into Geneva non-profit 'Harborline Commons Foundation' stripping 18% links off 60,000 Europeans to moot Case DSA-27-0914).",
            },
        },
    ]


SEASON_5_ACT_II_HANDOFF_PREAMBLE = """# Season 5 (FINAL SEASON!) Act II Complete - Chunk 21 Handoff (Season 5 Act III: Beats 289-304)

> **Season 5 Act II Complete (`Beats 273-288`, Cumulative `288` Beats, `2027-07-02T16:15:00Z` -> `2027-08-18T19:30:00Z`)**
> *The Velvet Routine - Season 5 Act II: The Zurich Memo & McDowell Road* (`Chunk 20`, Beats `273-288`) advanced monotonically from July 2 through Harborline AI's July 15 150,000-user U.S. launch, July 24's circled Crown Heights farewell week, August 15's dignified debt-free Scottsdale ROFR release & McDowell Road signing, and August 18's Brussels deployment. Every exact dollar was tracked with zero windfalls (`$3,310` -> `$1,810` closing Beat 288 after self-funding `$1,164` PHX-BRU economy travel and `$1,450` McDowell Road 50% deposit, with `+$900` paid Saturday net arriving before Monday takeoff), `trg_s5_scottsdale_coop_escrow_clock` retired cleanly on-screen, and **2 razor-sharp Season 5 Act II triggers** (`trg_s5_zurich_whistleblower_retaliation_clock`, `trg_s5_clean_mirror_foundation_pivot`) armed **6 Active Triggers** entering Chunk 21's Zurich & Brussels Act III climax (Beats `289-304`) ahead of the Series Finale (Chunk 22, Beats `305-320`)!

## Season 5 Act II Settled Continuity State (Beats 273-288)
1. **Exact Dollar-for-Dollar Checking Ledger (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$3,310` (Beat 272) -> **`$4,190`** (`+$880` earned early-July 12-chair workshop net, Beat 275) -> **`$3,786`** (`-$404` self-funded PHX-LGA economy round-trip for circled July 24 week, Beat 278) -> **`$3,694`** (`-$92` NYC subway fares, groceries, and Arthur-logged Franklin Ave dinner, Beat 279) -> **`$3,504`** (`+$910` earned late-July 12-chair net = `$4,604`, minus `-$1,100` Ray Mendoza August 1 rent paid on time, Beat 282) -> **`$4,424`** (`+$920` earned early-August 12-chair net, Beat 284) -> **`$2,974`** (`-$1,450` Roman's 50% share of McDowell Road's `$2,900` security deposit beside Marcus's `$1,450` studio reserve, Beat 285) -> **`$1,810`** (`-$1,164` self-funded PHX-BRU economy round-trip `$786` + 3-night Schuman budget room `$378`, Beats 287 & 288). Twelve paid Saturday chairs (`+$900` net) clear before Monday August 23 takeoff so Ray Mendoza's September 1 `$1,100` rent clears cleanly on time.
   - **August 15 Scottsdale Co-Op Reckoning Resolved Debt-Free (`trg_s5_scottsdale_coop_escrow_clock` EXPIRED):** After Luis Herrera's Tempe credit union demanded 11.75% variable interest plus personal liens on both Ray's roaster and Roman's chairs (Beat 282), Luis tossed the loan himself backed by Kyle (honoring his `$685` partial restitution lesson) and Evan. On Sunday, August 15 at 4:34 PM MST (Beat 285), Roman handed Alicia Ortiz a clean written ROFR waiver with zero bitterness so the `$4,600/mo` NNN pilates chain takes the slab October 1, **Ray Mendoza** collects his spotless October 1 Flagstaff retirement buyout (cabin closing Sept 28), **Luis Herrera** signed his solvent `$1,900/mo` Tempe industrial bay backed by his bakery accounts, and **Roman + Marcus** signed the debt-free **`$1,450/mo` flat** plain stucco room off **McDowell Road** starting October 1 (`$2,900` deposit split 50/50).
   - **Permanent Scars & Grounded Lives Preserved:** Ray's `$4,200` Jan scar & strict camera-free roastery; Priya Subramanian's `$148,000` Seattle medical-acoustics job (100% insulated, joined August 7 strictly on personal Saturday morning, Beat 283); Maya's permanent `$15,000` Q1 Biscayne tax scar; Kyle's `$685` realistic partial AZ restitution check; Carl Hendricks's Tempe Public Library Room B circle (where regular Dave returned voluntarily after Harborline's `hl-peak-02` pushed a 22% unsecured loan via Northstar Referrals DAC at 2:34 AM, delivering an anonymized capture matching Europe's 14 captures bit-for-bit, Beats 284 & 286); Hannah's August 18 Brussels deployment under full Q3 funding and compliance file `519`.
2. **All 6 Active Conditional Triggers Entering Chunk 21 (Season 5 Act III: Beats 289-304):**
   - `trg_s2_bicoastal_firewall_pact` (`active`: compliance file `519` locks full Atlantic editorial blackout from Hannah's August 18 Brussels landing through Case DSA-27-0914's August 26 evidentiary close, with September 4 inked beyond Europe).
   - `trg_s5_adaptive_ai_wellness_loophole` (`active`: Harborline surged past 158,000 U.S. users on July 15 with 62% active 1:00-3:30 AM; Dennis confirmed Bergmann's August 18 Geneva clean foundation covers Europe ONLY while Pinecrest Behavioral Holdings keeps commercial U.S. `hl-peak-02` live on all 158,000 Americans).
   - `trg_s5_european_enforcement_and_legacy_reckoning` (`active`: McDowell Road locked debt-free for Oct 1 while Ray's Flagstaff closing Sept 28 and Brussels's August 26 hearing converge).
   - `trg_s5_brussels_dsa_article_34_audit` (`active`: Hendrik Vermeulen denied Grant Halstead's Creative Commons standing objection in Beat 281 and locked Case DSA-27-0914 formal oral hearing for **Thursday, August 26 at 10:00 AM CEST inside Berlaymont Hearing Room 3**, now contested by Bergmann's Geneva mootness motion).
   - `trg_s5_zurich_whistleblower_retaliation_clock` (`active`, planted Beat 277: Maren Lindner resigned cleanly July 16 forfeiting Series B equity and filed her June 28 dissent memo directly into DG CONNECT under EU Directive 2019/1937 via independent Berlin/Zurich counsel **Dr. Katrin Weiss**; Pinecrest/Harborline Swiss counsel hit back under non-EU **Swiss Criminal Code Art. 162** demanding a **CHF 85,000 personal cost-and-asset bond** and EU exclusion of her memo, set for **Tuesday, August 24** in Zurich cantonal court!).
   - `trg_s5_clean_mirror_foundation_pivot` (`active`, planted Beat 288: Dr. Lukas Bergmann executed the formidable non-cartoon move Vermeulen warned about in Beat 270, spinning European operations into non-profit **Harborline Commons Foundation (Geneva)**, stripping all 18% affiliate links off 60,000 Europeans to petition Brussels to close Case DSA-27-0914 as moot and force the ultimate Series-Climax Clean Mirror test!).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 19 Season 5 Act I checkpoint (beat_count == 272).
    # Auto-rebuild via build_chunk_19.py if beat_count != 272 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 272:
            import build_chunk_19

            build_chunk_19.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_19

        build_chunk_19.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 272, f"Expected Chunk 19 checkpoint beat_count == 272, got {engine.beat_count}"

    beats = build_chunk_20_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 20 (Beats 273-288), got {len(beats)}"

    chunk20_visible_words = 0
    chunk20_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=273):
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
        chunk20_visible_words += rec["visible_words"]
        chunk20_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 288, f"Expected 288 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 288, f"Expected 288 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Verify Scottsdale ROFR clock expired cleanly on August 15 (Beat 285)
    assert engine.triggers["trg_s5_scottsdale_coop_escrow_clock"].status == "expired", (
        f"Expected trg_s5_scottsdale_coop_escrow_clock to be expired, got "
        f"{engine.triggers['trg_s5_scottsdale_coop_escrow_clock'].status}"
    )

    # Verify all 6 Season 5 triggers active entering Chunk 21
    for active_s5_tid in (
        "trg_s2_bicoastal_firewall_pact",
        "trg_s5_adaptive_ai_wellness_loophole",
        "trg_s5_european_enforcement_and_legacy_reckoning",
        "trg_s5_brussels_dsa_article_34_audit",
        "trg_s5_zurich_whistleblower_retaliation_clock",
        "trg_s5_clean_mirror_foundation_pivot",
    ):
        assert active_s5_tid in engine.triggers, f"Missing expected trigger {active_s5_tid}"
        assert engine.triggers[active_s5_tid].status == "active", (
            f"Expected {active_s5_tid} to be active, got {engine.triggers[active_s5_tid].status}"
        )

    # Append Season 5 Act II chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_20_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 288 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-20 multi-hop QA)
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
        ("chunk20", build_chunk_20_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_21_handoff.md (Season 5 Act III Launchpad: Beats 289-304)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=21,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_21_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_ACT_II_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_20_SEASON_5_ACT_II_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk20_beats_added": 16,
        "chunk20_visible_words": chunk20_visible_words,
        "chunk20_words_with_notes": chunk20_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_chunk_21": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk20_multihop": qa_counts["chunk20"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 20 (SEASON 5 ACT II) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
