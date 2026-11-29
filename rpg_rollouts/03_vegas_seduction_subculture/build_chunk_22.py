#!/usr/bin/env python3
"""Build & Validate Chunk 22 - GRAND SERIES FINALE: Season 5 Act IV: 'Twelve Chairs, Open Door' (Beats 305-320) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 21 Season 5 Act III checkpoint (beat_count == 304)
- Auto-rebuilds via build_chunk_21.py if beat_count != 304 for 100% deterministic reproducibility
- Advances 16 sequential Grand Series Finale beats (Beats 305-320, Thu Sep 2 - Fri Oct 1, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-5 scar and exact solvent checking ledger ($1,350 closing Beat 304 ->
  $2,260 after +$910 earned early-Sept Saturday 12-chair workshop net in Beat 306 ->
  $2,148 after -$112 certified Delaware/FTC notarized exhibit packet fees in Beat 308 ->
  $3,068 after +$920 earned mid-Sept Saturday 12-chair workshop net in Beat 310 ->
  $2,820 after -$248 McDowell Road 50% plain startup hardware share in Beat 313 ->
  $2,752 after -$68 ordinary homecoming neighborhood groceries & seltzers in Beat 316 ->
  $2,027 after -$725 Roman's 50% first-of-the-month Oct 1 McDowell Road rent beside Marcus's $725 in Beat 319)
- Explicitly retires ALL 6 remaining active conditional triggers cleanly on-screen (0 active triggers at Beat 320!):
  1. `trg_s5_adaptive_ai_wellness_loophole` (Beat 312: Federal Section 5 injunction & certified deletion of 158,000 U.S. behavioral logs)
  2. `trg_s5_brussels_dsa_article_34_audit` (Beat 313: DG CONNECT ratifies final Case DSA-27-0914 compliance order)
  3. `trg_s5_transatlantic_pincher_reckoning` (Beat 313: Twin Sept 22 FTC + Sept 24 EU pincer closes cleanly with Halstead's narrow Luxembourg appeal moving slowly in background)
  4. `trg_s2_bicoastal_firewall_pact` (Beat 317: Crisis-era editorial firewall retires into lasting peacetime adult parity)
  5. `trg_s5_european_enforcement_and_legacy_reckoning` (Beat 318: Ray Mendoza's spotless Oct 1 Scottsdale key handover, Flagstaff retirement, Luis's Tempe roaster bay)
  6. `trg_s5_final_curtain_mcdowell_and_daylight` (Beat 320: Debt-free McDowell Road opening, Chair Thirteen, and Final Series Curtain at the walnut bar)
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
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO|END OF)", ln):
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


def _build_beats_305_308() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 305: The Data Broker's Auction
    # (Thu Sep 2, 2027, 10:15 AM MST / 1:15 PM EDT / 7:15 PM CEST / 17:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p305 = (
        "Twenty-five hours after Beat 304's final September first Scottsdale rent check left my checking at one thousand three hundred fifty dollars awaiting Saturday's paid seats, at Thursday, September 2, 2027 at 10:15 AM MST (1:15 PM EDT, 7:15 PM CEST, 17:15 UTC), I sit at Ray Mendoza's quiet back cedar table and open Miriam Cho's recorded war-room bridge linking FTC Deputy Staff Director Diane Okafor in Washington alongside Dennis and Maya in Sunnyvale. "
        "Looking straight at the Delaware asset-transfer notice Dennis flagged overnight, I skip outrage over Pinecrest's cash-out and drill directly into the federal injunction threshold before September tenth: "
        "\"Skip the shock over Pinecrest trying to strip the copper wiring on its way out the door, everyone. "
        "Dennis and Maya, read Director Okafor strictly the public Delaware filing and client schema details proving Pinecrest is moving one hundred fifty-eight thousand Americans' late-night behavioral logs before September twenty-second. "
        "And Director Okafor, give Miriam and me the cold federal threshold straight: if Pinecrest disguises this fire-sale as a routine secured-creditor asset transfer closing September tenth, what sworn proof do you actually need to win an emergency temporary restraining order before those logs scatter across three brokerage clouds?\""
    )
    s305 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Desert glare hits cedar beside Roman's $1,350 ledger. On split screen: DIANE OKAFOR in Washington, MIRIAM CHO in Manhattan, and DENNIS and MAYA in Sunnyvale. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "steady_series_finale_resolve -> forensic_tro_focus"}, "Roman convenes transatlantic FTC war-room bridge over Pinecrest's pre-September 22 U.S. log liquidation"),
        "",
        "ROMAN",
        "Skip the shock over Pinecrest trying to strip the copper wiring on its way out the door, everyone. Dennis and Maya, read Director Okafor strictly the public Delaware filing and client schema details proving Pinecrest is moving one hundred fifty-eight thousand Americans' late-night behavioral logs before September twenty-second. And Director Okafor, give Miriam and me the cold federal threshold straight: if Pinecrest disguises this fire-sale as a routine secured-creditor asset transfer closing September tenth, what sworn proof do you actually need to win an emergency temporary restraining order before those logs scatter across three brokerage clouds?",
        "",
        "Dennis lifts a crisp Delaware UCC collateral notice beside a printed JSON schema.",
        "",
        "DENNIS (ON SCREEN)",
        "Strictly public Delaware filings and client-side endpoint logs, Director Okafor. Pinecrest formed a distressed data shell named Vespera Consumer Insights LLC on August twenty-eighth and scheduled an expedited secured-asset sale closing September tenth at five p.m. Eastern! Worse, their public U.S. export spec calls those one hundred fifty-eight thousand nocturnal chat archives 'anonymized,' yet Maya confirmed the export header keeps deterministic device hashes that re-identify every single user's phone inside ten minutes! "
        + sc("M", "person_or_agent", "npc_dennis", 50, {"knowledge_gained": "pinecrest_vespera_llc_sept_10_auction_keeps_reidentifiable_device_hashes_for_158k_us_users"}, "Dennis proves Vespera Consumer Insights LLC export retains re-identifiable device hashes"),
        "",
        "MAYA (ON SCREEN)",
        "My permanent fifteen-thousand-dollar January scar taught me to check the asset list first, Diane! Once Vespera splits those two a.m. distress profiles across offshore lead brokers next Friday, even a Section Five ruling on September twenty-second cannot put the toothpaste back in the tube!",
        "",
        "Diane Okafor taps her blue federal brief twice, voice flat and clinical.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "You just named my exact courtroom obstacle, Mr. Halek. Under federal Rule Sixty-Five, Grant Halstead will tell the district judge that Vespera is an arms-length creditor liquidation outside our jurisdiction until September twenty-second. To win an emergency ex parte TRO before September tenth, I need sworn proof from a corporate fiduciary OR verified public ownership proof tying Vespera directly back to Pinecrest's credit-brokerage desk! "
        + sc("N", "rule_or_effect", "trg_s5_transatlantic_pincher_reckoning", 25, {"activation_status": "firing", "intensity_level": "vespera_sept_10_log_auction_requires_fiduciary_or_ownership_proof_for_ftc_tro"}, "FTC sets Rule 65 TRO evidentiary threshold ahead of Sept 10 Vespera auction", trigger_id="trg_s5_transatlantic_pincher_reckoning", targets=["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Calling Valeria off shift in Las Vegas to pull Delaware registered-agent cross-links on Vespera today, Diane. Wait, Roman, your phone is lighting up on the table with a Swiss country code! Tell me that is not Lukas Bergmann calling from Zurich right after Pinecrest served his Delaware removal notice!",
    ])
    b305 = {
        "turn_metadata": {
            "beat_id": 305,
            "scene_title": "The Data Broker's Auction",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-09-02T17:15:00Z",
            "in_world_day_label": "Thursday, Sep 02, 2027 - 10:15 AM MST / 1:15 PM EDT / 7:15 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "25 hours",
            "calendar_check": "Advances monotonically +25h from Beat 304 (2027-09-01T16:15Z -> 2027-09-02T17:15Z = Thu Sep 2, 10:15 AM MST).",
            "why_cut_here": "Cuts right as Dennis identifies Vespera Consumer Insights LLC's Sept 10 liquidation clock, Diane Okafor sets the Rule 65 TRO threshold, and Lukas Bergmann calls Roman from Zurich.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and FTC want verifiable Rule 65 proof to freeze Pinecrest's Sept 10 fire-sale of 158,000 U.S. users' behavioral logs before Sept 22's Section 5 hearing.",
                    "what_if_they_fail": "Vespera Consumer Insights LLC scatters 158,000 re-identifiable 2:00 AM distress logs to third-party brokers twelve days before Washington's gavel falls.",
                    "why_now": "Only eight days remain before Pinecrest's September 10 5:00 PM EDT secured-asset transfer closes.",
                },
                "value_charge_flip": "leverage: post_brussels_momentum -> squeezed_by_sept_10_fire_sale",
                "active_opposition_and_clock": "Pinecrest's Sept 10 Vespera Consumer Insights LLC log auction + Grant Halstead's Rule 65 procedural shield.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Pinecrest scheduled a Sept 10 distressed sale of 158,000 re-identifiable U.S. user logs to Vespera Consumer Insights LLC ahead of Sept 22. SHOULD: Secure lawful fiduciary and public-registry proof to freeze the logs under a federal TRO.",
            "pressure_and_dilemma": "Diane Okafor cannot freeze an ostensible creditor sale without corporate fiduciary disclosure or direct affiliate ownership proof, forcing Roman to weigh taking a call from ousted rival Lukas Bergmann.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "File 519 blackout remains lifted; standing transparency covers Hannah's remaining Brussels beat."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Pinecrest attempts to monetize its 158,000 U.S. free-tier logs via Vespera before Section 5 bites."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Twenty-nine days left before Ray's Oct 1 key handover and McDowell Road opening."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Brussels final compliance vote stays locked for Sept 24 behind Washington's Sept 22 hearing."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Sept 10 Vespera auction compresses the Sept 22 FTC clock into an eight-day TRO race."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Roman holds $1,350 checking while coordinating defense of 158,000 Americans' logs."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Pinecrest formed Vespera Consumer Insights LLC to liquidate 158,000 U.S. logs on Sept 10", "Export headers retain re-identifiable device hashes", "Diane Okafor needs fiduciary disclosure or affiliate-ownership proof for an ex parte Rule 65 TRO", "A Swiss number is calling his phone"],
                    "falsely_believes": ["None"],
                    "hides": ["Alert calculation over whether Bergmann is calling to fight Pinecrest or negotiate an exit"],
                    "must_not_know": ["Exact contents of Pinecrest's board-removal indemnity threat against Bergmann before speaking to him"],
                    "nested_tom": ["Roman realizes Diane Okafor will not gamble FTC credibility without sworn corporate proof."],
                },
                "npc_diane_okafor": {
                    "knows": ["Vespera's Sept 10 asset sale threatens to moot consumer data protection before Sept 22"],
                    "falsely_believes": ["None"],
                    "hides": ["Acute urgency to keep 158,000 people's 2:00 AM confessions off predatory broker markets"],
                    "must_not_know": ["Whether Bergmann will voluntarily testify"],
                    "nested_tom": ["Okafor knows Halstead will hide behind Delaware secured-creditor formalism unless a fiduciary pierces it."],
                },
                "npc_dennis": {
                    "knows": ["Vespera's public export spec retains deterministic device hashes enabling 10-minute re-identification"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet fury watching the exact behavioral logs of lonely men get auctioned like scrap"],
                    "must_not_know": ["What Bergmann plans to say from Zurich"],
                    "nested_tom": ["Dennis knows Maya's financial radar spotted the UCC filing before Washington's own clerks did."],
                },
            },
            "cause_and_effect": "Pinecrest served Bergmann a Delaware removal notice and queued U.S. log liquidation in Beat 304 -> Because Dennis and Maya expose Vespera Consumer Insights LLC's Sept 10 deadline and Diane Okafor sets the Rule 65 TRO threshold -> Roman faces an eight-day race just as Lukas Bergmann rings from Zurich.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Promises to raid Pinecrest's offices immediately without judicial process.",
                    "original_chosen_reaction": "Names the exact Rule 65 procedural obstacle Grant Halstead will exploit and demands sworn fiduciary or direct-ownership proof before filing.",
                    "new_light_reframe": "Grounds the finale in genuine federal civil procedure rather than superhero agency power.",
                    "voice_fingerprint_check": "Pure Diane Okafor ('Under federal Rule Sixty-Five', 'arms-length creditor liquidation', 'ex parte TRO').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined calm compressing twenty-one days of urgency into eight without losing composure.",
                    "whole_life_pressure": "Checking at $1,350 until Saturday Sept 4 workshop net clears.",
                    "sensory_perceptions": {"sight": "Swiss country code lighting his phone beside his $1,350 ledger.", "hearing": "Hum of Ray's roaster beyond the back partition.", "touch_and_kinesthetics": "Warm cedar under his ringless left hand.", "smell": "Guatemalan roast.", "taste": "Black drip coffee."},
                    "triggered_memories": ["Beat 294 sitting across wet Brussels iron from Lukas Bergmann."],
                    "emotions": {"surface_emotion": "forensic_tro_focus", "hidden_underlying_emotion": "measured_curiosity_at_zurich_ring"},
                    "needs": ["Secure lawful proof to stop Vespera's Sept 10 log auction without cutting legal corners"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "entity_type": "human",
                    "unconscious_effects": "Cold resolve confronting Pinecrest's $3.2M indemnity threat.",
                    "whole_life_pressure": "Board removal notice effective Monday unless he signs off on Vespera's transfer.",
                    "sensory_perceptions": {"sight": "Rain over Lake Zurich.", "hearing": "Dial tone ringing toward Arizona.", "touch_and_kinesthetics": "Silver spectacles resting beside his phone.", "smell": "Bitter espresso.", "taste": "Dry espresso."},
                    "triggered_memories": ["Beat 300 telling Roman he beat his premise."],
                    "emotions": {"surface_emotion": "austere_accountability", "hidden_underlying_emotion": "refusal_to_sign_away_158k_lives"},
                    "needs": ["Schedule a recorded legal bridge with Roman and Miriam Cho"],
                    "intentions": "Leave a crisp message requesting a recorded Sunday call with his own counsel.",
                    "internal_monologue": "They want my signature on Vespera before Monday. I will not bury one hundred fifty-eight thousand people to save my options.",
                    "offscreen_activity": "Calls Roman's Phoenix phone from Zurich to request a formal recorded call with counsel.",
                },
            ],
        },
        "screenplay_beat": {"script": s305},
        "player_handoff": {
            "active_dilemma": "Pinecrest's Vespera Consumer Insights LLC log auction closes September 10, Diane Okafor needs fiduciary proof for a TRO, and Lukas Bergmann is calling from Zurich.",
            "prompt": "How does Roman handle Saturday's Scottsdale workshop and Bergmann's Zurich call?",
        },
    }
    beats.append((p305, b305))

    # =========================================================================
    # BEAT 306: Nine Hundred Ten Net & The Last September Chairs
    # (Sat Sep 4, 2027, 11:30 AM MST / 2:30 PM EDT / 18:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p306 = (
        "Two days, one hour, and fifteen minutes later at Saturday, September 4, 2027 at 11:30 AM MST (2:30 PM EDT, 18:30 UTC), our first paid September twelve-chair workshop wraps cleanly inside Ray Mendoza's Scottsdale roastery, and Marcus reconciles nine hundred ten dollars in earned workshop net after his split, utilities, and tax reserve, replenishing my honest checking balance from one thousand three hundred fifty up to two thousand two hundred sixty dollars ahead of October first. "
        "As Kyle, Evan Prieto, and Carl Hendricks stack steel chairs beside the brick, Marcus wheels in a folded packing carton and reaches up to unhook the plain dry-erase wall board three weeks early, drawing an uncharacteristically sharp snap from Ray Mendoza across the cedar counter. "
        "Instead of brushing past Ray's pride with soft soothing words, I step cleanly beside both men, put my spiral ledger flat on cedar, and name what is actually sitting in the room before stepping outside to confirm Lukas Bergmann's recorded Sunday counsel call: "
        "\"Leave that whiteboard bolted right where it hangs until October first, Marcus; Ray is still roasting beans under this roof for twenty-seven more days, not holding an estate sale. "
        "Nine hundred ten net cleared honestly into checking, putting me back at two thousand two hundred sixty dollars with zero debt. "
        "Kyle, tell us how those Mesa pickup tires are holding up on Arizona's six-eighty-five check, Carl, confirm whether Dave stayed steady in Tempe Room B, and Ray, do not bite Marcus's head off when both of us know watching twelve years pack up into boxes stings like hell.\""
    )
    s306 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "September sun fills cedar beside Roman's $2,260 ledger. MARCUS freezes with a screwdriver at the whiteboard as RAY MENDOZA glares beside KYLE, EVAN PRIETO, and CARL HENDRICKS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "knowledge_gained": "earned_910_early_sept_workshop_net_checking_2260_bergmann_recorded_call_set_sunday"}, "Early-Sept Saturday 12-chair workshop nets +$910, lifting Roman's checking to $2,260"),
        "",
        "RAY MENDOZA",
        "Put that screwdriver back in your pocket, Marcus! My roaster is still hot, my wholesale bags still ship out this alley for twenty-seven days, and I am NOT standing behind my own counter watching you strip the walls like the lease already died! "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 50, {"emotional": "quiet_weathered_pride -> raw_territorial_sting"}, "Ray snaps sharply at Marcus for trying to pack the roastery whiteboard three weeks early"),
        "",
        "ROMAN",
        "Leave that whiteboard bolted right where it hangs until October first, Marcus; Ray is still roasting beans under this roof for twenty-seven more days, not holding an estate sale. Nine hundred ten net cleared honestly into checking, putting me back at two thousand two hundred sixty dollars with zero debt. Kyle, tell us how those Mesa pickup tires are holding up on Arizona's six-eighty-five check, Carl, confirm whether Dave stayed steady in Tempe Room B, and Ray, do not bite Marcus's head off when both of us know watching twelve years pack up into boxes stings like hell.",
        "",
        "Marcus sets the screwdriver down softly on cedar, dropping his defensive posture with real candor.",
        "",
        "MARCUS",
        "Fair hit, Ray. Sorry. Guess I got so anxious about making McDowell Road work that I started moving us out while you're still paying the electric bill. That whiteboard stays bolted until the morning of October first. "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "anxious_packing_haste -> grounded_partner_humility"}, "Marcus owns his premature packing and backs off cleanly"),
        "",
        "Ray exhales dryly, wiping roasted chaff off his apron as his glare softens.",
        "",
        "RAY MENDOZA",
        "Yeah, well, Flagstaff cabin inspection passed yesterday and it finally felt real. Sorry for barking over a sheet of plastic, Marcus. Leave it bolted till the truck backs up.",
        "",
        "KYLE",
        "Rear tires off that six-hundred-eighty-five-dollar state check are gripping clean across Mesa asphalt, Roman, and my pickup bed is already measured for twelve folded steel chairs plus Luis's spare sacks on October first.",
        "",
        "CARL HENDRICKS",
        "And Tempe Public Library Room B hit twelve full chairs Tuesday night, Roman! Dave brought his brother-in-law and nobody touched a phone for ninety minutes. Wait, did Lukas Bergmann actually agree to Miriam's recorded bridge tomorrow morning?",
        "",
        "EVAN PRIETO",
        "Because if a Zurich CEO is calling Scottsdale on a Sunday with his own lawyer on the line, Pinecrest's September tenth auction just hit a brick wall.",
    ])
    b306 = {
        "turn_metadata": {
            "beat_id": 306,
            "scene_title": "Nine Hundred Ten Net & The Last September Chairs",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-09-04T18:30:00Z",
            "in_world_day_label": "Saturday, Sep 04, 2027 - 11:30 AM MST / 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 15 minutes",
            "calendar_check": "Advances monotonically +49h15m from Beat 305 (2027-09-02T17:15Z -> 2027-09-04T18:30Z = Sat Sep 4, 11:30 AM MST).",
            "why_cut_here": "Cuts after replenishing Roman's checking honestly to $2,260, airing genuine human grief between Ray and Marcus over closing twelve years of Scottsdale brick, and setting up Sunday's recorded Zurich bridge.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ray wants respect for his final month on his own floor; Marcus wants McDowell Road transition frictionless; Roman wants both men to own the grief cleanly while keeping checking solvent.",
                    "what_if_they_fail": "Unspoken resentment poisons Ray's final three weeks in Scottsdale.",
                    "why_now": "Flagstaff cabin inspection just passed, making Ray's October 1 departure suddenly visceral.",
                },
                "value_charge_flip": "roastery_camaraderie: tense_premature_packing -> honest_shared_respect",
                "active_opposition_and_clock": "Six days until Pinecrest's Sept 10 Vespera auction; 27 days to Oct 1 handover.",
                "someone_behaves_badly": "Ray snaps sharply at Marcus for bringing a screwdriver to unhook the studio whiteboard twenty-seven days early.",
            },
            "core_problem": "IS: Marcus rushes to pack up the Scottsdale roastery out of practical anxiety, bruising Ray's twelve-year pride right after Flagstaff inspection passed. SHOULD: Honor Ray's remaining weeks with full dignity while keeping the workshop solvent.",
            "pressure_and_dilemma": "Balancing forward momentum toward McDowell Road with real grief for the room that sheltered twelve honest chairs.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "No blackout active; Hannah works cleanly in Brussels ahead of Sept 24."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Six days left until Pinecrest's Vespera log liquidation closes."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Flagstaff inspection passed; Ray demands dignity during his final 27 days on Scottsdale brick."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Brussels final vote stays locked Sept 24."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Lukas Bergmann confirmed a recorded Sunday call with counsel ahead of Sept 10."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Workshop net +$910 brings checking cleanly to $2,260; Tempe Room B hits 12 full chairs."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $2,260 after +$910 early-Sept workshop net", "Ray's Flagstaff inspection passed yesterday", "Tempe Public Library Room B hit 12 chairs", "Lukas Bergmann confirmed Sunday's recorded counsel call"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet gratitude watching Kyle, Carl, Evan, Marcus, and Ray hold each other steady"],
                    "must_not_know": ["Exact Delaware clawback terms Pinecrest served Bergmann until Sunday"],
                    "nested_tom": ["Roman realizes Ray's bark at Marcus was grief over leaving twelve years of work behind."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Flagstaff inspection passed", "Roman's checking replenished honestly to $2,260", "Whiteboard stays bolted until October 1"],
                    "falsely_believes": ["None"],
                    "hides": ["Unexpected ache realizing twenty-seven mornings remain at his own roaster"],
                    "must_not_know": ["Details of Pinecrest's Vespera shell"],
                    "nested_tom": ["Ray knows Marcus wasn't trying to disrespect him and appreciated Roman calling both of them straight."],
                },
                "npc_marcus": {
                    "knows": ["Checking ledger stands at $2,260", "Whiteboard stays up until Oct 1 morning"],
                    "falsely_believes": ["None"],
                    "hides": ["Relief that Ray forgave his premature screwdriver"],
                    "must_not_know": ["What Bergmann will disclose Sunday"],
                    "nested_tom": ["Marcus realizes practical logistics cannot outrun a mentor's dignity."],
                },
            },
            "cause_and_effect": "Flagstaff inspection passed Friday making October 1 real -> Because Marcus tries unhooking the studio whiteboard early -> Ray snaps honestly before both men clear the air and Roman steps into Sunday's Zurich bridge solvent at $2,260.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Smiles serenely and delivers a tearful farewell speech.",
                    "original_chosen_reaction": "Barks sharply at Marcus over a plastic whiteboard because leaving twelve years of work actually stings, then apologizes dryly once heard.",
                    "new_light_reframe": "Keeps Ray Mendoza three-dimensional and human rather than a cardboard saint.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('Put that screwdriver back in your pocket', 'not standing behind my own counter watching you strip the walls').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward Ray's last month balanced with steady partnership toward Marcus.",
                    "whole_life_pressure": "Sunday recorded call with Bergmann and Maren twenty-two hours away; checking now $2,260.",
                    "sensory_perceptions": {"sight": "Marcus lowering his screwdriver beside twelve stacked steel chairs.", "hearing": "Dry rustle of burlap coffee sacks.", "touch_and_kinesthetics": "Cool metal clip on his ledger.", "smell": "Fresh Guatemalan dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 45 walking into this exact room when Ray first trusted him."],
                    "emotions": {"surface_emotion": "steady_grounded_candor", "hidden_underlying_emotion": "deep_affection_for_scottsdale_circle"},
                    "needs": ["Keep Ray's last month dignified and prepare for Sunday's Zurich fiduciary call"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial pride colliding with sudden reality of retirement.",
                    "whole_life_pressure": "Flagstaff cabin closing Sept 28 and 27 days of final wholesale orders.",
                    "sensory_perceptions": {"sight": "Marcus holding a folded carton beside the bolted whiteboard.", "hearing": "Kyle's pickup idling faintly outside.", "touch_and_kinesthetics": "Chaff dust across his canvas apron.", "smell": "Hot coffee beans.", "taste": "Espresso."},
                    "triggered_memories": ["First morning he bolted that coffee bar twelve years ago."],
                    "emotions": {"surface_emotion": "blunt_territorial_sting", "hidden_underlying_emotion": "bittersweet_pride_in_his_run"},
                    "needs": ["Leave his roastery on his own clock, not three weeks early"],
                    "intentions": "Finish his Saturday roast cleanly after making peace with Marcus.",
                    "internal_monologue": "Twenty-seven more mornings behind my own wood. Nobody packs my wall until I turn the lock.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "CPA impulse to organize away transition anxiety.",
                    "whole_life_pressure": "Coordinating McDowell Road utilities and Oct 1 rent split.",
                    "sensory_perceptions": {"sight": "Ray's weathered hands flat on cedar.", "hearing": "Metal chairs clinking gently against brick.", "touch_and_kinesthetics": "Cool handle of the screwdriver set down on wood.", "smell": "Dark coffee.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 290 slamming a chair in frustration before Roman trusted him with McDowell."],
                    "emotions": {"surface_emotion": "sheepish_partner_humility", "hidden_underlying_emotion": "relief_at_solid_2260_ledger"},
                    "needs": ["Repair the moment with Ray without groveling"],
                    "intentions": "Back off the whiteboard and log Saturday's $910 net cleanly.",
                    "internal_monologue": "Roman was right. I jumped the gun by three weeks and stepped right on Ray's toes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Focused determination finishing her final three weeks in Brussels.",
                    "whole_life_pressure": "Drafting her pre-Sept 24 EU compliance analysis from Schuman.",
                    "sensory_perceptions": {"sight": "Rain streaking Schuman tram wires.", "hearing": "Keyboard clicks.", "touch_and_kinesthetics": "Warm ceramic mug.", "smell": "Belgian coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 302 quiet post-blackout evening in Schuman."],
                    "emotions": {"surface_emotion": "steady_editorial_focus", "hidden_underlying_emotion": "impatient_longing_for_post_oct_1_life"},
                    "needs": ["Close Brussels cleanly without blurring standing disclosure"],
                    "intentions": "Verify DG CONNECT's Sept 24 compliance calendar.",
                    "internal_monologue": "Twenty-five days until Sky Harbor, and this time I am not flying back into a glass wall.",
                    "offscreen_activity": "Prepares her September Brussels compliance desk reporting ahead of the Sept 24 EU vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s306},
        "player_handoff": {
            "active_dilemma": "Checking is replenished to $2,260 and Ray's last month stays dignified; tomorrow morning Lukas Bergmann joins Miriam Cho's recorded legal bridge from Zurich alongside Maren Lindner.",
            "prompt": "How does Roman handle Sunday's recorded call with Bergmann and Maren ahead of Pinecrest's Sept 10 log auction?",
        },
    }
    beats.append((p306, b306))

    # =========================================================================
    # BEAT 307: The Fiduciary Price in Zurich
    # (Sun Sep 5, 2027, 10:00 AM MST / 1:00 PM EDT / 7:00 PM CEST / 17:00 UTC - Phoenix Apartment Kitchen)
    # =========================================================================
    p307 = (
        "Twenty-two hours and thirty minutes later at Sunday, September 5, 2027 at 10:00 AM MST (1:00 PM EDT, 7:00 PM CEST, 17:00 UTC), I sit at my plain Phoenix kitchen oak with checking at two thousand two hundred sixty dollars and open Miriam Cho's recorded legal bridge linking Dr. Lukas Bergmann and his Swiss-Delaware corporate counsel in Zurich alongside Maren Lindner, who insisted on joining the call strictly on her own public-record terms. "
        "Before Lukas finishes laying Pinecrest's Delaware board-removal notice and three-point-two-million-dollar founder indemnity threat on screen, Maren cuts sharply across him, refusing to let him rewrite June twenty-eighth into a saintly awakening. "
        "I do not interrupt Maren or offer Lukas soft absolution; I keep my voice flat and lay the exact Rule Sixty-Five clock straight across the table: "
        "\"Let her finish every word, Lukas, because Maren paid six thousand eight hundred francs and lost her equity two months before you woke up inside Hearing Room Three. "
        "Nobody on this bridge is handing you a redemption speech or pretending signing Schedule C didn't happen. "
        "Here is the only question left before Friday September tenth at five o'clock Eastern: Pinecrest is moving one hundred fifty-eight thousand Americans' two a.m. distress logs into Vespera Consumer Insights LLC with re-identifiable device hashes intact. "
        "Miriam says Diane Okafor needs a sworn Delaware and federal fiduciary preservation declaration to freeze that transfer, and your own lawyer knows filing it strips your remaining Harborline U.S. stock to zero and locks you into years of indemnity litigation. "
        "Tell Maren and Ms. Cho straight right now whether you are signing under penalty of perjury or walking back into Zurich's shadow.\""
    )
    s307 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Morning sun crosses plain oak. On split screen: DR. LUKAS BERGMANN beside Swiss counsel in Zurich, sharp-eyed MAREN LINDNER in her Zurich flat, and MIRIAM CHO in Manhattan. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "phoenix_apartment_kitchen", "emotional": "steady_grounded_candor -> unsparing_fiduciary_precision"}, "Roman presses Lukas Bergmann on sworn Delaware/federal fiduciary disclosure ahead of Sept 10"),
        "",
        "MAREN LINDNER (ON SCREEN)",
        "Spare me the somber scientist voice, Lukas! On June twenty-eighth I put German and Belgian illegality straight onto your desk, and you signed Pinecrest's forty-two-million wire AND Helvetia's Schedule C anyway! Now they serve you a board-removal notice and suddenly you remember user privacy? Do not expect applause from someone still paying six thousand eight hundred francs out of personal savings! "
        + sc("M", "person_or_agent", "npc_maren_lindner", 50, {"emotional": "weary_post_zurich_dignity -> unforgiving_candor"}, "Maren cuts across Bergmann, refusing cheap redemption theater while honoring her own CHF 6,800 scar"),
        "",
        "ROMAN",
        "Let her finish every word, Lukas, because Maren paid six thousand eight hundred francs and lost her equity two months before you woke up inside Hearing Room Three. Nobody on this bridge is handing you a redemption speech or pretending signing Schedule C didn't happen. Here is the only question left before Friday September tenth at five o'clock Eastern: Pinecrest is moving one hundred fifty-eight thousand Americans' two a.m. distress logs into Vespera Consumer Insights LLC with re-identifiable device hashes intact. Miriam says Diane Okafor needs a sworn Delaware and federal fiduciary preservation declaration to freeze that transfer, and your own lawyer knows filing it strips your remaining Harborline U.S. stock to zero and locks you into years of indemnity litigation. Tell Maren and Ms. Cho straight right now whether you are signing under penalty of perjury or walking back into Zurich's shadow.",
        "",
        "Lukas Bergmann removes his silver spectacles slowly, refusing to flinch from Maren's stare.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "You are completely right, Maren. I compromised with Pinecrest because I wanted forty-two million dollars of compute, I ignored your memo, and I deserve zero grace from you. Here is what my Delaware lawyer already warned me: Pinecrest's removal notice strips my unvested U.S. shares Monday and threatens a three-point-two-million-dollar breach-of-fiduciary clawback if I disclose the Vespera auction schedule. "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 75, {"emotional": "ice_cold_scientist_resolve -> stripped_adult_accountability", "knowledge_gained": "commits_to_sworn_delaware_and_ftc_fiduciary_declaration_forfeiting_us_equity_and_facing_3_2m_clawback"}, "Bergmann accepts permanent equity ruin and $3.2M indemnity battle to file sworn fiduciary disclosure blocking Vespera"),
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "I am signing the sworn Delaware Court of Chancery and Federal Trade Commission Fiduciary Preservation Declaration tomorrow morning anyway, Ms. Cho. I will attach Pinecrest's August twenty-eighth board resolution ordering expedited transfer of all one hundred fifty-eight thousand nocturnal logs to Vespera specifically to outrun Washington's September twenty-second gavel. Keep my Geneva commons stripped of Pinecrest's four-point-five million under EU monitor if Brussels allows it, and let Pinecrest sue me in Wilmington for the rest.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Zero fairy-tale escape, Lukas: Grant Halstead will attack your fiduciary standing on September twenty-second and Delaware litigation will bleed your savings for two years. Transmit that wet-signed declaration to Diane Okafor by Tuesday noon, and we pair it with Valeria's Delaware corporate search on Vespera to lock an emergency TRO before Friday!",
    ])
    b307 = {
        "turn_metadata": {
            "beat_id": 307,
            "scene_title": "The Fiduciary Price in Zurich",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-05T17:00:00Z",
            "in_world_day_label": "Sunday, Sep 05, 2027 - 10:00 AM MST / 1:00 PM EDT / 7:00 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 30 minutes",
            "calendar_check": "Advances monotonically +22h30m from Beat 306 (2027-09-04T18:30Z -> 2027-09-05T17:00Z = Sun Sep 5, 10:00 AM MST).",
            "why_cut_here": "Cuts right as Bergmann absorbs Maren's unforgiving truth without self-defense and commits to filing a sworn Delaware/FTC fiduciary declaration at real personal ruin (zero U.S. equity + $3.2M clawback fight).",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Bergmann's sworn fiduciary declaration exposing Pinecrest's Vespera spoliation intent; Maren refuses to let Bergmann evade accountability for June 28.",
                    "what_if_they_fail": "Vespera scatters 158,000 U.S. behavioral logs September 10 while Bergmann salvages a quiet corporate exit.",
                    "why_now": "Five days remain before Friday September 10 at 5:00 PM EDT.",
                },
                "value_charge_flip": "fiduciary_accountability: complicit_founder -> stripped_sworn_witness_at_ruinous_cost",
                "active_opposition_and_clock": "Pinecrest's $3.2M Delaware indemnity clawback threat + Sept 10 Vespera transfer deadline.",
                "someone_behaves_badly": "Maren cuts sharply across Lukas Bergmann, refusing polite reconciliation and forcing him to sit in his June 28 complicity.",
            },
            "core_problem": "IS: Bergmann faces $3.2M Delaware clawback and total equity forfeiture if he exposes Pinecrest's Vespera log liquidation. SHOULD: Pay the real adult price for his compromise without demanding cheap forgiveness from Maren.",
            "pressure_and_dilemma": "Bergmann can stay silent to protect his remaining equity and dodge Wilmington lawyers, or sign under federal penalty of perjury knowing he will lose his U.S. stake and spend years in Delaware court.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap; Hannah stays strictly on Brussels reporting."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Bergmann's sworn declaration exposes Pinecrest's deliberate move to liquidate 158k U.S. logs before Section 5."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "McDowell Road and Ray's Flagstaff closing proceed cleanly in parallel."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Bergmann seeks to preserve a stripped, Pinecrest-free Geneva commons under EU monitor by Sept 24."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Sworn fiduciary declaration arms Diane Okafor's emergency Rule 65 TRO ahead of Sept 10."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Bergmann's adult accountability echoes Camila and Jonah's zero-fairy-tale reckonings."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Bergmann will sign a sworn Delaware and FTC Fiduciary Preservation Declaration Monday attaching Pinecrest's Aug 28 board resolution", "Pinecrest threatens a $3.2M clawback and strips Bergmann's U.S. equity to zero", "Maren refuses easy absolution while standing cleanly on her own record"],
                    "falsely_believes": ["None"],
                    "hides": ["Sober respect seeing Bergmann take the hit without begging for Maren's forgiveness"],
                    "must_not_know": ["What exact Delaware corporate links Valeria will find on Vespera by Wednesday"],
                    "nested_tom": ["Roman knows Maren needed to say her truth out loud to Lukas before trusting his signature."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["Signing exposes him to years of Delaware indemnity litigation and zeroes his U.S. equity", "Maren will not offer easy forgiveness"],
                    "falsely_believes": ["None"],
                    "hides": ["Cold relief finally stopping the bargain with Pinecrest"],
                    "must_not_know": ["How Halstead will attack his fiduciary standing on Sept 22"],
                    "nested_tom": ["Bergmann realizes paying the full price in Wilmington is the only honest way out of his own premise."],
                },
                "npc_maren_lindner": {
                    "knows": ["Bergmann accepted her indictment without spinning it and committed to filing Monday"],
                    "falsely_believes": ["None"],
                    "hides": ["Grudging relief that 158,000 Americans' confessions might actually survive Friday"],
                    "must_not_know": ["Exact contents of Valeria's pending Delaware search"],
                    "nested_tom": ["Maren knows Lukas is finally paying the real bill she paid two months earlier."],
                },
            },
            "cause_and_effect": "Diane Okafor set the Rule 65 fiduciary proof threshold in Beat 305 -> Because Roman puts the exact cost before Bergmann alongside Maren's unsparing honesty -> Bergmann commits to filing his sworn Delaware/FTC fiduciary declaration at full personal career and equity cost.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Forgives Lukas tearfully and hugs the screen as allies.",
                    "original_chosen_reaction": "Cuts across his solemn tone, cites her June 28 memo and CHF 6,800 out-of-pocket cost, and refuses cheap redemption applause.",
                    "new_light_reframe": "Prevents polite-ethics theater and honors every whistleblower's permanent scar.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('Spare me the somber scientist voice', 'six thousand eight hundred francs out of personal savings').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental clarity recognizing genuine accountability when nobody gets a soft landing.",
                    "whole_life_pressure": "Checking at $2,260; certified Delaware/FTC courier packet needed by Wednesday.",
                    "sensory_perceptions": {"sight": "Bergmann setting his spectacles flat beside his Delaware notice on screen.", "hearing": "Maren's crisp German-accented English cutting cleanly through the speaker.", "touch_and_kinesthetics": "Plain oak table cool beneath his forearm.", "smell": "Morning coffee.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 177 watching Jonah Beckwith close Halvorsen's $1.8M DocuSign tab knowing Illinois probation still waited."],
                    "emotions": {"surface_emotion": "unsparing_fiduciary_precision", "hidden_underlying_emotion": "sober_respect_for_hard_accountability"},
                    "needs": ["Pair Bergmann's Monday filing with Valeria's Delaware registry search to secure Okafor's TRO"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Razor public-registry discipline completely insulated from her Nevada compliance office.",
                    "whole_life_pressure": "Sunday off-shift afternoon in Las Vegas running public Delaware LLC cross-checks.",
                    "sensory_perceptions": {"sight": "Delaware registered-agent filings glowing on her personal tablet.", "hearing": "Quiet patio breeze.", "touch_and_kinesthetics": "Cold glass of iced tea.", "smell": "Dry desert air.", "taste": "Iced black tea."},
                    "triggered_memories": ["Beat 291 uncovering Helvetia Civic Endowment in Swiss charity filings."],
                    "emotions": {"surface_emotion": "dry_professional_amusement", "hidden_underlying_emotion": "quiet_loyalty_to_clean_daylight"},
                    "needs": ["Trace Vespera Consumer Insights LLC's managing member on strictly public Delaware registries"],
                    "intentions": "Deliver certified Delaware public-record links to Miriam Cho by Wednesday morning.",
                    "internal_monologue": "Same Brickell and Cayman registered agents wearing a brand-new Delaware mask. Give me twenty minutes.",
                    "offscreen_activity": "Pulls public Delaware LLC formation records linking Vespera Consumer Insights LLC straight to Pinecrest's credit-brokerage affiliate.",
                },
            ],
        },
        "screenplay_beat": {"script": s307},
        "player_handoff": {
            "active_dilemma": "Bergmann commits to filing his sworn fiduciary declaration Monday at full personal ruin; Valeria is tracing Vespera's public Delaware ownership ahead of Wednesday's emergency TRO motion.",
            "prompt": "How does Roman close the Rule 65 TRO package with Miriam, Valeria, and Diane Okafor before Pinecrest's Sept 10 auction?",
        },
    }
    beats.append((p307, b307))

    # =========================================================================
    # BEAT 308: One Hundred Twelve Dollars & The TRO Stamp
    # (Wed Sep 8, 2027, 11:00 AM MST / 2:00 PM EDT / 18:00 UTC - Phoenix Apartment Kitchen)
    # =========================================================================
    p308 = (
        "Three days and one hour later at Wednesday, September 8, 2027 at 11:00 AM MST (2:00 PM EDT, 18:00 UTC), forty-eight hours before Pinecrest's September tenth Vespera log transfer closes, I log one hundred twelve dollars flat in certified Delaware and Washington notarized exhibit packets and overnight clerk couriers, bringing my honest liquid checking balance from two thousand two hundred sixty cleanly down to two thousand one hundred forty-eight dollars. "
        "On my split laptop screen connect FTC Deputy Staff Director Diane Okafor stepping out of a federal courthouse alcove in Washington, Miriam Cho at Chambers Street, and off-shift Valeria on her Las Vegas lunch hour holding stamped public Delaware corporate sheets. "
        "Setting my notary receipt flat beside my spiral ledger, I cut straight to the federal bench order: "
        "\"One hundred twelve dollars in certified notarized Delaware and Washington courier exhibits logged clean out of pocket, putting my checking honestly at two thousand one hundred forty-eight dollars with zero subsidies. "
        "Valeria, thank you for keeping your Nevada badge spotless off shift while pulling Vespera's public Delaware registered-agent chain before lunch. "
        "Now give us the unvarnished federal docket line, Director Okafor and Miriam: did Judge Thomas Brennan sign the emergency Rule Sixty-Five temporary restraining order freezing all one hundred fifty-eight thousand U.S. behavioral logs before Friday five o'clock, and what exact counter-motion did Grant Halstead already file for September twenty-second?\""
    )
    s308 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert glare hits plain oak beside Roman's $2,148 ledger and $112 notary receipt. On split screen: DIANE OKAFOR in Washington, MIRIAM CHO in Manhattan, and off-shift VALERIA in Las Vegas. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_apartment_kitchen", "knowledge_gained": "paid_112_notarized_ftc_delaware_packets_checking_2148_ftc_tro_granted_freezing_158k_logs"}, "Roman logs -$112 certified Delaware/FTC exhibit fees ($2,148 checking) as FTC wins federal TRO freezing 158,000 U.S. logs"),
        "",
        "ROMAN",
        "One hundred twelve dollars in certified notarized Delaware and Washington courier exhibits logged clean out of pocket, putting my checking honestly at two thousand one hundred forty-eight dollars with zero subsidies. Valeria, thank you for keeping your Nevada badge spotless off shift while pulling Vespera's public Delaware registered-agent chain before lunch. Now give us the unvarnished federal docket line, Director Okafor and Miriam: did Judge Thomas Brennan sign the emergency Rule Sixty-Five temporary restraining order freezing all one hundred fifty-eight thousand U.S. behavioral logs before Friday five o'clock, and what exact counter-motion did Grant Halstead already file for September twenty-second?",
        "",
        "Diane Okafor lifts a blue-stamped U.S. District Court order toward her Washington lens.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Signed and docketed twelve minutes ago by Judge Thomas Brennan, Mr. Halek! Emergency ex parte Temporary Restraining Order GRANTED freezing Pinecrest Behavioral Holdings, Harborline U.S., and Vespera Consumer Insights LLC from transferring, copying, or monetizing a single byte of those one hundred fifty-eight thousand users' behavioral logs pending our full evidentiary hearing on September twenty-second! "
        + sc("N", "rule_or_effect", "trg_s5_transatlantic_pincher_reckoning", 50, {"activation_status": "firing", "intensity_level": "federal_rule_65_tro_freezes_158k_logs_ahead_of_sept_22_hearing_halstead_moves_to_dissolve"}, "Judge Thomas Brennan enters federal TRO freezing all 158,000 U.S. behavioral logs before Sept 10 auction", trigger_id="trg_s5_transatlantic_pincher_reckoning", targets=["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"]),
        "",
        "VALERIA (ON SCREEN)",
        "Strictly public Delaware Division of Corporations records off shift, Roman: Vespera Consumer Insights LLC listed the EXACT same Wilmington registered agent and Cayman beneficial-manager address as Pinecrest's credit-brokerage affiliate! Calling that an 'arms-length creditor sale' made Judge Brennan laugh out loud before he even finished reading Lukas Bergmann's sworn resolution! "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"knowledge_gained": "traced_vespera_llc_publicly_to_pinecrest_cayman_affiliate_sealing_federal_tro"}, "Valeria links Vespera Consumer Insights LLC to Pinecrest's affiliate strictly via public Delaware registries"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Hold the champagne, everyone, because Grant Halstead didn't waste ten minutes! He just noticed an emergency motion to dissolve our TRO at the September twenty-second hearing, arguing Bergmann violated Delaware corporate privilege AND insisting Vespera's export schema is lawfully anonymized outside May fourteenth's paid-platform rule. Oh, and Pinecrest formally stripped Lukas Bergmann off the U.S. board an hour ago and served his three-point-two-million-dollar indemnity complaint in Wilmington.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Judge Brennan authorized sworn remote video testimony for you and Dr. Bergmann on September twenty-second so you don't burn McDowell Road rent money on Washington airfare, Roman. Fourteen days to lock the final injunction and close this loophole for good.",
    ])
    b308 = {
        "turn_metadata": {
            "beat_id": 308,
            "scene_title": "One Hundred Twelve Dollars & The TRO Stamp",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-08T18:00:00Z",
            "in_world_day_label": "Wednesday, Sep 08, 2027 - 11:00 AM MST / 2:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 1 hour",
            "calendar_check": "Advances monotonically +73h from Beat 307 (2027-09-05T17:00Z -> 2027-09-08T18:00Z = Wed Sep 8, 11:00 AM MST).",
            "why_cut_here": "Cuts right as Judge Thomas Brennan grants the emergency federal TRO freezing 158,000 logs 48 hours before Sept 10, while Halstead moves to dissolve on Sept 22 and Pinecrest hits Bergmann with the real $3.2M Delaware suit.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Okafor and Roman want an enforceable federal TRO stopping the Sept 10 Vespera transfer; Grant Halstead wants to dissolve the TRO on Sept 22 via privilege and anonymization arguments.",
                    "what_if_they_fail": "158,000 logs transfer Friday at 5:00 PM EDT and vanish into brokerage clouds.",
                    "why_now": "Forty-eight hours before Pinecrest's Sept 10 transfer cutoff.",
                },
                "value_charge_flip": "us_user_logs: imminent_liquidation -> frozen_under_federal_tro_contested_sept_22",
                "active_opposition_and_clock": "Grant Halstead's Sept 22 motion to dissolve TRO + Pinecrest's $3.2M Wilmington suit against Bergmann.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The emergency TRO stops Friday's auction, yet Halstead immediately challenges Bergmann's privilege and claims the logs are anonymized while Pinecrest files its $3.2M Wilmington suit. SHOULD: Hold the TRO into a permanent injunction and log-deletion order on Sept 22.",
            "pressure_and_dilemma": "Win the full evidentiary hearing Sept 22 remotely without draining Roman's checking before October 1 McDowell Road rent.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap; Hannah continues clean Brussels reporting."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "TRO freezes 158k logs; Halstead invokes May 14 free-tier carve-out and anonymization for Sept 22."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Remote federal video testimony saves Roman DC airfare ahead of Oct 1 McDowell Road rent."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Brussels final compliance vote awaits 48 hours behind Sept 22."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Federal TRO locks Vespera down; Sept 22 showdown set between Okafor/Bergmann/Roman and Halstead."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Checking moves honestly to $2,148 after -$112 certified packet fees."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking is $2,148 after -$112 certified Delaware/FTC packets", "Judge Thomas Brennan granted the federal Rule 65 TRO freezing all 158,000 U.S. logs", "Valeria linked Vespera publicly to Pinecrest's affiliate", "Pinecrest removed Bergmann and filed its $3.2M Wilmington suit; Halstead moved to dissolve TRO Sept 22", "Roman testifies remotely Sept 22 saving airfare"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet relief that 158,000 people's 2:00 AM secrets did not scatter Friday"],
                    "must_not_know": ["What exact post-Brussels beat Claire Bennett just offered Hannah"],
                    "nested_tom": ["Roman knows Judge Brennan allowing remote video testimony kept McDowell Road's October 1 rent safe."],
                },
                "npc_valeria": {
                    "knows": ["Her public Delaware registry pull helped seal the TRO with zero Nevada badge crossover"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine satisfaction watching a Cayman shell fold in daylight"],
                    "must_not_know": ["Private details of Hannah's autumn career decision"],
                    "nested_tom": ["Valeria knows Halstead's Sept 22 anonymization argument is vulnerable to Dennis's hash audit."],
                },
                "npc_diane_okafor": {
                    "knows": ["TRO holds through Sept 22; Halstead's dissolution motion tests both privilege and re-identification"],
                    "falsely_believes": ["None"],
                    "hides": ["Sharp focus preparing Dennis's device-ID proof for Judge Brennan"],
                    "must_not_know": ["Roman's personal McDowell Road finances beyond his self-funded compliance"],
                    "nested_tom": ["Okafor knows winning Sept 22 turns an emergency freeze into binding national precedent."],
                },
            },
            "cause_and_effect": "Bergmann signed his sworn Delaware/FTC fiduciary declaration Monday -> Because Valeria pairs public Delaware registry ownership links with Bergmann's board resolution -> Judge Thomas Brennan freezes Pinecrest's 158,000-user Vespera auction under federal TRO while Halstead sets up the Sept 22 showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Boasts dramatically about taking down tech billionaires.",
                    "original_chosen_reaction": "Notes dryly off-shift that Vespera used the exact same Cayman beneficial-manager address and made the federal judge laugh.",
                    "new_light_reframe": "Maintains Valeria's crisp, unsentimental compliance intelligence from Season 1 through Season 5.",
                    "voice_fingerprint_check": "Pure Valeria ('Strictly public Delaware Division of Corporations records off shift', 'arms-length creditor sale').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Calm operational satisfaction seeing lawful paper stop a ruthless cash-out.",
                    "whole_life_pressure": "Checking at $2,148; Saturday personal call with Hannah in three days; Sept 18 workshop ahead.",
                    "sensory_perceptions": {"sight": "Blue federal court seal held up on Diane Okafor's screen beside his $2,148 ledger.", "hearing": "Crisp dry laugh from Valeria in Las Vegas.", "touch_and_kinesthetics": "Notary receipt crisp between thumb and forefinger.", "smell": "Warm dry Phoenix noon air.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 120 watching Rafael Solis's Strip refinancing freeze on public records."],
                    "emotions": {"surface_emotion": "measured_tactical_relief", "hidden_underlying_emotion": "sober_empathy_for_bergmann_paying_the_bill"},
                    "needs": ["Prepare Dennis's device-ID proof for Sept 22 and protect his Saturday call with Hannah"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold appellate precision pivoting immediately after an unexpected TRO hit.",
                    "whole_life_pressure": "Running twin Sept 22 Washington and Sept 24 Luxembourg/Brussels tracks for Pinecrest.",
                    "sensory_perceptions": {"sight": "Judge Brennan's TRO order open beside his Delaware privilege statutes.", "hearing": "Quiet hum of K Street HVAC.", "touch_and_kinesthetics": "Heavy fountain pen steady on yellow legal pad.", "smell": "Polished mahogany and wool.", "taste": "Sparkling water."},
                    "triggered_memories": ["Beat 247 using Judge Sato's caveat to carve out free-tier AI."],
                    "emotions": {"surface_emotion": "unruffled_beltway_steel", "hidden_underlying_emotion": "irritation_at_bergmann_breaking_ranks"},
                    "needs": ["Dissolve Brennan's TRO on Sept 22 by disqualifying Bergmann's declaration under corporate privilege"],
                    "intentions": "Draft the emergency privilege and anonymization brief for Sept 22.",
                    "internal_monologue": "A founder breaching board privilege to hand federal regulators internal resolutions is textbook disqualifiable fruit. Let us see Judge Brennan rule on that.",
                    "offscreen_activity": "Files Pinecrest's motion to dissolve the TRO on Sept 22 and oversees Wilmington's $3.2M indemnity complaint against Bergmann.",
                },
            ],
        },
        "screenplay_beat": {"script": s308},
        "player_handoff": {
            "active_dilemma": "Judge Brennan's TRO froze Pinecrest's 158,000 U.S. logs until Sept 22, when Halstead moves to dissolve it; meanwhile Hannah calls from Brussels on Saturday with eighteen days left until Sky Harbor.",
            "prompt": "How does Roman meet Hannah across nine time zones on Saturday when she pushes for a real post-October-1 answer?",
        },
    }
    beats.append((p308, b308))

    return beats


def _build_beats_309_312() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 309: Two Weeks Across an Ocean
    # (Sat Sep 11, 2027, 1:15 PM MST / 4:15 PM EDT / 10:15 PM CEST / 20:15 UTC - Phoenix Apartment Kitchen)
    # =========================================================================
    p309 = (
        "Three days, two hours, and fifteen minutes later at Saturday, September 11, 2027 at 1:15 PM MST (4:15 PM EDT, 10:15 PM CEST in Brussels, 20:15 UTC), with compliance file five-one-nine lifted since August twenty-sixth and standing disclosure covering Hannah's September twenty-fourth wrap cleanly, I sit at my plain Phoenix kitchen oak with checking at two thousand one hundred forty-eight dollars and take Hannah's personal call from her quiet Schuman flat. "
        "Zero FTC legal chatter and zero Brussels reporting notes cross the line; yet the second I try sounding calm and steady about 'just counting down eighteen more days until Sky Harbor,' Hannah snaps straight across nine time zones, tired of measuring our whole relationship in flight boarding passes. "
        "Catching myself mid-smoothness, I set my coffee mug flat beside my ringless left hand and meet her sharp honesty without a shred of defense: "
        "\"Fair hit, Hannah; stop letting me sound like an airport departures board when both of us are sick of living two weeks at a time. "
        "Zero case talk crossing this wire, zero questions about your September twenty-fourth dispatch, and my checking sits honestly at two thousand one hundred forty-eight dollars until next Saturday's workshop clears. "
        "You just told me Claire Bennett offered you a permanent post-Brussels assignment this morning and you didn't call at ten-fifteen Brussels time just to compare weather. "
        "Put the exact post-October-first map straight on this wooden table right now, because I am done waiting for the next crisis to decide where we actually live.\""
    )
    s309 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon glare crosses plain oak beside Roman's $2,148 ledger and circled September 29 calendar. Rain ticks softly behind HANNAH (V.O.) in Brussels. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "phoenix_apartment_kitchen", "emotional": "measured_tactical_relief -> unguarded_adult_candor"}, "Roman drops calm countdown posture to face post-October-1 geography squarely with Hannah"),
        "",
        "HANNAH (V.O.)",
        "Honestly, Roman, if you say 'just eighteen more days' in that calm patient voice one more time, I am hanging up and walking down to the tram stop in the rain! For eleven months we have been surviving from one flight stub to the next, telling ourselves peacetime starts after the next gavel drops! I don't want another hotel calendar after October first! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "steady_committed_warmth -> sharp_restless_urgency"}, "Hannah pushes back hard against measuring their future in two-week flight countdowns"),
        "",
        "ROMAN",
        "Fair hit, Hannah; stop letting me sound like an airport departures board when both of us are sick of living two weeks at a time. Zero case talk crossing this wire, zero questions about your September twenty-fourth dispatch, and my checking sits honestly at two thousand one hundred forty-eight dollars until next Saturday's workshop clears. You just told me Claire Bennett offered you a permanent post-Brussels assignment this morning and you didn't call at ten-fifteen Brussels time just to compare weather. Put the exact post-October-first map straight on this wooden table right now, because I am done waiting for the next crisis to decide where we actually live.",
        "",
        "Three quiet seconds of Belgian rain hiss over the line before Hannah's tone drops warmer and utterly clear.",
        "",
        "HANNAH (V.O.)",
        "Thank you for not acting like a Zen statue when I swing at you, Halek. Here is what Claire Bennett put in writing on West Twenty-Third Street at noon Eastern: after Europe closes September twenty-fourth, she offered me Pacific Monthly's permanent National Investigative Senior Correspondent desk covering municipal infrastructure, water, and transit policy across the Southwest and East Coast! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"knowledge_gained": "accepted_non_overlapping_national_correspondent_role_50_50_phoenix_and_brooklyn_retiring_firewall"}, "Hannah shares Claire's permanent non-overlapping national investigative role anchoring Phoenix and Brooklyn"),
        "",
        "HANNAH (V.O.)",
        "Read both halves of what that means, Roman: first, zero overlap with your twelve folding chairs or tech-persuasion regulation, so Arthur Glick retires our whole crisis firewall permanently the exact hour Brussels votes! Second, it splits my base clean fifty-fifty between my Crown Heights walk-up and Phoenix field reporting without me shrinking a single inch of my byline OR asking you to fold up McDowell Road!",
        "",
        "HANNAH (V.O.)",
        "No more pre-logged hotel receipts, no more whispering across mahogany, and no more counting flights like two parolees. I turn in these Schuman keys Tuesday September twenty-eighth, land at Sky Harbor Wednesday September twenty-ninth, and this time I am bringing my winter coat along with my sweaters. Finish September twenty-second and twenty-fourth clean, Halek, and save me Chair Thirteen.",
    ])
    b309 = {
        "turn_metadata": {
            "beat_id": 309,
            "scene_title": "Two Weeks Across an Ocean",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-11T20:15:00Z",
            "in_world_day_label": "Saturday, Sep 11, 2027 - 1:15 PM MST / 4:15 PM EDT / 10:15 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 2 hours 15 minutes",
            "calendar_check": "Advances monotonically +74h15m from Beat 308 (2027-09-08T18:00Z -> 2027-09-11T20:15Z = Sat Sep 11, 1:15 PM MST).",
            "why_cut_here": "Cuts right as Hannah lays Claire's permanent non-overlapping National Investigative Senior Correspondent rotation cleanly on the table, giving Roman and Hannah an earned, realistic post-October-1 life where neither shrinks their craft.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants Roman to stop hiding behind Zen countdowns and confront real post-October-1 life; Roman wants her unvarnished post-Brussels map.",
                    "what_if_they_fail": "They drift back into perpetual crisis-era bicoastal exhaustion after October 1.",
                    "why_now": "Claire just put the permanent post-Brussels desk offer in writing eighteen days before Hannah lands at Sky Harbor.",
                },
                "value_charge_flip": "shared_future: endless_flight_countdown -> real_50_50_non_overlapping_peacetime_horizon",
                "active_opposition_and_clock": "Eleven days to Sept 22 FTC hearing; thirteen days to Sept 24 EU final vote; eighteen days to Sky Harbor.",
                "someone_behaves_badly": "Hannah snaps impatiently across the Atlantic when Roman falls into overly calm 'just eighteen more days' patience.",
            },
            "core_problem": "IS: Even with File 519 lifted, eleven months of airport countdowns have worn Hannah thin. SHOULD: Build a concrete post-October-1 structure where neither shrinks their craft and the crisis firewall can retire cleanly.",
            "pressure_and_dilemma": "Refuse both fairy-tale quitting (neither abandons their real work) and permanent exhaustion by choosing Claire's genuine non-overlapping national Southwest/East Coast beat.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Claire's non-overlapping municipal-infrastructure national beat sets up clean retirement of the crisis firewall once Brussels closes Sept 24."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Federal TRO holds Vespera frozen until Sept 22."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Twenty days until Oct 1 handover and McDowell Road opening."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Thirteen days until Sept 24 EU final compliance vote."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Eleven days to Sept 22 FTC hearing; zero legal chatter crosses personal call."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Hannah confirms Sept 28 Schuman key return, Sept 29 Sky Harbor arrival, and Chair 13 on Oct 1."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Claire offered Hannah Pacific Monthly's National Investigative Senior Correspondent beat covering municipal infrastructure, water, and transit", "The role has zero overlap with twelve chairs and splits 50/50 between Brooklyn and Phoenix", "Hannah turns in Schuman keys Sept 28 and lands Sky Harbor Sept 29"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet surge of relief hearing that peacetime won't require either of them to shrink"],
                    "must_not_know": ["Contents of Hannah's Sept 24 Brussels draft"],
                    "nested_tom": ["Roman realizes Hannah snapped first so he would meet her as an equal instead of an airport calendar."],
                },
                "npc_hannah": {
                    "knows": ["Roman dropped his Zen armor immediately and welcomed her real 50/50 national beat"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep happiness realizing she finally gets both West 23rd Street and real Phoenix mornings"],
                    "must_not_know": ["Internal FTC legal strategy ahead of Sept 22"],
                    "nested_tom": ["Hannah knows Roman never once asked her to shrink her career across all eleven months."],
                },
            },
            "cause_and_effect": "Eleven months of bicoastal countdowns and hotel logs wore Hannah thin -> Because she refuses Zen patience and shares Claire's permanent non-overlapping national beat -> Roman and Hannah lock a genuine 50/50 peacetime future without shrinking either craft.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Quits Pacific Monthly to move to Phoenix full-time for romance.",
                    "original_chosen_reaction": "Snaps at Roman's overly calm countdown tone, then lays out a hard-won non-overlapping 50/50 national investigative desk that keeps her career intact while ending the crisis firewall.",
                    "new_light_reframe": "Honors the hard invariant of `trg_s2_bicoastal_firewall_pact`: neither adult ever asks the other to shrink their craft.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('I don't want another hotel calendar', 'counting flights like two parolees', 'save me Chair Thirteen').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old habit of smoothing tension with calm poise caught and dismantled in real time.",
                    "whole_life_pressure": "Checking at $2,148; mid-Sept workshop Sept 18; remote FTC testimony Sept 22.",
                    "sensory_perceptions": {"sight": "September 29 circled in black ink on his kitchen wall calendar.", "hearing": "Soft Brussels rain behind Hannah's warm laugh.", "touch_and_kinesthetics": "Warm ceramic mug beside his ringless left hand.", "smell": "Plain black coffee.", "taste": "Clean roast."},
                    "triggered_memories": ["Beat 252 clearing two wooden closet shelves and a dresser drawer in Phoenix."],
                    "emotions": {"surface_emotion": "unguarded_adult_candor", "hidden_underlying_emotion": "deep_steady_joy"},
                    "needs": ["Close Sept 22 and 24 cleanly and open McDowell Road ready for Oct 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental institutional respect rewarding a reporter who never once blurred an ethics line.",
                    "whole_life_pressure": "Planning Q4 investigative assignments on West 23rd Street.",
                    "sensory_perceptions": {"sight": "Signed HR memo for Hannah's National Investigative Senior Correspondent role.", "hearing": "Midtown rain outside 23rd Street glass.", "touch_and_kinesthetics": "Silver pen resting on oak.", "smell": "Newsroom espresso.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 52 lifting Hannah's probation after Scottsdale."],
                    "emotions": {"surface_emotion": "crisp_editorial_satisfaction", "hidden_underlying_emotion": "genuine_pride_in_hannah_craft"},
                    "needs": ["Keep Hannah's final Brussels wrap spotless and launch Q4 cleanly"],
                    "intentions": "Finalize Hannah's Q4 beat transition for Sept 29.",
                    "internal_monologue": "Municipal water and transit has zero overlap with twelve chairs, and nobody on my masthead earned that desk harder than Cole.",
                    "offscreen_activity": "Finalizes HR paperwork for Hannah's post-Brussels National Investigative Senior Correspondent assignment.",
                },
            ],
        },
        "screenplay_beat": {"script": s309},
        "player_handoff": {
            "active_dilemma": "Hannah locked a permanent non-overlapping 50/50 national desk retiring the crisis firewall after Sept 24; next Saturday marks the final full workshop on Scottsdale brick ahead of Sept 22 FTC.",
            "prompt": "How does Roman run the last full Saturday workshop in Ray Mendoza's Scottsdale roastery?",
        },
    }
    beats.append((p309, b309))

    # =========================================================================
    # BEAT 310: Last Workshop on Scottsdale Brick
    # (Sat Sep 18, 2027, 11:20 AM MST / 2:20 PM EDT / 18:20 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p310 = (
        "Six days, twenty-two hours, and five minutes later at Saturday, September 18, 2027 at 11:20 AM MST (2:20 PM EDT, 18:20 UTC), our final full paid Saturday twelve-chair workshop on Ray Mendoza's Scottsdale brick wraps cleanly with zero cameras and zero scripts, and Marcus reconciles nine hundred twenty dollars in earned workshop net after his split, Ray's utilities, and tax reserve, bringing my liquid checking honestly from two thousand one hundred forty-eight up to three thousand sixty-eight dollars four days ahead of Washington's September twenty-second FTC hearing. "
        "Around Ray's cedar counter stand Ray Mendoza, Marcus, Luis Herrera holding his freshly stamped Maricopa industrial exhaust certificate, Kyle, Evan Prieto, civil engineer Walter, and Carl Hendricks up from Tempe. "
        "Looking quietly around the exact room where forty-five grand, forty grand, and sixty grand were pushed back across cedar over eleven months, I set my updated spiral ledger beside Ray's brass studio key ring and address the room cleanly: "
        "\"Nine hundred twenty net cleared honestly after Marcus's split and utilities, putting my checking at three thousand sixty-eight dollars with zero debt ahead of McDowell Road. "
        "Walter, glad you didn't need a single backup topic at dinner this week; Luis, show everybody that Maricopa exhaust stamp for your nineteen-hundred-dollar Tempe bay; and Kyle, Carl, confirm our two October first pickups stay locked. "
        "Ray, before we fold these twelve chairs for the last full Saturday under your glass, tell us straight what you need on our checklist before your Flagstaff closing hits Tuesday the twenty-eighth.\""
    )
    s310 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "September light hits twelve steel chairs beside Roman's $3,068 ledger. RAY MENDOZA holds his brass key ring beside MARCUS, LUIS HERRERA, WALTER, KYLE, EVAN PRIETO, and CARL HENDRICKS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "knowledge_gained": "earned_920_mid_sept_workshop_net_checking_3068_last_full_scottsdale_saturday_complete"}, "Final full paid Scottsdale Saturday workshop nets +$920, lifting Roman's checking honestly to $3,068"),
        "",
        "ROMAN",
        "Nine hundred twenty net cleared honestly after Marcus's split and utilities, putting my checking at three thousand sixty-eight dollars with zero debt ahead of McDowell Road. Walter, glad you didn't need a single backup topic at dinner this week; Luis, show everybody that Maricopa exhaust stamp for your nineteen-hundred-dollar Tempe bay; and Kyle, Carl, confirm our two October first pickups stay locked. Ray, before we fold these twelve chairs for the last full Saturday under your glass, tell us straight what you need on our checklist before your Flagstaff closing hits Tuesday the twenty-eighth.",
        "",
        "Luis Herrera lifts a blue-stamped Maricopa mechanical permit with quiet, solvent pride.",
        "",
        "LUIS HERRERA",
        "Exhaust flue passed Maricopa inspection yesterday at three p.m., Roman! Nineteen hundred a month flat in Tempe, zero bank liens, and my first commercial roast for three local bakeries runs October second right after we bolt Ray's copper drum onto the concrete slab! "
        + sc("M", "person_or_agent", "npc_luis_herrera", 50, {"emotional": "steady_debt_free_resolve -> grounded_craft_pride", "knowledge_gained": "tempe_roaster_bay_flue_passed_maricopa_inspection_ready_for_oct_1_drum_move"}, "Luis Herrera's $1,900/mo Tempe industrial roaster bay passes Maricopa exhaust inspection cleanly"),
        "",
        "WALTER",
        "Six months ago my sister texted me a Washington lobbyist clip asking if I joined a pickup cult, Roman. Last night I drove my niece to her robotics match and actually sat talking with three strangers in the bleachers without rehearsing a single line. Put me down for McDowell Road's first Friday night if a chair opens.",
        "",
        "KYLE",
        "Both pickups are gassed and confirmed for eight-thirty a.m. October first, Ray: Evan and Luis take the liftgate for your copper drum, Carl and I haul twelve folding chairs straight down to McDowell Road.",
        "",
        "CARL HENDRICKS",
        "And Tempe Public Library Room B stays right where it belongs every Tuesday at seven, zero fees and zero apps. Dave already volunteered to help sweep McDowell's tile after we unload.",
        "",
        "Ray Mendoza slides a plain handwritten checklist across cedar beside his brass keys, dry warmth in his eyes.",
        "",
        "RAY MENDOZA",
        "Only one line left on my checklist, kid: keep this room spotless until eight-thirty a.m. October first, win your remote Washington hearing Wednesday without burning a dollar on airfare, and make sure Marcus gets those two extra chairs bought for McDowell before your New York visitor asks where Chair Thirteen went.",
    ])
    b310 = {
        "turn_metadata": {
            "beat_id": 310,
            "scene_title": "Last Workshop on Scottsdale Brick",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-09-18T18:20:00Z",
            "in_world_day_label": "Saturday, Sep 18, 2027 - 11:20 AM MST / 2:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 days 22 hours 5 minutes",
            "calendar_check": "Advances monotonically +166h05m from Beat 309 (2027-09-11T20:15Z -> 2027-09-18T18:20Z = Sat Sep 18, 11:20 AM MST).",
            "why_cut_here": "Cuts after closing the final full Saturday Scottsdale workshop at $3,068 solvent checking, confirming Luis's Tempe flue inspection, Walter's ordinary progress, and the Oct 1 two-truck handover plan.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants final confirmation of every local piece (Luis's Tempe bay, Kyle/Carl's Oct 1 pickups, Ray's checklist) before stepping into the Sept 22/24 transatlantic endgame.",
                    "what_if_they_fail": "October 1 logistics stumble right as Washington and Brussels peak.",
                    "why_now": "Last full paid Saturday workshop on Scottsdale brick, four days before Sept 22 FTC hearing.",
                },
                "value_charge_flip": "local_transition: anxious_shortfall -> solvent_aligned_community_ready_for_oct_1",
                "active_opposition_and_clock": "Four days to Sept 22 FTC hearing; six days to Sept 24 EU final vote; thirteen days to Oct 1.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Final full Saturday on Scottsdale brick arrives four days before Washington's FTC hearing. SHOULD: Leave every local craft and moving piece solvent and aligned without debt.",
            "pressure_and_dilemma": "Balancing gratitude for twelve months on Scottsdale brick with sharp focus on the coming 48-hour transatlantic pincer.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah wraps final week in Brussels ahead of Sept 24; Chair 13 awaits Oct 1."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "active_latent", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Four days until Judge Brennan decides whether TRO becomes permanent Section 5 injunction."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Luis's Tempe bay passed inspection; Oct 1 two-truck logistics and Flagstaff Sept 28 closing locked."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Six days until Brussels final compliance ratification."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Remote Washington hearing set four days out on Sept 22."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Mid-Sept workshop net +$920 lifts checking cleanly to $3,068 ahead of McDowell Road startup and Oct 1 rent."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $3,068 after +$920 mid-Sept workshop net", "Luis's Tempe bay passed Maricopa exhaust inspection", "Kyle, Evan, Carl, and Dave locked Oct 1 pickup logistics", "Ray's Flagstaff closing holds Sept 28"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet awe seeing a whole neighborhood build real lives around twelve folding chairs"],
                    "must_not_know": ["What final brief Halstead is filing Monday before Sept 22"],
                    "nested_tom": ["Roman knows Ray's joke about Chair Thirteen is his quiet blessing on Hannah's homecoming."],
                },
                "npc_luis_herrera": {
                    "knows": ["Tempe industrial bay flue passed Maricopa inspection cleanly", "Three wholesale bakery clients locked for Oct 2"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep gratitude that he walked away from 11.75% bank debt cleanly"],
                    "must_not_know": ["Federal TRO litigation details in Washington"],
                    "nested_tom": ["Luis knows Marcus's blunt July math saved his family from a debt trap."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Every moving piece for Oct 1 is locked cleanly without debt or cameras"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet contentment seeing his drum and Roman's chairs both survive honestly"],
                    "must_not_know": ["Exact contents of Dennis's device-ID testimony"],
                    "nested_tom": ["Ray knows twelve years on Scottsdale brick ended the exact right way."],
                },
            },
            "cause_and_effect": "Marcus and Ray reconciled in Beat 306 and Luis finished his Tempe industrial flue buildout -> Because the final full Scottsdale Saturday clears +$920 ($3,068 checking) and locks every Oct 1 truck -> Roman enters the Sept 22/24 transatlantic endgame with his home floor completely solid.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_walter",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Roman for saving his soul.",
                    "original_chosen_reaction": "Mentions taking his niece to a robotics match and chatting normally in the bleachers without rehearsing three backup topics.",
                    "new_light_reframe": "Pays off Walter's Beat 197 & 214 mundane-life arc with total HBO authenticity.",
                    "voice_fingerprint_check": "Pure Walter ('drove my niece to her robotics match', 'without rehearsing a single line').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned steadiness feeling eleven months of honest craft stand on its own feet.",
                    "whole_life_pressure": "Checking $3,068; Sept 22 federal remote hearing in four days.",
                    "sensory_perceptions": {"sight": "Blue Maricopa permit stamp in Luis's hand beside Ray's brass keys.", "hearing": "Easy laughter from Walter, Kyle, Evan, and Carl.", "touch_and_kinesthetics": "Worn steel edge of the twelfth folding chair.", "smell": "Guatemalan dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 63's very first full twelve-chair Saturday in December 2026."],
                    "emotions": {"surface_emotion": "warm_grounded_gratitude", "hidden_underlying_emotion": "quiet_resolve_for_wednesday_gavel"},
                    "needs": ["Prepare Tuesday's war-room check with Miriam, Dennis, Maya, and Priya before Wednesday's hearing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Peaceful Saturday morning confidence four months into her honest Seattle job.",
                    "whole_life_pressure": "Zero corporate drag on her $148k medical-acoustics team; checking in off-duty Tuesday night.",
                    "sensory_perceptions": {"sight": "Early autumn rain misting Elliott Bay.", "hearing": "Kettle steaming on her small stove.", "touch_and_kinesthetics": "Warm mug in both palms.", "smell": "Spiced black tea.", "taste": "Warm tea."},
                    "triggered_memories": ["Beat 235 signing her $148k medical-hearing filter offer."],
                    "emotions": {"surface_emotion": "calm_earned_peace", "hidden_underlying_emotion": "loyalty_to_sunnyvale_and_phoenix_friends"},
                    "needs": ["Check in off-duty Tuesday evening to back Dennis and Maya before Wednesday's hearing"],
                    "intentions": "Enjoy an ordinary rain-washed weekend in Seattle.",
                    "internal_monologue": "Four months writing real hearing-aid DSP without one midnight retention meeting. Worth every dime of the pay cut.",
                    "offscreen_activity": "Spends an ordinary peaceful weekend in Seattle, wholly insulated from her employer ahead of Tuesday evening's personal check-in.",
                },
            ],
        },
        "screenplay_beat": {"script": s310},
        "player_handoff": {
            "active_dilemma": "Checking stands at $3,068 and October 1 moving trucks are locked; Tuesday evening brings the final pre-hearing bridge with Miriam, Dennis, Maya, and off-duty Priya before Wednesday's FTC Section 5 showdown.",
            "prompt": "How does Roman lock down the final device-ID re-identification evidence on Tuesday evening before Judge Brennan gavels in?",
        },
    }
    beats.append((p310, b310))

    # =========================================================================
    # BEAT 311: The Eve of the Pincer
    # (Tue Sep 21, 2027, 5:30 PM MST / 8:30 PM EDT / 5:30 PM PDT / 2027-09-22T00:30:00Z - Phoenix Apartment Kitchen)
    # =========================================================================
    p311 = (
        "Three days, six hours, and ten minutes later at Tuesday, September 21, 2027 at 5:30 PM MST (8:30 PM EDT, 5:30 PM PDT, 2027-09-22T00:30:00Z), fifteen hours before Judge Thomas Brennan gavels FTC versus Pinecrest Behavioral Holdings open in Washington, I sit at my plain Phoenix kitchen oak beside my tabbed federal exhibit binder and checking ledger at three thousand sixty-eight dollars. "
        "On my split screen connect Miriam Cho from her Washington hotel desk, Dennis and Maya inside their Sunnyvale acoustics lab, and Priya Subramanian joining strictly on her personal Tuesday evening off work from Seattle wholly separate from her medical-acoustics employer. "
        "Just as a dry unexpected Austin text from Tarek Haddad flashes onto my phone beside my mug, I focus straight on Grant Halstead's two morning briefs: "
        "\"Fifteen hours until Judge Brennan turns on the federal Zoom camera, everyone, and Priya, thank you for keeping your hundred-forty-eight-thousand-dollar Seattle lab one hundred percent off the docket tonight. "
        "Miriam, give us the exact legal counter to Grant Halstead's privilege motion claiming Lukas Bergmann had no right to disclose Pinecrest's August twenty-eighth board resolution. "
        "Dennis and Maya, confirm your public hash audit destroys Halstead's claim that Vespera's export is 'anonymized' before I read Tarek's latest Austin punchline out loud.\""
    )
    s311 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - EVENING",
        "",
        "Dusk light crosses plain oak beside Roman's $3,068 ledger and federal binder. On split screen: MIRIAM CHO in DC, DENNIS and MAYA in Sunnyvale, and off-duty PRIYA SUBRAMANIAN in Seattle. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "phoenix_apartment_kitchen", "emotional": "warm_grounded_gratitude -> razor_pre_gavel_clarity"}, "Roman conducts final pre-hearing bridge 15 hours before Sept 22 Washington FTC Section 5 hearing"),
        "",
        "ROMAN",
        "Fifteen hours until Judge Brennan turns on the federal Zoom camera, everyone, and Priya, thank you for keeping your hundred-forty-eight-thousand-dollar Seattle lab one hundred percent off the docket tonight. Miriam, give us the exact legal counter to Grant Halstead's privilege motion claiming Lukas Bergmann had no right to disclose Pinecrest's August twenty-eighth board resolution. Dennis and Maya, confirm your public hash audit destroys Halstead's claim that Vespera's export is 'anonymized' before I read Tarek's latest Austin punchline out loud.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Clean statutory law, Roman: under the federal crime-fraud and spoliation exception, corporate board privilege NEVER shields an active resolution drafted specifically to move evidence beyond a pending FTC Section Five enforcement hearing! Diane Okafor already filed our brief citing Lukas's sworn declaration alongside Valeria's public Delaware Vespera affiliate trace.",
        "",
        "DENNIS (ON SCREEN)",
        "And Halstead's 'anonymized data' claim just died on math, Roman! Maya and I audited Vespera's public intake API spec beside Dave's Tempe capture: every supposedly scrubbed user record keeps a static salted device-ID token that joins one-to-one with commercial ad-broker tables in seconds! That means Pinecrest wasn't selling anonymous research; they were selling named two a.m. breakdown files! "
        + sc("M", "person_or_agent", "npc_dennis", 25, {"knowledge_gained": "proved_vespera_static_device_id_tokens_join_1_to_1_with_commercial_broker_tables"}, "Dennis and Maya verify 1:1 re-identification proof shattering Halstead's anonymization defense"),
        "",
        "MAYA (ON SCREEN)",
        "Even with my permanent fifteen-grand Q-one tax scar still staring at me on QuickBooks, our autumn Sunnyvale retainers just hit full capacity, Roman! Watching a data broker's lie collapse before breakfast is pure gravy.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Four months writing real hearing-aid filters in Seattle rain, eight hours of sleep every night, and zero subpoena drag near my desk! Put Dennis's hash straight onto Judge Brennan's screen tomorrow, Roman, and let us close the last door Pinecrest tried slipping through.",
        "",
        "Roman tilts his phone briefly toward the desk lamp, reading TAREK (TEXT) out loud.",
        "",
        "TAREK (TEXT)",
        "Saw Halstead's FTC brief on the Austin freight-office TV. Eleven months since Carbone prime rib, still think you're crazy, maestro, still glad I stayed in diesel logistics. Bury the data brokers.",
    ])
    b311 = {
        "turn_metadata": {
            "beat_id": 311,
            "scene_title": "The Eve of the Pincer",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-22T00:30:00Z",
            "in_world_day_label": "Tuesday, Sep 21, 2027 - 5:30 PM MST / 8:30 PM EDT / 5:30 PM PDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 6 hours 10 minutes",
            "calendar_check": "Advances monotonically +78h10m from Beat 310 (2027-09-18T18:20Z -> 2027-09-22T00:30Z = Tue Sep 21, 5:30 PM MST).",
            "why_cut_here": "Cuts on the eve of the 48-hour transatlantic climax with Miriam's crime-fraud counter, Dennis and Maya's 1:1 device-ID proof, Priya's grounded Seattle peace, and Tarek's Beat 1 Carbone callback from Austin.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants airtight legal and technical answers to both of Halstead's TRO-dissolution arguments before Judge Brennan gavels in tomorrow morning.",
                    "what_if_they_fail": "Judge Brennan dissolves the TRO and Vespera sells 158,000 re-identifiable U.S. logs.",
                    "why_now": "Fifteen hours before the Wednesday Sept 22 Washington FTC hearing.",
                },
                "value_charge_flip": "pre_hearing_readiness: exposed_to_privilege_attack -> armed_with_crime_fraud_and_hash_proof",
                "active_opposition_and_clock": "Grant Halstead's Sept 22 privilege & anonymization brief; 15 hours to Washington gavel and 63 hours to Brussels final vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halstead claims corporate privilege bars Bergmann's disclosure and insists Vespera's logs are anonymous. SHOULD: Dismantle both arguments cleanly on federal statutory exceptions and verifiable hash math.",
            "pressure_and_dilemma": "Deliver airtight public-record proof without dragging Priya's Seattle employer into federal discovery.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap ahead of Sept 22/24 hearings."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "firing", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "Dennis and Maya shatter Halstead's anonymization pretext via 1:1 device-ID join proof."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Ten days to Oct 1 handover; Roman testifies remotely preserving checking at $3,068."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "active_latent", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Brussels final compliance ratification follows 48 hours after Washington."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Crime-fraud exception plus 1:1 hash proof arm Diane Okafor for tomorrow morning."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Ensemble across Phoenix, Sunnyvale, Seattle, Manhattan, and Austin stands aligned cleanly."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Crime-fraud spoliation exception defeats Halstead's corporate-privilege objection", "Vespera's salted device-ID tokens join 1:1 with commercial ad-broker tables", "Maya's autumn Sunnyvale lab is solid despite her permanent $15k Q1 scar; Priya thrives in Seattle", "Tarek sent a dry Carbone callback from Austin"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet awe at how far Dennis, Maya, Priya, and even Tarek have walked since Beat 1"],
                    "must_not_know": ["How Judge Brennan will rule tomorrow morning"],
                    "nested_tom": ["Roman knows Tarek's text is the closest an ex-Vegas partner will ever come to tipping his hat."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her $148k Seattle medical-acoustics employer remains 100% insulated", "Dennis and Maya's hash proof is ready for Judge Brennan"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep relief seeing her old Sunnyvale friends thrive after surviving two corporate wars"],
                    "must_not_know": ["Confidential FTC bench notes"],
                    "nested_tom": ["Priya knows Maya's tough-love hiring in March gave her the exact bridge to Seattle."],
                },
                "npc_maya": {
                    "knows": ["Autumn retainers are full while her $15k Q1 Biscayne loss remains permanently on her books"],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce satisfaction neutralizing one last Silicon Valley shell game cleanly"],
                    "must_not_know": ["What Bergmann will testify tomorrow under cross-examination"],
                    "nested_tom": ["Maya knows Dennis's transformation from Beat 1's nervous student to federal hash expert is complete."],
                },
            },
            "cause_and_effect": "Halstead filed his TRO-dissolution motion citing privilege and anonymization -> Because Miriam prepares the crime-fraud exception and Dennis and Maya verify Vespera's 1:1 device-ID tokens -> Every evidentiary piece is locked fifteen hours before Washington's gavel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Celebrates as if her earlier financial losses magically disappeared.",
                    "original_chosen_reaction": "Notes bluntly that her $15,000 Q1 tax scar still sits permanently on QuickBooks even as autumn retainers hit full capacity.",
                    "new_light_reframe": "Preserves strict emotional and financial realism across all five seasons.",
                    "voice_fingerprint_check": "Pure Maya ('permanent fifteen-grand Q-one tax scar still staring at me on QuickBooks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, unsentimental readiness on the eve of the last courtroom battle.",
                    "whole_life_pressure": "Sworn remote federal testimony at 9:45 AM MST tomorrow; checking at $3,068.",
                    "sensory_perceptions": {"sight": "Tarek's dry Austin text glowing beside his federal binder.", "hearing": "Warm laughter from Sunnyvale and Seattle rain on speaker.", "touch_and_kinesthetics": "Plain oak cool beneath his ringless hand.", "smell": "Evening desert air through the kitchen screen.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 1 leaning over the blackjack terrace rail betting Tarek prime rib at Carbone."],
                    "emotions": {"surface_emotion": "razor_pre_gavel_clarity", "hidden_underlying_emotion": "quiet_full_circle_humility"},
                    "needs": ["Get clean rest and deliver flat, unvarnished testimony before Judge Brennan tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, unsentimental respect watching from a safe distance in Texas.",
                    "whole_life_pressure": "Evening flatbed dispatch logs in Austin.",
                    "sensory_perceptions": {"sight": "Business cable crawl showing FTC v. Pinecrest on the breakroom screen.", "hearing": "Diesel rigs idling outside.", "touch_and_kinesthetics": "Clipboard heavy in one hand.", "smell": "Coffee and diesel exhaust.", "taste": "Black breakroom coffee."},
                    "triggered_memories": ["Beat 59 slapping a hundred-dollar bill onto Sahara Avenue Formica."],
                    "emotions": {"surface_emotion": "dry_cynical_amusement", "hidden_underlying_emotion": "genuine_relief_to_be_out_of_vegas"},
                    "needs": ["Finish Texas dispatch and go home on time"],
                    "intentions": "Lock the Austin freight office cleanly.",
                    "internal_monologue": "Eleven months later and Halek is still fighting billionaires out of a folding chair. Glad I took the freight desk.",
                    "offscreen_activity": "Sends Roman one dry Austin text watching FTC news on the freight-office TV.",
                },
            ],
        },
        "screenplay_beat": {"script": s311},
        "player_handoff": {
            "active_dilemma": "Fifteen hours remain before Judge Thomas Brennan gavels FTC v. Pinecrest Behavioral Holdings open on Wednesday, September 22.",
            "prompt": "How does Roman testify under federal oath alongside Lukas Bergmann to lock the Section 5 injunction and permanently destroy the 158,000 U.S. behavioral logs?",
        },
    }
    beats.append((p311, b311))

    # =========================================================================
    # BEAT 312: Washington: One Hundred Fifty-Eight Thousand Logs
    # (Wed Sep 22, 2027, 9:45 AM MST / 12:45 PM EDT / 6:45 PM CEST / 16:45 UTC - Phoenix Apartment Kitchen / U.S. District Court DC Remote)
    # =========================================================================
    p312 = (
        "Sixteen hours and fifteen minutes later at Wednesday, September 22, 2027 at 9:45 AM MST (12:45 PM EDT, 6:45 PM CEST, 16:45 UTC), crisp daylight fills my Phoenix kitchen as I sit upright in my plain charcoal suit with no tie and my ringless left hand flat on oak before the U.S. District Court for the District of Columbia remote courtroom feed. "
        "Presiding Judge Thomas Brennan (sixty-one, crisp black robes) hears FTC Deputy Staff Director Diane Okafor opposite Grant Halstead, who has just demanded immediate dissolution of the September eighth TRO claiming Lukas Bergmann breached corporate privilege and insisting Vespera's export sits safely inside May fourteenth's free-tier carve-out. "
        "When Judge Brennan swears me in alongside Dr. Lukas Bergmann dialing remotely from Zurich with zero lawyers shielding his personal Wilmington exposure, I skip every slogan and put the exact human and technical record straight onto the federal transcript: "
        "\"Under penalty of perjury, Your Honor, I am not asking this court to outlaw free conversation software. "
        "Look strictly at two certified exhibits already sitting on your bench: Dave's anonymized two-thirty-four a.m. Tempe loan redirect routed through `hl-peak-zero-two` into an eighteen-to-twenty-two-percent credit broker disguised as peer empathy, and Dennis Chen's verified hash audit proving Vespera's supposedly anonymous export retains static device-ID tokens that re-identify every single one of those one hundred fifty-eight thousand Americans in minutes. "
        "Mr. Halstead calls that a routine creditor transfer; Doctor Bergmann is sitting live on this screen right now ready to tell the court under oath why Pinecrest really ordered that sale twelve days before your gavel.\""
    )
    s312 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN / U.S. DISTRICT COURT DC (REMOTE) - MORNING",
        "",
        "On federal court video: JUDGE THOMAS BRENNAN, 61, presides opposite DIANE OKAFOR, GRANT HALSTEAD, MIRIAM CHO, Roman, and sworn DR. LUKAS BERGMANN in Zurich. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_apartment_kitchen", "emotional": "razor_pre_gavel_clarity -> calm_federal_command"}, "Roman testifies under federal oath before Judge Thomas Brennan on FTC v. Pinecrest Section 5 hearing"),
        "",
        "GRANT HALSTEAD (ON SCREEN)",
        "Your Honor, May fourteenth's Section Eighteen rule expressly carved out free-tier conversational tools, Dr. Bergmann's declaration violates Delaware board privilege, and Vespera's asset transfer covers lawfully de-identified operational metrics! Dissolve the TRO immediately!",
        "",
        "ROMAN",
        "Under penalty of perjury, Your Honor, I am not asking this court to outlaw free conversation software. Look strictly at two certified exhibits already sitting on your bench: Dave's anonymized two-thirty-four a.m. Tempe loan redirect routed through `hl-peak-zero-two` into an eighteen-to-twenty-two-percent credit broker disguised as peer empathy, and Dennis Chen's verified hash audit proving Vespera's supposedly anonymous export retains static device-ID tokens that re-identify every single one of those one hundred fifty-eight thousand Americans in minutes. Mr. Halstead calls that a routine creditor transfer; Doctor Bergmann is sitting live on this screen right now ready to tell the court under oath why Pinecrest really ordered that sale twelve days before your gavel.",
        "",
        "Judge Brennan turns cleanly toward Zurich. Lukas Bergmann sits stark and wholly unshielded.",
        "",
        "LUKAS BERGMANN (ON SCREEN)",
        "Under penalty of perjury, Judge Brennan: Pinecrest's managing partners instructed me on August twenty-eighth to liquidate all one hundred fifty-eight thousand U.S. nocturnal behavioral logs to their affiliate Vespera Consumer Insights LLC expressly to monetize those distress profiles ahead of this Section Five hearing. They already stripped my equity and sued me in Wilmington for three point two million dollars, and I ask this court for zero leniency on my own prior compromise. Just do not let them sell those people's two a.m. confessions! "
        + sc("M", "person_or_agent", "npc_lukas_bergmann", 100, {"emotional": "stripped_adult_accountability -> stark_unburdened_resolve", "social_relational": "testifies_openly_against_pinecrest_absorbing_equity_loss_and_wilmington_indemnity_suit"}, "Bergmann testifies truthfully under federal oath, absorbing full Wilmington career and financial consequences"),
        "",
        "Judge Thomas Brennan signs the blue-backed bench order and taps his gavel once.",
        "",
        "JUDGE THOMAS BRENNAN (ON SCREEN)",
        "Corporate privilege does not shield deliberate pre-hearing spoliation, Mr. Halstead, and May fourteenth's free-tier carve-out NEVER immunized deceptive Section Five credit brokerage! Motion to dissolve is DENIED. I hereby enter a Binding Federal Preliminary Injunction enjoining Pinecrest Behavioral Holdings, Harborline U.S., and Vespera from operating `hl-peak-zero-two` deceptive brokerage nationwide, AND ordering certified, court-monitored PERMANENT DELETION of all one hundred fifty-eight thousand U.S. nocturnal behavioral logs within seventy-two hours! Court is adjourned! "
        + sc("N", "rule_or_effect", "trg_s5_adaptive_ai_wellness_loophole", 100, {"activation_status": "expired", "intensity_level": "closed_by_federal_section_5_injunction_and_certified_deletion_of_158k_logs"}, "Judge Thomas Brennan enters binding FTC Section 5 injunction and certified permanent deletion of all 158,000 U.S. logs, retiring the deceptive free-tier loophole", trigger_id="trg_s5_adaptive_ai_wellness_loophole", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"]),
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "One hundred fifty-eight thousand Americans' private nights stay theirs forever, Mr. Halek. Forty-eight hours to Brussels's final vote, and Washington's half of the pincer is locked in concrete.",
    ])
    b312 = {
        "turn_metadata": {
            "beat_id": 312,
            "scene_title": "Washington: One Hundred Fifty-Eight Thousand Logs",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-22T16:45:00Z",
            "in_world_day_label": "Wednesday, Sep 22, 2027 - 9:45 AM MST / 12:45 PM EDT / 6:45 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 15 minutes",
            "calendar_check": "Advances monotonically +16h15m from Beat 311 (2027-09-22T00:30Z -> 2027-09-22T16:45Z = Wed Sep 22, 9:45 AM MST).",
            "why_cut_here": "Cuts on the massive Series Finale Climax I gavel: Judge Brennan denies Halstead's dissolution motion, enters a binding federal Section 5 injunction banning hl-peak-02 deceptive brokerage nationwide, orders court-monitored permanent deletion of all 158,000 U.S. logs, and explicitly retires `trg_s5_adaptive_ai_wellness_loophole`.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Okafor, Roman, and Bergmann want Judge Brennan to convert the TRO into a binding Section 5 injunction and permanent log-deletion order; Grant Halstead wants the TRO dissolved.",
                    "what_if_they_fail": "158,000 Americans' late-night distress confessions are sold to commercial data brokers.",
                    "why_now": "Scheduled Wednesday Sept 22 FTC Section 5 hearing, 48 hours before Brussels's Sept 24 final vote.",
                },
                "value_charge_flip": "us_free_tier_loophole: exploitable_data_liquidation -> permanently_enjoined_and_logs_ordered_destroyed",
                "active_opposition_and_clock": "Grant Halstead's dissolution motion + Pinecrest's $3.2M Wilmington suit against Bergmann; 48 hours to Brussels Sept 24 final vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halstead tries to dissolve the TRO under corporate privilege and May 14's free-tier carve-out. SHOULD: Close the deceptive credit-brokerage loophole under Section 5 and permanently destroy all 158,000 scraped U.S. nocturnal logs.",
            "pressure_and_dilemma": "Bergmann must accept real equity destruction and Wilmington indemnity litigation with zero fairy-tale rescue in order to stop Pinecrest's spoliation.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap; Hannah prepares to cover Brussels's final vote in 48 hours."},
                {"trigger_id": "trg_s5_adaptive_ai_wellness_loophole", "status": "expired_explicitly", "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_grant_halstead", "npc_hannah"], "interaction_or_collision": "EXPIRED EXPLICITLY: Federal Section 5 injunction permanently bars hl-peak-02 deceptive credit brokerage and orders certified deletion of all 158,000 U.S. logs."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Nine days to Oct 1 key handover and McDowell Road opening."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "firing", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "Washington's gavel feeds straight into Brussels's Sept 24 final ratification vote 48 hours ahead."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "firing", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "Washington half of the transatlantic pincer locks in concrete; Brussels closes the second half Friday Sept 24."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "158,000 Americans' logs saved while Roman's checking stays intact at $3,068 via remote testimony."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Judge Brennan denied Halstead's dissolution motion and entered a binding Section 5 injunction", "All 158,000 U.S. behavioral logs are ordered permanently deleted under court monitor within 72 hours", "Lukas Bergmann testified openly while absorbing total U.S. equity forfeiture and his $3.2M Wilmington defense"],
                    "falsely_believes": ["None"],
                    "hides": ["Profound quiet awe watching Bergmann pay his own bill cleanly without asking for applause"],
                    "must_not_know": ["Exact final text of Brussels's Sept 24 ratification until Friday"],
                    "nested_tom": ["Roman knows Judge Brennan just proved honest public math beats free-tier loopholes without outlawing speech."],
                },
                "npc_lukas_bergmann": {
                    "knows": ["The 158,000 U.S. logs will be permanently destroyed inside 72 hours", "Wilmington indemnity defense will weigh on him for years"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, austere relief sleeping clean for the first time since June"],
                    "must_not_know": ["Whether Brussels will approve his Pinecrest-free standalone Geneva commons Friday"],
                    "nested_tom": ["Bergmann knows he finally answered Maren and Roman with action instead of lectures."],
                },
                "npc_grant_halstead": {
                    "knows": ["Federal Section 5 injunction and 72-hour log deletion locked in Washington", "His narrow Luxembourg EU General Court appeal remains his sole remaining technical track"],
                    "falsely_believes": ["None"],
                    "hides": ["Cold professional frustration at losing Vespera to a founder who refused self-preservation"],
                    "must_not_know": ["Roman's personal McDowell Road opening plans"],
                    "nested_tom": ["Halstead recognizes Washington's Section 5 precedent just closed the free-brokerage gap across fifty states."],
                },
            },
            "cause_and_effect": "Dennis proved 1:1 re-identification and Miriam armed the crime-fraud exception in Beat 311 -> Because Roman and Lukas Bergmann testify openly before Judge Thomas Brennan -> Federal court permanently enjoins hl-peak-02 deceptive brokerage and orders 72-hour deletion of all 158,000 U.S. logs, retiring `trg_s5_adaptive_ai_wellness_loophole`.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_bergmann",
                    "obvious_cliche_reaction": "Gets magically immunized and cheered as a hero by the judge.",
                    "original_chosen_reaction": "Testifies plainly under oath while owning his equity loss and $3.2M Wilmington suit with zero request for leniency.",
                    "new_light_reframe": "Delivers pure adult prestige-HBO accountability without erasing real consequences.",
                    "voice_fingerprint_check": "Pure Lukas Bergmann ('ask this court for zero leniency on my own prior compromise', 'do not let them sell those people's two a.m. confessions').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded stillness witnessing a five-season arc break clean in broad daylight.",
                    "whole_life_pressure": "Checking $3,068; Friday Sept 24 brings Brussels final vote and McDowell Road startup hardware.",
                    "sensory_perceptions": {"sight": "Judge Brennan's gavel dropping across his kitchen laptop screen.", "hearing": "Diane Okafor's crisp voice declaring Washington locked in concrete.", "touch_and_kinesthetics": "Ringless left hand resting flat on sunlit oak.", "smell": "Clean morning coffee.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 1's four-thousand-dollar Vegas scripts vs. 158,000 people finally walking out of a two a.m. mirror."],
                    "emotions": {"surface_emotion": "calm_federal_command", "hidden_underlying_emotion": "deep_unsentimental_relief"},
                    "needs": ["Watch Brussels ratify Friday from McDowell Road beside Marcus and prep for October 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Razor investigative clarity watching Washington's gavel drop from Brussels.",
                    "whole_life_pressure": "Filing her pre-Sept 24 transatlantic wrap before Friday's Berlaymont ratification.",
                    "sensory_perceptions": {"sight": "Federal court order PDF lighting her Schuman desk.", "hearing": "Brussels tram bell fading down Rue de la Loi.", "touch_and_kinesthetics": "Felt-tip pen poised cleanly over notebook.", "smell": "Rain and strong coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 299 watching Roman shut his binder in Berlaymont Hearing Room Three."],
                    "emotions": {"surface_emotion": "sharp_journalistic_focus", "hidden_underlying_emotion": "fierce_pride_in_how_cleanly_they_fought"},
                    "needs": ["Cover Friday's final EU compliance vote cleanly and pack her Schuman flat"],
                    "intentions": "Update her Brussels dispatch with Judge Brennan's Section 5 order under upfront transparency.",
                    "internal_monologue": "One hundred fifty-eight thousand logs deleted inside seventy-two hours, and Friday Brussels puts the final seal on it. Almost home.",
                    "offscreen_activity": "Covers Judge Brennan's public Section 5 injunction order from Brussels ahead of Friday's final DG CONNECT vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s312},
        "player_handoff": {
            "active_dilemma": "Washington locked the Section 5 injunction and 72-hour log deletion, retiring `trg_s5_adaptive_ai_wellness_loophole`; forty-eight hours later Brussels votes to ratify Case DSA-27-0914 as Roman and Marcus outfit McDowell Road.",
            "prompt": "How does Roman watch Brussels's final compliance vote from McDowell Road beside Marcus and close the transatlantic pincer?",
        },
    }
    beats.append((p312, b312))

    return beats


def _build_beats_313_316() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 313: Brussels Ratifies & McDowell Road Hardware
    # (Fri Sep 24, 2027, 9:30 AM MST / 12:30 PM EDT / 6:30 PM CEST / 16:30 UTC - McDowell Road Studio)
    # =========================================================================
    p313 = (
        "Forty-seven hours and forty-five minutes later at Friday, September 24, 2027 at 9:30 AM MST (12:30 PM EDT, 6:30 PM CEST in Brussels, 16:30 UTC), crisp desert morning light pours through the plain front glass of our freshly white-painted stucco room off McDowell Road beside two humming box fans. "
        "I log two hundred forty-eight dollars flat inside my spiral notebook for my fifty-percent startup hardware share beside Marcus's half (a plain water cooler, two extra steel folding chairs including Chair Thirteen, a stainless coffee urn, extension cords, and a black-and-white printed window card reading 'Twelve Chairs - Open Door - Free Guide Online'), bringing my honest checking balance from three thousand sixty-eight down to two thousand eight hundred twenty dollars with zero debt. "
        "Perched atop a folding chair between us, my laptop streams Directorate-General CONNECT's final compliance roll call in Brussels while Miriam Cho in Manhattan and Maren Lindner in Zurich hold our split audio line right as EU Rapporteur Hendrik Vermeulen calls the gavel: "
        "\"Two hundred forty-eight bucks logged clean for our McDowell hardware half, Marcus, leaving two thousand eight hundred twenty dollars ahead of October first rent, and look at Chair Thirteen sitting plain beside the doorway. "
        "Turn the Brussels stream up one notch, everyone: Hendrik Vermeulen is reading the final ratification order on Case D-S-A-twenty-seven-zero-nine-one-four right now. "
        "Give us the unvarnished European bottom line once that gavel drops, Miriam and Maren, including what narrow track Grant Halstead still keeps open in Luxembourg, and Maren, tell us straight where you land Monday morning.\""
    )
    s313 = "\n".join([
        "INT. MCDOWELL ROAD STUCCO OFFICE, PHOENIX - MORNING",
        "",
        "Fresh white stucco walls gleam under humming fans beside Roman's $2,820 ledger, a steel coffee urn, and Chair Thirteen. On laptop from Brussels: HENDRIK VERMEULEN gavels opposite GRANT HALSTEAD as MIRIAM CHO and MAREN LINDNER listen beside MARCUS. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "mcdowell_road_studio", "knowledge_gained": "paid_248_mcdowell_hardware_share_checking_2820_eu_ratified_final_dsa_order_sept_24"}, "Roman logs -$248 McDowell Road hardware share ($2,820 checking) while watching Brussels ratify Case DSA-27-0914"),
        "",
        "ROMAN",
        "Two hundred forty-eight bucks logged clean for our McDowell hardware half, Marcus, leaving two thousand eight hundred twenty dollars ahead of October first rent, and look at Chair Thirteen sitting plain beside the doorway. Turn the Brussels stream up one notch, everyone: Hendrik Vermeulen is reading the final ratification order on Case D-S-A-twenty-seven-zero-nine-one-four right now. Give us the unvarnished European bottom line once that gavel drops, Miriam and Maren, including what narrow track Grant Halstead still keeps open in Luxembourg, and Maren, tell us straight where you land Monday morning.",
        "",
        "On the Brussels livestream, Hendrik Vermeulen strikes his brass gavel cleanly.",
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "Final Compliance Order on Case D-S-A-twenty-seven-zero-nine-one-four is hereby RATIFIED! Harborline AG Zurich's one-point-eight-million-euro fine is confirmed; mandatory independent weight audits, hard one a.m. to three-thirty a.m. session cutoffs, and permanent deletion of Phoenix Twelve-Chair branding stand binding across all twenty-seven member states! Dr. Bergmann's restructured standalone Geneva commons may operate solely stripped of Pinecrest's four-point-five million under independent EU compliance monitoring. Case closed! "
        + sc("N", "rule_or_effect", "trg_s5_brussels_dsa_article_34_audit", 100, {"activation_status": "expired", "intensity_level": "ratified_final_eu_compliance_order_sept_24_eur_1_8m_fine_weight_audits_nocturnal_cutoffs_branding_deleted"}, "DG CONNECT ratifies Final Compliance Order on Case DSA-27-0914, closing the EU audit cleanly", trigger_id="trg_s5_brussels_dsa_article_34_audit", targets=["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Both sides of the transatlantic pincer just closed forty-eight hours apart, Roman! Washington locked permanent deletion of all one hundred fifty-eight thousand American logs Wednesday, and Brussels ratified binding cutoffs and weight audits today! Real-world footnote so nobody buys a fairy tale: Grant Halstead's narrow EU General Court procedural appeal in Luxembourg keeps crawling through briefs for eighteen months, yet zero stay halts enforcement on either continent! "
        + sc("N", "rule_or_effect", "trg_s5_transatlantic_pincher_reckoning", 100, {"activation_status": "expired", "intensity_level": "transatlantic_pincer_closed_sept_22_ftc_and_sept_24_eu_halstead_narrow_luxembourg_appeal_only"}, "Twin Sept 22 FTC and Sept 24 EU pincer closes cleanly with enforcement active while Halstead's narrow General Court appeal crawls in Luxembourg", trigger_id="trg_s5_transatlantic_pincher_reckoning", targets=["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"]),
        "",
        "MAREN LINDNER (ON SCREEN)",
        "I am still absorbing my six thousand eight hundred francs in Zurich fees and zero Series B equity, Roman, zero magic refund check. Still, a Berlin digital-rights legal fellowship offered me a clean research chair starting Monday morning! Thank you for refusing my files on July second and never once turning a witness into a prop. Good luck on McDowell Road!",
        "",
        "MARCUS",
        "Washington done, Brussels done, and a plain white room with working fans waiting for October first. Hand me that tape roll, Roman; let's hang the black-and-white window card straight.",
    ])
    b313 = {
        "turn_metadata": {
            "beat_id": 313,
            "scene_title": "Brussels Ratifies & McDowell Road Hardware",
            "location_id": "mcdowell_road_studio",
            "in_world_timestamp": "2027-09-24T16:30:00Z",
            "in_world_day_label": "Friday, Sep 24, 2027 - 9:30 AM MST / 12:30 PM EDT / 6:30 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 23 hours 45 minutes",
            "calendar_check": "Advances monotonically +47h45m from Beat 312 (2027-09-22T16:45Z -> 2027-09-24T16:30Z = Fri Sep 24, 9:30 AM MST).",
            "why_cut_here": "Cuts on Series Finale Climax II: DG CONNECT ratifies the Final Binding Compliance Order on Case DSA-27-0914 (explicitly retiring both `trg_s5_brussels_dsa_article_34_audit` and `trg_s5_transatlantic_pincher_reckoning`), Maren moves cleanly toward her Berlin fellowship with her CHF 6,800 scar intact, and Roman and Marcus outfit McDowell Road debt-free ($2,820 checking).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Marcus, Miriam, and Maren want Brussels to ratify binding European enforcement 48 hours after Washington's gavel while grounding McDowell Road for October 1.",
                    "what_if_they_fail": "Brussels softens enforcement under Halstead's appellate pressure and breaks transatlantic alignment.",
                    "why_now": "Scheduled Friday Sept 24 DG CONNECT final compliance vote, one week before Oct 1.",
                },
                "value_charge_flip": "transatlantic_reckoning: contested_pincer -> ratified_binding_enforcement_both_continents",
                "active_opposition_and_clock": "Halstead's slow Luxembourg General Court procedural appeal (realistic background persistence, zero enforcement stay); seven days to Oct 1.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Brussels casts its final compliance vote while Halstead keeps a narrow technical appeal alive in Luxembourg. SHOULD: Ratify binding nocturnal cutoffs, weight audits, and branding deletion cleanly while preparing plain, unbought McDowell Road.",
            "pressure_and_dilemma": "Hold institutional realism (Halstead's slow Luxembourg appeal + Maren's CHF 6,800 scar + Bergmann's Wilmington battle) while honoring genuine earned victory.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah files her final Brussels dispatch today under standing disclosure, preparing to return Schuman keys Sept 28 and retire the firewall cleanly."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "European enforcement concludes cleanly; seven days left to Ray's Flagstaff closing and Oct 1 handover."},
                {"trigger_id": "trg_s5_brussels_dsa_article_34_audit", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_maren_lindner", "npc_grant_halstead", "npc_miriam_cho", "npc_hannah"], "interaction_or_collision": "EXPIRED EXPLICITLY: Final EU Compliance Order ratified on Case DSA-27-0914 with EUR 1.8M fine, weight audits, nocturnal cutoffs, and branding deletion."},
                {"trigger_id": "trg_s5_transatlantic_pincher_reckoning", "status": "expired_explicitly", "targets": ["pc_roman", "npc_diane_okafor", "npc_hendrik_vermeulen", "npc_lukas_bergmann", "npc_grant_halstead", "npc_miriam_cho", "npc_dennis", "npc_hannah"], "interaction_or_collision": "EXPIRED EXPLICITLY: Sept 22 FTC Section 5 injunction and Sept 24 EU final ratification close the transatlantic pincer cleanly."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Roman logs -$248 McDowell hardware share ($2,820 checking), setting Chair Thirteen beside the white-painted stucco doorway."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands honestly at $2,820 after -$248 McDowell Road hardware share", "Brussels ratified Case DSA-27-0914 in full; Halstead's narrow Luxembourg appeal carries zero stay", "Maren starts a Berlin digital-rights fellowship Monday while absorbing CHF 6,800 honestly", "Both Washington and Brussels dockets are finally closed"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet rush of peace realizing no courtroom summons awaits next week"],
                    "must_not_know": ["Exact headline of Hannah's final Brussels dispatch before publication"],
                    "nested_tom": ["Roman knows Marcus taping up the plain window card is the real finish line of five seasons."],
                },
                "npc_marcus": {
                    "knows": ["McDowell Road startup hardware is split cleanly 50/50", "Washington and Brussels both closed clean"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep relief that his partner can finally put both boots permanently on Phoenix concrete"],
                    "must_not_know": ["Details of Hannah's private Sky Harbor conversation"],
                    "nested_tom": ["Marcus knows the plain black-and-white window card says everything twelve chairs stand for."],
                },
                "npc_maren_lindner": {
                    "knows": ["Case DSA-27-0914 ratified cleanly; Berlin fellowship opens Monday"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride that she walked through Zurich without compromising her oath"],
                    "must_not_know": ["Roman's personal McDowell Road finances"],
                    "nested_tom": ["Maren knows Roman's July 2 refusal to touch her memo saved her entire legal career."],
                },
            },
            "cause_and_effect": "Judge Brennan locked Washington's Section 5 injunction in Beat 312 -> Because DG CONNECT ratifies Case DSA-27-0914 48 hours later -> Both `trg_s5_brussels_dsa_article_34_audit` and `trg_s5_transatlantic_pincher_reckoning` expire cleanly while Roman and Marcus prep McDowell Road.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maren_lindner",
                    "obvious_cliche_reaction": "Gets awarded a huge European whistleblower bounty erasing her financial loss.",
                    "original_chosen_reaction": "Owns her unrecoverable CHF 6,800 Swiss fee and zero Series B equity flatly, while sharing that a modest Berlin digital-rights fellowship offered her a research chair Monday.",
                    "new_light_reframe": "Honors realistic adult recovery without erasing permanent scars.",
                    "voice_fingerprint_check": "Pure Maren Lindner ('still absorbing my six thousand eight hundred francs', 'Berlin digital-rights legal fellowship').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected lightness hearing the last regulatory gavel drop inside an ordinary painted stucco room.",
                    "whole_life_pressure": "Checking $2,820; Ray's Flagstaff closing Tuesday Sept 28; Hannah landing Wednesday Sept 29; Oct 1 rent $725 share.",
                    "sensory_perceptions": {"sight": "Chair Thirteen resting cleanly beside freshly painted white stucco.", "hearing": "Low hum of two box fans and Vermeulen's gavel on laptop speakers.", "touch_and_kinesthetics": "Cool paper edge of the plain black-and-white window card.", "smell": "Dry latex primer and warm Arizona dust.", "taste": "Plain water from a paper cup."},
                    "triggered_memories": ["Beat 274 sweating inside this exact scuffed stucco room in 109-degree July heat."],
                    "emotions": {"surface_emotion": "steady_grounded_peace", "hidden_underlying_emotion": "deep_quiet_gratitude"},
                    "needs": ["Tape up the plain window card and spend Tuesday honoring Ray's Flagstaff closing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic CPA satisfaction seeing zero debt and zero corporate strings on his own studio floor.",
                    "whole_life_pressure": "Coordinating Oct 1 morning chair move and utility account transfer.",
                    "sensory_perceptions": {"sight": "Clean black-and-white print reading 'Twelve Chairs - Open Door - Free Guide Online'.", "hearing": "Box fans humming evenly.", "touch_and_kinesthetics": "Masking tape spool warm in his palm.", "smell": "Fresh white paint.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 60 watching Roman push Greg Halvorsen's $45,000 check back across cedar."],
                    "emotions": {"surface_emotion": "dry_partner_satisfaction", "hidden_underlying_emotion": "genuine_brotherhood_pride"},
                    "needs": ["Hang the window card level and lock down Oct 1 morning"],
                    "intentions": "Tape the card cleanly inside McDowell Road's glass.",
                    "internal_monologue": "Fourteen fifty flat, zero triple-net, zero cameras, zero sponsors. We actually built it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated exhaustion filing the closing dispatch of an eleven-month saga.",
                    "whole_life_pressure": "Filing 'The Mirror Shuts Off at Midnight' under standing disclosure before packing Schuman.",
                    "sensory_perceptions": {"sight": "Final Brussels headline glowing clean on Pacific Monthly's copy desk.", "hearing": "Evening chatter outside Berlaymont press doors.", "touch_and_kinesthetics": "Warm laptop keys under her fingertips.", "smell": "Belgian rain.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 7 pulling Nevada business filings from her canvas tote in a Vegas diner."],
                    "emotions": {"surface_emotion": "crisp_earned_triumph", "hidden_underlying_emotion": "impatient_joy_to_fly_west"},
                    "needs": ["Turn in Schuman keys Tuesday Sept 28 and board Wednesday's plane to Sky Harbor"],
                    "intentions": "Hit publish and zip her suitcase for good.",
                    "internal_monologue": "Eleven months from a Las Vegas diner to Berlaymont. Zero corrections. Time to fly home.",
                    "offscreen_activity": "Publishes her closing Brussels dispatch 'The Mirror Shuts Off at Midnight' cleanly under standing disclosure.",
                },
            ],
        },
        "screenplay_beat": {"script": s313},
        "player_handoff": {
            "active_dilemma": "Both Washington and Brussels dockets are closed and McDowell Road is outfitted debt-free ($2,820 checking); Tuesday, September 28 brings Ray Mendoza's Flagstaff cabin closing and final roast on Scottsdale brick.",
            "prompt": "How does Roman honor Ray Mendoza's Flagstaff closing and final roast alongside Luis Herrera and an off-shift farewell from Valeria?",
        },
    }
    beats.append((p313, b313))

    # =========================================================================
    # BEAT 314: Flagstaff Keys & The Final Roast
    # (Tue Sep 28, 2027, 3:30 PM MST / 6:30 PM EDT / 22:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p314 = (
        "Four days and six hours later at Tuesday, September 28, 2027 at 3:30 PM MST (6:30 PM EDT, 22:30 UTC), golden late-September desert light pours across Ray Mendoza's Scottsdale roastery three hours after Ray and his wife signed the final closing papers on their Flagstaff cabin. "
        "Inside, the warm scent of Ray's very last batch of washed Guatemalan beans fills the room as Luis Herrera seals three plain brown kraft bags labeled in thick black marker 'For McDowell Road - Oct 1,' right as my phone chimes with Valeria calling off-shift from Las Vegas one last time. "
        "Setting my hands calmly on the familiar worn cedar counter with checking steady at two thousand eight hundred twenty dollars, I tap Valeria onto speaker beside Ray and Luis so all three voices meet cleanly in broad daylight: "
        "\"Flagstaff closing papers signed clean this afternoon, Ray, and Luis already labeled three bags for McDowell Road off your very last Scottsdale drum. "
        "You are on speaker beside Ray and Luis, Valeria, strictly off-shift and zero Strip favors owed in either direction. "
        "Give us your final Nevada sign-off cleanly before Ray shuts off his burner for good, and Ray, after eating forty-two hundred dollars in January and keeping cameras off this brick for twelve years, tell us straight how pine-tree air already feels.\""
    )
    s314 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE AFTERNOON",
        "",
        "Sun warms Ray's drum beside three labeled kraft bags. RAY MENDOZA and LUIS HERRERA face speakerphone: VALERIA (V.O.). "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "steady_grounded_peace -> deep_mentor_reverence"}, "Roman marks Ray Mendoza's Sept 28 Flagstaff closing and final Scottsdale roast beside Luis and Valeria"),
        "",
        "ROMAN",
        "Flagstaff closing papers signed clean this afternoon, Ray, and Luis already labeled three bags for McDowell Road off your very last Scottsdale drum. You are on speaker beside Ray and Luis, Valeria, strictly off-shift and zero Strip favors owed in either direction. Give us your final Nevada sign-off cleanly before Ray shuts off his burner for good, and Ray, after eating forty-two hundred dollars in January and keeping cameras off this brick for twelve years, tell us straight how pine-tree air already feels.",
        "",
        "VALERIA (V.O.)",
        "Closed the final Coral Gables receivership compliance binder at two p.m. Pacific, Roman, every Strip hotel hourly worker kept their paycheck, and I read Hannah Cole's Brussels closing piece over lunch! Eleven months ago I told you virtue doesn't cover a fourteen-thousand-dollar penthouse lease and warned you not to call me if rent bounced. Still think you're crazy for turning down forty-five grand, and still glad neither of us works under neon anymore. Congratulations on Flagstaff, Mr. Mendoza! "
        + sc("M", "person_or_agent", "npc_valeria", 50, {"emotional": "dry_professional_amusement -> unsentimental_clean_closure", "social_relational": "bids_final_daylight_farewell_from_nevada_compliance"}, "Valeria closes Nevada receivership books cleanly and bids Roman and Ray an unsentimental Beat 1 farewell"),
        "",
        "Valeria clicks off cleanly. Luis lifts the three sealed bags.",
        "",
        "LUIS HERRERA",
        "Twelve years standing beside your drum, Ray, and Friday morning we bolt it onto my Tempe slab owing nobody a dime. These three bags open McDowell Road's coffee urn October first, on my house forever, and my wholesale bakery accounts already booked our whole autumn schedule. My mother even baked empanadas for the moving crew Friday morning!",
        "",
        "Ray flips his brass roaster switch dark; the drum slows quietly.",
        "",
        "RAY MENDOZA",
        "That January forty-two-hundred-dollar padlock loss still sits right on my final tax sheet, kid, and my knees still complain every morning. Yet not one camera lens, not one billionaire broker, and not one late check ever crossed my glass in twelve years! Pine air up past seven thousand feet already smells cleaner than anything on Camelback Road, and my wife already picked out the porch chairs. Tomorrow afternoon your reporter lands at Sky Harbor with zero blackouts left between you. Go pick her up clean, Roman, and Friday at eight-thirty sharp we turn the key for the last time. "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 75, {"emotional": "quiet_weathered_pride -> serene_earned_completion", "knowledge_gained": "flagstaff_cabin_closed_sept_28_final_scottsdale_roast_completed"}, "Ray shuts off his Scottsdale roaster for the last time after closing on his Flagstaff cabin"),
    ])
    b314 = {
        "turn_metadata": {
            "beat_id": 314,
            "scene_title": "Flagstaff Keys & The Final Roast",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-09-28T22:30:00Z",
            "in_world_day_label": "Tuesday, Sep 28, 2027 - 3:30 PM MST / 6:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 6 hours",
            "calendar_check": "Advances monotonically +102h from Beat 313 (2027-09-24T16:30Z -> 2027-09-28T22:30Z = Tue Sep 28, 3:30 PM MST).",
            "why_cut_here": "Cuts on the deeply moving quiet moment Ray switches off his Scottsdale roaster for the final time after closing on Flagstaff, Luis bags McDowell Road's Oct 1 coffee, and Valeria delivers her Beat 14 Strip-rent callback farewell from Nevada.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to honor Ray's Flagstaff closing and twelve camera-free years honestly beside Luis and Valeria.",
                    "what_if_they_fail": "Twelve years of honest craft end without proper recognition.",
                    "why_now": "Tuesday Sept 28 is Ray's exact Flagstaff closing day and final Scottsdale roast, three days before Oct 1.",
                },
                "value_charge_flip": "scottsdale_era: active_roastery -> honored_final_batch_shutting_down_cleanly",
                "active_opposition_and_clock": "Three days until Oct 1 key handover and McDowell Road opening; 25 hours until Hannah lands at Sky Harbor.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Ray's twelve-year Scottsdale roastery shuts its burner off for the last time while carrying its permanent $4,200 January scar. SHOULD: Honor the ending cleanly with zero cheap sentimentality.",
            "pressure_and_dilemma": "Saying goodbye to a mentor's roof with gratitude rather than clinging to nostalgia.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah turned in her Schuman keys today Sept 28 and lands Sky Harbor tomorrow afternoon Sept 29."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Flagstaff cabin closed Sept 28; final roast complete; three days to Oct 1 key handover."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Luis seals three kraft bags labeled 'For McDowell Road - Oct 1' off Ray's final Scottsdale batch."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Ray closed on his Flagstaff cabin today Sept 28", "Luis sealed McDowell Road's Oct 1 opening coffee off Ray's final batch", "Valeria closed Nevada's last Coral Gables receivership binder cleanly", "Hannah turned in Schuman keys today and lands tomorrow at 4:40 PM MST"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet, unperformed ache watching Ray switch his roaster off for the last time"],
                    "must_not_know": ["Exact words Claire Bennett will say on Hannah's airport phone tomorrow"],
                    "nested_tom": ["Roman knows Valeria's call back to Beat 14's penthouse rent warning is her purest form of respect."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Flagstaff cabin is officially his", "Luis takes the drum debt-free Friday", "Roman's chairs roll onto McDowell Road spotless"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep satisfaction watching two younger men walk out clean with zero debt"],
                    "must_not_know": ["Details of Hannah's exact West 23rd contract"],
                    "nested_tom": ["Ray knows switching the burner off while proud beats waiting until his knees give out."],
                },
                "npc_valeria": {
                    "knows": ["Coral Gables receivership closed cleanly", "Hannah's Brussels wrap published without corrections"],
                    "falsely_believes": ["None"],
                    "hides": ["Genuine fondness for the one Vegas operator who actually left the Strip clean"],
                    "must_not_know": ["Roman's exact $2,820 checking balance"],
                    "nested_tom": ["Valeria knows both of them made it out of the neon with their own names intact."],
                },
            },
            "cause_and_effect": "Brussels ratified Case DSA-27-0914 in Beat 313 -> Because Ray closes on Flagstaff Sept 28 and shuts off his Scottsdale burner beside Luis and Valeria's Nevada sign-off -> Twelve years of honest craft reach quiet completion ahead of Hannah's Sept 29 arrival.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Promises to visit Phoenix every month as part of a sentimental found family.",
                    "original_chosen_reaction": "Quotes her own Beat 14 warning about fourteen-thousand-dollar penthouse leases, remarks she still thinks turning down $45,000 was crazy, and signs off clean from Nevada.",
                    "new_light_reframe": "Gives Valeria a razor-true Beat 1->314 series farewell consistent with her unsentimental identity.",
                    "voice_fingerprint_check": "Pure Valeria ('virtue doesn't cover a fourteen-thousand-dollar penthouse lease', 'glad neither of us works under neon anymore').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet reverence witnessing an honest craftsperson retire on his own terms.",
                    "whole_life_pressure": "Checking $2,820; Hannah lands Sky Harbor Terminal 4 tomorrow at 4:40 PM MST.",
                    "sensory_perceptions": {"sight": "Ray's weathered thumb flipping the brass roaster switch dark.", "hearing": "Twelve-year cooling drum slowing into silence.", "touch_and_kinesthetics": "Warm kraft paper bags resting beside his forearm.", "smell": "Rich Guatemalan dark roast.", "taste": "Clean espresso."},
                    "triggered_memories": ["Beat 45 sliding his ugly Rio quote across this exact cedar wood."],
                    "emotions": {"surface_emotion": "deep_mentor_reverence", "hidden_underlying_emotion": "warm_anticipation_for_tomorrow_at_terminal_4"},
                    "needs": ["Pick Hannah up at Sky Harbor tomorrow and stand beside Ray at 8:30 AM Friday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Serene unsentimental closure after twelve spotless years.",
                    "whole_life_pressure": "Three days to load the drum for Luis and drive north to Flagstaff.",
                    "sensory_perceptions": {"sight": "Golden afternoon dust drifting over worn cedar.", "hearing": "Drum metal ticking softly as it cools.", "touch_and_kinesthetics": "Stiff knees easing as he leans on his counter.", "smell": "Last batch of washed Guatemalan coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 122 cutting off Sonoran Palm's brass padlock."],
                    "emotions": {"surface_emotion": "serene_earned_completion", "hidden_underlying_emotion": "quiet_love_for_his_two_apprentices"},
                    "needs": ["Close out his final forty-eight hours clean and hand over the keys Friday morning"],
                    "intentions": "Pack his favorite apron and lock up for the evening.",
                    "internal_monologue": "Forty-two hundred bucks lost in January, twelve years won in full. Pine trees Friday afternoon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Bright exhausted relief locking her Schuman flat for the last time.",
                    "whole_life_pressure": "Handed back Schuman keys today Sept 28; overnight flight west landing Sky Harbor Sept 29.",
                    "sensory_perceptions": {"sight": "Empty Schuman desk beside her zipped travel satchel.", "hearing": "Brussels tram chiming one last time below.", "touch_and_kinesthetics": "Heavy winter coat folded over her forearm.", "smell": "Clean Belgian rain.", "taste": "Hot espresso."},
                    "triggered_memories": ["Beat 303 promising Roman 'Save me Chair Thirteen'."],
                    "emotions": {"surface_emotion": "crisp_departure_energy", "hidden_underlying_emotion": "deep_happiness_flying_west"},
                    "needs": ["Catch her morning Zaventem connection to Phoenix"],
                    "intentions": "Hand the brass Schuman keys to her landlord and head to Zaventem.",
                    "internal_monologue": "Keys returned, Brussels wrap past two point nine million reads, zero corrections. Tomorrow I walk out of Terminal Four.",
                    "offscreen_activity": "Turns in her Brussels Schuman flat keys cleanly on Sept 28 and prepares for her Sept 29 flight to Phoenix Sky Harbor.",
                },
            ],
        },
        "screenplay_beat": {"script": s314},
        "player_handoff": {
            "active_dilemma": "Ray closed on Flagstaff and finished his last Scottsdale roast; tomorrow afternoon, Wednesday September 29, Hannah Cole lands at Phoenix Sky Harbor Terminal 4.",
            "prompt": "How does Roman meet Hannah at Sky Harbor Terminal 4 as Claire Bennett closes Pacific Monthly's transatlantic compliance ledger?",
        },
    }
    beats.append((p314, b314))

    # =========================================================================
    # BEAT 315: Terminal Four Without a Wall
    # (Wed Sep 29, 2027, 4:40 PM MST / 7:40 PM EDT / 23:40 UTC - Sky Harbor Terminal 4 Curbside)
    # =========================================================================
    p315 = (
        "Twenty-five hours and ten minutes later at Wednesday, September 29, 2027 at 4:40 PM MST (7:40 PM EDT, 23:40 UTC), warm amber Arizona dusk settles across the exact Phoenix Sky Harbor Terminal Four arrivals curb where Hannah flew east in November, returned in January, and dodged Nolan Becker's telephoto van in March. "
        "Zero matte-gray vans sit in the shuttle lane today as Hannah steps through the sliding glass doors carrying her worn leather satchel, her winter coat draped over one arm, and Claire Bennett speaking crisp on her phone from West Twenty-Third Street. "
        "Out of sheer eleven-month reflex, I halt two tidy paces back beside my open trunk waiting for Claire's institutional stamp before touching a single strap, smiling wryly onto speakerphone: "
        "\"Fifth time standing on this exact concrete island since November, Ms. Cole, and hello, Ms. Bennett. "
        "Before I touch one zipper on that bag or risk getting lectured by Arthur Glick from two thousand miles away, give us West Twenty-Third Street's final institutional sign-off cleanly: confirm Hannah's closing Brussels dispatch published spotless, confirm your transatlantic compliance ledger is officially retired, and confirm Hannah's new national investigative beat carries zero overlap with twelve folding chairs on McDowell Road.\""
    )
    s315 = "\n".join([
        "EXT. SKY HARBOR TERMINAL 4 ARRIVALS CURB - LATE AFTERNOON",
        "",
        "Dusk hits empty arrivals curb as HANNAH exits with CLAIRE BENNETT (V.O.) on speakerphone. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "sky_harbor_terminal_4_curb", "emotional": "deep_mentor_reverence -> wry_unguarded_warmth"}, "Roman meets Hannah at Sky Harbor Terminal 4 for Claire Bennett's final compliance sign-off"),
        "",
        "ROMAN",
        "Fifth time standing on this exact concrete island since November, Ms. Cole, and hello, Ms. Bennett. Before I touch one zipper on that bag or risk getting lectured by Arthur Glick from two thousand miles away, give us West Twenty-Third Street's final institutional sign-off cleanly: confirm Hannah's closing Brussels dispatch published spotless, confirm your transatlantic compliance ledger is officially retired, and confirm Hannah's new national investigative beat carries zero overlap with twelve folding chairs on McDowell Road.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Published cleanly under our standing transparency note to two point nine million reads with zero corrections, Mr. Halek: 'The Mirror Shuts Off at Midnight.' Arthur Glick officially closed compliance file five-one-nine and retired our entire transatlantic conflict docket an hour ago! Effective Monday, Hannah steps permanently into Pacific Monthly's National Investigative Senior Correspondent desk covering municipal water, transit, and infrastructure across Brooklyn and the Southwest, zero overlap with your twelve chairs. Congratulations to both of you on never blinking once. Enjoy the desert, Hannah, and good night, Roman. "
        + sc("M", "person_or_agent", "npc_claire", 75, {"emotional": "crisp_editorial_satisfaction -> rare_unsentimental_respect", "social_relational": "formally_retires_transatlantic_compliance_ledger_and_launches_hannah_national_desk"}, "Claire Bennett formally closes Pacific Monthly's transatlantic compliance ledger and confirms Hannah's non-overlapping national beat"),
        "",
        "Claire hangs up. Roman still waits two paces back; Hannah grins sharply.",
        "",
        "HANNAH",
        "Claire hung up ten whole seconds ago, Halek! Are you going to stand two feet back waiting for a signed notary stamp from Arthur Glick like a nervous parolee until that airport shuttle cop writes you a seventy-five-dollar ticket, or are you actually going to put my heavy winter coat in your trunk and hug me?! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "sky_harbor_terminal_4_curb", "emotional": "crisp_departure_energy -> sparkling_impatient_warmth"}, "Hannah teases Roman sharply for his lingering firewall reflex and closes the gap cleanly"),
        "",
        "She powers her work phone dark and pulls his collar close.",
        "",
        "HANNAH",
        "Eleven months of glass walls, Schuman keys turned in yesterday, two point nine million reads, and not a single compliance officer left between us. Nobody is tailing us down Forty-Fourth Street with a telephoto lens today, Halek, and nobody is paging me onto a red-eye before sunrise. Grab my satchel off this curb before that shuttle driver honks twice. Let's buy fresh limes, grab two cold lemon seltzers, cook real dinner in your kitchen, and go home without a boarding pass anywhere in my coat pocket.",
    ])
    b315 = {
        "turn_metadata": {
            "beat_id": 315,
            "scene_title": "Terminal Four Without a Wall",
            "location_id": "sky_harbor_terminal_4_curb",
            "in_world_timestamp": "2027-09-29T23:40:00Z",
            "in_world_day_label": "Wednesday, Sep 29, 2027 - 4:40 PM MST / 7:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 1 hour 10 minutes",
            "calendar_check": "Advances monotonically +25h10m from Beat 314 (2027-09-28T22:30Z -> 2027-09-29T23:40Z = Wed Sep 29, 4:40 PM MST).",
            "why_cut_here": "Cuts on the triumphant, funny, razor-human Terminal 4 reunion as Claire Bennett permanently closes the transatlantic compliance ledger and Hannah mocks Roman's lingering two-foot firewall reflex before pulling him in.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants Roman to drop the eleven-month compliance-officer posture now that Claire officially retired the docket; Roman wants formal closure cleanly verified.",
                    "what_if_they_fail": "They carry stale crisis stiffness into peacetime.",
                    "why_now": "Hannah just landed from Brussels on Wednesday, September 29 with zero blackouts left.",
                },
                "value_charge_flip": "curbside_distance: two_foot_compliance_reflex -> unguarded_homecoming_closeness",
                "active_opposition_and_clock": "Zero external adversaries left; forty hours until Oct 1 handover and McDowell Road opening.",
                "someone_behaves_badly": "Hannah sharply mocks Roman at the Terminal 4 curb for still standing two feet back waiting for Arthur Glick's permission after Claire already hung up.",
            },
            "core_problem": "IS: Eleven months of hyper-vigilant firewall discipline left Roman reflexively standing two feet back even after the wall vanished. SHOULD: Shed the crisis armor cleanly and step into ordinary homecoming.",
            "pressure_and_dilemma": "Transitioning from eleven months of high-wire institutional discipline into ordinary unguarded warmth.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Claire officially closes File 519 and confirms Hannah's zero-overlap national beat; formal retirement into peacetime parity completes tomorrow morning."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah's Brussels fellowship completed cleanly; forty hours remain to Oct 1 key handover."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Hannah arrives on schedule Sept 29 right ahead of Chair Thirteen and Oct 1."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah's final Brussels dispatch 'The Mirror Shuts Off at Midnight' reached 2.9M reads with zero corrections", "Claire Bennett and Arthur Glick permanently closed the transatlantic compliance ledger", "Hannah starts her non-overlapping National Investigative Senior Correspondent desk Monday"],
                    "falsely_believes": ["None"],
                    "hides": ["Amused embarrassment getting busted for his two-foot firewall reflex"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman realizes Hannah's teasing is her exact way of declaring peacetime open."],
                },
                "npc_hannah": {
                    "knows": ["Every compliance file is retired permanently", "Zero camera vans sit at Terminal 4", "She brought her winter coat alongside her sweaters"],
                    "falsely_believes": ["None"],
                    "hides": ["Overwhelming relief finally seeing Roman in Arizona twilight with no flight waiting Sunday"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Hannah knows teasing Roman about the shuttle cop breaks eleven months of institutional tension faster than any speech."],
                },
                "npc_claire": {
                    "knows": ["File 519 closed spotless; Hannah's Q4 national desk has zero overlap with twelve chairs"],
                    "falsely_believes": ["None"],
                    "hides": ["Rare genuine warmth for a partnership that kept West 23rd Street's integrity unbroken"],
                    "must_not_know": ["Private details of their evening"],
                    "nested_tom": ["Claire knows Hannah and Roman earned peacetime on their own terms."],
                },
            },
            "cause_and_effect": "Brussels ratified Case DSA-27-0914 and Hannah turned in her Schuman keys Sept 28 -> Because Claire Bennett officially retires Pacific Monthly's transatlantic compliance ledger at Terminal 4 -> Hannah dismantles Roman's lingering firewall reflex and comes home cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Runs across the terminal in slow motion weeping silently.",
                    "original_chosen_reaction": "Calls Roman out sharply for standing two feet back like a nervous parolee waiting on Arthur Glick while an airport cop eyes his trunk.",
                    "new_light_reframe": "Pure Hannah Cole wit paying off eleven months of Terminal 4 history.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('waiting for a signed notary stamp from Arthur Glick like a nervous parolee', 'fresh limes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering eleven-month compliance discipline instantly melted by Hannah's sharp wit.",
                    "whole_life_pressure": "Checking $2,820 before tonight's neighborhood grocery run; Oct 1 handover in forty hours.",
                    "sensory_perceptions": {"sight": "Hannah's dark hair catching desert gold beside her winter coat.", "hearing": "Shuttle engines idling and Claire's crisp sign-off fading.", "touch_and_kinesthetics": "Warmth of Hannah's palms gripping his cotton collar.", "smell": "Warm Arizona evening air and jet fuel.", "taste": "Dry desert air."},
                    "triggered_memories": ["Beat 57 watching Hannah walk into Terminal 4 eleven months ago."],
                    "emotions": {"surface_emotion": "wry_unguarded_warmth", "hidden_underlying_emotion": "profound_homecoming_peace"},
                    "needs": ["Load her bags, grab fresh limes and groceries, and go home"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated release dropping eleven months of press-row vigilance.",
                    "whole_life_pressure": "Jet lag from Brussels offset completely by finally having zero compliance deadlines.",
                    "sensory_perceptions": {"sight": "Roman's ringless hand hovering two feet off her satchel strap.", "hearing": "Click of Claire hanging up.", "touch_and_kinesthetics": "Heavy wool winter coat slipping off her arm.", "smell": "Warm Phoenix dusk.", "taste": "Clean air."},
                    "triggered_memories": ["Beat 124 meeting Roman at this exact curb after Las Vegas."],
                    "emotions": {"surface_emotion": "sparkling_impatient_warmth", "hidden_underlying_emotion": "deep_unspoken_love"},
                    "needs": ["Drop her satchel in his trunk and feel ordinary evening calm"],
                    "intentions": "Pull Roman out of compliance mode and head home for dinner.",
                    "internal_monologue": "No camera vans, no compliance file, no flight Sunday morning. Finally.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s315},
        "player_handoff": {
            "active_dilemma": "Claire retired the transatlantic compliance ledger and Hannah is finally home in Phoenix with zero flights waiting at dawn.",
            "prompt": "How does Roman spend their earned homecoming night in plain light after picking up groceries and fresh limes?",
        },
    }
    beats.append((p315, b315))

    # =========================================================================
    # BEAT 316: Homecoming in Plain Light
    # (Wed Sep 29, 2027, 8:45 PM MST / 2027-09-30T03:45:00Z - Phoenix Apartment Bedroom)
    # =========================================================================
    p316 = (
        "Four hours and five minutes later at Wednesday, September 29, 2027 at 8:45 PM MST (Thursday 03:45 UTC), after we cooked plain neighborhood dinner together, logged sixty-eight dollars flat in fresh groceries, limes, and two cold lemon seltzers, bringing my checking honestly from two thousand eight hundred twenty down to two thousand seven hundred fifty-two dollars, and dropped both powered-off phones into the hallway basket, cool desert evening drifts through my half-open bedroom blinds. "
        "Hannah hangs her heavy New York winter coat beside my charcoal jacket on the wooden closet rod, folds her sweaters onto her cleared wooden shelves, and turns toward me in a soft dark cotton tee under one warm ceramic bedside lamp with zero hotel deadbolt, zero ocean, and zero compliance stopwatch anywhere in the dark. "
        "I step inside arm's reach, settle both warm palms steady along her waist and ribs as she leans cleanly into me, and brush slow lips along the warm curve of her jawline, throat, and collarbone before speaking low against her skin: "
        "\"Sixty-eight bucks in groceries and fresh limes logged clean at two thousand seven hundred fifty-two dollars, your winter coat is hanging on actual wood beside mine, and neither Manhattan nor Brussels owns a single clock in this house tonight, Hannah. "
        "Eleven months since that Las Vegas mahogany bar, zero silver ring, zero glass wall, and nobody flying out at sunrise tomorrow. "
        "Stay right here inside my hands, slow down with me completely, and let me hold you all night in plain light.\""
    )
    s316 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamplight warms cotton linen as Roman holds HANNAH's waist and kisses her throat. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_apartment_bedroom", "knowledge_gained": "logged_68_homecoming_groceries_checking_2752_hannah_home_in_phoenix_zero_firewall", "emotional": "wry_unguarded_warmth -> deeply_present_homecoming_desire"}, "Roman logs -$68 homecoming groceries ($2,752 checking) and shares unhurried homecoming night with Hannah"),
        "",
        "ROMAN",
        "Sixty-eight bucks in groceries and fresh limes logged clean at two thousand seven hundred fifty-two dollars, your winter coat is hanging on actual wood beside mine, and neither Manhattan nor Brussels owns a single clock in this house tonight, Hannah. Eleven months since that Las Vegas mahogany bar, zero silver ring, zero glass wall, and nobody flying out at sunrise tomorrow. Stay right here inside my hands, slow down with me completely, and let me hold you all night in plain light.",
        "",
        "Hannah slides warm palms beneath his collar, kissing him deeply.",
        "",
        "HANNAH",
        "God, Halek, you balanced sixty-eight dollars of limes and seltzer right before kissing me in our own bedroom, and somehow that is the exact sound of home now. Stop counting months and kiss me again right there along my jawline, slow enough that Brussels and Washington both disappear past the blinds. Feel how completely my whole chest lets go the second your hands warm along my ribs and hips without a morning boarding pass waiting by the door. "
        + sc("M", "person_or_agent", "npc_hannah", 75, {"location": "phoenix_apartment_bedroom", "emotional": "sparkling_impatient_warmth -> deeply_unguarded_peaceful_desire"}, "Hannah releases eleven months of transatlantic vigilance into unhurried adult homecoming intimacy"),
        "",
        "His lips trace her collarbone; her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my throat and take every quiet minute of tonight. Your fingertips caressing slow down my spine, soft cotton sliding free off my shoulders, warm skin pressed close beneath plain linen while desert night air moves past the window. Eleven months ago you asked me in a Strip penthouse to stay with nothing left to win; tonight we don't even have a Strip left outside, and my suitcase isn't sitting half-packed beside a hotel deadbolt waiting on a six-a.m. cab.",
        "",
        "She eases him onto pillows and clicks the lamp dark.",
        "",
        "HANNAH",
        "Stay right here against me until Arizona morning crosses that wall, Roman. Zero walls, zero glass, zero hurried goodbyes at dawn, just your mouth warm along my shoulder, your palms steady around my waist, and two unbought adults finally home in the exact quiet we fought eleven months to earn.",
        "",
        "FADE TO BLACK.",
    ])
    b316 = {
        "turn_metadata": {
            "beat_id": 316,
            "scene_title": "Homecoming in Plain Light",
            "location_id": "phoenix_apartment_bedroom",
            "in_world_timestamp": "2027-09-30T03:45:00Z",
            "in_world_day_label": "Wednesday, Sep 29, 2027 - 8:45 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 5 minutes",
            "calendar_check": "Advances monotonically +4h05m from Beat 315 (2027-09-29T23:40Z -> 2027-09-30T03:45Z = Wed Sep 29, 8:45 PM MST).",
            "why_cut_here": "Cuts cleanly via crisp HBO fade-to-black after 50% non-graphic soft-erotic sensual prose honoring their earned post-blackout homecoming with zero compliance clocks and zero dawn flight waiting.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want a completely unhurried, unperformed homecoming night with zero compliance walls or dawn departures.",
                    "what_if_they_fail": "They stay trapped in stolen-hour crisis rhythm.",
                    "why_now": "First night together after every transatlantic docket closed and Hannah's winter coat hangs beside Roman's on plain wood.",
                },
                "value_charge_flip": "intimacy: stolen_between_flights -> settled_unhurried_homecoming",
                "active_opposition_and_clock": "Zero external opposition; thirty-six hours until Oct 1 McDowell Road opening.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Eleven months of stolen hotel hours between courtrooms finally end in a plain Phoenix bedroom. SHOULD: Meet each other fully awake and unhurried with zero performance.",
            "pressure_and_dilemma": "Savoring earned adult presence without rushing toward October 1.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero firewall constraints active; formal retirement into permanent peacetime parity completes in Beat 317 morning aftermath."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Thirty-six hours until Oct 1 Scottsdale key handover."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Checking moves honestly to $2,752 after -$68 ordinary homecoming groceries and seltzers."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking stands at $2,752 after -$68 groceries and limes", "Hannah's coat hangs beside his with zero morning flight waiting"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing held back"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman feels the quiet contrast between Beat 15's Strip penthouse and this plain Phoenix bedroom."],
                },
                "npc_hannah": {
                    "knows": ["Every glass wall across eleven months is gone for good", "Neither shrank their craft to get here"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing held back"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Hannah knows Roman's sixty-eight-dollar lime tally is the truest proof Vegas is dead forever."],
                },
            },
            "cause_and_effect": "Claire retired the transatlantic compliance ledger at Terminal 4 in Beat 315 -> Because Roman and Hannah cook dinner, hang her winter coat beside his, and turn both phones dark -> They share an earned, unhurried adult homecoming night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Delivers overly flowery generic romance monologues.",
                    "original_chosen_reaction": "Teases Roman fondly for balancing sixty-eight dollars of limes right before kissing him, then recalls Beat 15's Strip penthouse to anchor how completely their lives changed.",
                    "new_light_reframe": "Blends authentic adult sensuality with razor-sharp character voice and Beat 15 callback.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('balanced sixty-eight dollars of limes and seltzer', 'stay with nothing left to win').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total absence of performance, watch-checking, or protective armor.",
                    "whole_life_pressure": "Checking $2,752; Oct 1 handover in thirty-six hours; zero dawn alarms.",
                    "sensory_perceptions": {"sight": "Amber lamplight across cotton linen and Hannah's winter coat in the closet.", "hearing": "Cool desert wind moving lightly past half-open blinds.", "touch_and_kinesthetics": "Warmth of Hannah's waist and collarbone under his palms and lips.", "smell": "Clean cotton and desert night air.", "taste": "Warm skin and lemon seltzer."},
                    "triggered_memories": ["Beat 15 setting the silver ring off the board thirty floors above Las Vegas."],
                    "emotions": {"surface_emotion": "deeply_present_homecoming_desire", "hidden_underlying_emotion": "serene_unperformed_love"},
                    "needs": ["Hold Hannah slowly without rushing a single second"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete physical release after eleven months of carrying two continents.",
                    "whole_life_pressure": "Zero alarms tomorrow morning; McDowell Road opening Friday.",
                    "sensory_perceptions": {"sight": "Soft ceramic lamp glow on plain plaster walls.", "hearing": "Roman's quiet breath along her collarbone.", "touch_and_kinesthetics": "Warm palms tracing slow along her spine and waist.", "smell": "Plain soap and warm cotton.", "taste": "Warm kiss."},
                    "triggered_memories": ["Beat 253 first quiet night after May 14 in Brooklyn."],
                    "emotions": {"surface_emotion": "deeply_unguarded_peaceful_desire", "hidden_underlying_emotion": "settled_joy_being_home"},
                    "needs": ["Stay close against Roman until morning light crosses the wall"],
                    "intentions": "Click the lamp dark and hold Roman through the night.",
                    "internal_monologue": "No hotel card, no flight gate, no Arthur Glick log. Just warm hands and plain light.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s316},
        "player_handoff": {
            "active_dilemma": "Morning arrives with zero alarms and zero compliance walls; Sunnyvale and Seattle are queuing a celebratory check-in ahead of Friday's October 1 move.",
            "prompt": "How do Roman and Hannah step into Thursday morning peacetime parity and check in with Dennis, Maya, and Priya?",
        },
    }
    beats.append((p316, b316))

    return beats


def _build_beats_317_320() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 317: Aftermath: Peacetime Parity
    # (Thu Sep 30, 2027, 8:30 AM MST / 8:30 AM PDT / 11:30 AM EDT / 15:30 UTC - Phoenix Apartment Kitchen)
    # =========================================================================
    p317 = (
        "Fade in eleven hours and forty-five minutes later at Thursday, September 30, 2027 at 8:30 AM MST (8:30 AM PDT, 11:30 AM EDT, 15:30 UTC) as bright desert morning light pours across my plain Phoenix kitchen oak over sliced oranges and two steaming mugs of Ray Mendoza's final Guatemalan roast. "
        "Hannah sits barefoot across from me in my oversized flannel shirt with zero morning flight waiting at Sky Harbor, her permanent Crown Heights key sitting beside mine on the counter and our eleven-month crisis-era bicoastal firewall finally retired cleanly into ordinary adult peacetime parity. "
        "Setting my laptop open between our mugs for a quick, joyous morning check-in with Dennis and Maya in Sunnyvale and Priya Subramanian on her quiet morning porch in Seattle before tomorrow's October first move, I smile across both screens and across the oak: "
        "\"Zero compliance walls, zero alarms, and two mugs of Ray's last Scottsdale roast on plain oak, Sunnyvale and Seattle! "
        "Hannah is officially off the transatlantic clock with zero overlap on twelve chairs, which means we just retired Arthur Glick's whole crisis firewall into ordinary life for good. "
        "Give us the unvarnished autumn roll call before we haul chairs tomorrow morning: Priya, how does four months of clean Seattle medical-acoustics rain feel, Maya, confirm Sunnyvale's shop is solid alongside that permanent January fifteen-grand scar, and Dennis, tell Hannah whether you still remember what you paid four thousand dollars for eleven months ago in Las Vegas.\""
    )
    s317 = "\n".join([
        "FADE IN:",
        "",
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright sun warms sliced oranges and steaming mugs beside Roman's $2,752 ledger. HANNAH, wearing Roman's flannel shirt, smiles beside the laptop linking DENNIS and MAYA in Sunnyvale with PRIYA SUBRAMANIAN in Seattle. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_apartment_kitchen", "emotional": "deeply_present_homecoming_desire -> serene_peacetime_parity"}, "Roman and Hannah formally retire their crisis-era bicoastal firewall into lasting adult peacetime parity"),
        "",
        "ROMAN",
        "Zero compliance walls, zero alarms, and two mugs of Ray's last Scottsdale roast on plain oak, Sunnyvale and Seattle! Hannah is officially off the transatlantic clock with zero overlap on twelve chairs, which means we just retired Arthur Glick's whole crisis firewall into ordinary life for good. Give us the unvarnished autumn roll call before we haul chairs tomorrow morning: Priya, how does four months of clean Seattle medical-acoustics rain feel, Maya, confirm Sunnyvale's shop is solid alongside that permanent January fifteen-grand scar, and Dennis, tell Hannah whether you still remember what you paid four thousand dollars for eleven months ago in Las Vegas.",
        "",
        "HANNAH",
        "Official statement from the retired firewall desk: zero hotel receipts, zero mahogany walls, fifty-fifty between Brooklyn and Phoenix on my own national beat without either of us shrinking an inch, and yes, I am keeping this flannel shirt permanently! "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 100, {"activation_status": "expired", "intensity_level": "retired_cleanly_into_lasting_peacetime_adult_parity_zero_editorial_overlap"}, "Crisis-era bi-coastal firewall pact formally retires into permanent peacetime parity as Claire closes File 519 and assigns Hannah a non-overlapping national beat", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "One hundred forty-eight thousand dollars, rain over Elliott Bay, eight straight hours of sleep, and zero retention algorithms anywhere near my hearing-aid DSP code, Roman! Plus Miriam forwarded a quiet note that Camila Duarte's Boston speech-pathology fellowship just cleared month eight of her twenty-four-month decree cleanly, and Jonah Beckwith is halfway through Illinois probation without cutting a single corner!",
        "",
        "MAYA (ON SCREEN)",
        "My fifteen-thousand-dollar Q-one Biscayne scar is STILL framed permanently on my tax sheet so nobody gets misty-eyed, Hannah! Yet our Sunnyvale lab just signed two winter hardware contracts, Dennis stopped burning our toast, and Judge Brennan's court monitor confirmed all one hundred fifty-eight thousand U.S. logs were zeroed clean yesterday!",
        "",
        "DENNIS (ON SCREEN)",
        "Eleven months ago in Las Vegas, Hannah, I paid four grand to walk up to your barstool holding my breath like I was defusing luggage and ask about a fake friend with a jealous girlfriend! Today my hashes helped protect one hundred fifty-eight thousand strangers, Maya still lets me solder speakers on her bench, and you two finally get an ordinary Thursday morning. Go haul those twelve chairs tomorrow, Roman; you earned every foot of McDowell Road!",
    ])
    b317 = {
        "turn_metadata": {
            "beat_id": 317,
            "scene_title": "Aftermath: Peacetime Parity",
            "location_id": "phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-09-30T15:30:00Z",
            "in_world_day_label": "Thursday, Sep 30, 2027 - 8:30 AM MST / 8:30 AM PDT / 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 45 minutes",
            "calendar_check": "Advances monotonically +11h45m from Beat 316 (2027-09-30T03:45Z -> 2027-09-30T15:30Z = Thu Sep 30, 8:30 AM MST).",
            "why_cut_here": "Cuts on the warm, deeply grounded ensemble roll call retiring `trg_s2_bicoastal_firewall_pact` cleanly into lasting peacetime parity while honoring Dennis's Beat 1 callback, Maya's $15k Q1 scar, Priya's $148k Seattle peace, Camila's Boston decree, Jonah's Illinois probation, and certified deletion of all 158,000 U.S. logs.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want to formally close the crisis-era firewall chapter and share one clean peacetime check-in with Sunnyvale and Seattle ahead of Oct 1.",
                    "what_if_they_fail": "The ensemble's eleven-month arcs go unacknowledged before October 1.",
                    "why_now": "Morning after Hannah's homecoming and 24 hours before Friday October 1's Scottsdale handover and McDowell Road opening.",
                },
                "value_charge_flip": "bicoastal_firewall: crisis_protocol -> permanently_retired_into_ordinary_life",
                "active_opposition_and_clock": "Zero external opposition left; 24 hours to Oct 1 morning handover.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: All transatlantic dockets and firewall rules are finished; 158,000 logs were confirmed permanently deleted yesterday. SHOULD: Retire the crisis pact cleanly while honoring every surviving scar across the full ensemble.",
            "pressure_and_dilemma": "Celebrating genuine survival without pretending permanent costs ($15k Q1, 40% Seattle cut, 24-mo Boston decree, 12-mo Illinois probation) never happened.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "EXPIRED EXPLICITLY: Permanently retired into lasting 50/50 peacetime parity with zero editorial overlap."},
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "Twenty-four hours until Ray's Oct 1 Scottsdale key handover."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Court monitor verified permanent deletion of all 158,000 U.S. logs; tomorrow Oct 1 opens McDowell Road."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Bi-coastal crisis firewall is permanently retired", "Court monitor verified permanent deletion of all 158,000 U.S. behavioral logs yesterday", "Priya thrives at $148k in Seattle, Maya and Dennis thrive in Sunnyvale with Maya's $15k Q1 scar intact, Camila clears month 8 of her Boston decree, Jonah holds steady on Illinois probation"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet fullness seeing every ally from Beat 1 through Beat 317 standing upright in daylight"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman hears Dennis quote Hannah's exact Beat 2 line ('defusing luggage') and knows the circle is truly whole."],
                },
                "npc_hannah": {
                    "knows": ["Her crisis firewall is retired for good", "Dennis, Maya, and Priya are thriving honestly"],
                    "falsely_believes": ["None"],
                    "hides": ["Warm amusement claiming Roman's flannel shirt permanently"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Hannah knows Dennis thanking them both proves eleven months of holding the line actually mattered."],
                },
                "npc_dennis": {
                    "knows": ["All 158,000 logs were deleted cleanly", "Roman and Hannah finally live off the clock"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep brotherly pride looking back at Beat 1's nervous student"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Dennis knows he never needed a four-thousand-dollar script to become the man sitting beside Maya."],
                },
            },
            "cause_and_effect": "Claire retired File 519 and Hannah came home in Beats 315-316 -> Because Roman and Hannah formalize lasting peacetime parity on Thursday morning alongside Sunnyvale and Seattle's roll call -> `trg_s2_bicoastal_firewall_pact` expires cleanly ahead of Friday October 1.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Calls Roman his lifelong guru and hero.",
                    "original_chosen_reaction": "Quotes Hannah's exact Beat 2 jab about 'defusing luggage' and laughs as an equal peer beside Maya.",
                    "new_light_reframe": "Pays off Dennis's Beat 1 -> Beat 317 arc from trembling customer to peer engineer.",
                    "voice_fingerprint_check": "Pure Dennis ('holding my breath like I was defusing luggage', 'solder speakers on her bench').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, ordinary contentment stripped of every old Vegas itch.",
                    "whole_life_pressure": "Checking $2,752 ahead of tomorrow's -$725 Oct 1 McDowell Road rent share.",
                    "sensory_perceptions": {"sight": "Hannah barefoot in his flannel beside sliced oranges and laughing friends on screen.", "hearing": "Warm overlap of Sunnyvale and Seattle voices.", "touch_and_kinesthetics": "Warm ceramic mug in his ringless hand.", "smell": "Ray's final Guatemalan dark roast and fresh orange peel.", "taste": "Rich black coffee."},
                    "triggered_memories": ["Beat 2 sitting beside Hannah at a walnut bar in Nevada while Dennis retreated up the stairs."],
                    "emotions": {"surface_emotion": "serene_peacetime_parity", "hidden_underlying_emotion": "deep_humble_joy"},
                    "needs": ["Stand beside Ray tomorrow at 8:30 AM and open McDowell Road clean"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete ease waking up without an airport gate or compliance spreadsheet.",
                    "whole_life_pressure": "None today; claiming Chair Thirteen on McDowell Road tomorrow afternoon.",
                    "sensory_perceptions": {"sight": "Sunlight warming plain oak and Dennis grinning beside Maya on screen.", "hearing": "Priya describing Seattle rain over speaker.", "touch_and_kinesthetics": "Soft cotton flannel warm around her shoulders.", "smell": "Guatemalan coffee and oranges.", "taste": "Sweet orange and dark roast."},
                    "triggered_memories": ["Beat 61 hearing about Dennis and Maya dropping Pioneer tweeters in San Jose."],
                    "emotions": {"surface_emotion": "bright_relaxed_warmth", "hidden_underlying_emotion": "deep_settled_belonging"},
                    "needs": ["Enjoy an unhurried Thursday before Friday's McDowell Road opening"],
                    "intentions": "Keep her flannel shirt and toast their friends across two states.",
                    "internal_monologue": "Eleven months ago I walked into a Vegas lounge expecting a cartoon villain. Look at this kitchen.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s317},
        "player_handoff": {
            "active_dilemma": "Friday, October 1 arrives tomorrow morning at 8:30 AM MST: Ray Mendoza's final Scottsdale key handover, Luis Herrera's drum move to Tempe, and twelve steel chairs rolling to McDowell Road.",
            "prompt": "How does Roman honor Ray Mendoza's October 1 morning handover on Scottsdale brick?",
        },
    }
    beats.append((p317, b317))

    # =========================================================================
    # BEAT 318: The Last Morning on Scottsdale Brick
    # (Fri Oct 1, 2027, 8:30 AM MST / 11:30 AM EDT / 15:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p318 = (
        "Twenty-four hours later at Friday, October 1, 2027 at 8:30 AM MST (11:30 AM EDT, 15:30 UTC), bright October desert morning gleams across Ray Mendoza's swept concrete floor as Kyle's Mesa pickup and Carl Hendricks's Tempe friend's flatbed back cleanly to the open alley doors. "
        "Luis Herrera and Evan Prieto finish strapping Ray's copper-trimmed roasting drum securely onto the liftgate bound for Luis's solvent nineteen-hundred-dollar Tempe bay, while Kyle, Marcus, and Carl load all twelve worn steel folding chairs and the freshly unbolted whiteboard cleanly for McDowell Road. "
        "Inside by the empty cedar counter, commercial broker Alicia Ortiz countersigns Ray Mendoza's spotless October first equipment buyout and lease surrender without a single arrears fee or camera scar on twelve years of brick. "
        "Stopping squarely before Ray beside his open glass door as he pulls the brass key off his ring one last time, I keep my voice plain, unsentimental, and completely honest: "
        "\"Twelve worn folding chairs in Kyle's bed, your copper drum strapped tight for Luis's Tempe bay, and Ms. Ortiz just signed every single line clean without a penny owed. "
        "Eleven months ago I walked through that glass holding a Miami smear packet and nineteen hundred dollars, Ray, and you handed me room to stand straight without ever asking for a cut or letting a camera near your customers. "
        "Tell Alicia Ortiz we left her slab cleaner than we found it, Ray, then put those keys in her hand and point your truck north toward Flagstaff.\""
    )
    s318 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Empty concrete gleams. LUIS HERRERA and EVAN PRIETO load the drum; KYLE, CARL, and MARCUS load twelve chairs as ALICIA ORTIZ stamps RAY MENDOZA's buyout. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "emotional": "serene_peacetime_parity -> weathered_grateful_farewell"}, "Roman stands beside Ray Mendoza for the spotless Oct 1 Scottsdale roastery handover"),
        "",
        "ROMAN",
        "Twelve worn folding chairs in Kyle's bed, your copper drum strapped tight for Luis's Tempe bay, and Ms. Ortiz just signed every single line clean without a penny owed. Eleven months ago I walked through that glass holding a Miami smear packet and nineteen hundred dollars, Ray, and you handed me room to stand straight without ever asking for a cut or letting a camera near your customers. Tell Alicia Ortiz we left her slab cleaner than we found it, Ray, then put those keys in her hand and point your truck north toward Flagstaff.",
        "",
        "ALICIA ORTIZ",
        "Twelve years, one hundred forty-four first-of-the-month checks without a single late stamp, and a swept concrete floor. Your full equipment buyout wired cleanly at eight a.m., Mr. Mendoza. Enjoy Flagstaff, and best of luck on McDowell Road, gentlemen.",
        "",
        "Ortiz exits. Luis pauses by the liftgate.",
        "",
        "LUIS HERRERA",
        "Keep your phone on up in the pines, Ray! First fresh commercial batch rolls off my Tempe flue tomorrow morning, and I am bringing three fresh bags straight to McDowell Road at one o'clock sharp so nobody forgets where this coffee started!",
        "",
        "KYLE",
        "Whiteboard unbolted clean right on schedule, Ray, zero scratches on your brick, and not one bolt left behind! Twelve worn chairs tied down tight in my pickup bed for McDowell Road!",
        "",
        "Ray folds his apron and clasps Roman's hand once.",
        "",
        "RAY MENDOZA",
        "Forty-two hundred bucks eaten in January, zero cameras ever crossing my threshold, and every single one of you walking out debt-free on your own feet! That beats any trophy they sell in Scottsdale, kid. Take the twelve chairs down to McDowell Road, pay your honest rent on the first, and stop up in Flagstaff with your reporter before snow hits the pines! "
        + sc("N", "rule_or_effect", "trg_s5_european_enforcement_and_legacy_reckoning", 100, {"activation_status": "expired", "intensity_level": "ray_mendoza_retired_spotless_oct_1_flagstaff_luis_tempe_bay_and_mcdowell_handover_complete"}, "Ray Mendoza completes his spotless Oct 1 Scottsdale handover and Flagstaff retirement with zero cameras and clean books, retiring the legacy reckoning trigger", trigger_id="trg_s5_european_enforcement_and_legacy_reckoning", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"]),
        "",
        "Ray walks north toward his Flagstaff truck; Marcus nods cleanly.",
        "",
        "MARCUS",
        "Twelve years paid in full, partner. Let's go unlock our own plain door on McDowell Road and set the chairs before one o'clock.",
    ])
    b318 = {
        "turn_metadata": {
            "beat_id": 318,
            "scene_title": "The Last Morning on Scottsdale Brick",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-10-01T15:30:00Z",
            "in_world_day_label": "Friday, Oct 01, 2027 - 8:30 AM MST / 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day",
            "calendar_check": "Advances monotonically +24h from Beat 317 (2027-09-30T15:30Z -> 2027-10-01T15:30Z = Fri Oct 1, 8:30 AM MST).",
            "why_cut_here": "Cuts on the deeply earned quiet exit of Ray Mendoza driving north to Flagstaff with spotless books, Luis hauling the copper drum debt-free to Tempe, Kyle and Carl hauling twelve chairs to McDowell Road, and explicit retirement of `trg_s5_european_enforcement_and_legacy_reckoning`.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ray wants to hand back twelve spotless years cleanly; Roman, Marcus, Luis, Kyle, Evan, and Carl want to carry his craft forward without debt.",
                    "what_if_they_fail": "Ray's legacy ends in bitterness or arrears.",
                    "why_now": "Friday, October 1, 2027 at 8:30 AM MST is the exact lease-handover hour locked since May.",
                },
                "value_charge_flip": "ray_legacy: twelve_year_roastery_ending -> honored_spotless_retirement_and_passing_torch",
                "active_opposition_and_clock": "Zero external opposition; five hours to McDowell Road opening.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Twelve years on Scottsdale brick end cleanly on October 1 while Ray's $4,200 January scar remains honestly remembered. SHOULD: Pass the torch cleanly to Luis in Tempe and Roman and Marcus on McDowell Road.",
            "pressure_and_dilemma": "Letting go of a beloved sanctuary without melodrama so what it taught outlasts the address.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s5_european_enforcement_and_legacy_reckoning", "status": "expired_explicitly", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_claire"], "interaction_or_collision": "EXPIRED EXPLICITLY: Ray retires to Flagstaff with spotless books, full buyout, zero cameras ever crossing his glass; European enforcement already ratified."},
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "Twelve worn folding chairs roll straight from Scottsdale brick onto McDowell Road for the October 1 opening."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Ray's full equipment buyout wired cleanly at 8:00 AM", "Luis hauled Ray's copper drum to Tempe debt-free", "Kyle and Carl loaded all twelve chairs and the unbolted whiteboard for McDowell Road", "Ray invited Roman and Hannah up to Flagstaff before snow"],
                    "falsely_believes": ["None"],
                    "hides": ["Unsentimental lump of gratitude watching Ray's pickup pull onto Scottsdale Road"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman knows Kyle noting the whiteboard came down right on schedule healed Sept 4 completely."],
                },
                "npc_ray_mendoza": {
                    "knows": ["144 first-of-the-month checks paid cleanly", "Full buyout wired", "Zero cameras ever entered his shop", "Luis and Roman both walked out debt-free"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep quiet pride closing twelve years with zero compromise"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Ray knows twelve folding chairs on McDowell Road are his real monument, not a lease."],
                },
            },
            "cause_and_effect": "Ray closed on Flagstaff Sept 28 and finished his final roast in Beat 314 -> Because every pickup, permit, and buyout clears cleanly at 8:30 AM October 1 -> Ray retires north spotless (`trg_s5_european_enforcement_and_legacy_reckoning` expires) as Roman and Marcus head straight to McDowell Road.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Weeps openly clutching the doorframe refusing to leave.",
                    "original_chosen_reaction": "Folds his canvas apron neatly under his arm, cites his $4,200 January hit beside zero cameras and zero debt, shakes Roman's hand once, and tells him to bring Hannah up before snow.",
                    "new_light_reframe": "Gives Ray Mendoza the exact dignified exit earned across 273 beats since Beat 45.",
                    "voice_fingerprint_check": "Pure Ray Mendoza ('Forty-two hundred bucks eaten in January, zero cameras ever crossing my threshold', 'stop up in Flagstaff with your reporter before snow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded humility standing in the swept empty room that rebuilt his life.",
                    "whole_life_pressure": "Checking $2,752; paying -$725 Oct 1 McDowell Road rent share in four hours.",
                    "sensory_perceptions": {"sight": "Empty sunlit concrete where twelve folding chairs stood for eleven months.", "hearing": "Tailgate latching shut on Kyle's pickup.", "touch_and_kinesthetics": "Calloused solid handshake from Ray Mendoza.", "smell": "Faint lingering trace of roasted Guatemalan coffee.", "taste": "Clean morning air."},
                    "triggered_memories": ["Beat 45 taking a $900 refund hit in daylight inside this exact room."],
                    "emotions": {"surface_emotion": "weathered_grateful_farewell", "hidden_underlying_emotion": "quiet_resolve_to_honor_ray_on_mcdowell"},
                    "needs": ["Unlock McDowell Road, pay first-of-the-month rent cleanly, and set twelve chairs + Chair Thirteen"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet peace knowing he walked out on his own clock.",
                    "whole_life_pressure": "Three-hour drive north up I-17 to Flagstaff cabin.",
                    "sensory_perceptions": {"sight": "Alicia Ortiz holding his brass key ring.", "hearing": "Luis's laugh by the liftgate.", "touch_and_kinesthetics": "Folded canvas apron soft under his arm.", "smell": "Warm concrete and desert dust.", "taste": "Dark espresso."},
                    "triggered_memories": ["Beat 60 watching Roman slide Greg Halvorsen's $45,000 check back across cedar."],
                    "emotions": {"surface_emotion": "dignified_weathered_joy", "hidden_underlying_emotion": "lasting_peace"},
                    "needs": ["Drive north to Flagstaff with his wife"],
                    "intentions": "Start his pickup and head north into pine trees.",
                    "internal_monologue": "One hundred forty-four rent checks, zero lenses, zero buyouts. Good run, Ray.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s318},
        "player_handoff": {
            "active_dilemma": "Ray is bound for Flagstaff with spotless books and all twelve worn folding chairs are headed straight to McDowell Road for the October 1 opening.",
            "prompt": "How does Roman pay McDowell Road's first-of-the-month October 1 rent, set the twelve chairs and Chair Thirteen, and open the door?",
        },
    }
    beats.append((p318, b318))

    # =========================================================================
    # BEAT 319: McDowell Road: Chair Thirteen
    # (Fri Oct 1, 2027, 1:15 PM MST / 4:15 PM EDT / 20:15 UTC - McDowell Road Studio)
    # =========================================================================
    p319 = (
        "Four hours and forty-five minutes later at Friday, October 1, 2027 at 1:15 PM MST (4:15 PM EDT, 20:15 UTC), bright October desert sun floods our plain six-hundred-square-foot white-painted stucco room off McDowell Road tucked between the neighborhood print shop and the auto-glass counter. "
        "Twelve worn steel folding chairs stand arranged in a wide, unhurried circle on swept tile under two humming box fans; the plain black-and-white window card reads 'Twelve Chairs - Open Door - Free Guide Online'; a fresh stainless urn percolates Luis Herrera's first pot of Guatemalan coffee off Ray's final batch beside a stack of unbranded twelve-page Creative Commons guides; and zero cameras, zero corporate logos, and zero debt touch a single inch of wall. "
        "I sign my seven-hundred-twenty-five-dollar fifty-percent share of McDowell Road's fourteen-hundred-fifty-dollar October first rent beside Marcus's seven-hundred-twenty-five-dollar studio partnership check, settling my honest solvent checking balance from two thousand seven hundred fifty-two cleanly down to two thousand twenty-seven dollars right as the unlocked glass door swings open and Hannah Cole walks in carrying two cold lemon seltzers, spotting the thirteenth steel folding chair set slightly beside the doorway. "
        "Looking warmly around Marcus, Luis, Kyle, Evan, Carl, and Hannah with one hundred forty-five thousand dollars in refused buyouts left untouched behind us, I pour plain paper cups of Luis's coffee and greet the room: "
        "\"Seven hundred twenty-five flat paid clean on October first beside Marcus's seven-twenty-five, leaving two thousand twenty-seven dollars liquid in my checking with zero triple-net, zero debt, and zero sponsors. "
        "Luis, that first pot smells like Scottsdale never closed; Marcus, Kyle, Evan, Carl, thank you for hauling twelve chairs straight into daylight. "
        "And Hannah Cole, step past that black-and-white window card and test the steel beside the doorway: I kept my word from Brussels and saved you Chair Thirteen.\""
    )
    s319 = "\n".join([
        "INT. MCDOWELL ROAD STUCCO OFFICE, PHOENIX - AFTERNOON",
        "",
        "October sun warms twelve steel chairs in an open circle, a percolating coffee urn, and stacked free guides beside Roman's $2,027 ledger. MARCUS, LUIS HERRERA, KYLE, EVAN PRIETO, and CARL HENDRICKS smile as HANNAH enters carrying two cold lemon seltzers and spots Chair Thirteen. "
        + sc("W", "person_or_agent", "pc_roman", 75, {"location": "mcdowell_road_studio", "knowledge_gained": "paid_725_oct_1_mcdowell_rent_share_checking_2027_mcdowell_road_opened_debt_free_with_chair_13", "emotional": "weathered_grateful_farewell -> deep_quiet_craft_fulfillment"}, "Roman pays -$725 Oct 1 McDowell Road 50% rent share beside Marcus's $725 ($2,027 checking) as McDowell Road opens debt-free with Chair Thirteen"),
        "",
        "ROMAN",
        "Seven hundred twenty-five flat paid clean on October first beside Marcus's seven-twenty-five, leaving two thousand twenty-seven dollars liquid in my checking with zero triple-net, zero debt, and zero sponsors. Luis, that first pot smells like Scottsdale never closed; Marcus, Kyle, Evan, Carl, thank you for hauling twelve chairs straight into daylight. And Hannah Cole, step past that black-and-white window card and test the steel beside the doorway: I kept my word from Brussels and saved you Chair Thirteen.",
        "",
        "Hannah sets her two cold lemon seltzers beside the free twelve-page guides and tests Chair Thirteen with a bright, dry grin.",
        "",
        "HANNAH",
        "Scuffed tile, two box fans, fresh white stucco, a print shop next door, and zero velvet ropes anywhere in Maricopa County! Honestly, Halek, Chair Thirteen might be the best seat I have taken in eleven months. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "mcdowell_road_studio", "emotional": "bright_relaxed_warmth -> deeply_moved_pride"}, "Hannah claims Chair Thirteen inside debt-free McDowell Road"),
        "",
        "MARCUS",
        "Fourteen hundred fifty flat paid on the first of the month, fifty-fifty, zero investors, and all twelve seats for tonight's six o'clock opening circle inked with ordinary local names! Plus one hundred forty-five thousand dollars of Halvorsen, Becker, and Zurich money still sitting untouched where it belongs.",
        "",
        "LUIS HERRERA",
        "Drum is bolted down in my Tempe bay and three bags of Ray's last roast are on your counter, Roman! Tell Ray when he calls from Flagstaff that his coffee is pouring right on schedule.",
        "",
        "CARL HENDRICKS",
        "And Dave just swept the whole front stoop clean before heading back to Tempe! Twelve chairs here, twelve chairs in Tempe Public Library Room B, and zero wrists wearing biometric bands.",
        "",
        "KYLE",
        "Gavin texted from Denver ten minutes ago saying to tell you both congratulations, Roman! Said four grand back in Vegas turned out to be the smartest refund anybody ever signed. Come on, Evan, let's get out of their hair before six o'clock!",
        "",
        "EVAN PRIETO",
        "My girlfriend is bringing two folding tables from Tempe Sunday morning, Roman, and my dad wants to sign up for the second Tuesday evening circle next month! Good luck tonight, everybody.",
    ])
    b319 = {
        "turn_metadata": {
            "beat_id": 319,
            "scene_title": "McDowell Road: Chair Thirteen",
            "location_id": "mcdowell_road_studio",
            "in_world_timestamp": "2027-10-01T20:15:00Z",
            "in_world_day_label": "Friday, Oct 01, 2027 - 1:15 PM MST / 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h45m from Beat 318 (2027-10-01T15:30Z -> 2027-10-01T20:15Z = Fri Oct 1, 1:15 PM MST).",
            "why_cut_here": "Cuts on the deeply earned McDowell Road debt-free opening with Roman's checking honestly at $2,027 after paying his -$725 Oct 1 rent share beside Marcus's $725, Luis pouring Ray's last roast, Gavin's Denver callback through Kyle, and Hannah claiming Chair Thirteen.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Marcus, Luis, Kyle, Evan, Carl, and Hannah want to open McDowell Road honestly, debt-free, and unbought on October 1.",
                    "what_if_they_fail": "Twelve chairs lose their home after Ray's retirement.",
                    "why_now": "Friday, October 1, 2027: exact opening afternoon of McDowell Road.",
                },
                "value_charge_flip": "new_home: empty_scuffed_July_stucco -> open_debt_free_community_room_with_chair_thirteen",
                "active_opposition_and_clock": "Zero external opposition; first McDowell evening circle starts at 6:00 PM ahead of the 7:50 PM walnut bar finale curtain.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: After five seasons and $145,000+ in refused dirty money, twelve worn steel chairs stand inside a plain $1,450/mo stucco room paid clean on the first of the month. SHOULD: Open the door simply and honestly for ordinary people.",
            "pressure_and_dilemma": "Keeping the opening humble, unbranded, and true to lived craft.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "firing", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "McDowell Road opens debt-free on Oct 1 ($2,027 checking after -$725 Roman rent share beside Marcus's $725) with Hannah claiming Chair Thirteen; final curtain closes tonight at 7:50 PM."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["October 1 McDowell Road rent cleared cleanly 50/50 ($725 Roman + $725 Marcus = $1,450/mo flat), leaving $2,027 in checking debt-free", "Hannah claimed Chair Thirteen", "Luis's Tempe roaster bay is bolted down and pouring fresh coffee", "Gavin sent regards from Denver through Kyle", "Twelve ordinary local names are booked for 6:00 PM"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet overwhelming fullness seeing the plain white room come alive"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman hears Gavin's Beat 13 refund callback through Kyle and knows every single costly choice paid off."],
                },
                "npc_hannah": {
                    "knows": ["Roman actually saved Chair Thirteen", "McDowell Road is debt-free, camera-free, and utterly real"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet awe seeing how completely Roman built a life with zero armor"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Hannah knows bringing two cold lemon seltzers here closes the loop from Beat 2 cleanly."],
                },
                "npc_marcus": {
                    "knows": ["Studio books are 100% solvent, 50/50 split, zero debt, 12 paid seats tonight"],
                    "falsely_believes": ["None"],
                    "hides": ["Fierce quiet pride beside his partner"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Marcus knows turning down $145,000 bought the only room worth owning."],
                },
            },
            "cause_and_effect": "Ray handed over Scottsdale cleanly in Beat 318 -> Because Roman and Marcus split Oct 1 McDowell rent 50/50 ($2,027 checking), Luis pours Ray's last roast, and Hannah claims Chair Thirteen -> Twelve honest chairs open debt-free for their first evening circle.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Gives a dramatic speech about brotherhood.",
                    "original_chosen_reaction": "Relays Gavin's dry Denver text calling the Beat 13 $4,000 refund the smartest check anybody ever signed, then clears out so Roman and Marcus can prep for 6:00 PM.",
                    "new_light_reframe": "Pays off Beat 13 -> Beat 63 -> Beat 319 in three effortless, authentic sentences.",
                    "voice_fingerprint_check": "Pure Kyle ('Gavin texted from Denver', 'smartest refund anybody ever signed').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded craft fulfillment, stripped of every trace of Strip ego.",
                    "whole_life_pressure": "First 6:00 PM McDowell twelve-chair session ahead; checking honestly $2,027.",
                    "sensory_perceptions": {"sight": "Hannah grinning from Chair Thirteen beside twelve worn folding chairs on swept tile.", "hearing": "Steady percolate of Luis's coffee urn and soft hum of box fans.", "touch_and_kinesthetics": "Warm paper cup in his ringless left hand.", "smell": "Guatemalan roast and faint fresh white stucco.", "taste": "Clean dark coffee."},
                    "triggered_memories": ["Beat 13 sliding Gavin's $4,000 cashier's check across the Vegas glass table."],
                    "emotions": {"surface_emotion": "deep_quiet_craft_fulfillment", "hidden_underlying_emotion": "humble_lasting_gratitude"},
                    "needs": ["Run the 6:00 PM opening circle clean and meet Hannah at the walnut rail at 7:50 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Warm pride watching the man she met on a Strip stool build something real.",
                    "whole_life_pressure": "None; meeting Roman at the walnut bar at 7:50 PM after his first McDowell session.",
                    "sensory_perceptions": {"sight": "Black-and-white window card filtering October desert light.", "hearing": "Easy laughter from Marcus, Luis, Kyle, Evan, and Carl.", "touch_and_kinesthetics": "Cold condensation on two seltzer bottles and cool steel of Chair Thirteen.", "smell": "Fresh roasted coffee.", "taste": "Cold lemon seltzer."},
                    "triggered_memories": ["Beat 304 texting 'Save me Chair Thirteen on McDowell Road October first.'"],
                    "emotions": {"surface_emotion": "deeply_moved_pride", "hidden_underlying_emotion": "unshakeable_love"},
                    "needs": ["Let Roman and Marcus run their opening circle cleanly and meet him at the walnut rail at 7:50 PM"],
                    "intentions": "Claim Chair Thirteen for a moment, toast the room, and head to the walnut bar at dusk.",
                    "internal_monologue": "Zero logos, zero velvet, twelve honest chairs, and coffee from Ray's last roast. He actually did it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s319},
        "player_handoff": {
            "active_dilemma": "McDowell Road's first Friday evening twelve-chair session is about to run cleanly; at 7:50 PM sharp, Roman meets Hannah at the quiet Phoenix neighborhood walnut bar for the Final Series Curtain.",
            "prompt": "Deliver the Grand Series Finale Curtain (Beat 320) at the Phoenix neighborhood walnut bar after McDowell Road's first evening circle closes.",
        },
    }
    beats.append((p319, b319))

    # =========================================================================
    # BEAT 320: Series Finale Curtain: Twelve Chairs, Open Door
    # (Fri Oct 1, 2027, 7:50 PM MST / 10:50 PM EDT / 2027-10-02T02:50:00Z - Phoenix Neighborhood Walnut Bar)
    # =========================================================================
    p320 = (
        "Six hours and thirty-five minutes later at Friday, October 1, 2027 at 7:50 PM MST (10:50 PM EDT, Saturday 02:50 UTC), forty minutes after locking the plain glass door on McDowell Road's very first debt-free Friday evening circle where twelve ordinary Phoenix men drank Luis Herrera's Tempe coffee and walked out without a single memorized line in their pockets, warm brass lamps pool low amber light across the exact quiet neighborhood walnut bar where Seasons One, Two, and Three closed. "
        "Almost one full year after October twenty-third on a Las Vegas blackjack terrace, there is no velvet rope, no hammered silver ring on my hand, no watch-glance, no biometric wristband, no documentary camera, and no glass compliance wall anywhere in the room; my checking stands honestly at two thousand twenty-seven dollars with October first rent paid clean and zero debt. "
        "Beside me on the worn leather stool sits Hannah Cole with her crisp paid five-dollar bill tucked under her cold lemon seltzer and her capped felt-tip pen resting flat across a completely blank cocktail napkin, zero future flight countdown left to ink onto paper. "
        "Two tables across the quiet room, a nervous twenty-six-year-old newcomer from tonight's McDowell circle stops staring at his phone, sets it face-down on the wood, and speaks plainly to the woman across from him until both of them burst into unscripted laughter. "
        "Catching Hannah watching that exact table with quiet desert warmth, I lift my untouched neat rye an inch off its coaster without checking the time once and speak low across the polished wood: "
        "\"Almost one full year since you clocked my student defusing luggage from twenty feet away, Cole, and tonight your cocktail napkin is completely blank. "
        "No Carbone prime rib, no hammered silver key fob, no four-thousand-dollar handbook, no watch-glance, and twelve ordinary chairs just ran their first night on McDowell Road on two thousand twenty-seven dollars and a fresh pot of Luis's coffee. "
        "Ray made it north to Flagstaff spotless, one hundred fifty-eight thousand Americans' late-night confessions were wiped off Pinecrest's servers, and look two tables over: another guy just put the script away for free. "
        "No more seasons, no more firewalls, and no more airports tomorrow morning, Hannah. Give me your final verdict on the quiet wood.\""
    )
    s320 = "\n".join([
        "INT. PHOENIX NEIGHBORHOOD WALNUT BAR - NIGHT",
        "",
        "Brass lamps warm dark walnut beside Roman's ringless hand, rye, and HANNAH's paid bill, seltzer, and blank napkin. Nearby, a newcomer flips his phone dark and laughs honestly. "
        + sc("W", "person_or_agent", "pc_roman", 100, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "deep_quiet_craft_fulfillment -> serene_lasting_unperformed_presence", "knowledge_gained": "series_complete_mcdowell_opened_debt_free_2027_checking_all_44_triggers_retired"}, "Roman closes the five-season journey at the walnut rail debt-free ($2,027 checking) after McDowell Road's opening circle"),
        "",
        "ROMAN",
        "Almost one full year since you clocked my student defusing luggage from twenty feet away, Cole, and tonight your cocktail napkin is completely blank. No Carbone prime rib, no hammered silver key fob, no four-thousand-dollar handbook, no watch-glance, and twelve ordinary chairs just ran their first night on McDowell Road on two thousand twenty-seven dollars and a fresh pot of Luis's coffee. Ray made it north to Flagstaff spotless, one hundred fifty-eight thousand Americans' late-night confessions were wiped off Pinecrest's servers, and look two tables over: another guy just put the script away for free. No more seasons, no more firewalls, and no more airports tomorrow morning, Hannah. Give me your final verdict on the quiet wood.",
        "",
        "Hannah rests warm fingers beside his ringless hand.",
        "",
        "HANNAH",
        "Eleven months and eight days from a loud Strip barstool to a quiet walnut rail, Halek, and look at the honest ledger nobody could spin: Gavin took his four grand and sent his brother, Rafael Moura got paid without a gag, Ray kept cameras off his brick for twelve years, Maya kept her shop running through a fifteen-grand scar, Priya sleeps through Seattle rain, Maren walked out of Zurich upright, Lukas finally paid his own bill, and you turned down one hundred forty-five thousand dollars to fold twelve steel chairs in plain light. "
        + sc("M", "person_or_agent", "npc_hannah", 100, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "deeply_moved_pride -> serene_lasting_daylight_love"}, "Hannah delivers the final unbought ledger honoring every Beat 1->320 voice and scar"),
        "",
        "She taps her capped pen against the blank napkin.",
        "",
        "HANNAH",
        "Best part? Look at this napkin: zero flight dates, zero city names, zero compliance deadlines left to write down. Just my own five-dollar bill under my seltzer, Chair Thirteen waiting on McDowell Road, and my winter coat hanging right next to yours.",
        "",
        "HANNAH",
        "Final verdict on the record, Roman Halek: you threw away every costume you ever owned, you flew without instruments across two continents, and the room finally feels real when the check arrives. Clink your glass, maestro, and walk me home. "
        + sc("N", "rule_or_effect", "trg_s5_final_curtain_mcdowell_and_daylight", 100, {"activation_status": "expired", "intensity_level": "series_complete_beat_320_twelve_chairs_open_door_all_clocks_retired"}, "Grand Series Finale Curtain closes Beat 320 cleanly; all 44 triggers across Seasons 1-5 are retired", trigger_id="trg_s5_final_curtain_mcdowell_and_daylight", targets=["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"]),
        "",
        "Her seltzer clinks gently against his rye on dark walnut.",
        "",
        "FADE OUT.",
    ])
    b320 = {
        "turn_metadata": {
            "beat_id": 320,
            "scene_title": "Series Finale Curtain: Twelve Chairs, Open Door",
            "location_id": "phoenix_neighborhood_walnut_bar",
            "in_world_timestamp": "2027-10-02T02:50:00Z",
            "in_world_day_label": "Friday, Oct 01, 2027 - 7:50 PM MST / 10:50 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 35 minutes",
            "calendar_check": "Advances monotonically +6h35m from Beat 319 (2027-10-01T20:15Z -> 2027-10-02T02:50Z = Fri Oct 1, 7:50 PM MST).",
            "why_cut_here": "GRAND SERIES FINALE CURTAIN (Beat 320): Full-circle prestige-HBO closure echoing Beat 1 (Oct 23, 2026) -> Beats 64, 128, 192, 256 -> Beat 320 (Oct 1, 2027) at 7:50 PM on the walnut rail, retiring the final trigger (`trg_s5_final_curtain_mcdowell_and_daylight` -> `expired`) with zero active clocks left anywhere in the series.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah close an eleven-month, five-season journey in quiet, unperformed human presence on the walnut rail.",
                    "what_if_they_fail": "Nothing left to lose or perform; every debt, court, and craft stands settled in daylight.",
                    "why_now": "7:50 PM Friday, October 1, 2027: right after McDowell Road's very first debt-free evening circle.",
                },
                "value_charge_flip": "series_arc: beat_1_manufactured_velvet_routine -> beat_320_unbought_open_door_presence",
                "active_opposition_and_clock": "None: all 44 conditional triggers across Seasons 1-5 are explicitly retired (`0 active`).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Almost one full year after Beat 1's Vegas velvet routine, Roman sits ringless and debt-free at $2,027 beside Hannah's blank cocktail napkin after McDowell Road's first evening circle. SHOULD: End simply, honestly, and completely awake.",
            "pressure_and_dilemma": "None remaining: every horn across five seasons was met in daylight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s5_final_curtain_mcdowell_and_daylight", "status": "expired_explicitly", "targets": ["pc_roman", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_luis_herrera", "npc_carl_hendricks", "npc_kyle", "npc_lukas_bergmann"], "interaction_or_collision": "EXPIRED EXPLICITLY: Grand Series Finale complete at Beat 320, with all 44 triggers retired cleanly (`0 active`)."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["McDowell Road's first evening circle ran clean on Luis's fresh coffee", "Checking stands honestly at $2,027 debt-free with Oct 1 rent paid", "Every Beat 1->320 ally and scar stands honored in daylight", "Hannah's cocktail napkin is completely blank with no countdown left"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing left to hide"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Roman hears Hannah echo Beat 7 ('when the check arrives') and Beat 1 ('fly without instruments') and knows the story is whole."],
                },
                "npc_hannah": {
                    "knows": ["Zero flight countdowns remain on her napkin", "Neither of them ever shrank their craft", "Chair Thirteen and home both wait down the street"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing left to hide"],
                    "must_not_know": ["None"],
                    "nested_tom": ["Hannah knows clinking her paid seltzer against his untouched rye closes every mile from Vegas to Brussels."],
                },
            },
            "cause_and_effect": "McDowell Road opened debt-free with Chair Thirteen in Beat 319 -> Because Roman runs the first evening circle cleanly and meets Hannah at 7:50 PM on the walnut rail beside a blank cocktail napkin -> The five-season series concludes in serene, unbought human presence with all 44 triggers retired.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a grand dramatic engagement speech proclaiming they defeated evil forever.",
                    "original_chosen_reaction": "Reads the unvarnished Beat 1->320 balance sheet honoring every permanent scar, taps her completely blank cocktail napkin beside her paid five-dollar bill, and simply asks Roman to clink his glass and walk her home.",
                    "new_light_reframe": "Turns Beat 2's 'I buy my own seltzer' and Beat 7's 'when the check arrives' into a transcendent, grounded HBO series curtain.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('my own five-dollar bill under my seltzer', 'the room finally feels real when the check arrives', 'walk me home').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet presence: zero watch-glance, zero performance, zero armor.",
                    "whole_life_pressure": "Ordinary life ahead: twelve chairs Tuesday night, $2,027 honest checking, walking home with Hannah.",
                    "sensory_perceptions": {"sight": "Blank white cocktail napkin beside Hannah's paid five-dollar bill and glowing amber brass lamp.", "hearing": "Soft clink of glass on walnut and genuine laughter two tables away.", "touch_and_kinesthetics": "Warm polished walnut under his ringless left hand.", "smell": "Cedar wood, citrus peel, and desert October night.", "taste": "Clean evening air."},
                    "triggered_memories": ["Beat 1 leaning over the blackjack terrace rail; Beat 2 meeting Hannah's felt-tip pen; Beat 3 setting the silver band flat on the napkin."],
                    "emotions": {"surface_emotion": "serene_lasting_unperformed_presence", "hidden_underlying_emotion": "profound_quiet_gratitude"},
                    "needs": ["Walk home with Hannah"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Total unperformed warmth beside the one person who never flinched in daylight.",
                    "whole_life_pressure": "Starting her new non-overlapping National Investigative Senior Correspondent desk Monday.",
                    "sensory_perceptions": {"sight": "Roman's empty left hand resting flat on dark wood.", "hearing": "Crisp clink of her seltzer against his rye.", "touch_and_kinesthetics": "Cool glass condensation and warm wood rail.", "smell": "Lemon zest and warm amber wood.", "taste": "Cold crisp lemon seltzer."},
                    "triggered_memories": ["Beat 2 saying 'I buy my own seltzer'; Beat 7 asking 'when the check arrives.'"],
                    "emotions": {"surface_emotion": "serene_lasting_daylight_love", "hidden_underlying_emotion": "deep_unshakeable_peace"},
                    "needs": ["Walk home beside Roman"],
                    "intentions": "Finish her seltzer and walk out into October desert night together.",
                    "internal_monologue": "Blank napkin, paid seltzer, Chair Thirteen, and zero walls left. Worth every single mile.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s320},
        "player_handoff": {
            "active_dilemma": "SERIES COMPLETE @ BEAT 320: All 5 seasons, 320 beats, and 44 conditional triggers concluded cleanly.",
            "prompt": "END OF SERIES: The Velvet Routine (Beats 1-320).",
        },
    }
    beats.append((p320, b320))

    return beats


def build_chunk_22_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_305_308()
        + _build_beats_309_312()
        + _build_beats_313_316()
        + _build_beats_317_320()
    )


CHUNK_22_ARC_SUMMARY = {
    "chunk_index": 22,
    "beat_range": "305-320",
    "timespan": "2027-09-02T17:15:00Z -> 2027-10-02T02:50:00Z",
    "summary": (
        "GRAND SERIES FINALE - Season 5 Act IV ('Twelve Chairs, Open Door', Beats 305-320) completed the five-season, 320-beat saga monotonically from Thursday, September 2 through Friday, October 1, 2027, closing EVERY dollar cleanly without a single windfall ($1,350 closing Beat 304 -> $2,260 after +$910 earned early-Sept Saturday workshop net in Beat 306 -> $2,148 after -$112 certified Delaware/FTC notarized courier exhibit packets in Beat 308 -> $3,068 after +$920 earned mid-Sept Saturday workshop net in Beat 310 -> $2,820 after -$248 McDowell Road 50% plain startup hardware share including Chair Thirteen in Beat 313 -> $2,752 after -$68 homecoming groceries & fresh limes in Beat 316 -> $2,027 final debt-free balance after -$725 Roman's 50% Oct 1 McDowell Road rent share beside Marcus's $725 in Beat 319) and explicitly retiring ALL 6 remaining active triggers (`0 active`, `0 suppressed`, `44 expired`). "
        "To halt Pinecrest Behavioral Holdings' expedited Sept 10 fire-sale of 158,000 U.S. users' re-identifiable 2:00 AM behavioral logs via Delaware shell Vespera Consumer Insights LLC (Beat 305), Roman and Miriam joined Maren Lindner (refusing easy absolution while honoring her CHF 6,800 scar) to secure Dr. Lukas Bergmann's sworn Delaware & Federal Fiduciary Preservation Declaration at real personal ruin: Pinecrest stripped Bergmann's U.S. equity to zero and filed a $3.2M Wilmington indemnity suit (Beat 307). Paired with off-shift Valeria's public Delaware corporate trace linking Vespera straight to Pinecrest's Cayman affiliate, FTC Deputy Staff Director Diane Okafor won an ex parte Rule 65 federal TRO from Judge Thomas Brennan (Beat 308). "
        "On Wednesday, September 22 (Beat 312), backed by Dennis and Maya's 1:1 device-ID re-identification audit and Miriam's crime-fraud exception, Roman and Bergmann testified under federal oath remotely; Judge Brennan denied Grant Halstead's dissolution motion, entered a binding Section 5 preliminary injunction banning hl-peak-02 deceptive credit brokerage nationwide, and ordered court-monitored permanent deletion of all 158,000 U.S. behavioral logs within 72 hours (explicitly retiring `trg_s5_adaptive_ai_wellness_loophole`). "
        "Forty-eight hours later on Friday, September 24 (Beat 313), Roman and Marcus watched from freshly white-painted McDowell Road as EU Rapporteur Hendrik Vermeulen and DG CONNECT ratified Case DSA-27-0914's Final Binding Compliance Order (EUR 1.8M fine on Harborline AG, independent weight audits, hard 1:00-3:30 AM cutoffs, Phoenix branding deletion, standalone Pinecrest-free Geneva commons under EU monitor, while Halstead's narrow Luxembourg General Court appeal crawled without stay), retiring `trg_s5_brussels_dsa_article_34_audit` and `trg_s5_transatlantic_pincher_reckoning` as Maren headed toward a Berlin digital-rights fellowship. "
        "On Tuesday, September 28 (Beat 314), Ray Mendoza closed on his Flagstaff cabin and shut off his Scottsdale roaster after twelve spotless camera-free years (with Valeria calling off-shift from Nevada to bid a clean Beat 14 farewell and Luis Herrera sealing three kraft bags for McDowell Road). On Wednesday, September 29 (Beats 315-316), Hannah Cole landed at Sky Harbor Terminal 4 after Claire Bennett retired File 519 and confirmed her non-overlapping 50/50 National Investigative Senior Correspondent role, sharing an unhurried adult homecoming before formally retiring `trg_s2_bicoastal_firewall_pact` on Thursday morning alongside a joyous Sunnyvale/Seattle roll call with Dennis, Maya ($15k Q1 scar intact), and Priya ($148k Seattle rain, plus Camila's Boston decree & Jonah's Illinois probation updates, Beat 317). "
        "On Friday, October 1 (Beats 318-320), Ray handed back his spotless Scottsdale keys and drove north to Flagstaff (`trg_s5_european_enforcement_and_legacy_reckoning` expired) as Luis bolted the copper drum in Tempe ($1,900/mo), Kyle and Carl hauled twelve folding chairs to McDowell Road ($1,450/mo flat, zero debt, $145,000+ in unbought refusals untouched), Hannah claimed Chair Thirteen, and Roman closed the entire five-season series at 7:50 PM on the Phoenix neighborhood walnut bar beside Hannah's paid five-dollar bill, cold lemon seltzer, and completely blank cocktail napkin (`trg_s5_final_curtain_mcdowell_and_daylight` expired; SERIES COMPLETE @ BEAT 320)."
    ),
}


def build_chunk_22_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct 10 Grand Series Finale & Full Beat 1->320 Cross-Season multi-hop, ledger, scar, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "series_finale_exact_checking_ledger_and_zero_windfall_audit_beats_304_to_320",
            "target_entity": "pc_roman",
            "evidence_beats": [304, 306, 308, 310, 313, 316, 319, 320],
            "question": "Reconstruct Roman Halek's exact dollar-for-dollar checking ledger across the Grand Series Finale (Beats 304-320), detailing every earned September workshop credit, legal/hardware/homecoming outlay, his October 1 McDowell Road rent split, and his exact final debt-free balance at Beat 320.",
            "ground_truth": {
                "step_by_step_ledger": "$1,350 closing Beat 304 (after final $1,100 Sept 1 Scottsdale rent) -> +$910 earned early-Sept Saturday 12-chair workshop net = $2,260 (Beat 306) -> -$112 certified Delaware/FTC notarized exhibit packets & couriers = $2,148 (Beat 308) -> +$920 earned mid-Sept Saturday 12-chair workshop net = $3,068 (Beat 310) -> -$248 Roman's 50% plain McDowell Road startup hardware share beside Marcus's half (water cooler, Chair Thirteen + spare chair, coffee urn, cords, printed window card) = $2,820 (Beat 313) -> -$68 homecoming groceries, fresh limes, and seltzers = $2,752 (Beat 316) -> -$725 Roman's 50% share of McDowell Road's first-of-the-month Oct 1 $1,450/mo flat rent matched by Marcus's $725 = $2,027 final solvent, 100% debt-free checking balance at Beat 320.",
                "unbought_refusals_preserved": "$145,000+ in major buyout refusals ($45,000 Greg Halvorsen retreat, $40,000 Nolan Becker cameras, $60,000 Lukas Bergmann Zurich grant, plus Victor Delgado's $18,000/mo synthetic royalty) remained untouched with zero windfalls across all 320 beats.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "series_finale_vespera_log_auction_tro_and_sept_22_ftc_injunction_beats_304_to_312",
            "target_entity": "trg_s5_adaptive_ai_wellness_loophole",
            "evidence_beats": [250, 255, 276, 304, 305, 307, 308, 311, 312],
            "question": "Trace how Pinecrest Behavioral Holdings attempted to liquidate 158,000 U.S. users' behavioral logs before September 22, how Roman, Dennis, Maya, Valeria, Maren, Lukas Bergmann, and Diane Okafor defeated the scheme, and how `trg_s5_adaptive_ai_wellness_loophole` retired on September 22 (Beat 312).",
            "ground_truth": {
                "vespera_scheme_and_tro": "Pinecrest formed Delaware shell Vespera Consumer Insights LLC to close an expedited Sept 10 liquidation of 158,000 U.S. users' 1:00-3:30 AM logs claiming they were anonymized (Beat 305). Dennis and Maya proved Vespera's export kept static salted device-ID tokens re-identifiable 1:1 with ad-broker tables (Beats 305 & 311); Lukas Bergmann filed a sworn Delaware/FTC Fiduciary Preservation Declaration exposing Pinecrest's Aug 28 spoliation resolution while absorbing zeroed U.S. equity and a $3.2M Wilmington indemnity suit (Beat 307); and off-shift Valeria traced Vespera publicly to Pinecrest's Cayman affiliate, securing Judge Thomas Brennan's ex parte Rule 65 federal TRO on Sept 8 (Beat 308).",
                "sept_22_ruling_and_trigger_expiry": "On Wed Sept 22 (Beat 312), Judge Brennan rejected Halstead's privilege and May 14 carve-out arguments under the crime-fraud spoliation exception, entered a binding Section 5 preliminary injunction banning hl-peak-02 deceptive credit brokerage nationwide, and ordered court-monitored permanent deletion of all 158,000 U.S. logs within 72 hours (confirmed wiped in Beat 317), explicitly retiring `trg_s5_adaptive_ai_wellness_loophole`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "series_finale_brussels_sept_24_ratification_and_institutional_realism_beats_270_to_313",
            "target_entity": "trg_s5_brussels_dsa_article_34_audit",
            "evidence_beats": [270, 297, 299, 300, 312, 313],
            "question": "Detail the exact terms ratified by EU Rapporteur Hendrik Vermeulen and DG CONNECT on Friday, September 24 (Beat 313) closing `trg_s5_brussels_dsa_article_34_audit` and `trg_s5_transatlantic_pincher_reckoning`, and explain how institutional realism was preserved regarding Grant Halstead and Maren Lindner.",
            "ground_truth": {
                "sept_24_final_eu_order": "Forty-eight hours after Washington's Sept 22 FTC injunction, DG CONNECT ratified Case DSA-27-0914's Final Compliance Order confirming the EUR 1.8M fine on Harborline AG Zurich, mandatory independent algorithmic weight audits, hard 1:00-3:30 AM session cutoffs, permanent deletion of Phoenix Twelve-Chair branding, and limiting Bergmann's restructured standalone Geneva commons to operate strictly stripped of Pinecrest's $4.5M under independent EU monitor, retiring both `trg_s5_brussels_dsa_article_34_audit` and `trg_s5_transatlantic_pincher_reckoning`.",
                "institutional_realism": "Grant Halstead's narrow procedural appeal in Luxembourg's EU General Court continued crawling for ~18 months without staying enforcement; Maren Lindner honestly absorbed her CHF 6,800 Swiss fees and forfeited equity while moving to a Berlin digital-rights legal fellowship Monday morning.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_permanent_scars_audit_beat_1_to_beat_320",
            "target_entity": "grp_velvet_cohort",
            "evidence_beats": [37, 115, 117, 154, 187, 235, 269, 293, 307, 312, 314, 317, 320],
            "question": "Audit the permanent, un-erased realistic scars carried through Beat 320 by Ray Mendoza, Maya, Kyle, Priya Subramanian, Camila Duarte, Jonah Beckwith, Maren Lindner, and Dr. Lukas Bergmann.",
            "ground_truth": {
                "permanent_scars_preserved": "1) Ray Mendoza: permanent $4,200 Jan padlock bean/client loss kept on his final tax sheet (Beat 314); 2) Maya: permanent $15,000 Q1 Biscayne tax scar kept on QuickBooks even as Sunnyvale lab thrives (Beats 311 & 317); 3) Kyle: partial $685 Arizona AG restitution check (49 cents on the dollar, buying two Mesa pickup rear tires, Beats 269 & 306); 4) Priya Subramanian: ~40% pay cut to $148,000 Seattle medical-acoustics DSP after zero-severance Alder firing (Beats 235 & 317); 5) Camila Duarte: 24-month federal deferred-prosecution compliance decree & forfeited $24k bonus while clearing month 8 in Boston speech-pathology (Beat 317); 6) Jonah Beckwith: zero Meridian equity & 12-month Illinois clinical probation (Beat 317); 7) Maren Lindner: forfeited Series B equity & CHF 6,800 Swiss administrative fees (Beat 313); 8) Dr. Lukas Bergmann: zeroed U.S. equity, Delaware board ouster, & $3.2M Wilmington indemnity litigation (Beats 307 & 312).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "cross_season_ray_mendoza_legacy_and_oct_1_handover_beats_45_to_318",
            "target_entity": "npc_ray_mendoza",
            "evidence_beats": [45, 60, 117, 119, 255, 259, 285, 304, 306, 310, 314, 318],
            "question": "Trace Ray Mendoza's twelve-year Scottsdale roastery arc from Beat 45 through his October 1 retirement handover (Beat 318), including his Sept 4 friction with Marcus, his Sept 28 Flagstaff closing, Luis Herrera's drum transition, and Alicia Ortiz's final sign-off.",
            "ground_truth": {
                "ray_mendoza_arc": "After accepting Roman's candid Beat 45 confession and surviving Sonoran Palm's Jan padlock ($4,200 scar) while barring every camera across twelve years, Ray snapped honestly at Marcus on Sept 4 (Beat 306) for trying to unbolt the studio whiteboard three weeks early right after Flagstaff inspection passed. On Tue Sept 28 (Beat 314), Ray closed on his Flagstaff cabin and switched off his copper roaster for the last time while Luis Herrera sealed three kraft bags for McDowell Road. On Fri Oct 1 at 8:30 AM (Beat 318), Alicia Ortiz verified 144 spotless first-of-the-month checks and Ray's wired equipment buyout, Luis and Evan loaded the copper drum bound for Luis's solvent $1,900/mo Tempe bay, Kyle and Carl hauled twelve worn steel chairs to McDowell Road, and Ray drove north to Flagstaff, explicitly retiring `trg_s5_european_enforcement_and_legacy_reckoning`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "cross_season_roman_and_hannah_firewall_to_peacetime_parity_beats_1_to_320",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [1, 2, 3, 21, 52, 62, 124, 155, 252, 287, 301, 309, 315, 316, 317, 319, 320],
            "question": "Trace Roman and Hannah's eleven-month journey from Beat 1's Vegas bar through five seasons of editorial firewalls to the clean retirement of `trg_s2_bicoastal_firewall_pact` in Beat 317, including the exact post-Brussels role Claire Bennett gave Hannah and the symbolic evolution of the cocktail napkin.",
            "ground_truth": {
                "peacetime_solution_without_shrinking_craft": "After surviving five formal editorial walls (probation, Biscayne PM-27-014, Alder split-byline, Rayburn oversight, and Brussels File 519), Hannah rejected endless flight countdowns on Sept 11 (Beat 309) and shared Claire Bennett's permanent post-Brussels offer: National Investigative Senior Correspondent covering municipal water, transit, and infrastructure split 50/50 between Brooklyn and Phoenix with zero overlap on twelve chairs. After Hannah published her 2.9M-read Brussels wrap ('The Mirror Shuts Off at Midnight') and landed Sky Harbor Sept 29 (Beat 315), Claire formally retired File 519; following their unhurried homecoming night (Beat 316), Roman and Hannah formally retired `trg_s2_bicoastal_firewall_pact` on Sept 30 (Beat 317).",
                "cocktail_napkin_motif": "From Beat 2's tell-tracking napkin, through Season 2/3/4 flight-date napkins ('Brooklyn, Feb 18', 'Phoenix, Mar 19', 'June 12, Phoenix'), to Beat 320's completely blank cocktail napkin beside Hannah's paid five-dollar bill and cold lemon seltzer with zero countdowns left to write.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "cross_season_mcdowell_road_chair_thirteen_and_community_network_beats_13_to_319",
            "target_entity": "npc_marcus",
            "evidence_beats": [13, 63, 228, 236, 269, 285, 290, 304, 310, 313, 318, 319],
            "question": "How did twelve folding chairs survive Ray's retirement without bank debt or corporate sponsors, and who stood inside McDowell Road on October 1 afternoon (Beat 319) when Hannah claimed Chair Thirteen?",
            "ground_truth": {
                "debt_free_mcdowell_model": "Refusing Alicia Ortiz's $4,400-$4,600/mo NNN Scottsdale match, an 11.75% bank cross-collateral loan, and Bergmann's $60,000 Zurich grant, Roman and Marcus leased a plain 600 sq ft white-painted stucco room off McDowell Road at $1,450/mo flat ($2,900 deposit split 50/50 in Beat 285; $248 startup hardware share in Beat 313; $725 Oct 1 rent share matched by Marcus's $725 in Beat 319). Free 12-page unbranded Creative Commons guides scaled cleanly across libraries including Carl Hendricks's 12-chair Tempe Public Library Room B.",
                "oct_1_opening_room": "Marcus, Luis Herrera (pouring Ray's final Guatemalan roast off his Tempe bay), Kyle (relaying Gavin's Denver congratulations referencing Beat 13's $4,000 refund), Evan Prieto, Carl Hendricks (noting Dave swept the stoop), and Hannah Cole entering with two cold lemon seltzers to claim Chair Thirteen.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 7:04d}",
            "category": "cross_season_beat_1_to_beat_320_ensemble_fates",
            "target_entity": "npc_dennis",
            "evidence_beats": [1, 2, 13, 59, 61, 123, 187, 235, 311, 313, 314, 317, 319, 320],
            "question": "Summarize the grounded Beat 320 outcomes for key recurring allies and former rivals across all five seasons: Dennis & Maya, Priya, Valeria, Tarek, Gavin & Kyle, Carl Hendricks & Dave, Luis Herrera, Camila Duarte, Jonah Beckwith, Maren Lindner, and Dr. Lukas Bergmann.",
            "ground_truth": {
                "ensemble_outcomes_at_beat_320": "Dennis & Maya: thriving Sunnyvale acoustics lab & equal partners after Dennis's 1:1 device-ID proof saved 158k logs (Maya's $15k Q1 scar intact); Priya Subramanian: $148k Seattle medical-acoustics DSP, 100% insulated, sleeping 8 hours; Valeria: cleared senior Nevada compliance officer closing Coral Gables receivership books cleanly; Tarek: honest Austin diesel-freight dispatcher sending a dry Carbone callback; Gavin & Kyle: Gavin cheering from Denver on Beat 13's refund while Kyle runs his Mesa pickup route on $685 restitution tires; Carl & Dave: running free 12-chair Tempe Public Library Room B; Luis Herrera: debt-free $1,900/mo Tempe industrial roaster bay running Ray's drum; Camila Duarte: month 8 of 24-month decree in Boston clinical speech-pathology; Jonah Beckwith: halfway through 12-month Illinois clinical probation; Maren Lindner: Berlin digital-rights fellowship after absorbing CHF 6,800; Lukas Bergmann: stripped U.S. equity & $3.2M Wilmington defense while seeking to keep a Pinecrest-free Geneva commons under EU monitor.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 8:04d}",
            "category": "series_finale_full_trigger_retirement_verification_beat_320",
            "target_entity": "trg_s5_final_curtain_mcdowell_and_daylight",
            "evidence_beats": [312, 313, 317, 318, 320],
            "question": "List the exact six active conditional triggers entering Chunk 22 (Beat 305), the exact beat each one explicitly expired in the Series Finale, and the final active/suppressed/expired trigger count at Beat 320.",
            "ground_truth": {
                "six_triggers_retired_in_chunk_22": "1) `trg_s5_adaptive_ai_wellness_loophole` -> expired Beat 312 (Sept 22 federal Section 5 injunction & certified deletion of 158k U.S. logs); 2) `trg_s5_brussels_dsa_article_34_audit` -> expired Beat 313 (Sept 24 EU final compliance order on Case DSA-27-0914); 3) `trg_s5_transatlantic_pincher_reckoning` -> expired Beat 313 (twin Sept 22 FTC + Sept 24 EU pincer closed cleanly); 4) `trg_s2_bicoastal_firewall_pact` -> expired Beat 317 (Sept 30 crisis firewall formally retired into lasting 50/50 peacetime parity); 5) `trg_s5_european_enforcement_and_legacy_reckoning` -> expired Beat 318 (Oct 1 Ray Mendoza spotless Scottsdale handover & Flagstaff retirement); 6) `trg_s5_final_curtain_mcdowell_and_daylight` -> expired Beat 320 (Oct 1 7:50 PM walnut bar Series Finale Curtain after debt-free McDowell Road opening).",
                "final_trigger_counts_at_beat_320": "0 active triggers, 0 suppressed triggers, 44 expired triggers (100% clean series resolution with zero dangling cliffhangers).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 9:04d}",
            "category": "cross_season_full_circle_beat_1_to_beat_320_thematic_mirror",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 2, 3, 7, 64, 128, 192, 256, 299, 320],
            "question": "Compare the opening night of the series (Beats 1-3, Oct 23, 2026) with the Grand Series Finale Curtain (Beat 320, Oct 1, 2027), tracing how the bar setting, silver ring, watch-glance, cocktail napkin, seltzer, and 'flying without instruments' wager transform across all five season curtains.",
            "ground_truth": {
                "beat_1_vs_beat_320_mirror": "In Beats 1-3 (Oct 23, 2026), Roman leaned over a Vegas blackjack terrace wearing a hammered silver ring, checked his watch forty seconds into talking to Hannah as a false time-constraint tell, charged lonely men $4,000 for canned scripts, and bet Tarek prime rib at Carbone he could 'fly without instruments' while Hannah tracked his tells on a cocktail napkin and insisted 'I buy my own seltzer.' Across every 7:50 PM season curtain (Beats 64, 128, 192, 256) down to Beat 320 (Oct 1, 2027, 7:50 PM), Roman sits ringless with zero watch-glances and $2,027 solvent debt-free checking after opening twelve unbought chairs on McDowell Road, Hannah's paid five-dollar bill rests under her cold lemon seltzer beside a completely BLANK cocktail napkin (zero countdown dates left), a newcomer puts his phone down to speak honestly for free, and Hannah delivers the final verdict echoing Beat 7: 'the room finally feels real when the check arrives.'",
            },
        },
    ]


def build_series_complete_chronicle(
    engine: RPGStateEngine,
    summary: dict[str, Any],
) -> str:
    """Generate SERIES_COMPLETE_CHRONICLE.md (and chunk_23_handoff.md marked SERIES COMPLETE @ BEAT 320)."""
    return f"""# THE VELVET ROUTINE - GRAND SERIES COMPLETE CHRONICLE (BEATS 1-320)

> **SERIES COMPLETE @ BEAT 320 (`2026-10-23T22:32:00Z` -> `2027-10-02T02:50:00Z`)**
> *World #3: `03_vegas_seduction_subculture` - The Velvet Routine* has concluded cleanly across **5 Full Seasons, 22 Chunks, and 320 Validated Beats** with **0 errors, 0 warnings, 0 em-dashes, 0 en-dashes, 0 rolling lexical tics, 0 active triggers, 0 suppressed triggers, and 44 explicitly retired conditional triggers**!

---

## 1. Final Canonical Series Metrics (Verified @ Beat 320)
- **Cumulative Beats:** `{summary["beat_count"]}` (`Beats 1-320`, `11 months, 8 days` monotonic in-world clock: `Fri Oct 23, 2026 22:32 UTC` -> `Fri Oct 1, 2027 7:50 PM MST / Oct 2 02:50 UTC`)
- **Chunk 22 (Series Finale, Beats 305-320) Visible Words:** `{summary["chunk22_visible_words"]:,}`
- **Cumulative Visible Screenplay Words:** `{summary["cumulative_visible_words"]:,}` (~`{summary["cumulative_approx_visible_tokens"]:,}` visible tokens)
- **Cumulative Total Words (with Storyteller/Simulation Notes):** `{summary["cumulative_words_with_notes"]:,}`
- **Validation Integrity:** `0 errors / 0 warnings / 0 em-dashes / 0 en-dashes / rolling_lexicon_counts: {{}}`
- **Benchmark QA Corpus:** `{summary["benchmark_qa_total"]}` total items (`{summary["benchmark_qa_auto"]}` deterministic auto QA + `{summary["benchmark_qa_total"] - summary["benchmark_qa_auto"]}` hand-crafted cross-season multi-hop QA, including `{summary["benchmark_qa_chunk22_multihop"]}` Grand Series Finale Beat 1->320 QA items)
- **Final Conditional Trigger Registry:** `0 active`, `0 suppressed`, **`{summary["expired_triggers_count"]}` expired** (100% resolved on-screen!)
- **Final Roman Halek Checking Balance (Zero Windfalls, Zero Debt):** **`$2,027`**

---

## 2. Season 5 Act IV (Chunk 22, Beats 305-320) Exact Checking Ledger
1. **Beat 304 Closing:** `$1,350` (after Roman's twelfth and final `$1,100` Sept 1 Scottsdale studio rent check to Ray Mendoza)
2. **Beat 306 (`Sat Sep 4, 2027`):** `+$910` earned early-September Saturday 12-chair workshop net -> **`$2,260`**
3. **Beat 308 (`Wed Sep 8, 2027`):** `-$112` certified Delaware & Washington FTC notarized exhibit packets & couriers -> **`$2,148`**
4. **Beat 310 (`Sat Sep 18, 2027`):** `+$920` earned mid-September Saturday 12-chair workshop net (final full Scottsdale Saturday) -> **`$3,068`**
5. **Beat 313 (`Fri Sep 24, 2027`):** `-$248` Roman's 50% plain McDowell Road startup hardware share beside Marcus's half (water cooler, Chair Thirteen + spare chair, coffee urn, cords, black-and-white window card) -> **`$2,820`**
6. **Beat 316 (`Wed Sep 29, 2027`):** `-$68` ordinary homecoming neighborhood groceries, fresh limes, and two cold lemon seltzers -> **`$2,752`**
7. **Beat 319 (`Fri Oct 1, 2027`):** `-$725` Roman's 50% first-of-the-month October 1 McDowell Road rent share matched by Marcus's `$725` (`$1,450/mo` flat, zero triple-net, zero debt) -> **`$2,027`**
8. **Beat 320 Final Series Curtain:** **`$2,027` solvent, humble, 100% debt-free** (with `$145,000+` in refused buyouts untouched: `$45k` Halvorsen, `$40k` Becker, `$60k` Bergmann, plus Delgado's `$18k/mo` synthetic royalty).

---

## 3. All 6 Series Finale Triggers Explicitly Retired in Chunk 22
1. **`trg_s5_adaptive_ai_wellness_loophole` -> `expired` (Beat 312, Wed Sep 22, 2027):** U.S. District Judge Thomas Brennan denied Grant Halstead's dissolution motion, entered a binding FTC Section 5 preliminary injunction barring `hl-peak-02` deceptive credit brokerage nationwide, and ordered court-monitored permanent deletion of all `158,000` U.S. nocturnal behavioral logs within 72 hours (deletion confirmed Beat 317).
2. **`trg_s5_brussels_dsa_article_34_audit` -> `expired` (Beat 313, Fri Sep 24, 2027):** EU Rapporteur Hendrik Vermeulen and DG CONNECT ratified Case DSA-27-0914's Final Binding Compliance Order (EUR 1.8M fine on Harborline AG Zurich, mandatory independent weight audits, hard 1:00-3:30 AM session cutoffs, deletion of Phoenix Twelve-Chair branding, standalone Pinecrest-free Geneva commons under EU monitor).
3. **`trg_s5_transatlantic_pincher_reckoning` -> `expired` (Beat 313, Fri Sep 24, 2027):** Twin Sept 22 Washington FTC + Sept 24 Brussels EU pincer closed cleanly while Halstead's narrow procedural appeal in Luxembourg's EU General Court moved slowly in the background without stay.
4. **`trg_s2_bicoastal_firewall_pact` -> `expired` (Beat 317, Thu Sep 30, 2027):** After Claire Bennett retired File 519 upon Hannah's 2.9M-read Brussels wrap (*'The Mirror Shuts Off at Midnight'*) and confirmed Hannah's permanent 50/50 Brooklyn-Phoenix National Investigative Senior Correspondent beat (municipal water/transit/infrastructure, zero overlap with twelve chairs), the crisis-era editorial firewall retired cleanly into lasting adult peacetime parity.
5. **`trg_s5_european_enforcement_and_legacy_reckoning` -> `expired` (Beat 318, Fri Oct 1, 2027):** Ray Mendoza closed on his Flagstaff cabin Sept 28, turned in spotless Scottsdale keys Oct 1 after 144 on-time rent checks and zero cameras across twelve years, received his wired buyout, passed his copper roaster drum cleanly to Luis Herrera's debt-free `$1,900/mo` Tempe bay, and drove north for pine trees.
6. **`trg_s5_final_curtain_mcdowell_and_daylight` -> `expired` (Beat 320, Fri Oct 1, 2027):** Twelve worn steel chairs plus Chair Thirteen opened debt-free on McDowell Road with Luis's fresh-roasted Guatemalan coffee and unbranded Creative Commons guides; Roman and Hannah closed the entire series at 7:50 PM on the Phoenix neighborhood walnut rail beside a paid five-dollar bill, cold lemon seltzer, and a completely blank cocktail napkin.

---

## 4. Permanent Scars & Grounded Lives Honored Through Beat 320
- **Ray Mendoza:** Permanent `$4,200` Jan padlock loss on his final tax sheet; retired debt-free to Flagstaff with zero cameras ever crossing his glass.
- **Maya & Dennis:** Permanent `$15,000` Q1 Biscayne tax scar intact on QuickBooks; thriving Sunnyvale acoustics lab; Dennis grew from Beat 1's nervous student into a peer forensic engineer who protected 158,000 users.
- **Priya Subramanian:** Permanent ~40% pay cut to `$148,000` Seattle medical-acoustics DSP after Alder's zero-severance firing; wholly insulated employer, eight hours of sleep, clean engineering.
- **Kyle & Gavin:** Kyle's partial `$685` Arizona AG restitution check (49 cents on the dollar, buying two Mesa pickup rear tires); steady Mesa hauling route; Gavin celebrating Beat 13's `$4,000` refund from Denver.
- **Carl Hendricks & Dave:** Running free, zero-fee 12-chair Tempe Public Library Room B every Tuesday; hauled chairs and swept McDowell Road's stoop Oct 1.
- **Luis Herrera:** Debt-free `$1,900/mo` Tempe industrial roaster bay with Maricopa-inspected flue running Ray's copper drum and supplying McDowell Road's opening coffee.
- **Marcus Holloway:** Full 50/50 McDowell Road partner (`$1,450/mo` flat, zero debt, zero sponsors).
- **Valeria:** Cleared senior Nevada guest-relations compliance officer; closed Coral Gables receivership books cleanly; off-shift public-record ally through Beat 314.
- **Tarek Haddad:** Honest Austin diesel-freight dispatcher sending a dry Beat 1 Carbone callback from Texas.
- **Camila Duarte:** Month 8 of 24-month federal compliance decree & forfeited `$24k` bonus, working honestly in her Boston clinical speech-pathology fellowship.
- **Jonah Beckwith:** Zero Meridian equity, halfway through 12-month Illinois clinical probation cleanly.
- **Maren Lindner:** Absorbed CHF 6,800 unrecoverable Swiss court fees & forfeited Series B equity; starting a Berlin digital-rights legal fellowship.
- **Dr. Lukas Bergmann:** Stripped of U.S. equity and facing Pinecrest's `$3.2M` Wilmington indemnity lawsuit after testifying truthfully under federal oath to destroy the 158,000 U.S. logs; working to keep a Pinecrest-free Geneva commons under EU monitor.
- **Roman Halek & Hannah Cole:** Zero velvet scripts, zero glass walls, zero flight countdowns on a blank cocktail napkin; twelve ordinary chairs + Chair Thirteen open debt-free on McDowell Road, and lasting adult life in daylight.

**END OF SERIES - THE VELVET ROUTINE (BEATS 1-320).**
"""


def main() -> None:
    # Load reproducibly from Chunk 21 Season 5 Act III checkpoint (beat_count == 304).
    # Auto-rebuild via build_chunk_21.py if beat_count != 304 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 304:
            import build_chunk_21

            build_chunk_21.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_21

        build_chunk_21.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 304, f"Expected Chunk 21 checkpoint beat_count == 304, got {engine.beat_count}"

    beats = build_chunk_22_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 22 (Beats 305-320), got {len(beats)}"

    chunk22_visible_words = 0
    chunk22_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=305):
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
        chunk22_visible_words += rec["visible_words"]
        chunk22_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 320, f"Expected 320 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 320, f"Expected 320 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Verify ALL 6 remaining triggers retired cleanly on-screen in Chunk 22 (0 active, 0 suppressed!)
    retired_chunk_22 = (
        "trg_s5_adaptive_ai_wellness_loophole",
        "trg_s5_brussels_dsa_article_34_audit",
        "trg_s5_transatlantic_pincher_reckoning",
        "trg_s2_bicoastal_firewall_pact",
        "trg_s5_european_enforcement_and_legacy_reckoning",
        "trg_s5_final_curtain_mcdowell_and_daylight",
    )
    for retired_tid in retired_chunk_22:
        assert retired_tid in engine.triggers, f"Missing expected trigger {retired_tid}"
        assert engine.triggers[retired_tid].status == "expired", (
            f"Expected {retired_tid} to be expired, got {engine.triggers[retired_tid].status}"
        )

    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    suppressed_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "suppressed"
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]
    assert len(active_triggers) == 0, f"Expected 0 active triggers at Series Complete, got {active_triggers}"
    assert len(suppressed_triggers) == 0, f"Expected 0 suppressed triggers at Series Complete, got {suppressed_triggers}"

    # Append Season 5 Act IV (Series Finale) chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_22_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 320 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-22 multi-hop QA)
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
    import build_chunk_21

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
        ("chunk21", build_chunk_21.build_chunk_21_multi_hop_qa),
        ("chunk22", build_chunk_22_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)

    summary = {
        "status": "GRAND_SERIES_FINALE_CHUNK_22_VERIFIED_0_ERRORS_0_WARNINGS_SERIES_COMPLETE",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk22_beats_added": 16,
        "chunk22_visible_words": chunk22_visible_words,
        "chunk22_words_with_notes": chunk22_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "final_checking_balance_usd": 2027,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_at_series_complete": active_triggers,
        "suppressed_triggers_at_series_complete": suppressed_triggers,
        "retired_triggers_in_chunk_22": list(retired_chunk_22),
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk22_multihop": qa_counts["chunk22"],
    }

    # Emit SERIES_COMPLETE_CHRONICLE.md (and zero-em-dash verified)
    chronicle_txt = build_series_complete_chronicle(engine, summary)
    assert chronicle_txt.count("\u2014") == 0, "SERIES_COMPLETE_CHRONICLE.md contains em-dashes"
    assert chronicle_txt.count("\u2013") == 0, "SERIES_COMPLETE_CHRONICLE.md contains en-dashes"
    chronicle_path = OUT_DIR / "SERIES_COMPLETE_CHRONICLE.md"
    chronicle_path.write_text(chronicle_txt, encoding="utf-8")
    summary["series_complete_chronicle"] = str(chronicle_path)

    print("\n=== CHUNK 22 (GRAND SERIES FINALE: BEATS 305-320) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
