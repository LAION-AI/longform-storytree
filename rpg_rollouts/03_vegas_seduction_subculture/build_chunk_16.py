#!/usr/bin/env python3
"""Build & Validate Chunk 16 - Season 4 Act II: 'The Two-Fourteen Cut & The Rayburn Letter' (Beats 209-224) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 15 Season 4 Act I checkpoint (beat_count == 208)
- Auto-rebuilds via build_chunk_15.py if beat_count != 208 for 100% deterministic reproducibility
- Advances 16 sequential Season 4 Act II beats (Beats 209-224, Tue Mar 23 - Thu Apr 15, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-4 scar and exact solvent checking ledger ($4,280 baseline -> $5,120
  after +$840 late-March twelve-chair net -> $4,020 after -$1,100 April 1 Ray Mendoza studio rent ->
  $3,290 after -$388 PHX-DCA economy round-trip & -$342 3-night Arlington economy room; zero windfalls)
- Pays off Beat 208's 2:14 cliffhanger via Beat 34/37's Rafael Moura (paid $6,500 with zero NDA),
  defeats Halstead's emergency APA bias challenge against Priya (retiring `trg_s4_kstreet_rio_clip_smear`),
  freezes Becker's Moura hush-money edit via Burbank E&O clearance counsel Paul Lindgren (retiring
  `trg_s4_docuseries_source_crossfire`), and plants 2 tightly plotted Act II triggers
  (`trg_s4_hill_oversight_subpoena_clock`, `trg_s4_eo_cut_and_dc_ambush_trap`)
- Includes 1 deeply earned consensual adult reunion sensual sequence (Beat 221 -> Beat 222 morning aftermath)
  balancing 50% non-graphic soft-erotic adult prose with 50% crisp HBO fade-to-black
- Closes on Beat 224's Season 4 Act II Cliffhanger (12 hours before the Friday April 16 Washington DC FTC panel)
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


def _build_beats_209_212() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 209: Two Minutes Fourteen
    # (Tue Mar 23, 2027, 8:05 PM MST / 11:05 PM EDT / 2027-03-24T03:05:00Z - Roman's Phoenix Kitchen)
    # =========================================================================
    p209 = (
        "Twenty minutes after Beat 208's courtyard alerts, at Tuesday, March 23, 2027 at 8:05 PM MST (11:05 PM EDT, Wednesday 03:05 UTC), I set my laptop open on my plain Phoenix kitchen oak beside Hannah's cooling mint tea and stream strictly the public three-minute Los Angeles trade trailer for Glass House Pictures' 'The Velvet Trap' so zero confidential legal files cross our firewall. "
        "We watch my spliced October 2023 Rio audio, Greg Halvorsen's Scottsdale sidewalk outburst, and a crisp telephoto public-sidewalk shot of Hannah and me stepping past the Sky Harbor Terminal Four glass doors last Friday evening, right before I hit spacebar hard at the exact two-fourteen mark where Tarek warned us to freeze the frame. "
        "Staring back at us under soft Hollywood studio light sits Rafael Moura, the March sixteenth, twenty twenty-four Leblon and Rio promoter I wired my last six thousand five hundred dollars to on October twenty-eighth with zero non-disclosure agreement per Claire Bennett's explicit Season One order, holding up a blown-up copy of my bank wire slip while Becker's narration calls it pre-publication hush money. "
        "Keeping my voice utterly flat and my ringless left hand steady beside the keyboard, I look across at Hannah: "
        "\"Freeze right there at two-fourteen, Hannah. That is Rafael Moura from March sixteenth, twenty twenty-four, the exact man Claire Bennett ordered me to pay six thousand five hundred dollars in broad daylight on October twenty-eighth with zero non-disclosure clause so nobody could call it hush money. "
        "Look at what Nolan Becker just did to my honesty: he flew to Miami, handed Moura twenty-five grand for ninety minutes in a chair, chopped out the zero-NDA receipt Claire's own fact-checkers verified in October, and edited my bank wire straight next to a telephoto Sky Harbor shot of the two of us. "
        "Zero strategy crossing your wall tonight; just tell me straight what that Sky Harbor frame hands House Commerce tomorrow morning.\""
    )
    s209 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NIGHT",
        "",
        "Laptop light freezes at 2:14 on RAFAEL MOURA, 36, holding Roman's Oct 28 $6,500 wire slip. HANNAH stands beside plain oak, eyes locked on the frame.",
        "",
        "ROMAN",
        "Freeze right there at two-fourteen, Hannah. That is Rafael Moura from March sixteenth, twenty twenty-four, the exact man Claire Bennett ordered me to pay six thousand five hundred dollars in broad daylight on October twenty-eighth with zero non-disclosure clause so nobody could call it hush money. Look at what Nolan Becker just did to my honesty: he flew to Miami, handed Moura twenty-five grand for ninety minutes in a chair, chopped out the zero-NDA receipt Claire's own fact-checkers verified in October, and edited my bank wire straight next to a telephoto Sky Harbor shot of the two of us. Zero strategy crossing your wall tonight; just tell me straight what that Sky Harbor frame hands House Commerce tomorrow morning. "
        + sc("W", "object", "obj_velvet_trap_trailer_214", 75, {"spatial_location": "la_streaming_trades_and_roman_laptop", "functional_or_digital_state": "becker_3min_trailer_shows_rafael_moura_at_214_framing_oct_28_6500_zero_nda_wire_as_hush_money_beside_sky_harbor_telephoto_clip"}, "Roman and Hannah freeze Becker's trailer at 2:14 identifying Rafael Moura framing the Oct 28 $6,500 zero-NDA wire as hush money"),
        "",
        "HANNAH",
        "God, Roman, look at how clean and vicious Becker cut those ten seconds. First he puts Rafael Moura holding your real October twenty-eighth six-thousand-five-hundred-dollar bank transfer under a moody narrator asking who gets silenced before a magazine goes to press, leaving out that David Alvarez at Pacific Monthly literally verified Moura's signed zero-NDA acknowledgment the exact same afternoon! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "fierce_unbought_resolve -> sharp_cold_clarity", "knowledge_gained": "identified_rafael_moura_at_214_in_public_trailer_and_sky_harbor_telephoto_framing"}, "Hannah recognizes Becker's deliberate omission of the verified Oct 28 zero-NDA acknowledgment"),
        "",
        "Hannah taps the timeline bar ten seconds earlier where the Terminal Four curb still sits paused.",
        "",
        "HANNAH",
        "Then he cuts straight from Moura's bank slip to a two-hundred-millimeter sidewalk shot of you carrying my canvas tote past Sky Harbor Terminal Four Friday evening, timed four days before Diane Okafor locked you onto the April sixteenth FTC panel! You know exactly what Grant Halstead's allies on the House Commerce Subcommittee are going to do with that frame at nine a.m. Eastern tomorrow: they will wave it at Pacific Monthly's holding board claiming my Washington reporting and your federal testimony are one coordinated press stunt! "
        + sc("N", "rule_or_effect", "trg_s4_docuseries_source_crossfire", 50, {"intensity_level": "rafael_moura_unmasked_at_214_hush_money_edit_collides_with_sky_harbor_telephoto_frame"}, "Moura's 2:14 hush-money edit collides directly with the Sky Harbor telephoto frame ahead of Washington"),
        "",
        "HANNAH",
        "Here is the only reason I am not throwing my laptop across this kitchen: Arthur Glick stamped my March nineteenth through twenty-fifth travel disclosure before my plane ever left LaGuardia, and Claire already holds Moura's signed zero-NDA sheet in our Season One legal vault! Do not touch a single Pacific Monthly record on your end, Roman; pull your own October bank paperwork with Miriam Cho tomorrow after my plane leaves, and let me walk into West Twenty-Third Street with both boots on the ground.",
        "",
        "Roman clicks the trailer tab shut as his phone buzzes once with a silent calendar reminder for 6:15 AM Sky Harbor departure.",
        "",
        "HANNAH",
        "Five hours until sunrise at Terminal Four. Put both phones away until dawn, because neither of us is giving Nolan Becker our last quiet night in Phoenix.",
    ])
    b209 = {
        "turn_metadata": {
            "beat_id": 209,
            "scene_title": "Two Minutes Fourteen",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-24T03:05:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 8:05 PM MST / 11:05 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from Beat 208 (2027-03-24T02:45Z -> 03:05Z = Tue Mar 23, 8:05 PM MST / 11:05 PM EDT).",
            "why_cut_here": "Cuts immediately after unmasking Rafael Moura at 2:14 and exposing how Becker weaponized Roman's Beat 34/37 zero-NDA honesty alongside the Sky Harbor telephoto shot.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want to identify who Becker paid $25,000 from March 2024 and gauge the exact blast radius on House Commerce without breaching their editorial firewall.",
                    "what_if_they_fail": "Becker's 'hush-money' edit and Sky Harbor telephoto shot stampede Pacific Monthly's corporate board and taint April 16 FTC testimony.",
                    "why_now": "Becker's 3-minute trade trailer just went viral 7 minutes ago and Hannah flies east at dawn.",
                },
                "value_charge_flip": "past_honesty_shield: clean -> weaponized_by_selective_editing",
                "active_opposition_and_clock": "Nolan Becker's live trade trailer + House Commerce Subcommittee opening at 9:00 AM EDT + Halstead's APA strike on Priya.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman's Season 1 refusal to put a gag clause on Rafael Moura's $6,500 wire left Moura legally free to sell an interview to Becker, who edited out the zero-NDA truth. SHOULD: Radical transparency should protect a witness, yet selective editing can invert even clean paper unless countered through institutional channels.",
            "pressure_and_dilemma": "Roman cannot pull Pacific Monthly's Season 1 vault files without breaching the firewall, nor can he afford a defamation lawsuit on $4,280 in checking.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Both view strictly the public trade trailer while keeping Pacific Monthly's Season 1 vault and Miriam Cho's legal lane completely separated."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Becker's Sky Harbor frame feeds directly into House Commerce's oversight inquiry ahead of April 16."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker bypasses Ray's no-camera roastery using public Terminal 4 B-roll and paid March 2024 source Rafael Moura."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's emergency APA bias challenge against Priya awaits Sunnyvale response tomorrow."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Moura's 2:14 hush-money edit reveals Becker's workaround after Tarek and Jonah refused."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Rafael Moura took Becker's $25,000 and holds up Roman's real Oct 28, 2026 $6,500 wire receipt at 2:14", "Becker cut out the zero-NDA condition Claire mandated in Beat 34/37", "Checking sits at $4,280"],
                    "falsely_believes": ["Moura deliberately lied on camera calling the wire hush money (actually Moura stated zero NDA at minute 42 and Becker edited it out)"],
                    "hides": ["Nothing from Hannah on public media; keeps Miriam Cho legal steps off her wall"],
                    "must_not_know": ["What Moura actually told Becker's unedited camera until Beat 211", "The exact basis of Halstead's APA bias challenge against Priya's Sunnyvale consulting checks"],
                    "nested_tom": ["Roman expects Becker's edit to rattle West 23rd's corporate board unless Moura's zero-NDA paper is put on formal notice."],
                },
                "npc_hannah": {
                    "knows": ["Moura is at 2:14 and Becker shot a telephoto clip of her and Roman outside Sky Harbor Terminal 4", "Arthur Glick stamped her March 19-25 travel disclosure before departure", "David Alvarez verified Moura's zero-NDA acknowledgment in Oct 2026"],
                    "falsely_believes": ["House Commerce's oversight inquiry will stay strictly procedural once Arthur shows her stamped log"],
                    "hides": ["Deep fatigue knowing Claire's 30% Q2 budget cut leaves her facing Washington and Brussels solo"],
                    "must_not_know": ["Miriam Cho's forthcoming E&O completion-bond strategy"],
                    "nested_tom": ["Hannah knows Claire's holding board will panic seeing the Sky Harbor frame beside House Commerce's letter."],
                },
                "npc_rafael_moura": {
                    "knows": ["He accepted $25,000 from Nolan Becker in Miami to speak about March 2024 Rio and the Oct 28 $6,500 wire", "He told Becker's camera that Roman refused any NDA"],
                    "falsely_believes": ["Becker kept his full context intact in the trade trailer"],
                    "hides": ["Used Becker's $25,000 to clear his brother's Ipanema bar lease"],
                    "must_not_know": ["That Roman and Hannah just watched the 2:14 hush-money edit tonight"],
                    "nested_tom": ["Moura assumes Roman can't complain because Roman explicitly declined an NDA in October."],
                },
            },
            "cause_and_effect": "Tarek's Beat 208 warning pointed to the 2:14 mark -> Because Roman refused a gag clause on Moura's $6,500 wire in Beat 37, Moura legally sold an interview to Becker, who edited out the zero-NDA truth beside a Sky Harbor telephoto clip -> Roman must confront Moura cleanly tomorrow without breaching Hannah's West 23rd wall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Breaks down over the telephoto Sky Harbor shot or begs Roman to skip Washington.",
                    "original_chosen_reaction": "Dissects Becker's editing trick with crisp journalist precision, points immediately to Arthur Glick's stamped travel disclosure and David Alvarez's Oct 28 zero-NDA record, and draws a clean firewall line before dawn.",
                    "new_light_reframe": "Turns Becker's ambush into an institutional paper war where spotless Season 1 habits become the real counter-weapon.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('clean and vicious', 'two-hundred-millimeter sidewalk shot', 'both boots on the ground').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp sting of irony seeing Beat 37's most expensive act of honesty twisted into a hush-money soundbite; keeps old Vegas retaliation reflex locked flat.",
                    "whole_life_pressure": "Checking at $4,280; Hannah flies out at 6:15 AM MST; April 1 studio rent due in eight days.",
                    "sensory_perceptions": {
                        "sight": "Frozen 2:14 frame of Rafael Moura under studio softbox lighting beside a yellow wire slip.",
                        "hearing": "Hum of the kitchen refrigerator after the laptop audio cuts off.",
                        "touch_and_kinesthetics": "Cool oak edge beneath his ringless left wrist.",
                        "smell": "Faint cooling peppermint tea.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 34 diner speakerphone where Claire forbade any NDA on Moura; Beat 37 downtown Vegas bank branch wiring his last $6,500."],
                    "emotions": {"surface_emotion": "flat_analytical_command", "hidden_underlying_emotion": "cold_fury_at_seeing_honesty_edited_into_sleaze"},
                    "needs": ["Verify Moura's exact words tomorrow with Miriam Cho without contaminating Hannah's reporting"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Protective newsroom discipline kicking in automatically ahead of a brutal solo April across two continents.",
                    "whole_life_pressure": "5:15 AM airport alarm; 30% slashed Q2 travel budget; House Commerce press inquiry awaiting in New York.",
                    "sensory_perceptions": {
                        "sight": "Her own canvas tote frozen on a telephoto sidewalk frame next to Roman's elbow.",
                        "hearing": "Quiet click as Roman closes the browser tab.",
                        "touch_and_kinesthetics": "Tired stiffness between her shoulder blades.",
                        "smell": "Cooling mint tea and desert air through the cracked kitchen window.",
                        "taste": "Bitter lukewarm mint.",
                    },
                    "triggered_memories": ["Beat 96 Chambers Street lobby photo leaked by Rafael Solis to The Media Ledger."],
                    "emotions": {"surface_emotion": "sharp_cold_clarity", "hidden_underlying_emotion": "stubborn_refusal_to_let_camera_ambushes_dictate_her_life"},
                    "needs": ["Sleep five clean hours before Terminal Four and hit West 23rd ahead of House Commerce"],
                    "intentions": "Keep her wall spotless and let Arthur Glick's stamped paperwork crush the Sky Harbor insinuation.",
                    "internal_monologue": "Solis used a lobby still in January, now Becker uses a Sky Harbor telephoto lens in March. Same cheap trick, same answer: stamped receipts and zero flinching.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael_moura",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic nightlife survivor relief after clearing his brother's bar lease with Becker's check.",
                    "whole_life_pressure": "Managing late-night Miami staffing schedules in Brickell.",
                    "sensory_perceptions": {"sight": "Neon bar tabs on a Brickell office desk.", "hearing": "Distant bass from South Miami Avenue.", "touch_and_kinesthetics": "Warm cell phone in his shirt pocket.", "smell": "Stale espresso and lime.", "taste": "Sweet cafecito."},
                    "triggered_memories": ["Signing Roman's Oct 28 zero-NDA acknowledgment and thinking the guy had lost his mind."],
                    "emotions": {"surface_emotion": "breezy_pragmatism", "hidden_underlying_emotion": "slight_unease_about_hollywood_producers"},
                    "needs": ["Keep his Miami hospitality roster running smoothly"],
                    "intentions": "Ignore trade blogs until his phone rings tomorrow.",
                    "internal_monologue": "Twenty-five grand cash for ninety minutes of truth about March twenty twenty-four. Roman didn't want an NDA, so that's on him.",
                    "offscreen_activity": "Checks late staffing sheets in his Brickell office, unaware Becker cut his 'zero NDA' line out of the 2:14 trade trailer.",
                },
            ],
        },
        "screenplay_beat": {"script": s209},
        "player_handoff": {
            "active_dilemma": "Rafael Moura is the 2:14 trailer witness, his Oct 28 $6,500 zero-NDA wire twisted into 'hush money' beside a Sky Harbor telephoto clip of you and Hannah.",
            "prompt": "See Hannah off at Sky Harbor Terminal Four at sunrise before confronting Rafael Moura on Miriam Cho's recorded line.",
        },
    }
    beats.append((p209, b209))

    # =========================================================================
    # BEAT 210: Terminal Four Without a Lens
    # (Wed Mar 24, 2027, 6:15 AM MST / 9:15 AM EDT / 13:15 UTC - Sky Harbor Terminal 4 Curb)
    # =========================================================================
    p210 = (
        "Ten hours and ten minutes later at Wednesday, March 24, 2027 at 6:15 AM MST (9:15 AM EDT, 13:15 UTC), pale pink desert sunrise washes the exact concrete departures curb outside Phoenix Sky Harbor Terminal Four where Hannah flew east in November and returned in January, and where Nolan Becker's telephoto scout caught us Friday evening. "
        "I scan the slow shuttle lane once with calm alertness, spot zero matte-gray vans today because Becker already got his frame, and set Hannah's worn canvas carry-on upright beside her boots while my checking account still sits at four thousand two hundred eighty dollars. "
        "Hannah's phone shows Claire Bennett's nine a.m. Eastern Washington docket briefing already queuing alongside her economy LaGuardia boarding pass, reflecting West Twenty-Third Street's thirty-percent Q-two travel cut. "
        "Keeping my hands loose beside my coat pockets without performing for any imagined lens across the roadway, I meet her eyes straight: "
        "\"No matte-gray van on the curb this morning, Hannah; Becker already got his two-hundred-millimeter B-roll Friday night, so we get our own goodbye back. "
        "You land at LaGuardia at five-twenty Eastern straight into Claire's thirty-percent travel cut, Washington, Brussels solo, and whatever Sharon Novak's House Commerce staff dropped at nine o'clock. "
        "Lock our exact firewall terms before you cross security so neither of us guesses from three time zones away: when you hit Washington and Brussels, what stays completely dark between us until April sixteenth?\""
    )
    s210 = "\n".join([
        "EXT. SKY HARBOR TERMINAL 4 CURBSIDE - DAWN",
        "",
        "Pink sunrise hits departures concrete. Roman sets HANNAH's carry-on beside her boots; shuttles idle with zero camera vans.",
        "",
        "ROMAN",
        "No matte-gray van on the curb this morning, Hannah; Becker already got his two-hundred-millimeter B-roll Friday night, so we get our own goodbye back. You land at LaGuardia at five-twenty Eastern straight into Claire's thirty-percent travel cut, Washington, Brussels solo, and whatever Sharon Novak's House Commerce staff dropped at nine o'clock. Lock our exact firewall terms before you cross security so neither of us guesses from three time zones away: when you hit Washington and Brussels, what stays completely dark between us until April sixteenth? "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "sky_harbor_terminal_4_curb", "emotional": "flat_analytical_command -> steady_daylight_resolve"}, "Roman sees Hannah off at Sky Harbor Terminal 4 curb cleanly"),
        "",
        "HANNAH",
        "Third time standing on this exact concrete island since November, Halek, and somehow the bags keep getting heavier while the airfare keeps getting cheaper. Here is the clean line Arthur Glick signed off on at eight-fifty Eastern while we were driving down Forty-Fourth Street: zero discussion of my Washington reporting notes, zero Brussels Digital Services Act source names, and zero private previews of whatever you, Miriam, or Sunnyvale file on Diane Okafor's docket. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "pre_flight_dc_brussels_firewall_protocol_locked_ahead_of_house_commerce"}, "Roman and Hannah lock explicit Washington/Brussels firewall protocol before departure"),
        "",
        "Hannah shows an economy Amtrak ticket and Brussels hotel slip.",
        "",
        "HANNAH",
        "If House Commerce pushes a formal scheduling inquiry onto West Twenty-Third Street, Claire will loop you strictly onto Arthur's recorded ethics bridge like always. On our personal line? Normal human check-ins only, pre-logged whenever we cross into the same zip code, and brutal honesty if three weeks apart on economy trains starts frying my temper. Speaking of which, fair warning right now: carrying Washington AND Brussels without Samira Patel means I am probably going to sound sharp around midnight next week. Don't mistake tired for cold.",
        "",
        "Hannah touches two warm fingers to Roman's ringless wrist.",
        "",
        "HANNAH",
        "Go call Rafael Moura with Miriam Cho at ten-thirty, protect Priya's seat in Sunnyvale from Grant Halstead's APA strike, and keep Ray's twelve chairs off Hollywood's hard drives. Remember Beat One in Vegas, Halek? Neither of us is buying bottle service to survive April. See you when the dust clears or on opposite sides of Constitution Avenue.",
        "",
        "Hannah rolls her carry-on cleanly into Terminal Four.",
        "",
        "CLAIRE BENNETT (TEXT)",
        "For Arthur's log: House Energy & Commerce Subcommittee Chief Counsel Sharon Novak served a formal oversight letter at 9:12 AM EDT citing Becker's Sky Harbor frame. Recorded bridge Friday 2:20 PM EDT sharp.",
    ])
    b210 = {
        "turn_metadata": {
            "beat_id": 210,
            "scene_title": "Terminal Four Without a Lens",
            "location_id": "sky_harbor_terminal_4_curb",
            "in_world_timestamp": "2027-03-24T13:15:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 - 6:15 AM MST / 9:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h10m from Beat 209 (2027-03-24T03:05Z -> 13:15Z = Wed Mar 24, 6:15 AM MST / 9:15 AM EDT).",
            "why_cut_here": "Cuts right as Hannah clears Terminal 4 security and Claire's formal text lands confirming House Commerce Chief Counsel Sharon Novak served her oversight letter citing Becker's Sky Harbor frame.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants airtight firewall clarity before three brutal weeks apart; Hannah wants honest room to carry Washington and Brussels solo without feeling managed.",
                    "what_if_they_fail": "One sloppy personal call hands House Commerce Chief Counsel Sharon Novak a pretext to subpoena Pacific Monthly's reporting desk.",
                    "why_now": "Hannah boards her 7:05 AM economy flight to LaGuardia right as Washington opens at 9:15 AM EDT.",
                },
                "value_charge_flip": "shared_phoenix_shelter: intact -> separated_under_hill_oversight",
                "active_opposition_and_clock": "House Commerce Chief Counsel Sharon Novak's 9:12 AM EDT oversight letter + Friday 2:20 PM EDT West 23rd recorded bridge + 10:30 AM MST Moura call.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three weeks of solo economy travel across Washington and Brussels under a 30% Q2 cut will stretch Hannah's bandwidth right as Congress probes their relationship. SHOULD: Both adults must hold their craft and honesty steady without collapsing into polite distance.",
            "pressure_and_dilemma": "They cannot cancel Washington or hide their relationship; they must endure three weeks of institutional scrutiny across six time zones while keeping zero leaks.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Firewall rules formally updated for Washington/Brussels right as Sharon Novak serves her 9:12 AM EDT oversight letter."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "House Commerce formally enters the rulemaking orbit via Sharon Novak's oversight notice."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's Sky Harbor telephoto still is already weaponized inside Sharon Novak's 9:12 AM letter."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's APA bias strike on Priya awaits Thursday's Sunnyvale strategy bridge."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Roman prepares to confront Rafael Moura at 10:30 AM MST with Miriam Cho."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah flies economy to LGA carrying DC and Brussels solo on 30% cut", "Sharon Novak served House Commerce oversight letter at 9:12 AM EDT citing Becker's Sky Harbor frame", "West 23rd recorded bridge set for Friday 2:20 PM EDT"],
                    "falsely_believes": ["Novak's letter is merely a routine K Street fishing expedition rather than a serious subpoena clock"],
                    "hides": ["Nothing from Hannah; keeps Moura call strategy off her desk"],
                    "must_not_know": ["The exact April 7 deadline inside Sharon Novak's letter until Beat 213"],
                    "nested_tom": ["Roman knows Hannah warned him about midnight Brussels exhaustion because she respects their pact too much to pretend."],
                },
                "npc_hannah": {
                    "knows": ["Arthur Glick pre-approved strict DC/Brussels firewall rules", "Claire's 30% budget cut puts her on economy Northeast Regional trains and cheap Brussels rooms"],
                    "falsely_believes": ["She has until Thursday morning before House Commerce's formal letter hits Claire's desk (Claire's text hits Roman's phone right after Hannah enters security)"],
                    "hides": ["Physical weariness from back-to-back flights"],
                    "must_not_know": ["Miriam Cho's call with Rafael Moura later this morning"],
                    "nested_tom": ["Hannah trusts Roman will handle Moura and Halstead without cutting a single Vegas corner."],
                },
                "npc_claire": {
                    "knows": ["Sharon Novak served a formal House Energy & Commerce oversight letter at 9:12 AM EDT citing Becker's Sky Harbor frame"],
                    "falsely_believes": ["Her corporate holding board will back Arthur Glick's First Amendment stand without flinching"],
                    "hides": ["Deep concern that a Congressional subpoena fight will blow past her reduced Q2 legal/travel budget"],
                    "must_not_know": ["What Roman discovers from Rafael Moura at 10:30 AM MST"],
                    "nested_tom": ["Claire knows Roman will obey the recorded Friday bridge cleanly."],
                },
            },
            "cause_and_effect": "Becker's Sky Harbor telephoto still dropped in Beat 208/209 -> Because Hannah boards her dawn flight carrying DC and Brussels solo while House Commerce Chief Counsel Sharon Novak serves her 9:12 AM EDT oversight letter citing that exact still -> Both coasts now fight simultaneous institutional clocks across three weeks apart.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Lingering tearful airport embrace promising everything will be easy.",
                    "original_chosen_reaction": "Hands Roman an honest heads-up that carrying DC and Brussels solo on economy trains will probably fray her temper next week, touches two fingers to his ringless wrist, and strides cleanly into Terminal 4.",
                    "new_light_reframe": "Grounds their partnership in adult realism rather than melodrama, directly setting up Beat 216's raw Brussels phone friction.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('bags keep getting heavier while the airfare keeps getting cheaper', 'Don't mistake tired for cold').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Echo of Beat 57 and Beat 124 on this exact curb; zero temptation to pull Hannah back or make grand promises.",
                    "whole_life_pressure": "10:30 AM MST recorded call to Rafael Moura with Miriam Cho; Saturday's twelve-chair Scottsdale workshop.",
                    "sensory_perceptions": {
                        "sight": "Pink sunrise reflecting off Terminal 4 glass sliding doors as Hannah's silhouette passes security.",
                        "hearing": "Shuttle diesel idle, distant jet thrust, chime of Claire's text.",
                        "touch_and_kinesthetics": "Warmth lingering on his ringless left wrist after her two fingers lift away.",
                        "smell": "Cool desert morning air and faint jet fuel.",
                        "taste": "Black drip coffee from the kitchen.",
                    },
                    "triggered_memories": ["Beat 57 Sky Harbor curb when Hannah took West 23rd; Beat 124 arrivals curb when PM-27-014 closed."],
                    "emotions": {"surface_emotion": "steady_daylight_resolve", "hidden_underlying_emotion": "quiet_ache_watching_her_carry_two_continents_solo"},
                    "needs": ["Confront Rafael Moura cleanly at 10:30 AM MST and lock down Priya's APA defense tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Bracing mentally for a five-hour middle-seat economy flight straight into Manhattan legal briefs.",
                    "whole_life_pressure": "Boarding Group C economy flight to LGA; solo Washington & Brussels rulemaking sprint on 30% cut.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady posture beside the dusty sedan.",
                        "hearing": "Terminal PA boarding chime inside the glass doors.",
                        "touch_and_kinesthetics": "Heavy canvas satchel strap biting her left shoulder.",
                        "smell": "Terminal coffee and cool air-conditioning.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Beat 207 Claire telling her Samira was pulled off Brussels."],
                    "emotions": {"surface_emotion": "crisp_unsentimental_focus", "hidden_underlying_emotion": "fierce_gratitude_for_zero_performance_between_them"},
                    "needs": ["Clear TSA quickly and outline her Washington Amtrak schedule in the air"],
                    "intentions": "Reach West 23rd Street ready for whatever House Commerce just dropped.",
                    "internal_monologue": "Three departures from Terminal Four, and every time he stands straighter without a single Vegas trick. Time to earn every mile of this economy ticket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Editorial battle armor snapping shut as Sharon Novak's Rayburn letterhead hits her Manhattan desk.",
                    "whole_life_pressure": "Corporate holding board already edgy after she killed Becker's $180k deal yesterday.",
                    "sensory_perceptions": {"sight": "Embossed House Energy & Commerce letterhead under Arthur Glick's desk lamp.", "hearing": "Midtown traffic nine floors down.", "touch_and_kinesthetics": "Cold porcelain coffee cup.", "smell": "Fresh laser toner.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 150 Sutter & O'Brien waving a Broadway coffee photo."],
                    "emotions": {"surface_emotion": "steely_editorial_command", "hidden_underlying_emotion": "real_budget_anxiety_over_subpoena_defense_costs"},
                    "needs": ["Coordinate Arthur Glick's First Amendment privilege response before Friday's recorded bridge"],
                    "intentions": "Notify Roman cleanly on Arthur's log without leaking newsroom strategy.",
                    "internal_monologue": "Twelve hours after I kill Hollywood's hundred-eighty-grand check, Congress waves Becker's airport photo at our masthead. Arthur better have his First Amendment brief sharp.",
                    "offscreen_activity": "Reads Sharon Novak's 9:12 AM EDT oversight letter with Arthur Glick on West 23rd Street and sends the formal logged notice to Roman.",
                },
            ],
        },
        "screenplay_beat": {"script": s210},
        "player_handoff": {
            "active_dilemma": "Hannah is airborne into Claire's House Commerce oversight storm; now you have a 10:30 AM MST recorded line open with Miriam Cho to confront Rafael Moura in Miami.",
            "prompt": "Dial Rafael Moura cleanly on Miriam Cho's recorded line and test whether he knowingly called your October 28 zero-NDA wire 'hush money' or whether Nolan Becker cut out the truth.",
        },
    }
    beats.append((p210, b210))

    # =========================================================================
    # BEAT 211: The Zero-NDA Receipt
    # (Wed Mar 24, 2027, 10:30 AM MST / 1:30 PM EDT / 17:30 UTC - Roman's Phoenix Kitchen -> Miami / Manhattan)
    # =========================================================================
    p211 = (
        "Four hours and fifteen minutes later at Wednesday, March 24, 2027 at 10:30 AM MST (1:30 PM EDT in Miami and New York, 17:30 UTC), I spread my crisp October twenty-eighth, twenty twenty-six bank wire receipt for six thousand five hundred dollars and Rafael Moura's signed zero-NDA acknowledgment flat across my Phoenix kitchen oak, tap Miriam Cho cleanly onto a recorded New York bridge, and dial Rafael Moura's Brickell hospitality office directly. "
        "Remembering that Florida requires two-party recording consent, I announce Miriam's recorded line in my opening sentence so zero legal defect touches our evidence, and hit Moura straight with zero moralizing: "
        "\"Notice upfront for Florida law, Rafael: you are on a recorded line with my New York attorney Miriam Cho, so hang up right now if you do not consent. "
        "I am not calling to cry about you taking twenty-five grand from Nolan Becker, because on October twenty-eighth I wired you my last six thousand five hundred dollars with zero non-disclosure agreement specifically so nobody could ever accuse me of buying your silence. "
        "What I want straight from your own mouth on tape is why the two-fourteen mark of Becker's trailer shows you holding up my bank slip under a voiceover calling it pre-publication hush money. "
        "Did you actually lie to Becker's camera for twenty-five thousand dollars, or did Hollywood cut out the exact sentence where you told them there was no gag clause?\""
    )
    s211 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Desert sun hits Roman's Oct 28 $6,500 wire slip and signed zero-NDA acknowledgment beside speakerphone: MIRIAM CHO (V.O.) and RAFAEL MOURA (V.O.), 36.",
        "",
        "ROMAN",
        "Notice upfront for Florida law, Rafael: you are on a recorded line with my New York attorney Miriam Cho, so hang up right now if you do not consent. I am not calling to cry about you taking twenty-five grand from Nolan Becker, because on October twenty-eighth I wired you my last six thousand five hundred dollars with zero non-disclosure agreement specifically so nobody could ever accuse me of buying your silence. What I want straight from your own mouth on tape is why the two-fourteen mark of Becker's trailer shows you holding up my bank slip under a voiceover calling it pre-publication hush money. Did you actually lie to Becker's camera for twenty-five thousand dollars, or did Hollywood cut out the exact sentence where you told them there was no gag clause? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "steady_daylight_resolve -> razor_forensic_candor"}, "Roman confronts Rafael Moura transparently on a disclosed two-party-consent recorded line"),
        "",
        "Clinking café glassware echoes from Brickell before Rafael Moura lets out an unbothered, dry laugh.",
        "",
        "RAFAEL MOURA (V.O.)",
        "Record away, Roman. Yes, I cashed Nolan Becker's twenty-five-thousand-dollar wire in Miami, and I am keeping every nickel; it saved my brother's bar lease in Ipanema. You left me zero NDA in October, so I took clean Hollywood money.",
        "",
        "A chair scrapes in Brickell as Moura's tone sharpens.",
        "",
        "RAFAEL MOURA (V.O.)",
        "Wait a second! Becker's narrator called your sixty-five-hundred wire hush money at two-fourteen?! I haven't even seen his trailer! At minute forty-two of my Miami sit-down, his producer asked three times whether your October wire carried a silence clause, and I told his camera plain: 'No, Roman refused an NDA because the magazine editor demanded clean books!' "
        + sc("M", "person_or_agent", "npc_rafael_moura", 50, {"location": "miami_brickell_hospitality_office", "age": 36, "role": "former_rio_hospitality_runner_miami_staffing_broker", "emotional": "breezy_pragmatism -> sharp_irritated_candor", "knowledge_gained": "becker_edited_out_his_minute_42_zero_nda_statement_to_imply_hush_money"}, "Moura confirms on recorded tape he told Becker's camera at minute 42 that Roman refused any NDA"),
        "",
        "MIRIAM CHO (V.O.)",
        "Confirm clearly for my transcript, Mr. Moura: did you show Glass House Pictures' producer your signed October twenty-eighth zero-NDA acknowledgment before filming? "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"emotional": "clinical_alertness -> surgical_breakthrough", "knowledge_gained": "glass_house_received_zero_nda_acknowledgment_and_edited_out_minute_42_admission"}, "Miriam Cho locks actual-malice proof against Glass House Pictures' E&O insurer"),
        "",
        "RAFAEL MOURA (V.O.)",
        "Yeah, Ms. Cho, his field producer scanned both my bank slip AND the zero-NDA page onto his iPad before rolling! I am keeping my twenty-five grand, yet if Becker cut out my 'no NDA' answer to paint me as a hush-money crook, tell his insurers they edited out the truth on purpose. We're even from Leblon, Roman; lose my number.",
        "",
        "Miami clicks dead.",
        "",
        "MIRIAM CHO (V.O.)",
        "Gold, Roman! We do not need a million-dollar libel suit on four thousand two hundred eighty dollars in checking! Glass House needs Errors and Omissions completion-bond clearance to deliver, and Becker scanned your zero-NDA page BEFORE editing Moura into a lie! Find which Burbank underwriter holds Becker's E and O bond, and we drop actual-malice notice straight onto their counsel's desk!",
    ])
    b211 = {
        "turn_metadata": {
            "beat_id": 211,
            "scene_title": "The Zero-NDA Receipt",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-24T17:30:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 - 10:30 AM MST / 1:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from Beat 210 (2027-03-24T13:15Z -> 17:30Z = Wed Mar 24, 10:30 AM MST / 1:30 PM EDT).",
            "why_cut_here": "Cuts the instant Rafael Moura puts Becker's deliberate omission of the scanned zero-NDA sheet onto Miriam's lawful Florida two-party-consent recording, unlocking the Burbank E&O completion-bond leverage.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want sworn confirmation of whether Moura lied or Becker deliberately excised the zero-NDA truth; Moura wants to keep his $25,000 cleanly without being painted as a hush-money crook.",
                    "what_if_they_fail": "Roman lacks cash for a defamation lawsuit and Becker's hush-money cut locks into Episode 1 ahead of May.",
                    "why_now": "Glass House Pictures is locking Episode 1 E&O clearance within days of dropping its trade trailer.",
                },
                "value_charge_flip": "hush_money_smear: lethal -> vulnerable_to_eo_insurer_freeze",
                "active_opposition_and_clock": "Glass House Pictures' Episode 1 completion-bond lock + Thursday Sunnyvale APA defense + Friday West 23rd House Commerce bridge.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman cannot afford a Hollywood defamation lawsuit on $4,280 in checking. SHOULD: Entertainment Errors & Omissions insurers care deeply about documented actual-malice editing when producers hold primary contradictory receipts.",
            "pressure_and_dilemma": "Moura keeps his $25k and refuses to testify against Becker; Roman and Miriam must identify Glass House's Burbank E&O underwriter via strictly public filings before Episode 1 locks.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman uses strictly his own Oct 28 bank receipt and zero-NDA paper with zero contact with Pacific Monthly's vault."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Clearing the hush-money allegation protects Roman's federal credibility ahead of April 16."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Moura's recorded statement proves Becker scanned the zero-NDA acknowledgment before slicing out minute 42."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's emergency APA challenge on Priya remains live ahead of tomorrow's Sunnyvale bridge."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Actual-malice E&O notice emerges as a zero-litigation lever capable of freezing Becker's Moura cut."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Moura told Becker's camera at minute 42 that Roman refused an NDA", "Becker's field producer scanned the zero-NDA receipt onto his iPad before filming", "Miriam needs the public identity of Glass House's Burbank E&O underwriter"],
                    "falsely_believes": ["Freezing the Moura edit will force Becker to abandon his April 16 DC coverage altogether"],
                    "hides": ["Nothing from Miriam; keeps entire Moura call strictly off Hannah's desk"],
                    "must_not_know": ["Which Burbank E&O underwriter holds Glass House's bond until Valeria checks public UCC filings in Beat 217"],
                    "nested_tom": ["Roman realizes Moura's pride over not looking like a hush-money crook handed Miriam exactly what she needed."],
                },
                "npc_rafael_moura": {
                    "knows": ["Becker's 2:14 trailer cut out his minute-42 zero-NDA admission", "He consented to Miriam Cho's recorded line and stated the truth clearly while keeping his $25,000"],
                    "falsely_believes": ["His involvement is completely finished after hanging up"],
                    "hides": ["Nothing left; cleared his brother's Ipanema lease honestly"],
                    "must_not_know": ["Miriam's exact E&O notice strategy against Burbank counsel"],
                    "nested_tom": ["Moura knows Becker's producer will sweat when insurance lawyers hear the iPad scan mentioned."],
                },
                "npc_miriam_cho": {
                    "knows": ["Moura gave lawful Florida two-party-consent confirmation of actual-malice omission", "Paired with Case 26-BK-11408, an E&O pre-broadcast notice costs zero litigation retainer"],
                    "falsely_believes": ["Becker will have to delay Episode 1 until after May if E&O freezes the Moura cut"],
                    "hides": ["Ongoing stress carrying pro-bono/low-fee federal prep alongside her regular docket"],
                    "must_not_know": ["That Becker is already applying for accredited FTC public-gallery pool credentials in Washington"],
                    "nested_tom": ["Miriam knows completion-bond lawyers move ten times faster than civil courts."],
                },
            },
            "cause_and_effect": "Beat 209 identified Moura at 2:14 -> Because Roman respected Florida two-party consent and skipped moralizing, Moura confirmed on tape that Becker's crew scanned his Oct 28 zero-NDA sheet before editing out minute 42 -> Miriam gains an actionable E&O actual-malice lever without spending Roman's modest $4,280 balance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael_moura",
                    "obvious_cliche_reaction": "Breaks down apologizing and offers to return Becker's $25,000.",
                    "original_chosen_reaction": "Keeps every penny of his $25,000 unapologetically to cover his brother's Ipanema bar lease, yet gets genuinely irritated at Hollywood distorting his words and puts the exact iPad-scan timestamp cleanly onto Miriam's tape.",
                    "new_light_reframe": "Preserves sharp adult realism: Moura isn't a villain or a convert, just a practical operator who refuses to be misquoted.",
                    "voice_fingerprint_check": "Pure Rafael Moura ('not returning one nickel', 'saved my brother's bar lease in Ipanema', 'We're even from Leblon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet satisfaction recognizing that Season 1's hardest boundary (paying Moura with zero NDA) just built its own defense four months later.",
                    "whole_life_pressure": "Tomorrow morning's Sunnyvale call on Halstead's APA strike against Priya; Friday 2:20 PM EDT West 23rd bridge.",
                    "sensory_perceptions": {
                        "sight": "Crisp Oct 28 bank transfer and Moura's signed zero-NDA page side by side on sunlit oak.",
                        "hearing": "Brickell glass clinking before the line clicks dead; Miriam's sharp Manhattan cadence.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug in his right palm.",
                        "smell": "Guatemalan dark roast.",
                        "taste": "Clean black coffee.",
                    },
                    "triggered_memories": ["Beat 37 downtown Las Vegas bank courtyard wiring $6,500 down to his last $3,200."],
                    "emotions": {"surface_emotion": "razor_forensic_candor", "hidden_underlying_emotion": "grounded_vindication_that_clean_paper_endures"},
                    "needs": ["Identify Glass House's Burbank E&O underwriter via public records while countering Halstead's APA strike tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Litigator exhilaration spotting an inexpensive, surgical pressure point against a $3M streaming production.",
                    "whole_life_pressure": "Drafting Priya's FTC pre-panel APA response ahead of Monday's administrative hearing.",
                    "sensory_perceptions": {
                        "sight": "Green recording waveform steady on her Chambers Street desk.",
                        "hearing": "Moura's crisp admission of the iPad zero-NDA scan.",
                        "touch_and_kinesthetics": "Stainless pen tapping a yellow legal pad.",
                        "smell": "Chambers Street office coffee.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 204 dismantling Becker's Paragraph 7-B indemnity in Austin."],
                    "emotions": {"surface_emotion": "surgical_breakthrough", "hidden_underlying_emotion": "respect_for_roman_never_taking_the_easy_gag_clause"},
                    "needs": ["Track down Glass House Pictures' completion-bond counsel and finish Priya's APA reply"],
                    "intentions": "Pair Moura's recording with Case 26-BK-11408 for an E&O freeze notice.",
                    "internal_monologue": "Scanned the zero-NDA sheet onto an iPad and then edited out minute forty-two to call it hush money. Wait until Burbank's completion-bond counsel reads this transcript.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Confident momentum as LA streaming trades pick up 'The Velvet Trap' trailer views overnight.",
                    "whole_life_pressure": "Pressuring his Burbank post-production house to lock Episode 1 delivery ahead of April 16.",
                    "sensory_perceptions": {"sight": "Trade view-count dashboard on a Burbank edit bay monitor.", "hearing": "Color-correction suite fans humming.", "touch_and_kinesthetics": "Iced matcha cup.", "smell": "Fresh paint and warm monitor vents.", "taste": "Bitter matcha."},
                    "triggered_memories": ["Roman refusing his final 20-minute courtyard ultimatum in Beat 206."],
                    "emotions": {"surface_emotion": "smooth_producer_control", "hidden_underlying_emotion": "mild_anxiety_over_clearing_vanguard_archival_rio_audio"},
                    "needs": ["Lock Episode 1 E&O clearance and secure accredited FTC media-pool passes for Washington"],
                    "intentions": "Apply for Washington DC public-gallery pool credentials ahead of April 16.",
                    "internal_monologue": "Two hundred thousand trade views before lunch. Let Halek preach to twelve folding chairs; Washington is going to watch our cut.",
                    "offscreen_activity": "Submits Glass House Pictures' media-pool accreditation packet to the FTC press office in Washington while pushing Episode 1 toward Burbank E&O sign-off.",
                },
            ],
        },
        "screenplay_beat": {"script": s211},
        "player_handoff": {
            "active_dilemma": "Moura's lawful recorded confirmation arms Miriam for an E&O actual-malice notice once you identify Becker's Burbank bond counsel; meanwhile Grant Halstead's emergency APA bias challenge hits Priya Subramanian and Maya's Sunnyvale lab.",
            "prompt": "Connect with Priya, Maya, Dennis, and Miriam tomorrow morning to dissect Halstead's APA brief and protect both Priya's testimony and Maya's Sunnyvale shop.",
        },
    }
    beats.append((p211, b211))

    # =========================================================================
    # BEAT 212: The Sunnyvale Invoice
    # (Thu Mar 25, 2027, 9:30 AM MST / 9:30 AM PDT / 12:30 PM EDT / 16:30 UTC - Scottsdale Roastery -> Sunnyvale / Manhattan)
    # =========================================================================
    p212 = (
        "Twenty-three hours later at Thursday, March 25, 2027 at 9:30 AM MST (9:30 AM PDT in Sunnyvale, 12:30 PM EDT in New York, 16:30 UTC), I sit at Ray Mendoza's quiet back cedar table before noon coffee rush and open a split-screen video call linking Priya Subramanian, Maya, and Dennis inside Maya's Sunnyvale acoustics lab with Miriam Cho at Chambers Street. "
        "Grant Halstead's twenty-two-page emergency APA bias challenge sits printed flat beside my mug, and it is far smarter than a tabloid stunt: Halstead pulled Maya's corporate LLC filing alongside Priya's part-time Sunnyvale consulting bio and argued that because Maya signed my eighteen-millisecond Rio splice audit AND now signs Priya's paychecks, Priya is a paid partisan contractor rather than an impartial federal technical witness. "
        "Seeing Maya's face tight with real exhaustion after already eating a permanent fifteen-thousand-dollar Q-one scar from Biscayne, and seeing Priya half-drafting a voluntary FTC withdrawal letter beside an oscilloscope to shield Maya's shop, I refuse to let guilt steer the call: "
        "\"Stop typing that withdrawal email right now, Priya, and Maya, do not hold back a syllable if you are furious at seeing K Street put your lab's name onto another federal docket. "
        "Grant Halstead didn't file a dumb press release; linking Priya's part-time Sunnyvale paychecks to the exact lab that signed my eighteen-millisecond splice audit is a sharp APA move designed to make Priya quit out of guilt so Maya doesn't lose a client twice. "
        "Miriam, tell us cleanly what exact payroll firewall beats Halstead at Monday's pre-panel hearing, and Dennis, tell me whether you pulled public Lobbying Disclosure Act filings on ICPA's own April sixteenth academic witness.\""
    )
    s212 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Sun slants over cedar. On Roman's split laptop screen: MAYA, PRIYA SUBRAMANIAN, and DENNIS in Sunnyvale beside MIRIAM CHO in Manhattan.",
        "",
        "ROMAN",
        "Stop typing that withdrawal email right now, Priya, and Maya, do not hold back a syllable if you are furious at seeing K Street put your lab's name onto another federal docket. Grant Halstead didn't file a dumb press release; linking Priya's part-time Sunnyvale paychecks to the exact lab that signed my eighteen-millisecond splice audit is a sharp APA move designed to make Priya quit out of guilt so Maya doesn't lose a client twice. Miriam, tell us cleanly what exact payroll firewall beats Halstead at Monday's pre-panel hearing, and Dennis, tell me whether you pulled public Lobbying Disclosure Act filings on ICPA's own April sixteenth academic witness. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "scottsdale_roastery_studio", "emotional": "razor_forensic_candor -> steady_protective_discipline"}, "Roman confronts Halstead's sharp APA payroll-overlap challenge head-on with Sunnyvale"),
        "",
        "Maya slams her yellow highlighter down beside the oscilloscope, snapping hot before Dennis can speak.",
        "",
        "MAYA (ON SCREEN)",
        "Yes, Roman, I am furious! Not at Priya, at watching Washington lobbyists act like a three-person acoustic lab in Sunnyvale is some shady dark-money syndicate while I am STILL digging out of my fifteen-thousand-dollar January hole from Biscayne! My commercial hardware clients do not want to read my LLC name inside an ICPA federal brief! "
        + sc("M", "person_or_agent", "npc_maya", 25, {"emotional": "electric_engineering_proof -> raw_protective_anger", "knowledge_gained": "halstead_apa_brief_links_priya_part_time_paychecks_to_maya_splice_audit"}, "Maya voices raw anger at K Street targeting her small lab after her permanent $15k Q1 scar"),
        "",
        "Priya closes her draft tab slowly, voice clipped and unsparing.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "That is exactly why I was drafting a withdrawal two minutes ago, Maya. Alder fired me with zero severance, Halstead already froze my Seattle startup interview last Saturday, and I refuse to let my rent check burn your April hardware retainers! "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "steady_whistleblower_resolve -> conflicted_protective_strain"}, "Priya considers withdrawing from April 16 to shield Maya's Sunnyvale lab"),
        "",
        "MAYA (ON SCREEN)",
        "Shut up and keep your seat, Priya; I can yell about K Street AND still refuse to let a twelve-hundred-dollar-an-hour lobbyist fire my best signal engineer! Miriam, look at our actual QuickBooks timecards: Priya billed strictly commercial acoustic-chamber DSP firmware for our Sunnyvale client, ZERO hours on Roman's Rio splice audit and ZERO dollars from Roman or Meridian!",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "That clean timecard separation plus Judge Carol Takahashi's federal referral kills Halstead's bias claim on the merits Monday at two p.m. Eastern! Priya isn't testifying as Maya's employee; she is testifying strictly under Eighteen U-S-C Section Eighteen-Thirty-Three-B on judicial records ALREADY authenticated in San Jose! Now Dennis, show Roman what you found on ICPA's panelist.",
        "",
        "Dennis holds up a printed federal Senate Lobbying Disclosure Act report beside a university grant ledger.",
        "",
        "DENNIS (ON SCREEN)",
        "Grant Halstead's 'independent academic behavioral economist' scheduled for April sixteenth, Professor Alan Brenner, collected two hundred forty thousand dollars in undisclosed research grants over eighteen months from ICPA's affiliate foundation and Alder Social Systems! Putting Maya's clean commercial timecards right beside Brenner's two-hundred-forty-grand K Street ledger turns Monday's hearing straight back into Halstead's lap! "
        + sc("W", "object", "obj_brenner_lda_grant_ledger", 75, {"spatial_location": "sunnyvale_lab_and_miriam_ftc_reply_folder", "functional_or_digital_state": "public_lda_and_university_grant_filings_show_240k_icpa_alder_funding_to_panelist_dr_alan_brenner"}, "Dennis uncovers $240k in undisclosed ICPA/Alder grants to Halstead's own academic panelist Dr. Alan Brenner"),
    ])
    b212 = {
        "turn_metadata": {
            "beat_id": 212,
            "scene_title": "The Sunnyvale Invoice",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-25T16:30:00Z",
            "in_world_day_label": "Thursday, Mar 25, 2027 - 9:30 AM MST / 12:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "23 hours",
            "calendar_check": "Advances monotonically +23h00m from Beat 211 (2027-03-24T17:30Z -> 2027-03-25T16:30Z = Thu Mar 25, 9:30 AM MST / 9:30 AM PDT / 12:30 PM EDT).",
            "why_cut_here": "Cuts right as Maya refuses to fire Priya, Miriam locks the commercial-timecard defense, and Dennis drops the $240,000 public LDA/grant mirror on ICPA's Dr. Alan Brenner ahead of Monday's FTC pre-panel hearing.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Priya to stay on April 16 without endangering Maya's lab; Maya wants her small business respected after eating $15k in Q1; Priya wants to avoid causing collateral damage.",
                    "what_if_they_fail": "Priya withdraws out of guilt, gutting the FTC's core engineering testimony on Schedule D and v2.4.1.",
                    "why_now": "Diane Okafor set Monday March 29 at 2:00 PM EDT for the formal pre-panel APA administrative ruling.",
                },
                "value_charge_flip": "sunnyvale_solidarity: strained_by_guilt -> fortified_with_institutional_symmetry",
                "active_opposition_and_clock": "Grant Halstead's Monday March 29 2:00 PM EDT APA bias hearing + Maya's small-business vulnerability + Priya's chilled Seattle interview.",
                "someone_behaves_badly": "Maya slams her highlighter and vents unfiltered anger over K Street targeting her three-person shop while she is still absorbing her permanent $15k Q1 Biscayne loss.",
            },
            "core_problem": "IS: Halstead crafted a smart APA conflict objection exploiting Priya's genuine need for part-time Sunnyvale income after Alder fired her without severance. SHOULD: Clean accounting separation and symmetric public-disclosure rules expose K Street's double standard without sacrificing small-shop engineers.",
            "pressure_and_dilemma": "Priya nearly quits to protect Maya; staying requires exposing Maya's commercial QuickBooks timecards on the FTC pre-panel docket and challenging ICPA's own $240k academic funding.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero Sunnyvale filings or Brenner LDA discoveries cross over to Hannah's West 23rd desk."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Monday's 2:00 PM EDT FTC pre-panel hearing will decide whether Priya's technical testimony survives APA scrutiny."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's trailer remains live in the background while Miriam hunts his Burbank E&O insurer."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's emergency APA bias challenge collides with Maya's clean commercial timecards and Dennis's $240k Dr. Alan Brenner LDA discovery."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Moura's recorded minute-42 admission waits on Burbank E&O underwriter identification."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Halstead attacked Priya's part-time Sunnyvale paychecks", "Maya's QuickBooks prove zero overlap between Priya's commercial DSP hours and Roman's splice audit", "Dennis uncovered $240k in ICPA/Alder grants to ICPA panelist Dr. Alan Brenner"],
                    "falsely_believes": ["Halstead will back off completely once Dr. Brenner's $240k grant ledger hits Diane Okafor's docket"],
                    "hides": ["Nothing from Sunnyvale; keeps all of it off Hannah's reporting desk"],
                    "must_not_know": ["The exact text of Sharon Novak's Rayburn letter until tomorrow's Friday 2:20 PM EDT bridge"],
                    "nested_tom": ["Roman knows Maya needed space to vent honestly without being placated before she could lock arms with Priya."],
                },
                "npc_maya": {
                    "knows": ["Halstead's brief names her Sunnyvale LLC", "Her QuickBooks cleanly separate Priya's commercial DSP work from the Rio splice audit", "Her permanent $15k Q1 Biscayne loss still stings"],
                    "falsely_believes": ["Exposing Dr. Brenner's $240k grants will end K Street's scrutiny of Sunnyvale permanently"],
                    "hides": ["Genuine worry that another nervous hardware VP will pause an April invoice"],
                    "must_not_know": ["About House Commerce Chief Counsel Sharon Novak's oversight letter hitting West 23rd Street"],
                    "nested_tom": ["Maya knows Priya would quit to protect her shop unless Maya draws a fierce line right now."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her Seattle startup interview remains paused", "Her commercial DSP timecards are spotless", "Judge Takahashi's San Jose federal exhibits anchor her FTC testimony independently"],
                    "falsely_believes": ["Her Seattle engineering job is dead permanently until next year"],
                    "hides": ["Sharp exhaustion surviving on part-time lab wages after seven years as a senior engineer"],
                    "must_not_know": ["That Seattle's VP will reconsider reopening her panel after April 16 clears cleanly"],
                    "nested_tom": ["Priya knows Maya's anger is directed at K Street, not at her."],
                },
                "npc_dennis": {
                    "knows": ["Public Senate LDA and university grant ledgers prove $240k in ICPA/Alder funding to Dr. Alan Brenner"],
                    "falsely_believes": ["Halstead didn't expect anyone from a small acoustics shop to pull Senate LDA filings"],
                    "hides": ["Quiet pride standing shoulder-to-shoulder with Maya and Priya as full peers"],
                    "must_not_know": ["About Becker's Burbank E&O vulnerability"],
                    "nested_tom": ["Dennis knows Diane Okafor values symmetric institutional proof over moral outrage."],
                },
            },
            "cause_and_effect": "Halstead filed his Beat 208 emergency APA bias challenge linking Priya's Sunnyvale checks to Maya's splice audit -> Because Maya voices real anger yet refuses to bow to K Street, Miriam anchors Priya's defense on separate commercial timecards and Judge Takahashi's federal record while Dennis exposes Dr. Alan Brenner's $240k ICPA/Alder funding -> The team enters Monday's FTC pre-panel hearing with symmetric public-record ammunition.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Smiles serenely and says money doesn't matter compared to justice.",
                    "original_chosen_reaction": "Slams her highlighter down, admits she is furious while still digging out of her $15k Q1 Biscayne loss, and STILL tells Priya to shut up and keep her seat because she refuses to let a $1,200/hr lobbyist fire her engineer.",
                    "new_light_reframe": "Creates real, thorny adult solidarity grounded in actual rent and payroll.",
                    "voice_fingerprint_check": "Pure Maya ('still digging out of my fifteen-thousand-dollar January hole', 'refuse to let a twelve-hundred-dollar-an-hour lobbyist fire my best signal engineer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep respect for Maya refusing to fake serenity; remembers Beat 146 when owning real financial friction without spin earned trust.",
                    "whole_life_pressure": "Friday 2:20 PM EDT West 23rd House Commerce bridge; Saturday 12-chair workshop; April 1 rent coming up.",
                    "sensory_perceptions": {
                        "sight": "Printed 22-page ICPA APA motion beside Maya's flashing oscilloscope on screen.",
                        "hearing": "Sharp plastic clack of Maya's highlighter hitting a Sunnyvale workbench; roastery grinder starting up out front.",
                        "touch_and_kinesthetics": "Rough cedar table edge under his forearms.",
                        "smell": "Freshly roasted Guatemalan beans.",
                        "taste": "Plain black drip coffee.",
                    },
                    "triggered_memories": ["Beat 146 Maya furious over Sutter & O'Brien spooking her April client; Beat 187 Priya losing severance cleanly."],
                    "emotions": {"surface_emotion": "steady_protective_discipline", "hidden_underlying_emotion": "fierce_admiration_for_sunnyvale_refusing_to_bend"},
                    "needs": ["Prepare Monday's FTC pre-panel hearing cleanly and face tomorrow's House Commerce bridge"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Protective small-business owner reflexes colliding with fierce loyalty to Priya.",
                    "whole_life_pressure": "Two April Sunnyvale hardware retainers covering her permanent $15k Q1 hole.",
                    "sensory_perceptions": {
                        "sight": "QuickBooks timecard sheet showing zero hours overlap on Roman's splice audit.",
                        "hearing": "Priya closing her laptop draft tab cleanly.",
                        "touch_and_kinesthetics": "Warm solder station idling beside her elbow.",
                        "smell": "Rosin flux and green tea.",
                        "taste": "Strong green tea.",
                    },
                    "triggered_memories": ["Beat 114 watching her Palo Alto client cancel $15k over Keene's suit."],
                    "emotions": {"surface_emotion": "raw_protective_anger", "hidden_underlying_emotion": "unshakeable_refusal_to_let_bullies_run_her_lab"},
                    "needs": ["Submit verified commercial timecards to Miriam and protect her April clients"],
                    "intentions": "Send QuickBooks verification PDF to Chambers Street before noon.",
                    "internal_monologue": "Yes, I am sick of lobbyists waving my LLC name around. And no, Grant Halstead does not get to pick who works at my bench.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Guilt over pulling Maya's lab into Washington crossfire easing once Maya draws her own adult boundary.",
                    "whole_life_pressure": "Paused Seattle acoustics startup panel; part-time Sunnyvale wages covering rent.",
                    "sensory_perceptions": {
                        "sight": "Dennis holding up Dr. Alan Brenner's $240k grant ledger.",
                        "hearing": "Miriam Cho's crisp legal certainty over laptop speakers.",
                        "touch_and_kinesthetics": "Cool aluminum palm rest under her fingers.",
                        "smell": "Mint tea and warm electronics.",
                        "taste": "Warm green tea.",
                    },
                    "triggered_memories": ["Beat 185 Judge Carol Takahashi upholding 18 U.S.C. 1833(b)."],
                    "emotions": {"surface_emotion": "relieved_steely_focus", "hidden_underlying_emotion": "quiet_resolve_to_stand_straight_monday"},
                    "needs": ["Certify her clean commercial timecards and prep Monday's 2:00 PM EDT FTC hearing"],
                    "intentions": "Sign Miriam's APA reply declaration before 3:00 PM PDT.",
                    "internal_monologue": "Maya isn't asking for charity and neither am I. Let Grant Halstead explain two hundred forty thousand dollars to Diane Okafor.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Calm analytical pride; zero trace of Beat 1's nervous student.",
                    "whole_life_pressure": "Balancing full-time engineering sprints with late-night public registry audits.",
                    "sensory_perceptions": {
                        "sight": "Highlighted Senate LDA filings in crisp black ink.",
                        "hearing": "Maya's steady voice backing Priya.",
                        "touch_and_kinesthetics": "Paper edges crisp in his left hand.",
                        "smell": "Lab solder and fresh coffee.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Beat 164 finding Sequoia Creek Credit SPV LLC in Delaware registries."],
                    "emotions": {"surface_emotion": "quiet_peer_satisfaction", "hidden_underlying_emotion": "steady_loyalty_to_maya_priya_and_roman"},
                    "needs": ["Upload certified Brenner LDA and grant PDFs straight into Miriam Cho's portal"],
                    "intentions": "Transmit complete public citation bundle before lunch.",
                    "internal_monologue": "Every time they call us amateurs, they forget public filings don't need a K Street retainer to read.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s212},
        "player_handoff": {
            "active_dilemma": "Priya's APA defense is armed with spotless Sunnyvale timecards and Dr. Alan Brenner's $240k ICPA/Alder grant ledger ahead of Monday's FTC hearing; tomorrow afternoon West 23rd Street opens its formal recorded bridge on House Commerce Chief Counsel Sharon Novak's oversight letter.",
            "prompt": "Dial into Friday's recorded Pacific Monthly ethics bridge and face Sharon Novak's Rayburn oversight demand alongside Claire Bennett, Arthur Glick, and Hannah.",
        },
    }
    beats.append((p212, b212))

    return beats


def _build_beats_213_216() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 213: The Rayburn Letter
    # (Fri Mar 26, 2027, 11:20 AM MST / 2:20 PM EDT / 18:20 UTC - Roman's Phoenix Kitchen -> West 23rd / Amtrak Economy Coach)
    # =========================================================================
    p213 = (
        "Twenty-five hours and fifty minutes later at Friday, March 26, 2027 at 11:20 AM MST (2:20 PM EDT, 18:20 UTC), I sit alone at my plain Phoenix kitchen oak with every Sunnyvale document and Miriam Cho's Moura tape locked completely out of sight, dialing strictly onto Pacific Monthly's formal recorded ethics bridge alongside Claire Bennett, General Counsel Arthur Glick, Samira Patel on West Twenty-Third Street, and Hannah Cole joining over faint Northeast Regional economy-train rumble halfway to Washington under Claire's thirty-percent Q-two travel cut. "
        "Before Arthur Glick reads House Energy and Commerce Subcommittee Chief Oversight Counsel Sharon Novak's formal Rayburn letter onto the tape, I establish my exact daylight boundary upfront: "
        "\"Roman Halek on your recorded ethics bridge at two-twenty Eastern, Claire, Arthur, Samira, Hannah, alone at my Phoenix table with zero private FTC filings or outside counsel strategy crossing your wall. "
        "Claire texted Wednesday morning that House Commerce Chief Counsel Sharon Novak served an oversight letter waving Nolan Becker's Sky Harbor telephoto still at your masthead. "
        "Put Novak's exact deadline, her exact document demand, and your corporate holding board's real pulse straight onto Arthur's tape so I know whether West Twenty-Third Street is holding the First Amendment line or blinking under a thirty-percent budget cut.\""
    )
    s213 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Midday glare crosses plain oak beside Roman's speakerphone: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) over faint Amtrak rail clatter.",
        "",
        "ROMAN",
        "Roman Halek on your recorded ethics bridge at two-twenty Eastern, Claire, Arthur, Samira, Hannah, alone at my Phoenix table with zero private FTC filings or outside counsel strategy crossing your wall. Claire texted Wednesday morning that House Commerce Chief Counsel Sharon Novak served an oversight letter waving Nolan Becker's Sky Harbor telephoto still at your masthead. Put Novak's exact deadline, her exact document demand, and your corporate holding board's real pulse straight onto Arthur's tape so I know whether West Twenty-Third Street is holding the First Amendment line or blinking under a thirty-percent budget cut. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "roman_phoenix_apartment_kitchen", "emotional": "steady_protective_discipline -> formal_firewall_vigilance"}, "Roman joins West 23rd's formal recorded ethics bridge strictly off private legal lanes"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Read the exact paper without panic, Mr. Halek. Sharon Novak, Chief Oversight Counsel for the House Energy and Commerce Subcommittee, served a formal voluntary production request with a compulsory subpoena threat expiring Wednesday, April seventh at four p.m. Eastern. Novak attached Nolan Becker's Sky Harbor frame and demanded all non-privileged press-scheduling emails between Pacific Monthly and FTC staff plus Ms. Cole's Phoenix travel calendar to probe whether an executive agency coordinated rulemaking with one magazine. "
        + sc("N", "rule_or_effect", "trg_s4_hill_oversight_subpoena_clock", 75, {"name": "The Rayburn Oversight Squeeze", "activation_status": "active", "condition": "House Energy & Commerce Subcommittee Chief Oversight Counsel Sharon Novak demands FTC witness-vetting logs and non-privileged Pacific Monthly scheduling records by Wednesday April 7 at 4 PM EDT citing Becker's Sky Harbor frame, threatening a compulsory Congressional press subpoena ahead of April 16 while testing West 23rd's corporate parent under a 30% Q2 budget cut.", "exceptions": ["First Amendment reporter's privilege bars congressional fishing into unpublished notebooks and confidential sources", "Arthur Glick's contemporaneous stamped March 19-25 travel compliance certificate can undercut the coordination smear without opening newsroom files"], "hard_invariants": ["Zero unpublished West 23rd notebooks or source emails ever surrender to Congress", "Roman never breaches trg_s2_bicoastal_firewall_pact to lobby Hill staff or Pacific Monthly's board"], "intensity_driver": "april_7_4pm_edt_rayburn_deadline_testing_first_amendment_shield_and_parent_board_nerve", "cooldown_or_timer_hours": 288.0}, "House Commerce Chief Counsel Sharon Novak serves April 7 Rayburn oversight demand citing Sky Harbor still", trigger_id="trg_s4_hill_oversight_subpoena_clock", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"]),
        "",
        "CLAIRE BENNETT (V.O.)",
        "And here is the unvarnished boardroom pulse, Roman: our corporate parent's outside counsel called me twice yesterday asking why we are absorbing Hill subpoena legal fees right after I rejected one hundred eighty thousand dollars from Glass House Pictures! I told them flatly that surrendering a reporter's notebooks to Congress kills this magazine faster than any budget deficit. "
        + sc("M", "person_or_agent", "npc_claire", 25, {"emotional": "bruised_unbowed_victory -> flinty_siege_resolve", "knowledge_gained": "corporate_parent_nervous_over_hill_subpoena_legal_costs_under_30_percent_cut"}, "Claire holds First Amendment shield despite corporate parent's budget panic"),
        "",
        "Steady train-track rhythm ticks behind Hannah's clipped voice from Northeast Regional economy coach.",
        "",
        "HANNAH (V.O.)",
        "Checking in from Car Four economy somewhere outside Wilmington, Arthur, because forty-two-dollar train fares beat two-hundred-dollar Acela tickets on Claire's Q-two spreadsheet! Listen cleanly on the record: Sharon Novak is not a cartoon hack; she is a forty-nine-year-old former DOJ litigator testing whether Diane Okafor leaked FTC panels to us. Give Novak strictly your stamped March nineteenth travel disclosure certificate on April seventh, Arthur, and tell her she does not touch a single line of my notebooks without a federal court order! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "amtrak_northeast_regional_economy_dc_bound", "emotional": "crisp_unsentimental_focus -> fierce_constitutional_steel"}, "Hannah stands firm from economy Amtrak coach insisting Arthur release strictly her stamped travel log"),
        "",
        "SAMIRA PATEL (V.O.)",
        "And while Hannah flies solo to Brussels Sunday night to cover the EU Digital Services Act briefing, I am staying glued to West Twenty-Third pulling public records on which ICPA donors sit on that House Commerce subcommittee! Keep your April sixteenth lane airtight, Halek; one unlogged phone call before April seventh hands Novak her subpoena vote.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Recorded bridge concluded cleanly. April seventh at four o'clock Eastern decides whether Rayburn backs down or forces a First Amendment fight.",
    ])
    b213 = {
        "turn_metadata": {
            "beat_id": 213,
            "scene_title": "The Rayburn Letter",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-26T18:20:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 - 11:20 AM MST / 2:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "25 hours 50 minutes",
            "calendar_check": "Advances monotonically +25h50m from Beat 212 (2027-03-25T16:30Z -> 2027-03-26T18:20Z = Fri Mar 26, 11:20 AM MST / 2:20 PM EDT).",
            "why_cut_here": "Cuts right after planting `trg_s4_hill_oversight_subpoena_clock` (April 7 4:00 PM EDT Rayburn deadline) as Hannah rides economy Amtrak into DC and prepares to fly solo to Brussels.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Arthur, and Hannah want to defeat Sharon Novak's Rayburn oversight demand without surrendering reporter notebooks or losing corporate-board backing; Novak wants proof of executive-agency/press collusion.",
                    "what_if_they_fail": "House Commerce votes a compulsory subpoena against Pacific Monthly, triggering huge legal bills that could push Claire's corporate parent to cave.",
                    "why_now": "Sharon Novak's formal April 7 at 4:00 PM EDT production clock just locked in.",
                },
                "value_charge_flip": "press_independence: defended_internally -> challenged_by_congressional_oversight",
                "active_opposition_and_clock": "House Energy & Commerce Subcommittee Chief Counsel Sharon Novak's April 7 4:00 PM EDT clock + West 23rd's corporate parent pressuring Claire under the 30% Q2 budget cut.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Sharon Novak is an intelligent former DOJ oversight lawyer using Becker's Sky Harbor telephoto still to squeeze Pacific Monthly right when corporate slashed Claire's budget by 30%. SHOULD: Stamped contemporaneous ethics logs and First Amendment privilege should hold the line without breaking.",
            "pressure_and_dilemma": "Surrendering newsroom records kills Pacific Monthly's independence; fighting Congress risks a costly legal war that Claire's holding board is already complaining about.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Arthur Glick's stamped March 19-25 disclosure sheet under the pact becomes Pacific Monthly's primary shield against Sharon Novak."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "House Commerce formally pressures both FTC vetting logs and Pacific Monthly ahead of April 16."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's Sky Harbor telephoto frame is now Exhibit 1 inside a Congressional oversight letter."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Monday's 2:00 PM EDT FTC pre-panel APA ruling remains sealed completely off West 23rd's recorded line."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Miriam's Burbank E&O notice strategy stays completely separated from Hannah's desk."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Newly planted April 7 4:00 PM EDT Rayburn oversight clock collides with Claire's 30% Q2 budget cut and Hannah's solo DC/Brussels beat."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Sharon Novak set an April 7 4:00 PM EDT deadline demanding FTC scheduling emails and Hannah's Phoenix travel calendar", "Claire's holding board is grumbling over Hill legal costs", "Hannah is riding economy Amtrak into DC and flying solo to Brussels Sunday night"],
                    "falsely_believes": ["Novak won't bother attending the April 16 FTC panel personally once Arthur sends her clean travel receipts"],
                    "hides": ["Everything about Rafael Moura's tape, Sunnyvale's QuickBooks timecards, and Dr. Brenner's $240k LDA ledger strictly under firewall"],
                    "must_not_know": ["What Brussels EU DSA officials will tell Hannah next week"],
                    "nested_tom": ["Roman hears the steel in Hannah's voice from Car Four economy and knows Samira is genuinely backing her flank from New York."],
                },
                "npc_hannah": {
                    "knows": ["Novak is a former DOJ litigator demanding records by April 7", "Arthur's stamped March 19 travel log is spotless", "She flies solo to Brussels Sunday night on economy fare"],
                    "falsely_believes": ["She can run 14-hour Brussels days next week without her exhaustion spilling over"],
                    "hides": ["How thin her sleep already is riding economy Northeast Regional"],
                    "must_not_know": ["About Roman's Moura recording, Burbank E&O plan, or Dennis's $240k Brenner find"],
                    "nested_tom": ["Hannah knows Samira pulling ICPA subcommittee donor records from Manhattan takes real heat off her solo travel."],
                },
                "npc_claire": {
                    "knows": ["Holding board counsel pushed back twice over legal costs after she killed Becker's $180k deal", "Arthur will hold First Amendment privilege on April 7"],
                    "falsely_believes": ["Holding board will settle down once April 7 passes without a subpoena"],
                    "hides": ["How tight her Q2 budget margin really is"],
                    "must_not_know": ["Any of Roman's private legal strategy with Miriam Cho"],
                    "nested_tom": ["Claire knows Hannah won't blink even on $42 economy Amtrak fares."],
                },
            },
            "cause_and_effect": "Claire killed Becker's $180k deal at a 30% Q2 cut in Beat 207 and Becker dropped his Sky Harbor clip in Beat 208 -> Because House Commerce Chief Counsel Sharon Novak immediately weaponizes that frame with an April 7 document demand -> `trg_s4_hill_oversight_subpoena_clock` locks onto West 23rd Street right as Hannah departs solo for DC and Brussels.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Calls Sharon Novak a corrupt puppet and delivers a speech about press freedom.",
                    "original_chosen_reaction": "Dryly notes her $42 economy Northeast Regional ticket, gives Sharon Novak full credit as a sharp former DOJ litigator, and tells Arthur to hand over strictly the stamped March 19 disclosure sheet while locking her notebooks.",
                    "new_light_reframe": "Elevates Sharon Novak into a credible institutional counterweight rather than a strawman villain.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Car Four economy somewhere outside Wilmington', 'forty-two-dollar train fares beat two-hundred-dollar Acela tickets').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride hearing Samira Patel voluntarily guard Hannah's flank from West 23rd after how frosty Samira was in Season 3.",
                    "whole_life_pressure": "Saturday morning twelve-chair Scottsdale workshop tomorrow; Monday 2:00 PM EDT FTC pre-panel hearing.",
                    "sensory_perceptions": {
                        "sight": "Clean oak table with zero folders out so the firewall stays physical as well as verbal.",
                        "hearing": "Rhythmic steel clatter of Amtrak tracks behind Hannah's crisp voice.",
                        "touch_and_kinesthetics": "Warm sunlight across his bare forearms.",
                        "smell": "Plain dish soap and coffee.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 179 Samira apologizing once after six spotless days of firewall compliance."],
                    "emotions": {"surface_emotion": "formal_firewall_vigilance", "hidden_underlying_emotion": "sharp_admiration_for_hannah_on_car_four_economy"},
                    "needs": ["Hold Scottsdale's twelve chairs steady tomorrow and beat Halstead's APA challenge Monday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline keeping her sharp on four hours of sleep inside a crowded train car.",
                    "whole_life_pressure": "Union Station arrival in 90 minutes; Sunday evening economy red-eye to Brussels.",
                    "sensory_perceptions": {"sight": "Delaware marsh grass blurring past a scratched coach window.", "hearing": "Conductor ticket scanner beeping two rows back.", "touch_and_kinesthetics": "Narrow fold-down tray pressing against her knees.", "smell": "Amtrak cafe car coffee.", "taste": "Warm seltzer."},
                    "triggered_memories": ["Beat 207 Claire telling her Samira was pulled off Brussels."],
                    "emotions": {"surface_emotion": "fierce_constitutional_steel", "hidden_underlying_emotion": "real_physical_strain_carrying_two_continents_solo"},
                    "needs": ["File her preliminary DC FTC backgrounder tonight before boarding for Brussels Sunday"],
                    "intentions": "Meet her Union Station source on time and prepare her Brussels DSA brief.",
                    "internal_monologue": "Forty-two-dollar coach seat, Sharon Novak sniffing around West Twenty-Third, and Brussels on Sunday. Good thing I stopped caring about velvet upholstery years ago.",
                    "offscreen_activity": "Rides Amtrak Northeast Regional Car Four into Washington Union Station drafting her Brussels DSA questions.",
                },
            ],
        },
        "screenplay_beat": {"script": s213},
        "player_handoff": {
            "active_dilemma": "House Commerce Chief Counsel Sharon Novak's April 7 deadline now presses West 23rd Street under a 30% Q2 budget cut while Hannah heads solo to DC and Brussels.",
            "prompt": "Return to Ray Mendoza's twelve folding chairs Saturday morning to keep your Scottsdale studio grounded and confront Marcus's honest pushback before Monday's FTC hearing.",
        },
    }
    beats.append((p213, b213))

    # =========================================================================
    # BEAT 214: Twelve Chairs Without a Camera
    # (Sat Mar 27, 2027, 10:10 AM MST / 1:10 PM EDT / 17:10 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p214 = (
        "Twenty-two hours and fifty minutes later at Saturday, March 27, 2027 at 10:10 AM MST (1:10 PM EDT, 17:10 UTC), bright desert sun fills Ray Mendoza's Scottsdale roastery as our paid Saturday twelve-chair circle finishes ninety unscripted minutes with zero phones on laps and zero cameras anywhere near Ray's glass. "
        "Late-March workshop net just cleared eight hundred forty dollars honestly after Marcus's split, utilities, and tax reserve, bringing my checking account from four thousand two hundred eighty cleanly up to five thousand one hundred twenty dollars right ahead of Ray's one-thousand-one-hundred-dollar April first rent check. "
        "Before Marcus pulls me aside near the espresso bar with a tight crease between his brows over local prospects texting links to Becker's two-fourteen trailer, civil engineer Walter grins over his coffee cup while Kyle and Evan Prieto stack folding chairs along the brick wall. "
        "Setting my plain spiral ledger flat on Ray's cedar counter, I meet Walter first, then turn straight into Marcus's frustration without dodging a word: "
        "\"Good room today, Walter; tell Kyle and Evan what happened when you stopped rehearsing three backup topics Tuesday night, and Kyle, zero pressure on Arizona's sixty-to-ninety-day restitution queue while your pickup route runs smooth. "
        "Now stop folding chairs like you're mad at the steel, Marcus, and put it on the cedar counter in daylight. "
        "Eight hundred forty net cleared today putting my checking at five thousand one hundred twenty before Ray's April first rent, and I can see two forwarded links to Nolan Becker's two-fourteen trailer glowing on your phone. "
        "If carrying two Scottsdale sessions solo while I fly to Washington for April sixteenth feels like I'm leaving you holding the bag, say it straight right now.\""
    )
    s214 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Sun warms twelve stacked chairs. WALTER, 39, grins beside KYLE and EVAN PRIETO while MARCUS sets his glowing phone hard on RAY MENDOZA's cedar counter.",
        "",
        "ROMAN",
        "Good room today, Walter; tell Kyle and Evan what happened when you stopped rehearsing three backup topics Tuesday night, and Kyle, zero pressure on Arizona's sixty-to-ninety-day restitution queue while your pickup route runs smooth. Now stop folding chairs like you're mad at the steel, Marcus, and put it on the cedar counter in daylight. Eight hundred forty net cleared today putting my checking at five thousand one hundred twenty before Ray's April first rent, and I can see two forwarded links to Nolan Becker's two-fourteen trailer glowing on your phone. If carrying two Scottsdale sessions solo while I fly to Washington for April sixteenth feels like I'm leaving you holding the bag, say it straight right now. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "formal_firewall_vigilance -> grounded_craft_candor", "knowledge_gained": "late_march_workshops_netted_840_checking_now_5120_ahead_of_april_1_rent"}, "Late-March 12-chair workshops net +$840 bringing Roman's honest checking to $5,120"),
        "",
        "WALTER",
        "Tuesday dinner actually went fine, Roman! I forgot my planned bridge-engineering anecdote completely, spilled water on my napkin, laughed at myself instead of freezing, and we stayed until the waiter swept around our shoes. Funny how boring and real that felt compared to whatever dramatic garbage is in that Hollywood trailer. See you Tuesday, guys!",
        "",
        "Walter, Evan, and Kyle head cleanly out the alley door as Marcus taps his phone screen sharply toward Roman.",
        "",
        "KYLE",
        "Arizona AG portal still says sixty to ninety days on my restitution queue, Roman, no miracle check yet, and my truck route paid full Friday. Hold Washington steady for us.",
        "",
        "MARCUS",
        "Good for Walter, Roman, really. Now hear my side without the calm mentor face! Two April waitlist guys emailed me this morning linking Becker's two-fourteen clip asking if you really paid off a Rio guy for silence before Pacific Monthly printed! You are flying to Washington for four days in April, leaving me to answer every uncomfortable question and run two Scottsdale circles solo while we have zero marketing budget and Ray is still absorbing his forty-two-hundred-dollar January hit! "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "raw_overheated_frustration -> blunt_partner_pushback", "knowledge_gained": "two_april_waitlist_prospects_questioned_becker_214_hush_money_clip"}, "Marcus pushes back sharply on carrying Scottsdale solo while Becker's 2:14 trailer spooks April prospects"),
        "",
        "RAY MENDOZA",
        "Leave my January forty-two hundred out of your argument, Marcus; my Guatemalan accounts are steady and cameras are still banned from this brick! Still, he is not wrong about April, kid. When you sit under federal microphones in Washington, your name gets louder than twelve folding chairs, and loud names attract tourists instead of honest students. "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 10, {"emotional": "quiet_everyday_steadiness -> dry_grounded_caution"}, "Ray warns Roman against letting Washington visibility distort the quiet 12-chair studio"),
        "",
        "MARCUS",
        "I am not quitting on this room, Roman, and I know you didn't ask Becker to edit Moura into a lie. Just promise me two plain things before Monday's FTC call: send me one dry, factual two-sentence link to the public October zero-NDA record for anyone who asks, and do NOT turn April sixteenth into a cable-news tour that forgets this floor.",
    ])
    b214 = {
        "turn_metadata": {
            "beat_id": 214,
            "scene_title": "Twelve Chairs Without a Camera",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-27T17:10:00Z",
            "in_world_day_label": "Saturday, Mar 27, 2027 - 10:10 AM MST / 1:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 50 minutes",
            "calendar_check": "Advances monotonically +22h50m from Beat 213 (2027-03-26T18:20Z -> 2027-03-27T17:10Z = Sat Mar 27, 10:10 AM MST / 1:10 PM EDT).",
            "why_cut_here": "Cuts right after Marcus demands grounded accountability (no cable-news tour, plain public link for skeptical April prospects) while Roman's checking rises honestly +$840 to $5,120 ahead of April 1 rent.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus wants Roman to recognize the local cost of Becker's viral trailer and commit not to abandon twelve-chair craft for Washington visibility; Roman wants Marcus's honest friction out in daylight.",
                    "what_if_they_fail": "Resentment festers inside the Scottsdale studio while Roman is in Washington and April's waitlist softens.",
                    "why_now": "Two April waitlist inquiries just questioned Becker's 2:14 hush-money clip right before Roman's Monday FTC hearing.",
                },
                "value_charge_flip": "local_sanctuary: insulated -> tested_by_national_noise",
                "active_opposition_and_clock": "Becker's 2:14 viral trailer bleeding into Scottsdale waitlist inquiries + Monday 2:00 PM EDT FTC pre-panel APA hearing + April 1 $1,100 studio rent.",
                "someone_behaves_badly": "Marcus slams his phone on Ray's cedar counter and snaps at Roman's calm mentor expression while venting genuine resentment over carrying Scottsdale solo during Washington week.",
            },
            "core_problem": "IS: National regulatory/documentary noise threatens to turn a quiet twelve-chair Phoenix craft studio into either a scandal or a celebrity spectacle. SHOULD: Real craft stays anchored to ordinary rooms like Walter's Tuesday dinner, never cable-news applause.",
            "pressure_and_dilemma": "Roman needs to testify April 16 to protect Priya and honest behavioral standards, yet every national headline pulls heat onto Marcus and Ray's modest strip-mall floor.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah works DC solo before flying to Brussels tomorrow; zero firewall cross-talk."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Ray explicitly reinforces hard invariant: never trade twelve Scottsdale chairs for DC punditry."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's viral 2:14 trailer reaches local Scottsdale waitlist prospects even with Ray's strict no-camera roastery rule holding."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Monday's 2:00 PM EDT pre-panel APA ruling sits 48 hours away."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Moura's edited 2:14 hush-money clip actively dents two April waitlist leads."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "April 7 Rayburn deadline ticks quietly in Washington while Roman focuses on Scottsdale craft."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking rose honestly +$840 to $5,120 ahead of April 1 $1,100 rent", "Walter survived a real Tuesday dinner without rehearsed backup topics", "Kyle's AZ restitution still sits in the 60-90 day queue", "Two April waitlist leads questioned Becker's 2:14 clip"],
                    "falsely_believes": ["Sending a plain two-sentence zero-NDA note will stop Scottsdale waitlist churn completely"],
                    "hides": ["Miriam's pending Burbank E&O notice until Valeria confirms the insurer"],
                    "must_not_know": ["What Grant Halstead and Brent Gallagher are quietly filing in Scottsdale/DC registries this weekend"],
                    "nested_tom": ["Roman appreciates Ray reminding him that loud federal microphones attract tourists rather than real students."],
                },
                "npc_marcus": {
                    "knows": ["Two April waitlist prospects emailed Becker's 2:14 trailer", "Roman leaves for Washington mid-April leaving Marcus to hold two sessions solo"],
                    "falsely_believes": ["Roman might secretly enjoy the national federal spotlight"],
                    "hides": ["Genuine financial nervousness whenever waitlist seats wobble"],
                    "must_not_know": ["About Sharon Novak's Rayburn House Commerce letter touching West 23rd Street"],
                    "nested_tom": ["Marcus knows Roman respects plain confrontation more than polite silence."],
                },
                "npc_ray_mendoza": {
                    "knows": ["His $4,200 Jan loss is absorbed and coffee accounts are steady", "No cameras ever cross his doorway", "April 1 rent arrives Thursday"],
                    "falsely_believes": ["Washington testimony will wrap cleanly in one day and never follow Roman back to Scottsdale"],
                    "hides": ["Quiet pride watching Walter laugh about spilling water at dinner"],
                    "must_not_know": ["That Brent Gallagher is registering a K Street wellness coalition in Arizona"],
                    "nested_tom": ["Ray knows Marcus is loyal and just needed Roman to hear the real cost of April travel."],
                },
            },
            "cause_and_effect": "Becker's 2:14 trailer hit feeds in Beat 209 -> Because two local April waitlist leads forward the hush-money edit to Marcus right as Roman prepares for Washington -> Marcus and Ray force Roman to anchor April 16 strictly in plain public craft with zero punditry before Monday's FTC hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Gives Roman a heroic send-off telling him to go save the country.",
                    "original_chosen_reaction": "Slams his phone on the cedar counter, calls out the two rattled April waitlist leads and the weight of carrying Scottsdale solo, and demands Roman promise not to turn April 16 into a cable-news tour.",
                    "new_light_reframe": "Anchors the entire Season 4 thematic core: real quiet craft vs. loud status spectacle.",
                    "voice_fingerprint_check": "Pure Marcus ('Stop folding chairs', 'without the calm mentor face', 'zero marketing budget').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet grounding hearing Walter laugh about spilling water at an ordinary dinner; this exact ordinary joy is why neither $40k nor DC punditry can buy him.",
                    "whole_life_pressure": "Checking $5,120 before April 1 $1,100 rent; Monday 2:00 PM EDT FTC pre-panel APA ruling.",
                    "sensory_perceptions": {
                        "sight": "Twelve neatly stacked steel chairs against warm brick; Marcus's glowing phone screen on cedar.",
                        "hearing": "Alley door clicking shut behind Walter, Kyle, and Evan; hiss of Ray's espresso wand.",
                        "touch_and_kinesthetics": "Plain spiral ledger cool beneath his palm.",
                        "smell": "Fresh Guatemalan roast and desert dust.",
                        "taste": "Plain dark roast.",
                    },
                    "triggered_memories": ["Beat 60 Marcus admitting he wanted to sign Halvorsen's $45k check for ten seconds before picturing Paul."],
                    "emotions": {"surface_emotion": "grounded_craft_candor", "hidden_underlying_emotion": "fierce_gratitude_for_partners_who_keep_him_honest"},
                    "needs": ["Give Marcus clean public facts for Scottsdale prospects and defeat Halstead's APA strike Monday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Relief surfacing beneath irritation the instant Roman welcomes his blunt pushback instead of smoothing it over.",
                    "whole_life_pressure": "Daughter's dental bills and keeping April's twelve seats full without corporate sponsors.",
                    "sensory_perceptions": {"sight": "Two forwarded email threads on his screen.", "hearing": "Ray's dry voice backing his caution.", "touch_and_kinesthetics": "Tightness in his shoulders easing slightly.", "smell": "Warm espresso.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 60 sweeping the floor after turning down $45,000."],
                    "emotions": {"surface_emotion": "blunt_partner_pushback", "hidden_underlying_emotion": "deep_pride_in_their_twelve_chair_work"},
                    "needs": ["Clear two-sentence public proof for nervous April prospects and Roman's word against DC punditry"],
                    "intentions": "Prep Tuesday's session clean and keep the waitlist honest.",
                    "internal_monologue": "I love watching guys like Walter finally breathe normally. I just refuse to let Hollywood noise hollow out our floor while Roman is in Washington.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty-two-year-old craftsman skepticism toward any spotlight bigger than a neighborhood room.",
                    "whole_life_pressure": "April 1 commercial lease escrow; Guatemalan wholesale roasts.",
                    "sensory_perceptions": {"sight": "Sunlight warming clean concrete where Sonoran Palm's padlock used to hang.", "hearing": "Steam wand hiss and Marcus exhaling.", "touch_and_kinesthetics": "Canvas apron tied snug at his waist.", "smell": "Roasted coffee beans.", "taste": "Bitter espresso shot."},
                    "triggered_memories": ["Beat 122 dropping the severed brass shackle into the trash bin."],
                    "emotions": {"surface_emotion": "dry_grounded_caution", "hidden_underlying_emotion": "quiet_affection_for_both_men"},
                    "needs": ["Keep his roastery camera-free and collect April 1 rent Thursday"],
                    "intentions": "Remind Roman that twelve honest chairs are the whole point.",
                    "internal_monologue": "Loud names draw tourists. Keep your head straight in Washington, kid, and come back ready to fold steel chairs.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s214},
        "player_handoff": {
            "active_dilemma": "Marcus and Ray anchored your Phoenix floor cleanly with checking at $5,120 ahead of April 1 rent; Monday morning brings Diane Okafor's formal FTC pre-panel administrative ruling on Grant Halstead's APA bias strike against Priya.",
            "prompt": "Dial into Monday's 2:00 PM EDT FTC pre-panel hearing beside Miriam Cho and Priya Subramanian, and put Maya's spotless commercial timecards plus Dr. Alan Brenner's $240k K Street grant ledger straight across Grant Halstead's bow.",
        },
    }
    beats.append((p214, b214))

    # =========================================================================
    # BEAT 215: The Administrative Record
    # (Mon Mar 29, 2027, 11:00 AM MST / 11:00 AM PDT / 2:00 PM EDT / 18:00 UTC - Remote FTC Pre-Panel Hearing)
    # =========================================================================
    p215 = (
        "Two days and fifty minutes later at Monday, March 29, 2027 at 11:00 AM MST (11:00 AM PDT in Sunnyvale, 2:00 PM EDT in Washington and New York, 18:00 UTC), I sit upright at my Phoenix kitchen oak in my plain charcoal jacket with no tie before the live Federal Trade Commission pre-panel administrative video hearing. "
        "FTC Deputy Staff Director Diane Okafor presides crisp in Washington beside ICPA Senior Policy Counsel Grant Halstead on K Street, Miriam Cho at Chambers Street, and Priya Subramanian beside her signed commercial timecards in Sunnyvale. "
        "Halstead opens smoothly, laying Maya's Sunnyvale LLC bio beside Priya's part-time consulting checks and flashing a still of Nolan Becker's Sky Harbor telephoto shot to argue that letting a paid partisan contractor testify taints the entire Section Eighteen rule under the Administrative Procedure Act. "
        "Waiting calmly until Diane Okafor turns the microphone to our panel without raising my voice half an inch, I let Priya upload her zero-overlap commercial DSP invoices and drop Dennis's public Senate Lobbying Disclosure Act bundle squarely onto the administrative record: "
        "\"Skip the tabloid airport screenshots, Mr. Halstead, and read two verified public exhibits we just stamped onto Ms. Okafor's administrative record. "
        "Exhibit One is Ms. Subramanian's certified Sunnyvale commercial-acoustics timecard ledger proving zero hours billed to my Rio audio audit, zero dollars from me, and technical testimony anchored strictly inside Judge Carol Takahashi's sworn federal spoliation order under Eighteen U-S-C Section Eighteen-Thirty-Three-B. "
        "Exhibit Two is public Senate Lobbying Disclosure Act and university-grant paperwork proving ICPA's own 'independent academic behavioral economist' for April sixteenth, Professor Alan Brenner, collected two hundred forty thousand dollars over eighteen months from ICPA's affiliate foundation and Alder Social Systems. "
        "If K Street wants an APA financial-conflict standard applied to April sixteenth, Ms. Okafor, apply it symmetrically to both tables right now.\""
    )
    s215 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "On FTC hearing split-screen: DIANE OKAFOR in Washington, GRANT HALSTEAD on K Street, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN in Sunnyvale.",
        "",
        "GRANT HALSTEAD (ON SCREEN)",
        "Respectfully, Deputy Director Okafor, an engineer drawing current consulting paychecks from the exact Sunnyvale acoustics firm that authored Mr. Halek's forensic brief fails basic APA neutrality! Paired with Mr. Halek's documented Sky Harbor travel beside Pacific Monthly's lead reporter, leaving Ms. Subramanian on April sixteenth hands federal circuit courts an open-and-shut arbitrary-and-capricious reversal.",
        "",
        "ROMAN",
        "Skip the tabloid airport screenshots, Mr. Halstead, and read two verified public exhibits we just stamped onto Ms. Okafor's administrative record. Exhibit One is Ms. Subramanian's certified Sunnyvale commercial-acoustics timecard ledger proving zero hours billed to my Rio audio audit, zero dollars from me, and technical testimony anchored strictly inside Judge Carol Takahashi's sworn federal spoliation order under Eighteen U-S-C Section Eighteen-Thirty-Three-B. Exhibit Two is public Senate Lobbying Disclosure Act and university-grant paperwork proving ICPA's own 'independent academic behavioral economist' for April sixteenth, Professor Alan Brenner, collected two hundred forty thousand dollars over eighteen months from ICPA's affiliate foundation and Alder Social Systems. If K Street wants an APA financial-conflict standard applied to April sixteenth, Ms. Okafor, apply it symmetrically to both tables right now. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "grounded_craft_candor -> icy_institutional_symmetry"}, "Roman turns Halstead's APA conflict standard symmetrically onto ICPA's $240k-funded panelist Dr. Alan Brenner"),
        "",
        "Halstead's smooth smile pauses one crisp second; Priya leans calmly into her Sunnyvale mic.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Confirmed under federal penalty of perjury, Director Okafor: Alder terminated me without severance, every dollar Maya paid me covered commercial acoustic-chamber code, and my April sixteenth slides cite solely Judge Takahashi's public Schedule D and firmware two-point-four-point-one exhibits.",
        "",
        "Diane Okafor scans both certified PDFs on her secondary screen, then taps her blue docket folder firmly.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "ICPA's emergency Administrative Procedure Act bias challenge against Priya Subramanian is DENIED on the record, Mr. Halstead! Federal whistleblower immunity under Section Eighteen-Thirty-Three-B does not require an engineer to starve after termination, and your coalition's undisclosed two-hundred-forty-thousand-dollar funding of Professor Brenner renders your neutrality objection untenable. Both Mr. Halek and Ms. Subramanian remain locked onto the April sixteenth technical panel, and I am entering mandatory full financial-disclosure mandates for EVERY industry panelist! "
        + sc("N", "rule_or_effect", "trg_s4_kstreet_rio_clip_smear", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_ftc_denied_apa_bias_strike_and_mandated_symmetric_panel_disclosures"}, "Diane Okafor formally denies Halstead's APA bias strike and retires ICPA's Rio/bias smear flank cleanly", trigger_id="trg_s4_kstreet_rio_clip_smear", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "GRANT HALSTEAD (ON SCREEN)",
        "Noted cleanly for our circuit-court preservation file, Director Okafor. Of course, our coalition respects mandatory disclosures, which is why we will substitute an unsubsidized small-business behavioral-wellness witness before April sixteenth. And good luck producing your staff vetting emails to House Commerce Chief Counsel Sharon Novak by April seventh. Good afternoon, Counselor.",
        "",
        "Halstead drops off screen cleanly. Diane Okafor keeps her gaze flat on Roman and Miriam.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Hear the real boundary before anyone smiles: you and Ms. Subramanian are strictly confined on April sixteenth to verified public judicial records and behavioral mechanics, zero commentary on pending private disputes. And yes, Sharon Novak's April seventh Rayburn demand for our FTC vetting logs is very real, so keep every wall spotless between Phoenix and Washington. "
        + sc("M", "person_or_agent", "npc_diane_okafor", 25, {"emotional": "clipped_federal_command -> guarded_procedural_resolve", "knowledge_gained": "denied_halstead_apa_strike_yet_faces_april_7_house_commerce_vetting_production"}, "Diane Okafor locks Priya onto April 16 while confirming Sharon Novak's April 7 oversight production pressure"),
    ])
    b215 = {
        "turn_metadata": {
            "beat_id": 215,
            "scene_title": "The Administrative Record",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-29T18:00:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 11:00 AM MST / 2:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 50 minutes",
            "calendar_check": "Advances monotonically +48h50m from Beat 214 (2027-03-27T17:10Z -> 2027-03-29T18:00Z = Mon Mar 29, 11:00 AM MST / 11:00 AM PDT / 2:00 PM EDT).",
            "why_cut_here": "Cuts right as Diane Okafor formally denies Halstead's APA strike (cleanly retiring `trg_s4_kstreet_rio_clip_smear`), while Halstead smoothly previews an 'unsubsidized small-business behavioral-wellness witness' substitute and points directly at Sharon Novak's April 7 Rayburn clock.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Miriam, and Priya want Diane Okafor to deny Halstead's APA disqualification strike; Halstead wants to knock Priya off April 16 or build an APA appellate record.",
                    "what_if_they_fail": "Priya is disqualified from April 16, leaving Schedule D and v2.4.1 without an authenticating technical witness.",
                    "why_now": "Live FTC pre-panel administrative ruling at 2:00 PM EDT Monday.",
                },
                "value_charge_flip": "priya_federal_standing: threatened -> upheld_with_strict_scope_cap",
                "active_opposition_and_clock": "Halstead's immediate pivot to a surprise 'small-business behavioral-wellness' substitute witness (foreshadowing Brent Gallagher!) + Sharon Novak's April 7 Rayburn deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halstead tried using APA neutrality standards asymmetrically to punish a whistleblower earning small-shop survival wages. SHOULD: Symmetric financial disclosure neutralizes K Street's bias stunt, yet Washington adversaries immediately pivot rather than folding.",
            "pressure_and_dilemma": "Priya and Roman win their April 16 panel seats cleanly, but at the cost of tight public-record scope caps and Halstead immediately opening two new flanks (a substitute witness and Hill oversight).",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Diane Okafor explicitly warns Roman to keep every wall spotless ahead of Sharon Novak's April 7 vetting audit."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Both Roman and Priya stay formally locked on April 16 under strict scope caps while ICPA prepares a substitute witness."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Halstead flashed Becker's Sky Harbor telephoto still, failing to move Okafor."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "expired_explicitly", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "EXPLICITLY RETIRED in-scene: Rio clip was neutralized in Beat 205 and Halstead's follow-up APA bias challenge against Priya is formally denied by Diane Okafor today."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Moura's 2:14 hush-money cut remains live pending Burbank E&O underwriter identification."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Halstead explicitly pivots his leverage onto Sharon Novak's April 7 Rayburn vetting production."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Diane Okafor formally denied Halstead's APA bias strike against Priya", "Dr. Alan Brenner's $240k grants forced mandatory industry disclosure", "Halstead is bringing an 'unsubsidized small-business behavioral-wellness witness' substitute", "Sharon Novak's April 7 FTC vetting production is real"],
                    "falsely_believes": ["Halstead's substitute witness will be another minor trade economist rather than Brent Gallagher"],
                    "hides": ["Nothing from Diane or Miriam; zero leak to Hannah in Brussels"],
                    "must_not_know": ["That Brent Gallagher just registered 'American Men's Wellness Coalition' at Halstead's K Street address (discovered by Valeria in Beat 217)"],
                    "nested_tom": ["Roman noticed Halstead didn't blink once when Brenner fell, proving K Street already had a sharper replacement lined up."],
                },
                "npc_grant_halstead": {
                    "knows": ["His APA strike against Priya lost on the record and Brenner's $240k grant is exposed", "He already lined up Brent Gallagher's newly registered coalition as a substitute panelist", "Sharon Novak's April 7 Rayburn letter puts real pressure on FTC and West 23rd"],
                    "falsely_believes": ["Brent Gallagher's civil Arizona/NY orders look like minor local regulatory overreach rather than devastating federal exhibits"],
                    "hides": ["Full coordination with Brent Gallagher's new LLC registered to his K Street correspondence suite"],
                    "must_not_know": ["That Miriam Cho is closing in on Becker's Burbank E&O bond"],
                    "nested_tom": ["Halstead respects Roman's symmetric LDA counter-punch and raises his guard for April 16."],
                },
                "npc_diane_okafor": {
                    "knows": ["Priya's Sunnyvale timecards are spotless and Brenner's $240k grants undercut ICPA's neutrality brief", "Sharon Novak demands FTC staff vetting records by April 7"],
                    "falsely_believes": ["Strict scope caps will keep April 16 orderly"],
                    "hides": ["Real political strain defending FTC independence from House Commerce oversight"],
                    "must_not_know": ["That Nolan Becker's media-pool application is already clearing the FTC public-affairs desk"],
                    "nested_tom": ["Diane trusts Roman and Priya to stay strictly inside verified federal paper on April 16."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her April 16 seat and 18 U.S.C. 1833(b) shield are formally upheld on the public FTC record", "Maya's Sunnyvale timecards cleared cleanly"],
                    "falsely_believes": ["Seattle's engineering VP won't see Diane Okafor's public denial order"],
                    "hides": ["Deep relief that Maya's lab came out clean on the federal record"],
                    "must_not_know": ["That Seattle's VP will email next week reopening her interview post-April 16"],
                    "nested_tom": ["Priya knows Halstead won't stop swinging until April 16 closes."],
                },
            },
            "cause_and_effect": "Beat 212 paired Maya's spotless commercial timecards with Dennis's $240k Dr. Alan Brenner LDA discovery -> Because Roman applies Halstead's APA conflict rule symmetrically on live FTC record -> Diane Okafor formally denies Halstead's APA strike (retiring `trg_s4_kstreet_rio_clip_smear`), forcing Halstead to pivot to a surprise substitute wellness witness and Sharon Novak's April 7 Rayburn clock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halstead",
                    "obvious_cliche_reaction": "Loses his temper and shouts at Diane Okafor on camera.",
                    "original_chosen_reaction": "Absorbs the denial with silky beltway composure, notes it cleanly for circuit-court preservation, smoothly announces an 'unsubsidized small-business behavioral-wellness' substitute witness, and reminds Okafor of Sharon Novak's April 7 clock before disconnecting.",
                    "new_light_reframe": "Maintains Halstead as a genuinely formidable Washington strategist who never breaks sweat when losing a skirmish.",
                    "voice_fingerprint_check": "Pure Grant Halstead ('circuit-court preservation file', 'unsubsidized small-business behavioral-wellness witness').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of Halstead's calm pivot: never celebrate when a seasoned litigator smiles on his way off the screen.",
                    "whole_life_pressure": "April 1 $1,100 rent check due Thursday; finding Becker's Burbank E&O bond; Hannah grinding solo in Brussels.",
                    "sensory_perceptions": {
                        "sight": "Diane Okafor's crisp blue federal seal on screen; clean oak grain beneath his ringless hand.",
                        "hearing": "Halstead's polite 'Good afternoon, Counselor' clicking abruptly off.",
                        "touch_and_kinesthetics": "Wool jacket light over his shoulders.",
                        "smell": "Clean morning Phoenix air.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 86 Arthur Glick warning that Wilmington's lawyer didn't look angry walking out of a lost hearing."],
                    "emotions": {"surface_emotion": "icy_institutional_symmetry", "hidden_underlying_emotion": "sharp_vigilance_toward_halstead_substitute_witness"},
                    "needs": ["Check in off-docket with Hannah in Brussels and trace Becker's Burbank E&O insurer via Valeria"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Deep jet lag colliding with 12-hour European Commission DSA briefings in Brussels without Samira.",
                    "whole_life_pressure": "Tiny economy Brussels room near Schuman roundabout; 30% Q2 budget cap; April 7 Rayburn clock looming back in DC.",
                    "sensory_perceptions": {"sight": "Rain streaking narrow Belgian casement windows at 8:00 PM CEST.", "hearing": "Distant tram bell outside Rue de la Loi.", "touch_and_kinesthetics": "Stiff neck from economy transatlantic seat.", "smell": "Wet pavement and cold baguette.", "taste": "Lukewarm hotel kettle tea."},
                    "triggered_memories": ["Beat 210 warning Roman her temper might fray carrying Brussels solo."],
                    "emotions": {"surface_emotion": "wired_investigative_grit", "hidden_underlying_emotion": "bone_deep_exhaustion_six_time_zones_away"},
                    "needs": ["Finish transcribing her Brussels DSA rapporteur notes before Wednesday's late call"],
                    "intentions": "Verify EU Digital Services Act coordination timeline ahead of April 16.",
                    "internal_monologue": "Six hours ahead of Washington, nine hours ahead of Phoenix, and two briefings left before midnight. Don't blink now, Cole.",
                    "offscreen_activity": "Interviews European Commission DSA behavioral-design rapporteurs solo in Brussels on economy per diem.",
                },
            ],
        },
        "screenplay_beat": {"script": s215},
        "player_handoff": {
            "active_dilemma": "Priya's April 16 seat is upheld and `trg_s4_kstreet_rio_clip_smear` is retired, yet Halstead pivoted immediately to a mystery small-business wellness witness and Sharon Novak's April 7 Rayburn clock.",
            "prompt": "Take Hannah's strictly off-docket late-night call from her Brussels economy hotel room on Wednesday afternoon as six time zones and a 30% travel cut test your bi-coastal honesty.",
        },
    }
    beats.append((p215, b215))

    # =========================================================================
    # BEAT 216: Six Time Zones and Cold Bread
    # (Wed Mar 31, 2027, 2:10 PM MST / 5:10 PM EDT / 11:10 PM CEST Brussels / 21:10 UTC - Roman's Phoenix Kitchen -> Brussels Economy Hotel)
    # =========================================================================
    p216 = (
        "Two days, three hours, and ten minutes later at Wednesday, March 31, 2027 at 2:10 PM MST (5:10 PM EDT, 11:10 PM CEST in Brussels, 21:10 UTC), bright afternoon sun warms my Phoenix kitchen while Hannah dials my personal phone strictly off-docket from a cramped economy hotel room in Brussels, nine hours ahead after her third straight fourteen-hour European Digital Services Act sprint solo without Samira Patel. "
        "Zero FTC dockets, zero Sunnyvale filings, and zero Rayburn newsroom notes cross the line under our bi-coastal pact; I hear the crackle of supermarket sandwich paper at eleven-ten at night Belgian time and the brittle edge under her voice, and I make the mistake of asking a touch too carefully whether she ate real food or slept past five hours before her morning briefing. "
        "Catching the tight flash of irritation on the Atlantic line immediately, I drop the caretaker tone and meet her squarely across nine time zones: "
        "\"Hey, stop for two seconds before you bite my head off across the Atlantic, Hannah. "
        "Zero work talk on this call, zero FTC updates from my side, and I just heard myself sound like a nervous parent asking about your sleep schedule while you're eating a cold grocery sandwich at eleven-ten at night in Brussels. "
        "You warned me at Terminal Four that carrying Washington and Brussels solo on thirty percent less budget was going to fray your nerves by week two. "
        "So skip the polite check-in and tell me straight how ugly Brussels feels tonight, and tell me what real dates bring you back across the ocean.\""
    )
    s216 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon glare hits oak beside Roman's phone on speaker. Faint Brussels street rain and crinkled sandwich paper crackle behind HANNAH (V.O.).",
        "",
        "ROMAN",
        "Hey, stop for two seconds before you bite my head off across the Atlantic, Hannah. Zero work talk on this call, zero FTC updates from my side, and I just heard myself sound like a nervous parent asking about your sleep schedule while you're eating a cold grocery sandwich at eleven-ten at night in Brussels. You warned me at Terminal Four that carrying Washington and Brussels solo on thirty percent less budget was going to fray your nerves by week two. So skip the polite check-in and tell me straight how ugly Brussels feels tonight, and tell me what real dates bring you back across the ocean. "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "roman_phoenix_apartment_kitchen", "emotional": "icy_institutional_symmetry -> self_catching_honest_warmth"}, "Roman catches his caretaker tone immediately and invites Hannah's unfiltered truth across six time zones"),
        "",
        "A dry wrapper crinkles sharply in Belgium before Hannah snaps once, tired and wholly unedited.",
        "",
        "HANNAH (V.O.)",
        "Yeah, thank you for catching yourself, Halek, because if one more person asks whether I'm 'taking care of myself' while I iron my only decent blazer on a two-foot budget desk at eleven-fifteen at night, I am throwing this kettle into the courtyard! Claire's holding board has been emailing Arthur twice a day sweating Sharon Novak's April seventh clock, my per diem barely covers cold cheese baguettes near Schuman, and sitting nine time zones away while my phone buzzes with Becker's trailer clips makes me want to scream! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "brussels_economy_hotel_room", "emotional": "fierce_constitutional_steel -> frayed_unfiltered_exhaustion"}, "Hannah voices raw solo-travel friction across nine time zones under Claire's 30% Q2 budget cut"),
        "",
        "Three quiet seconds of Belgian rain pass over the transatlantic line before Hannah exhales a short, honest laugh.",
        "",
        "HANNAH (V.O.)",
        "Okay. Deep breath. Sorry I barked straight into your ear, Roman; you didn't slash my travel budget and you didn't book me a room over a tram rail. Weirdest part of this whole ridiculous month is that I STILL don't regret Claire killing Becker's hundred-eighty-grand deal. Three European Commission Digital Services Act lawyers sat across from me today without a single PR minder precisely because nobody bought a camera seat in my notebook! "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "raw_transatlantic_friction_spoken_and_cleared_without_polite_distance"}, "Bi-coastal Daylight Pact holds cleanly through raw transatlantic exhaustion and real honesty"),
        "",
        "HANNAH (V.O.)",
        "Strictly on public European calendar, zero source leaks: Brussels just moved its formal cross-Atlantic behavioral-design briefing up to Saturday, April tenth, six days before Washington! That means I grind here ten more days, fly economy red-eye back into Dulles Tuesday, April thirteenth, and hit our DC bureau desk Wednesday morning.",
        "",
        "A faint hotel heater clicks on across the Atlantic; Hannah's voice drops quieter and warmer.",
        "",
        "HANNAH (V.O.)",
        "If Arthur clears our April seventh Rayburn log cleanly, and if your own Phoenix economy ticket lands at Reagan National Wednesday evening April fourteenth, tell me you'll book a plain Arlington room across the river and log one off-docket night with Arthur before April sixteenth hits. Because nine time zones is plenty, Roman, and I actually miss the quiet sound of your hands doing nothing at all.",
    ])
    b216 = {
        "turn_metadata": {
            "beat_id": 216,
            "scene_title": "Six Time Zones and Cold Bread",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-31T21:10:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 - 2:10 PM MST / 11:10 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 10 minutes",
            "calendar_check": "Advances monotonically +51h10m from Beat 215 (2027-03-29T18:00Z -> 2027-03-31T21:10Z = Wed Mar 31, 2:10 PM MST / 5:10 PM EDT / 11:10 PM CEST Brussels).",
            "why_cut_here": "Cuts right as Hannah turns raw transatlantic exhaustion into clear parity, setting up both the April 10 Brussels DSA briefing and their pre-logged Wednesday April 14 Arlington reunion.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants real unfiltered honesty across nine time zones rather than polite distance; Hannah wants to vent real solo-budget strain without being coddled and lock a real reunion date before April 16.",
                    "what_if_they_fail": "Polite exhaustion slowly corrodes `trg_s2_bicoastal_firewall_pact` across three weeks apart.",
                    "why_now": "Hannah hits peak mid-sprint fatigue in Brussels at 11:10 PM CEST one week before Sharon Novak's April 7 deadline.",
                },
                "value_charge_flip": "transatlantic_strain: brittle_frayed -> cleared_and_anchored_to_april_14",
                "active_opposition_and_clock": "Claire's 30% Q2 budget cut leaving Hannah solo in Brussels + corporate holding board pressing Arthur twice a day ahead of April 7 + April 10 EU DSA briefing.",
                "someone_behaves_badly": "Hannah snaps sharply at Roman across the Atlantic over feeling managed while ironing her one blazer on a two-foot budget desk at 11:15 PM CEST before owning the snap cleanly.",
            },
            "core_problem": "IS: Three weeks apart under a 30% travel cut and Congressional pressure genuinely wears down even two fiercely independent adults. SHOULD: Honesty without defensive flinching clears real friction faster than smooth reassurance.",
            "pressure_and_dilemma": "Neither will shrink their craft (Hannah keeps Brussels solo; Roman keeps Scottsdale and April 16), yet both feel the genuine toll of economy fares and nine time zones.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero work details cross the personal call while raw exhaustion is voiced and held cleanly, setting up a logged April 14 Arlington visit if April 7 clears."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Public Brussels EU DSA behavioral-design briefing moves up to April 10, tightening cross-Atlantic momentum ahead of April 16."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's viral trailer still irritates Hannah across Europe."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Remains completely off Hannah's personal call while Roman awaits Valeria's Burbank E&O check tomorrow."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Holding board's twice-daily emails to Arthur show real pressure ahead of April 7."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah is exhausted carrying Brussels solo on a cramped economy budget", "EU DSA moved its public briefing up to April 10", "Hannah lands back at Dulles April 13 and wants a logged April 14 Arlington night if April 7 clears"],
                    "falsely_believes": ["His April 14 Arlington hotel stay will be quiet and unobserved"],
                    "hides": ["Everything about Monday's FTC APA ruling, Brenner's $240k grants, and Moura's tape strictly under firewall"],
                    "must_not_know": ["Any confidential European DSA source names Hannah met today"],
                    "nested_tom": ["Roman knows Hannah barking once and apologizing three seconds later is proof the pact is alive, not cracking."],
                },
                "npc_hannah": {
                    "knows": ["Roman didn't get defensive when she snapped", "European Commission DSA lawyers opened up precisely because Claire killed Becker's $180k camera deal", "She flies economy back to Dulles April 13"],
                    "falsely_believes": ["Roman's Phoenix week has been relatively quiet since she flew east"],
                    "hides": ["How lonely an empty Brussels economy room feels at 11:15 PM CEST"],
                    "must_not_know": ["About Diane Okafor denying Halstead's APA strike Monday or Miriam's Burbank E&O plan"],
                    "nested_tom": ["Hannah knows Roman will book economy out of his own pocket and keep Arthur's log spotless for April 14."],
                },
            },
            "cause_and_effect": "Claire's 30% Q2 budget cut in Beat 207 left Hannah carrying DC and Brussels solo -> Because nine time zones and cold economy bread finally fray her temper on Wednesday night -> Voicing the snap openly clears the air and locks an April 14 Arlington reunion conditional on surviving April 7.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Sighs wistfully and says love conquers all distance.",
                    "original_chosen_reaction": "Threatens to throw her hotel kettle into the courtyard over being asked if she slept while ironing her one blazer on a two-foot desk, apologizes cleanly three seconds later, and notes that killing Becker's $180k deal was still worth every cold baguette.",
                    "new_light_reframe": "Makes her solo 30%-cut sacrifice tangible, witty, and deeply adult.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('iron my only decent blazer on a two-foot budget desk', 'cold cheese baguettes near Schuman').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet relief hearing Hannah laugh three seconds after snapping; zero urge to smooth over real tiredness.",
                    "whole_life_pressure": "April 1 $1,100 studio rent check due to Ray tomorrow morning; waiting on Valeria's Burbank public-registry check.",
                    "sensory_perceptions": {
                        "sight": "Circled paper calendar hanging on the kitchen wall pointing toward April 14 and April 16.",
                        "hearing": "Belgian rain tapping glass across an ocean; Hannah's softer tone before hanging up.",
                        "touch_and_kinesthetics": "Warm oak tabletop under his left palm.",
                        "smell": "Clean afternoon air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 139 Greenpoint bistro when fighting honestly cleared static faster than politeness ever could."],
                    "emotions": {"surface_emotion": "self_catching_honest_warmth", "hidden_underlying_emotion": "steady_longing_for_april_fourteenth"},
                    "needs": ["Pay Ray's April 1 rent cleanly tomorrow and identify Becker's Burbank E&O bond"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Knots across her neck loosening slightly after dropping the stoic reporter mask for five minutes.",
                    "whole_life_pressure": "8:00 AM CEST Brussels Commission briefing; April 7 Rayburn deadline; economy flight home April 13.",
                    "sensory_perceptions": {"sight": "One pressed blazer hanging from a brass wardrobe hook.", "hearing": "Click of a tiny radiator heater.", "touch_and_kinesthetics": "Warm wool socks on thin hotel carpet.", "smell": "Steam from her travel iron.", "taste": "Cold baguette and cheddar."},
                    "triggered_memories": ["Beat 202 Phoenix bedroom when Roman absorbed her anger without flinching."],
                    "emotions": {"surface_emotion": "cleared_warm_resolve", "hidden_underlying_emotion": "counting_the_days_to_april_fourteenth"},
                    "needs": ["Get six straight hours of sleep before her morning DSA meeting"],
                    "intentions": "Power her phone down and rest cleanly.",
                    "internal_monologue": "Good man. Caught his own caretaker tone in two seconds and let me yell about cold cheese bread without making it about him. Fourteen more days.",
                    "offscreen_activity": "Finishes her cold baguette in her tiny Brussels room, checks her 7:00 AM alarm, and goes to sleep.",
                },
            ],
        },
        "screenplay_beat": {"script": s216},
        "player_handoff": {
            "active_dilemma": "Transatlantic friction cleared honestly and April 14 in Arlington is circled if April 7 holds; tomorrow is April 1, when Ray Mendoza's $1,100 studio rent is due and Valeria checks public California and Arizona corporate registries.",
            "prompt": "Pay Ray's April 1 studio rent check on time and pick up Valeria's off-shift Las Vegas call to learn who underwrites Becker's Burbank E&O bond and what Brent Gallagher just registered in Arizona.",
        },
    }
    beats.append((p216, b216))

    return beats


def _build_beats_217_220() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 217: First of the Month
    # (Thu Apr 1, 2027, 9:30 AM MST / 12:30 PM EDT / 16:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p217 = (
        "Nineteen hours and twenty minutes later at Thursday, April 1, 2027 at 9:30 AM MST (12:30 PM EDT, 16:30 UTC), I hand Ray Mendoza my one-thousand-one-hundred-dollar April first studio rent check cleanly across his cedar counter on time, bringing my honest liquid checking balance from five thousand one hundred twenty down to four thousand twenty dollars with zero corporate favors and zero windfalls. "
        "As Ray tucks the check beside his Guatemalan roast schedule, my phone rings with Valeria calling strictly off shift from Las Vegas after running public California entertainment UCC filings and Arizona Corporation Commission lookups for me. "
        "Tapping speakerphone cleanly beside Ray's coffee grinder so everything stays out in broad Arizona daylight, I greet Valeria without wasting a second: "
        "\"April first rent is in Ray's hand clean on time, Valeria, dropping my checking honestly to four thousand twenty dollars before I even buy an economy seat to Washington. "
        "Zero Strip shortcuts and zero compliance badges touched: give me the exact Burbank completion-bond underwriter sitting on public California entertainment UCC filings for Glass House Pictures, and tell me why your text five minutes ago warned me to sit down before reading a brand-new Arizona corporate registration.\""
    )
    s217 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "RAY MENDOZA folds Roman's $1,100 April rent check beside his roast log as VALERIA (V.O.) connects crisp on speakerphone.",
        "",
        "ROMAN",
        "April first rent is in Ray's hand clean on time, Valeria, dropping my checking honestly to four thousand twenty dollars before I even buy an economy seat to Washington. Zero Strip shortcuts and zero compliance badges touched: give me the exact Burbank completion-bond underwriter sitting on public California entertainment UCC filings for Glass House Pictures, and tell me why your text five minutes ago warned me to sit down before reading a brand-new Arizona corporate registration. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "self_catching_honest_warmth -> sharp_alert_precision", "knowledge_gained": "paid_1100_april_1_studio_rent_to_ray_checking_now_4020"}, "Roman pays $1,100 April 1 studio rent cleanly to Ray bringing checking honestly to $4,020"),
        "",
        "VALERIA (V.O.)",
        "First, congrats on paying first-of-the-month rent in daylight without bottle minimums, Halek. Second, here is your strictly public California Secretary of State UCC-One entertainment financing statement filed February eighteenth by Glass House Pictures: their completion bond and Errors and Omissions clearance carrier for 'The Velvet Trap' is Merit Entertainment Bond and E and O in Burbank, represented by clearance counsel Paul Lindgren. Tell Miriam Cho that Merit does NOT insure undocumented actual-malice edits or zero-release bankruptcy audio! "
        + sc("W", "object", "obj_merit_eo_ucc_filing", 75, {"spatial_location": "california_sos_public_ucc_and_miriam_desk", "functional_or_digital_state": "identifies_merit_entertainment_bond_burbank_counsel_paul_lindgren_as_eo_underwriter_for_the_velvet_trap"}, "Valeria identifies Merit Entertainment Bond counsel Paul Lindgren as Becker's E&O clearance carrier"),
        "",
        "Ray whistles softly once while wiping espresso chaff off cedar wood.",
        "",
        "RAY MENDOZA",
        "Good work, Valeria. Now quit stalling and read us the Arizona filing that made you tell Roman to sit down.",
        "",
        "VALERIA (V.O.)",
        "Five days ago on March twenty-seventh, a brand-new trade-advocacy entity filed formation papers with the Arizona Corporation Commission under the noble name 'American Men's Wellness Coalition LLC.' Check the managing executive director listed on line four: your favorite Meridian Brotherhood survivor, Brent Gallagher! Remember how Brent ducked Greg Halvorsen's criminal witness-tampering referral in March and walked out holding strictly civil municipal injunctions? "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"emotional": "sharp_vindicated_candor -> dry_predatory_amusement", "knowledge_gained": "brent_gallagher_registered_american_mens_wellness_coalition_at_halstead_kstreet_suite"}, "Valeria discovers Brent Gallagher registered American Men's Wellness Coalition LLC tied to Grant Halstead's K Street suite"),
        "",
        "VALERIA (V.O.)",
        "Now read line nine, registered out-of-state correspondence address: Suite eight-twenty, Seventeen-Hundred K Street Northwest, Washington D.C.! That is Grant Halstead's exact ICPA policy office! Your K Street lobbyist didn't fold when Diane Okafor threw out his two-hundred-forty-grand professor on Monday, Roman; he just put Brent Gallagher in a fresh navy suit to walk straight into Washington as a 'crushed small-business wellness advocate'! Sending both certified registry PDFs to Miriam Cho right now; stay sharp out there.",
        "",
        "The Las Vegas line clicks off. Ray slides a fresh mug of dark roast across the cedar counter beside Roman's phone.",
        "",
        "RAY MENDOZA",
        "Brent Gallagher wearing a K Street lapel pin after trying to strong-arm Kyle's truck loan five blocks north of here. Finish Nolan Becker's Burbank bond lawyer Saturday morning, kid, then pack your suit for Washington.",
    ])
    b217 = {
        "turn_metadata": {
            "beat_id": 217,
            "scene_title": "First of the Month",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-04-01T16:30:00Z",
            "in_world_day_label": "Thursday, Apr 1, 2027 - 9:30 AM MST / 12:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 20 minutes",
            "calendar_check": "Advances monotonically +19h20m from Beat 216 (2027-03-31T21:10Z -> 2027-04-01T16:30Z = Thu Apr 1, 9:30 AM MST / 12:30 PM EDT).",
            "why_cut_here": "Cuts right after Roman pays April 1 rent ($5,120 -> $4,020) and Valeria lands both public-registry bombs: Merit Entertainment Bond (Paul Lindgren) for Becker's E&O, AND Brent Gallagher's newly registered 'American Men's Wellness Coalition LLC' at Grant Halstead's K Street suite.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable public UCC paper identifying Becker's E&O carrier; Valeria wants to hand over clean public California and Arizona filings without touching her Nevada badge.",
                    "what_if_they_fail": "Becker locks Episode 1 E&O clearance unchallenged and Brent Gallagher ambushes Roman blind on April 16.",
                    "why_now": "April 1 rent clears and Glass House Pictures locks its Episode 1 bond review this weekend.",
                },
                "value_charge_flip": "halstead_substitute_mystery: unknown -> unmasked_as_brent_gallagher",
                "active_opposition_and_clock": "Merit Entertainment Bond's weekend E&O review + Brent Gallagher's K Street coalition filing + Sharon Novak's April 7 Rayburn deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3's slickest survivor, Brent Gallagher, escaped Greg Halvorsen's criminal referral cleanly and just partnered with Grant Halstead's K Street office ahead of April 16. SHOULD: Public state corporate registries reveal every shadow coalition before it steps up to a Washington microphone.",
            "pressure_and_dilemma": "Roman's honest checking just dropped to $4,020 after paying Ray's April 1 rent, and he still has to buy Washington economy flights while dismantling Becker's Burbank E&O bond Saturday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero Valeria filings or Gallagher coalition discoveries cross over to Hannah in Brussels."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Brent Gallagher's K Street-linked 'American Men's Wellness Coalition LLC' directly connects Season 3's Meridian fallout to April 16's FTC docket."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "California UCC-1 identifies Merit Entertainment Bond (Paul Lindgren) as Glass House Pictures' E&O gatekeeper."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Arms Miriam Cho to confront Paul Lindgren Saturday with Moura's tape and Case 26-BK-11408."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Six days remain until Sharon Novak's April 7 4:00 PM EDT Rayburn deadline."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits at $4,020 after paying Ray's $1,100 April 1 rent", "Merit Entertainment Bond (Paul Lindgren, Burbank) underwrites Becker's E&O bond", "Brent Gallagher registered 'American Men's Wellness Coalition LLC' listing Grant Halstead's K Street suite"],
                    "falsely_believes": ["Freezing Becker's Burbank E&O bond Saturday will keep Becker's cameras out of April 16 altogether"],
                    "hides": ["Everything from Hannah in Brussels strictly under firewall"],
                    "must_not_know": ["That FTC Public Affairs is already processing Becker's accredited media-pool gallery pass for April 16"],
                    "nested_tom": ["Roman realizes Halstead's 'unsubsidized small-business wellness witness' remark Monday was literally Brent Gallagher."],
                },
                "npc_valeria": {
                    "knows": ["Public California UCC-1 names Merit Entertainment Bond / Paul Lindgren", "Public Arizona filing ties Brent Gallagher to Grant Halstead's K Street suite"],
                    "falsely_believes": ["Her public-registry assist wraps her Season 4 role cleanly"],
                    "hides": ["Genuine enjoyment watching Brent Gallagher's K Street disguise get cracked in five days flat"],
                    "must_not_know": ["About Hannah's solo Brussels DSA sprint or Sharon Novak's Rayburn letter"],
                    "nested_tom": ["Valeria knows Miriam Cho will shred Becker's Burbank E&O bond inside forty-eight hours."],
                },
                "npc_ray_mendoza": {
                    "knows": ["April 1 $1,100 rent is paid cleanly on time", "Brent Gallagher resurfaced under a K Street coalition name", "No cameras enter his roastery"],
                    "falsely_believes": ["Meridian's Arizona and NY injunctions will instantly bar Gallagher from speaking in Washington"],
                    "hides": ["Fierce satisfaction watching Roman pay his rent honestly on time every single first of the month"],
                    "must_not_know": ["About House Commerce's April 7 letter hitting West 23rd Street"],
                    "nested_tom": ["Ray trusts Roman's cool head to handle Gallagher without stooping to Strip brawling."],
                },
            },
            "cause_and_effect": "Beat 211 needed Glass House Pictures' Burbank E&O underwriter and Beat 215 saw Halstead preview a surprise small-business wellness witness -> Because Valeria pulls public California UCC-1 and Arizona corporate filings cleanly off-shift -> Roman learns both Paul Lindgren's E&O desk for Saturday AND Brent Gallagher's K Street comeback ahead of Washington.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Offers to hack or pull confidential Strip casino files on Gallagher.",
                    "original_chosen_reaction": "Stays 100% inside public California Secretary of State UCC-1 and Arizona Corporation Commission portals with crisp dry amusement, protecting her senior compliance badge completely.",
                    "new_light_reframe": "Honors Valeria's four-season arc from Strip VIP host to spotless regulatory compliance professional.",
                    "voice_fingerprint_check": "Pure Valeria ('paying first-of-the-month rent in daylight without bottle minimums', 'your favorite Meridian Brotherhood survivor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, lucid amusement seeing Brent Gallagher trade Meridian's brushed cotton for a K Street coalition title.",
                    "whole_life_pressure": "Checking $4,020 before buying Washington economy airfare and hotel; Saturday E&O notice call with Miriam Cho.",
                    "sensory_perceptions": {
                        "sight": "Ray tucking the crisp $1,100 rent check beside burlap inventory tags.",
                        "hearing": "Valeria's crisp dry cadence clicking off; roastery cooling tray spinning.",
                        "touch_and_kinesthetics": "Warm ceramic mug against his palms.",
                        "smell": "Fresh Guatemalan coffee roast.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 180 Brent Gallagher stepping cleanly away from Halvorsen on Scottsdale travertine."],
                    "emotions": {"surface_emotion": "sharp_alert_precision", "hidden_underlying_emotion": "steady_readiness_for_burbank_and_washington"},
                    "needs": ["Confront Merit Entertainment Bond counsel Paul Lindgren Saturday and book Washington economy travel"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet craftsman satisfaction collecting honest rent on April 1 without a single billionaire landlord in sight.",
                    "whole_life_pressure": "Wholesale Tempe bakery deliveries and spring green-bean pricing.",
                    "sensory_perceptions": {"sight": "Clean check dated April 1, 2027.", "hearing": "Valeria naming Brent Gallagher over speaker.", "touch_and_kinesthetics": "Worn cotton bar rag in his hand.", "smell": "Fresh espresso.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 117 staring at Sonoran Palm's brass padlock on his back door."],
                    "emotions": {"surface_emotion": "dry_grounded_steadiness", "hidden_underlying_emotion": "protective_pride_in_roman"},
                    "needs": ["Keep his roastery steady while Roman handles Burbank and DC"],
                    "intentions": "Run the shop cleanly and hold twelve chairs ready.",
                    "internal_monologue": "First of the month, check in hand, zero drama. Go shut Hollywood's insurer down Saturday, kid.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s217},
        "player_handoff": {
            "active_dilemma": "Rent is paid ($4,020 checking), Merit Entertainment Bond counsel Paul Lindgren is identified as Becker's E&O gatekeeper, and Brent Gallagher just registered a K Street wellness coalition.",
            "prompt": "Join Miriam Cho's Saturday morning recorded clearance bridge with Burbank E&O counsel Paul Lindgren and Nolan Becker to drop Rafael Moura's zero-NDA receipt and Case 26-BK-11408 directly onto Glass House Pictures' completion bond.",
        },
    }
    beats.append((p217, b217))

    # =========================================================================
    # BEAT 218: The Completion Bond
    # (Sat Apr 3, 2027, 11:15 AM MST / 11:15 AM PDT / 2:15 PM EDT / 18:15 UTC - Recorded Burbank/Manhattan/Phoenix Bridge)
    # =========================================================================
    p218 = (
        "Two days, one hour, and forty-five minutes later at Saturday, April 3, 2027 at 11:15 AM MST (11:15 AM PDT in Burbank, 2:15 PM EDT in New York, 18:15 UTC), I sit at my quiet Phoenix kitchen oak beside my certified Nevada bankruptcy packet and Rafael Moura's signed October twenty-eighth zero-NDA acknowledgment as Miriam Cho connects Merit Entertainment Bond senior clearance counsel Paul Lindgren (fifty-two, crisp Burbank insurance litigator) and an icily restrained Nolan Becker onto a formal pre-broadcast notice bridge. "
        "Skipping every hollow threat of a million-dollar defamation lawsuit that neither Paul Lindgren nor Nolan Becker would buy from a man holding four thousand twenty dollars in checking, I put strictly verifiable insurance-underwriting poison straight onto Lindgren's desk: "
        "\"Skip the Hollywood lawsuit bluff, Mr. Lindgren; both of us know I run twelve folding chairs in Phoenix on four thousand twenty dollars in checking, so I am not pretending to retain a Century City libel firm. "
        "I am putting two verified exhibits directly onto Merit Entertainment Bond's pre-broadcast notice file before you sign Errors and Omissions clearance on Episode One of 'The Velvet Trap.' "
        "Exhibit A is Rafael Moura's signed October twenty-eighth zero-NDA acknowledgment paired with Mr. Moura's lawful Florida recorded confirmation from March twenty-fourth stating Glass House Pictures' producer scanned that exact sheet onto his iPad before editing out Moura's minute-forty-two 'no NDA' admission to manufacture a hush-money lie at two-fourteen. "
        "Exhibit B is certified Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight proving Vanguard Archival sold Glass House those October twenty twenty-three Rio audio boards strictly 'as-is with zero speaker clearances.' "
        "Tell Mr. Becker cleanly whether Merit underwrites documented actual-malice editing and uncleared bankruptcy audio.\""
    )
    s218 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Desert sun hits plain oak beside certified Case 26-BK-11408 and Moura's signed zero-NDA sheet. Speakerphone links MIRIAM CHO (V.O.), PAUL LINDGREN (V.O.), 52, and NOLAN BECKER (V.O.).",
        "",
        "ROMAN",
        "Skip the Hollywood lawsuit bluff, Mr. Lindgren; both of us know I run twelve folding chairs in Phoenix on four thousand twenty dollars in checking, so I am not pretending to retain a Century City libel firm. I am putting two verified exhibits directly onto Merit Entertainment Bond's pre-broadcast notice file before you sign Errors and Omissions clearance on Episode One of 'The Velvet Trap.' Exhibit A is Rafael Moura's signed October twenty-eighth zero-NDA acknowledgment paired with Mr. Moura's lawful Florida recorded confirmation from March twenty-fourth stating Glass House Pictures' producer scanned that exact sheet onto his iPad before editing out Moura's minute-forty-two 'no NDA' admission to manufacture a hush-money lie at two-fourteen. Exhibit B is certified Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight proving Vanguard Archival sold Glass House those October twenty twenty-three Rio audio boards strictly 'as-is with zero speaker clearances.' Tell Mr. Becker cleanly whether Merit underwrites documented actual-malice editing and uncleared bankruptcy audio. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "sharp_alert_precision -> clinical_surgical_command"}, "Roman bypasses costly defamation litigation by placing actual-malice and bankruptcy proof straight onto Becker's E&O insurer"),
        "",
        "NOLAN BECKER (V.O.)",
        "Hold on, Paul, every line of that trailer falls under fair comment on a public figure already profiled in Pacific Monthly! Moura signed a clean appearance release, and Vanguard Archival warranted our commercial Rio pull in writing!",
        "",
        "Heavy silence hangs three seconds in Burbank as pages flip sharply over Paul Lindgren's line.",
        "",
        "PAUL LINDGREN (V.O.)",
        "Stop talking, Nolan, I am reading line fourteen of Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight AND listening to Ms. Cho's attached thirty-second Florida clip! Your field producer scanned a signed zero-NDA document onto his iPad and you STILL cut out Moura's 'no NDA' line to imply hush money?! That destroys fair-comment defense under New York Times versus Sullivan because you held primary proof of falsity in your own edit bay! "
        + sc("M", "person_or_agent", "npc_paul_lindgren", 50, {"location": "burbank_merit_eo_office", "age": 52, "role": "burbank_eo_completion_bond_clearance_counsel", "emotional": "routine_underwriter_skepticism -> cold_insurer_lockdown", "knowledge_gained": "glass_house_held_zero_nda_scan_before_editing_moura_and_lacks_bankruptcy_audio_releases"}, "Burbank E&O counsel Paul Lindgren confirms documented actual-malice exposure"),
        "",
        "PAUL LINDGREN (V.O.)",
        "Effective immediately, Merit Entertainment Bond places a mandatory E and O Clearance Hold on Episode One of 'The Velvet Trap,' Ms. Cho. Glass House must strip the two-fourteen hush-money narration, restore Mr. Moura's zero-NDA context, and remove uncleared Silver State Rio masters before we certify delivery! "
        + sc("N", "rule_or_effect", "trg_s4_docuseries_source_crossfire", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_merit_eo_hold_froze_moura_hush_money_cut_and_zero_release_rio_masters"}, "Merit E&O clearance hold kills Becker's Moura hush-money edit and zero-release Rio masters, retiring Act I's source-crossfire trap", trigger_id="trg_s4_docuseries_source_crossfire", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"]),
        "",
        "Lindgren disconnects. Becker stays on, voice ice-cold.",
        "",
        "NOLAN BECKER (V.O.)",
        "Clever insurance trick, Halek. You killed Tarek, killed Chicago, cost West Twenty-Third thirty percent of its budget, and just forced twelve minutes of Burbank recuts. Here is what your lawyer forgot about First Amendment broadcast law: public federal hearings require ZERO E and O releases and ZERO bankruptcy clearances! "
        + sc("M", "person_or_agent", "npc_nolan_becker", 50, {"emotional": "smooth_producer_control -> icy_cornered_pivot", "knowledge_gained": "merit_eo_froze_moura_hush_money_cut_pivoting_entire_series_climax_to_live_april_16_ftc_cameras"}, "Becker absorbs the E&O freeze and pivots cleanly to live zero-release federal hearing footage in Washington"),
        "",
        "NOLAN BECKER (V.O.)",
        "My three-million-dollar order didn't die today, Roman; you just moved my climax straight to Constitution Avenue on April sixteenth! Enjoy your coach ticket, because my lenses will be waiting inside that public hearing room.",
    ])
    b218 = {
        "turn_metadata": {
            "beat_id": 218,
            "scene_title": "The Completion Bond",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-04-03T18:15:00Z",
            "in_world_day_label": "Saturday, Apr 3, 2027 - 11:15 AM MST / 2:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 45 minutes",
            "calendar_check": "Advances monotonically +49h45m from Beat 217 (2027-04-01T16:30Z -> 2027-04-03T18:15Z = Sat Apr 3, 11:15 AM MST / 11:15 AM PDT / 2:15 PM EDT).",
            "why_cut_here": "Cuts right as Burbank E&O counsel Paul Lindgren freezes Becker's Moura hush-money edit and zero-release Rio audio (explicitly retiring `trg_s4_docuseries_source_crossfire`), while Becker instantly pivots to live zero-release April 16 FTC hearing-room cameras.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Merit E&O counsel Paul Lindgren to freeze Episode 1's defamatory Moura cut without spending Roman's $4,020 checking on litigation; Becker wants his completion bond released cleanly.",
                    "what_if_they_fail": "Episode 1 locks with the Moura hush-money smear intact before April 16.",
                    "why_now": "Merit Entertainment Bond's Episode 1 clearance sign-off occurs this weekend.",
                },
                "value_charge_flip": "becker_archive_cut: weaponized -> frozen_by_eo_bond_pivoting_to_live_dc",
                "active_opposition_and_clock": "Becker pivoting his entire docuseries climax to zero-release April 16 FTC public hearing cameras + April 7 Rayburn deadline + Brent Gallagher's K Street coalition.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman cannot afford Hollywood defamation litigation, yet insurers refuse actual-malice liability when producers hold scanned proof of falsity. SHOULD: Defeating a clever producer's edited archive doesn't erase him; it drives him onto public federal territory where Ray's no-camera boundary cannot reach.",
            "pressure_and_dilemma": "Roman kills the Moura hush-money lie cleanly for zero dollars, yet directly provokes Becker into aiming accredited streaming lenses squarely at Roman inside the April 16 Washington hearing room.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero overlap with Hannah in Brussels; E&O notice uses strictly Roman's own Oct 28 zero-NDA sheet and public Case 26-BK-11408."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Becker explicitly redirects his streaming climax onto the April 16 Washington FTC rulemaking room."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Ray's roastery stays camera-free, yet Becker exploits zero-release public federal hearing rules on Constitution Avenue."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "EXPLICITLY RETIRED in-scene: Tarek refused (Beat 204), Jonah refused (Beat 200), West 23rd killed $180k (Beat 207), and Merit E&O just froze Moura's hush-money edit and zero-release Rio masters."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Four days remain until Sharon Novak's Wednesday April 7 4:00 PM EDT Rayburn deadline."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Paul Lindgren froze Episode 1 E&O clearance over the Moura hush-money edit and zero-release Case 26-BK-11408 drives", "Becker is pivoting his entire streaming climax straight onto April 16's public FTC hearing room"],
                    "falsely_believes": ["Diane Okafor can simply exclude Becker's streaming crew from the FTC hearing room"],
                    "hides": ["Everything from Hannah in Brussels strictly under firewall"],
                    "must_not_know": ["That FTC Public Affairs must grant neutral First Amendment media-pool credentials to Becker (learned Beat 219)"],
                    "nested_tom": ["Roman heard Becker pivot within two seconds instead of raging, confirming Becker already holds a Washington move."],
                },
                "npc_paul_lindgren": {
                    "knows": ["Glass House Pictures held Moura's zero-NDA scan before cutting minute 42", "Silver State Stage & Tape sold Rio drives with zero speaker clearances"],
                    "falsely_believes": ["Glass House will recut calmly and avoid future liability"],
                    "hides": ["Sharp professional annoyance at Nolan Becker hiding primary clearance risks from his underwriter"],
                    "must_not_know": ["About Brent Gallagher or Sharon Novak's Rayburn inquiry"],
                    "nested_tom": ["Lindgren knows Roman was completely honest about his $4,020 checking balance and still handed Merit an undeniable underwriting liability."],
                },
                "npc_nolan_becker": {
                    "knows": ["His Moura hush-money edit and zero-release Rio audio are frozen by Merit E&O", "Public federal hearings on April 16 require zero E&O appearance releases and his media-pool pass is clearing FTC Public Affairs"],
                    "falsely_believes": ["Putting Roman live opposite Grant Halstead and Brent Gallagher under streaming cameras will force Roman to crack or look theatrical"],
                    "hides": ["Real financial stress absorbing 12 minutes of Burbank recut overtime out of his producer overhead"],
                    "must_not_know": ["That Valeria already uncovered Brent Gallagher's Arizona K Street filing"],
                    "nested_tom": ["Becker knows Roman cannot ban cameras from Constitution Avenue the way Ray Mendoza banned them from Scottsdale."],
                },
            },
            "cause_and_effect": "Beat 211 captured Moura's iPad-scan admission and Beat 217 identified Merit Entertainment Bond -> Because Roman bypasses expensive libel litigation and puts actual-malice proof directly onto Paul Lindgren's E&O desk -> Lindgren freezes Becker's Moura/Rio cut (retiring `trg_s4_docuseries_source_crossfire`), forcing Becker to aim live zero-release media-pool cameras straight at April 16 in Washington.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_paul_lindgren",
                    "obvious_cliche_reaction": "Defends his Hollywood client blindly until threatened with a huge lawsuit.",
                    "original_chosen_reaction": "Cuts Becker off mid-sentence the instant he sees Case 26-BK-11408 and hears Moura's iPad-scan clip, immediately issuing an E&O Clearance Hold strictly to protect Merit Entertainment Bond's balance sheet.",
                    "new_light_reframe": "Showcases grounded real-world entertainment-law physics: E&O insurers are ruthless pragmatists who freeze bad edits in sixty seconds.",
                    "voice_fingerprint_check": "Pure Paul Lindgren ('destroys fair-comment defense under New York Times versus Sullivan', 'mandatory E and O Clearance Hold').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear tactical realism: winning an E&O freeze felt clean for five seconds before Becker proved why every cornered strategist moves onto open ground.",
                    "whole_life_pressure": "Booking April 14-17 Washington economy airfare and hotel out of $4,020 checking; April 7 Rayburn deadline looming.",
                    "sensory_perceptions": {
                        "sight": "Moura's Oct 28 zero-NDA page resting flat beside his ringless hand.",
                        "hearing": "Becker's cold promise before disconnecting.",
                        "touch_and_kinesthetics": "Dry warmth of the Saturday kitchen.",
                        "smell": "Clean cedar soap and faint coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 206 Becker's thin smile across Old Town wrought iron."],
                    "emotions": {"surface_emotion": "clinical_surgical_command", "hidden_underlying_emotion": "braced_anticipation_for_constitution_avenue"},
                    "needs": ["Book economy travel to Washington out of pocket and verify FTC media-pool and opposition witness rules with Diane Okafor"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s218},
        "player_handoff": {
            "active_dilemma": "Merit E&O froze Becker's Moura hush-money edit and retired `trg_s4_docuseries_source_crossfire`, yet Becker just pivoted his entire streaming climax to live April 16 FTC hearing cameras.",
            "prompt": "Book your own economy flight and Arlington room out of pocket Tuesday morning and dial Diane Okafor and Miriam Cho to learn whether FTC Public Affairs approved Becker's gallery pass and whether Brent Gallagher officially joined ICPA's April 16 panel.",
        },
    }
    beats.append((p218, b218))

    # =========================================================================
    # BEAT 219: Economy Fare to Constitution Avenue
    # (Tue Apr 6, 2027, 10:45 AM MST / 1:45 PM EDT / 17:45 UTC - Roman's Phoenix Kitchen -> DC / Manhattan)
    # =========================================================================
    p219 = (
        "Two days, twenty-three hours, and thirty minutes later at Tuesday, April 6, 2027 at 10:45 AM MST (1:45 PM EDT, 17:45 UTC), one day before Sharon Novak's Wednesday Rayburn deadline, I click confirm on a three-hundred-eighty-eight-dollar Phoenix-to-Reagan-National economy round-trip departing April fourteenth alongside three nights at a plain Arlington economy hotel for three hundred forty-two dollars, paying seven hundred thirty dollars cleanly out of pocket so my liquid checking moves honestly from four thousand twenty down to three thousand two hundred ninety dollars with zero government, media, or lobbyist stipends anywhere on my books. "
        "Setting my printed economy receipts beside Valeria's Arizona filing for American Men's Wellness Coalition LLC, I open a formal pre-hearing logistics bridge with FTC Deputy Staff Director Diane Okafor in Washington and Miriam Cho at Chambers Street: "
        "\"Receipt confirmation is sitting in Ms. Cho's compliance folder right now, Director Okafor: three hundred eighty-eight dollars economy airfare into Reagan National plus three hundred forty-two dollars for three nights in Arlington, dropping my checking honestly to three thousand two hundred ninety dollars so nobody on K Street or Capitol Hill can claim anyone subsidized my seat. "
        "Before tomorrow's April seventh Rayburn clock hits four o'clock Eastern, give Miriam and me both unvarnished facts straight from Constitution Avenue: did FTC Public Affairs actually grant Nolan Becker accredited hearing-room camera credentials, and did Grant Halstead just submit Brent Gallagher's newly registered Arizona coalition as ICPA's substitute April sixteenth panelist?\""
    )
    s219 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Printed economy airfare ($388) and Arlington hotel ($342) receipts sit beside Roman's $3,290 checking screen. On video: DIANE OKAFOR in Washington and MIRIAM CHO in Manhattan.",
        "",
        "ROMAN",
        "Receipt confirmation is sitting in Ms. Cho's compliance folder right now, Director Okafor: three hundred eighty-eight dollars economy airfare into Reagan National plus three hundred forty-two dollars for three nights in Arlington, dropping my checking honestly to three thousand two hundred ninety dollars so nobody on K Street or Capitol Hill can claim anyone subsidized my seat. Before tomorrow's April seventh Rayburn clock hits four o'clock Eastern, give Miriam and me both unvarnished facts straight from Constitution Avenue: did FTC Public Affairs actually grant Nolan Becker accredited hearing-room camera credentials, and did Grant Halstead just submit Brent Gallagher's newly registered Arizona coalition as ICPA's substitute April sixteenth panelist? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "clinical_surgical_command -> stoic_self_funded_readiness", "knowledge_gained": "paid_730_economy_dc_airfare_and_arlington_hotel_out_of_pocket_checking_now_3290"}, "Roman pays $388 PHX-DCA economy fare and $342 Arlington hotel out of pocket bringing checking honestly to $3,290"),
        "",
        "Diane Okafor grimaces faintly, sliding two stamped Washington forms into view on her desk camera.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Good move paying every dollar of your own economy travel, Mr. Halek, because Sharon Novak's staff already asked whether our Bureau funded your flight! Now hear both ugly truths on our April sixteenth docket: first, Glass House Pictures holds valid press-federation production credentials, so under neutral First Amendment federal-agency access rules, our Public Affairs desk CANNOT legally exclude Nolan Becker's camera crew from the accredited April sixteenth public-gallery media pool! "
        + sc("N", "rule_or_effect", "trg_s4_eo_cut_and_dc_ambush_trap", 75, {"name": "The April 16 Gallery & Gallagher Ambush", "activation_status": "active", "condition": "Stripped of his Moura hush-money cut by Merit E&O, Nolan Becker secures accredited First Amendment media-pool camera credentials inside the April 16 FTC hearing room while Grant Halstead locks Brent Gallagher ('American Men's Wellness Coalition') onto the 10:30 AM opposition rebuttal slot immediately following Roman and Priya.", "exceptions": ["Arizona AG Docket AZ-CP-27-0419 and NY AG Docket NY-CF-27-0884 (GBL 601 HR voicemail) are already certified public enforcement records", "Strict federal panel decorum bars unsworn stunt interruptions during Roman and Priya's technical testimony"], "hard_invariants": ["Roman never takes lobbyist, media, or federal travel stipends", "Roman never turns federal consumer-protection testimony into personal Strip theater for Becker's lenses"], "intensity_driver": "becker_accredited_gallery_cameras_and_gallagher_1030am_rebuttal_locked_for_april_16", "cooldown_or_timer_hours": 240.0}, "Becker secures accredited FTC media-pool cameras and Halstead locks Brent Gallagher onto the April 16 rebuttal panel", trigger_id="trg_s4_eo_cut_and_dc_ambush_trap", targets=["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"]),
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Second, yes: at nine a.m. Eastern today, ICPA formally substituted Brent Gallagher, Executive Director of the American Men's Wellness Coalition, onto our ten-thirty a.m. April sixteenth opposition rebuttal panel directly behind you and Ms. Subramanian! Halstead certified zero direct ICPA payroll to Gallagher personally, framing him as an independent small-business operator driven out of Brooklyn and Scottsdale by activist regulators! "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 50, {"location": "washington_dc_kstreet_prep_suite", "emotional": "ruthless_self_preserving_severance -> polished_beltway_rebrand", "social_relational": "locked_onto_april_16_ftc_rebuttal_panel_as_american_mens_wellness_coalition_director"}, "Brent Gallagher rebrands cleanly onto the April 16 FTC opposition panel via Grant Halstead"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Smart and shameless! Gallagher puts on a clean navy suit, calls Clause Nine-B 'Jonah Beckwith's mistake,' and paints Roman as a bitter competitor trying to regulate rivals out of business, right while Nolan Becker films Roman's reaction live from the media gallery! Fortunately, Valeria's Arizona registry shows Gallagher's brand-new LLC lists Halstead's exact K Street correspondence suite, AND both Arizona Docket A-Z-C-P-twenty-seven-zero-four-one-nine and Trevor O'Malley's New York General Business Law Six-Oh-One voicemail are ALREADY certified public enforcement records!",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Upload those certified New York and Arizona enforcement orders onto our supplemental public appendix before Friday noon, Miriam; I cannot block Gallagher's seat, yet our commissioners WILL read every certified page before he touches a microphone! Meanwhile, tomorrow at four p.m. Eastern we submit our clean FTC staff vetting logs to Sharon Novak's Rayburn office, so keep every personal line spotless.",
    ])
    b219 = {
        "turn_metadata": {
            "beat_id": 219,
            "scene_title": "Economy Fare to Constitution Avenue",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-04-06T17:45:00Z",
            "in_world_day_label": "Tuesday, Apr 6, 2027 - 10:45 AM MST / 1:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 23 hours 30 minutes",
            "calendar_check": "Advances monotonically +71h30m from Beat 218 (2027-04-03T18:15Z -> 2027-04-06T17:45Z = Tue Apr 6, 10:45 AM MST / 1:45 PM EDT).",
            "why_cut_here": "Cuts right after Roman pays $730 out of pocket ($4,020 -> $3,290) and Diane Okafor confirms both halves of newly planted `trg_s4_eo_cut_and_dc_ambush_trap`: Becker's accredited FTC media-pool gallery pass and Brent Gallagher's 10:30 AM April 16 opposition rebuttal seat.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clear eyes on April 16's Washington ambush without taking a dime of outside travel money; Diane wants certified public NY/AZ enforcement records before Brent Gallagher claims small-business victimhood.",
                    "what_if_they_fail": "Gallagher steals the April 16 narrative in front of Becker's accredited cameras while painting Roman as a bitter local rival.",
                    "why_now": "Twenty-four hours before April 7's Rayburn deadline and ten days before April 16.",
                },
                "value_charge_flip": "dc_hearing_safety: insulated -> live_camera_and_gallagher_ambush",
                "active_opposition_and_clock": "Becker's accredited FTC media-pool pass + Brent Gallagher's 10:30 AM April 16 opposition seat + tomorrow's 4:00 PM EDT Rayburn deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Neutral First Amendment agency rules mean Roman cannot exclude Becker's cameras or Gallagher's coalition from Constitution Avenue the way Ray Mendoza locked them off Scottsdale brick. SHOULD: Self-funded economy receipts and certified NY/AZ enforcement records anchor truth without playing to the camera.",
            "pressure_and_dilemma": "Paying $730 out of pocket trims Roman's modest checking down to $3,290, yet accepting any stipend would hand Sharon Novak and Becker an instant conflict smear.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero mention of Gallagher or Becker's pool pass crosses to Hannah ahead of tomorrow's April 7 Rayburn deadline."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Brent Gallagher formally takes ICPA's 10:30 AM opposition rebuttal slot on April 16."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker bypasses E&O release barriers cleanly by winning accredited FTC public-gallery pool credentials."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Diane submits FTC vetting logs tomorrow at 4:00 PM EDT alongside Pacific Monthly's Rayburn response."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Newly planted Season 4 Act II trigger locks Becker's accredited cameras directly beside Halstead and Gallagher's 10:30 AM rebuttal ambush."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,290 after paying $388 PHX-DCA airfare + $342 3-night Arlington hotel out of pocket", "Becker holds accredited FTC media-pool gallery credentials", "Brent Gallagher holds the 10:30 AM April 16 opposition rebuttal slot"],
                    "falsely_believes": ["Certified NY/AZ enforcement records alone will leave Gallagher with zero new tricks on April 16"],
                    "hides": ["Everything from Hannah strictly under firewall"],
                    "must_not_know": ["That Brent Gallagher is quietly recruiting a surprise Scottsdale ex-Meridian member who never signed an NDA (revealed by Tarek in Beat 224)"],
                    "nested_tom": ["Roman understands why Diane Okafor couldn't bar Becker legally and appreciates her asking immediately for certified NY/AZ orders."],
                },
                "npc_diane_okafor": {
                    "knows": ["Roman self-funded his entire Washington economy travel", "Becker's media-pool pass cannot be denied under neutral agency rules", "Brent Gallagher was substituted onto the 10:30 AM rebuttal slot"],
                    "falsely_believes": ["Submitting clean FTC staff vetting logs tomorrow at 4:00 PM EDT will satisfy Sharon Novak completely"],
                    "hides": ["Genuine frustration at watching a civilly enjoined wellness operator rebrand onto her federal docket"],
                    "must_not_know": ["What Claire and Arthur Glick are submitting from West 23rd Street tomorrow"],
                    "nested_tom": ["Diane respects Roman's strict financial hygiene paying economy fare out of his own pocket."],
                },
            },
            "cause_and_effect": "Beat 218 froze Becker's Burbank E&O bond and Beat 217 unmasked Gallagher's Arizona/K Street LLC -> Because neutral federal rules grant Becker gallery cameras and ICPA locks Gallagher onto the 10:30 AM rebuttal slot -> `trg_s4_eo_cut_and_dc_ambush_trap` arms April 16 as Roman self-funds economy travel down to $3,290.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Angrily bans Becker's cameras and throws Gallagher off the hearing list by fiat.",
                    "original_chosen_reaction": "Explains calmly why neutral First Amendment public-agency rules forbid banning accredited press pools or lawful public-comment panelists, and instead asks Miriam to enter certified NY/AZ enforcement records onto the commissioners' appendix before Friday.",
                    "new_light_reframe": "Maintains authentic federal administrative-law realism instead of hero-bureaucrat wish fulfillment.",
                    "voice_fingerprint_check": "Pure Diane Okafor ('under neutral First Amendment federal-agency access rules', 'our commissioners WILL read every certified page').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride seeing $3,290 on his bank screen: modest, unbought, zero strings attached anywhere between Phoenix and Constitution Avenue.",
                    "whole_life_pressure": "Tomorrow's 4:00 PM EDT Rayburn deadline; prepping Tuesday/Saturday Scottsdale rooms with Marcus before flying east April 14.",
                    "sensory_perceptions": {
                        "sight": "Crisp airline and hotel confirmation PDFs beside $3,290 checking balance.",
                        "hearing": "Diane Okafor's crisp federal candor over speakers.",
                        "touch_and_kinesthetics": "Warm morning sun through kitchen blinds.",
                        "smell": "Clean coffee.",
                        "taste": "Plain dark roast.",
                    },
                    "triggered_memories": ["Beat 41 booking a $240 SFO-PHX economy ticket out of his own thin checking account."],
                    "emotions": {"surface_emotion": "stoic_self_funded_readiness", "hidden_underlying_emotion": "quiet_certainty_that_truth_needs_no_stipend"},
                    "needs": ["Hear tomorrow's April 7 Rayburn outcome on West 23rd's recorded bridge and check in with Sunnyvale"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s219},
        "player_handoff": {
            "active_dilemma": "You are booked on self-funded economy travel ($3,290 checking) into an April 16 hearing room containing Nolan Becker's accredited cameras and Brent Gallagher's 10:30 AM rebuttal; tomorrow at 4:00 PM EDT Sharon Novak's Rayburn deadline hits West 23rd Street.",
            "prompt": "Dial into Wednesday afternoon's post-deadline recorded bridge with West 23rd Street and check in with Sunnyvale to learn whether Arthur's First Amendment shield held against Sharon Novak and how Seattle reacted to Priya's APA victory.",
        },
    }
    beats.append((p219, b219))

    # =========================================================================
    # BEAT 220: Four O'Clock at Rayburn
    # (Wed Apr 7, 2027, 1:15 PM MST / 4:15 PM EDT / 1:15 PM PDT / 10:15 PM CEST / 20:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p220 = (
        "Twenty-six hours and thirty minutes later at Wednesday, April 7, 2027 at 1:15 PM MST (4:15 PM EDT in New York and Washington, 1:15 PM PDT in Sunnyvale, 10:15 PM CEST in Brussels, 20:15 UTC), fifteen minutes after Sharon Novak's four o'clock Rayburn oversight deadline expired, I sit alone in Ray Mendoza's back studio room beside twelve neatly stacked chairs taking two crisp back-to-back calls. "
        "First on Arthur Glick's formal recorded Pacific Monthly ethics bridge sit Claire Bennett, General Counsel Arthur Glick, and Hannah Cole dialing from Brussels ahead of Saturday's April tenth EU Digital Services Act briefing; right behind them on call waiting sit Priya Subramanian, Maya, and Dennis in Sunnyvale. "
        "Keeping my two calls hermetically separated so zero cross-bleed touches West Twenty-Third's compliance tape, I open straight with Manhattan and Brussels first: "
        "\"Four-fifteen Eastern on your recorded bridge, Arthur, Claire, Hannah, alone in Ray's back room with zero FTC counsel details crossing this wire. "
        "Sharon Novak's four o'clock Rayburn deadline just passed. "
        "Give me West Twenty-Third Street's exact outcome straight: did Arthur's stamped March nineteenth travel certificate hold off a Congressional subpoena vote without surrendering a single line of Hannah's notebooks, and what new string did Sharon Novak leave dangling over April sixteenth?\""
    )
    s220 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EARLY AFTERNOON",
        "",
        "Afternoon sun crosses twelve stacked chairs. Roman speaks on recorded speakerphone with ARTHUR GLICK (V.O.), CLAIRE BENNETT (V.O.), and HANNAH (V.O.) from Brussels.",
        "",
        "ROMAN",
        "Four-fifteen Eastern on your recorded bridge, Arthur, Claire, Hannah, alone in Ray's back room with zero FTC counsel details crossing this wire. Sharon Novak's four o'clock Rayburn deadline just passed. Give me West Twenty-Third Street's exact outcome straight: did Arthur's stamped March nineteenth travel certificate hold off a Congressional subpoena vote without surrendering a single line of Hannah's notebooks, and what new string did Sharon Novak leave dangling over April sixteenth? "
        + sc("W", "person_or_agent", "pc_roman", 10, {"location": "scottsdale_roastery_studio", "emotional": "stoic_self_funded_readiness -> tense_focused_attention"}, "Roman checks in strictly on Arthur Glick's recorded ethics bridge 15 minutes after the Rayburn deadline"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Zero notebooks, zero reporter emails, and zero confidential sources left West Twenty-Third Street, Mr. Halek. At three-forty Eastern I delivered strictly my stamped, contemporaneous March nineteenth through twenty-fifth firewall compliance certificate paired with our public transparency policy, arriving ten minutes after Diane Okafor delivered clean FTC vetting logs showing zero improper press coordination. Without Becker's Sky Harbor conspiracy surviving daylight, Sharon Novak lacked subcommittee votes to issue a compulsory press subpoena today! "
        + sc("M", "person_or_agent", "npc_claire", 25, {"emotional": "flinty_siege_resolve -> dry_relieved_command", "knowledge_gained": "arthur_stamped_firewall_log_defeated_april_7_subpoena_vote_yet_novak_placed_row_one_observer"}, "Arthur Glick's stamped travel log blocks Sharon Novak's compulsory subpoena vote on April 7"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Hold the victory lap, Roman, because Novak did NOT pack up her briefcase! Ten minutes ago she notified both Arthur and Diane Okafor that House Commerce minority-oversight staff is formally taking a Row One observer seat inside the FTC hearing room April sixteenth, AND warned that any unlogged contact between you and Hannah in Washington revives compulsory process immediately! Our corporate parent backed off for now, yet the microscope stays hot.",
        "",
        "HANNAH (V.O.)",
        "Good, let Sharon Novak sit in Row One and watch an unbought reporter work! Arthur already stamped our strictly off-docket Wednesday evening April fourteenth Arlington personal visit onto our disclosure log in advance so Novak has zero ambush left! Finishing Brussels Saturday, landing Dulles Tuesday; keep your line clean until then, Mr. Halek. "
        + sc("N", "rule_or_effect", "trg_s4_hill_oversight_subpoena_clock", 50, {"activation_status": "firing", "intensity_level": "april_7_subpoena_vote_blocked_novak_takes_row_one_observer_seat_for_april_16"}, "April 7 subpoena vote blocked; Sharon Novak shifts to Row One April 16 oversight surveillance", trigger_id="trg_s4_hill_oversight_subpoena_clock", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"]),
        "",
        "West 23rd's recorded bridge clicks off cleanly. Roman waits ten seconds, then picks up Sunnyvale: PRIYA SUBRAMANIAN (V.O.) and MAYA (V.O.).",
        "",
        "PRIYA SUBRAMANIAN (V.O.)",
        "Quick grounded update before you pack for Washington, Roman, zero fairy tales: the engineering VP at that clean Seattle acoustics startup just read Diane Okafor's public order denying Grant Halstead's APA strike alongside Judge Takahashi's spoliation ruling. They did NOT hand me an offer today, their general counsel is still cautious, yet they formally emailed reopening my final technical panel ONLY after April sixteenth wraps cleanly! "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "relieved_steely_focus -> cautious_earned_hope", "knowledge_gained": "seattle_acoustics_startup_agreed_to_reopen_final_panel_strictly_after_april_16_clears"}, "Priya's chilled Seattle startup prospect conditionally reopens post-April 16 without any fairy-tale windfall"),
        "",
        "MAYA (V.O.)",
        "Two April retainers cleared on time too, Roman, so our shop is breathing steady even with my January fifteen-grand scar. Priya flies economy into Dulles April fifteenth beside Miriam Cho; see you both on the other side of Constitution Avenue!",
    ])
    b220 = {
        "turn_metadata": {
            "beat_id": 220,
            "scene_title": "Four O'Clock at Rayburn",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-04-07T20:15:00Z",
            "in_world_day_label": "Wednesday, Apr 7, 2027 - 1:15 PM MST / 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 30 minutes",
            "calendar_check": "Advances monotonically +26h30m from Beat 219 (2027-04-06T17:45Z -> 2027-04-07T20:15Z = Wed Apr 7, 1:15 PM MST / 4:15 PM EDT / 1:15 PM PDT / 10:15 PM CEST).",
            "why_cut_here": "Cuts right after Arthur Glick's stamped firewall log blocks Sharon Novak's April 7 subpoena vote (shifting Novak into Row One on April 16 and clearing the pre-logged April 14 Arlington reunion), while Priya gets a grounded, conditional Seattle interview reopening strictly after April 16.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "West 23rd wants to defeat Novak's compulsory subpoena vote without surrendering notebooks; Priya wants clean standing to rebuild her career without magic windfalls.",
                    "what_if_they_fail": "Congress subpoenas Hannah's notebooks and Seattle keeps Priya permanently frozen out.",
                    "why_now": "Sharon Novak's April 7 4:00 PM EDT Rayburn deadline just expired.",
                },
                "value_charge_flip": "rayburn_subpoena_threat: imminent_vote -> stalled_into_live_april_16_surveillance",
                "active_opposition_and_clock": "Sharon Novak's Row One observer seat on April 16 + conditional post-April-16 Seattle reopening for Priya + 7 days until Roman lands in Washington.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clean contemporaneous records stop a Congressional subpoena vote without ending Hill surveillance, and real career recovery moves slowly behind institutional caution. SHOULD: Steady discipline holds every wall upright heading into Washington.",
            "pressure_and_dilemma": "One unlogged misstep in Washington revives Novak's subpoena vote AND ruins Priya's conditional Seattle reopening if April 16 explodes into partisan theater.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Arthur's stamped March 19-25 log proved the pact's real institutional strength; Wednesday April 14 Arlington personal visit is pre-logged cleanly in ink."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Priya's Seattle job reopening hinges directly on April 16 closing cleanly under federal rules."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's Sky Harbor frame failed to buy Novak a subpoena vote, leaving Becker's April 16 gallery cameras as his main play."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Subpoena vote blocked April 7, yet Sharon Novak locks a Row One observer seat for April 16 with instant revival threat on any unlogged contact."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Miriam's certified NY/AZ enforcement appendix uploads ahead of April 16 while Gallagher preps his rebuttal."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Arthur's stamped log blocked Novak's April 7 subpoena vote without surrendering notebooks", "Novak took a Row One observer seat for April 16", "Arthur pre-logged Wednesday April 14 Arlington personal evening cleanly", "Priya's Seattle acoustics startup agreed to reopen her panel strictly after April 16 clears"],
                    "falsely_believes": ["Novak won't ask to meet Roman personally before Friday's gavel"],
                    "hides": ["Everything from Sunnyvale strictly off West 23rd's recorded call"],
                    "must_not_know": ["That Sharon Novak will request a Thursday 11:00 AM pre-panel Rayburn corridor check with Roman and Miriam (Beat 222-223)"],
                    "nested_tom": ["Roman is deeply relieved Priya earned a realistic, non-magical path back into clean engineering."],
                },
                "npc_hannah": {
                    "knows": ["Novak's April 7 subpoena vote failed and corporate backed off for now", "Arthur pre-logged Wednesday April 14 Arlington personal evening", "She wraps Brussels Saturday April 10 and lands Dulles Tuesday April 13"],
                    "falsely_believes": ["Her Thursday morning DC bureau arrival will be routine before Friday's panel"],
                    "hides": ["Genuine excitement for Wednesday night April 14 after 22 days apart"],
                    "must_not_know": ["About Priya's conditional Seattle reopening or Brent Gallagher's April 16 opposition seat until public FTC notice drops"],
                    "nested_tom": ["Hannah trusts Arthur's pre-logged April 14 sheet completely."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Seattle startup VP conditionally reopened her final panel strictly after April 16 concludes cleanly", "Maya's April retainers cleared on time", "She flies economy into Dulles April 15 beside Miriam Cho"],
                    "falsely_believes": ["April 16 will remain a straightforward technical Q&A"],
                    "hides": ["Quiet hope that her six-month Valley blacklist might finally crack"],
                    "must_not_know": ["About Hannah's Brussels trip or Sharon Novak's Rayburn letter to West 23rd"],
                    "nested_tom": ["Priya knows Maya won't resent her if Seattle works out after April 16."],
                },
            },
            "cause_and_effect": "Arthur Glick submitted his contemporaneous March 19-25 firewall log and Diane Okafor submitted clean FTC vetting logs -> Because Becker's Sky Harbor conspiracy collapses on daylight paper, Sharon Novak lacks subpoena votes April 7 and shifts to Row One April 16 oversight, while Diane's APA denial lets Priya's Seattle startup conditionally reopen post-April 16 -> Both coasts converge toward Washington next week.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Announces she just got hired at triple salary by a rival tech giant.",
                    "original_chosen_reaction": "Emphasizes 'zero fairy tales': Seattle's general counsel is still cautious, offered no contract today, and only agreed to reopen her final panel AFTER April 16 closes cleanly.",
                    "new_light_reframe": "Preserves grounded institutional realism and raises Priya's personal stakes inside the April 16 hearing room.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('Quick grounded update', 'zero fairy tales', 'their general counsel is still cautious').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Steady breath loosening across his shoulders: both Hannah's notebooks and Priya's engineering future survived Act II's sharpest traps without a single dishonest shortcut.",
                    "whole_life_pressure": "Seven days until his April 14 economy flight to Reagan National ($3,290 checking); prepping Marcus to carry Scottsdale solo.",
                    "sensory_perceptions": {
                        "sight": "Twelve stacked chairs catching afternoon light through Ray's alley window.",
                        "hearing": "Click of West 23rd disconnecting; Priya's dry, cautious relief from Sunnyvale.",
                        "touch_and_kinesthetics": "Warm steel chair rail beside his knee.",
                        "smell": "Guatemalan coffee chaff.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 198 Priya quietly setting down her soldering iron when Seattle paused her interview."],
                    "emotions": {"surface_emotion": "tense_focused_attention", "hidden_underlying_emotion": "deep_grounded_relief_and_anticipation_for_april_14"},
                    "needs": ["Hold Scottsdale steady for one final week before flying economy to Washington April 14"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s220},
        "player_handoff": {
            "active_dilemma": "Sharon Novak's April 7 subpoena vote failed, shifting her to Row One on April 16, Arthur pre-logged your Wednesday April 14 Arlington evening cleanly, and Priya's Seattle panel conditionally reopened post-April 16.",
            "prompt": "Fast-forward seven days to Wednesday night, April 14 inside your plain $114/night Arlington economy hotel room across the Potomac as Hannah arrives off her brutal solo Brussels sprint for one pre-logged off-docket night before Washington's final forty-eight hours begin.",
        },
    }
    beats.append((p220, b220))

    return beats


def _build_beats_221_224() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 221: Across the River from Constitution Avenue
    # (Wed Apr 14, 2027, 9:40 PM EDT / 6:40 PM MST / 2027-04-15T01:40:00Z - Arlington Economy Hotel Room)
    # =========================================================================
    p221 = (
        "Seven days, five hours, and twenty-five minutes later at Wednesday, April 14, 2027 at 9:40 PM EDT (6:40 PM MST, Thursday 01:40 UTC), rain mists the pale brick courtyard outside my plain one-hundred-fourteen-dollar-a-night Arlington economy hotel room across the Potomac from Constitution Avenue, twenty-two days since sunrise at Sky Harbor Terminal Four. "
        "My self-funded economy duffel rests beside the closet and Hannah's rain-damp coat hangs over the wooden chair, while both of our phones sit powered completely dark inside the desk drawer under Arthur Glick's pre-logged off-docket disclosure sheet so Sharon Novak's Rayburn oversight wall stays spotless to the second. "
        "Zero notebooks, zero Brussels briefs, and zero talk of Washington sit inside this room, only low amber bedside lamplight warming plain white linen as I step within arm's reach, lift the dark wool sweater gently over Hannah's shoulders onto the chair, and settle both warm palms steady along her waist while my lips trace slow warmth down the soft curve of her neck and collarbone, speaking low against her skin: "
        "\"Twenty-two days across nine time zones, three hundred eighty-eight dollars in economy airfare, and Arthur's disclosure log stamped clean in ink so nobody on Capitol Hill owns one minute of tonight, Hannah. "
        "Both phones stay dead in that drawer until morning, you carried Brussels solo without blinking once, and right now there is zero glass wall and zero clock between us. "
        "Let every train schedule and every hearing room fall off the edge of the river tonight, stay slow inside my hands, and let me hold you all night without rushing past a single breath.\""
    )
    s221 = "\n".join([
        "INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - NIGHT",
        "",
        "Amber lamplight warms cotton linen as Roman eases HANNAH's sweater aside, palms steady at her waist, lips brushing her throat.",
        "",
        "ROMAN",
        "Twenty-two days across nine time zones, three hundred eighty-eight dollars in economy airfare, and Arthur's disclosure log stamped clean in ink so nobody on Capitol Hill owns one minute of tonight, Hannah. Both phones stay dead in that drawer until morning, you carried Brussels solo without blinking once, and right now there is zero glass wall and zero clock between us. Let every train schedule and every hearing room fall off the edge of the river tonight, stay slow inside my hands, and let me hold you all night without rushing past a single breath. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "arlington_economy_hotel_room", "emotional": "tense_focused_attention -> unhurried_present_tenderness"}, "Roman arrives in Arlington on self-funded economy travel and meets Hannah cleanly off-docket"),
        "",
        "Hannah turns smoothly, kissing him deeply.",
        "",
        "HANNAH",
        "Twenty-two days of economy rail cars, cold Belgian cheese bread, and smiling calmly past House Commerce letters, Halek, so stop giving speeches about airfare and kiss me again right there along my jawline. God, do you have any idea how fast three weeks of tension melt straight out of my shoulders the second your palms settle warm along my ribs and waist? Stay slow with me tonight; I waited across an ocean to feel your hands stop holding back. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "arlington_economy_hotel_room", "emotional": "cleared_warm_resolve -> unhurried_sensual_closeness"}, "Hannah sheds three weeks of solo Brussels and Washington strain in unhurried physical closeness"),
        "",
        "His lips trace her throat and collarbone; her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm right against my skin and do not hurry past a single inch of this. Your fingertips caressing slow down my spine, soft cotton warm around us while spring rain taps the Arlington glass, zero press badge on my coat and zero lobbyists anywhere across that river. Remember that tiny Brussels room where I told you I missed the quiet weight of your hands? Keep them right where they are and stay close against me.",
        "",
        "She eases him onto pillows and clicks the lamp dark.",
        "",
        "HANNAH",
        "Tomorrow brings Washington, Sharon Novak, and whatever April sixteenth throws at both of us. Tonight belongs strictly to two unbought adults choosing this wide awake in a plain Virginia room with nothing borrowed and nothing performed. Hold me right here until river fog hits the window. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "pre_logged_arlington_reunion_held_cleanly_zero_firewall_breach"}, "Bi-coastal Daylight Pact holds intact through their pre-logged Arlington reunion ahead of April 16"),
        "",
        "FADE TO BLACK.",
    ])
    b221 = {
        "turn_metadata": {
            "beat_id": 221,
            "scene_title": "Across the River from Constitution Avenue",
            "location_id": "arlington_economy_hotel_room",
            "in_world_timestamp": "2027-04-15T01:40:00Z",
            "in_world_day_label": "Wednesday, Apr 14, 2027 - 9:40 PM EDT / 6:40 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "7 days 5 hours 25 minutes",
            "calendar_check": "Advances monotonically +7d5h25m from Beat 220 (2027-04-07T20:15Z -> 2027-04-15T01:40Z = Wed Apr 14, 9:40 PM EDT / 6:40 PM MST).",
            "why_cut_here": "Balances 50% non-graphic soft-erotic adult prose with a crisp HBO fade-to-black right as the lamp clicks dark, cutting cleanly to Thursday morning's Potomac fog aftermath.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both Roman and Hannah want one completely unhurried, pre-logged night of real closeness after 22 brutal days apart across Phoenix, DC, and Brussels.",
                    "what_if_they_fail": "They enter April 16's Washington storm stretched thin and brittle after three weeks apart.",
                    "why_now": "Both arrived in the DC metro area within 24 hours of each other, 35 hours before Friday's 9:00 AM FTC gavel.",
                },
                "value_charge_flip": "transatlantic_exhaustion: heavy -> restored_in_chosen_closeness",
                "active_opposition_and_clock": "Thirty-five hours until Friday April 16 9:00 AM EDT FTC panel + Sharon Novak's Row One oversight microscope + Arthur's pre-logged disclosure boundary.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three weeks of solo economy travel, Congressional oversight, and E&O battles weigh heavily on both adults. SHOULD: Chosen, unperformed human intimacy in a plain room outweighs every velvet lounge and streaming lens.",
            "pressure_and_dilemma": "Both phones must stay completely dark and zero Washington work can cross the door, preserving Arthur Glick's pre-logged shield before dawn.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Pre-logged strictly off-docket in ink with Arthur Glick; zero work details enter the Arlington room."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Locked out behind the deadbolt until sunrise."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Zero cameras, zero performance inside a plain $114 Arlington room."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Neutralized cleanly tonight by Arthur Glick's pre-logged April 14 personal disclosure sheet."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Waits across the Potomac for Thursday and Friday."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Arthur pre-logged tonight's Arlington stay cleanly", "Hannah survived her solo Brussels DSA sprint and landed at Dulles Tuesday", "Checking sits at $3,290"],
                    "falsely_believes": ["Thursday morning will be a quiet prep day with Miriam and Priya before Friday's gavel"],
                    "hides": ["Everything about Becker's gallery pass and Brent Gallagher's 10:30 AM panel strictly off Hannah's room"],
                    "must_not_know": ["That Sharon Novak will summon him to a Thursday 11:00 AM Rayburn corridor check"],
                    "nested_tom": ["Roman feels twenty-two days of Atlantic miles vanish completely under Hannah's calm hands."],
                },
                "npc_hannah": {
                    "knows": ["Her Brussels DSA dossier is filed with Claire and Arthur for Friday morning embargoed release", "Arthur stamped tonight's Arlington stay in writing"],
                    "falsely_believes": ["Roman has a light prep Thursday before Friday 9:00 AM"],
                    "hides": ["Her embargoed 8:30 AM Friday publication time strictly inside her DC bureau wall"],
                    "must_not_know": ["About Roman's Burbank E&O freeze or Brent Gallagher's Arizona K Street filing until public FTC rosters post"],
                    "nested_tom": ["Hannah knows Roman keeping both phones dark in the drawer is the quietest proof of who he actually is."],
                },
            },
            "cause_and_effect": "Beat 216 cleared transatlantic strain and Beat 220 cleared Arthur's pre-logged April 14 Arlington disclosure -> Because both adults honor every firewall line while refusing to let distance turn them polite -> They claim one deeply restorative, unhurried night across the river before Washington's final 36-hour sprint.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Turns overly sentimental or talks anxiously about Friday's hearing in bed.",
                    "original_chosen_reaction": "Teases him warmly about airfare speeches after 22 days of economy rail and cold Belgian cheese bread, draws him close in unhurried sensual warmth, and clicks the brass lamp dark.",
                    "new_light_reframe": "Balances genuine physical longing with Hannah's sharp, grounded voice and zero melodrama.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('economy rail cars, cold Belgian cheese bread', 'two unbought adults choosing this wide awake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete stillness and warmth; zero performance, zero Strip residue, fully present across the Potomac.",
                    "whole_life_pressure": "Friday 9:00 AM FTC panel 35 hours away; $3,290 checking ledger.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight across cotton pillows and Hannah's steady dark eyes inches away.",
                        "hearing": "Soft Virginia rain against window glass; brass lamp switch clicking dark.",
                        "touch_and_kinesthetics": "Warm palms beneath his collar, soft warmth along her waist, throat, and collarbone.",
                        "smell": "Rain-damp wool, warm skin, clean hotel cotton.",
                        "taste": "Unhurried warm kiss.",
                    },
                    "triggered_memories": ["Beat 190 Phoenix bedroom; Beat 216 Hannah saying she missed the quiet weight of his hands."],
                    "emotions": {"surface_emotion": "unhurried_present_tenderness", "hidden_underlying_emotion": "deep_steady_anchor_before_washington"},
                    "needs": ["Hold Hannah completely off the clock until morning"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Three weeks of solo transatlantic tension finally releasing inside unhurried touch.",
                    "whole_life_pressure": "7:30 AM Metro commute to West 23rd's DC bureau desk tomorrow; Friday 8:30 AM embargoed dispatch.",
                    "sensory_perceptions": {
                        "sight": "Soft amber shadow across Roman's collar and jawline.",
                        "hearing": "Quiet breath near her ear and spring rain outside.",
                        "touch_and_kinesthetics": "Roman's steady palms warm along her ribs, waist, and spine; lips slow along her throat and collarbone.",
                        "smell": "Cedar soap and warm skin.",
                        "taste": "Warm lingering kiss.",
                    },
                    "triggered_memories": ["Beat 169 Greenpoint snow; Beat 202 Phoenix night after raw friction."],
                    "emotions": {"surface_emotion": "unhurried_sensual_closeness", "hidden_underlying_emotion": "quiet_certainty_crossing_any_distance"},
                    "needs": ["Switch off the lamp and claim tonight completely before sunrise"],
                    "intentions": "Leave Washington outside the deadbolt until dawn.",
                    "internal_monologue": "Twenty-two days across an ocean, and one touch of his hands still quiets the whole city.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s221},
        "player_handoff": {
            "active_dilemma": "One restored, spotless off-docket night across the Potomac precedes Washington's final twenty-four hours.",
            "prompt": "Fade in Thursday morning as Hannah heads cleanly to the Metro before either phone powers on, and check your incoming Scottsdale, Dulles, and Capitol Hill alerts.",
        },
    }
    beats.append((p221, b221))

    # =========================================================================
    # BEAT 222: Aftermath: Fog Over the Potomac
    # (Thu Apr 15, 2027, 7:30 AM EDT / 4:30 AM MST / 11:30 UTC - Arlington Economy Hotel Room)
    # =========================================================================
    p222 = (
        "Nine hours and fifty minutes later at Thursday, April 15, 2027 at 7:30 AM EDT (4:30 AM MST in Arizona, 11:30 UTC), pale silver river fog drifts past the narrow window blinds of my Arlington economy room. "
        "Hannah already stands cleanly buttoned into her dark wool coat by the doorway with her canvas press satchel over her shoulder before either phone powers on, honoring Arthur Glick's log to the exact minute. "
        "After the deadbolt latches cleanly behind her and she heads down toward the Rosslyn Metro, I switch my phone back on beside my tabbed April sixteenth federal binder, see Priya Subramanian's text confirming she just landed at Dulles beside Miriam Cho on economy fare, see Marcus's steady Scottsdale text confirming all twelve chairs ran full Tuesday night, and catch Diane Okafor's urgent morning alert requesting my presence at eleven a.m. outside the Rayburn House Office Building. "
        "Dialing Miriam Cho straight on speaker while lacing my dark dress shoes, I cut straight to the Capitol Hill curveball: "
        "\"Room is completely empty, Miriam, Hannah caught the Rosslyn Metro five minutes ago before either phone turned on, so Arthur's log stays spotless. "
        "Marcus confirmed all twelve Scottsdale chairs ran solid Tuesday night without me, and I saw Priya's text from Dulles. "
        "Now read me Diane Okafor's seven-twenty text twice so I don't walk onto Independence Avenue blind: why is House Commerce Chief Oversight Counsel Sharon Novak requesting an eleven a.m. pre-panel corridor check in Rayburn twenty-two hours before tomorrow's FTC gavel, and who else did Diane warn is already sitting in that hallway?\""
    )
    s222 = "\n".join([
        "FADE IN:",
        "",
        "INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - MORNING",
        "",
        "Gray Potomac fog softens beige curtains. HANNAH buttons her dark coat at the door, touching two warm fingers to Roman's ringless wrist before latching the lock.",
        "",
        "HANNAH",
        "Last night stays right where it belongs, Halek, zero clouds and zero marks on Arthur's disclosure sheet. My phone stays dark until I hit the Rosslyn Metro, and I am filing my final Brussels-Washington draft from our DC bureau desk before noon. See you strictly from the press bench at nine tomorrow morning. "
        + sc("W", "person_or_agent", "npc_hannah", 10, {"location": "rosslyn_metro_to_dc_bureau", "emotional": "unhurried_sensual_closeness -> crisp_morning_command"}, "Hannah exits cleanly before phones power on preserving spotless firewall compliance"),
        "",
        "The latch clicks shut. Roman powers his phone on, scanning texts from MARCUS and PRIYA before MIRIAM CHO (V.O.) answers crisp on speaker.",
        "",
        "ROMAN",
        "Room is completely empty, Miriam, Hannah caught the Rosslyn Metro five minutes ago before either phone turned on, so Arthur's log stays spotless. Marcus confirmed all twelve Scottsdale chairs ran solid Tuesday night without me, and I saw Priya's text from Dulles. Now read me Diane Okafor's seven-twenty text twice so I don't walk onto Independence Avenue blind: why is House Commerce Chief Oversight Counsel Sharon Novak requesting an eleven a.m. pre-panel corridor check in Rayburn twenty-two hours before tomorrow's FTC gavel, and who else did Diane warn is already sitting in that hallway? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "arlington_economy_hotel_room", "emotional": "unhurried_present_tenderness -> sharp_washington_readiness"}, "Roman shifts cleanly into Thursday Capitol Hill prep once Hannah departs"),
        "",
        "MIRIAM CHO (V.O.)",
        "Priya is beside me in a cab heading from Dulles to our modest Foggy Bottom inn right now, Roman; she is steady, well-rested, and carrying zero corporate stipends. Now hear Sharon Novak's eleven a.m. Rayburn move clearly: because Arthur Glick blocked Novak's subpoena vote on April seventh, Novak sent a formal courtesy invitation asking you and your counsel for a twenty-minute pre-panel procedural verification inside the Rayburn House Office Building! "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"location": "dc_cab_from_dulles", "emotional": "surgical_breakthrough -> razor_capitol_alertness", "knowledge_gained": "novak_scheduled_11am_rayburn_pre_panel_check_adjacent_to_halstead_and_gallagher"}, "Miriam briefs Roman on Sharon Novak's 11 AM Rayburn corridor check"),
        "",
        "PRIYA SUBRAMANIAN (V.O.)",
        "And listen to the second half of Diane Okafor's warning, Roman: Novak scheduled our courtesy check in the exact Rayburn corridor outside Subcommittee Room Twenty-One-Twenty-Three right after Grant Halstead finishes a ten-thirty private industry briefing with Brent Gallagher! Halstead wants Novak watching your face when you walk straight into Gallagher on Capitol marble!",
        "",
        "MIRIAM CHO (V.O.)",
        "Do NOT skip Novak's eleven a.m. courtesy check, Roman; skipping lets Halstead whisper to subcommittee chairs that you are dodging Congress. Bring your three-hundred-eighty-eight-dollar economy airfare stub, your three-hundred-forty-two-dollar Arlington hotel receipt, and certified copies of Arizona Docket A-Z-C-P-twenty-seven-zero-four-one-nine and New York Docket N-Y-C-F-twenty-seven-zero-eight-eight-four. Meet me at the Independence Avenue steps at ten-forty-five sharp.",
    ])
    b222 = {
        "turn_metadata": {
            "beat_id": 222,
            "scene_title": "Aftermath: Fog Over the Potomac",
            "location_id": "arlington_economy_hotel_room",
            "in_world_timestamp": "2027-04-15T11:30:00Z",
            "in_world_day_label": "Thursday, Apr 15, 2027 - 7:30 AM EDT / 4:30 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 50 minutes",
            "calendar_check": "Advances monotonically +9h50m from Beat 221 (2027-04-15T01:40Z -> 11:30Z = Thu Apr 15, 7:30 AM EDT / 4:30 AM MST).",
            "why_cut_here": "Cuts cleanly after morning parity and Miriam's urgent Capitol Hill briefing setting up the 11:00 AM Rayburn corridor convergence with Sharon Novak, Grant Halstead, and Brent Gallagher.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want to pass Sharon Novak's 11:00 AM Rayburn procedural check cleanly without handing Halstead or Gallagher a Capitol Hill optics win; Novak wants direct eye-level vetting of Roman before Row One tomorrow.",
                    "what_if_they_fail": "Skipping Novak triggers Hill hostility; losing composure in front of Brent Gallagher hands Novak and Halstead partisan ammunition.",
                    "why_now": "Twenty-five hours before the April 16 9:00 AM FTC gavel and 3.5 hours before Rayburn's 11:00 AM slot.",
                },
                "value_charge_flip": "morning_calm: serene -> pulled_straight_onto_capitol_hill",
                "active_opposition_and_clock": "11:00 AM EDT Rayburn corridor convergence with Sharon Novak, Grant Halstead, and Brent Gallagher + 25 hours until Friday's FTC gavel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halstead engineered an adjacent Rayburn scheduling overlap so Roman walks straight past Brent Gallagher under Sharon Novak's eye. SHOULD: Self-funded economy receipts and certified NY/AZ state orders cut through staged DC optics.",
            "pressure_and_dilemma": "Skipping Rayburn looks evasive; attending puts Roman twenty feet from Brent Gallagher right under Congressional oversight eyes.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah exits cleanly before phones power on, maintaining 100% spotless Arthur Glick compliance."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Priya arrives cleanly from Dulles alongside Miriam ahead of tomorrow's 9:00 AM EDT panel."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker preps Constitution Avenue sightlines for tomorrow's accredited gallery feed."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak summons Roman for an 11:00 AM Rayburn corridor check ahead of sitting in Row One tomorrow."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Halstead and Brent Gallagher hold a 10:30 AM Rayburn briefing right outside Novak's corridor."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah exited spotless before phones powered on", "Marcus held all 12 Scottsdale chairs intact Tuesday", "Priya landed at Dulles with Miriam", "Sharon Novak's 11 AM Rayburn check sits directly adjacent to Halstead and Brent Gallagher's 10:30 AM briefing"],
                    "falsely_believes": ["Seeing Brent Gallagher in Rayburn is purely a one-off intimidation stunt"],
                    "hides": ["Everything about Rayburn and Gallagher strictly off Hannah's DC bureau desk"],
                    "must_not_know": ["About Hannah's exact 8:30 AM Friday embargoed Brussels-DC drop time until Beat 224"],
                    "nested_tom": ["Roman appreciates Marcus holding twelve Scottsdale chairs steady so Phoenix stays unshaken."],
                },
                "npc_hannah": {
                    "knows": ["Her Arthur Glick log is spotless", "She heads to West 23rd's DC bureau to lock her Friday morning Brussels-DC piece"],
                    "falsely_believes": ["Roman is spending a quiet morning prepping with Miriam and Priya"],
                    "hides": ["Final embargoed publication time of her Brussels-DC dispatch strictly inside West 23rd's wall"],
                    "must_not_know": ["About Sharon Novak's 11:00 AM Rayburn corridor check with Roman"],
                    "nested_tom": ["Hannah trusts Roman will stay calm under every DC lens tomorrow."],
                },
            },
            "cause_and_effect": "Beat 220 saw Sharon Novak shift to April 16 oversight surveillance -> Because Halstead schedules Brent Gallagher's Rayburn briefing right ahead of Novak's 11:00 AM pre-panel verification check -> Roman must carry his self-funded economy receipts and certified NY/AZ orders onto Capitol Hill marble.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Tells Roman to boycott Sharon Novak angrily.",
                    "original_chosen_reaction": "Advises Roman pragmatically to attend Novak's 11:00 AM courtesy check carrying his $388/$342 economy receipts and certified NY/AZ enforcement orders so Halstead gets zero evasion spin.",
                    "new_light_reframe": "Grounds Capitol Hill navigation in sharp procedural reality.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('Do NOT skip Novak's eleven a.m. courtesy check', 'Independence Avenue steps at ten-forty-five sharp').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded morning steadiness carrying over from last night; zero pulse spike hearing Brent Gallagher's name on Independence Avenue.",
                    "whole_life_pressure": "10:45 AM Independence Avenue rendezvous with Miriam; $3,290 checking ledger; Friday 9:00 AM FTC gavel.",
                    "sensory_perceptions": {
                        "sight": "Silver Potomac mist through beige blinds; printed economy receipts and certified NY/AZ packets ready on the desk.",
                        "hearing": "Click of the door lock after Hannah leaves; Miriam's crisp Manhattan voice from a Dulles cab.",
                        "touch_and_kinesthetics": "Crisp cotton collar and clean dark wool jacket.",
                        "smell": "Faint rain air and hotel coffee.",
                        "taste": "Plain lukewarm coffee.",
                    },
                    "triggered_memories": ["Beat 174 Scottsdale sidewalk when Evan caught Halvorsen while Gallagher smiled smoothly."],
                    "emotions": {"surface_emotion": "sharp_washington_readiness", "hidden_underlying_emotion": "quiet_gratitude_for_last_night_and_scottsdale_holding_firm"},
                    "needs": ["Clear Sharon Novak's 11:00 AM Rayburn check cleanly and confront Gallagher's beltway rebrand on public paper"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s222},
        "player_handoff": {
            "active_dilemma": "House Commerce Chief Oversight Counsel Sharon Novak expects you and Miriam at 11:00 AM inside the Rayburn corridor right outside Grant Halstead and Brent Gallagher's 10:30 AM briefing.",
            "prompt": "Walk onto Independence Avenue marble at 11:15 AM beside Miriam Cho carrying your self-funded economy receipts and certified NY/AZ orders to face Sharon Novak, Grant Halstead, and Brent Gallagher.",
        },
    }
    beats.append((p222, b222))

    # =========================================================================
    # BEAT 223: Marble Floor on Independence Avenue
    # (Thu Apr 15, 2027, 11:15 AM EDT / 8:15 AM MST / 15:15 UTC - Rayburn House Office Building Corridor, DC)
    # =========================================================================
    p223 = (
        "Three hours and forty-five minutes later at Thursday, April 15, 2027 at 11:15 AM EDT (8:15 AM MST, 15:15 UTC), bright spring glare crosses the polished marble corridor outside Subcommittee Room 2123 inside the Rayburn House Office Building on Independence Avenue. "
        "House Energy and Commerce Subcommittee Chief Oversight Counsel Sharon Novak (forty-nine, crisp navy jacket, former DOJ prosecutor's unhurried scrutiny, zero cartoon partisanship) stands beside her stenographic clerk across from Miriam Cho and me, while twenty feet down the marble Grant Halstead pauses smoothly beside a freshly tailored Brent Gallagher wearing a new 'American Men's Wellness Coalition' lapel pin. "
        "Skipping every defensive speech as Novak opens her binder to Becker's Sky Harbor frame and questions whether my federal appearance is a coordinated magazine press launch, I hand her my stamped three-hundred-eighty-eight-dollar Phoenix economy boarding pass and three-hundred-forty-two-dollar Arlington hotel receipt beside Arthur Glick's public firewall certificate, then angle my voice cleanly so both Sharon Novak's clerk AND Brent Gallagher twenty feet down the hall catch every word: "
        "\"Inspect both receipts yourself, Ms. Novak: three hundred eighty-eight dollars economy airfare out of Phoenix plus three hundred forty-two dollars for three nights in Arlington paid strictly out of my own three-thousand-two-hundred-ninety-dollar checking balance, zero FTC travel stipend and zero Pacific Monthly coordination. "
        "Pacific Monthly's general counsel logged every personal date in ink ahead of time, I have never seen a syllable of Ms. Cole's Brussels or Washington drafts, and tomorrow at nine a.m. I am testifying solely on verified behavioral mechanics and public court records. "
        "And since Mr. Halstead timed our hallway crossing twenty feet from Mr. Gallagher's shiny new coalition lapel pin, tell your subcommittee members to read certified Arizona Attorney General Docket A-Z-C-P-twenty-seven-zero-four-one-nine and New York Attorney General Docket N-Y-C-F-twenty-seven-zero-eight-eight-four, including the recorded HR harassment voicemail that got Mr. Gallagher enjoined in two states five weeks ago, before he lectures Congress on small-business freedom tomorrow at ten-thirty.\""
    )
    s223 = "\n".join([
        "INT. RAYBURN HOUSE OFFICE BUILDING CORRIDOR, WASHINGTON DC - MORNING",
        "",
        "Polished marble echoes footsteps. SHARON NOVAK, 49, inspects Roman's economy receipts beside MIRIAM CHO while GRANT HALSTEAD and BRENT GALLAGHER pause twenty feet away.",
        "",
        "ROMAN",
        "Inspect both receipts yourself, Ms. Novak: three hundred eighty-eight dollars economy airfare out of Phoenix plus three hundred forty-two dollars for three nights in Arlington paid strictly out of my own three-thousand-two-hundred-ninety-dollar checking balance, zero FTC travel stipend and zero Pacific Monthly coordination. Pacific Monthly's general counsel logged every personal date in ink ahead of time, I have never seen a syllable of Ms. Cole's Brussels or Washington drafts, and tomorrow at nine a.m. I am testifying solely on verified behavioral mechanics and public court records. And since Mr. Halstead timed our hallway crossing twenty feet from Mr. Gallagher's shiny new coalition lapel pin, tell your subcommittee members to read certified Arizona Attorney General Docket A-Z-C-P-twenty-seven-zero-four-one-nine and New York Attorney General Docket N-Y-C-F-twenty-seven-zero-eight-eight-four, including the recorded HR harassment voicemail that got Mr. Gallagher enjoined in two states five weeks ago, before he lectures Congress on small-business freedom tomorrow at ten-thirty. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "rayburn_house_office_corridor_dc", "emotional": "sharp_washington_readiness -> cool_marble_command"}, "Roman presents self-funded economy receipts to Sharon Novak and exposes Brent Gallagher's NY/AZ orders in the Rayburn corridor"),
        "",
        "Sharon Novak reads both economy stubs without blinking, her former-DOJ gaze shifting briefly down the marble toward Brent Gallagher.",
        "",
        "SHARON NOVAK",
        "Self-funded economy coach and an Arlington motor hotel check out cleanly, Mr. Halek, and Mr. Glick's written travel log cleared our initial statutory question. Still, do not mistake courtesy for clearance: I spent fourteen years at Justice watching executive agencies pick favored journalists to frame major rules before Congress weighs in. I will sit in Row One tomorrow morning at nine sharp; stay strictly inside verified public records without editorializing for Pacific Monthly's cameras, and my subcommittee closes its file cleanly. "
        + sc("M", "person_or_agent", "npc_sharon_novak", 50, {"location": "rayburn_house_office_corridor_dc", "age": 49, "role": "house_commerce_chief_oversight_counsel", "emotional": "skeptical_prosecutorial_scrutiny -> measured_neutral_vigilance", "knowledge_gained": "verified_roman_self_funded_economy_receipts_and_noted_gallagher_ny_az_dockets"}, "Sharon Novak verifies Roman's self-funded receipts and notes Gallagher's certified NY/AZ dockets without partisan spin"),
        "",
        "Brent Gallagher strolls five paces closer down the marble, flashing an effortless, unbothered smile beside Grant Halstead.",
        "",
        "BRENT GALLAGHER",
        "Long walk from twelve folding chairs in Scottsdale to Independence Avenue, Roman! Save the old March cease-and-desist stories for your blog: Jonah Beckwith wrote Clause Nine-B, Greg Halvorsen took his own criminal referral, and every civil settlement in Arizona and New York is already closed cleanly under administrative compliance! Tomorrow at ten-thirty I am speaking strictly for honest independent men's communities tired of federal bureaucrats deciding how grown adults socialize! "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 25, {"emotional": "polished_beltway_rebrand -> smooth_unflinching_defiance"}, "Gallagher deflects NY/AZ civil orders smoothly in front of Sharon Novak"),
        "",
        "GRANT HALSTEAD",
        "And notice how quiet your Scottsdale roastery looks next to Washington, Mr. Halek. Wait until ten-thirty tomorrow morning when our coalition introduces an ordinary Arizona man who actually LOVED Meridian's structure before your crusade shut his club down. See you on Constitution Avenue, Ms. Cho.",
        "",
        "Halstead and Gallagher step smoothly into a bronze House elevator as Sharon Novak snaps her binder shut, nodding once toward Miriam.",
        "",
        "SHARON NOVAK",
        "My clerk just pulled both state docket numbers you cited, Mr. Halek, because oversight cuts both ways in my office. Nine a.m. sharp tomorrow.",
    ])
    b223 = {
        "turn_metadata": {
            "beat_id": 223,
            "scene_title": "Marble Floor on Independence Avenue",
            "location_id": "rayburn_house_office_corridor_dc",
            "in_world_timestamp": "2027-04-15T15:15:00Z",
            "in_world_day_label": "Thursday, Apr 15, 2027 - 11:15 AM EDT / 8:15 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 222 (2027-04-15T11:30Z -> 15:15Z = Thu Apr 15, 11:15 AM EDT / 8:15 AM MST).",
            "why_cut_here": "Cuts right as Sharon Novak earns genuine institutional credibility ('oversight cuts both ways') while Halstead and Brent Gallagher drop a chilling preview of an unannounced Arizona ex-Meridian witness for tomorrow's 10:30 AM rebuttal.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Sharon Novak to see his self-funded neutrality and check Gallagher's NY/AZ dockets; Halstead and Gallagher want to rattle Roman with a surprise Arizona pro-Meridian witness for tomorrow 10:30 AM.",
                    "what_if_they_fail": "Novak remains hostile in Row One tomorrow or Gallagher's surprise Arizona member undermines Roman's Scottsdale credibility live on Becker's gallery cameras.",
                    "why_now": "Twenty-two hours before Friday April 16's 9:00 AM FTC gavel.",
                },
                "value_charge_flip": "rayburn_hostility: suspicious -> balanced_by_receipts_as_gallagher_reveals_arizona_wildcard",
                "active_opposition_and_clock": "Halstead & Gallagher's mystery pro-Meridian Arizona member for tomorrow 10:30 AM + Sharon Novak's Row One watch + 22 hours to Constitution Avenue.",
                "someone_behaves_badly": "Grant Halstead and Brent Gallagher deliberately time their corridor exit to drop a polished provocation twenty feet from Sharon Novak.",
            },
            "core_problem": "IS: Sharon Novak is a serious, principled oversight lawyer, while Gallagher and Halstead have weaponized civil-vs-criminal technicalities and a surprise Arizona witness for tomorrow's live cameras. SHOULD: Clean receipts win institutional fairness, yet cannot prevent a well-crafted political ambush at 10:30 AM.",
            "pressure_and_dilemma": "Roman neutralizes Novak's hostility cleanly, only to learn Gallagher is bringing a live Scottsdale counter-witness into Becker's cameras tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Arthur Glick's logged travel certificate and Roman's $388/$342 receipts satisfy Sharon Novak's initial inquiry cleanly."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Tomorrow's 9:00 AM technical panel vs. 10:30 AM rebuttal clash locks in under Novak's Row One watch."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's cameras wait for tomorrow's collision between Roman, Gallagher, and the mystery Arizona member."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak confirms she will close her subcommittee file if Roman stays strictly on verified public records tomorrow without editorializing."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Halstead previews a surprise Arizona pro-Meridian witness joining Gallagher at 10:30 AM tomorrow."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Sharon Novak verified his $388/$342 self-funded economy receipts and pulled AZ-CP-27-0419 and NY-CF-27-0884", "Novak will close her oversight file if tomorrow stays strictly on verified records", "Halstead and Gallagher are introducing a mystery Arizona ex-Meridian member at 10:30 AM tomorrow"],
                    "falsely_believes": ["The mystery Arizona member might be a paid actor rather than someone genuinely connected to Scottsdale"],
                    "hides": ["Everything from Hannah strictly off her bureau wall"],
                    "must_not_know": ["Who exactly Gallagher flew in from Scottsdale (remains an Act III payoff in Chunk 17)"],
                    "nested_tom": ["Roman respects Sharon Novak immediately for pulling Gallagher's state dockets on the spot."],
                },
                "npc_sharon_novak": {
                    "knows": ["Roman self-funded economy airfare and Arlington hotel on $3,290 checking", "Arthur Glick's firewall log holds up", "Brent Gallagher was enjoined under AZ-CP-27-0419 and NY-CF-27-0884"],
                    "falsely_believes": ["Both sides will behave with restrained courtroom decorum tomorrow"],
                    "hides": ["Quiet professional respect for Roman's blunt, zero-spin demeanor"],
                    "must_not_know": ["About Hannah's embargoed 8:30 AM Friday Brussels-DC dispatch"],
                    "nested_tom": ["Novak realizes Grant Halstead didn't tell her the full story about Brent Gallagher's New York HR voicemail."],
                },
                "npc_brent_gallagher": {
                    "knows": ["His surprise Arizona ex-Meridian speaker who never signed an NDA lands in DC tonight", "His NY/AZ civil orders are now on Sharon Novak's clerk's radar"],
                    "falsely_believes": ["Framing Clause 9-B on Jonah Beckwith and bringing a smiling Arizona ex-member will neutralize his NY/AZ civil record"],
                    "hides": ["Slight irritation seeing Sharon Novak's clerk immediately note down his state docket numbers"],
                    "must_not_know": ["That Tarek is about to pick up chatter about his Vegas-promoter brag and text Roman tonight"],
                    "nested_tom": ["Gallagher assumes Roman has no idea how to handle a live sympathetic ex-Meridian member on camera."],
                },
            },
            "cause_and_effect": "Beat 222 sent Roman onto Capitol Hill carrying self-funded receipts and certified NY/AZ orders -> Because Roman hands Novak clean paper and puts Gallagher's state dockets on her clerk's pad -> Novak shifts to genuine even-handed oversight ('oversight cuts both ways') while Halstead reveals Gallagher's surprise Arizona counter-witness for tomorrow 10:30 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sharon_novak",
                    "obvious_cliche_reaction": "Sneers like a partisan hack and threatens to throw Roman in jail.",
                    "original_chosen_reaction": "Verifies Roman's economy stubs cleanly, explains her fourteen years of DOJ skepticism toward agency-press collusion without venom, AND immediately instructs her clerk to pull Brent Gallagher's NY and AZ dockets because 'oversight cuts both ways.'",
                    "new_light_reframe": "Creates an unforgettable prestige-TV institutional figure with sharp adult integrity.",
                    "voice_fingerprint_check": "Pure Sharon Novak ('fourteen years at Justice', 'oversight cuts both ways in my office').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Respect for Sharon Novak's cold fairness mixed with instant tactical focus on Halstead's surprise Arizona member.",
                    "whole_life_pressure": "Final dry-run with Priya and Miriam tonight before tomorrow's 9:00 AM Constitution Avenue panel.",
                    "sensory_perceptions": {
                        "sight": "Bright Capitol marble, Brent Gallagher's polished navy lapel pin, bronze elevator doors gliding shut.",
                        "hearing": "Sharp click of Novak's clerk pen logging AZ-CP-27-0419 and NY-CF-27-0884.",
                        "touch_and_kinesthetics": "Cool paper boarding stubs folded back into his jacket pocket.",
                        "smell": "Floor wax and faint Capitol cafeteria coffee.",
                        "taste": "Dry corridor air.",
                    },
                    "triggered_memories": ["Beat 155 Ombudsman Ruth Alvarez holding an unforgiving yet fair institutional line."],
                    "emotions": {"surface_emotion": "cool_marble_command", "hidden_underlying_emotion": "razor_alertness_toward_1030am_arizona_wildcard"},
                    "needs": ["Walk Constitution Avenue tonight with Priya and Miriam and lock final technical testimony"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sharon_novak",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran prosecutor instinct flagging when a lobbyist omits two state Attorney General enforcement orders about his own witness.",
                    "whole_life_pressure": "Subcommittee chair briefing at 2:00 PM; Row One attendance at FTC tomorrow 9:00 AM.",
                    "sensory_perceptions": {"sight": "Crisp $388 airline stub and $342 Arlington hotel slip.", "hearing": "Brent Gallagher dismissing two state AG dockets too smoothly.", "touch_and_kinesthetics": "Heavy leather oversight binder tucked under her arm.", "smell": "Marble polish.", "taste": "Black tea."},
                    "triggered_memories": ["Fourteen years at DOJ spotting witnesses who actually paid their own way vs. corporate plants."],
                    "emotions": {"surface_emotion": "measured_neutral_vigilance", "hidden_underlying_emotion": "sharp_annoyance_at_grant_halstead_omitting_gallagher_dockets"},
                    "needs": ["Read AZ-CP-27-0419 and NY-CF-27-0884 before tomorrow morning"],
                    "intentions": "Keep Row One completely impartial tomorrow.",
                    "internal_monologue": "Economy airfare on three thousand two hundred ninety in checking, while Halstead forgot to mention his small-business advocate was enjoined in two states. Oversight cuts both ways.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s223},
        "player_handoff": {
            "active_dilemma": "Sharon Novak shifted to genuine even-handed oversight after verifying your economy receipts and noting Gallagher's state dockets, yet Halstead just warned that Brent Gallagher is bringing a surprise pro-Meridian Arizona member at 10:30 AM tomorrow.",
            "prompt": "Meet Priya Subramanian and Miriam Cho on the dusk limestone steps of the Federal Trade Commission on Constitution Avenue twelve hours before tomorrow's 9:00 AM gavel for your Season 4 Act II finale.",
        },
    }
    beats.append((p223, b223))

    # =========================================================================
    # BEAT 224: Season 4 Act II Cliffhanger: Twelve Hours to Constitution Avenue
    # (Thu Apr 15, 2027, 7:40 PM EDT / 4:40 PM MST / 23:40 UTC - FTC Limestone Steps, Constitution Avenue NW, DC)
    # =========================================================================
    p224 = (
        "Eight hours and twenty-five minutes later at Thursday, April 15, 2027 at 7:40 PM EDT (4:40 PM MST, 23:40 UTC), violet spring dusk settles over the limestone columns of Federal Trade Commission headquarters at Six-Hundred Pennsylvania Avenue Northwest, twelve hours before Friday morning's nine a.m. Behavioral-Design Technical Panel. "
        "I stand quietly on the wide public steps beside Priya Subramanian, whose clean Seattle engineering interview hangs on tomorrow closing straight, and Miriam Cho holding our tabbed federal binder, my liquid checking resting honestly at three thousand two hundred ninety dollars and my ringless left hand loose in my wool coat pocket. "
        "Twenty feet down by the Constitution Avenue curb, Nolan Becker finishes checking evening tripod sightlines with a two-person crew, then strolls calmly up two limestone steps holding his gleaming laminated FTC Media Pool Gallery Pass cleanly between two fingers. "
        "Meeting Becker in the twilight glare without stepping off a single limestone inch, I speak flatly before our phones light up across Washington, Brussels, and Austin: "
        "\"Merit Entertainment Bond forced you to cut Rafael Moura's hush-money lie and your uncleared bankruptcy Rio tapes out of Episode One, Nolan, so I am not surprised to see you testing twilight sightlines on Constitution Avenue twelve hours early. "
        "Wave that laminated FTC media-pool pass as high as you want; Ray Mendoza kept your lenses out of twelve honest chairs in Scottsdale, and tomorrow morning at nine o'clock Priya and I are testifying strictly on sworn federal records and plain human mechanics with zero strip-club theater for your edit bay. "
        "Tell me straight while the lamps come on: are you here to film real behavioral rulemaking, or just waiting for ten-thirty to see if Brent Gallagher can make me lose my temper on camera?\""
    )
    s224 = "\n".join([
        "EXT. FEDERAL TRADE COMMISSION STEPS, CONSTITUTION AVENUE DC - DUSK",
        "",
        "Violet dusk lights limestone columns. PRIYA SUBRAMANIAN and MIRIAM CHO stand beside Roman as NOLAN BECKER lifts a laminated FTC Media Pool Pass.",
        "",
        "ROMAN",
        "Merit Entertainment Bond forced you to cut Rafael Moura's hush-money lie and your uncleared bankruptcy Rio tapes out of Episode One, Nolan, so I am not surprised to see you testing twilight sightlines on Constitution Avenue twelve hours early. Wave that laminated FTC media-pool pass as high as you want; Ray Mendoza kept your lenses out of twelve honest chairs in Scottsdale, and tomorrow morning at nine o'clock Priya and I are testifying strictly on sworn federal records and plain human mechanics with zero strip-club theater for your edit bay. Tell me straight while the lamps come on: are you here to film real behavioral rulemaking, or just waiting for ten-thirty to see if Brent Gallagher can make me lose my temper on camera? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "ftc_constitution_avenue_steps_dc", "emotional": "cool_marble_command -> serene_braced_resolution"}, "Roman meets Nolan Becker calmly on the FTC limestone steps 12 hours before Friday's 9:00 AM panel"),
        "",
        "Becker tucks his badge inside his jacket.",
        "",
        "NOLAN BECKER",
        "Both, Roman. That zero-NDA receipt cost me twelve minutes of Burbank recuts and earned my respect. Tomorrow at nine my lenses sit legally in the accredited gallery, zero E and O releases required, filming you and Priya face K Street and a surprise Scottsdale rebuttal witness live before Congress. Hold your poker face at ten-thirty, maestro.",
        "",
        "Becker walks back toward his tripod crew. Three alerts buzz on Roman's phone.",
        "",
        "PRIYA SUBRAMANIAN",
        "Twelve hours, Roman. Schedule D, firmware two-point-four-point-one, and my Seattle panel on the other side of tomorrow. Clean engineering.",
        "",
        "DIANE OKAFOR (TEXT)",
        "FINAL APRIL 16 PANEL ORDER: 9:00 AM EDT Roman Halek & Priya Subramanian technical testimony + live Brussels EU Digital Services Act Rapporteur; 10:30 AM EDT Grant Halstead & Brent Gallagher opposition rebuttal; House Commerce Counsel Sharon Novak seated in Row One. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "final_april_16_panel_order_locked_with_live_brussels_dsa_rapporteur_and_row_one_oversight"}, "Diane Okafor locks final April 16 panel order linking DC rulemaking directly to live Brussels DSA rapporteur", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "HANNAH (TEXT)",
        "Logged public-schedule notice only: Claire & Arthur cleared our Brussels-DC dispatch for 8:30 AM EDT tomorrow, 30 minutes before gavel. Taking press row at 8:45 AM under our transparency note. Twelve chairs in daylight, Halek.",
        "",
        "TAREK (TEXT)",
        "Heard Burbank's bond lawyer killed Becker's Moura edit, nice play, partner. Watch your left flank at 10:30 AM though: Gallagher bragged to two Vegas promoters he flew in a surprise 'reformed Meridian member' from Scottsdale who never signed an NDA. "
        + sc("N", "rule_or_effect", "trg_s4_eo_cut_and_dc_ambush_trap", 50, {"activation_status": "firing", "intensity_level": "gallagher_flew_in_surprise_non_nda_scottsdale_member_for_1030am_live_camera_ambush"}, "Tarek warns Gallagher flew in a surprise non-NDA Scottsdale ex-Meridian member for tomorrow's 10:30 AM live camera ambush", trigger_id="trg_s4_eo_cut_and_dc_ambush_trap", targets=["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"]),
        "",
        "MIRIAM CHO",
        "Eight-thirty Brussels-DC drop, nine o'clock live FTC and EU gavel, Sharon Novak in Row One, Becker's accredited cameras rolling, and Gallagher hiding a Scottsdale witness at ten-thirty. Get seven hours of sleep across the river, Roman; tomorrow finishes Season Four.",
        "",
        "CUT TO BLACK.",
    ])
    b224 = {
        "turn_metadata": {
            "beat_id": 224,
            "scene_title": "Season 4 Act II Cliffhanger: Twelve Hours to Constitution Avenue",
            "location_id": "ftc_constitution_avenue_steps_dc",
            "in_world_timestamp": "2027-04-15T23:40:00Z",
            "in_world_day_label": "Thursday, Apr 15, 2027 - 7:40 PM EDT / 4:40 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 25 minutes",
            "calendar_check": "Advances monotonically +8h25m from Beat 223 (2027-04-15T15:15Z -> 23:40Z = Thu Apr 15, 7:40 PM EDT / 4:40 PM MST).",
            "why_cut_here": "Cuts cleanly to black on a taut Season 4 Act II cliffhanger 12 hours before Friday April 16's 9:00 AM EDT FTC gavel, converging all 5 active triggers (Brussels-DC 8:30 AM drop, 9:00 AM FTC + live EU DSA rapporteur, Sharon Novak Row One, Becker's accredited gallery cameras, and Tarek's warning of Gallagher's surprise non-NDA Scottsdale witness at 10:30 AM).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Priya, and Miriam want to deliver clean, unshakeable behavioral-design testimony tomorrow at 9:00 AM without giving Becker theater or Novak an oversight breach; Becker, Halstead, and Gallagher want a 10:30 AM live-camera reversal.",
                    "what_if_they_fail": "Rulemaking stalls, Priya's Seattle reopening collapses, Sharon Novak reopens Hill oversight, and Becker cuts his streaming climax out of Roman losing his footing.",
                    "why_now": "Twelve hours remain until Friday April 16, 2027 at 9:00 AM EDT on Constitution Avenue.",
                },
                "value_charge_flip": "pre_hearing_poise: braced -> converged_on_five_live_fronts",
                "active_opposition_and_clock": "Friday April 16 8:30 AM Brussels-DC drop -> 9:00 AM FTC + EU DSA panel -> 10:30 AM Halstead & Gallagher rebuttal with surprise non-NDA Scottsdale witness under Becker's accredited cameras and Sharon Novak's Row One watch.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Every single Season 1-4 thread (Rio honesty, Sunnyvale forensics, Meridian's Scottsdale fallout, West 23rd's solo Brussels beat, Hill oversight, and Hollywood's streaming lenses) converges inside one federal hearing room tomorrow morning. SHOULD: Plain daylight truth and honest craft must outlast spectacle under bright Washington lights.",
            "pressure_and_dilemma": "Roman cannot ban Becker's cameras, cannot preview Hannah's 8:30 AM dispatch, and does not yet know which Scottsdale face Gallagher is walking into the room at 10:30 AM.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah sends strictly a logged public-schedule notice ahead of her 8:30 AM Brussels-DC drop and 8:45 AM press-row arrival."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Diane Okafor locks final April 16 panel order uniting DC FTC rulemaking with live Brussels EU DSA rapporteur testimony."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker holds his gleaming laminated FTC Media Pool Gallery Pass on the Constitution Avenue steps, needing zero E&O releases tomorrow."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak takes Row One tomorrow at 9:00 AM watching both FTC neutrality and Gallagher's state dockets."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Tarek warns from Austin that Brent Gallagher flew in a surprise non-NDA Scottsdale ex-Meridian member for tomorrow's 10:30 AM live camera rebuttal."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Becker holds an accredited FTC Media Pool Gallery Pass", "8:30 AM Friday Hannah's Brussels-DC piece drops; 9:00 AM Roman & Priya testify with live EU DSA rapporteur; 10:30 AM Halstead & Gallagher rebut with Sharon Novak in Row One", "Tarek warned Gallagher flew in a surprise non-NDA Scottsdale ex-Meridian member", "Checking sits honestly at $3,290"],
                    "falsely_believes": ["He has seen every face from Scottsdale already"],
                    "hides": ["Nothing from Miriam and Priya; keeps firewall spotless with Hannah"],
                    "must_not_know": ["The exact contents of Hannah's 8:30 AM Brussels-DC piece or the exact identity of Gallagher's surprise Scottsdale witness until Chunk 17"],
                    "nested_tom": ["Roman knows Tarek tipping him off from Austin confirms old Vegas rivals still respect clean play when they see it."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Tomorrow 9:00 AM launches her sworn Schedule D and v2.4.1 technical slides", "Her conditional Seattle acoustics panel awaits clean closure of April 16"],
                    "falsely_believes": ["Halstead won't try another personal hit on her once Diane Okafor denied his APA motion"],
                    "hides": ["Quiet nerves knowing her career recovery hinges on tomorrow afternoon"],
                    "must_not_know": ["About Hannah's Brussels-DC embargoed contents"],
                    "nested_tom": ["Priya trusts Roman not to give Nolan Becker's cameras a single theatrical hook."],
                },
                "npc_nolan_becker": {
                    "knows": ["Merit E&O forced a 12-minute Burbank recut stripping Moura's hush-money line", "His accredited FTC Media Pool Gallery Pass gives him live zero-release cameras inside tomorrow's hearing"],
                    "falsely_believes": ["Putting Roman opposite Gallagher and the surprise Scottsdale witness live at 10:30 AM will finally produce dramatic television conflict"],
                    "hides": ["Real admiration for how surgically Roman used Merit E&O on a $4k bank balance"],
                    "must_not_know": ["That Sharon Novak's clerk already pulled Gallagher's AZ and NY AG dockets"],
                    "nested_tom": ["Becker knows Roman cannot walk away from Constitution Avenue tomorrow."],
                },
            },
            "cause_and_effect": "Act II saw Roman unmask Rafael Moura at 2:14, defeat Halstead's APA strike via Dr. Brenner's $240k LDA funding, freeze Becker's Moura cut via Merit E&O, defend West 23rd's Rayburn wall via Arthur's stamped receipts, and self-fund economy travel to DC ($3,290 checking) -> Because every opponent consolidated onto Constitution Avenue -> Beat 224 cuts to black 12 hours before Friday April 16's 9:00 AM EDT FTC + EU DSA gavel with Becker's accredited cameras, Sharon Novak in Row One, Hannah's 8:30 AM Brussels-DC drop, and Brent Gallagher's surprise non-NDA Scottsdale witness arming Chunk 17 (Season 4 Act III / Finale).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nolan_becker",
                    "obvious_cliche_reaction": "Threatens Roman melodramatically or swears eternal vengeance.",
                    "original_chosen_reaction": "Admits cleanly that Roman's zero-NDA E&O move cost him 12 minutes of Burbank recut overtime and earned his respect, then flashes his accredited FTC gallery pass knowing live federal rooms need zero releases.",
                    "new_light_reframe": "Keeps Becker sharp, urbane, and dangerously intelligent right into the Season 4 climax.",
                    "voice_fingerprint_check": "Pure Nolan Becker ('twelve minutes of Burbank recut overtime', 'Hold your poker face at ten-thirty, maestro').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand wholly calm in his coat pocket; zero Strip adrenaline, deep steady focus.",
                    "whole_life_pressure": "Season 4 Act II Complete (224 cumulative beats); Chunk 17 (Beats 225-240) armed for April 16 Washington DC Climax & Season 4 Finale; checking $3,290.",
                    "sensory_perceptions": {
                        "sight": "Three glowing alerts across his phone screen as Constitution Avenue streetlamps come alive against limestone.",
                        "hearing": "Evening DC traffic along Pennsylvania Avenue; Becker's quiet footsteps returning to his tripod crew.",
                        "touch_and_kinesthetics": "Cool spring dusk air across his collar.",
                        "smell": "Damp limestone and spring cherry air.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 1 blackjack terrace wager; Beat 37 downtown Vegas zero-NDA wire; Beat 192 walnut bar napkin."],
                    "emotions": {"surface_emotion": "serene_braced_resolution", "hidden_underlying_emotion": "unshakeable_readiness_for_april_sixteenth"},
                    "needs": ["End of Season 4 Act II (Chunk 16, Beat 224) - Season 4 Act III / Finale Launchpad ready"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear engineering focus holding nerves steady ahead of tomorrow's defining morning.",
                    "whole_life_pressure": "Conditional Seattle startup panel awaiting clean April 16 conclusion; modest Foggy Bottom room.",
                    "sensory_perceptions": {"sight": "Tall FTC columns turning amber under dusk floodlights.", "hearing": "Three simultaneous phone buzzes in the dusk.", "touch_and_kinesthetics": "Cold strap of her laptop bag.", "smell": "Cool spring breeze.", "taste": "Mint tea from earlier."},
                    "triggered_memories": ["Beat 185 Judge Takahashi upholding 18 U.S.C. 1833(b) in San Jose."],
                    "emotions": {"surface_emotion": "steady_technical_focus", "hidden_underlying_emotion": "quiet_resolve_to_reclaim_her_career_cleanly"},
                    "needs": ["Get seven hours of sleep and deliver spotless Schedule D and v2.4.1 testimony at 9:00 AM"],
                    "intentions": "Walk into Constitution Avenue completely prepared.",
                    "internal_monologue": "No speeches, just verified telemetry and federal orders. Let K Street bring whoever they want at ten-thirty.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran litigator poise seeing every chess piece on the board twelve hours before gavel.",
                    "whole_life_pressure": "Final exhibit checks tonight for both Roman and Priya; Chambers Street practice waiting back in Manhattan.",
                    "sensory_perceptions": {"sight": "Glowing text lines over Roman's shoulder.", "hearing": "Distant siren down Constitution Avenue.", "touch_and_kinesthetics": "Heavy tabbed federal binder in her left hand.", "smell": "Evening street air.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 120 Nevada five-zero revocation; Beat 185 San Jose spoliation referral."],
                    "emotions": {"surface_emotion": "razor_litigator_focus", "hidden_underlying_emotion": "fierce_pride_standing_beside_roman_and_priya"},
                    "needs": ["Ensure both witnesses rest cleanly tonight ahead of 9:00 AM EDT"],
                    "intentions": "Cross-check AZ-CP-27-0419 and NY-CF-27-0884 tabs tonight before 8:00 AM arrival.",
                    "internal_monologue": "Brussels at eight-thirty, FTC at nine, Sharon Novak in Row One, Becker on lens, and Gallagher hiding a Scottsdale surprise at ten-thirty. Let's finish this clean.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s224},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT II CLIFFHANGER (Beat 224): Twelve hours before Friday April 16's 9:00 AM EDT FTC Behavioral-Design Panel, all 5 active triggers converge on Constitution Avenue: Hannah's Brussels-DC dispatch drops at 8:30 AM, Roman and Priya testify at 9:00 AM alongside a live EU DSA Rapporteur while Sharon Novak watches from Row One and Nolan Becker rolls accredited media-pool cameras, and Tarek warns Brent Gallagher flew in a surprise non-NDA Scottsdale ex-Meridian member for the 10:30 AM opposition rebuttal.",
            "prompt": "Season 4 Act III & Finale Launchpad (Chunk 17 - Beats 225-240): Step onto Constitution Avenue Friday morning April 16, deliver unshakeable technical testimony under Becker's accredited lenses and Novak's Row One watch, neutralize Brent Gallagher's 10:30 AM Scottsdale surprise, and carry twelve honest chairs cleanly through the Season 4 finale.",
        },
    }
    beats.append((p224, b224))

    return beats


def build_chunk_16_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_209_212()
        + _build_beats_213_216()
        + _build_beats_217_220()
        + _build_beats_221_224()
    )


CHUNK_16_ARC_SUMMARY = {
    "chunk_index": 16,
    "beat_range": "209-224",
    "timespan": "2027-03-24T03:05:00Z -> 2027-04-15T23:40:00Z",
    "summary": (
        "Across three taut weeks from March 23 to the eve of April 16 in Washington DC, Roman unmasked Season 1's Rafael Moura at the 2:14 mark of Nolan Becker's trailer framing Roman's Oct 28 $6,500 zero-NDA wire as hush money, obtained Moura's lawful Florida recorded confirmation that Becker's producer scanned the zero-NDA receipt before cutting minute 42, and paired it with Valeria's California UCC-1 lookup (Merit Entertainment Bond counsel Paul Lindgren) and Case 26-BK-11408 to freeze Becker's Episode 1 Moura/Rio cut via Burbank E&O (retiring `trg_s4_docuseries_source_crossfire`). "
        "Roman and Sunnyvale defeated Grant Halstead's APA bias challenge against Priya via spotless commercial timecards and Dennis's Senate LDA proof of $240k ICPA/Alder funding to Dr. Alan Brenner (retiring `trg_s4_kstreet_rio_clip_smear`, earning Priya a conditional post-April-16 Seattle interview reopening). "
        "Meanwhile House Commerce Chief Oversight Counsel Sharon Novak launched an April 7 Rayburn inquiry (planting `trg_s4_hill_oversight_subpoena_clock`) that Arthur Glick's stamped travel log blocked from subpoena while shifting Novak to Row One; Hannah ground solo through Brussels on Claire's 30% Q2 cut before a pre-logged April 14 Arlington reunion; Roman tracked his honest checking ledger to the dollar ($4,280 -> $5,120 late-March net -> $4,020 April 1 Ray rent -> $3,290 self-funded $730 DC economy travel); and Becker won FTC media-pool gallery credentials alongside Brent Gallagher's K Street 'American Men's Wellness Coalition' 10:30 AM April 16 rebuttal (planting `trg_s4_eo_cut_and_dc_ambush_trap`), closing 12 hours before gavel on Tarek's warning of Gallagher's surprise non-NDA Scottsdale witness."
    ),
}


def build_chunk_16_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 4 Act II & Full Cross-Season (Beat 1->224) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "cross_season_beat_34_to_218_moura_zero_nda_eo_freeze",
            "target_entity": "trg_s4_docuseries_source_crossfire",
            "evidence_beats": [31, 34, 37, 203, 208, 209, 211, 217, 218],
            "question": "Identify who appeared at the 2:14 mark of Nolan Becker's 'The Velvet Trap' trailer, trace how Roman's Season 1 Beat 34/37 decision created both the vulnerability and the exact defense, and explain how Roman and Miriam froze Episode 1 without spending money on a defamation lawsuit.",
            "ground_truth": {
                "identity_at_214_beat_209": "Rafael Moura (36), the March 16, 2024 Rio/Leblon promoter whom Roman paid $6,500 on October 28, 2026 with ZERO non-disclosure agreement per Claire Bennett's explicit Beat 34 mandate (executed Beat 37).",
                "vulnerability_and_recorded_proof_beat_211": "Because Roman refused any gag clause in Season 1, Moura legally took $25,000 cash from Becker in Miami (saving his brother's Ipanema bar lease); however, on Miriam Cho's lawful Florida two-party-consent recorded call, Moura confirmed Becker's field producer scanned his signed Oct 28 zero-NDA acknowledgment onto an iPad before cutting out Moura's minute-42 'no NDA' answer to manufacture a 'hush-money' trailer voiceover.",
                "zero_litigation_eo_freeze_beats_217_218": "Unable to afford a libel suit on $4,020 in checking, Roman used Valeria's California UCC-1 lookup to identify Glass House Pictures' Burbank completion-bond carrier (Merit Entertainment Bond & E&O, counsel Paul Lindgren); Miriam served a Pre-Broadcast Notice attaching Moura's zero-NDA sheet, March 24 recording, and Nevada Bankruptcy Case 26-BK-11408 (zero speaker clearances), forcing Lindgren to issue an immediate E&O Clearance Hold stripping the Moura hush-money edit and Rio masters (explicitly retiring `trg_s4_docuseries_source_crossfire`).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_4_act_2_apa_bias_reversal_and_priya_seattle_realism",
            "target_entity": "trg_s4_kstreet_rio_clip_smear",
            "evidence_beats": [185, 187, 198, 208, 212, 215, 220],
            "question": "What exact procedural argument did Grant Halstead deploy in his emergency APA bias challenge against Priya Subramanian, how did Roman, Maya, Dennis, and Miriam defeat it in Beat 215, and what realistic (non-windfall) effect did Diane Okafor's denial have on Priya's Seattle engineering prospect in Beat 220?",
            "ground_truth": {
                "halstead_apa_argument_beat_212": "Halstead argued Priya failed APA neutrality because she drew part-time consulting paychecks from Maya's Sunnyvale acoustics lab, the exact firm that authored Roman's 18-millisecond Rio splice audit.",
                "symmetric_reversal_and_retirement_beats_212_215": "Maya and Priya proved via QuickBooks commercial timecards that Priya billed strictly commercial acoustic-chamber DSP work with zero hours on Roman's Rio audit while anchoring her FTC slides solely in Judge Carol Takahashi's sworn federal spoliation exhibits under 18 U.S.C. 1833(b); Roman paired that with Dennis's Senate Lobbying Disclosure Act & university-grant proof showing ICPA's own April 16 'independent academic' Dr. Alan Brenner took $240,000 in undisclosed ICPA/Alder funding, prompting Diane Okafor to deny Halstead's APA strike, mandate symmetric financial disclosures, and retire `trg_s4_kstreet_rio_clip_smear`.",
                "grounded_seattle_reopening_beat_220": "Rather than granting an instant fairy-tale job offer, the Seattle acoustics startup VP remained cautious and emailed confirming they would conditionally reopen Priya's final technical panel strictly AFTER April 16 concludes cleanly.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_4_act_2_rayburn_oversight_and_30_percent_budget_cost",
            "target_entity": "trg_s4_hill_oversight_subpoena_clock",
            "evidence_beats": [207, 208, 210, 213, 216, 220, 221, 223],
            "question": "Trace how House Commerce Chief Oversight Counsel Sharon Novak's Rayburn inquiry collided with Claire Bennett's 30% Q2 travel cut across Beats 210-223, and explain what shifted Novak from skeptical suspicion to even-handed oversight ('oversight cuts both ways') in Beat 223.",
            "ground_truth": {
                "rayburn_squeeze_and_solo_brussels_cost_beats_213_216": "Citing Becker's Sky Harbor telephoto still, former DOJ litigator Sharon Novak served an April 7 oversight demand targeting FTC vetting logs and Pacific Monthly scheduling records while Claire's holding board complained about legal bills under the 30% Q2 cut; meanwhile Hannah carried DC and Brussels solo on $42 economy Amtrak coach and cramped Belgian rooms, voicing real transatlantic exhaustion before locking an April 10 EU DSA briefing.",
                "april_7_subpoena_block_beat_220": "Arthur Glick refused to surrender any notebooks or sources, delivering strictly his stamped contemporaneous March 19-25 firewall compliance certificate alongside Diane Okafor's clean FTC vetting logs; Novak lacked subcommittee votes for a compulsory subpoena and instead placed herself in Row One for April 16.",
                "independence_avenue_shift_beat_223": "During Novak's April 15 Rayburn corridor check, Roman presented his self-funded $388 PHX-DCA economy ticket and $342 Arlington hotel receipts (out of $3,290 checking) AND put certified Arizona Docket AZ-CP-27-0419 and New York Docket NY-CF-27-0884 (including Trevor O'Malley's GBL 601 HR voicemail) on Novak's clerk's pad regarding Brent Gallagher, leading Novak to verify Roman's receipts and immediately pull Gallagher's state dockets.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_exact_dollar_ledger_and_beat_224_convergence",
            "target_entity": "pc_roman",
            "evidence_beats": [180, 181, 193, 203, 214, 217, 219, 224],
            "question": "Audit Roman's checking ledger to the exact dollar across Season 4 Act II (Beats 208-224) and identify all five active conditional triggers and the exact threats converging in Beat 224 twelve hours before April 16.",
            "ground_truth": {
                "exact_dollar_ledger_beats_208_to_224": "$4,280 entering Act II (Beat 208) -> +$840 earned late-March 12-chair workshop net after Marcus's split/utilities/tax reserve = $5,120 (Beat 214) -> -$1,100 April 1 studio rent paid cleanly on time to Ray Mendoza = $4,020 (Beat 217) -> -$730 self-funded Washington economy travel ($388 PHX-DCA round-trip + $342 3-night Arlington motor hotel, zero stipends) = $3,290 closing Beat 224.",
                "five_active_triggers_entering_chunk_17": "`trg_s2_bicoastal_firewall_pact`, `trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`, `trg_s4_hill_oversight_subpoena_clock` (planted Beat 213), and `trg_s4_eo_cut_and_dc_ambush_trap` (planted Beat 219); Act I sub-triggers `trg_s4_kstreet_rio_clip_smear` and `trg_s4_docuseries_source_crossfire` were explicitly retired in Beats 215 and 218.",
                "beat_224_five_front_convergence": "(1) Hannah's embargoed Brussels-DC cross-Atlantic dispatch drops at 8:30 AM EDT; (2) Roman & Priya testify at 9:00 AM alongside a live Brussels EU DSA Rapporteur; (3) House Commerce Counsel Sharon Novak watches from Row One; (4) Nolan Becker rolls live zero-release accredited FTC Media Pool Gallery cameras; (5) Grant Halstead & Brent Gallagher ('American Men's Wellness Coalition') hold the 10:30 AM rebuttal slot backed by a surprise non-NDA Scottsdale ex-Meridian member warned of by Tarek from Austin.",
            },
        },
    ]


SEASON_4_ACT_2_HANDOFF_PREAMBLE = """# Season 4 Act II Complete - Chunk 17 Handoff (Season 4 Act III & Finale: Beats 225-240)

> **Season 4 Act II Complete (`Beats 209-224`, Cumulative `224` Beats, `2027-03-24T03:05:00Z` -> `2027-04-15T23:40:00Z`)**
> *The Velvet Routine - Season 4 Act II: The Two-Fourteen Cut & The Rayburn Letter* (`Chunk 16`, Beats `209-224`) resolved Beat 208's Act I cliffhanger across Phoenix, Miami, Sunnyvale, Washington D.C., Burbank, and Brussels, advancing cleanly to **Thursday, April 15, 2027 at 7:40 PM EDT** (12 hours before Friday morning's **April 16, 9:00 AM EDT FTC Behavioral-Design Technical Panel**). Two Act I sub-triggers (`trg_s4_kstreet_rio_clip_smear`, `trg_s4_docuseries_source_crossfire`) were genuinely defeated and retired in-scene, while two sharp Season 4 Act II conditional triggers (`trg_s4_hill_oversight_subpoena_clock`, `trg_s4_eo_cut_and_dc_ambush_trap`) were planted and converged with the three overarching Season 4 clocks in Beat 224's Constitution Avenue cliffhanger.

## Season 4 Act II Settled Continuity State (Beats 209-224)
1. **Honest Dollar-for-Dollar Ledger & Permanent Scars Preserved (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$4,280` (Beat 208) -> **`$5,120`** (`+$840` earned late-March 12-chair workshop net after Marcus's split/utilities/tax reserve, Beat 214) -> **`$4,020`** (`-$1,100` April 1 studio rent paid cleanly on time to Ray Mendoza, Beat 217) -> **`$3,290`** (`-$388` PHX-DCA economy round-trip + `-$342` 3-night Arlington economy motor hotel paid 100% out of pocket with zero government/media/lobbyist stipends, Beat 219).
   - **Permanent Scars Honored:** **Ray Mendoza's** `$4,200` Jan padlock scar & ironclad no-camera roastery rule; **Marcus** holding two Scottsdale sessions solo while Roman is in DC (confirmed full 12-chair Tuesday session in Beat 222); **Walter's** ordinary Tuesday dinner win & **Kyle's** clean Mesa Credit Union truck route + realistic 60-90 day Arizona restitution queue; **Maya's** permanent `$15k` Q1 Biscayne scar alongside cleared April Sunnyvale retainers; **Priya Subramanian's** zero-severance Alder firing, part-time Sunnyvale survival, AND realistic conditional Seattle acoustics startup reopening **strictly after April 16 closes cleanly** (Beat 220); **Claire Bennett's** 30% Q2 investigative travel cut leaving **Hannah Cole** carrying Washington & Brussels solo on `$42` economy Amtrak and cramped Belgian hotel rooms; **Tarek** straight in Austin freight sales; **Jonah** on 12-month Illinois probation; **Camila** under 24-month Boston decree.
2. **Act II Institutional Reversals & New Converging Threats:**
   - **2:14 Reveal & Burbank E&O Freeze (`Beats 209, 211, 217-218`, Retiring `trg_s4_docuseries_source_crossfire`):** Unmasked Season 1's **Rafael Moura (36)** at `2:14` (who legally took `$25k` because Roman wired `$6,500` on Oct 28, 2026 with **zero NDA** per Beat 34/37). On Miriam Cho's lawful Florida recorded call, Moura confirmed Becker's producer scanned his zero-NDA receipt onto an iPad before slicing out his minute-42 `"no NDA"` answer. Pairing Moura's tape with Case `26-BK-11408` and Valeria's California UCC-1 lookup (`Merit Entertainment Bond & E&O`, Burbank counsel **Paul Lindgren, 52**) froze Becker's Episode 1 Moura hush-money edit and zero-release Rio masters without a dollar of libel litigation.
   - **APA Bias Strike Defeated (`Beats 212, 215`, Retiring `trg_s4_kstreet_rio_clip_smear`):** Defeated **Grant Halstead's** emergency APA bias strike against Priya's Sunnyvale paychecks via Maya's spotless commercial-DSP timecards, Judge Takahashi's sworn federal record (`18 U.S.C. 1833(b)`), and **Dennis's** Senate LDA proof that ICPA's "independent" economist **Dr. Alan Brenner** took `$240,000` in undisclosed ICPA/Alder funding. **Diane Okafor** denied the APA strike and mandated symmetric financial disclosures.
   - **House Commerce Rayburn Oversight (`Beats 213, 220, 223`, Planting `trg_s4_hill_oversight_subpoena_clock`):** Former DOJ litigator **Sharon Novak (49, House Energy & Commerce Chief Oversight Counsel)** demanded FTC/West 23rd records by April 7 citing Becker's Sky Harbor frame. **Arthur Glick's** stamped March 19-25 disclosure certificate blocked a compulsory subpoena vote without yielding a single notebook; at April 15's Rayburn corridor check, Roman's `$388`/`$342` economy stubs and certified **AZ-CP-27-0419** / **NY-CF-27-0884** dockets shifted Novak into principled, even-handed Row One surveillance (`"oversight cuts both ways"`).
   - **Accredited FTC Cameras & Brent Gallagher's K Street Comeback (`Beats 217, 219, 223-224`, Planting `trg_s4_eo_cut_and_dc_ambush_trap`):** Stripped of his Moura cut, **Nolan Becker** secured neutral First Amendment **FTC Media Pool Gallery credentials** inside April 16's hearing room; **Grant Halstead** installed **Brent Gallagher** (newly registered `"American Men's Wellness Coalition LLC"` listing Halstead's K Street suite) on the **10:30 AM April 16 opposition rebuttal**, backed by a **surprise non-NDA Scottsdale ex-Meridian member** tipped by Tarek in Beat 224.
   - **Adult Parity & Intimacy (`Beats 216, 221-222`):** Raw transatlantic exhaustion in Brussels was spoken and cleared honestly, earning a pre-logged, spotless Arlington reunion (`Beat 221 -> Beat 222` morning Potomac fog aftermath) with zero firewall breach.
3. **Active Conditional Triggers Entering Season 4 Act III / Finale (`5` Active, `0` Suppressed, `29` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - spotless through April 14 pre-logged Arlington visit; Hannah takes press row at 8:45 AM under transparency note)
   - `trg_s4_federal_behavioral_rulemaking` (`active` - **Friday April 16, 9:00 AM EDT FTC Behavioral-Design Panel + live Brussels EU DSA Rapporteur**)
   - `trg_s4_documentary_spotlight_temptation` (`active` - **Nolan Becker** holds accredited zero-release FTC Media Pool Gallery Pass)
   - `trg_s4_hill_oversight_subpoena_clock` (`active` - **Sharon Novak** watches from Row One at 9:00 AM checking both FTC neutrality and Gallagher's state dockets)
   - `trg_s4_eo_cut_and_dc_ambush_trap` (`active` - **10:30 AM Grant Halstead & Brent Gallagher** opposition rebuttal + **surprise non-NDA Scottsdale ex-Meridian member** under Becker's live cameras)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 15 Season 4 Act I checkpoint (beat_count == 208).
    # Auto-rebuild via build_chunk_15.py if beat_count != 208 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 208:
            import build_chunk_15

            build_chunk_15.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_15

        build_chunk_15.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 208, f"Expected Chunk 15 checkpoint beat_count == 208, got {engine.beat_count}"

    beats = build_chunk_16_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 16 (Beats 209-224), got {len(beats)}"

    chunk16_visible_words = 0
    chunk16_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=209):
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
        chunk16_visible_words += rec["visible_words"]
        chunk16_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 224, f"Expected 224 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 224, f"Expected 224 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Append Season 4 Act II chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_16_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 224 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-16 multi-hop QA)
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
        ("chunk16", build_chunk_16_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_17_handoff.md (Season 4 Act III & Finale Launchpad: Beats 225-240)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=17,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_17_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_ACT_2_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_16_SEASON_4_ACT_2_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk16_beats_added": 16,
        "chunk16_visible_words": chunk16_visible_words,
        "chunk16_words_with_notes": chunk16_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_act_3": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk16_multihop": qa_counts["chunk16"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 16 (SEASON 4 ACT II) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
