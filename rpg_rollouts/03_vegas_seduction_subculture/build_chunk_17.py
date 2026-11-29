#!/usr/bin/env python3
"""Build & Validate Chunk 17 - Season 4 Act III: 'Constitution Avenue & The Unvarnished Mirror' (Beats 225-240) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 16 Season 4 Act II checkpoint (beat_count == 224)
- Auto-rebuilds via build_chunk_16.py if beat_count != 224 for 100% deterministic reproducibility
- Advances 16 sequential Season 4 Act III beats (Beats 225-240, Fri Apr 16 - Mon Apr 26, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 en-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-4 scar and exact solvent checking ledger ($3,290 baseline -> $3,175
  after -$115 DC Metro, plain meals, and certified docket copies -> $4,095 after +$920 earned mid-April
  12-chair workshop net -> $3,950 after -$145 certified FTC hearing transcripts & public-record postage)
- Plays out the full Friday April 16 Washington DC FTC Behavioral-Design Technical Panel (Diane Okafor,
  live Brussels EU DSA Rapporteur Hendrik Vermeulen, Sharon Novak in Row One, Nolan Becker rolling live
  accredited Media Pool Gallery cameras, Priya Subramanian's clean 18 U.S.C. 1833(b) testimony, and
  Grant Halstead + Brent Gallagher's 10:30 AM ambush with deeply human non-NDA Scottsdale ex-Meridian
  witness Carl Hendricks)
- Explicitly retires `trg_s4_hill_oversight_subpoena_clock` and `trg_s4_eo_cut_and_dc_ambush_trap` once
  genuinely resolved on-screen in Beat 230, and plants 2 tightly plotted Season 4 Act III conditional
  triggers (`trg_s4_may_nprm_injunction_and_hill_rider`, `trg_s4_premiere_cut_and_scottsdale_reckoning`)
  leading straight into the Season 4 Finale (Chunk 18, Beats 241-256)
- Includes 1 deeply earned post-hearing consensual adult sensual sequence (Beat 231 -> Beat 232 morning
  fade-in aftermath) balancing 50% non-graphic soft-erotic prose with 50% crisp HBO fade-to-black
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


def _build_beats_225_228() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 225: Eight-Thirty on Constitution Avenue
    # (Fri Apr 16, 2027, 8:35 AM EDT / 5:35 AM MST / 12:35 UTC - FTC Hearing Corridor, DC)
    # =========================================================================
    p225 = (
        "Twelve hours and fifty-five minutes after Beat 224's dusk alerts, at Friday, April 16, 2027 at 8:35 AM EDT (5:35 AM MST, 12:35 UTC), spring glare crosses the marble corridor outside Federal Trade Commission Hearing Room 432 on Constitution Avenue. "
        "Five minutes ago Hannah Cole's Brussels-Washington dispatch went live on Pacific Monthly's front page under Arthur Glick's upfront transparency note, and fifteen feet away Hannah walks past toward the press-row check-in desk with her canvas satchel and zero personal glance across the marble so our bi-coastal firewall stays spotless under Sharon Novak's eye. "
        "Standing beside Priya Subramanian and Miriam Cho in my charcoal suit with no tie, my ringless left hand resting on our certified state-docket binder, I spot Brent Gallagher ushering a quiet thirty-seven-year-old stranger in an off-the-rack navy blazer carrying a worn gym tote through the opposition check-in door. "
        "Keeping my voice low and calm beside Miriam's elbow, I focus strictly on the morning ahead: "
        "\"Five minutes after Pacific Monthly hit the wire, zero glances across the press line, and Sharon Novak just walked past with her clerk carrying both certified state dockets. "
        "Before Diane Okafor calls the nine o'clock gavel, look thirty feet down the corridor by the opposition door: Brent Gallagher isn't flanked by some loud Strip promoter or a paid K Street actor. "
        "That guy in the off-the-rack navy jacket carrying a scuffed Tempe gym bag looks like an ordinary working man who paid real rent, which means ten-thirty is not going to be a cheap cartoon stunt. "
        "Priya, confirm your Schedule D and firmware slides are locked clean, and Miriam, tell me who just walked in with Gallagher.\""
    )
    s225 = "\n".join([
        "INT. FTC HEARING ROOM 432 CORRIDOR, WASHINGTON DC - MORNING",
        "",
        "Marble hums with reporters. HANNAH passes silently toward press check-in while SHARON NOVAK enters Room 432. Across the hall, BRENT GALLAGHER guides CARL HENDRICKS, 37, beside Roman, PRIYA SUBRAMANIAN, and MIRIAM CHO.",
        "",
        "ROMAN",
        "Five minutes after Pacific Monthly hit the wire, zero glances across the press line, and Sharon Novak just walked past with her clerk carrying both certified state dockets. Before Diane Okafor calls the nine o'clock gavel, look thirty feet down the corridor by the opposition door: Brent Gallagher isn't flanked by some loud Strip promoter or a paid K Street actor. That guy in the off-the-rack navy jacket carrying a scuffed Tempe gym bag looks like an ordinary working man who paid real rent, which means ten-thirty is not going to be a cheap cartoon stunt. Priya, confirm your Schedule D and firmware slides are locked clean, and Miriam, tell me who just walked in with Gallagher. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "ftc_hearing_room_432_corridor_dc", "emotional": "serene_braced_resolution -> sharp_human_vigilance"}, "Roman clocks Gallagher's plain-spoken Scottsdale witness and holds strict press-row firewall separation"),
        "",
        "MIRIAM CHO",
        "Checked the ten-thirty witness disclosure sheet FTC staff posted two minutes ago, Roman. Name is Carl Hendricks, thirty-seven, biomedical equipment technician out of Tempe, Arizona. Zero NDA on file, zero corporate payroll, and Grant Halstead transparently logged his economy Southwest ticket and one Arlington hotel night right on the coalition sheet so nobody can call him a hidden plant. "
        + sc("W", "person_or_agent", "npc_carl_hendricks", 50, {"location": "ftc_hearing_room_432_corridor_dc", "age": 37, "role": "tempe_biomedical_technician_former_meridian_member", "emotional": "guarded_sincere_dignity"}, "Carl Hendricks enters as Gallagher's disclosed non-NDA Scottsdale ex-Meridian witness"),
        "",
        "PRIYA SUBRAMANIAN",
        "Good, because a real working technician is ten times harder to answer than a slick lobbyist. My slides are locked onto the clerk's podium: strictly Judge Carol Takahashi's federal spoliation order, unsealed Schedule D showing twenty-two percent Hearth-to-Meridian conversion quotas, and SignalLoom's February twenty-fourth firmware patch two-point-four-point-one. Zero rhetoric, zero speculation. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "steady_technical_focus -> crisp_pre_hearing_poise"}, "Priya locks her strictly judicial Schedule D and v2.4.1 slide deck ahead of 9:00 AM"),
        "",
        "DIANE OKAFOR steps out briefly from Room 432 beside her clerk.",
        "",
        "DIANE OKAFOR",
        "Eight-forty-two, everyone. Brussels satellite feed with European Commission Digital Services Act Rapporteur Hendrik Vermeulen just tested green, Pacific Monthly's dispatch ran with a clean transparency header, and Sharon Novak is already seated in Row One. Nolan Becker's media-pool cameras are live along the east rail. Take your seats quietly at eight-fifty; we gavel sharp at nine. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "hannah_takes_press_row_under_830am_transparency_note_zero_corridor_overlap"}, "Hannah and Roman maintain spotless press-row firewall discipline under Sharon Novak's gaze", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "MIRIAM CHO",
        "Remember your own rule when we cross that doorway, Roman: do not treat Carl Hendricks like Brent Gallagher's puppet, because if Becker's lens catches you talking down to a tired technician from Tempe, K Street wins the morning before lunch.",
    ])
    b225 = {
        "turn_metadata": {
            "beat_id": 225,
            "scene_title": "Eight-Thirty on Constitution Avenue",
            "location_id": "ftc_hearing_room_432_corridor_dc",
            "in_world_timestamp": "2027-04-16T12:35:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 8:35 AM EDT / 5:35 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 55 minutes",
            "calendar_check": "Advances monotonically +12h55m from Beat 224 (2027-04-15T23:40Z -> 2027-04-16T12:35Z = Fri Apr 16, 8:35 AM EDT).",
            "why_cut_here": "Cuts right before entering Hearing Room 432 after unmasking Carl Hendricks as a genuinely ordinary Tempe biomedical technician rather than a cartoon villain.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Priya, and Miriam want to identify Gallagher's surprise Scottsdale witness and enter Room 432 cleanly without handing Sharon Novak or Nolan Becker a breach.",
                    "what_if_they_fail": "Underestimating Carl Hendricks as a hired stooge triggers a live-camera optics disaster at 10:30 AM.",
                    "why_now": "Twenty-five minutes remain until the 9:00 AM FTC + EU DSA gavel.",
                },
                "value_charge_flip": "tactical_anticipation: guarded -> sharpened_by_human_complication",
                "active_opposition_and_clock": "9:00 AM FTC gavel + live EU DSA feed + Sharon Novak in Row One + Nolan Becker's accredited cameras + Carl Hendricks disclosed for 10:30 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Gallagher brought an authentic, non-NDA Tempe working technician whose travel was legally disclosed, not a shady Strip operator. SHOULD: Honest consumer-protection rulemaking cannot treat a genuine lonely customer like collateral damage.",
            "pressure_and_dilemma": "Roman must respect Hannah's press-row firewall 15 feet away while recalibrating for a morally thorny 10:30 AM witness under live streaming lenses.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah's 8:30 AM dispatch dropped under transparency note; Hannah passes 15 feet away to press check-in with zero corridor contact."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Brussels EU DSA Rapporteur Hendrik Vermeulen tests live ahead of 9:00 AM gavel."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Nolan Becker's accredited Media Pool cameras are already set along Room 432's east rail."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak enters Row One carrying both certified state dockets and checking press neutrality."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Gallagher's surprise non-NDA Scottsdale witness is disclosed cleanly as Tempe technician Carl Hendricks (37)."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah's 8:30 AM Brussels-DC piece published under transparency note", "Carl Hendricks (37), Tempe biomedical equipment technician, is Gallagher's disclosed 10:30 AM witness with zero NDA", "Checking sits at $3,290"],
                    "falsely_believes": ["None yet; waits to hear Carl's exact story at 10:30 AM"],
                    "hides": ["Nothing from Priya or Miriam; maintains zero corridor interaction with Hannah"],
                    "must_not_know": ["What Carl plans to say about his divorce or lost spring dues until 10:30 AM"],
                    "nested_tom": ["Roman sees immediately that Halstead chose an ordinary working man specifically to make Roman look elitist on camera if Roman pushes back harshly."],
                },
                "npc_miriam_cho": {
                    "knows": ["Halstead transparently logged Carl's economy travel on the coalition disclosure form", "Sharon Novak pulled AZ-CP-27-0419 and NY-CF-27-0884 yesterday"],
                    "falsely_believes": ["Carl may still have been coached on legal talking points by Gallagher"],
                    "hides": ["Quiet tension over how Becker will cut the 10:30 AM exchange"],
                    "must_not_know": ["Carl's exact private resentment over Meridian shutting down"],
                    "nested_tom": ["Miriam knows Roman's instinct to respect ordinary working men is his strongest shield against Becker's cameras."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her slides rely strictly on Judge Takahashi's public order, Schedule D, and firmware v2.4.1", "Her conditional Seattle panel awaits clean April 16 closure"],
                    "falsely_believes": ["Halstead will wait until 10:30 AM to challenge her testimony"],
                    "hides": ["Dry palms before stepping onto a federal panel"],
                    "must_not_know": ["That Halstead plans a procedural interruption during her 9:05 AM deck"],
                    "nested_tom": ["Priya trusts Roman's calm presence beside her at the witness table."],
                },
            },
            "cause_and_effect": "Tarek's Beat 224 tip warned of a surprise non-NDA Scottsdale witness -> Because Miriam checks the 8:30 AM FTC witness disclosure sheet in the corridor -> Roman and Miriam identify Tempe technician Carl Hendricks before entering Room 432 and recognize Halstead's subtle human-optics trap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Dismisses Gallagher's witness as a paid shill and promises to destroy him on cross.",
                    "original_chosen_reaction": "Immediately warns Roman that Carl Hendricks is a transparently disclosed working technician and that talking down to him hands K Street the morning.",
                    "new_light_reframe": "Elevates the 10:30 AM confrontation from cheap courtroom melodrama into a genuine moral and human test.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('Checked the ten-thirty witness disclosure sheet', 'transparently logged his economy Southwest ticket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand steady on his certified binder; alert respect for a working man in an off-the-rack jacket.",
                    "whole_life_pressure": "Paid $730 self-funded DC economy travel ($3,290 checking); Marcus holding Scottsdale solo.",
                    "sensory_perceptions": {"sight": "Hannah passing cleanly toward press check-in; Carl Hendricks clutching a scuffed gym tote beside Gallagher.", "hearing": "Echoing heels on marble; murmur of reporters checking microphones.", "touch_and_kinesthetics": "Cool wool suit cuff, crisp tabbed binder spine.", "smell": "Floor polish and burnt lobby coffee.", "taste": "Plain water from Arlington."},
                    "triggered_memories": ["Beat 65 Evan Prieto walking into Ray's roastery angry and honest; Beat 197 Walter holding his phone."],
                    "emotions": {"surface_emotion": "sharp_human_vigilance", "hidden_underlying_emotion": "quiet_respect_for_hard_truths"},
                    "needs": ["Honor Hannah's press firewall", "Deliver clean 9:00 AM testimony", "Meet Carl Hendricks honestly at 10:30 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former NY AG deputy sizing up the opposition witness's credibility in five seconds flat.",
                    "whole_life_pressure": "Chambers Street practice waiting back in Manhattan; zero client overlap errors allowed.",
                    "sensory_perceptions": {"sight": "Carl Hendricks's plain off-the-rack blazer beside Brent Gallagher's tailored navy wool.", "hearing": "Diane Okafor calling witnesses toward Room 432.", "touch_and_kinesthetics": "Leather briefcase handle cool in her palm.", "smell": "Marble corridor dust.", "taste": "Black coffee from Foggy Bottom."},
                    "triggered_memories": ["Beat 104 Hearing Room Two in Las Vegas before Nadia Osei entered."],
                    "emotions": {"surface_emotion": "razor_litigator_alertness", "hidden_underlying_emotion": "respect_for_halstead_choosing_an_authentic_witness"},
                    "needs": ["Keep Roman calibrated for human empathy rather than combative cross-examination"],
                    "intentions": "Take counsel seat directly behind Roman and Priya at 8:50 AM.",
                    "internal_monologue": "Halstead actually got smart after losing Dr. Brenner. No paid economist, just a real technician from Tempe. Roman has to answer the man, not the lobbyist.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Analytical focus keeping career anxiety strictly partitioned behind her slides.",
                    "whole_life_pressure": "Zero-severance Alder firing; conditional Seattle acoustics panel waiting on clean April 16 close.",
                    "sensory_perceptions": {"sight": "USB backup tucked cleanly in her blazer pocket; press photographers filing inside.", "hearing": "Diane Okafor confirming the Brussels feed is green.", "touch_and_kinesthetics": "Smooth metal clasp of her laptop sleeve.", "smell": "Fresh paper printouts.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 185 Judge Takahashi upholding 18 U.S.C. 1833(b)."],
                    "emotions": {"surface_emotion": "crisp_pre_hearing_poise", "hidden_underlying_emotion": "quiet_determination_to_let_math_speak"},
                    "needs": ["Deliver spotless 9:00 AM testimony without editorializing"],
                    "intentions": "Walk to the witness table and verify her slide clicker with the clerk.",
                    "internal_monologue": "Schedule D, firmware two-point-four-point-one, and Judge Takahashi's order. Keep every sentence strictly verifiable.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined press-row armor keeping personal warmth completely invisible inside Constitution Avenue.",
                    "whole_life_pressure": "Claire's 30% Q2 travel cut; solo DC-Brussels filing deadline right after hearing closes.",
                    "sensory_perceptions": {"sight": "Press row folding chairs inside Room 432.", "hearing": "Reporters reading her 8:30 AM Brussels-DC piece aloud.", "touch_and_kinesthetics": "Capped felt-tip pen resting on her legal pad.", "smell": "Warm broadcast lighting.", "taste": "Plain seltzer."},
                    "triggered_memories": ["Beat 120 sitting behind the press rail in Las Vegas."],
                    "emotions": {"surface_emotion": "cool_reporter_focus", "hidden_underlying_emotion": "fierce_pride_in_unbought_work"},
                    "needs": ["Cover the 9:00 AM and 10:30 AM panels with spotless neutrality"],
                    "intentions": "Take seat four on the press bench at 8:45 AM under Pacific Monthly's published transparency note.",
                    "internal_monologue": "Eight-thirty dispatch is live, transparency note sits right at the top, and Sharon Novak is in Row One. Strictly notebook and pen until gavel.",
                    "offscreen_activity": "Checks in cleanly at the FTC press bench and opens her blank hearing pad without looking back toward the corridor.",
                },
            ],
        },
        "screenplay_beat": {"script": s225},
        "player_handoff": {
            "active_dilemma": "Twenty-five minutes before the 9:00 AM gavel, Gallagher's surprise witness turns out to be an ordinary, transparently disclosed Tempe technician named Carl Hendricks rather than a cartoon shill.",
            "prompt": "Take your seat beside Priya Subramanian inside FTC Hearing Room 432 at 9:00 AM sharp as Diane Okafor connects Brussels live and Grant Halstead tests Priya's testimony under Sharon Novak's Row One eyes.",
        },
    }
    beats.append((p225, b225))

    # =========================================================================
    # BEAT 226: The Brussels Feed and Row One
    # (Fri Apr 16, 2027, 9:05 AM EDT / 3:05 PM CEST / 13:05 UTC - FTC Hearing Room 432, DC)
    # =========================================================================
    p226 = (
        "Thirty minutes later at Friday, April 16 at 9:05 AM EDT (3:05 PM CEST in Brussels, 13:05 UTC), bright broadcast lights hum over FTC Hearing Room 432. "
        "Diane Okafor presides from the raised walnut dais while European Commission Digital Services Act Rapporteur Hendrik Vermeulen (fifty-one, crisp spectacles, Brussels office backdrop) appears live on the massive wall monitor; Sharon Novak watches razor-still from Row One beside her stenographic clerk, Hannah sits behind the press bench with her pen moving steadily, and Nolan Becker's accredited Media Pool cameras track quietly along the east rail. "
        "Three minutes into Priya Subramanian's clean technical walkthrough of Schedule D's twenty-two percent Hearth-to-Meridian churn quota and SignalLoom's post-litigation firmware wipe, Grant Halstead interrupts sharply from the opposition counsel table waving a printed copy of Hannah's eight-thirty a.m. Pacific Monthly dispatch and accusing FTC staff of staging a coordinated magazine showcase. "
        "Sitting beside Priya at the witness table with my ringless left hand flat on oak, I wait strictly until Diane Okafor nods permission before speaking flatly into the microphone without raising my pitch half a note: "
        "\"With the Chair's permission, let the public record reflect two verifiable facts before Mr. Halstead turns an engineering slide into press theater. "
        "First, Ms. Subramanian's screen displays strictly Judge Carol Takahashi's certified Northern District of California spoliation order and New York Supreme Court's unsealed Schedule D, both public judicial records weeks before this morning's newsstand. "
        "Second, I paid three hundred eighty-eight dollars economy airfare and three hundred forty-two dollars in Arlington out of my own checking account, Pacific Monthly's general counsel logged every compliance line ahead of time, and neither Ms. Subramanian nor I previewed a syllable of today's press. "
        "Please let the engineer finish her firmware checksum diff for both Washington and Brussels.\""
    )
    s226 = "\n".join([
        "INT. FTC HEARING ROOM 432, WASHINGTON DC - MORNING",
        "",
        "Dais microphones glow beneath live Brussels video of HENDRIK VERMEULEN, 51. SHARON NOVAK takes notes in Row One; HANNAH writes on the press bench; NOLAN BECKER tracks lens from the east gallery. GRANT HALSTEAD cuts across PRIYA SUBRAMANIAN's slide.",
        "",
        "GRANT HALSTEAD",
        "Point of administrative order, Chair Okafor! Thirty minutes before this gavel dropped, Pacific Monthly published a sweeping transatlantic attack written by Mr. Halek's personal companion echoing the exact slides Ms. Subramanian is projecting right now! Under the Administrative Procedure Act, how is this panel anything other than a coordinated press launch?! "
        + sc("M", "person_or_agent", "npc_grant_halstead", 25, {"emotional": "razor_polite_poise -> tactical_procedural_aggression"}, "Halstead interrupts Priya's slides waving Hannah's 8:30 AM dispatch to bait a press-collusion flare-up in front of Sharon Novak"),
        "",
        "Diane Okafor taps her microphone switch cleanly, gesturing once toward Roman.",
        "",
        "ROMAN",
        "With the Chair's permission, let the public record reflect two verifiable facts before Mr. Halstead turns an engineering slide into press theater. First, Ms. Subramanian's screen displays strictly Judge Carol Takahashi's certified Northern District of California spoliation order and New York Supreme Court's unsealed Schedule D, both public judicial records weeks before this morning's newsstand. Second, I paid three hundred eighty-eight dollars economy airfare and three hundred forty-two dollars in Arlington out of my own checking account, Pacific Monthly's general counsel logged every compliance line ahead of time, and neither Ms. Subramanian nor I previewed a syllable of today's press. Please let the engineer finish her firmware checksum diff for both Washington and Brussels. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "ftc_hearing_room_432_dc", "emotional": "sharp_human_vigilance -> flat_federal_composure"}, "Roman defuses Halstead's press-collusion ambush strictly with certified judicial dates and self-funded economy stubs"),
        "",
        "DIANE OKAFOR",
        "Objection overruled, Mr. Halstead; your allotted opposition rebuttal begins at ten-thirty sharp, and House oversight staff already verified our vetting logs on April seventh. Continue, Ms. Subramanian.",
        "",
        "PRIYA SUBRAMANIAN",
        "Thank you, Director Okafor. Slide four shows SignalLoom's publicly certified FCC hardware filing F-C-C-I-D-S-L-M-four-zero-nine beside their silent February twenty-fourth firmware build two-point-four-point-one, pushed ten hours after litigation began to scrub the M-R-D-R-E-T churn tag linking cancelled dating-app subscribers directly into prepaid biometric exit traps. Under Eighteen U-S-C Section Eighteen-Thirty-Three-B, those hashes stand authenticated in federal court. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "priya_enters_schedule_d_and_v241_live_into_joint_ftc_eu_dsa_record"}, "Priya places verified Schedule D and firmware v2.4.1 hashes cleanly onto the joint US-EU rulemaking record", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "From Brussels, Director Okafor: European Commission enforcement teams verified identical cross-platform churn retention pipelines across three member states last week under Digital Services Act Article Twenty-Five. Mr. Halek, before we move to industry rebuttal, Europe wants one direct answer from someone who actually taught persuasion mechanics for money: where does legitimate social coaching end and unlawful behavioral coercion begin?",
    ])
    b226 = {
        "turn_metadata": {
            "beat_id": 226,
            "scene_title": "The Brussels Feed and Row One",
            "location_id": "ftc_hearing_room_432_dc",
            "in_world_timestamp": "2027-04-16T13:05:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 9:05 AM EDT / 3:05 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 225 (2027-04-16T12:35Z -> 13:05Z = Fri Apr 16, 9:05 AM EDT).",
            "why_cut_here": "Cuts right as Brussels EU DSA Rapporteur Hendrik Vermeulen puts the defining transatlantic behavioral-design question directly onto Roman's microphone.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halstead tries to derail Priya's slides by waving Hannah's 8:30 AM article in front of Sharon Novak; Roman and Priya want the verified engineering record locked cleanly before Brussels.",
                    "what_if_they_fail": "Novak reopens the Hill press-collusion inquiry and Priya's technical record gets drowned in partisan noise.",
                    "why_now": "Live cameras and Brussels' 3:05 PM satellite link are rolling simultaneously.",
                },
                "value_charge_flip": "panel_authority: contested -> transatlantic_policy_gravity",
                "active_opposition_and_clock": "Grant Halstead's live procedural disruption + Sharon Novak taking notes in Row One + Nolan Becker filming every blink + 10:30 AM rebuttal ticking closer.",
                "someone_behaves_badly": "Grant Halstead deliberately interrupts Priya Subramanian mid-slide waving Hannah's 8:30 AM dispatch to provoke an angry reaction from Roman in front of Sharon Novak and Becker's cameras.",
            },
            "core_problem": "IS: Halstead attempts to weaponize Hannah's legitimate 8:30 AM reporting to taint Priya's sworn engineering evidence. SHOULD: Federal rulemaking must judge verifiable telemetry and judicial records rather than manufactured guilt-by-association.",
            "pressure_and_dilemma": "If Roman defends Hannah emotionally, he validates Halstead's optics trap; if he stays flat and procedural, he protects both Hannah's masthead and Priya's Seattle future.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Halstead attacks Hannah's 8:30 AM dispatch live; Roman cites strictly Arthur's pre-logged compliance without glancing toward the press bench."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Priya authenticates Schedule D and v2.4.1 live as Brussels EU DSA Rapporteur Hendrik Vermeulen links US and EU enforcement."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's accredited gallery cameras capture Halstead's interruption failing to rattle Roman."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak watches closely from Row One as Okafor confirms FTC vetting logs already cleared April 7."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Halstead reserves Brent Gallagher and Carl Hendricks for 10:30 AM sharp."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Priya's slides entered Schedule D and v2.4.1 cleanly onto the joint US-EU record", "Vermeulen just asked where legitimate coaching ends and unlawful behavioral coercion begins", "Hannah is taking notes behind the press rail without flinching"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing; keeps every answer inside public judicial records"],
                    "must_not_know": ["What Sharon Novak is writing in her Row One margin notes"],
                    "nested_tom": ["Roman recognizes Halstead interrupted Priya hoping to make Roman snap emotionally on Becker's lens."],
                },
                "npc_grant_halstead": {
                    "knows": ["Okafor overruled his APA point-of-order cleanly", "Carl Hendricks waits quietly for 10:30 AM"],
                    "falsely_believes": ["Sharon Novak still views Roman's relationship with Hannah as an active Hill subpoena hook"],
                    "hides": ["Annoyance that Roman answered with $388/$342 receipts instead of indignation"],
                    "must_not_know": ["That Novak already checked Roman's receipts yesterday in Rayburn AND pulled Gallagher's state dockets"],
                    "nested_tom": ["Halstead assumes Carl Hendricks's working-class sincerity at 10:30 AM will fracture Roman's cool demeanor."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her core engineering deck cleared onto both US and EU records cleanly", "Vermeulen corroborated identical churn patterns in three EU states"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet relief that her slides landed clean without a single technical rebuttal"],
                    "must_not_know": ["When the Seattle startup will email next week"],
                    "nested_tom": ["Priya sees how cleanly Roman absorbed Halstead's hit without pulling focus off her data."],
                },
            },
            "cause_and_effect": "Hannah's 8:30 AM Brussels-DC dispatch published under transparency note -> Because Halstead tries waving it mid-slide to bait Roman in front of Sharon Novak -> Roman shuts it down flatly with judicial dates and economy receipts, letting Priya lock Schedule D and v2.4.1 into the joint US-EU record and drawing Hendrik Vermeulen's defining policy question.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halstead",
                    "obvious_cliche_reaction": "Sits politely waiting his turn until 10:30 AM.",
                    "original_chosen_reaction": "Interrupts Priya mid-slide waving Hannah's 8:30 AM article to test whether Roman or Novak will take the press-collusion bait live.",
                    "new_light_reframe": "Shows real Washington procedural hardball and forces Roman to win through boring, verifiable receipts rather than speeches.",
                    "voice_fingerprint_check": "Pure Grant Halstead ('Point of administrative order', 'Under the Administrative Procedure Act').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Vegas stage-command reflex stays completely parked; speaks slowly for the stenographer, not the cameras.",
                    "whole_life_pressure": "Sharon Novak in Row One; 10:30 AM rebuttal ticking 85 minutes away.",
                    "sensory_perceptions": {"sight": "Red broadcast tally light on Becker's gallery camera; Vermeulen's cool European gaze on the wall screen.", "hearing": "Subtle rustle of Novak's pen on legal pad; crisp hum of dais speakers.", "touch_and_kinesthetics": "Warm oak tabletop under his bare left hand.", "smell": "Warm projector vents.", "taste": "Cool tap water."},
                    "triggered_memories": ["Beat 184 testifying flat under federal oath before Judge Carol Takahashi."],
                    "emotions": {"surface_emotion": "flat_federal_composure", "hidden_underlying_emotion": "grave_responsibility_answering_vermeulen_honestly"},
                    "needs": ["Draw an honest, enforceable behavioral-design boundary without preaching"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep engineering pride surfacing now that her evidence survived K Street's first strike.",
                    "whole_life_pressure": "Conditional Seattle startup panel awaiting clean April 16 conclusion.",
                    "sensory_perceptions": {"sight": "Green waveform diff projected twenty feet wide behind her.", "hearing": "Vermeulen confirming EU member-state matches.", "touch_and_kinesthetics": "Cool slide clicker resting flat beside her glass.", "smell": "Air-conditioned hearing room.", "taste": "Dry mint."},
                    "triggered_memories": ["Beat 138 taking Miriam's card on Broadway for four minutes and forty seconds."],
                    "emotions": {"surface_emotion": "calm_engineering_precision", "hidden_underlying_emotion": "quiet_vindication"},
                    "needs": ["Keep the panel anchored in verifiable technical facts"],
                    "intentions": "Support Roman's behavioral distinction if asked follow-up questions on data telemetry.",
                    "internal_monologue": "Halstead had zero technical rebuttal to v2.4.1, so he waved a newspaper instead. Now it is on the record in both Washington and Brussels.",
                },
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Beltway habit of testing agency nerves early to preserve appellate grounds.",
                    "whole_life_pressure": "42 ICPA platform general counsels watching the livestream; Dr. Brenner already struck last month.",
                    "sensory_perceptions": {"sight": "Diane Okafor unmoved behind the dais; Carl Hendricks seated calmly beside Brent Gallagher.", "hearing": "Roman reciting $388 and $342 out loud like a bookkeeper.", "touch_and_kinesthetics": "Crisp printed copy of Pacific Monthly under his palm.", "smell": "Dry wool and printer toner.", "taste": "Bitter espresso."},
                    "triggered_memories": ["Beat 215 Okafor exposing Dr. Brenner's $240k ICPA funding."],
                    "emotions": {"surface_emotion": "tactical_procedural_aggression", "hidden_underlying_emotion": "cold_calculation_for_ten_thirty"},
                    "needs": ["Preserve APA bias record and set up Carl Hendricks for maximum impact at 10:30 AM"],
                    "intentions": "Let Vermeulen press Roman on small-business overreach before unveiling Carl Hendricks.",
                    "internal_monologue": "Fine, Okafor won't bite on the article. Let's see how smoothly Halek talks once a real divorced technician from Tempe sits under those same cameras.",
                },
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Strict administrative-law rigor shielding every syllable for D.C. Circuit review.",
                    "whole_life_pressure": "House oversight counsel sitting twelve feet in front of her dais.",
                    "sensory_perceptions": {"sight": "Sharon Novak listening calmly in Row One without interrupting.", "hearing": "Vermeulen's clear Brussels audio feed.", "touch_and_kinesthetics": "Smooth wood gavel resting beside her blotter.", "smell": "Old federal leather chairs.", "taste": "Plain black tea."},
                    "triggered_memories": ["Beat 215 locking symmetric disclosure rules on the record."],
                    "emotions": {"surface_emotion": "crisp_administrative_command", "hidden_underlying_emotion": "quiet_satisfaction_that_record_is_bulletproof"},
                    "needs": ["Keep panel strictly within Section 5 and Section 18 statutory scope"],
                    "intentions": "Let Roman answer Vermeulen's behavioral-line question cleanly.",
                    "internal_monologue": "Roman didn't take Halstead's bait and didn't even glance at the press row. Sharon Novak saw every second of it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s226},
        "player_handoff": {
            "active_dilemma": "EU DSA Rapporteur Hendrik Vermeulen just asked you live before Washington, Brussels, Sharon Novak, and Nolan Becker's cameras to draw the exact enforceable line between honest social coaching and unlawful behavioral coercion without chilling ordinary small businesses.",
            "prompt": "Answer Hendrik Vermeulen's defining behavioral-design question under federal oath with zero Vegas spin and zero preaching.",
        },
    }
    beats.append((p226, b226))

    # =========================================================================
    # BEAT 227: Twelve Chairs Under Federal Microphones
    # (Fri Apr 16, 2027, 9:42 AM EDT / 3:42 PM CEST / 13:42 UTC - FTC Hearing Room 432, DC)
    # =========================================================================
    p227 = (
        "Thirty-seven minutes later at Friday, April 16 at 9:42 AM EDT (13:42 UTC), the room stays utterly quiet as I lean two inches toward the brass witness microphone, keeping my bare left hand visible on oak while Nolan Becker's east-gallery lens holds steady and Sharon Novak listens intently from Row One. "
        "Instead of dodging my old Vegas past or lecturing Brussels with noble slogans, I answer Hendrik Vermeulen's hard policy question straight from lived mechanics: "
        "\"I am not sitting here pretending I invented virtue, Mr. Vermeulen. "
        "Three years ago in Las Vegas and Rio I charged lonely men four thousand dollars a weekend to memorize scripts and chase status in loud rooms, and I shut that business down because every man who graduated still went home feeling invisible. "
        "So here is the bright, enforceable line that protects honest small clubs and therapists without needing government mind-readers: honest craft gets paid only when a person stops needing you and walks out the door free. "
        "Unlawful behavioral coercion runs the opposite business model: undisclosed cross-platform churn brokerage like Schedule D's twenty-two percent quota, artificial scarcity throttling timed right before billing renewal, and punitive biometric exit scores designed to fine a human being four thousand two hundred dollars the week he finally builds a real life outside the subscription. "
        "Regulate the hidden brokerage, the deceptive billing lock, and the unbonded exit ransom, not grown adults choosing where to sit on a Tuesday night.\""
    )
    s227 = "\n".join([
        "INT. FTC HEARING ROOM 432, WASHINGTON DC - MORNING",
        "",
        "Broadcast light holds on Roman's bare left hand resting flat on oak. HENDRIK VERMEULEN leans forward on the Brussels monitor while SHARON NOVAK underlines two lines in Row One.",
        "",
        "ROMAN",
        "I am not sitting here pretending I invented virtue, Mr. Vermeulen. Three years ago in Las Vegas and Rio I charged lonely men four thousand dollars a weekend to memorize scripts and chase status in loud rooms, and I shut that business down because every man who graduated still went home feeling invisible. So here is the bright, enforceable line that protects honest small clubs and therapists without needing government mind-readers: honest craft gets paid only when a person stops needing you and walks out the door free. Unlawful behavioral coercion runs the opposite business model: undisclosed cross-platform churn brokerage like Schedule D's twenty-two percent quota, artificial scarcity throttling timed right before billing renewal, and punitive biometric exit scores designed to fine a human being four thousand two hundred dollars the week he finally builds a real life outside the subscription. Regulate the hidden brokerage, the deceptive billing lock, and the unbonded exit ransom, not grown adults choosing where to sit on a Tuesday night. "
        + sc("M", "person_or_agent", "pc_roman", 25, {"emotional": "flat_federal_composure -> lucid_unvarnished_craft"}, "Roman owns his Vegas past and delivers a bright, non-paternalistic behavioral-design standard to Washington and Brussels"),
        "",
        "HENDRIK VERMEULEN (ON SCREEN)",
        "Clear, narrow, and legally operational, Mr. Halek: disclosure of cross-platform churn brokerage, prohibition of synthetic engagement throttling tied to billing cycles, and unconditional statutory exit freedom without biometric penalty scoring. Brussels can harmonize that exact three-part test directly into Digital Services Act guidance without policing private adult speech. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "us_and_eu_adopt_romans_three_part_behavioral_design_bright_line"}, "Vermeulen adopts Roman's three-part operational bright line into live US-EU rulemaking alignment", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "In the east gallery, NOLAN BECKER signals quietly to his second camera operator to widen onto Row One.",
        "",
        "DIANE OKAFOR",
        "Thank you, Mr. Halek and Ms. Subramanian. Both your sworn declarations, the certified California spoliation order, and our supplemental state enforcement appendix are entered in full. We take a strict twenty-minute administrative recess before ten-thirty opposition rebuttal from Mr. Grant Halstead and the American Men's Wellness Coalition.",
        "",
        "The gavel drops cleanly. As commissioners file out, SHARON NOVAK pauses six feet from Roman's table without crossing counsel boundaries.",
        "",
        "SHARON NOVAK",
        "Zero slogans, zero press glances, and a narrow statutory boundary even a skeptical defense lawyer can read, Mr. Halek. Stay right inside that lane at ten-thirty, because I noticed Mr. Gallagher brought a quiet man in a plain blazer who does not look like a K Street regular. "
        + sc("M", "person_or_agent", "npc_sharon_novak", 25, {"emotional": "even_handed_oversight -> dry_earned_professional_respect"}, "Sharon Novak notes Roman's spotless statutory discipline and zero press-row theater from Row One"),
        "",
        "MIRIAM CHO",
        "Twenty minutes, Roman. Drink plain water and clear your head, because Brent Gallagher is about to put Carl Hendricks under those exact lenses.",
    ])
    b227 = {
        "turn_metadata": {
            "beat_id": 227,
            "scene_title": "Twelve Chairs Under Federal Microphones",
            "location_id": "ftc_hearing_room_432_dc",
            "in_world_timestamp": "2027-04-16T13:42:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 9:42 AM EDT / 3:42 PM CEST",
        },
        "author_simulation": {
            "time_step_duration": "37 minutes",
            "calendar_check": "Advances monotonically +37m from Beat 226 (2027-04-16T13:05Z -> 13:42Z = Fri Apr 16, 9:42 AM EDT).",
            "why_cut_here": "Cuts on the 20-minute recess right after Roman lands the defining US-EU bright line and Sharon Novak subtly signals respect while warning about the quiet man in the plain blazer.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to give Washington and Brussels a crisp, non-paternalistic behavioral standard rooted in real freedom rather than moralizing; Vermeulen and Novak test whether his rule survives real-world scrutiny.",
                    "what_if_they_fail": "Vague anti-tech rhetoric hands Halstead an easy First Amendment / APA strike.",
                    "why_now": "Vermeulen is live from Brussels and the 10:30 AM opposition rebuttal sits 48 minutes away.",
                },
                "value_charge_flip": "regulatory_clarity: vulnerable -> anchored_in_three_part_bright_line",
                "active_opposition_and_clock": "20-minute recess before 10:30 AM Brent Gallagher & Carl Hendricks opposition rebuttal under Nolan Becker's accredited cameras.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Critics claim regulating loneliness-monetization apps means policing ordinary adult socialization. SHOULD: Clear rules can target undisclosed churn brokerage, deceptive billing throttling, and biometric exit ransoms while leaving honest human rooms completely free.",
            "pressure_and_dilemma": "Roman's exact principle ('honest craft lets people walk out free') is about to be stress-tested face-to-face by a man who genuinely wanted to stay inside Meridian's Scottsdale room.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman delivers his full 9:42 AM testimony with zero glances toward Hannah's press bench, witnessed directly by Sharon Novak."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Vermeulen adopts Roman's three-part operational test directly into transatlantic DSA harmonization."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker widens his second camera onto Novak's Row One reaction, realizing this hearing has real documentary stakes."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Novak explicitly notes Roman's zero press-row theater and narrow statutory discipline."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Twenty-minute recess opens directly onto Gallagher and Carl Hendricks's 10:30 AM rebuttal."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Vermeulen endorsed his three-part bright line for US-EU harmonization", "Sharon Novak respected his statutory precision and zero press glances", "Carl Hendricks takes the mic in 20 minutes"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Carl's exact divorce timeline or how much prepaid spring tuition Carl lost on March 1"],
                    "nested_tom": ["Roman realizes Sharon Novak's dry warning about Carl means even a seasoned DOJ prosecutor senses Carl isn't a fake lobbyist."],
                },
                "npc_sharon_novak": {
                    "knows": ["Roman stayed 100% inside verifiable mechanics with zero press-row collusion", "Her clerk holds certified copies of AZ-CP-27-0419 and NY-CF-27-0884"],
                    "falsely_believes": ["Gallagher's Scottsdale witness may actually have a clean complaint against state overreach"],
                    "hides": ["Her intention to close the West 23rd inquiry if the 10:30 AM session stays equally clean"],
                    "must_not_know": ["That Gallagher never told Carl Hendricks about Schedule D or the missing Arizona surety bond"],
                    "nested_tom": ["Novak respects that Roman did not pander to Becker's gallery lenses."],
                },
            },
            "cause_and_effect": "Vermeulen asked Roman for an enforceable policy boundary -> Because Roman owns his Rio past and draws a narrow three-part line targeting hidden churn brokerage, deceptive throttling, and biometric exit locks -> Brussels aligns with Washington and Sharon Novak's skepticism shifts toward genuine professional respect right before the 10:30 AM ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sharon_novak",
                    "obvious_cliche_reaction": "Dramatically tears up her subpoena folder and apologizes to Roman.",
                    "original_chosen_reaction": "Delivers two crisp, unsentimental sentences of DOJ-style approval while warning Roman that Gallagher's plain-spoken witness does not look like a K Street regular.",
                    "new_light_reframe": "Preserves Novak's fierce institutional independence and raises the stakes for 10:30 AM.",
                    "voice_fingerprint_check": "Pure Sharon Novak ('Zero slogans, zero press glances', 'narrow statutory boundary even a skeptical defense lawyer can read').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded calm from naming the exact truth of his craft without performance.",
                    "whole_life_pressure": "Twenty minutes until 10:30 AM opposition rebuttal; checking $3,290.",
                    "sensory_perceptions": {"sight": "Sharon Novak capping her pen in Row One; Carl Hendricks sitting quietly by the back bench.", "hearing": "Chairs scraping as gallery attendees stretch during recess.", "touch_and_kinesthetics": "Cool glass of water on the witness table.", "smell": "Dry paper and warm lights.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 13 owning Rio on Hannah's recorder; Beat 192 walnut bar rail."],
                    "emotions": {"surface_emotion": "lucid_unvarnished_craft", "hidden_underlying_emotion": "braced_empathy_for_ten_thirty"},
                    "needs": ["Stay grounded through recess and listen cleanly to Carl Hendricks at 10:30 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sharon_novak",
                    "entity_type": "human",
                    "unconscious_effects": "Fourteen years of DOJ prosecutorial fairness noticing who actually sticks to evidence.",
                    "whole_life_pressure": "Subcommittee chair expecting her afternoon memo on FTC neutrality.",
                    "sensory_perceptions": {"sight": "Roman's bare left hand flat beside certified state binders.", "hearing": "Low recess murmur across Room 432.", "touch_and_kinesthetics": "Crisp stiff folder edge under her thumb.", "smell": "Federal courtroom walnut.", "taste": "Cold black coffee."},
                    "triggered_memories": ["Beat 223 Rayburn marble corridor checking Roman's $388 economy stub."],
                    "emotions": {"surface_emotion": "dry_earned_professional_respect", "hidden_underlying_emotion": "sharp_curiosity_about_gallaghers_rebuttal"},
                    "needs": ["Observe the 10:30 AM rebuttal with total impartiality before closing or pivoting her oversight memo"],
                    "intentions": "Return to Row One at 10:25 AM with her clerk's state docket folder open.",
                    "internal_monologue": "He owned Rio in two flat sentences and never looked at Pacific Monthly's bench once. Now let's see what Brent Gallagher and that quiet technician from Tempe actually bring.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Protective precision keeping her tabs on AZ-CP-27-0419 and Suite 820 ready without rushing.",
                    "whole_life_pressure": "Protecting both Roman's record and Priya's clean closure ahead of Seattle.",
                    "sensory_perceptions": {"sight": "Yellow sticky tabs marking Schedule D and Valeria's Arizona LLC sheet.", "hearing": "Becker's crew swapping memory cards quietly in the east gallery.", "touch_and_kinesthetics": "Cool silver pen between her fingers.", "smell": "Warm electronics.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 217 Valeria reading Suite 820, 1700 K Street NW over speakerphone."],
                    "emotions": {"surface_emotion": "calm_tactical_readiness", "hidden_underlying_emotion": "alertness_to_carl_hendricks_authenticity"},
                    "needs": ["Keep certified state dockets and Suite 820 proof ready for surrebuttal without turning mean toward Carl"],
                    "intentions": "Hand Roman the exact page tabs during recess.",
                    "internal_monologue": "Good testimony, clean Brussels buy-in, and Novak liked it. Ten-thirty is where Gallagher tries to flip the room emotionally.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s227},
        "player_handoff": {
            "active_dilemma": "Washington, Brussels, and Row One respected your three-part behavioral bright line, and the 20-minute recess closes directly into Grant Halstead, Brent Gallagher, and Tempe technician Carl Hendricks's 10:30 AM live-camera rebuttal.",
            "prompt": "Take your observation seat inside FTC Hearing Room 432 at 10:32 AM as Brent Gallagher introduces Carl Hendricks under Nolan Becker's cameras.",
        },
    }
    beats.append((p227, b227))

    # =========================================================================
    # BEAT 228: Ten-Thirty: The Man from Tempe
    # (Fri Apr 16, 2027, 10:32 AM EDT / 7:32 AM MST / 14:32 UTC - FTC Hearing Room 432, DC)
    # =========================================================================
    p228 = (
        "Fifty minutes later at Friday, April 16 at 10:32 AM EDT (14:32 UTC), Diane Okafor gavels the opposition rebuttal open as Grant Halstead and Brent Gallagher take the brass microphones beside Tempe biomedical technician Carl Hendricks (thirty-seven, scuffed collar, honest tired lines around his eyes), while Nolan Becker's east-gallery zoom lens rotates directly onto my face in the second row waiting for a twitch of condescension. "
        "Gallagher plays it devastatingly smooth: blames Clause Nine-B on fired co-founder Jonah Beckwith, discloses Carl's economy travel upfront on the coalition form, and yields straight to Carl. "
        "When Carl finishes speaking about his divorce, the Tuesday breathwork circle that kept him from drinking alone through winter, losing both his room and two thousand eight hundred dollars in prepaid spring dues when Arizona shut Meridian's doors on March first, and watching my twelve-chair Scottsdale waitlist stay closed while I fly to Washington, every reporter along Hannah's press row stops writing and looks toward my chair. "
        "I do not shake my head, whisper to Miriam, or smirk once under Becker's red tally light; I raise two quiet fingers to Diane Okafor requesting strictly my three-minute factual surrebuttal and speak evenly into the gallery mic before the room spins: "
        "\"Director Okafor, I am not asking to argue with Mr. Hendricks, and I am not going to sit here pretending a thirty-seven-year-old man from Tempe is a lobbyist. "
        "Before I answer Mr. Hendricks directly on the record, please grant Ms. Cho thirty seconds to place two certified public documents already in your supplemental appendix straight in front of Mr. Hendricks's own chair, because I suspect nobody at that opposition table ever showed him either page before putting him on a Southwest flight to Washington.\""
    )
    s228 = "\n".join([
        "INT. FTC HEARING ROOM 432, WASHINGTON DC - MORNING",
        "",
        "Opposition microphones glow. BRENT GALLAGHER sits composed beside GRANT HALSTEAD and CARL HENDRICKS, 37. NOLAN BECKER's zoom lens locks onto Roman as Carl leans close to the mic.",
        "",
        "BRENT GALLAGHER",
        "Director Okafor, our former co-founder Jonah Beckwith wrote Clause Nine-B and left the company in February, and our coalition logged Mr. Hendricks's economy travel transparently on page one. Don't listen to lobbyists or magazine writers; listen to an ordinary Arizona man whose club Mr. Halek helped padlock.",
        "",
        "CARL HENDRICKS",
        "My name is Carl Hendricks. I repair hospital infusion pumps in Tempe, and two years ago my wife left after eleven years. I read that Pacific Monthly piece in November, hated the Vegas pickup garbage, and paid fourteen hundred dollars a month out of overtime savings for Meridian's North Scottsdale room because I wanted real structure without sleaze. Nobody forced me to sign an NDA, and two decent guys in that Tuesday circle kept me from drinking alone all winter. "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 50, {"emotional": "guarded_sincere_dignity -> raw_unperformed_grief"}, "Carl Hendricks delivers deeply human, morally thorny testimony about Meridian's Tuesday circle saving him from isolation after his divorce"),
        "",
        "Silence flattens the hearing room. Hannah's pen pauses half an inch above her pad.",
        "",
        "CARL HENDRICKS",
        "Then on March first the state locked those doors after Mr. Halek stood on the sidewalk filming flyers. I didn't feel rescued, Mr. Halek. I lost the only Tuesday night where I wasn't invisible, I lost two thousand eight hundred dollars in prepaid spring dues sitting in limbo, and your famous twelve-chair coffee shop has a waiting list I couldn't even get onto! Easy to preach about small honest rooms from Washington when ten thousand lonely guys in Maricopa County are left standing in the parking lot! "
        + sc("N", "rule_or_effect", "trg_s4_eo_cut_and_dc_ambush_trap", 75, {"activation_status": "firing", "intensity_level": "carl_hendricks_lands_devastating_working_class_critique_under_beckers_live_cameras"}, "Carl's raw testimony hits Roman's twelve-chair sanctuary with genuine moral force under live cameras", trigger_id="trg_s4_eo_cut_and_dc_ambush_trap", targets=["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"]),
        "",
        "GRANT HALSTEAD",
        "That, Director Okafor and Brussels, is the real human casualty of paternalistic federal rulemaking! You burn down structured communities to punish one software vendor!",
        "",
        "Roman stays completely still under Becker's red camera light, raising two calm fingers toward the dais.",
        "",
        "ROMAN",
        "Director Okafor, I am not asking to argue with Mr. Hendricks, and I am not going to sit here pretending a thirty-seven-year-old man from Tempe is a lobbyist. Before I answer Mr. Hendricks directly on the record, please grant Ms. Cho thirty seconds to place two certified public documents already in your supplemental appendix straight in front of Mr. Hendricks's own chair, because I suspect nobody at that opposition table ever showed him either page before putting him on a Southwest flight to Washington. "
        + sc("M", "person_or_agent", "pc_roman", 25, {"emotional": "lucid_unvarnished_craft -> stripped_steady_resolve"}, "Roman absorbs Carl's genuine sting without condescension and requests certified public records be placed directly before Carl"),
        "",
        "DIANE OKAFOR",
        "Granted, Mr. Halek. Clerk, hand copies of Supplemental Exhibits Four and Seven directly to Mr. Hendricks. You have three minutes for factual surrebuttal.",
    ])
    b228 = {
        "turn_metadata": {
            "beat_id": 228,
            "scene_title": "Ten-Thirty: The Man from Tempe",
            "location_id": "ftc_hearing_room_432_dc",
            "in_world_timestamp": "2027-04-16T14:32:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 10:32 AM EDT / 7:32 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from Beat 227 (2027-04-16T13:42Z -> 14:32Z = Fri Apr 16, 10:32 AM EDT).",
            "why_cut_here": "Cuts at peak dramatic tension right after Carl Hendricks lands a genuinely painful, unvarnished critique of Roman's twelve-chair sanctuary and Okafor grants Roman 3 minutes with Exhibits 4 and 7 handed straight to Carl.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher and Halstead weaponize Carl Hendricks's genuine grief to flip the room against Roman on live camera; Roman wants Carl himself to see the certified documents Gallagher hid from him.",
                    "what_if_they_fail": "Roman looks like an elitist gatekeeper who destroyed a divorced working man's only refuge, handing K Street the room and Becker a brutal Episode Three climax.",
                    "why_now": "Ten-thirty live rebuttal is underway with cameras locked on Roman's face.",
                },
                "value_charge_flip": "moral_momentum: + -> sharply_challenged",
                "active_opposition_and_clock": "Carl Hendricks's authentic grief + Brent Gallagher's smooth Jonah-blame pivot + Grant Halstead's anti-paternalism framing + Nolan Becker filming every millisecond.",
                "someone_behaves_badly": "Brent Gallagher shamelessly pins Clause 9-B solely on Jonah Beckwith while using a hurting divorced technician's lost $2,800 spring dues as a live-camera prop without ever disclosing his own state bond violation.",
            },
            "core_problem": "IS: Carl Hendricks truly needed community after his divorce, truly benefited from two ordinary men in Meridian's Tuesday room, and truly lost $2,800 in prepaid dues when Arizona locked the doors. SHOULD: Honest accountability must acknowledge Carl's real loss while exposing whose illegal conduct actually cost him that money.",
            "pressure_and_dilemma": "Attacking Carl destroys Roman's credibility and integrity; staying silent lets Gallagher and Halstead blame federal consumer protection for Gallagher's own unbonded fraud.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah watches completely professionally from press row as Carl challenges Roman's twelve-chair model directly."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Halstead frames Carl's loss as proof federal behavioral rulemaking crushes community clubs."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's zoom lens holds dead-center on Roman expecting defensiveness or anger."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak watches intensely from Row One as Okafor hands Supplemental Exhibits 4 and 7 to Carl."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "The 10:30 AM ambush lands at full human force, testing Roman's poise and integrity."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Carl Hendricks repairs infusion pumps in Tempe, divorced two years ago, lost $2,800 in prepaid spring dues on March 1, and genuinely resented losing his Tuesday circle", "Exhibits 4 and 7 (AZ-CP-27-0419 unbonded violation, NY-CF-27-0884 GBL 601 voicemail, Schedule D, and Suite 820 K Street) are now in Carl's hands"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing; genuine sting at Carl's honest critique about twelve chairs"],
                    "must_not_know": ["What Carl will decide to do after reading Exhibits 4 and 7"],
                    "nested_tom": ["Roman suspects Gallagher never told Carl that Meridian failed to post Arizona's mandatory $100k surety bond, which is the exact reason Carl's $2,800 vanished."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Meridian's Tuesday circle helped him through divorce winter", "He lost $2,800 in prepaid spring dues when the state locked the doors March 1", "Gallagher told him Roman's complaint shut the club down"],
                    "falsely_believes": ["Meridian was an ordinary bonded club ruined by Roman's rival crusade and Jonah Beckwith's contract typo"],
                    "hides": ["Real embarrassment speaking about his divorce in front of federal cameras"],
                    "must_not_know": ["About Schedule D's 22% Hearth quota, Meridian's missing $100k Arizona surety bond, or Gallagher's Suite 820 K Street address until Beat 229"],
                    "nested_tom": ["Carl expects Roman to dismiss him like a dumb customer who got conned."],
                },
                "npc_brent_gallagher": {
                    "knows": ["Carl's testimony hit the room hard", "Supplemental Exhibits 4 and 7 just landed directly beside Carl's elbow"],
                    "falsely_believes": ["He can wave off March's state orders as closed administrative paperwork"],
                    "hides": ["Sudden alarm as the clerk sets certified Arizona and K Street filings right in front of Carl"],
                    "must_not_know": ["That Sharon Novak's clerk already highlighted Suite 820 in Row One"],
                    "nested_tom": ["Gallagher realizes too late that putting Carl directly beside certified public exhibits risks turning his own star witness."],
                },
            },
            "cause_and_effect": "Gallagher introduced Tempe technician Carl Hendricks without disclosing Meridian's unbonded March violation or Schedule D -> Because Carl speaks with devastating sincerity about losing his Tuesday circle and $2,800 -> Roman refuses to attack Carl and instead asks the clerk to put certified Supplemental Exhibits 4 and 7 directly into Carl's own hands before speaking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Delivers a robotic K Street talking-point speech that sounds obviously coached.",
                    "original_chosen_reaction": "Speaks plainly about repairing hospital infusion pumps, surviving divorce loneliness, losing $2,800 in prepaid spring dues, and finding Roman's 12-chair waitlist inaccessible.",
                    "new_light_reframe": "Delivers the sharpest, most earned moral challenge Roman has faced in four seasons.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('repair hospital infusion pumps in Tempe', 'kept me from drinking alone all winter').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine moral humility hearing Carl's critique of twelve chairs; zero urge to crush him.",
                    "whole_life_pressure": "Three minutes on the federal clock under Becker's zoom lens and Novak's Row One eyes.",
                    "sensory_perceptions": {"sight": "Carl Hendricks unfolding Exhibits 4 and 7 with work-calloused hands.", "hearing": "Quiet shuffle of paper echoing across Room 432.", "touch_and_kinesthetics": "Steady posture beside Miriam Cho.", "smell": "Warm broadcast bulbs.", "taste": "Dry plain water."},
                    "triggered_memories": ["Beat 133 Jonah Beckwith arguing twelve folding chairs cannot hold ten million lonely men."],
                    "emotions": {"surface_emotion": "stripped_steady_resolve", "hidden_underlying_emotion": "honest_ache_for_carls_real_loss"},
                    "needs": ["Validate Carl's dignity completely while exposing Brent Gallagher's fraud on the federal record"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Blue-collar pride hating to look foolish in public while deeply hurt by losing his winter lifeline.",
                    "whole_life_pressure": "Missed Friday overtime shift in Tempe to fly east; $2,800 in spring dues still missing.",
                    "sensory_perceptions": {"sight": "Raised Arizona state seal on Exhibit 4 landing beside his water glass.", "hearing": "Roman refusing to insult or dismiss him.", "touch_and_kinesthetics": "Stiff new navy collar chafing his neck.", "smell": "Crisp photocopy toner.", "taste": "Dry mouth from nerves."},
                    "triggered_memories": ["Standing outside Meridian's locked Scottsdale glass doors March 1 holding his gym bag."],
                    "emotions": {"surface_emotion": "raw_unperformed_grief", "hidden_underlying_emotion": "wary_surprise_at_romans_respectful_tone"},
                    "needs": ["Be treated like an intelligent adult and learn why his $2,800 really vanished"],
                    "intentions": "Read the stamped Arizona pages the clerk just placed in front of him.",
                    "internal_monologue": "Wait. Why didn't Halek call me a shill? And why is Brent grabbing at the corner of this Arizona state seal before I finish line one?",
                },
                {
                    "character_id": "npc_brent_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Slick operator composure cracking fractionally as certified paper crosses his witness table.",
                    "whole_life_pressure": "Halstead's coalition paycheck and K Street rebrand riding on surviving the next ten minutes.",
                    "sensory_perceptions": {"sight": "Suite 820, 1700 K Street NW highlighted on Exhibit 7.", "hearing": "Okafor granting Roman three full minutes of surrebuttal.", "touch_and_kinesthetics": "Warm palms resting on his coalition binder.", "smell": "Light cologne under hot lights.", "taste": "Mint lozenge."},
                    "triggered_memories": ["Beat 180 Inspector Rosa Vega serving AZ-CP-27-0419 on Scottsdale travertine."],
                    "emotions": {"surface_emotion": "polished_beltway_rebrand", "hidden_underlying_emotion": "sharp_fear_of_carl_reading_exhibit_four"},
                    "needs": ["Keep Carl aligned and brush off the state dockets before Novak notices Suite 820"],
                    "intentions": "Interrupt or reframe Roman's surrebuttal as stale March history.",
                    "internal_monologue": "Carl nailed the room. Just don't let him read the surety-bond paragraph out loud under Becker's camera.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s228},
        "player_handoff": {
            "active_dilemma": "Carl Hendricks's raw working-class testimony about his divorce, his lost Tuesday circle, and his missing $2,800 just shifted the entire room under Becker's cameras, and Okafor gave you three minutes while Exhibits 4 and 7 sit open in Carl's hands.",
            "prompt": "Deliver your three-minute surrebuttal straight to Carl Hendricks and Brent Gallagher: honor Carl's dignity completely while exposing the exact unbonded fraud and K Street suite Gallagher hid from him.",
        },
    }
    beats.append((p228, b228))

    return beats


def _build_beats_229_232() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 229: The Unvarnished Mirror
    # (Fri Apr 16, 2027, 10:54 AM EDT / 7:54 AM MST / 14:54 UTC - FTC Hearing Room 432, DC)
    # =========================================================================
    p229 = (
        "Twenty-two minutes later at Friday, April 16 at 10:54 AM EDT (14:54 UTC), the clerk sets Supplemental Exhibits Four and Seven directly beside Carl Hendricks's water glass while Brent Gallagher's fingers twitch toward the top page and Nolan Becker's camera holds rock-steady on both tables. "
        "Looking straight across the chamber at Carl instead of at the cameras, I refuse to minimize a single ounce of what Carl lost and lay the certified public record open beside him with zero condescension: "
        "\"Hear this straight from me first, Carl: you did nothing wrong wanting a Tuesday night where you were not sitting alone after an eleven-year marriage ended, and you are dead right that twelve folding chairs in Scottsdale will never hold ten thousand lonely men in Maricopa County. "
        "Now look down at Exhibit Four in your own hand instead of taking my word or Brent's. "
        "Arizona Attorney General Docket A-Z-C-P-twenty-seven-zero-four-one-nine did not lock Meridian's doors because I complained about competition; Arizona froze them because Brent Gallagher collected fourteen hundred dollars a month without ever posting the mandatory one-hundred-thousand-dollar state consumer surety bond required by law, which is the exact reason your two thousand eight hundred dollars vanished when they closed. "
        "Flip to page two of Exhibit Seven: New York Docket N-Y-C-F-twenty-seven-zero-eight-eight-four cites Brent Gallagher personally, not Jonah Beckwith, for phoning a member's HR employer to coerce a buyout, Schedule D shows a twenty-two percent Hearth dating-app churn quota, and Brent's shiny new American Men's Wellness Coalition lists Suite eight-twenty, Seventeen-Hundred K Street Northwest, Mr. Halstead's exact office. "
        "Ask Brent on this federal microphone if he told you any of that before putting you on Southwest, and ask if K Street is refunding your twenty-eight hundred dollars today.\""
    )
    s229 = "\n".join([
        "INT. FTC HEARING ROOM 432, WASHINGTON DC - MORNING",
        "",
        "CARL HENDRICKS lowers his gaze to the raised Arizona seal on Exhibit Four as Roman speaks calmly into the gallery mic. SHARON NOVAK leans two inches forward in Row One.",
        "",
        "ROMAN",
        "Hear this straight from me first, Carl: you did nothing wrong wanting a Tuesday night where you were not sitting alone after an eleven-year marriage ended, and you are dead right that twelve folding chairs in Scottsdale will never hold ten thousand lonely men in Maricopa County. Now look down at Exhibit Four in your own hand instead of taking my word or Brent's. Arizona Attorney General Docket A-Z-C-P-twenty-seven-zero-four-one-nine did not lock Meridian's doors because I complained about competition; Arizona froze them because Brent Gallagher collected fourteen hundred dollars a month without ever posting the mandatory one-hundred-thousand-dollar state consumer surety bond required by law, which is the exact reason your two thousand eight hundred dollars vanished when they closed. Flip to page two of Exhibit Seven: New York Docket N-Y-C-F-twenty-seven-zero-eight-eight-four cites Brent Gallagher personally, not Jonah Beckwith, for phoning a member's HR employer to coerce a buyout, Schedule D shows a twenty-two percent Hearth dating-app churn quota, and Brent's shiny new American Men's Wellness Coalition lists Suite eight-twenty, Seventeen-Hundred K Street Northwest, Mr. Halstead's exact office. Ask Brent on this federal microphone if he told you any of that before putting you on Southwest, and ask if K Street is refunding your twenty-eight hundred dollars today. "
        + sc("M", "person_or_agent", "pc_roman", 25, {"emotional": "stripped_steady_resolve -> unshakeable_candid_clarity"}, "Roman honors Carl's real grief while exposing Gallagher's missing $100k surety bond, NY GBL 601 voicemail, Schedule D, and Suite 820 K Street live on the federal record"),
        "",
        "Dead quiet grips Room 432. Carl flips Exhibit Seven straight to the highlighted K Street address, turning slowly toward Brent Gallagher.",
        "",
        "CARL HENDRICKS",
        "Wait a second, Brent. You told me Tuesday at that Scottsdale diner that Arizona shut the lounge down over paperwork jealous competitors filed! You never posted the state surety bond?! And what the hell is a twenty-two percent dating-app churn quota on page three?! "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 75, {"emotional": "raw_unperformed_grief -> stunned_betrayed_anger", "knowledge_gained": "meridian_failed_to_post_100k_arizona_surety_bond_and_gallagher_coalition_shares_halstead_suite_820"}, "Carl discovers live on the federal record that Gallagher hid Meridian's missing surety bond, Schedule D quota, and K Street suite"),
        "",
        "BRENT GALLAGHER",
        "Carl, stay on your prepared statement; those are legacy corporate filings handled by Wilmington counsel before I took interim charge! Director Okafor, our coalition shares temporary administrative mail-drop space at Seventeen-Hundred K Street strictly for startup efficiency, zero direct ICPA salary paid to me! "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 50, {"emotional": "polished_beltway_rebrand -> exposed_scrambling_defensiveness"}, "Gallagher scrambles visibly as Carl confronts him live under Becker's lenses and Sharon Novak's Row One eyes"),
        "",
        "GRANT HALSTEAD",
        "Chair Okafor, Mr. Halek is turning a Section Eighteen technical panel into an ambush cross-examination! Our coalition reserves full written rebuttal under the Administrative Procedure Act!",
        "",
        "DIANE OKAFOR",
        "Every document Mr. Halek cited was already certified into our supplemental appendix four days ago, Mr. Halstead, and Mr. Hendricks is free to speak or stop whenever he chooses. Mr. Hendricks, do you wish to add anything before I close the record?",
        "",
        "Carl slides his prepared coalition talking-point card flat away from his microphone.",
        "",
        "CARL HENDRICKS",
        "Just one sentence for your stenographer, ma'am: I came here thinking Brent was defending regular guys against bureaucrats. Turns out nobody in this room told me the truth until a stranger handed me my own state's docket. I am done answering questions for K Street.",
    ])
    b229 = {
        "turn_metadata": {
            "beat_id": 229,
            "scene_title": "The Unvarnished Mirror",
            "location_id": "ftc_hearing_room_432_dc",
            "in_world_timestamp": "2027-04-16T14:54:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 10:54 AM EDT / 7:54 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from Beat 228 (2027-04-16T14:32Z -> 14:54Z = Fri Apr 16, 10:54 AM EDT).",
            "why_cut_here": "Cuts on Carl Hendricks sliding his prepared coalition note card aside and refusing to speak further for K Street after seeing the certified Arizona bond and Suite 820 proof himself.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Carl Hendricks and Sharon Novak to see the exact unbonded fraud and K Street suite Gallagher hid behind Carl's grief; Gallagher wants Carl to stick to his prepared card.",
                    "what_if_they_fail": "Gallagher salvages his small-business martyr narrative and poisons the May rulemaking record.",
                    "why_now": "Roman's strict 3-minute surrebuttal runs live under Becker's cameras and Novak's Row One notebook.",
                },
                "value_charge_flip": "ambush_leverage: gallagher_control -> shattered_by_primary_records",
                "active_opposition_and_clock": "Grant Halstead's APA protest + Brent Gallagher's desperate mail-drop spin + Nolan Becker recording every second.",
                "someone_behaves_badly": "Brent Gallagher tries to hush Carl live on microphone ('stay on your prepared statement') and dismisses Suite 820, 1700 K Street NW as mere 'temporary mail-drop space.'",
            },
            "core_problem": "IS: Gallagher brought Carl to Washington relying on Carl never reading AZ-CP-27-0419, Schedule D, or Suite 820. SHOULD: Letting an intelligent adult read primary public evidence himself beats rhetoric every single time.",
            "pressure_and_dilemma": "Roman cannot gloat over Gallagher's collapse without losing Carl's dignity; every word must honor Carl's pain while slicing strictly through Gallagher's paper trail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah captures the entire exchange strictly on the public hearing record from press row."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Certified state dockets, Schedule D, and Suite 820 are permanently locked onto the Section 18 transcript."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker captures an extraordinary, unscripted human reversal that will redefine his Episode Three cut."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Sharon Novak leans forward in Row One locking directly onto Gallagher's 'temporary mail-drop space' admission on Suite 820."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "The 10:30 AM ambush reverses cleanly when Carl reads the primary state filings himself and stops speaking for K Street."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Carl saw the missing Arizona surety bond, Schedule D, and Suite 820 himself and stopped speaking for Gallagher", "Sharon Novak heard Gallagher admit sharing Suite 820 with Halstead"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing; still carries Carl's valid point about twelve chairs being too small"],
                    "must_not_know": ["What Sharon Novak will announce in the corridor after gavel"],
                    "nested_tom": ["Roman knows Carl is furious at Gallagher, yet still too proud and wounded to become Roman's cheerleader."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Meridian never posted Arizona's $100k surety bond, directly causing his $2,800 loss", "Gallagher lied blaming Jonah Beckwith for NY-CF-27-0884 and runs his coalition out of Halstead's Suite 820 K Street office"],
                    "falsely_believes": ["None about Gallagher anymore; still skeptical whether Roman's small studio helps guys like him in Tempe"],
                    "hides": ["Burning humiliation at having been used as a K Street prop"],
                    "must_not_know": ["That Halstead will still cite Carl's earlier 10:32 AM quote in a D.C. Circuit brief next week"],
                    "nested_tom": ["Carl respects that Roman handed him the paper instead of talking down to him."],
                },
                "npc_brent_gallagher": {
                    "knows": ["His star witness just turned cold on live federal camera", "Sharon Novak heard Suite 820 enter the federal transcript"],
                    "falsely_believes": ["He can still salvage Carl's afternoon podcast media hits in the hallway"],
                    "hides": ["Panic over Halstead's reaction once the doors close"],
                    "must_not_know": ["That Novak's clerk already flagged Suite 820 for bipartisan LDA oversight"],
                    "nested_tom": ["Gallagher realizes Roman beat him without raising his voice once."],
                },
            },
            "cause_and_effect": "Roman validated Carl's divorce grief first and placed certified AZ-CP-27-0419, NY-CF-27-0884, Schedule D, and Suite 820 straight into Carl's hands -> Because Carl reads the missing surety bond and K Street address himself -> Carl confronts Gallagher live, slides his prepared talking points aside, and refuses to speak further for K Street under Becker's cameras.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Breaks down weeping, hugs Roman across the room, and endorses federal regulation enthusiastically.",
                    "original_chosen_reaction": "Stays terse, dignified, and angry at having been used, ending his testimony with one sharp sentence without turning into Roman's fan.",
                    "new_light_reframe": "Keeps Carl 100% human, believable, and morally independent.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('Turns out nobody in this room told me the truth until a stranger handed me my own state's docket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triumphalism; feels genuine weight for the honest man sitting across the aisle.",
                    "whole_life_pressure": "Panel nearing gavel; Sharon Novak watching Row One; checking $3,290.",
                    "sensory_perceptions": {"sight": "Carl pushing the white index card smoothly away from the brass mic.", "hearing": "Shutters clicking rapidly along the press row.", "touch_and_kinesthetics": "Warm oak rail under his palms.", "smell": "Warm broadcast air.", "taste": "Clean water."},
                    "triggered_memories": ["Beat 12 sliding Gavin's $4,000 check across Suite 1408 so every man could choose freely."],
                    "emotions": {"surface_emotion": "unshakeable_candid_clarity", "hidden_underlying_emotion": "quiet_resolve_to_answer_carls_twelve_chair_question"},
                    "needs": ["Hold poise through closing gavel and face whatever awaits in the marble corridor"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce working-class pride refusing to play fool for a lobbyist one second longer.",
                    "whole_life_pressure": "$2,800 lost in Meridian's unbonded shutdown; Friday overtime missed in Tempe.",
                    "sensory_perceptions": {"sight": "Highlighted Suite 820 K Street address matching Halstead's business card in his breast pocket.", "hearing": "Gallagher hissing at him to stick to his prepared card.", "touch_and_kinesthetics": "Stiff paper edges under his thumb.", "smell": "Room air gone stuffy.", "taste": "Bitter bile."},
                    "triggered_memories": ["Signing his $1,400 Meridian draft thinking a bonded club meant safety."],
                    "emotions": {"surface_emotion": "stunned_betrayed_anger", "hidden_underlying_emotion": "grudging_respect_that_roman_did_not_mock_him"},
                    "needs": ["Get out of this room away from Gallagher and decide his own next step"],
                    "intentions": "Walk straight out the corridor door the second Okafor gavels recess.",
                    "internal_monologue": "He told me it was jealous competition. He never posted the bond. That is why my twenty-eight hundred vanished.",
                },
                {
                    "character_id": "npc_brent_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Desperate survival reflex trying to salvage K Street optics as the floor drops out.",
                    "whole_life_pressure": "Halstead staring coldly beside him; Row One writing down Suite 820.",
                    "sensory_perceptions": {"sight": "Nolan Becker's red camera light locked directly onto his face.", "hearing": "Carl refusing further K Street questions.", "touch_and_kinesthetics": "Damp collar under tailored navy wool.", "smell": "Hot studio lamps.", "taste": "Dry mint."},
                    "triggered_memories": ["Beat 181 losing Williamsburg 7-0 on remote webcast."],
                    "emotions": {"surface_emotion": "exposed_scrambling_defensiveness", "hidden_underlying_emotion": "cold_dread_of_halstead_and_novak"},
                    "needs": ["Get out of Room 432 before cameras capture further fallout"],
                    "intentions": "Pack his binder fast once Okafor gavels closed.",
                    "internal_monologue": "Damn it, Halstead told me Halek would lose his temper at Carl. Instead he handed him the Arizona bond docket.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s229},
        "player_handoff": {
            "active_dilemma": "Carl Hendricks just slid K Street's talking points aside on live federal camera after seeing Gallagher's missing surety bond and Suite 820 address himself, and Diane Okafor is gaveling the April 16 Technical Panel closed.",
            "prompt": "Step out into the Constitution Avenue marble corridor at 11:35 AM as Sharon Novak delivers her Row One verdict and Carl Hendricks intercepts you ten feet down the hall.",
        },
    }
    beats.append((p229, b229))

    # =========================================================================
    # BEAT 230: Row One Closes the Book
    # (Fri Apr 16, 2027, 11:35 AM EDT / 8:35 AM MST / 15:35 UTC - FTC Corridor, DC)
    # =========================================================================
    p230 = (
        "Forty-one minutes later at Friday, April 16 at 11:35 AM EDT (15:35 UTC), immediately after Diane Okafor gavels the April 16 Behavioral-Design Technical Panel closed and locks all certified state dockets, Schedule D, firmware two-point-four-point-one, and the Brussels EU alignment into May's binding rulemaking record, I step into the sunlit marble corridor beside Miriam Cho and Priya Subramanian while Hannah moves briskly past the far press doors heading straight to file her afternoon dispatch. "
        "Ten feet ahead, House Commerce Chief Oversight Counsel Sharon Novak stops beside her stenographic clerk holding her closed Row One binder, while twenty feet behind her Carl Hendricks pulls his scuffed gym tote away from a furious Brent Gallagher and walks straight toward me without smiling. "
        "Meeting Sharon Novak cleanly first before turning straight into Carl Hendricks's bruised stare, I keep my tone flat and unhurried: "
        "\"Two and a half hours on the public record, Ms. Novak, zero glances toward the press bench, and every exhibit verified straight off certified state and federal dockets. "
        "Give Ms. Cho and Director Okafor your straight oversight verdict before your clerk heads back up to Rayburn. "
        "And Carl, hang on ten seconds by that pillar after Brent walks off: I am not here to hand you a brochure or ask you for a handshake, so tell me straight whatever you walked across this hall to say.\""
    )
    s230 = "\n".join([
        "INT. FTC HEARING ROOM 432 CORRIDOR, WASHINGTON DC - LATE MORNING",
        "",
        "Crowds empty into sunlit marble. SHARON NOVAK stops cleanly beside Roman, MIRIAM CHO, and PRIYA SUBRAMANIAN as CARL HENDRICKS shakes off BRENT GALLAGHER ten feet away.",
        "",
        "ROMAN",
        "Two and a half hours on the public record, Ms. Novak, zero glances toward the press bench, and every exhibit verified straight off certified state and federal dockets. Give Ms. Cho and Director Okafor your straight oversight verdict before your clerk heads back up to Rayburn. And Carl, hang on ten seconds by that pillar after Brent walks off: I am not here to hand you a brochure or ask you for a handshake, so tell me straight whatever you walked across this hall to say.",
        "",
        "SHARON NOVAK",
        "Spoken like a witness who kept clean receipts, Mr. Halek. I watched every minute from Row One: FTC staff stayed strictly inside statutory scope, Ms. Cole stayed behind the press rail under published disclosure, and your testimony cited verifiable public orders. I am formally closing our House Commerce inquiry into FTC-Pacific Monthly press coordination effective noon today, zero subpoena vote. "
        + sc("N", "rule_or_effect", "trg_s4_hill_oversight_subpoena_clock", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_sharon_novak_observed_row_one_and_closed_west_23rd_collusion_inquiry"}, "Sharon Novak formally closes House Commerce's West 23rd / FTC collusion inquiry after Row One observation", trigger_id="trg_s4_hill_oversight_subpoena_clock", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"]),
        "",
        "Novak turns one crisp page toward Miriam Cho, a dry former-DOJ gleam showing.",
        "",
        "SHARON NOVAK",
        "My clerk, however, just logged Mr. Gallagher's sworn admission that his 'independent small-business coalition' operates out of Suite eight-twenty, Seventeen-Hundred K Street Northwest. Oversight cuts both ways, Counselor; we are reviewing federal Lobbying Disclosure Act compliance on Suite eight-twenty Monday morning. Good day, Ms. Subramanian. "
        + sc("M", "person_or_agent", "npc_sharon_novak", 25, {"emotional": "dry_earned_professional_respect -> crisp_bipartisan_accountability", "knowledge_gained": "gallagher_admitted_suite_820_kstreet_overlap_on_federal_record"}, "Sharon Novak closes West 23rd oversight and pivots scrutiny onto Suite 820 K Street"),
        "",
        "Novak exits cleanly toward the elevators. Carl steps up to the marble pillar, clutching his worn gym tote tightly, face bruised and proud.",
        "",
        "CARL HENDRICKS",
        "Don't smile like we're buddies, Halek. I just told Brent Gallagher to shove his afternoon podcast bookings and I am catching a five p.m. flight back to Tempe on my own dime so I don't owe K Street another nickel. You proved Brent lied to my face about the surety bond and that twenty-two percent dating-app pipeline, so fine, you won the hearing room. "
        + sc("N", "rule_or_effect", "trg_s4_eo_cut_and_dc_ambush_trap", 75, {"activation_status": "active -> expired", "intensity_level": "retired_explicitly_after_1030am_ambush_reversed_and_carl_rejected_kstreet_media_tour"}, "The 10:30 AM Gallagher live-camera ambush concludes and retires explicitly as Carl repudiates K Street's tour", trigger_id="trg_s4_eo_cut_and_dc_ambush_trap", targets=["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"]),
        "",
        "CARL HENDRICKS",
        "Here is what still pisses me off, though, since you act so honest: you shut down a crooked machine, and I still go home to an empty apartment in Tempe next Tuesday while your famous twelve chairs stay booked solid! Tell me you actually thought about guys like me once before flying out here, Roman, because right now I am not sure anybody did.",
    ])
    b230 = {
        "turn_metadata": {
            "beat_id": 230,
            "scene_title": "Row One Closes the Book",
            "location_id": "ftc_hearing_room_432_corridor_dc",
            "in_world_timestamp": "2027-04-16T15:35:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 11:35 AM EDT / 8:35 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "41 minutes",
            "calendar_check": "Advances monotonically +41m from Beat 229 (2027-04-16T14:54Z -> 15:35Z = Fri Apr 16, 11:35 AM EDT).",
            "why_cut_here": "Cuts on Carl Hendricks's sharp, unvarnished parting challenge right after both Act II sub-triggers (`trg_s4_hill_oversight_subpoena_clock` and `trg_s4_eo_cut_and_dc_ambush_trap`) genuinely resolve and retire on-screen.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants confirmation that West 23rd and Priya cleared Novak's Row One watch; Carl wants to know whether Roman actually cares about ordinary men left outside his twelve-chair waitlist.",
                    "what_if_they_fail": "Even winning Washington feels hollow if Roman becomes just another boutique voice preaching from a tiny room.",
                    "why_now": "Gavel just fell at 11:30 AM EDT and Carl leaves for Tempe at 5:00 PM.",
                },
                "value_charge_flip": "institutional_victory: cleared -> morally_unsettled_by_carls_question",
                "active_opposition_and_clock": "Carl's unresolved moral challenge + Nolan Becker still holding unrestricted April 16 footage + Grant Halstead planning K Street's appellate strike.",
                "someone_behaves_badly": "Carl refuses polite gratitude or an easy truce, confronting Roman bluntly in the marble corridor with raw frustration over going back to an empty Tempe apartment.",
            },
            "core_problem": "IS: Roman defeated both the Rayburn press inquiry and Gallagher's 10:30 AM ambush cleanly. SHOULD: Defeating predatory machines still leaves unanswered how ordinary lonely men find unmonetized human rooms without needing Roman's personal waitlist.",
            "pressure_and_dilemma": "Roman cannot scale into a Meridian franchise without destroying his craft, yet ignoring Carl's question validates Jonah Beckwith's sharpest Season 3 indictment.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Novak's formal closure of the West 23rd inquiry vindicates Arthur Glick's and Hannah's spotless firewall discipline."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "The April 16 Technical Panel record closes cleanly into May's proposed US-EU behavioral rule."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker packs his unrestricted Constitution Avenue footage heading straight for edit lock."},
                {"trigger_id": "trg_s4_hill_oversight_subpoena_clock", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_diane_okafor"], "interaction_or_collision": "Retired explicitly as Sharon Novak formally closes the West 23rd / FTC press-collusion inquiry after observing Row One."},
                {"trigger_id": "trg_s4_eo_cut_and_dc_ambush_trap", "status": "expired_explicitly", "targets": ["pc_roman", "npc_nolan_becker", "npc_grant_halstead", "npc_brent_gallagher", "npc_diane_okafor"], "interaction_or_collision": "Retired explicitly after the 10:30 AM live ambush reverses and Carl repudiates Gallagher's afternoon media tour."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Sharon Novak formally closed the House Commerce inquiry into West 23rd and FTC press coordination", "Novak opened Monday LDA review on Suite 820 K Street", "Carl walked off Gallagher's media tour and is flying back to Tempe on his own ticket, yet rightly challenged the twelve-chair limit"],
                    "falsely_believes": ["The Washington fight might quiet down over the weekend before May"],
                    "hides": ["Nothing; Carl's final line lands straight in his chest"],
                    "must_not_know": ["That Halstead is already calling a Washington appellate firm AND an Appropriations subcommittee chair"],
                    "nested_tom": ["Roman realizes Carl's question is the exact key to building honest community without franchise capture."],
                },
                "npc_sharon_novak": {
                    "knows": ["FTC staff and Pacific Monthly kept spotless statutory and press separation", "Brent Gallagher admitted Suite 820 K Street overlap on the sworn federal record"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet satisfaction closing a partisan fishing expedition cleanly while following actual lobbying paper"],
                    "must_not_know": ["About Roman's off-docket Arlington personal evening tonight"],
                    "nested_tom": ["Novak knows Halstead will be furious Monday when Rayburn sends an LDA letter to Suite 820."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Gallagher lied to him; he refuses to owe K Street a dime more", "Roman stood his ground cleanly yet still hasn't solved what happens to men outside twelve chairs"],
                    "falsely_believes": ["Roman probably won't follow up once the DC cameras shut off"],
                    "hides": ["A thin thread of hope that Roman actually heard him"],
                    "must_not_know": ["That Halstead will quote Carl's 10:32 AM remarks in a D.C. Circuit stay brief next week"],
                    "nested_tom": ["Carl expects a smooth answer; he is watching closely whether Roman remembers Tempe next week."],
                },
            },
            "cause_and_effect": "Roman stayed spotless inside verified records and exposed Suite 820 while respecting Carl -> Because Sharon Novak witnessed all 150 minutes from Row One -> Novak formally closes the West 23rd collusion probe (retiring `trg_s4_hill_oversight_subpoena_clock`) and pivots onto Suite 820, while Carl rejects Gallagher's tour (retiring `trg_s4_eo_cut_and_dc_ambush_trap`) yet leaves Roman carrying the honest moral challenge of Tempe.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Shakes Roman's hand warmly and asks to join the Scottsdale waitlist.",
                    "original_chosen_reaction": "Refuses both K Street's media tour AND easy friendship with Roman, pressing him directly on what happens to lonely guys in Tempe once the DC microphones click off.",
                    "new_light_reframe": "Plants the emotional and philosophical seed for Roman's open-source syllabus breakthrough later in Act III.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('catching a five p.m. flight back to Tempe on my own dime', 'I still go home to an empty apartment in Tempe next Tuesday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief over Hannah's cleared inquiry immediately braided with the honest sting of Carl's Tempe question.",
                    "whole_life_pressure": "Flying home to Phoenix tomorrow; checking $3,290 before DC incidentals; Arthur's log spotless.",
                    "sensory_perceptions": {"sight": "Carl's worn canvas gym tote swinging away toward the revolving glass doors.", "hearing": "Distant murmur of reporters filing down Constitution Avenue steps.", "touch_and_kinesthetics": "Heavy binder slackening slightly in his grip.", "smell": "Cool spring breeze coming through open lobby doors.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 133 Jonah Beckwith on North Sixth Street saying twelve folding chairs isn't big enough."],
                    "emotions": {"surface_emotion": "grave_thoughtful_steadiness", "hidden_underlying_emotion": "determination_to_find_carl_in_tempe_without_cameras"},
                    "needs": ["Give Carl's question real thought without turning into a franchise", "See Hannah cleanly tonight once her story files"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn self-respect paying his own way home so nobody owns his voice.",
                    "whole_life_pressure": "Buying a last-minute Southwest change seat to Tempe; $2,800 still missing.",
                    "sensory_perceptions": {"sight": "Roman listening without rushing to defend himself.", "hearing": "Brent Gallagher shouting into a cell phone by the far wall.", "touch_and_kinesthetics": "Worn cotton strap of his gym bag digging into his palm.", "smell": "Marble corridor air.", "taste": "Bitter disappointment."},
                    "triggered_memories": ["Sitting alone in his Tempe kitchen last November before joining Meridian."],
                    "emotions": {"surface_emotion": "prickly_unbought_pride", "hidden_underlying_emotion": "lonely_exhaustion"},
                    "needs": ["Get home to Tempe on his own dime with his dignity intact"],
                    "intentions": "Catch the Metro to Reagan National and wait to see if Roman actually remembers his name next week.",
                    "internal_monologue": "Brent used me. Halek didn't lie to me, at least. Still doesn't fill next Tuesday night in Tempe.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Huge quiet exhale as her testimony finishes completely untainted.",
                    "whole_life_pressure": "Conditional Seattle startup panel awaiting clean post-April-16 email.",
                    "sensory_perceptions": {"sight": "Sharon Novak nodding politely before entering the elevator.", "hearing": "Her phone buzzing softly with Maya's congratulatory text from Sunnyvale.", "touch_and_kinesthetics": "Lightness in her shoulders for the first time in six weeks.", "smell": "Fresh DC spring air.", "taste": "Clean mint."},
                    "triggered_memories": ["Beat 187 being fired by Alder with zero severance."],
                    "emotions": {"surface_emotion": "quiet_grounded_relief", "hidden_underlying_emotion": "hope_for_seattle_next_week"},
                    "needs": ["Rest cleanly tonight and catch her Saturday flight back to SFO"],
                    "intentions": "Grab lunch with Miriam Cho while Roman clears his head.",
                    "internal_monologue": "We did it cleanly. Zero smear stuck, Novak closed her file, and Brussels backed every slide.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s230},
        "player_handoff": {
            "active_dilemma": "Sharon Novak formally closed the West 23rd oversight inquiry and pivoted onto Suite 820, and Carl Hendricks walked off Gallagher's tour while leaving you a stinging honest question about Tempe.",
            "prompt": "Meet Hannah tonight at 9:30 PM in your plain Arlington economy room across the Potomac, pre-logged cleanly with Arthur Glick after her afternoon dispatch publishes and both phones go completely dark.",
        },
    }
    beats.append((p230, b230))

    # =========================================================================
    # BEAT 231: Across the River After Gavel
    # (Fri Apr 16, 2027, 9:30 PM EDT / 6:30 PM MST / Sat 01:30 UTC - Arlington Economy Hotel Room, VA)
    # =========================================================================
    p231 = (
        "Nine hours and fifty-five minutes later at Friday, April 16, 2027 at 9:30 PM EDT (Saturday 01:30 UTC), soft spring rain beads the window of my plain Arlington economy hotel room across the Potomac after Hannah filed her clean afternoon Washington-Brussels hearing report, Claire Bennett confirmed Sharon Novak's formal Rayburn closure on West Twenty-Third Street, and Arthur Glick pre-logged our Friday evening visit in ink with zero active subpoena or hearing embargo left on the table. "
        "Both of our phones rest powered completely dark inside the closed desk drawer while a single low bedside lamp casts amber warmth over rumpled white cotton sheets. "
        "Standing within arm's reach as Hannah sets her rain-damp blazer neatly over the wooden chair, I lift the dark knit pullover gently over her shoulders, let my warm palms settle steady along her waist and ribs, and brush slow lips along the warm curve of her neck and collarbone before speaking low against her skin: "
        "\"Sharon Novak closed her Rayburn file at noon, your afternoon dispatch is live under our transparency note, and both phones are dead inside that drawer until morning, Hannah. "
        "Two and a half hours inside that room I never looked once toward your bench, and every single minute after gavel I just wanted the quiet warmth of your hands without a camera rail or a federal microphone anywhere near us. "
        "Leave Washington on the far side of the river tonight, stay slow right here inside my reach, and let me hold you without rushing past a single breath.\""
    )
    s231 = "\n".join([
        "INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - NIGHT",
        "",
        "Amber lamplight warms linen as Roman eases HANNAH's pullover aside, lips brushing her throat and collarbone.",
        "",
        "ROMAN",
        "Sharon Novak closed her Rayburn file at noon, your afternoon dispatch is live under our transparency note, and both phones are dead inside that drawer until morning, Hannah. Two and a half hours inside that room I never looked once toward your bench, and every single minute after gavel I just wanted the quiet warmth of your hands without a camera rail or a federal microphone anywhere near us. Leave Washington on the far side of the river tonight, stay slow right here inside my reach, and let me hold you without rushing past a single breath. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "arlington_economy_hotel_room_va", "emotional": "grave_thoughtful_steadiness -> unhurried_sensual_presence"}, "Roman drops all courtroom steel into warm, unperformed closeness with Hannah across the Potomac"),
        "",
        "Hannah turns smoothly, kissing him deeply.",
        "",
        "HANNAH",
        "You really did sit through Brent Gallagher's entire ambush without blinking once or glancing at my row, Halek, so stop reciting press notes and kiss me again right there along my jawline. God, do you know how hard it was sitting ten feet away with a felt-tip pen watching you hand Carl Hendricks that Arizona docket instead of swinging at him, wanting to pull your collar open the second Diane Okafor dropped her gavel? "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "arlington_economy_hotel_room_va", "emotional": "cool_reporter_focus -> warm_unguarded_desire"}, "Hannah lets go of weeks of solo DC-Brussels tension into unhurried adult closeness"),
        "",
        "His lips trace her neck and shoulder; her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your palms warm along my hips and caress slow down my spine without hurrying past a single second. Soft linen, rain against Virginia glass, your breath warm against my throat, zero press lanyard on my coat and zero Rayburn clerks counting our hours. Three weeks of economy trains and cold Belgian bread just melted straight off my shoulders the second your hands stopped holding back.",
        "",
        "She eases him onto pillows and clicks the lamp dark.",
        "",
        "HANNAH",
        "Tomorrow morning puts me back on forty-two-dollar Amtrak coach and sends you west to Phoenix, Roman, so tonight belongs strictly to two unbought adults choosing each other wide awake with nothing borrowed and nothing held back. Keep your mouth warm right there along my shoulder, let the rain stay outside that window, and hold me close against you until morning light hits the brick. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "post_hearing_pre_logged_arlington_night_held_cleanly_after_rayburn_closure"}, "Bi-coastal Daylight Pact holds spotless through their earned post-hearing Arlington night", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "FADE TO BLACK.",
    ])
    b231 = {
        "turn_metadata": {
            "beat_id": 231,
            "scene_title": "Across the River After Gavel",
            "location_id": "arlington_economy_hotel_room_va",
            "in_world_timestamp": "2027-04-17T01:30:00Z",
            "in_world_day_label": "Friday, Apr 16, 2027 - 9:30 PM EDT / 6:30 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h55m from Beat 230 (2027-04-16T15:35Z -> 2027-04-17T01:30Z = Fri Apr 16, 9:30 PM EDT).",
            "why_cut_here": "Executes crisp HBO 50% non-graphic soft-erotic adult prose / 50% fade-to-black right as the lamp clicks dark, cutting cleanly to Saturday morning's aftermath in Beat 232.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want one completely unguarded, unperformed night together after surviving April 16 cleanly before economy departures split them across 2,400 miles again.",
                    "what_if_they_fail": "Distance and nonstop institutional crises turn real love into two polite calendars passing in hallways.",
                    "why_now": "Sharon Novak formally closed Rayburn at noon, Hannah's piece is already published, and both depart Saturday morning.",
                },
                "value_charge_flip": "bicoastal_strain: taut -> deeply_restored_in_present_warmth",
                "active_opposition_and_clock": "Saturday morning economy departures ($42 Amtrak north for Hannah, coach west to Phoenix for Roman) + unseen overnight viral/appellate fallout waiting on powered-off phones.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow morning splits them across two coasts on tight budgets again. SHOULD: Choosing complete, unperformed presence tonight matters precisely because neither pretends tomorrow is easy.",
            "pressure_and_dilemma": "Both know their powered-off phones in the desk drawer will bring May's next wave at sunrise; choosing stillness tonight without armor is the exact quiet craft Roman spent four seasons earning.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Pre-logged cleanly with Arthur Glick after Sharon Novak closed the Rayburn inquiry and Hannah's afternoon hearing dispatch published; both phones stay powered off."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "April 16 technical record sits locked while K Street prepares its overnight appellate counter-strike off-screen."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Off-screen, Becker's 2-minute April 16 Constitution Avenue clip is already exploding across streaming feeds."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Sharon Novak closed Rayburn at noon", "Hannah's afternoon dispatch published cleanly under Arthur's transparency note", "Both phones are powered off inside the drawer"],
                    "falsely_believes": ["The night stays quiet across Washington"],
                    "hides": ["Nothing from Hannah tonight"],
                    "must_not_know": ["That Becker's April 16 clip is hitting 4.8 million views overnight or that Halstead is mobilizing a D.C. Circuit stay and House Appropriations rider"],
                    "nested_tom": ["Roman feels how completely Hannah stopped testing him for old Strip armor."],
                },
                "npc_hannah": {
                    "knows": ["Claire confirmed Novak's closure on West 23rd", "Her $42 Amtrak leaves Union Station tomorrow morning", "Arthur pre-logged tonight cleanly"],
                    "falsely_believes": ["She gets a quiet weekend catch-up in Crown Heights before May"],
                    "hides": ["Nothing tonight; completely present and unguarded"],
                    "must_not_know": ["About Becker's viral overnight surge or Halstead's Appropriations rider"],
                    "nested_tom": ["Hannah knows Roman watching Carl Hendricks with real empathy in Room 432 proved everything he swore in October."],
                },
            },
            "cause_and_effect": "Sharon Novak closed the Rayburn probe and Hannah filed her afternoon hearing piece cleanly -> Because Arthur Glick pre-logged Friday night in ink -> Roman and Hannah share a deeply earned, unperformed consensual night in Arlington before morning departures separate them across coasts.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melodramatically declares they will quit their jobs and never separate again.",
                    "original_chosen_reaction": "Names tomorrow's $42 economy Amtrak and Phoenix flight openly while choosing complete, unhurried physical and emotional presence right now.",
                    "new_light_reframe": "Balances genuine non-graphic adult sensuality with razor-real HBO adulthood.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('forty-two-dollar Amtrak coach', 'zero Rayburn clerks counting our hours').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet absence of performance or watch-checking; deep physical warmth and stillness.",
                    "whole_life_pressure": "Saturday morning economy flight to Phoenix; $3,290 checking before settling DC incidentals.",
                    "sensory_perceptions": {"sight": "Amber bedside glow across Hannah's cheek and shoulder.", "hearing": "Soft Virginia rain tapping glass; slow mingled breath.", "touch_and_kinesthetics": "Warm skin along Hannah's waist and throat; linen cool at the edges.", "smell": "Rain-damp wool and clean soap.", "taste": "Warm kiss."},
                    "triggered_memories": ["Beat 26 penthouse night; Beat 221 Potomac fog before gavel."],
                    "emotions": {"surface_emotion": "unhurried_sensual_presence", "hidden_underlying_emotion": "deep_quiet_gratitude"},
                    "needs": ["Hold Hannah slowly without rushing before morning departures"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Three weeks of solo Brussels-DC tension dissolving straight into Roman's hands.",
                    "whole_life_pressure": "Claire's 30% Q2 travel cut; $42 economy Amtrak back to Penn Station tomorrow morning.",
                    "sensory_perceptions": {"sight": "Warm gold light fading as she clicks the lamp dark.", "hearing": "Quiet rain outside the brick courtyard.", "touch_and_kinesthetics": "Roman's steady palms along her ribs and hips; warm mouth along her neck.", "smell": "Clean cotton sheets.", "taste": "Warm breath."},
                    "triggered_memories": ["Beat 216 tiny Brussels room wishing for his quiet hands."],
                    "emotions": {"surface_emotion": "warm_unguarded_desire", "hidden_underlying_emotion": "lingering_question_about_what_comes_after_may_fourteenth"},
                    "needs": ["Stay fully present inside tonight before two coasts resume at dawn"],
                    "intentions": "Hold Roman close through the night and catch her morning train cleanly.",
                    "internal_monologue": "Zero glass walls tonight. Just real hands, warm skin, and two people who didn't sell an inch.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s231},
        "player_handoff": {
            "active_dilemma": "Fade to black on a spotless, unguarded Arlington night while your powered-off phones wait inside the desk drawer for Saturday morning.",
            "prompt": "Fade in Saturday morning, April 17 at 7:40 AM EDT as Hannah leaves cleanly for Union Station and you power your phone back on beside your Washington receipts.",
        },
    }
    beats.append((p231, b231))

    # =========================================================================
    # BEAT 232: Aftermath: The Gallery Lens
    # (Sat Apr 17, 2027, 7:40 AM EDT / 4:40 AM MST / 11:40 UTC - Arlington Economy Hotel Room, VA)
    # =========================================================================
    p232 = (
        "Fade in ten hours and ten minutes later at Saturday, April 17, 2027 at 7:40 AM EDT (4:40 AM MST, 11:40 UTC) as pale morning sun stripes the plain curtains of my Arlington room. "
        "Hannah already buttons her wool coat cleanly by the door with her satchel slung over one shoulder before either phone boots up, touching two warm fingers lightly to my ringless wrist before heading down to the Rosslyn Metro for her forty-two-dollar economy Amtrak back to Manhattan. "
        "Once the deadbolt clicks shut behind her, I tally my final Washington Metro cards, plain diner tabs, and FedEx certified-docket prints totaling one hundred fifteen dollars, bringing my liquid checking honestly from three thousand two hundred ninety down to three thousand one hundred seventy-five dollars, and power my phone back on straight into two blinking alerts: Nolan Becker's raw two-minute Constitution Avenue exchange with Carl Hendricks crossing four point eight million overnight views, and Miriam Cho dialing urgent from Chambers Street. "
        "Putting Miriam straight onto speaker beside my zipped duffel, I cut straight to K Street's overnight counter-strike: "
        "\"Room is completely empty, Miriam, Hannah caught the Rosslyn Metro for Union Station five minutes ago before my screen even lit up. "
        "After one hundred fifteen dollars in Metro fares, plain meals, and certified copies, my checking sits honestly at three thousand one hundred seventy-five dollars and my Phoenix plane boards at eleven-forty-five. "
        "I can see Becker's two-minute Carl Hendricks clip already crossed four point eight million views overnight, so skip the media numbers and tell me straight what Grant Halstead just dropped in Washington before breakfast.\""
    )
    s232 = "\n".join([
        "FADE IN:",
        "",
        "INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - MORNING",
        "",
        "Spring light stripes plain linen. HANNAH pauses cleanly in her wool coat by the doorway, touching two warm fingers to Roman's wrist before latching the deadbolt.",
        "",
        "HANNAH",
        "Last night stays right where it belongs, Halek, zero clouds and zero marks on Arthur's sheet. Catching my forty-two-dollar Amtrak back to West Twenty-Third before phones light up; text strictly when you land in Phoenix.",
        "",
        "The latch clicks shut. Roman logs $115 in DC receipts ($3,175 checking), powers his phone on, and puts MIRIAM CHO (V.O.) onto speaker.",
        "",
        "ROMAN",
        "Room is completely empty, Miriam, Hannah caught the Rosslyn Metro for Union Station five minutes ago before my screen even lit up. After one hundred fifteen dollars in Metro fares, plain meals, and certified copies, my checking sits honestly at three thousand one hundred seventy-five dollars and my Phoenix plane boards at eleven-forty-five. I can see Becker's two-minute Carl Hendricks clip already crossed four point eight million views overnight, so skip the media numbers and tell me straight what Grant Halstead just dropped in Washington before breakfast. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"knowledge_gained": "paid_115_dc_metro_meals_and_copies_checking_now_3175", "emotional": "unhurried_sensual_presence -> crisp_morning_alertness"}, "Roman logs $115 in ordinary DC incidentals bringing checking honestly to $3,175 and faces morning alerts"),
        "",
        "MIRIAM CHO (V.O.)",
        "Grant Halstead did not go to sleep after Brent Gallagher froze on Suite eight-twenty, Roman; he went straight to an elite Washington appellate firm and a friendly House Appropriations subcommittee chair! Fifteen minutes ago ICPA noticed a pre-emptive D.C. Circuit stay petition attacking Diane Okafor's Section Eighteen rule under the Major Questions Doctrine and First Amendment commercial speech, AND leaked draft text of Section Six-Fourteen, an appropriations funding rider designed to freeze FTC behavioral-design rulemaking dead ahead of the May fourteenth joint U.S.-E.U. vote! "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 75, {"name": "The May 14 D.C. Circuit Stay & Section 614 Rider", "activation_status": "active", "condition": "Following April 16's FTC-EU alignment and Novak's pivot onto Suite 820, ICPA's 42 tech platforms launch a D.C. Circuit Major Questions Doctrine stay petition alongside a House Appropriations Section 614 defunding rider threatening to kill the May 14 joint US-EU Behavioral-Design Rule before final vote, citing Carl Hendricks's 10:32 AM words out of context.", "exceptions": ["Carl Hendricks holds independent agency to file a public supplemental FTC clarification repudiating Halstead's use of his testimony", "Sharon Novak's bipartisan Suite 820 LDA oversight review exposes undisclosed K Street coalition coordination behind Appropriations sponsors"], "hard_invariants": ["Roman never accepts K Street safe-harbor compromises that gut statutory exit freedom", "Hannah covers the May 11-14 federal court and Hill markup strictly behind West 23rd's editorial firewall"], "intensity_driver": "icpa_launches_dc_circuit_major_questions_stay_and_section_614_appropriations_rider_targeting_may_14_vote", "cooldown_or_timer_hours": 648.0}, "Plant Season 4 Act III trigger for ICPA's D.C. Circuit stay and House Appropriations Section 614 rider ahead of May 14", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "MIRIAM CHO (V.O.)",
        "Even uglier: page nine of Halstead's D.C. Circuit brief quotes Carl Hendricks's ten-thirty-two a.m. divorce testimony out of context as 'sworn proof federal rulemaking destroys ordinary working-class clubs,' completely omitting Carl repudiating Gallagher twenty minutes later! That means ICPA is trying to turn Carl's genuine grief into their appellate shield before May fourteenth even arrives. Check your gate text before security too: Nolan Becker is booked on the same eleven-forty-five terminal concourse at Reagan National asking for ten clean minutes beside Priya Subramanian, and he already knows his raw April sixteenth gallery cut just turned Scottsdale into national news.",
    ])
    b232 = {
        "turn_metadata": {
            "beat_id": 232,
            "scene_title": "Aftermath: The Gallery Lens",
            "location_id": "arlington_economy_hotel_room_va",
            "in_world_timestamp": "2027-04-17T11:40:00Z",
            "in_world_day_label": "Saturday, Apr 17, 2027 - 7:40 AM EDT / 4:40 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h10m from Beat 231 (2027-04-17T01:30Z -> 11:40Z = Sat Apr 17, 7:40 AM EDT).",
            "why_cut_here": "Cuts cleanly after Hannah exits spotless, Roman logs $115 in DC expenses ($3,175 checking), and Miriam reveals Halstead's D.C. Circuit Major Questions stay and Section 614 Appropriations rider (planting `trg_s4_may_nprm_injunction_and_hill_rider`).",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halstead wants to bypass the April 16 technical loss by killing May 14's rule in the D.C. Circuit and House Appropriations; Roman and Miriam need to understand the exact May calendar before boarding.",
                    "what_if_they_fail": "Section 614 defunds the FTC behavioral rule dead and Halstead weaponizes Carl's 10:32 AM quote unchallenged.",
                    "why_now": "ICPA filed notice fifteen minutes ago and Roman's flight leaves DCA at 11:45 AM.",
                },
                "value_charge_flip": "post_hearing_calm: earned -> shattered_by_may_14_double_strike",
                "active_opposition_and_clock": "D.C. Circuit Major Questions stay + House Appropriations Section 614 rider ahead of May 14 + Becker's 4.8M-view clip surging online.",
                "someone_behaves_badly": "Grant Halstead quotes Carl Hendricks's 10:32 AM grief out of context inside a federal appellate brief while omitting Carl's 10:58 AM repudiation of K Street.",
            },
            "core_problem": "IS: Winning a technical hearing on the merits does not stop a 42-platform trade coalition from moving the war to federal appellate courts and House Appropriations. SHOULD: Real systemic accountability has to survive both procedural judo and selective quoting.",
            "pressure_and_dilemma": "Roman has $3,175 left in checking and a Scottsdale workshop to hold together, yet walking away lets Halstead use Carl Hendricks's honest pain to kill May 14.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah exits cleanly before Roman boots his phone, keeping West 23rd completely separated from Miriam's morning brief."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 14 joint US-EU Behavioral-Design Rule now faces twin legal and appropriations attacks."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's raw 2-minute Constitution Avenue exchange with Carl crossed 4.8M overnight views."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Planted live as Halstead unveils the D.C. Circuit Major Questions stay and Section 614 rider."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,175 after $115 DC Metro/meals/copies", "Becker's 2-minute April 16 clip hit 4.8M views overnight", "Halstead launched a D.C. Circuit Major Questions stay + Section 614 Appropriations rider citing Carl's 10:32 AM quote", "Becker wants 10 minutes at Reagan National beside Priya"],
                    "falsely_believes": ["None"],
                    "hides": ["Zero leaks to Hannah; she already left for Union Station"],
                    "must_not_know": ["What exact framing Becker chose for Episode Three until Gate C29"],
                    "nested_tom": ["Roman knows Carl Hendricks will be livid when he sees Halstead cherry-picking his 10:32 AM words in federal court."],
                },
                "npc_miriam_cho": {
                    "knows": ["ICPA filed D.C. Circuit notice and leaked Section 614 rider text", "Halstead quoted Carl's 10:32 AM testimony omitting his 10:58 AM reversal"],
                    "falsely_believes": ["None"],
                    "hides": ["Respect for how ruthlessly fast Halstead pivoted after losing Row One"],
                    "must_not_know": ["That Samira Patel will soon link Appropriations sponsors to ICPA PAC funds"],
                    "nested_tom": ["Miriam knows Roman is the only person Carl might actually listen to in Tempe next week."],
                },
            },
            "cause_and_effect": "April 16 locked Schedule D, firmware v2.4.1, and Roman's three-part line into the US-EU record -> Because Halstead cannot beat the technical facts -> ICPA pivots overnight to a D.C. Circuit Major Questions stay and House Appropriations Section 614 rider (planting `trg_s4_may_nprm_injunction_and_hill_rider`) while Becker's 4.8M-view clip explodes online.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Declares victory over K Street and says the rulemaking is now guaranteed.",
                    "original_chosen_reaction": "Immediately breaks down how Halstead moved the battlefield overnight into the D.C. Circuit and House Appropriations using Carl's own 10:32 AM words.",
                    "new_light_reframe": "Demonstrates realistic Washington institutional escalation and builds a genuine Season 4 Finale runway.",
                    "voice_fingerprint_check": "Pure Miriam Cho ('attacking Diane Okafor's Section Eighteen rule under the Major Questions Doctrine', 'completely omitting Carl repudiating Gallagher').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed realism shifting smoothly from morning warmth into tactical alertness.",
                    "whole_life_pressure": "Exact checking $3,175 after $115 DC incidentals; 11:45 AM DCA economy flight to Phoenix.",
                    "sensory_perceptions": {"sight": "Paper Metro card and FedEx copy stub stacked neatly beside his zipped canvas duffel.", "hearing": "Miriam's crisp Manhattan voice over speakerphone.", "touch_and_kinesthetics": "Cool phone screen glowing with viral clip alerts.", "smell": "Fresh morning air from cracked window.", "taste": "Bitter lobby coffee."},
                    "triggered_memories": ["Beat 219 booking $388 economy airfare; Beat 230 Carl's bruised stare by the marble pillar."],
                    "emotions": {"surface_emotion": "crisp_morning_alertness", "hidden_underlying_emotion": "cold_anger_at_halstead_using_carl_twice"},
                    "needs": ["Meet Becker and Priya cleanly at Reagan National Gate C29 before flying west"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded morning clarity leaving zero loose ends on Arthur's firewall sheet.",
                    "whole_life_pressure": "Catching $42 economy Amtrak back to Manhattan under Claire's 30% Q2 budget cut.",
                    "sensory_perceptions": {"sight": "Pale Arlington light across Roman's ringless wrist.", "hearing": "Distant Rosslyn traffic below.", "touch_and_kinesthetics": "Heavy canvas satchel strap over wool.", "smell": "Spring damp outside the hall.", "taste": "Mint toothpaste."},
                    "triggered_memories": ["Beat 222 leaving Arlington in Potomac fog before gavel."],
                    "emotions": {"surface_emotion": "composed_warm_parity", "hidden_underlying_emotion": "quiet_reluctance_returning_to_two_coasts"},
                    "needs": ["Reach Union Station on time with Arthur's disclosure log spotless"],
                    "intentions": "Board economy coach north to West 23rd Street.",
                    "internal_monologue": "One clean night without cameras or clocks. Now back onto Amtrak before Washington wakes up.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s232},
        "player_handoff": {
            "active_dilemma": "Halstead just escalated to a D.C. Circuit Major Questions stay and House Appropriations Section 614 rider quoting Carl Hendricks out of context, while Becker's 2-minute hearing clip hit 4.8 million views overnight.",
            "prompt": "Meet Nolan Becker and Priya Subramanian at Reagan National Gate C29 at 10:15 AM before your economy flight back to Phoenix.",
        },
    }
    beats.append((p232, b232))

    return beats


def _build_beats_233_236() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 233: Departure Gate at Reagan National
    # (Sat Apr 17, 2027, 10:15 AM EDT / 7:15 AM MST / 14:15 UTC - Reagan National Gate C29, DC)
    # =========================================================================
    p233 = (
        "Two hours and thirty-five minutes later at Saturday, April 17, 2027 at 10:15 AM EDT (14:15 UTC), crisp morning sun glints off jet bridges outside Reagan National Gate C29 as I sit beside Priya Subramanian with my economy Phoenix boarding pass and my three-thousand-one-hundred-seventy-five-dollar checking reality. "
        "Ten feet down the glass, Nolan Becker walks up carrying his own plain backpack and Burbank economy ticket, zero swagger left from Scottsdale, clearly rewired by watching two and a half hours of Room 432 through his east-gallery lens. "
        "Before Becker starts pitching me a sit-down edit note over airport coffee, I glance once at Priya's lighting phone screen and address Becker straight across the steel gate chairs: "
        "\"Four point eight million views overnight on a two-minute Constitution Avenue clip without paying a cent in releases, Nolan, so I am guessing Burbank stopped sweating Merit Entertainment Bond's clearance hold. "
        "Before my Phoenix plane boards at eleven-forty-five, skip the festival flattery and give me the unvarnished date on your Episode Three lock. "
        "Tell me straight what story you are cutting out of yesterday morning's room, and Priya, stop holding your breath over that screen and tell us if Seattle finally sent an actual calendar invite.\""
    )
    s233 = "\n".join([
        "INT. REAGAN NATIONAL AIRPORT, GATE C29 - MORNING",
        "",
        "Runway sun hits glass windows beside steel gate rows. NOLAN BECKER stops before Roman and PRIYA SUBRAMANIAN, holding a crumpled Burbank boarding pass.",
        "",
        "ROMAN",
        "Four point eight million views overnight on a two-minute Constitution Avenue clip without paying a cent in releases, Nolan, so I am guessing Burbank stopped sweating Merit Entertainment Bond's clearance hold. Before my Phoenix plane boards at eleven-forty-five, skip the festival flattery and give me the unvarnished date on your Episode Three lock. Tell me straight what story you are cutting out of yesterday morning's room, and Priya, stop holding your breath over that screen and tell us if Seattle finally sent an actual calendar invite.",
        "",
        "Nolan Becker laughs softly, genuinely disarmed rather than combative.",
        "",
        "NOLAN BECKER",
        "You beat my hush-money edit with a zero-NDA bank slip and then handed a working technician his own state's surety-bond docket on live camera instead of trying to humiliate him, Roman. Frankly, that wrecked my slick anti-hero outline and gave me a much better film. Glass House Pictures just locked global streaming premiere for Tuesday, May twelfth, exactly forty-eight hours before the FTC and Brussels cast their final May fourteenth vote. "
        + sc("N", "rule_or_effect", "trg_s4_premiere_cut_and_scottsdale_reckoning", 75, {"name": "The May 12 Streaming Premiere & Scottsdale Spotlight", "activation_status": "active", "condition": "Using unrestricted April 16 Constitution Avenue footage, Nolan Becker locks a nuanced May 12 global streaming premiere of 'The Velvet Trap' (48 hours before May 14's FTC-EU vote) framing Episode Three around Carl Hendricks's challenge to Roman's 12-chair sanctuary, flooding Scottsdale with viral tourists, copycat brokers, and national scrutiny.", "exceptions": ["Ray Mendoza's ironclad no-camera rule keeps commercial lenses strictly outside the roastery", "Open-sourcing unbranded workshop mechanics removes franchise exclusivity without selling student privacy"], "hard_invariants": ["Roman never monetizes viral FTC fame into a luxury licensing network", "Twelve Scottsdale chairs stay unfilmed and modestly priced"], "intensity_driver": "may_12_global_streaming_premiere_locked_48_hours_before_may_14_ftc_eu_vote", "cooldown_or_timer_hours": 600.0}, "Plant Season 4 Act III trigger for Becker's May 12 streaming premiere cut and viral Scottsdale backlash", trigger_id="trg_s4_premiere_cut_and_scottsdale_reckoning", targets=["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"]),
        "",
        "NOLAN BECKER",
        "Zero cheap Rio lies in Episode Three, Roman; Merit E and O signed off clean on federal gallery footage. Instead, I am cutting the whole finale around the hardest question Carl Hendricks asked you in that room: whether twelve folding chairs in a coffee shop is honest craft or just a tiny boutique brand leaving ten thousand lonely men locked outside in the parking lot. Oh, and fair warning: two Scottsdale lifestyle YouTubers already tagged Ray's roastery address under my viral clip this morning. "
        + sc("M", "person_or_agent", "npc_nolan_becker", 25, {"emotional": "razor_predatory_poise -> wry_unsparing_documentarian_respect"}, "Becker shifts from sensationalist ambush to a sharper, harder prestige cut centered on Carl Hendricks's critique"),
        "",
        "Becker nods once and heads cleanly toward Gate C34. Priya lifts her glowing phone screen, a genuine exhausted smile breaking through.",
        "",
        "PRIYA SUBRAMANIAN",
        "Seattle acoustics startup engineering VP just emailed ten minutes ago, Roman: they watched yesterday's FTC livestream and saw Sharon Novak close oversight cleanly. No fairy-tale offer today, just a three-hour final technical engineering panel locked for Wednesday, April twenty-first at nine a.m. Pacific. Real embedded audio work, zero social-app retention traps. Fly home and guard Ray's glass, because Hollywood just put Scottsdale on every phone screen in Arizona. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 25, {"emotional": "quiet_grounded_relief -> cautious_earned_hope", "knowledge_gained": "seattle_acoustics_startup_scheduled_final_technical_panel_april_21"}, "Priya earns her real Wednesday April 21 Seattle technical panel after April 16 closes cleanly"),
    ])
    b233 = {
        "turn_metadata": {
            "beat_id": 233,
            "scene_title": "Departure Gate at Reagan National",
            "location_id": "reagan_national_gate_dc",
            "in_world_timestamp": "2027-04-17T14:15:00Z",
            "in_world_day_label": "Saturday, Apr 17, 2027 - 10:15 AM EDT / 7:15 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m from Beat 232 (2027-04-17T11:40Z -> 14:15Z = Sat Apr 17, 10:15 AM EDT).",
            "why_cut_here": "Cuts after Becker locks the May 12 global streaming premiere (planting `trg_s4_premiere_cut_and_scottsdale_reckoning`) and warns Scottsdale YouTubers already tagged Ray's roastery, paired with Priya earning her Wednesday April 21 Seattle panel.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Becker's real Episode Three angle and premiere date before flying west; Becker wants Roman to know the film is no longer a cheap smear but a far sharper moral challenge.",
                    "what_if_they_fail": "Viral fame floods Ray Mendoza's quiet Scottsdale block and turns Roman's sanctuary into the exact spectacle he rejected.",
                    "why_now": "Becker's May 12 streaming lock sits 48 hours ahead of May 14's vote and Scottsdale tourists are already tagging Ray's address.",
                },
                "value_charge_flip": "documentary_threat: crude_smear -> sharper_existential_mirror",
                "active_opposition_and_clock": "May 12 global streaming premiere + Scottsdale YouTubers tagging Ray's alley + May 14 FTC-EU vote + Priya's April 21 Seattle panel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Beating Becker's Moura lie forced Becker to make a smarter, harder film centered on Carl's real critique, while viral clips already send content tourists toward Ray's quiet roastery. SHOULD: Honest craft must survive fame and scrutiny without hiding or turning commercial.",
            "pressure_and_dilemma": "Roman cannot ban public federal clips or viral viewers; he has to protect Ray's no-camera roastery and Marcus's peace while answering Carl's real question.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah rides Amtrak north cleanly while Roman flies west; zero overlap."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 12 streaming premiere lands 48 hours before May 14's joint US-EU vote."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's 4.8M-view clip already tagged Ray Mendoza's Scottsdale address online."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's appellate and Appropriations campaign accelerates ahead of May 14."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Planted live as Becker locks May 12 premiere framing Episode Three around Carl Hendricks's critique."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["May 12 streaming premiere drops 48 hours before May 14 FTC-EU vote", "Becker's Episode Three centers on Carl Hendricks's critique of twelve chairs", "Scottsdale YouTubers already tagged Ray's roastery address online", "Priya's Seattle technical panel is set for Wednesday April 21"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet worry for Ray and Marcus back in Scottsdale"],
                    "must_not_know": ["That Episode Three also includes an unblurred street clip of Hannah stepping out behind him (learned Beat 237)"],
                    "nested_tom": ["Roman recognizes Becker's new angle is infinitely tougher than a cheap Rio smear because Carl's question is actually fair."],
                },
                "npc_nolan_becker": {
                    "knows": ["Merit E&O approved federal gallery footage cleanly", "Episode Three locks May 12 centering on Carl Hendricks vs. Roman's 12 chairs", "Scottsdale creators already tagged Ray's shop"],
                    "falsely_believes": ["Roman will eventually feel forced to sit for a brief final-word check before picture lock"],
                    "hides": ["That his rough cut also includes a brief public sidewalk shot of Hannah exiting behind Roman"],
                    "must_not_know": ["About Roman's plan to open-source his syllabus later in Tempe"],
                    "nested_tom": ["Becker genuinely respects Roman now and wants a sharper intellectual clash, not tabloid trash."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her Seattle startup panel is officially booked for Wednesday April 21 at 9:00 AM Pacific"],
                    "falsely_believes": ["The compensation might still be near her old Sunnyvale level (turns out to be a realistic honest $148k pay cut)"],
                    "hides": ["Real vulnerability hoping this interview finally restores her livelihood"],
                    "must_not_know": ["About Halstead's Section 614 rider dates until next week"],
                    "nested_tom": ["Priya knows she earned this chance strictly through clean engineering and Roman holding the line."],
                },
            },
            "cause_and_effect": "Roman defeated Becker's Moura cut via Merit E&O and handled Carl Hendricks with genuine empathy on live camera -> Because Becker sees a far deeper film in Carl's critique -> Becker locks the May 12 global premiere around 'Twelve Chairs vs. K Street' (planting `trg_s4_premiere_cut_and_scottsdale_reckoning`) just as Priya lands her April 21 Seattle technical panel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nolan_becker",
                    "obvious_cliche_reaction": "Sneers furiously that he will still ruin Roman's reputation in May.",
                    "original_chosen_reaction": "Admits cleanly that Roman's unvarnished treatment of Carl wrecked his cheap anti-hero outline and made a much harder, better documentary built around Carl's legitimate question.",
                    "new_light_reframe": "Turns Becker into a prestige-HBO antagonist whose sharpest weapon is an uncomfortable truth rather than a lie.",
                    "voice_fingerprint_check": "Pure Nolan Becker ('wrecked my slick anti-hero outline', 'Merit E and O signed off clean on federal gallery footage').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate protective instinct toward Ray Mendoza's quiet alley and Marcus's sanity.",
                    "whole_life_pressure": "Boarding PHX coach flight at 11:45 AM; $3,175 checking.",
                    "sensory_perceptions": {"sight": "Silver jets taxiing outside DCA glass; Priya smiling down at her Seattle email.", "hearing": "Gate boarding chimes and rolling luggage wheels.", "touch_and_kinesthetics": "Paper boarding pass creased cleanly in his left palm.", "smell": "Terminal coffee and jet exhaust faintly by the jetway.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 214 Ray warning that loud Washington names bring tourists to twelve folding chairs."],
                    "emotions": {"surface_emotion": "steady_braced_realism", "hidden_underlying_emotion": "warm_relief_for_priya_mixed_with_scottsdale_urgency"},
                    "needs": ["Fly home to Scottsdale and shield Ray's roastery from viral tourists without turning combative"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Authentic filmmaker thrill at stumbling onto an unscripted human dilemma far richer than his original pitch.",
                    "whole_life_pressure": "May 12 streaming delivery deadline; Burbank edit bay overtime.",
                    "sensory_perceptions": {"sight": "Roman's unruffled posture beside Priya's glowing screen.", "hearing": "Burbank gate announcement echoing down Concourse C.", "touch_and_kinesthetics": "Light backpack strap on his shoulder.", "smell": "Airport espresso.", "taste": "Cold brew."},
                    "triggered_memories": ["Beat 229 Carl pushing K Street's note card aside live through Becker's monitor."],
                    "emotions": {"surface_emotion": "wry_unsparing_documentarian_respect", "hidden_underlying_emotion": "curiosity_how_roman_will_answer_carl"},
                    "needs": ["Get back to Burbank and lock Episode Three cleanly for May 12"],
                    "intentions": "Send West 23rd a press screener invite once rough picture locks next week.",
                    "internal_monologue": "He beat my cheap cut and accidentally handed me an Emmy finale. Let's see what happens when Scottsdale wakes up famous Monday morning.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Long-held tension easing slightly as an honest engineering door actually opens.",
                    "whole_life_pressure": "Zero-severance Alder firing; surviving on Maya's part-time Sunnyvale DSP rate; Wednesday April 21 panel prep.",
                    "sensory_perceptions": {"sight": "Calendar invite from Seattle acoustics VP glowing on her phone.", "hearing": "Becker warning about Scottsdale YouTubers.", "touch_and_kinesthetics": "Warm laptop bag resting on her knees.", "smell": "Airport concourse air.", "taste": "Mint gum."},
                    "triggered_memories": ["Beat 198 Seattle startup pausing her interview after Halstead's smear."],
                    "emotions": {"surface_emotion": "cautious_earned_hope", "hidden_underlying_emotion": "determination_to_ace_wednesday_panel"},
                    "needs": ["Fly back to Sunnyvale and prep cleanly for Wednesday's 3-hour DSP engineering interview"],
                    "intentions": "Keep Maya updated and stay ready if Diane Okafor needs anything before May 14.",
                    "internal_monologue": "Not an offer yet, just a real door open on Wednesday morning. That is all I ever asked for.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s233},
        "player_handoff": {
            "active_dilemma": "Becker just locked a sharper May 12 streaming premiere built around Carl Hendricks's critique, and Scottsdale YouTubers already tagged Ray Mendoza's roastery address under the 4.8M-view clip.",
            "prompt": "Fly home to Arizona and step into Ray Mendoza's Scottsdale roastery Monday morning, April 19, where viral tourists with phone gimbals and an angry Marcus are already waiting.",
        },
    }
    beats.append((p233, b233))

    # =========================================================================
    # BEAT 234: Tourists at the Roastery Glass
    # (Mon Apr 19, 2027, 10:30 AM MST / 1:30 PM EDT / 17:30 UTC - Scottsdale Roastery Studio, AZ)
    # =========================================================================
    p234 = (
        "Two days, three hours, and fifteen minutes later at Monday, April 19, 2027 at 10:30 AM MST (17:30 UTC), I step out of my dusty sedan into Ray Mendoza's Scottsdale roastery alley and see Becker's Reagan National warning standing right on the public sidewalk: two bright-smiling Scottsdale content creators holding phone gimbals toward Ray's front glass while narrating about 'the famous FTC seduction coach's secret coffee shop.' "
        "Before touching the studio door, I walk calmly up to the public curb with zero anger and zero dramatic lecture so they get zero viral outrage clip, politely ask them to keep working coffee customers off their lenses, and step inside where Ray Mendoza stands grim behind his cedar espresso counter beside a fuming Marcus waving a printed '12-Chair Licensing Network' pitch emailed overnight by a local franchise broker. "
        "Setting my canvas duffel quietly beside the twelve stacked steel chairs, I look straight at both men without dodging Ray's March twenty-seventh warning: "
        "\"They packed up their gimbals and walked down Scottsdale Road the second I refused to yell at their camera, Ray, so nobody filmed a single mug inside your glass. "
        "Still, you warned me three weeks ago that sitting under federal microphones makes a name louder than twelve folding chairs, and loud names pull tourists right onto your gravel. "
        "Marcus, stop glaring at that franchise broker's email like I invited him here, put every ounce of what went sideways while I was in Washington straight on the cedar counter, and tell me honestly whether our Tuesday and Saturday chairs stayed clean.\""
    )
    s234 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Outside the glass, two phone-gimbal content creators pack up bored and walk off. Inside, RAY MENDOZA wipes his espresso bar stone-faced while MARCUS slaps a printed franchise pitch onto cedar.",
        "",
        "ROMAN",
        "They packed up their gimbals and walked down Scottsdale Road the second I refused to yell at their camera, Ray, so nobody filmed a single mug inside your glass. Still, you warned me three weeks ago that sitting under federal microphones makes a name louder than twelve folding chairs, and loud names pull tourists right onto your gravel. Marcus, stop glaring at that franchise broker's email like I invited him here, put every ounce of what went sideways while I was in Washington straight on the cedar counter, and tell me honestly whether our Tuesday and Saturday chairs stayed clean. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "steady_braced_realism -> grounded_accountable_calm"}, "Roman returns to Scottsdale, calmly clears viral gimbal tourists without giving them outrage clips, and faces Ray and Marcus squarely"),
        "",
        "MARCUS",
        "Tuesday and Saturday both ran twelve full paid chairs while you were east, Roman, so your mid-April net clears cleanly once I reconcile utilities Thursday. Here is why my jaw hurts this morning: since Saturday's viral hearing clip dropped, forty-seven strangers emailed asking for 'VIP executive seats' at two thousand bucks a pop, two guys stood outside pointing phones at Walter's pickup, and some Paradise Valley franchise broker sent this deck offering to turn twelve chairs into a thirty-city network! "
        + sc("M", "person_or_agent", "npc_marcus", 50, {"emotional": "blunt_partner_pushback -> frayed_protective_anger", "knowledge_gained": "viral_dc_clip_triggered_47_vip_inquiries_and_franchise_licensing_pitch"}, "Marcus vents real frustration as viral FTC fame threatens to turn their quiet room into a spectacle"),
        "",
        "RAY MENDOZA",
        "I ate forty-two hundred dollars in January keeping corporate padlocks off my back door, Roman, and I banned Nolan Becker's van in March because this is a working neighborhood roastery, not a podcast set! Two regular bakery buyers asked me this morning if we turned into a celebrity hangout. Tell me right now how you keep May twelfth's documentary premiere from turning my sidewalk into a zoo, because my patience for cameras is zero! "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 50, {"emotional": "dry_grounded_caution -> flinty_territorial_warning"}, "Ray enforces his ironclad no-camera roastery boundary against viral spotlight"),
        "",
        "MARCUS",
        "And don't just shrug and say 'we stay small,' Roman! I watched Carl Hendricks on your C-SPAN feed Saturday night too, and the guy wasn't wrong: turning away forty-seven men while cameras swarm our alley makes us look like an exclusive velvet club in flannel shirts! "
        + sc("N", "rule_or_effect", "trg_s4_premiere_cut_and_scottsdale_reckoning", 50, {"activation_status": "firing", "intensity_level": "viral_tourists_and_franchise_brokers_descend_on_scottsdale_roastery_testing_twelve_chair_craft"}, "Viral DC fame hits Ray's roastery glass directly ahead of Becker's May 12 premiere", trigger_id="trg_s4_premiere_cut_and_scottsdale_reckoning", targets=["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"]),
        "",
        "Marcus taps Roman's phone buzzing beside the espresso grinder.",
        "",
        "MARCUS",
        "Better read your text from Tempe before you answer me, partner: Carl Hendricks just got a copy of Grant Halstead's D.C. Circuit brief quoting his divorce speech, and he wants to meet you alone at a plain Tempe diner Thursday night.",
    ])
    b234 = {
        "turn_metadata": {
            "beat_id": 234,
            "scene_title": "Tourists at the Roastery Glass",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-04-19T17:30:00Z",
            "in_world_day_label": "Monday, Apr 19, 2027 - 10:30 AM MST / 1:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 15 minutes",
            "calendar_check": "Advances monotonically +2d3h15m from Beat 233 (2027-04-17T14:15Z -> 2027-04-19T17:30Z = Mon Apr 19, 10:30 AM MST).",
            "why_cut_here": "Cuts right after Marcus and Ray confront Roman with the real local price of viral Washington fame AND Carl Hendricks reaches out from Tempe over Halstead's D.C. Circuit brief.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ray and Marcus want Roman to protect their quiet Scottsdale room from turning into a viral celebrity circus; Roman must find a real answer that neither sells out nor hides behind exclusivity.",
                    "what_if_they_fail": "Ray's roastery loses its neighborhood peace and Marcus burns out managing VIP tourists.",
                    "why_now": "Gimbal tourists just filmed outside Ray's window and May 12's global premiere looms 23 days away.",
                },
                "value_charge_flip": "scottsdale_sanctuary: quiet_refuge -> besieged_by_viral_spotlight",
                "active_opposition_and_clock": "Viral tourists + Paradise Valley franchise broker + Ray's zero-camera ultimatum + May 12 premiere clock + Carl Hendricks requesting a Thursday Tempe meeting.",
                "someone_behaves_badly": "Marcus snaps hot at Roman over forty-seven VIP inquiries and viral gimbals pointing at Walter's truck, and Ray draws a hard territorial line over his bakery customers.",
            },
            "core_problem": "IS: Winning on Constitution Avenue made Roman famous enough that viral tourists and franchise brokers are invading Ray's quiet alley while turning away forty-seven genuine inquiries looks like velvet-rope exclusivity. SHOULD: Real craft must be shareable without a brand, a camera, or a franchise.",
            "pressure_and_dilemma": "Expanding into a branded network recreates Meridian; hoarding twelve chairs under viral fame turns a coffee shop into a velvet rope.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah works Manhattan desk on economy budget while Roman handles Scottsdale fallout cleanly."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Halstead's D.C. Circuit brief just reached Carl Hendricks in Tempe."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Ray explicitly enforces his ironclad no-camera rule as YouTube tourists probe his storefront glass."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Carl Hendricks saw Halstead's D.C. Circuit brief misquoting his 10:32 AM remarks and texted Roman to meet Thursday."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "47 VIP inquiries, gimbal tourists, and a 30-city franchise pitch test whether 12 chairs survive fame."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Tuesday Apr 13 & Saturday Apr 17 Scottsdale sessions ran full; mid-April net clears Thursday", "47 VIP inquiries and a Paradise Valley franchise broker hit Marcus overnight", "Ray's bakery customers noticed the cameras", "Carl Hendricks wants to meet alone in Tempe Thursday night over Halstead's brief"],
                    "falsely_believes": ["None"],
                    "hides": ["An emerging radical idea to give away the workshop structure for free under zero branding"],
                    "must_not_know": ["What exact offer Priya will receive Wednesday from Seattle"],
                    "nested_tom": ["Roman realizes Marcus repeating Carl's critique means the open-source answer solves both Tempe and Scottsdale's celebrity trap at once."],
                },
                "npc_marcus": {
                    "knows": ["He ran two clean 12-chair circles solo while Roman was in DC", "Viral fame just dumped 47 VIP requests and a franchise pitch onto his inbox", "Carl Hendricks texted Roman from Tempe"],
                    "falsely_believes": ["Roman might keep insisting on staying a tiny closed 12-chair waitlist while tourists swarm the door"],
                    "hides": ["Genuine fatigue carrying local optics alone for five days"],
                    "must_not_know": ["About Roman's plan to open-source the syllabus freely"],
                    "nested_tom": ["Marcus respects Roman's honesty enough to tell him straight when the model is straining."],
                },
                "npc_ray_mendoza": {
                    "knows": ["He ate $4,200 in January and refuses to let his roastery become a media attraction", "Roman calmly cleared the two YouTubers without making a viral scene"],
                    "falsely_believes": ["May 12's documentary could bring a permanent camera circus onto his alley"],
                    "hides": ["Real loyalty to Roman beneath his gruff warning"],
                    "must_not_know": ["About Section 614 in Washington"],
                    "nested_tom": ["Ray trusts Roman only when Roman faces real problems without smooth talk."],
                },
            },
            "cause_and_effect": "Becker's 4.8M-view clip tagged Scottsdale -> Because gimbal tourists and franchise brokers immediately hit Ray's roastery -> Ray enforces his no-camera boundary and Marcus echoes Carl's exclusivity critique right as Carl Hendricks texts Roman from Tempe over Halstead's brief.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Celebrates the 47 VIP inquiries and begs Roman to cash in on the franchise deck.",
                    "original_chosen_reaction": "Hates the VIP tourists AND confronts Roman with the exact paradox Carl raised: turning away forty-seven men while cameras swarm makes twelve chairs look like a velvet rope in flannel.",
                    "new_light_reframe": "Sharpens Season 4's core thematic conflict between fame/exclusivity and unbranded craft.",
                    "voice_fingerprint_check": "Pure Marcus Holloway ('forty-seven strangers emailed asking for VIP executive seats', 'velvet club in flannel shirts').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep click of recognition hearing Marcus echo Carl's exact critique: fame is the new velvet rope unless you strip your own name off the method.",
                    "whole_life_pressure": "Checking $3,175 until Thursday mid-April net clears; Wednesday call with Sunnyvale and DC; Thursday Tempe diner with Carl.",
                    "sensory_perceptions": {"sight": "Glossy franchise binder sitting ugly on Ray's plain cedar counter; Carl's text glowing on his screen.", "hearing": "Espresso grinder whirring softly; Marcus pacing on concrete.", "touch_and_kinesthetics": "Warm Arizona sun through open alley steel doors.", "smell": "Freshly roasted Guatemalan beans.", "taste": "Clean dark roast."},
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 retreat check back across this exact cedar bar."],
                    "emotions": {"surface_emotion": "grounded_accountable_calm", "hidden_underlying_emotion": "crystallizing_conviction_to_open_source_the_room"},
                    "needs": ["De-escalate Ray and Marcus honestly and prep for Wednesday's call and Thursday's Tempe meeting"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaustion from five days solo mixed with fierce loyalty to the plain work.",
                    "whole_life_pressure": "CPA tax-season tail work plus two workshops plus 47 viral emails.",
                    "sensory_perceptions": {"sight": "Two YouTubers walking away down Scottsdale Road.", "hearing": "Roman refusing to get defensive.", "touch_and_kinesthetics": "Stiff paper binder under his knuckles.", "smell": "Dark coffee roast.", "taste": "Dry morning tea."},
                    "triggered_memories": ["Beat 214 warning Roman not to turn April 16 into a cable-news tour."],
                    "emotions": {"surface_emotion": "frayed_protective_anger", "hidden_underlying_emotion": "relief_that_roman_actually_listened"},
                    "needs": ["Find a durable way to answer genuine local demand without turning into Meridian"],
                    "intentions": "Reconcile mid-April workshop numbers by Thursday and cover Tuesday night with Roman.",
                    "internal_monologue": "At least he didn't tell me to relax. And if Carl Hendricks wants to meet in Tempe, Roman better bring a real answer.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Protective memory of January's $4,200 padlock scar sharpening his instinct against any outside circus.",
                    "whole_life_pressure": "Wholesale bakery accounts asking why kids with phone gimbals are filming his alley.",
                    "sensory_perceptions": {"sight": "Twelve neatly stacked steel chairs along his brick wall.", "hearing": "Quiet alley gravel once the YouTubers leave.", "touch_and_kinesthetics": "Worn canvas apron strings tied tight.", "smell": "Guatemalan roast cooling in the tray.", "taste": "Black drip coffee."},
                    "triggered_memories": ["Beat 117 staring at the brass Sonoran Palm padlock costing him $4,200."],
                    "emotions": {"surface_emotion": "flinty_territorial_warning", "hidden_underlying_emotion": "stubborn_respect_for_roman_handling_the_curb_quietly"},
                    "needs": ["Keep commercial cameras and viral traffic permanently off his shop"],
                    "intentions": "Hold Roman to plain daylight boundaries ahead of May 12.",
                    "internal_monologue": "He cleared those kids in ninety seconds without raising his voice once. Still, May twelfth is coming fast.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s234},
        "player_handoff": {
            "active_dilemma": "Viral fame from Becker's clip just brought phone gimbals and a 30-city franchise pitch onto Ray's quiet alley while Carl Hendricks texts requesting a Thursday Tempe meeting over Halstead's D.C. Circuit brief.",
            "prompt": "Dial into Wednesday's split-screen call with Priya, Maya, Dennis, Miriam, and Diane Okafor right after Priya wraps her 3-hour Seattle technical panel.",
        },
    }
    beats.append((p234, b234))

    # =========================================================================
    # BEAT 235: The Seattle Panel & Section Six-Fourteen
    # (Wed Apr 21, 2027, 1:10 PM MST / 1:10 PM PDT / 4:10 PM EDT / 20:10 UTC - Scottsdale Roastery Studio, AZ)
    # =========================================================================
    p235 = (
        "Two days, two hours, and forty minutes later at Wednesday, April 21, 2027 at 1:10 PM MST (1:10 PM PDT in Sunnyvale, 4:10 PM EDT in Washington and New York, 20:10 UTC), afternoon desert glare crosses Ray's quiet back cedar table as I open a four-way video bridge linking Priya Subramanian, Maya, and Dennis inside Maya's Sunnyvale lab with Miriam Cho at Chambers Street and FTC Deputy Staff Director Diane Okafor joining briefly from Constitution Avenue. "
        "Knowing Priya just walked off her three-hour final Seattle acoustics engineering panel forty minutes ago, I put her real livelihood ahead of Washington's K Street noise right in my opening sentence: "
        "\"Washington can wait thirty seconds, Director Okafor, because Priya just finished three hours of embedded signal-processing interviews in Seattle after getting fired by Alder with zero severance seven weeks ago. "
        "Give it to us straight with zero fairy tales, Priya: did Seattle actually put an honest offer in your inbox, and Maya, confirm your April retainers are still holding clean even with that January fifteen-grand scar? "
        "Then Director Okafor and Miriam, lay the exact May calendar on this cedar table: what dates did the D.C. Circuit and House Appropriations just lock for Grant Halstead's Major Questions stay and Section Six-Fourteen rider?\""
    )
    s235 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "Afternoon sun hits cedar. On Roman's four-way laptop screen: PRIYA SUBRAMANIAN, MAYA, and DENNIS in Sunnyvale beside MIRIAM CHO in Manhattan and DIANE OKAFOR in Washington.",
        "",
        "ROMAN",
        "Washington can wait thirty seconds, Director Okafor, because Priya just finished three hours of embedded signal-processing interviews in Seattle after getting fired by Alder with zero severance seven weeks ago. Give it to us straight with zero fairy tales, Priya: did Seattle actually put an honest offer in your inbox, and Maya, confirm your April retainers are still holding clean even with that January fifteen-grand scar? Then Director Okafor and Miriam, lay the exact May calendar on this cedar table: what dates did the D.C. Circuit and House Appropriations just lock for Grant Halstead's Major Questions stay and Section Six-Fourteen rider?",
        "",
        "Priya lifts a printed offer sheet toward her Sunnyvale webcam, smiling with dry, deeply grounded pride.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Zero fairy tales, Roman: Senior Embedded DSP Engineer starting June first at one hundred forty-eight thousand dollars base, zero unicorn stock options, nearly a forty-percent cut from my old Alder package, and a small team building real medical-hearing acoustic filters! I signed it ten minutes ago. Maya kept my groceries paid for seven weeks when Valley recruiters wouldn't return my calls, and I finally get to write clean code again. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 50, {"emotional": "cautious_earned_hope -> steady_unbought_vindication", "social_relational": "accepts_modest_148k_seattle_embedded_dsp_offer_starting_june_1"}, "Priya earns and accepts an honest, realistic $148k Seattle medical-acoustics engineering job starting June 1"),
        "",
        "MAYA (ON SCREEN)",
        "My January fifteen-grand Biscayne hole is still permanently baked into our Q-one tax sheet, Roman, zero magic bailout, yet both April Sunnyvale hardware milestones cleared clean on time. We're throwing Priya a cheap taco send-off next month once May closes.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Congratulations, Ms. Subramanian; you earned every dollar of that chair. Now hear the brutal May calendar without sugarcoating, Mr. Halek: twenty minutes ago the D.C. Circuit granted ICPA expedited oral argument on their Major Questions Doctrine stay for Tuesday, May eleventh! Two days later, Thursday May thirteenth, House Appropriations marks up Section Six-Fourteen, the funding rider barring FTC enforcement of behavioral-design rules, twenty-four hours before our joint U.S.-E.U. final vote on Friday, May fourteenth! "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 50, {"activation_status": "firing", "intensity_level": "may_11_dc_circuit_may_13_section_614_markup_and_may_14_joint_ftc_eu_vote_locked"}, "Federal appellate court and House Appropriations lock May 11, May 13, and May 14 collision calendar", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "And read Halstead's centerpiece exhibit in that May eleventh stay petition, Roman: he pasted Carl Hendricks's ten-thirty-two a.m. testimony verbatim to tell three federal appellate judges that Section Eighteen crushes blue-collar social clubs! Unless Carl voluntarily puts a sworn supplemental correction onto the public docket repudiating Halstead's framing, those judges are going to read K Street's cropped quote cold.",
        "",
        "DENNIS (ON SCREEN)",
        "Good thing Carl texted you for Tempe tomorrow night, Roman. Tell him straight what Halstead just did to his name in federal court.",
    ])
    b235 = {
        "turn_metadata": {
            "beat_id": 235,
            "scene_title": "The Seattle Panel & Section Six-Fourteen",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-04-21T20:10:00Z",
            "in_world_day_label": "Wednesday, Apr 21, 2027 - 1:10 PM MST / 4:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2d2h40m from Beat 234 (2027-04-19T17:30Z -> 2027-04-21T20:10Z = Wed Apr 21, 1:10 PM MST).",
            "why_cut_here": "Cuts cleanly after celebrating Priya's realistic $148k medical-acoustics offer (honoring Maya's $15k Q1 scar) and locking the razor-sharp May 11 / May 13 / May 14 Season 4 Finale gauntlet.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Diane Okafor, and Miriam need to counter Halstead's May 11 D.C. Circuit stay and May 13 Section 614 rider without coercing Carl Hendricks; Priya closes her long whistleblower survival arc honestly.",
                    "what_if_they_fail": "Halstead's cropped Carl Hendricks quote persuades D.C. Circuit judges to stay Section 18 and Section 614 defunds the rule 24 hours before May 14.",
                    "why_now": "D.C. Circuit just set May 11 oral argument twenty minutes ago and Roman meets Carl in Tempe tomorrow night.",
                },
                "value_charge_flip": "season_4_runway: open -> locked_on_may_11_12_13_14_collision",
                "active_opposition_and_clock": "May 11 D.C. Circuit stay + May 12 Becker premiere + May 13 House Appropriations Section 614 markup + May 14 joint FTC-EU vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halstead weaponized Carl Hendricks's cropped 10:32 AM grief inside a federal appellate brief aimed at three D.C. Circuit judges. SHOULD: Only Carl himself, acting freely as an unbought adult, can repudiate K Street's distortion.",
            "pressure_and_dilemma": "Roman cannot ask Carl for a political favor in Tempe without repeating Gallagher's mistake; Roman has to meet Carl with real honesty about Tempe's Tuesday nights first.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero overlap with Hannah's desk; Roman handles strictly his own legal/public-record lane."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May 14 joint US-EU Behavioral-Design Rule final vote locked behind May 11 court and May 13 Hill markup."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "May 12 premiere now sits dead-center between May 11 D.C. Circuit and May 13 Appropriations markup."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Exact May 11 and May 13 dates lock in with Carl's cropped quote at the center of Halstead's brief."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "active_latent", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Carl Hendricks's Tempe dinner tomorrow directly tests whether Roman has a real answer beyond 12 exclusive chairs."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Priya accepted a modest, real $148k Seattle medical-acoustics DSP job starting June 1", "Maya's $15k Q1 scar remains permanent while April retainers cleared", "May 11 D.C. Circuit stay, May 12 Becker premiere, May 13 Section 614 markup, May 14 joint FTC-EU vote are all locked", "Halstead pasted Carl's cropped 10:32 AM quote into the D.C. Circuit brief"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from Sunnyvale or Miriam"],
                    "must_not_know": ["That Samira Patel is about to expose ICPA PAC links to the Section 614 Appropriations sponsors"],
                    "nested_tom": ["Roman knows asking Carl to file a correction without first answering Carl's Tempe question would feel just as manipulative as Gallagher."],
                },
                "npc_priya_subramanian": {
                    "knows": ["She signed a clean $148k Senior Embedded DSP Engineer offer starting June 1 in Seattle", "Her FTC testimony remains intact heading into May 11-14"],
                    "falsely_believes": ["None"],
                    "hides": ["Deep emotional relief after seven scary weeks of blacklisting"],
                    "must_not_know": ["About Becker's street clip of Hannah"],
                    "nested_tom": ["Priya knows Maya's quiet loyalty and Roman's four minutes on Broadway carried her through."],
                },
                "npc_diane_okafor": {
                    "knows": ["May 11 D.C. Circuit oral argument and May 13 Section 614 markup sit directly in front of May 14's joint US-EU vote"],
                    "falsely_believes": ["Carl Hendricks may stay silent out of exhaustion"],
                    "hides": ["Real strain defending Section 18 simultaneously in appellate court and Congress"],
                    "must_not_know": ["About Roman's private Thursday Tempe dinner with Carl"],
                    "nested_tom": ["Okafor trusts Miriam and Roman never to cross into witness coaching."],
                },
            },
            "cause_and_effect": "April 16 closed cleanly with Sharon Novak shutting down Rayburn -> Because Seattle watched Priya's spotless technical record -> Priya earns a modest $148k medical-acoustics engineering offer starting June 1, while Diane Okafor reveals Halstead's May 11 D.C. Circuit stay and May 13 Section 614 markup resting directly on Carl Hendricks's cropped 10:32 AM testimony.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Announces she just landed a $400k VP job at a glamorous unicorn startup.",
                    "original_chosen_reaction": "Takes real grounded pride in a nearly 40% pay cut to $148k building medical-hearing acoustic filters with zero unicorn stock and zero retention traps.",
                    "new_light_reframe": "Honors the series' core realism: integrity costs real money and buys back clean craft.",
                    "voice_fingerprint_check": "Pure Priya Subramanian ('one hundred forty-eight thousand dollars base, zero unicorn stock options', 'real medical-hearing acoustic filters').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, genuine warmth watching Priya hold up an honest engineering offer after seven brutal weeks.",
                    "whole_life_pressure": "Checking $3,175 ahead of Thursday mid-April workshop payout; meeting Carl Hendricks in Tempe tomorrow night.",
                    "sensory_perceptions": {"sight": "Priya's paper offer sheet glowing beside Maya's oscilloscope; Diane Okafor's crisp federal seal behind her.", "hearing": "Four overlapping voices syncing cleanly across three time zones.", "touch_and_kinesthetics": "Warm cedar wood beneath his forearms.", "smell": "Roasting espresso beans in the front room.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 138 handing Miriam's card to Priya in four minutes and forty seconds on Broadway."],
                    "emotions": {"surface_emotion": "steady_grounded_resolve", "hidden_underlying_emotion": "quiet_joy_for_priya_and_clarity_for_tempe"},
                    "needs": ["Meet Carl Hendricks honestly in Tempe tomorrow night with zero coercion and a real open-source answer"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Weight of blacklisting lifting cleanly off her shoulders.",
                    "whole_life_pressure": "Moving to Seattle before June 1 on a realistic budget.",
                    "sensory_perceptions": {"sight": "Dennis and Maya grinning beside her.", "hearing": "Diane Okafor congratulating her from Washington.", "touch_and_kinesthetics": "Signed paper offer warm in her hand.", "smell": "Solder flux and green tea in Sunnyvale.", "taste": "Sweet tea."},
                    "triggered_memories": ["Beat 187 getting locked out of Alder with zero severance."],
                    "emotions": {"surface_emotion": "steady_unbought_vindication", "hidden_underlying_emotion": "deep_gratitude_to_maya_and_roman"},
                    "needs": ["Finish her part-time Sunnyvale deliverables cleanly before moving north"],
                    "intentions": "Remain available on public record if Diane Okafor needs technical backup before May 14.",
                    "internal_monologue": "Forty percent pay cut and the cleanest conscience I have had in seven years. Worth every penny.",
                },
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Battle-hardened regulator calm preparing for a four-day May gauntlet.",
                    "whole_life_pressure": "Coordinating FTC Solicitor General appellate briefing with Brussels DG CONNECT ahead of May 14.",
                    "sensory_perceptions": {"sight": "Four-day red calendar strip on her desk: May 11, 12, 13, 14.", "hearing": "Miriam explaining Halstead's cropped Carl Hendricks quote.", "touch_and_kinesthetics": "Cool aluminum laptop bezel.", "smell": "Federal office paper.", "taste": "Plain tea."},
                    "triggered_memories": ["Beat 226 Vermeulen promising EU DSA Article 25 harmonization."],
                    "emotions": {"surface_emotion": "crisp_institutional_grit", "hidden_underlying_emotion": "determination_not_to_let_section_614_kill_four_months_of_work"},
                    "needs": ["Keep the administrative record airtight through May 11 oral argument"],
                    "intentions": "Finalize the FTC D.C. Circuit opposition brief ahead of May 11.",
                    "internal_monologue": "May eleventh court, May twelfth movie, May thirteenth rider, May fourteenth vote. Nobody in Washington gets sleep next month.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s235},
        "player_handoff": {
            "active_dilemma": "Priya just signed her realistic $148k Seattle medical-acoustics job, while May 11 (D.C. Circuit), May 12 (Becker premiere), May 13 (Section 614 rider), and May 14 (joint US-EU vote) just locked onto the board with Halstead misquoting Carl Hendricks.",
            "prompt": "Collect your honest mid-April Scottsdale workshop net Thursday and drive down to a plain Tempe diner patio to meet Carl Hendricks with zero cameras and zero manipulation.",
        },
    }
    beats.append((p235, b235))

    # =========================================================================
    # BEAT 236: Chair Thirteen in Tempe
    # (Thu Apr 22, 2027, 6:45 PM MST / 9:45 PM EDT / Fri 01:45 UTC - Tempe Diner Patio, AZ)
    # =========================================================================
    p236 = (
        "Twenty-nine hours and thirty-five minutes later at Thursday, April 22, 2027 at 6:45 PM MST (Friday 01:45 UTC), after Marcus reconciled our paid mid-April twelve-chair Scottsdale sessions cleanly and transferred nine hundred twenty dollars net after his split, Ray's utilities, and tax reserve, bringing my honest checking balance from three thousand one hundred seventy-five up to four thousand ninety-five dollars ahead of May first rent, I drive down to a plain neon-lit diner patio in Tempe to meet Carl Hendricks alone. "
        "Zero cameras, zero lawyers, zero press, and I pay three dollars for my own iced tea at the counter before sitting opposite Carl, who already has Grant Halstead's printed D.C. Circuit brief folded hard beside his elbow. "
        "Setting a plain twelve-page stapled syllabus draft flat beside my ringless left hand without sliding it over like a sales pitch, I meet his sharp stare straight: "
        "\"First rule before we touch Grant Halstead's federal brief, Carl: I did not drive down to Tempe to recruit you as my Washington mascot, and I am not asking you to sign a single page for me tonight. "
        "What Halstead did on page nine, pasting your ten-thirty-two divorce testimony to defend Silicon Valley's dating-app churn quotas while deleting your ten-fifty-eight repudiation of K Street, belongs strictly between you and your own name. "
        "What brought me down Mill Avenue is the question you threw at my chest in that marble corridor Friday: where do regular guys in Tempe go next Tuesday when my twelve folding chairs in Scottsdale stay full? "
        "Read the plain cover line on those twelve stapled pages beside my glass: zero trademark, zero monthly royalty, zero Roman Halek brand, free Creative Commons facilitation notes so you and those two decent guys from your winter Tuesday circle can run an honest room in a Tempe library or diner booth for the price of iced tea.\""
    )
    s236 = "\n".join([
        "EXT. TEMPE NEIGHBORHOOD DINER PATIO, ARIZONA - DUSK",
        "",
        "Desert dusk warms scratched steel tables. CARL HENDRICKS sits beside Halstead's creased D.C. Circuit brief as Roman sets a plain 12-page stapled syllabus beside his own paid iced tea.",
        "",
        "ROMAN",
        "First rule before we touch Grant Halstead's federal brief, Carl: I did not drive down to Tempe to recruit you as my Washington mascot, and I am not asking you to sign a single page for me tonight. What Halstead did on page nine, pasting your ten-thirty-two divorce testimony to defend Silicon Valley's dating-app churn quotas while deleting your ten-fifty-eight repudiation of K Street, belongs strictly between you and your own name. What brought me down Mill Avenue is the question you threw at my chest in that marble corridor Friday: where do regular guys in Tempe go next Tuesday when my twelve folding chairs in Scottsdale stay full? Read the plain cover line on those twelve stapled pages beside my glass: zero trademark, zero monthly royalty, zero Roman Halek brand, free Creative Commons facilitation notes so you and those two decent guys from your winter Tuesday circle can run an honest room in a Tempe library or diner booth for the price of iced tea. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "tempe_diner_patio", "knowledge_gained": "earned_920_mid_april_workshop_net_checking_now_4095_drafted_open_source_syllabus", "emotional": "steady_grounded_resolve -> generous_unbranded_clarity"}, "Roman logs +$920 earned mid-April workshop net ($4,095 checking) and offers Carl an unbranded, zero-royalty open-source facilitation syllabus"),
        "",
        "Carl stares down at the plain stapled cover for four quiet seconds before flipping to page three.",
        "",
        "CARL HENDRICKS",
        "Hold on, Roman. You turned down a Paradise Valley franchise pitch Monday morning, your famous twelve chairs have forty-seven guys knocking on the door, and your answer is to strip your own name off your workshop guide and give it away for zero dollars so anybody in Tempe can use a library conference room? "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 50, {"emotional": "prickly_unbought_pride -> startled_respectful_appraisal"}, "Carl recognizes Roman is giving away the craft with zero brand capture or hidden angle"),
        "",
        "CARL HENDRICKS",
        "Wait, read line four of page three out loud: 'Never charge exit penalties, never track biometric scores, and measure success strictly by whether a man eventually stops needing the room.' Damn it, Halek, you actually listened to me in that hallway. I figured once Becker's cameras clicked off you would forget Tempe existed.",
        "",
        "Carl taps Grant Halstead's creased federal brief hard with two knuckles, cold anger returning cleanly.",
        "",
        "CARL HENDRICKS",
        "Now look at what that smooth bastard Halstead did to me Monday without even calling my phone: he quoted my divorce in front of three federal appellate judges to protect dating apps that farm lonely guys! I am NOT doing a favor for you or Diane Okafor, Roman. I am drafting my own two-page sworn supplemental clarification for the FTC docket this weekend because nobody on K Street gets to rent my eleven-year marriage to kill consumer law! "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 50, {"activation_status": "firing", "intensity_level": "carl_hendricks_commits_independently_to_filing_sworn_supplemental_clarification_repudiating_halstead"}, "Carl commits independently to filing a sworn supplemental FTC clarification repudiating Halstead's D.C. Circuit quote", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "Carl slips the plain twelve-page stapled guide cleanly inside his work jacket.",
        "",
        "CARL HENDRICKS",
        "I am texting my two buddies from North Scottsdale tonight about booking the Tempe public library room Tuesday at seven. Zero wristbands, zero fourteen-hundred-dollar drafts, and zero cameras. I'll drop a notarized copy of my docket statement by your neighborhood bar Monday night once my clerk stamps it.",
    ])
    b236 = {
        "turn_metadata": {
            "beat_id": 236,
            "scene_title": "Chair Thirteen in Tempe",
            "location_id": "tempe_diner_patio",
            "in_world_timestamp": "2027-04-23T01:45:00Z",
            "in_world_day_label": "Thursday, Apr 22, 2027 - 6:45 PM MST / 9:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 35 minutes",
            "calendar_check": "Advances monotonically +1d5h35m from Beat 235 (2027-04-21T20:10Z -> 2027-04-23T01:45Z = Thu Apr 22, 6:45 PM MST).",
            "why_cut_here": "Cuts on Carl tucking the unbranded open-source syllabus into his jacket and committing on his own terms to both a free Tempe library circle and a notarized supplemental FTC filing repudiating Halstead.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to answer Carl's real Tempe question honestly without recruiting or manipulating him; Carl wants to test whether Roman's integrity exists off-camera.",
                    "what_if_they_fail": "Carl stays cynical, refuses to correct Halstead's brief, and Roman's twelve-chair craft stays trapped as a small exclusive waitlist.",
                    "why_now": "Halstead's D.C. Circuit brief is already live and May 11 oral argument sits 19 days away.",
                },
                "value_charge_flip": "craft_scale_paradox: trapped_between_franchise_and_exclusivity -> unlocked_via_unbranded_open_source",
                "active_opposition_and_clock": "Halstead's May 11 D.C. Circuit brief + Becker's May 12 premiere asking whether twelve chairs is just a boutique brand.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Scaling via capital recreates Meridian; hoarding twelve chairs leaves regular men like Carl out in the parking lot. SHOULD: Giving away the unbranded craft freely lets ordinary men build honest rooms anywhere while keeping Roman's own twelve chairs modest and unbought.",
            "pressure_and_dilemma": "Stripping his own name and royalties off the syllabus means Roman never cashes out on his fame, earning only modest local workshop tuition ($4,095 checking ahead of May 1 rent).",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap; strictly private citizen conversation on a Tempe diner patio."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Carl commits independently to putting a notarized supplemental correction onto the federal FTC record."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Zero cameras in Tempe; Roman refuses to turn this moment into media theater."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Carl's independent decision to repudiate Halstead's page-nine brief undermines ICPA's centerpiece May 11 exhibit."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Open-sourcing the unbranded 12-chair syllabus directly answers Carl's critique and defuses the exclusivity trap."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $4,095 after +$920 earned mid-April 12-chair net", "Carl is launching a free Tuesday library circle in Tempe using the unbranded Creative Commons syllabus", "Carl is filing his own notarized supplemental FTC correction Monday repudiating Halstead's brief"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing"],
                    "must_not_know": ["About Becker's press screener invite arriving at West 23rd Street with a street shot of Hannah"],
                    "nested_tom": ["Roman sees Carl chose both actions out of his own fierce dignity, zero coercion required."],
                },
                "npc_carl_hendricks": {
                    "knows": ["Roman gave away his entire facilitation syllabus with zero trademark, zero royalties, and zero cameras", "Halstead misused his divorce testimony on page 9 of the D.C. Circuit brief"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet relief that Tuesday nights in Tempe won't be empty anymore"],
                    "must_not_know": ["About Section 614 PAC funding links Samira Patel is uncovering in New York"],
                    "nested_tom": ["Carl respects that Roman answered his hallway anger with real unbranded generosity instead of a sales pitch."],
                },
            },
            "cause_and_effect": "Carl challenged Roman in DC's marble corridor and Halstead cropped Carl's words in federal court -> Because Roman answers Carl off-camera in Tempe by open-sourcing his entire unbranded 12-chair syllabus for free -> Carl launches a free Tempe library circle AND commits independently to filing a sworn supplemental correction repudiating Halstead's brief.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Becomes Roman's devoted assistant and asks to co-teach at Ray's roastery.",
                    "original_chosen_reaction": "Takes the unbranded guide to start his own independent free Tempe library circle with his two winter buddies and files his FTC clarification strictly to defend his own name.",
                    "new_light_reframe": "Proves the entire four-season thesis: real craft makes people autonomous peers, never followers.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('booking the Tempe public library room Tuesday at seven', 'nobody on K Street gets to rent my eleven-year marriage').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment echoing Beat 50 in Scottsdale and Beat 1 in Vegas: giving away the secret breaks the old cage forever.",
                    "whole_life_pressure": "Checking $4,095 ahead of May 1 $1,100 Ray rent; West 23rd ethics bridge Saturday morning.",
                    "sensory_perceptions": {"sight": "Carl tucking twelve plain stapled pages inside his canvas work jacket under neon dusk.", "hearing": "Diner screen door slapping gently behind servers.", "touch_and_kinesthetics": "Cool condensation on his three-dollar iced tea glass.", "smell": "Grilled onions and warm desert asphalt.", "taste": "Unsweetened black tea."},
                    "triggered_memories": ["Beat 1 betting Tarek prime rib on flying without instruments; Beat 63 twelve honest chairs."],
                    "emotions": {"surface_emotion": "generous_unbranded_clarity", "hidden_underlying_emotion": "quiet_peace_having_finally_answered_jonahs_and_carls_critique"},
                    "needs": ["Share the open-source syllabus with Marcus, Ray, and the Scottsdale regulars Sunday"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn working-class autonomy turning pain into practical action.",
                    "whole_life_pressure": "Lost $2,800 still queued in Arizona restitution; Friday hospital pump shift at 7:00 AM.",
                    "sensory_perceptions": {"sight": "Plain unbranded black ink on white copy paper.", "hearing": "Evening traffic humming along Mill Avenue.", "touch_and_kinesthetics": "Crisp stapled corner snug inside his jacket pocket.", "smell": "Desert night breeze.", "taste": "Plain diner coffee."},
                    "triggered_memories": ["Beat 229 reading the raised Arizona state seal on Exhibit 4 in Room 432."],
                    "emotions": {"surface_emotion": "startled_respectful_appraisal", "hidden_underlying_emotion": "quiet_relief_having_a_real_tuesday_plan"},
                    "needs": ["Notarize his 2-page FTC clarification Monday and book the Tempe library room"],
                    "intentions": "Text his two North Scottsdale buddies tonight and meet Roman briefly Monday night to share the public docket receipt.",
                    "internal_monologue": "No logo, no monthly draft, no cameras. First honest deal anybody handed me since my divorce.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s236},
        "player_handoff": {
            "active_dilemma": "Carl Hendricks took your unbranded Creative Commons syllabus to launch a free Tempe library circle and committed independently to filing a sworn FTC clarification Monday repudiating Halstead's brief.",
            "prompt": "Dial onto Pacific Monthly's formal recorded Saturday ethics bridge with Claire Bennett, Arthur Glick, Samira Patel, and Hannah Cole as West 23rd unveils both Section 614's PAC trail and Nolan Becker's May 12 press screener invite.",
        },
    }
    beats.append((p236, b236))

    return beats


def _build_beats_237_240() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 237: Thirty Percent Less Budget, One Hundred Percent Ink
    # (Sat Apr 24, 2027, 10:15 AM MST / 1:15 PM EDT / 17:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p237 = (
        "Thirty-nine hours and thirty minutes later at Saturday, April 24, 2027 at 10:15 AM MST (1:15 PM EDT, 17:15 UTC), crisp Arizona daylight crosses my plain Phoenix kitchen oak as I sit completely alone before Pacific Monthly's formal recorded ethics bridge linking Claire Bennett, General Counsel Arthur Glick, Samira Patel, and Hannah Cole back on West Twenty-Third Street. "
        "Keeping my Tempe conversation with Carl Hendricks and my Creative Commons syllabus draft completely off Manhattan's tape so zero back-channel tips ever touch our editorial wall, I open strictly as an on-record named subject after seeing Glass House Pictures' morning press release announcing May twelfth screeners: "
        "\"Roman Halek on your recorded ethics bridge at one-fifteen Eastern, Claire, Arthur, Samira, Hannah, alone at my Phoenix table with zero private FTC filings or Arizona witness talk crossing your wall. "
        "Sharon Novak's formal Rayburn closure took Congress off your corporate board's neck last Friday, yet I just saw Glass House Pictures' trade release announcing May twelfth press screeners forty-eight hours before May fourteenth's joint vote. "
        "Give me strictly West Twenty-Third Street's institutional picture on Arthur's tape: did your corporate parent lift a cent of that thirty-percent Q-two travel cut, what public trail did Samira just uncover on House Appropriations Section Six-Fourteen, and what did Nolan Becker's publicist put inside your screener invitation?\""
    )
    s237 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright sun hits plain oak beside Roman's speakerphone: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) on West 23rd Street.",
        "",
        "ROMAN",
        "Roman Halek on your recorded ethics bridge at one-fifteen Eastern, Claire, Arthur, Samira, Hannah, alone at my Phoenix table with zero private FTC filings or Arizona witness talk crossing your wall. Sharon Novak's formal Rayburn closure took Congress off your corporate board's neck last Friday, yet I just saw Glass House Pictures' trade release announcing May twelfth press screeners forty-eight hours before May fourteenth's joint vote. Give me strictly West Twenty-Third Street's institutional picture on Arthur's tape: did your corporate parent lift a cent of that thirty-percent Q-two travel cut, what public trail did Samira just uncover on House Appropriations Section Six-Fourteen, and what did Nolan Becker's publicist put inside your screener invitation?",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Zero corporate miracles in New York, Mr. Halek. Sharon Novak's formal closure shut down our holding board's panic over Hill legal bills, yet our thirty-percent Q-two investigative travel cut stays locked straight through June thirtieth. Hannah covers May eleventh's D.C. Circuit argument and May fourteenth's Brussels ratification vote solo on economy trains and budget airfare. "
        + sc("M", "person_or_agent", "npc_claire", 25, {"emotional": "dry_relieved_command -> flinty_unbought_resolve"}, "Claire confirms Novak's closure ended board panic while the 30% Q2 travel cut stays permanently locked"),
        "",
        "SAMIRA PATEL (V.O.)",
        "Meanwhile I stayed glued to FEC and Senate Lobbying Disclosure Act registries all week, Roman, zero leaks needed. Two of the three House Appropriations subcommittee sponsors who quietly slipped Section Six-Fourteen into May thirteenth's omnibus markup received bundled maximum PAC checks from ICPA member platforms AND paid 'community roundtable' event fees straight to Brent Gallagher's American Men's Wellness Coalition! We publish that public money trail next week. "
        + sc("M", "person_or_agent", "npc_samira_patel", 25, {"knowledge_gained": "traced_icpa_pac_checks_and_gallagher_coalition_fees_to_section_614_appropriations_sponsors"}, "Samira independently uncovers FEC and LDA money links behind Section 614's sponsors"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Now hear the thorn sitting on my legal desk, Mr. Halek. Glass House Pictures emailed West Twenty-Third a formal press screener invite for May twelfth's global premiere of 'The Velvet Trap,' noting that Episode Three includes a crisp public-sidewalk clip of Hannah exiting Constitution Avenue directly behind you right after Friday's gavel! Public street footage is legally protected under the First Amendment, so I cannot enjoin it, which means our transparency note faces ten million streaming viewers forty-eight hours before May fourteenth.",
        "",
        "HANNAH (V.O.)",
        "Let Becker show me walking down a public sidewalk with a notebook in my hand, Arthur; every single date on my disclosure sheet is bulletproof! Recorded bridge concluded cleanly, Mr. Halek; personal line stays strictly off-docket Monday afternoon.",
    ])
    b237 = {
        "turn_metadata": {
            "beat_id": 237,
            "scene_title": "Thirty Percent Less Budget, One Hundred Percent Ink",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-04-24T17:15:00Z",
            "in_world_day_label": "Saturday, Apr 24, 2027 - 10:15 AM MST / 1:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 15 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d15h30m from Beat 236 (2027-04-23T01:45Z -> 2027-04-24T17:15Z = Sat Apr 24, 10:15 AM MST).",
            "why_cut_here": "Cuts right after West 23rd reveals three concrete May vectors: the 30% Q2 budget cut remains permanent, Samira traced ICPA PAC and Gallagher coalition fees straight to Section 614's Appropriations sponsors, and Becker's May 12 Episode Three includes an unblurred street shot of Hannah exiting behind Roman.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants West 23rd's institutional status on the recorded bridge without leaking Tempe; Claire, Samira, Arthur, and Hannah lock in their independent coverage while facing Becker's May 12 screener.",
                    "what_if_they_fail": "Becker's street clip of Hannah behind Roman reignites right-wing/K Street collusion chatter 48 hours before May 14 unless their transparency record holds cold.",
                    "why_now": "Glass House Pictures' May 12 press screener invite just hit Arthur Glick's desk.",
                },
                "value_charge_flip": "press_shield: cleared_by_novak -> retested_before_ten_million_streaming_viewers",
                "active_opposition_and_clock": "Permanent 30% Q2 travel cut + May 12 global streaming screener featuring Hannah on public sidewalk + May 13 Section 614 Appropriations markup.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even legally spotless public journalism gets dragged into streaming drama when Becker cuts Hannah's face into Episode Three 48 hours before May 14. SHOULD: Airtight transparency logs and independent reporting on Section 614's money trail must outlast streaming optics.",
            "pressure_and_dilemma": "Arthur Glick cannot legally enjoin public Constitution Avenue sidewalk footage; Hannah has to carry May's DC-Brussels sprint solo on 30% less budget while millions watch her face on streaming TV.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman keeps Tempe completely off Arthur's tape; Becker's Episode Three public street clip puts their transparency note before ten million streaming viewers."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Samira independently links Section 614 Appropriations sponsors to ICPA PAC money and Gallagher's coalition."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's May 12 press screener confirms unblurred public street footage of Hannah exiting behind Roman."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Samira's FEC/LDA trail directly threatens the congressional backing behind Section 614."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "May 12 screener adds direct personal spotlight onto Hannah right ahead of the May 14 vote."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Claire's 30% Q2 travel cut stays locked permanently through June 30", "Samira independently traced Section 614 sponsors to ICPA PAC checks and Gallagher coalition event fees", "Becker's May 12 Episode Three includes an unblurred sidewalk clip of Hannah walking out behind Roman", "Checking sits at $4,095"],
                    "falsely_believes": ["None"],
                    "hides": ["Carl's Tempe dinner and open-source syllabus strictly to keep West 23rd's wall clean"],
                    "must_not_know": ["What Valeria found on Gallagher's Arizona statutory publication and LDA failure until Sunday"],
                    "nested_tom": ["Roman hears Hannah sounding iron-clad on Arthur's tape yet knows seeing her face in a streaming trailer will still sting privately Monday."],
                },
                "npc_hannah": {
                    "knows": ["She covers May 11 DC and May 14 Brussels solo under the 30% cut", "Becker's Episode Three includes public Constitution Avenue street footage of her behind Roman", "Samira's Section 614 money trail runs next week"],
                    "falsely_believes": ["None about West 23rd; still waiting to talk honestly with Roman Monday afternoon"],
                    "hides": ["Genuine unease about millions of viewers turning her personal relationship into streaming fodder"],
                    "must_not_know": ["Anything about Roman's Thursday Tempe dinner with Carl Hendricks"],
                    "nested_tom": ["Hannah knows Roman heard the slight edge under her bravado on Arthur's tape."],
                },
            },
            "cause_and_effect": "Novak closed Rayburn while Becker locked his May 12 press screener -> Because West 23rd convenes its Saturday ethics bridge -> Roman learns the 30% budget cut remains permanent, Samira independently exposed Section 614's ICPA/Gallagher money trail, and Becker put public street footage of Hannah into Episode Three.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Announces the corporate parent was so thrilled by Novak's closure that they doubled her travel budget.",
                    "original_chosen_reaction": "Reports flatly that zero miracles happen in New York media and the 30% Q2 travel cut stays locked straight through June 30.",
                    "new_light_reframe": "Honors the permanent institutional scars established in Season 4 Act I.",
                    "voice_fingerprint_check": "Pure Claire Bennett ('Zero corporate miracles in New York, Mr. Halek', 'stays locked straight through June thirtieth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective ache hearing Becker put Hannah's face into Episode Three, tempered by disciplined respect for her own agency.",
                    "whole_life_pressure": "Checking $4,095; Sunday morning open-source handoff with Ray, Marcus, Kyle, Evan, and Walter.",
                    "sensory_perceptions": {"sight": "Morning sun across plain oak beside his quiet notebook.", "hearing": "Four sharp New York voices over speakerphone.", "touch_and_kinesthetics": "Ringless left hand resting steady beside his coffee mug.", "smell": "Fresh dark roast.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 209 freezing Becker's trailer at Sky Harbor Terminal 4."],
                    "emotions": {"surface_emotion": "composed_firewall_discipline", "hidden_underlying_emotion": "quiet_worry_for_hannah_under_streaming_spotlight"},
                    "needs": ["Honor the wall cleanly today and meet Hannah's raw honesty Monday afternoon"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Newsroom poise masking deep exhaustion with being framed on someone else's camera.",
                    "whole_life_pressure": "30% Q2 budget cut; May 11 DC and May 14 Brussels solo sprint.",
                    "sensory_perceptions": {"sight": "Arthur Glick's printed Glass House screener email on Conference Room B mahogany.", "hearing": "Claire locking May travel on economy lines.", "touch_and_kinesthetics": "Capped felt-tip pen held steady.", "smell": "Manhattan newsroom coffee.", "taste": "Plain seltzer."},
                    "triggered_memories": ["Beat 96 Rafael Solis leaking the 7:20 AM Chambers Street hotel lobby still."],
                    "emotions": {"surface_emotion": "defiant_professional_poise", "hidden_underlying_emotion": "private_exhaustion_with_cameras_and_two_coasts"},
                    "needs": ["Speak completely honestly with Roman on Monday afternoon about what life looks like after May 14"],
                    "intentions": "Prep her May DC-Brussels filing outline and call Roman off-docket Monday.",
                    "internal_monologue": "Public sidewalk footage is legal, fine. Still makes my skin itch knowing ten million viewers are about to pause my face behind his shoulder.",
                    "offscreen_activity": "Logs off the recorded bridge cleanly and returns to her West 23rd desk beside Samira Patel.",
                },
            ],
        },
        "screenplay_beat": {"script": s237},
        "player_handoff": {
            "active_dilemma": "Samira uncovered the public PAC and coalition money behind Section 614, Claire's 30% travel cut remains locked through June, and Becker's May 12 Episode Three includes unblurred street footage of Hannah exiting Constitution Avenue behind you.",
            "prompt": "Meet Ray Mendoza, Marcus, Kyle, Evan Prieto, and Walter inside the Scottsdale roastery Sunday morning to lay down your free unbranded syllabus and take Valeria's off-shift public-record call.",
        },
    }
    beats.append((p237, b237))

    # =========================================================================
    # BEAT 238: The Open-Source Syllabus & The Public Ledger
    # (Sun Apr 25, 2027, 9:40 AM MST / 12:40 PM EDT / 16:40 UTC - Scottsdale Roastery Studio, AZ)
    # =========================================================================
    p238 = (
        "Twenty-three hours and twenty-five minutes later at Sunday, April 25, 2027 at 9:40 AM MST (16:40 UTC), warm desert sun pours across twelve folding chairs inside Ray Mendoza's unlocked Scottsdale roastery with Ray, Marcus, Kyle, Evan Prieto, and civil engineer Walter gathered around plain mugs of dark roast. "
        "Earlier this morning I paid one hundred forty-five dollars for certified Federal Trade Commission hearing transcripts and certified public-record postage, bringing my honest solvent checking ledger from four thousand ninety-five down to three thousand nine hundred fifty dollars right ahead of Ray's May first rent check. "
        "Setting a neat stack of plain unbranded Creative Commons workshop facilitation guides squarely onto Ray's cedar counter beside my phone ringing with Valeria calling strictly off-shift from Las Vegas, I address our Scottsdale circle first before tapping Valeria onto speaker: "
        "\"One hundred forty-five bucks spent on certified FTC transcript copies drops my checking cleanly to three thousand nine hundred fifty ahead of May first rent, Ray, and right beside my ledger sits our real answer to viral tourists and forty-seven VIP emails. "
        "Those plain twelve-page guides carry zero trademark, zero monthly fee, and zero Roman Halek branding, free for anyone in Tempe, Mesa, or Chicago to print and run an honest room in a public library without touching Ray's alley or paying a franchise broker. "
        "Kyle, give us the honest word on your Arizona restitution portal before I put Valeria on speaker; Valeria, keep your Nevada badge clean and read us what public filing Brent Gallagher just botched.\""
    )
    s238 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Sun warms twelve steel chairs and stacked plain Creative Commons guides on cedar. RAY MENDOZA, MARCUS, KYLE, EVAN PRIETO, and WALTER gather as VALERIA (V.O.) connects on speaker.",
        "",
        "ROMAN",
        "One hundred forty-five bucks spent on certified FTC transcript copies drops my checking cleanly to three thousand nine hundred fifty ahead of May first rent, Ray, and right beside my ledger sits our real answer to viral tourists and forty-seven VIP emails. Those plain twelve-page guides carry zero trademark, zero monthly fee, and zero Roman Halek branding, free for anyone in Tempe, Mesa, or Chicago to print and run an honest room in a public library without touching Ray's alley or paying a franchise broker. Kyle, give us the honest word on your Arizona restitution portal before I put Valeria on speaker; Valeria, keep your Nevada badge clean and read us what public filing Brent Gallagher just botched. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "knowledge_gained": "paid_145_certified_ftc_transcripts_checking_now_3950_released_free_open_source_syllabus", "emotional": "composed_firewall_discipline -> grounded_peer_generosity"}, "Roman logs $145 certified transcript/postage costs ($3,950 checking) and releases the free unbranded syllabus to Scottsdale"),
        "",
        "Marcus picks up the top unbranded stapled sheet, tension draining cleanly from his posture into a real grin.",
        "",
        "MARCUS",
        "Zero branding, zero royalties, and we post the plain PDF link right on our email auto-reply so every VIP broker and every honest guy on the waitlist sees there is nothing exclusive to buy here! Damn it, Roman, that kills the franchise vultures AND answers Carl Hendricks in one stroke. "
        + sc("M", "person_or_agent", "npc_marcus", 50, {"emotional": "frayed_protective_anger -> relieved_partner_conviction"}, "Marcus embraces the unbranded Creative Commons release eliminating VIP exclusivity pressure"),
        "",
        "KYLE",
        "Quick state update first: Arizona AG restitution portal finally flipped my file to 'verified batch, thirty to forty-five days remaining,' so still no magic check yet, and my Mesa truck route stays steady. Funny part is seeing Walter and Evan actually smiling at a free library syllabus instead of a glossy brochure.",
        "",
        "RAY MENDOZA",
        "No logo on my brick, no tourists camping outside my roaster, and twelve honest chairs stay quiet inside. Good move, kid. Now let Las Vegas talk.",
        "",
        "VALERIA (V.O.)",
        "Strictly off-shift public registries, Roman, zero Strip crossover. Remember Brent Gallagher registering American Men's Wellness Coalition LLC in Arizona on March twenty-seventh listing Grant Halstead's Suite eight-twenty K Street address? Under Arizona law, a new LLC must publish statutory notice within thirty days; Gallagher missed his statutory publication window cleanly AND never filed a single federal Lobbying Disclosure Act registration despite soliciting House Appropriations staff on Section Six-Fourteen! "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"knowledge_gained": "gallagher_missed_arizona_30day_llc_publication_and_failed_federal_lda_registration_while_lobbying_section_614"}, "Valeria uncovers public Arizona LLC publication default and unregistered federal lobbying by Gallagher's coalition"),
        "",
        "VALERIA (V.O.)",
        "Forwarding the public Arizona delinquency certificate and blank Senate LDA search straight to Miriam Cho right now. If Sharon Novak's Row One clerk is auditing Suite eight-twenty Monday morning, Brent Gallagher just handed Congress an unregistered-lobbying violation on silver paper. Buy your own coffee, Halek.",
    ])
    b238 = {
        "turn_metadata": {
            "beat_id": 238,
            "scene_title": "The Open-Source Syllabus & The Public Ledger",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-04-25T16:40:00Z",
            "in_world_day_label": "Sunday, Apr 25, 2027 - 9:40 AM MST / 12:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 25 minutes",
            "calendar_check": "Advances monotonically +23h25m from Beat 237 (2027-04-24T17:15Z -> 2027-04-25T16:40Z = Sun Apr 25, 9:40 AM MST).",
            "why_cut_here": "Cuts cleanly after Roman logs $145 in transcript costs ($3,950 checking), releases the unbranded Creative Commons syllabus to protect Ray's roastery and reconcile Marcus, honors Kyle's realistic 30-45 day restitution queue, and receives Valeria's lethal public-record catch on Gallagher's unregistered Section 614 lobbying.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to protect Ray's roastery and Marcus from viral spotlight while stripping K Street's unregistered Appropriations lobbying into broad daylight.",
                    "what_if_they_fail": "Section 614 clears House Appropriations May 13 unchallenged and viral tourists ruin Scottsdale.",
                    "why_now": "Sharon Novak's Suite 820 review opens Monday morning and May 11-14 sits two weeks away.",
                },
                "value_charge_flip": "local_cohesion: strained -> anchored_in_unbranded_craft",
                "active_opposition_and_clock": "May 11 D.C. Circuit + May 12 Becker premiere + May 13 Section 614 markup + May 14 joint FTC-EU vote + May 1 Ray rent.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Viral celebrity threatened to turn Scottsdale into an exclusive brand while Brent Gallagher quietly lobbied Congress on Section 614 without federal LDA registration. SHOULD: Giving the method away for free destroys exclusivity while public statutory registries expose unregistered K Street front groups.",
            "pressure_and_dilemma": "Roman gives up all commercial licensing upside forever (holding $3,950 in checking ahead of May 1 rent) to keep twelve chairs honest and hand Miriam clean paper for Sharon Novak.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Valeria routes her public filings strictly to Miriam Cho, never across West 23rd's wall."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Valeria's public LDA search arms Sharon Novak's Suite 820 review ahead of May 13 markup."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Ray's brick stays permanently off-camera as the auto-reply directs curious traffic to the free PDF."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Gallagher's unregistered Section 614 lobbying hands Sharon Novak statutory teeth on Suite 820."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Open-sourcing the unbranded syllabus neutralizes VIP brokers and reconciles Marcus and Ray."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Checking sits honestly at $3,950 after $145 certified FTC transcripts & postage", "Marcus and Ray back the free Creative Commons syllabus completely", "Kyle's Arizona restitution queue moved realistically to 30-45 days remaining", "Gallagher missed Arizona's 30-day LLC statutory publication and never registered under federal LDA while soliciting House Appropriations on Section 614"],
                    "falsely_believes": ["None"],
                    "hides": ["Nothing from Scottsdale; keeps Valeria's filings strictly inside Miriam's legal lane"],
                    "must_not_know": ["That Grant Halstead is about to offer a late-night 'safe harbor' back-channel deal tomorrow"],
                    "nested_tom": ["Roman knows Valeria still delights in catching sloppy Strip operators on dull administrative paperwork."],
                },
                "npc_valeria": {
                    "knows": ["Gallagher missed his 30-day Arizona statutory LLC publication and holds zero federal LDA registration"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet amusement that Brent Gallagher forgot basic corporate registration twice in sixty days"],
                    "must_not_know": ["About Hannah's private conversation with Roman tomorrow"],
                    "nested_tom": ["Valeria knows Miriam Cho will hand that blank LDA search straight into Sharon Novak's public tip inbox Monday morning."],
                },
            },
            "cause_and_effect": "Carl's critique and Marcus's burnout demanded an answer beyond exclusive waitlists -> Because Roman releases the entire unbranded syllabus under Creative Commons ($3,950 checking) while Valeria checks Gallagher's public Arizona/LDA filings -> Scottsdale's twelve chairs stabilize cleanly AND Miriam gains statutory ammunition for Sharon Novak's Suite 820 review.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Hacks Gallagher's private emails or pulls secret casino files.",
                    "original_chosen_reaction": "Catches Gallagher strictly through boring, lethal public registries: missed 30-day Arizona LLC publication and a blank Senate Lobbying Disclosure Act search.",
                    "new_light_reframe": "Maintains Valeria's immaculate Seasons 2-4 daylight compliance discipline.",
                    "voice_fingerprint_check": "Pure Valeria Cruz ('Strictly off-shift public registries', 'Buy your own coffee, Halek').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep ease seeing Marcus's anger dissolve into real partnership around plain paper.",
                    "whole_life_pressure": "Exact checking $3,950 ahead of May 1 $1,100 Ray rent; Monday personal call with Hannah.",
                    "sensory_perceptions": {"sight": "Plain white stapled sheets stacked on Ray's cedar bar beside five ceramic coffee mugs.", "hearing": "Valeria's crisp dry chuckle over speakerphone.", "touch_and_kinesthetics": "Warm porcelain mug in his palms.", "smell": "Guatemalan dark roast.", "taste": "Clean bitter coffee."},
                    "triggered_memories": ["Beat 173 sitting with Valeria on a Scottsdale patio spotting Arizona's $100k surety bond statute."],
                    "emotions": {"surface_emotion": "grounded_peer_generosity", "hidden_underlying_emotion": "quiet_anticipation_of_hannahs_monday_call"},
                    "needs": ["Keep May 1 rent ready, let Miriam deliver Valeria's public LDA search Monday, and meet Hannah honestly tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Relief replacing burnout as the VIP pressure valve opens cleanly.",
                    "whole_life_pressure": "Running Tuesday and Saturday Scottsdale circles while keeping CPA books straight.",
                    "sensory_perceptions": {"sight": "Unbranded Creative Commons footer printed at the bottom of page twelve.", "hearing": "Kyle joking lightly with Walter.", "touch_and_kinesthetics": "Crisp paper pages under his thumb.", "smell": "Fresh espresso.", "taste": "Warm coffee."},
                    "triggered_memories": ["Beat 234 snapping at Roman over the 30-city franchise deck."],
                    "emotions": {"surface_emotion": "relieved_partner_conviction", "hidden_underlying_emotion": "renewed_pride_in_their_small_room"},
                    "needs": ["Post the free PDF link on the studio auto-reply tonight"],
                    "intentions": "Update the studio auto-reply and keep twelve chairs running steady.",
                    "internal_monologue": "Give the recipe away for free and suddenly the franchise sharks have nothing left to sell. Smartest play he has made all year.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Weathered satisfaction that his shop stays a neighborhood roastery rather than a tourist stop.",
                    "whole_life_pressure": "May 1 commercial rent cycle; wholesale Tempe bakery orders.",
                    "sensory_perceptions": {"sight": "Alley sidewalk completely empty of camera vans or phone gimbals.", "hearing": "Easy laughter from Kyle, Evan, and Walter.", "touch_and_kinesthetics": "Clean dish towel across his shoulder.", "smell": "Freshly ground coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 122 cutting the Sonoran Palm padlock off his back steel door."],
                    "emotions": {"surface_emotion": "weathered_approval", "hidden_underlying_emotion": "quiet_pride_in_roman"},
                    "needs": ["Keep his roastery calm and paid on the first of the month"],
                    "intentions": "Roast Monday's wholesale batch in peace.",
                    "internal_monologue": "No logos, no cameras, rent paid on the first. That's how real neighborhood businesses last.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s238},
        "player_handoff": {
            "active_dilemma": "Scottsdale is anchored cleanly behind your free unbranded syllabus ($3,950 checking) and Valeria just handed Miriam proof of Gallagher's unregistered Section 614 lobbying, while Hannah's off-docket Monday afternoon call waits.",
            "prompt": "Pick up Hannah's personal off-docket call Monday afternoon, April 26, and face the hardest unasked question between two coasts once May 14 ends.",
        },
    }
    beats.append((p238, b238))

    # =========================================================================
    # BEAT 239: Two Coasts Before May
    # (Mon Apr 26, 2027, 3:15 PM MST / 6:15 PM EDT / 22:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p239 = (
        "Twenty-nine hours and thirty-five minutes later at Monday, April 26, 2027 at 3:15 PM MST (6:15 PM EDT, 22:15 UTC), low late-afternoon desert sun slants across my plain Phoenix kitchen oak as Hannah dials my personal line strictly off-docket from her Crown Heights apartment, zero case files, zero Washington sources, and zero notebooks crossing the wire under our standing Daylight Pact. "
        "The instant she answers over the familiar distant hiss of Brooklyn street traffic, I hear that taut, unsentimental edge she carries whenever she is done being brave for Arthur Glick's tape and ready to put an uncomfortable truth straight on the table. "
        "Instead of offering smooth calm reassurance or hiding behind Zen poise, I set my pen flat on the wood and invite the exact question we have circled since November's Old Town courtyard bench: "
        "\"Zero work talk on this call, Hannah, zero filings from Arizona, and zero questions about your desk. "
        "Saturday on Arthur's tape you sounded bulletproof about Nolan Becker putting your face on a public Constitution Avenue sidewalk forty-eight hours before May fourteenth, and I know you well enough to hear how much that actually pissed you off once the recorder clicked off. "
        "So stop protecting my feelings across two thousand four hundred miles and hit me with the real question sitting in your kitchen right now: once May fourteenth finally closes every federal docket, what happens to two stubborn adults who still refuse to ask the other one to shrink?\""
    )
    s239 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE AFTERNOON",
        "",
        "Amber sun stripes plain oak beside Roman's phone on speaker. Faint Brooklyn evening sirens drift behind HANNAH (V.O.).",
        "",
        "ROMAN",
        "Zero work talk on this call, Hannah, zero filings from Arizona, and zero questions about your desk. Saturday on Arthur's tape you sounded bulletproof about Nolan Becker putting your face on a public Constitution Avenue sidewalk forty-eight hours before May fourteenth, and I know you well enough to hear how much that actually pissed you off once the recorder clicked off. So stop protecting my feelings across two thousand four hundred miles and hit me with the real question sitting in your kitchen right now: once May fourteenth finally closes every federal docket, what happens to two stubborn adults who still refuse to ask the other one to shrink? "
        + sc("M", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "grounded_peer_generosity -> stripped_vulnerable_candor"}, "Roman drops stoic armor and invites Hannah's unvarnished bicoastal truth ahead of May"),
        "",
        "Three sharp seconds hang across three time zones before Hannah answers without softening a single syllable.",
        "",
        "HANNAH (V.O.)",
        "Yes, it makes my stomach knot knowing ten million streaming viewers are about to pause a sidewalk clip of me walking behind your shoulder right before I board an economy flight to Brussels! And yes, I am tired of sounding noble on Arthur Glick's tape while pretending a thirty-percent budget cut and six months of living out of a canvas duffel feels effortless! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "defiant_professional_poise -> raw_unsentimental_vulnerability"}, "Hannah voices raw exhaustion over Becker's streaming frame and six months of bicoastal strain"),
        "",
        "A wooden chair scrapes in Crown Heights as Hannah drops her voice lower and steadier.",
        "",
        "HANNAH (V.O.)",
        "Now here is the real question keeping me awake at two in the morning, Halek, so don't give me a calm Zen smile over the speakerphone. Since October we have survived Las Vegas courtrooms, Miami voice clones, Brooklyn hearings, and House Commerce subpoenas, and we always had an emergency calendar forcing us into the same hotel room every three weeks. What happens on Tuesday, May nineteenth, when every federal docket is closed, there is no crisis left to fight, and I am still sitting in Brooklyn while your twelve folding chairs sit in Arizona? "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "hannah_confronts_the_post_may_14_ordinary_tuesday_bicoastal_reckoning_head_on"}, "The Bi-Coastal Daylight Pact reaches its deepest honest reckoning ahead of May 14", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "HANNAH (V.O.)",
        "I am not asking you to abandon Ray's roastery, Roman, and I am not walking off West Twenty-Third Street. That doesn't mean I can live on ten-hour pre-logged hotel visits forever either. So lock May twelfth through sixteenth in black ink right now: survive May fourteenth cleanly, and on Saturday night May fifteenth in New York or Washington we sit at a plain wooden table with zero dockets left and actually build a real ordinary-Tuesday answer together instead of running on adrenaline. Promise me you aren't dodging that table, Halek.",
    ])
    b239 = {
        "turn_metadata": {
            "beat_id": 239,
            "scene_title": "Two Coasts Before May",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-04-26T22:15:00Z",
            "in_world_day_label": "Monday, Apr 26, 2027 - 3:15 PM MST / 6:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 35 minutes",
            "calendar_check": "Advances monotonically +1d5h35m from Beat 238 (2027-04-25T16:40Z -> 2027-04-26T22:15Z = Mon Apr 26, 3:15 PM MST).",
            "why_cut_here": "Cuts squarely on Hannah putting the defining personal Season 4 Finale reckoning on the table: once May 14 ends every crisis, can two adults who refuse to shrink each other build an ordinary Tuesday together?",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah demands an honest post-May-14 commitment to face their real geography without crisis adrenaline; Roman refuses to dodge behind smooth reassurance.",
                    "what_if_they_fail": "They win every institutional fight across four seasons and quietly lose each other to polite bi-monthly exhaustion.",
                    "why_now": "Eighteen days before May 14 closes the federal rulemaking arc and 16 days before Becker's streaming premiere puts Hannah's face before ten million viewers.",
                },
                "value_charge_flip": "bicoastal_pact: crisis_tested -> facing_ordinary_peacetime_reckoning",
                "active_opposition_and_clock": "2,400 miles + 30% Q2 budget cut + Becker's May 12 street clip + May 15 ordinary-Tuesday table.",
                "someone_behaves_badly": "Hannah refuses to cushion her exhaustion or let Roman hide behind calm poise, calling out the real danger of living on crisis-driven ten-hour pre-logged hotel rooms.",
            },
            "core_problem": "IS: For six months crises kept bringing them into the same city while firewalls kept forcing them apart. SHOULD: Real adult partnership has to survive ordinary peacetime Tuesdays without either person shrinking their craft.",
            "pressure_and_dilemma": "Neither can pretend distance is painless anymore, nor can either ask the other to quit their hard-earned vocation; they must commit to building a real peacetime design after May 14.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Brutal-honesty clause fires at full emotional weight as Hannah sets Saturday May 15 as their real peacetime reckoning."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Zero case details discussed; May 14 marks the closing bell before peacetime."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's May 12 public sidewalk clip directly sharpens Hannah's exhaustion with public scrutiny."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Off-screen, Sharon Novak's staff and Grant Halstead are preparing Monday evening moves."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "May 12 premiere now carries personal weight for Hannah alongside Scottsdale."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Hannah is genuinely worn down by Becker's sidewalk clip and six months of crisis-driven hotel visits", "They locked Saturday May 15 after May 14 closes to build a real ordinary-Tuesday future without either shrinking"],
                    "falsely_believes": ["Tonight stays quiet at his neighborhood walnut bar"],
                    "hides": ["Nothing from Hannah personally; keeps legal work strictly off-docket"],
                    "must_not_know": ["That Halstead is sending Miriam a late-night safe-harbor compromise offer and Becker is offering a final 10-minute screening check tonight"],
                    "nested_tom": ["Roman realizes Hannah asking for May 15 in daylight is the exact opposite of a polite slow fade: she is fighting for them."],
                },
                "npc_hannah": {
                    "knows": ["Roman didn't deflect or offer smooth movie promises when she pushed hard on peacetime", "May 11-14 wraps the federal sprint before May 15"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet tenderness beneath her fierce candor"],
                    "must_not_know": ["About Carl's Tempe notarized filing or Valeria's LDA catch"],
                    "nested_tom": ["Hannah knows Roman's silence means he is actually reckoning with the real geography instead of feeding her a line."],
                },
            },
            "cause_and_effect": "Becker's May 12 sidewalk clip and Claire's locked 30% Q2 budget cut pushed bicoastal fatigue past polite tolerance -> Because Roman invites Hannah's unvarnished truth off-docket -> Hannah confronts the post-May-14 ordinary-Tuesday question head-on and locks Saturday May 15 as their real peacetime reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Offers a tearful ultimatum demanding Roman move to Brooklyn immediately.",
                    "original_chosen_reaction": "Refuses to ask him to abandon Ray's roastery OR pretend ten-hour hotel rooms work forever, locking Saturday May 15 for two stubborn adults to build a real peacetime design together.",
                    "new_light_reframe": "Gives the Season 4 Finale an earned, deeply adult emotional climax alongside the federal vote.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('What happens on Tuesday, May nineteenth', 'Promise me you aren't dodging that table, Halek').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, sobering clarity realizing that open-sourcing Scottsdale might also free how he lives without abandoning twelve chairs.",
                    "whole_life_pressure": "Checking $3,950; meeting Carl Hendricks briefly at the neighborhood walnut bar at 7:30 PM.",
                    "sensory_perceptions": {"sight": "Late Arizona gold slanting across his circled May wall calendar.", "hearing": "Hannah's fierce, steady voice over distant Brooklyn traffic.", "touch_and_kinesthetics": "Plain oak cool beneath his ringless left hand.", "smell": "Warm kitchen dust.", "taste": "Plain water."},
                    "triggered_memories": ["Beat 53 Old Town courtyard bench asking if they only work when somebody is shooting at them."],
                    "emotions": {"surface_emotion": "stripped_vulnerable_candor", "hidden_underlying_emotion": "fierce_resolve_to_meet_hannah_honestly_on_may_fifteenth"},
                    "needs": ["Survive the May 11-14 gauntlet unbought and arrive at May 15 with a real answer for peacetime"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Relief after finally speaking the hardest fear aloud without blinking.",
                    "whole_life_pressure": "Packing economy bags ahead of May 11-14 DC-Brussels sprint.",
                    "sensory_perceptions": {"sight": "Evening dusk settling over Crown Heights brick outside her window.", "hearing": "Roman's quiet, unperformed stillness on the Phoenix line.", "touch_and_kinesthetics": "Warm ceramic mug in her left palm.", "smell": "Brooklyn spring rain.", "taste": "Mint tea."},
                    "triggered_memories": ["Beat 62 sitting atop moving boxes in Noe Valley swearing never to hide doubt behind polite distance."],
                    "emotions": {"surface_emotion": "raw_unsentimental_vulnerability", "hidden_underlying_emotion": "steady_love_and_hope_for_may_fifteenth"},
                    "needs": ["Finish May's solo DC-Brussels coverage clean and meet Roman wide awake on May 15"],
                    "intentions": "Send her logged May 11-14 public schedule note tonight once Claire signs off.",
                    "internal_monologue": "Said it out loud. No crises left after May fourteenth. Time to see what real life looks like in daylight.",
                    "offscreen_activity": "Finishes her May 11-14 travel log for Claire Bennett and sends Roman a strictly public-schedule confirmation later tonight.",
                },
            ],
        },
        "screenplay_beat": {"script": s239},
        "player_handoff": {
            "active_dilemma": "Hannah just locked Saturday, May 15 as your real peacetime reckoning after May 14 closes every federal docket, refusing both polite distance and crisis-driven hotel rooms.",
            "prompt": "Step into the quiet Phoenix neighborhood walnut bar Monday evening, April 26 at 7:30 PM to receive Carl Hendricks's stamped FTC filing as Season 4 Act III closes on your Finale launchpad.",
        },
    }
    beats.append((p239, b239))

    # =========================================================================
    # BEAT 240: Season 4 Act III Cliffhanger: Eighteen Days to May Fourteenth
    # (Mon Apr 26, 2027, 7:30 PM MST / 10:30 PM EDT / Tue 02:30 UTC - Phoenix Neighborhood Walnut Bar)
    # =========================================================================
    p240 = (
        "Four hours and fifteen minutes later at Monday, April 26, 2027 at 7:30 PM MST (10:30 PM EDT, Tuesday 02:30 UTC), warm brass lamps pool amber light across the exact quiet Phoenix neighborhood walnut bar where Seasons One, Two, and Three closed, with zero blackjack pit, zero velvet rope, zero hammered silver ring, and zero watch-glances. "
        "My untouched neat rye sits beside my honest three-thousand-nine-hundred-fifty-dollar checking balance ahead of May first rent as Carl Hendricks slides cleanly onto the neighboring leather stool wearing his plain Tempe work jacket, sets a stamped public Federal Trade Commission supplemental docket receipt flat on dark wood, and buys his own glass of ginger ale from the bartender. "
        "Looking calmly at Carl's stamped federal filing without touching my phone as four rapid notifications begin vibrating softly against the walnut, I nod once to him in plain peer respect: "
        "\"Paid for your own ginger ale, stamped your own name onto a federal supplemental docket without a K Street handler anywhere in sight, and booked Tempe Public Library Room B for tomorrow night at seven using twelve pages of free paper. "
        "Tell me straight how your two winter buddies reacted when you showed them zero monthly fee and zero wristbands, Carl, before I turn my phone over and see what Washington, Burbank, and New York just dropped onto the final eighteen days of May.\""
    )
    s240 = "\n".join([
        "INT. PHOENIX NEIGHBORHOOD WALNUT BAR - NIGHT",
        "",
        "Brass lamps warm dark walnut beside Roman's ringless left hand, untouched rye, and CARL HENDRICKS's stamped FTC docket receipt. Four alerts chime quietly on Roman's phone.",
        "",
        "ROMAN",
        "Paid for your own ginger ale, stamped your own name onto a federal supplemental docket without a K Street handler anywhere in sight, and booked Tempe Public Library Room B for tomorrow night at seven using twelve pages of free paper. Tell me straight how your two winter buddies reacted when you showed them zero monthly fee and zero wristbands, Carl, before I turn my phone over and see what Washington, Burbank, and New York just dropped onto the final eighteen days of May. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "stripped_vulnerable_candor -> lucid_finale_readiness"}, "Roman receives Carl's stamped supplemental FTC filing at the walnut bar 18 days before May 14"),
        "",
        "Carl taps his stamped FTC receipt cleanly onto the walnut, grinning dryly.",
        "",
        "CARL HENDRICKS",
        "Both of them laughed out loud when they read line four about graduating free, Roman, and one brought a guy from his night shift so we already got four chairs in Room B tomorrow at seven. As for Halstead's D.C. Circuit brief? My notarized two-page clarification hit the public FTC record at three p.m. Eastern stating plain that K Street twisted my divorce testimony to protect algorithmic churn traps. Still waiting on my Arizona restitution check like everybody else, and still glad I didn't let Brent Gallagher keep my name. Good luck in May. "
        + sc("M", "person_or_agent", "npc_carl_hendricks", 50, {"emotional": "startled_respectful_appraisal -> grounded_autonomous_dignity", "social_relational": "launches_free_tempe_library_circle_and_files_sworn_ftc_clarification"}, "Carl files his public FTC clarification repudiating Halstead and launches his independent free Tempe library circle"),
        "",
        "Carl finishes his ginger ale and heads cleanly out into cool desert night. Roman turns his phone face-up onto dark walnut as four glowing alerts stack cleanly on screen.",
        "",
        "DIANE OKAFOR (TEXT)",
        "PUBLIC DOCKET ALERT: Carl Hendricks's notarized supplemental clarification just entered our May 11 D.C. Circuit opposition brief! Timeline locked: May 11 oral argument, May 13 House Appropriations Section 614 markup, May 14 joint FTC-EU DSA final rule vote. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "may_11_to_14_season_4_finale_gauntlet_locked_with_carls_supplemental_filing"}, "Carl's supplemental filing arms Diane Okafor's May 11-14 Season 4 Finale gauntlet", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "MIRIAM CHO (TEXT)",
        "DOUBLE SHIFT: Sharon Novak formally opened a bipartisan House Oversight LDA inquiry into Suite 820 & Brent Gallagher's unregistered Section 614 lobbying using Valeria's registries! AND Grant Halstead just emailed me a stunned late-night back-channel offer: ICPA offers a voluntary 'industry behavioral safe harbor' if you and Priya endorse softening Section 18's binding enforcement teeth before May 11! "
        + sc("N", "rule_or_effect", "trg_s4_may_nprm_injunction_and_hill_rider", 50, {"activation_status": "firing", "intensity_level": "novak_opens_suite_820_lda_probe_while_halstead_offers_safe_harbor_compromise_ahead_of_may_11"}, "Novak opens bipartisan Suite 820 LDA probe while Halstead dangles a late-night safe-harbor compromise", trigger_id="trg_s4_may_nprm_injunction_and_hill_rider", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "NOLAN BECKER (TEXT)",
        "May 12 global streaming premiere of 'The Velvet Trap' hits 48 hours before May 14's vote. Offering you one unedited 10-minute final-word screening check in Burbank or New York before picture lock Friday, zero fee, zero students, just your honest answer to Carl's question on camera. "
        + sc("N", "rule_or_effect", "trg_s4_premiere_cut_and_scottsdale_reckoning", 50, {"activation_status": "firing", "intensity_level": "becker_offers_final_10min_unedited_screening_check_ahead_of_may_12_premiere"}, "Becker offers Roman a final 10-minute unedited screening check before Friday picture lock for May 12 premiere", trigger_id="trg_s4_premiere_cut_and_scottsdale_reckoning", targets=["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"]),
        "",
        "HANNAH (TEXT)",
        "Logged public-schedule notice only: Claire cleared my solo May 11-14 economy DC-Brussels wire under our 30% cut. Eighteen days until May 14 closes every docket, Halek; Saturday May 15 we put our real ordinary-Tuesday future on plain wood with zero glass between us.",
        "",
        "Roman's ringless left hand rests unmoving beside the glowing glass on dark walnut.",
        "",
        "CUT TO BLACK.",
    ])
    b240 = {
        "turn_metadata": {
            "beat_id": 240,
            "scene_title": "Season 4 Act III Cliffhanger: Eighteen Days to May Fourteenth",
            "location_id": "phoenix_neighborhood_walnut_bar",
            "in_world_timestamp": "2027-04-27T02:30:00Z",
            "in_world_day_label": "Monday, Apr 26, 2027 - 7:30 PM MST / 10:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from Beat 239 (2027-04-26T22:15Z -> 2027-04-27T02:30Z = Mon Apr 26, 7:30 PM MST / 10:30 PM EDT).",
            "why_cut_here": "Cuts cleanly to black on a razor-sharp Season 4 Act III cliffhanger 18 days before May 14, converging all 5 active triggers directly onto Chunk 18 (Season 4 Finale, Beats 241-256): May 11 D.C. Circuit + Halstead's safe-harbor temptation, May 12 Becker premiere + 10-minute screening offer, May 13 Section 614 markup + Novak's Suite 820 LDA probe, May 14 joint FTC-EU vote, and May 15's ordinary-Tuesday reckoning with Hannah.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Every adversary and ally converges on the final 18 days of Season 4: Halstead tests Roman with a 'reasonable' safe-harbor compromise, Becker tests him with a 10-minute final-word camera check, Novak opens Suite 820 LDA oversight, and Hannah holds Saturday May 15 for peacetime.",
                    "what_if_they_fail": "Compromising Section 18 guts four seasons of consumer protection; misplaying Becker or May 15 compromises either Scottsdale's peace or Roman and Hannah's real future.",
                    "why_now": "Eighteen days remain until May 14's joint US-EU vote and four days until Becker's Friday picture lock.",
                },
                "value_charge_flip": "season_4_finale_runway: armed -> five_way_final_convergence",
                "active_opposition_and_clock": "Friday Becker picture lock -> May 1 Ray rent ($1,100 out of $3,950) -> May 11 D.C. Circuit stay + Halstead safe-harbor offer -> May 12 streaming premiere -> May 13 Section 614 markup + Novak Suite 820 probe -> May 14 joint US-EU final vote -> May 15 ordinary-Tuesday reckoning with Hannah.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Carl's independent Tempe circle and sworn filing broke Halstead's cropped-quote attack, forcing Halstead into a tempting 'safe-harbor' compromise and Becker into a final screening offer right ahead of May 11-15. SHOULD: Finishing four seasons unbought requires holding firm on binding statutory exit freedom, refusing vanity camera traps, and facing ordinary peacetime honestly with Hannah.",
            "pressure_and_dilemma": "Halstead's voluntary 'safe harbor' sounds smooth enough to save everyone exhaustion before May 11, and Becker's 10-minute final-word check tempts Roman to shape his own legacy on camera before picture lock.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah sends a strictly logged public-schedule note locking May 11-14 solo coverage and May 15's ordinary-Tuesday table."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Diane Okafor confirms Carl's supplemental filing entered the May 11 D.C. Circuit brief ahead of May 14's joint US-EU vote."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker dangles one final unedited 10-minute camera check before Friday picture lock for May 12."},
                {"trigger_id": "trg_s4_may_nprm_injunction_and_hill_rider", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_sharon_novak", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Sharon Novak opens bipartisan Suite 820 LDA oversight while Halstead dangles a late-night 'safe harbor' compromise."},
                {"trigger_id": "trg_s4_premiere_cut_and_scottsdale_reckoning", "status": "firing", "targets": ["pc_roman", "npc_nolan_becker", "npc_ray_mendoza", "npc_marcus", "npc_hannah", "npc_carl_hendricks"], "interaction_or_collision": "Carl launches Tempe Room B free using Roman's open-source syllabus as May 12's global premiere closes in."},
            ],
            "who_knows_what": {
                "pc_roman": {
                    "knows": ["Carl filed his notarized supplemental FTC clarification and launched a free Tempe library circle with four guys tomorrow at 7 PM", "Diane Okafor locked May 11 / May 13 / May 14 gauntlet", "Sharon Novak opened a bipartisan Suite 820 LDA inquiry into Brent Gallagher", "Grant Halstead dangled a voluntary safe-harbor compromise to Miriam", "Nolan Becker offered a final 10-minute screening check before Friday picture lock for May 12", "Checking sits honestly at $3,950 ahead of May 1 rent"],
                    "falsely_believes": ["None; every card on the Season 4 Finale board is face-up"],
                    "hides": ["Nothing"],
                    "must_not_know": ["How the D.C. Circuit judges, Appropriations committee, Becker's final cut, and May 15 with Hannah resolve in Chunk 18"],
                    "nested_tom": ["Roman recognizes Halstead's 'safe harbor' offer as the final velvet compromise: smooth, painless, and built to leave the old cage standing."],
                },
                "npc_carl_hendricks": {
                    "knows": ["His notarized clarification entered the federal FTC docket", "Tempe Public Library Room B starts tomorrow at 7 PM with four men and zero fees"],
                    "falsely_believes": ["None"],
                    "hides": ["Quiet pride standing on his own feet again"],
                    "must_not_know": ["About Halstead's late-night safe-harbor offer or Becker's screening check"],
                    "nested_tom": ["Carl respects Roman as an equal, not a guru."],
                },
            },
            "cause_and_effect": "Carl's free Tempe library circle and notarized FTC filing paired with Valeria's LDA catch -> Because K Street loses both its appellate mascot and its congressional cover -> Sharon Novak opens a bipartisan Suite 820 LDA inquiry, Halstead offers a tempting safe-harbor compromise, Becker offers a final 10-minute check before May 12, and Hannah holds May 15 for peacetime, arming Chunk 18 (Season 4 Finale, Beats 241-256).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carl_hendricks",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Roman for saving his life.",
                    "original_chosen_reaction": "Buys his own ginger ale, drops his stamped FTC filing on walnut, notes four regular guys booked Tempe Library Room B for tomorrow, and leaves Roman with dry peer respect.",
                    "new_light_reframe": "Mirrors Beat 1's walnut bar with a completely earned four-season payoff: autonomous human beings needing zero gurus.",
                    "voice_fingerprint_check": "Pure Carl Hendricks ('we already got four chairs in Room B tomorrow at seven', 'still waiting on my Arizona restitution check like everybody else').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand wholly calm on dark walnut; zero Strip rush, complete Season 4 Finale clarity.",
                    "whole_life_pressure": "Season 4 Act III Complete (240 cumulative beats); Chunk 18 (Season 4 Finale, Beats 241-256) armed; checking $3,950 ahead of May 1 $1,100 rent.",
                    "sensory_perceptions": {"sight": "Four crisp alerts glowing beside his untouched neat rye and Carl's stamped FTC receipt on dark walnut.", "hearing": "Quiet clink of bar glass; evening door shutting softly behind Carl.", "touch_and_kinesthetics": "Warm polished wood under his ringless left hand.", "smell": "Old cedar, rye, and desert night air.", "taste": "Clean air."},
                    "triggered_memories": ["Beat 1 blackjack terrace wager; Beat 64 Season 1 walnut bar; Beat 128 Season 2 walnut bar; Beat 192 Season 3 walnut bar."],
                    "emotions": {"surface_emotion": "lucid_finale_readiness", "hidden_underlying_emotion": "quiet_certainty_that_honest_craft_outlasts_every_stage"},
                    "needs": ["End of Season 4 Act III (Chunk 17, Beat 240) - Season 4 Finale Launchpad ready for Chunk 18 (Beats 241-256)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carl_hendricks",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet dignity returning as he builds something honest in Tempe on his own terms.",
                    "whole_life_pressure": "Tempe hospital pump shift tomorrow morning; Tempe Library Room B at 7:00 PM; $2,800 still in Arizona restitution queue.",
                    "sensory_perceptions": {"sight": "Warm brass lamps over dark walnut.", "hearing": "Roman's phone chiming four times.", "touch_and_kinesthetics": "Cool glass of ginger ale empty on the coaster.", "smell": "Quiet neighborhood bar air.", "taste": "Ginger ale."},
                    "triggered_memories": ["Beat 229 reading AZ-CP-27-0419 in FTC Hearing Room 432."],
                    "emotions": {"surface_emotion": "grounded_autonomous_dignity", "hidden_underlying_emotion": "genuine_relief_having_tuesday_back"},
                    "needs": ["Get home to Tempe and host four regular guys in Room B tomorrow night"],
                    "intentions": "Walk out cleanly to his pickup and leave Washington to Roman.",
                    "internal_monologue": "Four regular guys in a public library room, zero monthly drafts, and K Street can't twist my name anymore. Good night's work.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s240},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT III CLIFFHANGER (Beat 240): Eighteen days before May 14's joint FTC-EU Behavioral-Design vote, all 5 active triggers converge into the Season 4 Finale gauntlet: Grant Halstead's tempting safe-harbor compromise vs. May 11 D.C. Circuit oral argument, Nolan Becker's Friday picture-lock screening offer ahead of May 12's global premiere, Sharon Novak's new bipartisan Suite 820 LDA probe ahead of May 13's Section 614 markup, May 14's joint vote, and May 15's ordinary-Tuesday peacetime reckoning with Hannah.",
            "prompt": "Season 4 Finale Launchpad (Chunk 18 - Beats 241-256): Pay Ray's May 1 rent cleanly out of $3,950, answer Halstead's safe-harbor temptation and Becker's screening offer without bending an inch, carry May 11-14 through Washington, Brussels, and Scottsdale, and sit down with Hannah on May 15 in broad daylight for the final curtain of The Velvet Routine.",
        },
    }
    beats.append((p240, b240))

    return beats


def build_chunk_17_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_225_228()
        + _build_beats_229_232()
        + _build_beats_233_236()
        + _build_beats_237_240()
    )


CHUNK_17_ARC_SUMMARY = {
    "chunk_index": 17,
    "beat_range": "225-240",
    "timespan": "2027-04-16T12:35:00Z -> 2027-04-27T02:30:00Z",
    "summary": (
        "Across eleven decisive days from Friday April 16's live Washington DC FTC Behavioral-Design Technical Panel through Monday April 26, Roman and Priya Subramanian anchored Schedule D, SignalLoom firmware v2.4.1, and a crisp three-part behavioral-design bright line onto the joint US-EU record alongside live Brussels EU DSA Rapporteur Hendrik Vermeulen, while Hannah covered the hearing strictly behind the press bench under Pacific Monthly's 8:30 AM transparency note. "
        "At 10:30 AM under Nolan Becker's accredited Media Pool Gallery cameras and Sharon Novak's Row One watch, Brent Gallagher and Grant Halstead sprang a deeply human ambush featuring Tempe biomedical equipment technician Carl Hendricks (37, non-NDA ex-Meridian member) who lost his winter divorce refuge and $2,800 in prepaid spring dues when Arizona locked Meridian's doors on March 1. "
        "Refusing to condescend or attack Carl, Roman validated Carl's real loss and placed certified Exhibits 4 and 7 (AZ-CP-27-0419 proving Meridian never posted Arizona's $100k surety bond, NY-CF-27-0884 proving Gallagher's own GBL 601 HR harassment voicemail, Schedule D's 22% Hearth quota, and Suite 820, 1700 K Street NW) directly into Carl's hands; Carl repudiated K Street live and walked off Gallagher's media tour, prompting Sharon Novak to formally close the West 23rd / FTC collusion inquiry (retiring `trg_s4_hill_oversight_subpoena_clock` and `trg_s4_eo_cut_and_dc_ambush_trap`) and pivot onto Suite 820 LDA oversight. "
        "Following a spotless, pre-logged post-hearing Arlington reunion (Beat 231 -> Beat 232), K Street launched a D.C. Circuit Major Questions stay (May 11) and House Appropriations Section 614 defunding rider (May 13) citing Carl's cropped 10:32 AM words (planting `trg_s4_may_nprm_injunction_and_hill_rider`), while Becker locked a sharper May 12 streaming premiere built around Carl's critique of twelve chairs (planting `trg_s4_premiere_cut_and_scottsdale_reckoning`). "
        "Priya earned a realistic $148k Seattle medical-acoustics DSP offer starting June 1 (nearly 40% cut, honoring Maya's $15k Q1 scar); Roman solved Scottsdale's viral tourist backlash and Carl's critique by releasing his unbranded 12-chair syllabus free under Creative Commons (checking ledger `$3,290 -> $3,175 -> $4,095 -> $3,950`), prompting Carl to start a free Tempe library circle and file a notarized supplemental FTC clarification; Valeria exposed Gallagher's missed Arizona LLC publication and unregistered Section 614 lobbying, triggering Novak's bipartisan Suite 820 probe; and Hannah locked May 15 as their ordinary-Tuesday peacetime reckoning ahead of Chunk 18's Season 4 Finale."
    ),
}


def build_chunk_17_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 4 Act III & Full Cross-Season (Beat 1->240) multi-hop, ledger, and trigger QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_4_act_3_april_16_carl_hendricks_ambush_and_reversal",
            "target_entity": "npc_carl_hendricks",
            "evidence_beats": [173, 180, 181, 217, 224, 225, 228, 229, 230, 236, 240],
            "question": "Who was Brent Gallagher's surprise non-NDA Scottsdale witness at the April 16 10:30 AM FTC rebuttal, why was his testimony morally thorny rather than cartoonish, how did Roman reverse the ambush without demeaning him, and what two independent actions did he take afterward in Beats 236 and 240?",
            "ground_truth": {
                "identity_and_moral_thorniness_beats_225_228": "Carl Hendricks (37), a divorced Tempe biomedical equipment technician whose economy travel Halstead transparently disclosed; Carl never signed an NDA, genuinely relied on Meridian's North Scottsdale Tuesday circle to avoid drinking alone after an 11-year marriage ended, lost $2,800 in prepaid spring dues when Arizona locked Meridian March 1, and challenged Roman's inaccessible 12-chair waitlist.",
                "unvarnished_mirror_reversal_beats_229_230": "Roman validated Carl's divorce grief and admitted 12 folding chairs cannot solve Maricopa County's loneliness, then had the FTC clerk place certified Exhibits 4 and 7 directly in Carl's hands: AZ-CP-27-0419 (proving Meridian failed to post Arizona's mandatory $100k surety bond under ARS 44-1797, which caused Carl's $2,800 loss), NY-CF-27-0884 (Gallagher's own GBL 601 HR voicemail), Schedule D's 22% Hearth churn quota, and Suite 820, 1700 K Street NW (Halstead's exact office). Carl slid K Street's talking-point card aside live, rejected Gallagher's afternoon media tour, and flew home on his own dime.",
                "independent_tempe_and_ftc_actions_beats_236_240": "After Roman answered Carl's Tempe critique off-camera by open-sourcing his entire unbranded 12-chair facilitation syllabus free under Creative Commons, Carl (1) booked Tempe Public Library Room B for a free zero-wristband Tuesday circle with his winter buddies and (2) independently filed a notarized two-page supplemental FTC clarification repudiating Halstead's D.C. Circuit brief.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_4_act_3_row_one_oversight_closure_and_suite_820_pivot",
            "target_entity": "trg_s4_hill_oversight_subpoena_clock",
            "evidence_beats": [213, 217, 220, 223, 226, 227, 229, 230, 238, 240],
            "question": "Trace House Commerce Chief Oversight Counsel Sharon Novak's full arc from her March 24 Rayburn letter through Beat 240, explaining why she closed the West 23rd / FTC collusion inquiry in Beat 230 and what public filings triggered her bipartisan Suite 820 LDA probe in Beat 240.",
            "ground_truth": {
                "closure_of_west_23rd_probe_beats_226_230": "Watching all 150 minutes from Row One, Novak verified that FTC staff stayed inside Section 5/18 statutory scope, Hannah stayed strictly behind press row under Arthur Glick's published transparency note, and Roman cited strictly certified judicial records and self-funded $388/$342 travel stubs without a single press-row glance; Novak formally closed the FTC-Pacific Monthly collusion inquiry at noon April 16, explicitly retiring `trg_s4_hill_oversight_subpoena_clock`.",
                "suite_820_and_lda_pivot_beats_229_238_240": "When Brent Gallagher admitted on the sworn federal record in Beat 229 that American Men's Wellness Coalition shared Suite 820, 1700 K Street NW with Halstead's ICPA, Novak flagged it immediately; in Beat 238 Valeria Cruz's off-shift public registry check proved Gallagher missed his 30-day Arizona statutory LLC publication AND never registered under the federal Lobbying Disclosure Act while soliciting House Appropriations staff on Section 614, leading Novak to open a formal bipartisan Suite 820 LDA inquiry in Beat 240.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_priya_subramanian_arc_and_permanent_scars_audit",
            "target_entity": "npc_priya_subramanian",
            "evidence_beats": [138, 157, 168, 184, 185, 187, 198, 212, 215, 220, 226, 233, 235, 237, 238],
            "question": "Track Priya Subramanian's realistic post-whistleblower career recovery from Beat 187 through Beat 235, and audit how Chunk 17 preserved the permanent financial and institutional scars of Maya, Ray Mendoza, Kyle, and Claire Bennett without fairy-tale bailouts.",
            "ground_truth": {
                "priya_grounded_seattle_recovery_beats_187_to_235": "Fired by Alder with zero severance in Beat 187 and ghosted by Valley recruiters while surviving on Maya's part-time Sunnyvale DSP rate, Priya survived Halstead's APA bias strike (Beat 215), delivered spotless April 16 US-EU testimony on Schedule D and v2.4.1 (Beat 226), earned her Wednesday April 21 Seattle technical panel (Beat 233), and accepted a real, unglamorous $148,000 Senior Embedded DSP Engineer job building medical-hearing acoustic filters starting June 1 (nearly a 40% pay cut with zero unicorn stock, Beat 235).",
                "permanent_scars_preserved_beats_234_to_238": "Maya's $15,000 Q1 Biscayne client cancellation stayed permanently on her tax books despite cleared April retainers (Beat 235); Ray Mendoza still carried his $4,200 January padlock scar and ironclad no-camera rule against viral tourists (Beat 234); Kyle's Arizona restitution queue moved realistically to 'verified batch, 30-45 days remaining' with zero instant payout (Beat 238); and Claire Bennett's 30% Q2 investigative travel cut remained permanently locked through June 30 even after Novak closed Rayburn (Beat 237).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_exact_dollar_ledger_beats_224_to_240_and_open_source_craft",
            "target_entity": "pc_roman",
            "evidence_beats": [60, 133, 219, 224, 232, 234, 236, 238, 240],
            "question": "Audit Roman's exact checking account dollar-for-dollar across Season 4 Act III (Beats 224-240), and explain how his open-source Creative Commons syllabus resolved both Jonah Beckwith's Season 3 critique and Beat 234's Scottsdale viral backlash.",
            "ground_truth": {
                "exact_dollar_ledger_beats_224_to_240": "$3,290 entering Chunk 17 (Beat 224) -> -$115 Washington DC ordinary Metro fares, plain meals, and FedEx certified docket copies = $3,175 (Beat 232) -> +$920 earned mid-April 12-chair Scottsdale workshop net after Marcus's split, Ray's utilities, and tax reserve = $4,095 (Beat 236) -> -$145 certified FTC hearing transcript copies and public-record postage = $3,950 closing Beat 240 ahead of May 1 $1,100 studio rent (zero windfalls).",
                "open_source_resolution_beats_234_236_238": "When Becker's 4.8M-view April 16 clip sent YouTube gimbal tourists, 47 VIP seat inquiries, and a 30-city Paradise Valley franchise broker onto Ray's alley (Beat 234), Roman refused to franchise OR hoard exclusivity, releasing his plain 12-page facilitation syllabus free under Creative Commons with zero trademark, zero royalties, and zero Roman Halek branding (Beats 236 & 238), killing franchise vultures while empowering Carl Hendricks to open a free Tempe Public Library Tuesday circle.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_4_act_3_trigger_transitions_and_chunk_18_finale_runway",
            "target_entity": "trg_s4_may_nprm_injunction_and_hill_rider",
            "evidence_beats": [230, 232, 233, 235, 237, 239, 240],
            "question": "Which two Act II conditional triggers were explicitly retired in Season 4 Act III, which two new Act III triggers were planted for the Season 4 Finale, and what exact May 11-15 five-way convergence launches Chunk 18 (Beats 241-256)?",
            "ground_truth": {
                "retired_act_2_triggers_beat_230": "`trg_s4_hill_oversight_subpoena_clock` (retired after Sharon Novak formally closed the West 23rd / FTC collusion inquiry) and `trg_s4_eo_cut_and_dc_ambush_trap` (retired after the 10:30 AM Gallagher live-camera ambush reversed and Carl repudiated K Street's tour).",
                "planted_act_3_triggers_beats_232_233": "`trg_s4_may_nprm_injunction_and_hill_rider` (Beat 232: ICPA's D.C. Circuit Major Questions stay + House Appropriations Section 614 defunding rider) and `trg_s4_premiere_cut_and_scottsdale_reckoning` (Beat 233: Becker's nuanced May 12 global streaming premiere cut + viral Scottsdale reckoning).",
                "five_active_triggers_and_may_11_to_15_finale_runway_beat_240": "All 5 active triggers (`trg_s2_bicoastal_firewall_pact`, `trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`, `trg_s4_may_nprm_injunction_and_hill_rider`, `trg_s4_premiere_cut_and_scottsdale_reckoning`) converge onto: Friday picture lock (Becker's 10-min unedited final-word screening offer) -> May 1 Ray rent -> May 11 D.C. Circuit oral argument + Halstead's late-night voluntary 'safe harbor' temptation -> May 12 global streaming premiere -> May 13 Section 614 Appropriations markup + Novak's Suite 820 LDA probe + Samira's PAC trail -> May 14 joint FTC-EU DSA final rule vote -> Saturday May 15 ordinary-Tuesday peacetime reckoning with Hannah.",
            },
        },
    ]


SEASON_4_ACT_3_HANDOFF_PREAMBLE = """# Season 4 Act III Complete - Chunk 18 Handoff (Season 4 Finale: Beats 241-256)

> **Season 4 Act III Complete (`Beats 225-240`, Cumulative `240` Beats, `2027-04-16T12:35:00Z` -> `2027-04-27T02:30:00Z`)**
> *The Velvet Routine - Season 4 Act III: Constitution Avenue & The Unvarnished Mirror* (`Chunk 17`, Beats `225-240`) played out Friday April 16's full Washington DC FTC Behavioral-Design Technical Panel alongside live Brussels EU DSA Rapporteur **Hendrik Vermeulen (51)**, **Sharon Novak** in Row One, **Nolan Becker's** accredited Media Pool Gallery cameras, and **Grant Halstead + Brent Gallagher's** 10:30 AM ambush featuring deeply human Tempe biomedical technician **Carl Hendricks (37)**, advancing cleanly to **Monday, April 26, 2027 at 7:30 PM MST (10:30 PM EDT)**, exactly **18 days before May 14's joint FTC-EU final vote**. Two Act II sub-triggers (`trg_s4_hill_oversight_subpoena_clock`, `trg_s4_eo_cut_and_dc_ambush_trap`) were genuinely resolved and retired on-screen in Beat 230, and two razor-sharp Act III triggers (`trg_s4_may_nprm_injunction_and_hill_rider`, `trg_s4_premiere_cut_and_scottsdale_reckoning`) were planted to launch **Chunk 18 (Season 4 Finale, Beats 241-256)**.

## Season 4 Act III Settled Continuity State (Beats 225-240)
1. **Honest Dollar-for-Dollar Ledger & Permanent Scars Preserved (Zero Windfalls):**
   - **Roman Halek Checking Ledger:** `$3,290` (Beat 224) -> **`$3,175`** (`-$115` ordinary DC Metro fares, plain diner tabs, and FedEx certified-docket copies, Beat 232) -> **`$4,095`** (`+$920` earned mid-April 12-chair Scottsdale workshop net after Marcus's split/utilities/tax reserve, Beat 236) -> **`$3,950`** (`-$145` certified FTC hearing transcripts & public-record postage, Beat 238, right ahead of Ray Mendoza's `$1,100` May 1 studio rent!).
   - **Permanent Scars & Earned Grounded Wins Honored:** **Priya Subramanian** signed a realistic, unglamorous **`$148,000`** Senior Embedded DSP Engineer offer starting June 1 at the Seattle medical-acoustics startup (nearly 40% pay cut from Alder, zero unicorn stock, Beat 235); **Maya's** permanent `$15k` Q1 Biscayne scar stays on her books alongside cleared April retainers; **Ray Mendoza's** `$4,200` Jan padlock scar & ironclad no-camera roastery rule held firm against viral gimbal tourists (Beat 234); **Marcus** ran Apr 13 & Apr 17 solo and reconciled cleanly once Roman open-sourced the unbranded Creative Commons syllabus (Beat 238); **Kyle's** Arizona restitution portal updated realistically to `"verified batch, 30-45 days remaining"` alongside his clean Mesa truck route; **Claire Bennett's** `30%` Q2 travel cut stays locked permanently through June 30 despite Novak closing Rayburn (Beat 237); **Tarek** straight in Austin; **Jonah** on 12-month Illinois probation; **Camila** under 24-month Boston decree.
2. **Act III Institutional Reversals & Finale Convergence:**
   - **April 16 Live FTC + EU DSA Hearing (`Beats 225-230`, Retiring `trg_s4_hill_oversight_subpoena_clock` & `trg_s4_eo_cut_and_dc_ambush_trap`):** **Priya** placed Judge Takahashi's `18 U.S.C. 1833(b)` record, Schedule D, and `v2.4.1` cleanly onto the joint US-EU docket; **Roman** gave Brussels Rapporteur **Hendrik Vermeulen** an operational three-part behavioral-design bright line (disclosure of cross-platform churn brokerage, bar on billing-cycle throttling, unconditional exit freedom without biometric penalties). At 10:30 AM, **Carl Hendricks (37, Tempe)** landed a genuinely thorny working-class critique over losing his winter divorce refuge and `$2,800` in prepaid spring dues; Roman validated Carl's grief and handed him certified Exhibits 4 & 7 (`AZ-CP-27-0419` missing `$100k` surety bond, `NY-CF-27-0884` Gallagher's GBL 601 HR voicemail, Schedule D's `22%` quota, and **Suite 820, 1700 K Street NW**). Carl slid K Street's talking points aside live and rejected Gallagher's media tour; **Sharon Novak** formally closed the West 23rd / FTC collusion inquiry from Row One and pivoted onto **Suite 820** LDA oversight.
   - **Open-Source Twelve-Chair Craft & Carl's Tempe Independence (`Beats 234, 236, 238, 240`):** Answering viral Scottsdale tourists and Carl's hallway challenge, Roman stripped his own name/royalties off his workshop guide and released it free under Creative Commons; Carl booked **Tempe Public Library Room B** for a free Tuesday circle and filed his own notarized two-page FTC supplemental clarification repudiating Halstead's D.C. Circuit brief.
   - **Earned Post-Hearing Intimacy & May 15 Reckoning (`Beats 231-232, 239`):** Pre-logged, spotless Arlington reunion after gavel (`Beat 231 -> Beat 232` morning aftermath), followed by raw bicoastal honesty (`Beat 239`) locking **Saturday, May 15** for two stubborn adults to build a real ordinary-Tuesday peacetime life once May 14 closes every docket.
3. **Active Conditional Triggers Entering Season 4 Finale (`5` Active, `0` Suppressed, `31` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - Hannah covers May 11-14 DC/Brussels solo under 30% cut; Saturday **May 15** ordinary-Tuesday peacetime reckoning locked)
   - `trg_s4_federal_behavioral_rulemaking` (`active` - **May 11** D.C. Circuit oral argument -> **May 13** Section 614 markup -> **May 14** joint FTC-EU DSA final vote)
   - `trg_s4_documentary_spotlight_temptation` (`active` - **Nolan Becker** offers Roman one final unedited 10-minute screening check before Friday picture lock for May 12)
   - `trg_s4_may_nprm_injunction_and_hill_rider` (`active` - **Grant Halstead** dangles a late-night voluntary 'safe harbor' compromise ahead of May 11 as **Sharon Novak** opens a bipartisan **Suite 820 LDA probe** backed by Valeria's registries and **Samira Patel's** Section 614 PAC trail)
   - `trg_s4_premiere_cut_and_scottsdale_reckoning` (`active` - **May 12** global streaming premiere of *The Velvet Trap* featuring Hannah's public street clip and Episode Three's 'Twelve Chairs vs. K Street' test 48 hours before May 14's vote)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 16 Season 4 Act II checkpoint (beat_count == 224).
    # Auto-rebuild via build_chunk_16.py if beat_count != 224 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 224:
            import build_chunk_16

            build_chunk_16.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_16

        build_chunk_16.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 224, f"Expected Chunk 16 checkpoint beat_count == 224, got {engine.beat_count}"

    beats = build_chunk_17_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 17 (Beats 225-240), got {len(beats)}"

    chunk17_visible_words = 0
    chunk17_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=225):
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
        chunk17_visible_words += rec["visible_words"]
        chunk17_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 240, f"Expected 240 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 240, f"Expected 240 beat_log entries, got {len(engine.beat_log)}"
    assert engine.rolling_lexicon_counts == {}, (
        f"Expected empty rolling_lexicon_counts, got {engine.rolling_lexicon_counts}"
    )

    # Append Season 4 Act III chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_17_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 240 beats, zero em-dashes, zero en-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt or "\u2013" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ").replace("\u2013", "-")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    final_fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert final_fountain_txt.count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert final_fountain_txt.count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-17 multi-hop QA)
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
        ("chunk17", build_chunk_17_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_18_handoff.md (Season 4 Finale Launchpad: Beats 241-256)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=18,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_18_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_ACT_3_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_17_SEASON_4_ACT_3_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk17_beats_added": 16,
        "chunk17_visible_words": chunk17_visible_words,
        "chunk17_words_with_notes": chunk17_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_finale": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": final_fountain_txt.count("\u2014"),
        "screenplay_en_dashes": final_fountain_txt.count("\u2013"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk17_multihop": qa_counts["chunk17"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 17 (SEASON 4 ACT III) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
