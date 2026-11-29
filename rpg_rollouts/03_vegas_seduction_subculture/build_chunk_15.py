#!/usr/bin/env python3
"""Build & Validate Chunk 15 - Season 4 Act I: 'The Federal Rulemaking & The Documentary Cut' (Beats 193-208) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 14 Season 3 Finale checkpoint (beat_count == 192)
- Auto-rebuilds via build_chunk_14.py if beat_count != 192 for 100% deterministic reproducibility
- Advances 16 sequential Season 4 Act I beats (Beats 193-208, Fri Mar 19 - Tue Mar 23, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-3 scar and modest solvent ledger ($3,939 baseline -> $4,620 mid-March
  earned workshop net -> $4,280 after $340 certified Clark County bankruptcy & federal filing copies;
  zero windfalls, Ray's $4,200 Jan scar, Maya's $15k Q1 scar, Priya's Alder termination & part-time
  Sunnyvale lab work, Jonah's 12-month Illinois probation, Camila's 24-month Boston decree, Tarek
  straight in Austin freight sales, Kyle's 60-90 day AZ restitution wait, strict bicoastal firewall)
- Introduces 3 sharp adult characters (Nolan Becker 45 in full scene, Grant Halstead 48, Diane Okafor 44)
- Sustains `trg_s2_bicoastal_firewall_pact`, `trg_s4_federal_behavioral_rulemaking`, and
  `trg_s4_documentary_spotlight_temptation`, plants 2 intricate new conditional triggers
  (`trg_s4_kstreet_rio_clip_smear`, `trg_s4_docuseries_source_crossfire`), and collides them live
- Includes 1 deeply earned consensual adult sensual sequence (Beat 202 -> Beat 203 morning aftermath)
  balancing 50% non-graphic soft-erotic literary prose with 50% crisp HBO fade-to-black
- Ends on a taut Season 4 Act I Cliffhanger (Beat 208) arming Chunk 16 (Beats 209-224)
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


def _build_beats_193_196() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 193: The Curb Outside Twelve Chairs
    # (Fri Mar 19, 2027, 9:15 AM MST / 12:15 PM EDT / 16:15 UTC - Outside Ray's Roastery)
    # =========================================================================
    p193 = (
        "Two weeks after our walnut-bar evening on March fourth, at Friday, March 19, 2027 at 9:15 AM MST (12:15 PM EDT, 16:15 UTC), the circled March nineteenth Phoenix week begins with my modest solvent checking account standing honestly at four thousand six hundred twenty dollars after two paid mid-March twelve-chair workshops cleared Marcus's split and Ray's utilities, zero corporate favors and zero windfalls. "
        "As Ray Mendoza rolls burlap sacks beside the open roastery glass, a tailored forty-five-year-old stranger in a charcoal linen overshirt steps calmly up to the public concrete curb holding two espresso cups while a compact stills scout keeps his lens lowered twenty feet behind him on public pavement, clearly Los Angeles streaming producer Nolan Becker showing up in person after I declined his forty-thousand-dollar studio camera email. "
        "Stepping out onto the sunlit concrete without inviting him a single inch across Ray's doorway, I keep my ringless left hand loose at my side and meet Becker flatly: "
        "\"My two-sentence email on March fourth already answered your pitch, Mr. Becker: zero cameras inside Ray Mendoza's roastery, zero forty-thousand-dollar consultant fee, and zero filming of working men sitting in twelve folding chairs. "
        "You stayed two feet on the public sidewalk so Ray cannot call Scottsdale trespass, which tells me you read your legal clearance sheet before boarding a flight from Burbank. "
        "Skip the flattering pitch about turning my old Las Vegas past into prestige television, and tell me straight why you drove out to Maricopa County this morning instead of staying in Austin with Tarek Haddad.\""
    )
    s193 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY SIDEWALK - MORNING",
        "",
        "Desert glare hits concrete. NOLAN BECKER, 45, in charcoal linen, stands strictly on public curb beside RAY MENDOZA's doorway as Roman steps out.",
        "",
        "ROMAN",
        "My two-sentence email on March fourth already answered your pitch, Mr. Becker: zero cameras inside Ray Mendoza's roastery, zero forty-thousand-dollar consultant fee, and zero filming of working men sitting in twelve folding chairs. You stayed two feet on the public sidewalk so Ray cannot call Scottsdale trespass, which tells me you read your legal clearance sheet before boarding a flight from Burbank. Skip the flattering pitch about turning my old Las Vegas past into prestige television, and tell me straight why you drove out to Maricopa County this morning instead of staying in Austin with Tarek Haddad. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_sidewalk", "emotional": "quiet_enduring_presence -> cool_curbside_command", "knowledge_gained": "mid_march_earned_workshops_netted_checking_to_4620_nolan_becker_arrived_in_person"}, "Roman confronts Nolan Becker on the public Scottsdale curb with checking honestly at $4,620"),
        "",
        "Nolan Becker smiles easily, handing neither cup forward as he gestures toward the distant stills scout.",
        "",
        "NOLAN BECKER",
        "Relax, Roman, my scout is shooting empty Scottsdale storefronts for street atmosphere, zero faces and zero boom mics near your friend's espresso grinder. Funny seeing the legend of the Strip standing in cotton twill guarding twelve folding chairs for two seventy-five a seat. Back in October on a Vegas blackjack terrace you bet prime rib at Carbone you could read a room without a script, so read me cleanly right now: Glass House Pictures is already greenlit for three sixty-minute episodes premiering beside May's Federal Trade Commission hearings. "
        + sc("W", "person_or_agent", "npc_nolan_becker", 50, {"location": "scottsdale_roastery_sidewalk", "age": 45, "role": "executive_producer_glass_house_pictures", "emotional": "silky_commercial_charm -> sharp_provocative_test"}, "Nolan Becker enters live on Scottsdale sidewalk testing Roman with Beat 1 Vegas legend"),
        "",
        "RAY MENDOZA",
        "Take your sixty-minute episodes and your street-atmosphere van off my block, Hollywood. I already ate forty-two hundred bucks in January keeping corporate hustlers out of this alley, and nobody is sticking lenses through my window glass while my customers drink coffee.",
        "",
        "NOLAN BECKER",
        "Fair boundary, Mr. Mendoza, respected in writing. Still, hear the part your email couldn't shut out, Roman: yesterday in Austin I sat across from Tarek Haddad with a twenty-five-thousand-dollar release contract that expires Monday noon, Thursday I visited Dr. Jonah Beckwith's lawyer in Chicago, and twenty minutes ago West Twenty-Third Street's corporate holding board returned my licensing call about Pacific Monthly's reporting! "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 50, {"activation_status": "firing", "intensity_level": "becker_in_scottsdale_after_austin_25k_offer_chicago_visit_and_west_23rd_parent_call"}, "Becker escalates documentary pressure across Scottsdale, Austin, Chicago, and West 23rd Street", trigger_id="trg_s4_documentary_spotlight_temptation"),
        "",
        "Becker drops a matte cream business card cleanly onto the brick ledge outside Ray's line.",
        "",
        "NOLAN BECKER",
        "My docuseries airs in May with or without your voice, Roman. Either you sit across from me for one candid hour outside this roastery, or Tarek's Rio stories and Washington's lobbyists write your chapter for ten million subscribers. Enjoy your noon FTC call.",
    ])
    b193 = {
        "turn_metadata": {
            "beat_id": 193,
            "scene_title": "The Curb Outside Twelve Chairs",
            "location_id": "scottsdale_roastery_sidewalk",
            "in_world_timestamp": "2027-03-19T16:15:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 9:15 AM MST / 12:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "14 days 13 hours 25 minutes",
            "calendar_check": "Advances monotonically +14d 13h 25m from Beat 192 (2027-03-05T02:50Z -> 2027-03-19T16:15Z = Fri Mar 19, 2027, 9:15 AM MST / 12:15 PM EDT, post-DST). Matches circled March 19 Phoenix window.",
            "why_cut_here": "Cuts right as Nolan Becker drops his card on the brick ledge revealing Austin, Chicago, West 23rd's corporate parent call, and knowledge of Roman's noon FTC call.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nolan Becker wants Roman's on-camera participation to anchor his May docuseries; Roman and Ray want commercial cameras permanently off their block.",
                    "what_if_they_fail": "Becker builds the narrative around Tarek's $25k Rio stories, Jonah's lawyer, and West 23rd's corporate licensing parent without Roman's voice.",
                    "why_now": "The circled March 19 Phoenix week begins, Tarek's Austin 72-hour signing clock is ticking toward Monday noon, and Roman's FTC pre-consultation call is at noon.",
                },
                "value_charge_flip": "sanctuary_peace: + -> encroached",
                "active_opposition_and_clock": "Nolan Becker (Glass House Pictures) exploiting public sidewalks, Tarek's Monday noon Austin clock, and Pacific Monthly's corporate holding board.",
                "someone_behaves_badly": "Nolan Becker needle-pokes Roman's Beat 1 Carbone/terrace vanity while legally loitering two feet outside Ray's property line.",
            },
            "core_problem": "IS: Saying no to $40k keeps cameras out of Ray's roastery, yet cannot stop a well-funded streaming producer from surrounding Roman through Tarek, Jonah, and West 23rd's corporate parent. SHOULD: Quiet honest craft should stay private without getting packaged into villain/redemption entertainment.",
            "pressure_and_dilemma": "Roman cannot physically ban Becker from public sidewalks or gag free adults in Austin and Chicago; engaging gives Becker footage, while staying silent cedes the narrative cut.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah flies to Phoenix this evening for March 19-25; Becker's mention of West 23rd's corporate parent puts live institutional pressure on the wall."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Becker explicitly times his docuseries for May's FTC hearings and flags Roman's noon FTC consultation."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Fires live in Scottsdale as Becker respects Ray's doorway invariant while surrounding Roman through Austin, Chicago, and Manhattan."},
            ],
            "who_knows_what": {
                "npc_nolan_becker": {
                    "knows": ["Roman refused $40k roastery access", "Tarek has a $25k Austin contract expiring Monday noon", "Pacific Monthly's corporate holding board returned his licensing call", "Roman has a noon FTC staff call"],
                    "falsely_believes": ["Roman's pride will eventually make him sit for a one-hour interview to control his own image"],
                    "hides": ["He already licensed 2023 Rio AV archive footage through a bankrupt Las Vegas vendor clearinghouse"],
                    "must_not_know": ["Details of Hannah and Roman's private Phoenix week schedule"],
                    "nested_tom": ["Becker believes Roman thinks ignoring Hollywood makes the cameras go away."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Becker is loitering strictly on public curb", "He permanently ate $4,200 in January keeping corporate sharks off his block"],
                    "falsely_believes": ["Threatening trespass keeps Becker away from Scottsdale permanently"],
                    "hides": ["Worry that another wave of press will scare off quiet regulars"],
                    "must_not_know": ["What Diane Okafor will ask Roman at noon"],
                    "nested_tom": ["Ray trusts Roman will not trade twelve chairs for streaming money."],
                },
            },
            "cause_and_effect": "Roman refused Nolan Becker's $40,000 camera email in Beat 191 -> Because of that refusal, Becker flies straight to Scottsdale's public sidewalk after meeting Tarek in Austin and contacting West 23rd's corporate parent -> Roman enters his noon FTC call knowing both Hollywood and Washington are converging on the exact same week.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nolan_becker",
                    "obvious_cliche_reaction": "Acts like a cartoon sleazy tabloid producer shouting into a megaphone.",
                    "original_chosen_reaction": "Stays impeccably polite two feet on public concrete, respects Ray's property line in writing, and applies quiet prestige-TV narrative leverage citing Beat 1's Carbone wager.",
                    "new_light_reframe": "Establishes Becker as a sophisticated, legally disciplined storyteller rather than a sloppy hustler.",
                    "voice_fingerprint_check": "Smooth LA prestige-doc cadence ('street atmosphere', 'greenlit for three sixty-minute episodes', 'write your chapter for ten million subscribers').",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Gets starstruck by streaming television.",
                    "original_chosen_reaction": "Cites his permanent $4,200 January padlock scar and draws an instant property-line boundary.",
                    "new_light_reframe": "Anchors Season 2's lasting cost directly into Season 4's opening beat.",
                    "voice_fingerprint_check": "Gruff Scottsdale small-business pragmatism ('espresso grinder', 'ate forty-two hundred bucks in January').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Strip radar instantly measures Becker's two-foot sidewalk legal clearance before hearing a word.",
                    "whole_life_pressure": "Modest $4,620 checking ledger; noon FTC consultation call; picking Hannah up at Sky Harbor tonight.",
                    "sensory_perceptions": {
                        "sight": "Charcoal linen overshirt, lowered stills lens twenty feet back, matte cream card on warm brick.",
                        "hearing": "Espresso steam hiss inside the shop, morning traffic on Scottsdale Road.",
                        "touch_and_kinesthetics": "Warm Arizona sun on cotton twill, ringless left hand relaxed at his hip.",
                        "smell": "Fresh dark Guatemalan roast and dry desert dust.",
                        "taste": "Bitter morning black coffee.",
                    },
                    "triggered_memories": ["Beat 1 blackjack terrace Carbone wager; Beat 60 sliding Halvorsen's $45k check back across cedar."],
                    "emotions": {"surface_emotion": "cool_curbside_command", "hidden_underlying_emotion": "sharp_alertness_at_west_23rd_corporate_mention"},
                    "needs": ["Keep cameras off Ray's roastery while mapping Becker's Austin and Manhattan leverage"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely intrigued by Roman's refusal to perform; treats restraint itself as irresistible television.",
                    "whole_life_pressure": "Streaming network delivery milestone due April 10; $25k Austin release pending Monday noon.",
                    "sensory_perceptions": {
                        "sight": "Twelve stacked metal chairs visible behind Ray's glass, Roman's ringless left hand.",
                        "hearing": "Ray's blunt warning, distant delivery truck brakes.",
                        "touch_and_kinesthetics": "Dry Arizona heat through tailored linen.",
                        "smell": "Roasted coffee beans and sun-baked concrete.",
                        "taste": "Oat-milk cortado residue.",
                    },
                    "triggered_memories": ["Watching Roman's calm Beat 184 federal testimony transcript and seeing a prestige protagonist."],
                    "emotions": {"surface_emotion": "silky_commercial_charm", "hidden_underlying_emotion": "cold_editorial_hunger"},
                    "needs": ["Plant enough FOMO and institutional pressure to bring Roman to the table"],
                    "intentions": "Leave his card cleanly without violating trespass and let the Austin/West 23rd leverage marinate.",
                    "internal_monologue": "He didn't blink at forty grand, which only makes him ten times better on camera. Wait until he sees what K Street drops tonight and who calls from Manhattan.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Protective muscle memory from January's retaliatory padlock keeps him planted square in his doorway.",
                    "whole_life_pressure": "Roasting 120 pounds of single-origin beans before Saturday's farmers market pickup.",
                    "sensory_perceptions": {
                        "sight": "Matte cream card sitting on his outside brick ledge.",
                        "hearing": "Cooling tray paddle scraping beans behind him.",
                        "touch_and_kinesthetics": "Rough burlap chaff on his forearms.",
                        "smell": "Warm roasted cocoa and desert asphalt.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["January padlock morning that cost him $4,200 in lost weekend revenue."],
                    "emotions": {"surface_emotion": "gruff_protective_edge", "hidden_underlying_emotion": "fierce_loyalty_to_the_twelve_chairs"},
                    "needs": ["Keep commercial television crews off his quiet neighborhood roastery"],
                    "intentions": "Back Roman visibly and keep Becker strictly outside the doorway.",
                    "internal_monologue": "First venture guys in cashmere, now Burbank guys in linen. They can film the asphalt all day; nobody brings a lens near Kyle's chair.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Alert to newsroom budget tensions after Alder's Season 3 insurer friction.",
                    "whole_life_pressure": "Catching her 2:15 PM EDT flight from LaGuardia to Phoenix for March 19-25 week.",
                    "sensory_perceptions": {"sight": "Packed canvas tote beside her Crown Heights door.", "hearing": "Subway rumble below Franklin Ave.", "touch_and_kinesthetics": "Cool March air.", "smell": "Fresh newspaper ink.", "taste": "Black bodega coffee."},
                    "triggered_memories": ["Writing 'Phoenix, Mar 19. No cameras in the room.' on the walnut bar napkin."],
                    "emotions": {"surface_emotion": "focused_pre_flight_calm", "hidden_underlying_emotion": "unease_over_corporate_board_rumors"},
                    "needs": ["Wrap her FTC briefing memo cleanly before boarding"],
                    "intentions": "File her Arthur Glick travel disclosure sheet and head to LaGuardia.",
                    "internal_monologue": "Six hours and I am out of March sleet, though Claire looked unusually tight-lipped passing the publisher's glass office yesterday.",
                    "offscreen_activity": "Submits her standard Arthur Glick March 19-25 Phoenix travel disclosure sheet and takes the train toward LaGuardia.",
                },
            ],
        },
        "screenplay_beat": {"script": s193},
        "player_handoff": {
            "active_dilemma": "Nolan Becker is surrounding Roman's sanctuary through Tarek's Monday noon $25k Austin clock, Jonah's Chicago lawyer, and Pacific Monthly's corporate holding board right before Roman's noon FTC pre-consultation call.",
            "prompt": "How do you handle the noon FTC Bureau of Consumer Protection call with Diane Okafor, Miriam Cho, Maya, and Priya?",
        },
    }
    beats.append((p193, b193))

    # =========================================================================
    # BEAT 194: The Section Eighteen Call
    # (Fri Mar 19, 2027, 12:00 PM MST / 3:00 PM EDT / 12:00 PM PDT / 19:00 UTC)
    # =========================================================================
    p194 = (
        "Two hours and forty-five minutes later at Friday, March 19 at 12:00 PM MST (3:00 PM EDT in Washington and New York, 12:00 PM PDT in Sunnyvale, 19:00 UTC), I sit at my plain Phoenix kitchen oak beside my tabbed federal binder and open a live four-way video conference linking Miriam Cho at Chambers Street, Priya Subramanian and Maya inside Maya's sunlit Sunnyvale acoustics lab where Priya now consults part-time on April retainers, and FTC Bureau of Consumer Protection Deputy Staff Director Diane Okafor (forty-four, crisp slate blazer, federal seal behind her shoulder, zero cable-news theatrics). "
        "Before Okafor opens her Section Eighteen rulemaking checklist, I make sure Washington hears zero grandstanding and zero Vegas spin straight from my first breath: "
        "\"Let us save thirty minutes of polite Washington throat-clearing, Ms. Okafor. "
        "I am not asking the Federal Trade Commission for a halo, a consulting check, or a television chair, and I already know the Wall Street Journal leak lit up every K Street lobbyist between Menlo Park and Dupont Circle. "
        "Before Priya or I sign a single preliminary witness sheet, tell us plainly what exact statutory scope your May behavioral-design rulemaking covers, who on K Street is already swinging at our credibility, and what real deadline you are putting on this table.\""
    )
    s194 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NOON",
        "",
        "Midday sun hits plain oak. On laptop four-way video: DIANE OKAFOR, 44, in Washington, MIRIAM CHO in Manhattan, and PRIYA SUBRAMANIAN beside MAYA in Sunnyvale.",
        "",
        "ROMAN",
        "Let us save thirty minutes of polite Washington throat-clearing, Ms. Okafor. I am not asking the Federal Trade Commission for a halo, a consulting check, or a television chair, and I already know the Wall Street Journal leak lit up every K Street lobbyist between Menlo Park and Dupont Circle. Before Priya or I sign a single preliminary witness sheet, tell us plainly what exact statutory scope your May behavioral-design rulemaking covers, who on K Street is already swinging at our credibility, and what real deadline you are putting on this table. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "cool_curbside_command -> stark_federal_precision"}, "Roman opens the FTC behavioral-design consultation call cleanly from Phoenix"),
        "",
        "Diane Okafor taps a thin blue federal docket folder without returning a single polite smile.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Directness helps, Mr. Halek. Judge Carol Takahashi's San Jose referral paired unsealed Schedule D with SignalLoom's post-litigation firmware wipe, giving my unit statutory authority under Section Five and Section Eighteen to draft binding rules barring algorithmic loneliness-churn targeting and dark-pattern biometric exit traps across consumer apps and live franchises, coordinated with Brussels under the Digital Services Act. "
        + sc("W", "person_or_agent", "npc_diane_okafor", 50, {"location": "washington_dc_ftc_bcp_office", "age": 44, "role": "deputy_staff_director_ftc_behavioral_design_rulemaking", "emotional": "clinical_civil_service_steel"}, "FTC Deputy Staff Director Diane Okafor defines May Section 18 rulemaking scope"),
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Now hear the K Street problem bluntly: Grant Halstead, Senior Policy Counsel for the Interactive Consumer Platform Alliance, already sent our Chairman's office a pre-emptive warning letter calling Ms. Subramanian a fired ideological activist and calling you an admitted Las Vegas seduction hustler coaching federal staff. Under the Administrative Procedure Act, one sloppy witness lets Halstead challenge our entire May rule in federal court! "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "icpa_grant_halstead_challenged_witness_neutrality_tuesday_declaration_deadline"}, "ICPA K Street counsel Grant Halstead formally targets Roman and Priya's FTC credibility", trigger_id="trg_s4_federal_behavioral_rulemaking"),
        "",
        "Priya rests one elbow steady beside Maya's oscilloscope bench, calm and unblinking.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Alder fired me without severance and Valley recruiters haven't returned my calls in two weeks, Ms. Okafor; Maya's Sunnyvale lab is the only reason my rent clears this month. Still, Judge Takahashi upheld Eighteen U-S-C Section Eighteen-Thirty-Three-B on a live federal record. I will testify strictly on verified telemetry and retention weights, zero editorializing.",
        "",
        "MAYA (ON SCREEN)",
        "And my fifteen-thousand-dollar Q-one scar from Biscayne taught me never to underestimate trade lawyers, Diane. Halstead isn't chasing Priya's math; he is fishing for old twenty twenty-three video clips to make this rulemaking look like tabloid theater!",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Listen carefully to Ms. Okafor's clock, Roman: if you stay on the public behavioral-mechanics panel, your preliminary sworn technical declaration is due Tuesday at five p.m. Eastern, strictly off-limits to West Twenty-Third Street's reporting desk. Or you step off the federal docket today and leave twelve chairs completely quiet. Your choice, not mine.",
    ])
    b194 = {
        "turn_metadata": {
            "beat_id": 194,
            "scene_title": "The Section Eighteen Call",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-19T19:00:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 12:00 PM MST / 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 193 (2027-03-19T16:15Z -> 19:00Z = Fri Mar 19, 12:00 PM MST / 3:00 PM EDT / 12:00 PM PDT).",
            "why_cut_here": "Cuts right as Miriam lays down Okafor's Tuesday 5 PM EDT declaration deadline versus walking away quietly to protect twelve chairs.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Okafor wants bulletproof empirical testimony without procedural taint; Roman wants clear statutory terms before risking his sanctuary.",
                    "what_if_they_fail": "Grant Halstead (ICPA) either disqualifies Roman/Priya or uses witness taint to challenge May's entire behavioral-design rule under the APA.",
                    "why_now": "Okafor sets a hard Tuesday 5:00 PM EDT deadline for preliminary witness declarations ahead of April/May panels.",
                },
                "value_charge_flip": "civic_clarity: + -> contested",
                "active_opposition_and_clock": "Grant Halstead (ICPA K Street trade lobby) + Tuesday 5:00 PM EDT FTC preliminary declaration deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Roman's real lived expertise in behavioral manipulation is both why the FTC needs him and the exact handle K Street uses to attack federal rulemaking. SHOULD: Clean empirical truth should outweigh lobbyist theater.",
            "pressure_and_dilemma": "Testify by Tuesday and invite K Street's full Rio smear onto himself and Priya, or decline Washington and leave consumer-protection rulemaking exposed to Silicon Valley spin.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Miriam explicitly reinforces that any FTC witness declaration stays hermetically sealed from West 23rd Street."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Fires live as Diane Okafor names Grant Halstead (ICPA) and locks Tuesday 5 PM EDT deadline."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Maya flags old 2023 clips turning rulemaking into tabloid theater, unknowingly echoing Becker's parallel Austin push."},
            ],
            "who_knows_what": {
                "npc_diane_okafor": {
                    "knows": ["Judge Takahashi referred Schedule D and v2.4.1 to FTC", "Grant Halstead (ICPA) already sent a warning letter to the FTC Chairman's office", "Preliminary declarations close Tuesday 5 PM EDT"],
                    "falsely_believes": ["Halstead only holds public Pacific Monthly articles rather than unpublished 2023 Rio audio pulls"],
                    "hides": ["Genuine worry that congressional appropriators will lean on the Commission if K Street sparks a viral clip scandal"],
                    "must_not_know": ["About Nolan Becker appearing outside Ray's Scottsdale roastery this morning"],
                    "nested_tom": ["Okafor believes Roman is assessing whether Washington spotlight will wreck his quiet Scottsdale studio."],
                },
                "npc_priya_subramanian": {
                    "knows": ["She is blacklisted by Valley platforms and working part-time in Maya's Sunnyvale lab", "Her 18 U.S.C. 1833(b) federal immunity stands", "ICPA is calling her an ideological activist"],
                    "falsely_believes": ["Sticking strictly to mathematical telemetry insulates her from personal smear campaigns"],
                    "hides": ["Quiet anxiety about a clean fall engineering interview in Seattle that could get spooked by K Street headlines"],
                    "must_not_know": ["That Nolan Becker already visited Austin and Chicago"],
                    "nested_tom": ["Priya believes Miriam and Roman will warn her straight if K Street escalates."],
                },
            },
            "cause_and_effect": "Judge Takahashi's Beat 185 referral and the WSJ witness leak reached Washington -> Because of that, FTC Deputy Director Diane Okafor warns Roman and Priya that ICPA counsel Grant Halstead is preparing an APA credibility strike ahead of Tuesday's declaration cutoff -> Roman must immediately trace what 2023 Rio footage Tarek and Becker are actually holding in Austin.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Gives an inspirational speech begging Roman to be a hero for America.",
                    "original_chosen_reaction": "Treats Roman unsentimentally as a potential Administrative Procedure Act liability if K Street taints the docket.",
                    "new_light_reframe": "Makes Washington feel authentically procedural, sharp, and indifferent to personal redemption arcs.",
                    "voice_fingerprint_check": "Crisp federal rulemaking register ('Section Five and Section Eighteen', 'Administrative Procedure Act', 'dark-pattern biometric exit traps').",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Breaks down crying over being blacklisted.",
                    "original_chosen_reaction": "Names her Valley blacklisting and Maya's Sunnyvale rent lifeline flatly without self-pity.",
                    "new_light_reframe": "Honors Season 3's realistic cost while keeping Priya intellectually fierce.",
                    "voice_fingerprint_check": "Dry Silicon Valley systems engineer cadence ('verified telemetry and retention weights, zero editorializing').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Connects Becker's Scottsdale sidewalk visit instantly with Maya's warning about 2023 Rio clips.",
                    "whole_life_pressure": "Tuesday 5 PM EDT federal deadline colliding with Tarek's Monday noon Austin signing clock.",
                    "sensory_perceptions": {
                        "sight": "Federal seal behind Okafor, oscilloscope cables behind Maya and Priya in Sunnyvale.",
                        "hearing": "Slight Washington conference-bridge echo over laptop speakers.",
                        "touch_and_kinesthetics": "Warm oak under his forearms, cool mug handle.",
                        "smell": "Clean soap and dry Phoenix noon heat.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 185 Judge Takahashi's bench order upholding Priya's 18 U.S.C. 1833(b) immunity."],
                    "emotions": {"surface_emotion": "stark_federal_precision", "hidden_underlying_emotion": "sharp_strategic_urgency"},
                    "needs": ["Discover what Rio footage Becker and K Street hold before Tuesday's FTC deadline"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Scarred by past APA judicial remands where flashy witnesses handed K Street procedural victories.",
                    "whole_life_pressure": "Chair's chief of staff demanding a clean witness roster memo before Wednesday's Senate briefing.",
                    "sensory_perceptions": {"sight": "Four crisp video tiles on her dual DC monitors.", "hearing": "Muffled Constitution Avenue sirens seven floors down.", "touch_and_kinesthetics": "Cool aluminum fountain pen between her fingers.", "smell": "Paper toner and stale breakroom coffee.", "taste": "Dry mint."},
                    "triggered_memories": ["A 2024 telecom rule delayed eighteen months after a lobbyist impeached one panelist."],
                    "emotions": {"surface_emotion": "clinical_civil_service_steel", "hidden_underlying_emotion": "guarded_respect_for_roman_lack_of_spin"},
                    "needs": ["Bulletproof empirical witnesses who cannot be baited by K Street"],
                    "intentions": "Force Roman to choose cleanly by Tuesday without promising protection Washington cannot guarantee.",
                    "internal_monologue": "He didn't ask for a press release or a per diem, which puts him ahead of ninety percent of witnesses. Still, if Halstead has ugly old footage, my whole docket bleeds.",
                },
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Quietly hyper-vigilant about anything that could jeopardize her sole clean Seattle engineering prospect.",
                    "whole_life_pressure": "Debugging Maya's Sunnyvale acoustic firmware before 4 PM while stretching savings.",
                    "sensory_perceptions": {"sight": "Soldering mat, Maya's yellow contract binder, Roman's calm face on screen.", "hearing": "Bench fan hum.", "touch_and_kinesthetics": "Warm ceramic mug.", "smell": "Rosin flux and chai.", "taste": "Spiced tea."},
                    "triggered_memories": ["Alder HR deactivating her badge at noon on March 2 with zero severance."],
                    "emotions": {"surface_emotion": "composed_technical_resolve", "hidden_underlying_emotion": "quiet_strain_over_seattle_prospect"},
                    "needs": ["Testify cleanly without turning into a K Street cable-news caricature"],
                    "intentions": "Hold her ground on verified telemetry while letting Miriam watch the legal flanks.",
                    "internal_monologue": "I already lost Alder and every recruiter on Sand Hill Road. I am not letting some K Street lobbyist erase Judge Takahashi's ruling too.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Treats consumer-protection regulation as an existential threat to his coalition's quarterly retention margins.",
                    "whole_life_pressure": "Landing in Phoenix tonight for Sunday's Western Tech Policy Summit while vetting his opposition reel.",
                    "sensory_perceptions": {"sight": "Final 90-second opposition video cut rendering on his iPad in Dulles lounge.", "hearing": "Boarding chime.", "touch_and_kinesthetics": "Crisp slate wool cuff.", "smell": "Airport lounge espresso.", "taste": "Sparkling water."},
                    "triggered_memories": ["Reading Judge Takahashi's spoliation referral and knowing only a credibility strike can stall May."],
                    "emotions": {"surface_emotion": "polished_beltway_poise", "hidden_underlying_emotion": "calculated_predatory_focus"},
                    "needs": ["Drop the spliced Rio teaser right before weekend news cycles lock"],
                    "intentions": "Approve the 9:00 PM EDT policy-feed drop targeting Roman and Priya.",
                    "internal_monologue": "Never argue with a federal judge's firmware diff when you can put an admitted Vegas seduction hustler on every commissioner's screen instead.",
                    "offscreen_activity": "Approves ICPA's 90-second spliced 2023 Rio opposition reel from Dulles Airport before boarding his flight to Phoenix.",
                },
            ],
        },
        "screenplay_beat": {"script": s194},
        "player_handoff": {
            "active_dilemma": "FTC Deputy Director Diane Okafor sets a hard Tuesday 5 PM EDT declaration cutoff while warning that ICPA lobbyist Grant Halstead is building a credibility attack around Roman's Vegas past.",
            "prompt": "Do you call Tarek Haddad in Austin right now before Monday's $25,000 signing deadline to find out what Rio footage Nolan Becker is actually holding?",
        },
    }
    beats.append((p194, b194))

    # =========================================================================
    # BEAT 195: The Austin Freight Desk
    # (Fri Mar 19, 2027, 2:30 PM MST / 4:30 PM CDT / 5:30 PM EDT / 21:30 UTC)
    # =========================================================================
    p195 = (
        "Two hours and thirty minutes later at Friday, March 19 at 2:30 PM MST (4:30 PM CDT in Austin, 21:30 UTC), I walk outside to the quiet concrete patio behind my Phoenix apartment and dial Tarek Haddad straight at his uncle's Austin freight brokerage before rush hour closes his desk. "
        "Knowing Tarek would laugh and hang up in four seconds flat if I called preaching brotherhood or old favors, I recall his crisp hundred-dollar Carbone bill from Sahara Avenue and put plain unsentimental cards on the line: "
        "\"Save the lecture speech, Tarek, I did not call Austin to ask you to throw away twenty-five grand for my halo. "
        "Nolan Becker stood two feet outside Ray Mendoza's door three hours ago bragging that your Austin release expires Monday at noon, and Washington's Silicon Valley trade lobby just flagged my old twenty twenty-three Rio tapes ahead of May's FTC hearings. "
        "You paid your hundred-dollar Carbone steak bill clean on Sahara Avenue and stayed straight in diesel logistics, so treat me like a grown adult right now: what exact Rio footage did Becker show you on his tablet in Austin yesterday, and what is keeping your pen off his twenty-five-thousand-dollar line until Monday?\""
    )
    s195 = "\n".join([
        "EXT. PHOENIX APARTMENT PATIO - AFTERNOON",
        "",
        "Afternoon glare crosses stucco. Roman stands beside a wrought-iron chair as TAREK HADDAD (V.O.) answers over clattering Austin freight phones.",
        "",
        "ROMAN",
        "Save the lecture speech, Tarek, I did not call Austin to ask you to throw away twenty-five grand for my halo. Nolan Becker stood two feet outside Ray Mendoza's door three hours ago bragging that your Austin release expires Monday at noon, and Washington's Silicon Valley trade lobby just flagged my old twenty twenty-three Rio tapes ahead of May's FTC hearings. You paid your hundred-dollar Carbone steak bill clean on Sahara Avenue and stayed straight in diesel logistics, so treat me like a grown adult right now: what exact Rio footage did Becker show you on his tablet in Austin yesterday, and what is keeping your pen off his twenty-five-thousand-dollar line until Monday? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "phoenix_apartment_patio", "emotional": "stark_federal_precision -> wry_unsentimental_probe"}, "Roman calls Tarek in Austin cleanly without moralizing to trace Becker's Rio footage"),
        "",
        "Tarek lets out a sharp, cynical laugh over diesel-dispatch chatter in Texas.",
        "",
        "TAREK (V.O.)",
        "Look at Saint Roman finally calling Texas after telling me never to look back! First, drop the saintly posture, partner: you got twelve paying chairs, federal lawyers returning your calls, and a magazine girlfriend flying in tonight, while I spent all winter quoting flatbed pallet rates from Laredo to Dallas! Twenty-five grand clears my truck note AND buys my own freight desk, so don't act surprised if my pen hits paper Monday at one o'clock Central! "
        + sc("M", "person_or_agent", "npc_tarek", 50, {"emotional": "candid_mercenary_warning -> prickly_unsentimental_friction", "knowledge_gained": "k_street_lobbyists_also_hunting_2023_rio_tapes_ahead_of_ftc"}, "Tarek pushes back hard on Roman's moral edge while revealing his real financial hunger"),
        "",
        "A chair scrapes in Austin as Tarek shuts a glass office door behind him, dropping his voice a notch.",
        "",
        "TAREK (V.O.)",
        "Now here is the one weird piece that actually made me pause before signing over brisket yesterday, Halek, and it sure as hell didn't come from my closet! Becker played a ninety-second rough clip on his iPad from our October twenty twenty-three Rio hotel bar Q-and-A, studio-clean audio with room tone, right where you joked about how lonely guys chase scarcity faster than honesty! Except he cut off the next thirty seconds where you told the room that trick makes everyone miserable! "
        + sc("M", "person_or_agent", "pc_roman", 50, {"knowledge_gained": "becker_holds_studio_clean_oct_2023_rio_bar_audio_not_from_tarek_deadline_mon_1pm_cdt"}, "Roman learns Becker acquired studio-clean October 2023 Rio audio from a third-party source"),
        "",
        "TAREK (V.O.)",
        "I asked him straight where he got clean Rio board audio since Dante's drive went to Vegas prosecutors in November! Becker just smiled smooth as silk and said Glass House Pictures licensed archival pulls lawfully from a Delaware clearinghouse! And read my contract clock right, Roman: my signing deadline is Monday one p.m. Central, not noon, and unless you show me a real reason his contract burns ME in Texas, I am cashing his check! Don't call back selling me Sunday school.",
        "",
        "The Austin line clicks flatly dead.",
    ])
    b195 = {
        "turn_metadata": {
            "beat_id": 195,
            "scene_title": "The Austin Freight Desk",
            "location_id": "phoenix_apartment_patio",
            "in_world_timestamp": "2027-03-19T21:30:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 2:30 PM MST / 4:30 PM CDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h30m from Beat 194 (2027-03-19T19:00Z -> 21:30Z = Fri Mar 19, 2:30 PM MST / 4:30 PM CDT).",
            "why_cut_here": "Cuts right as Tarek reveals Becker's third-party Delaware clearinghouse Rio footage, corrects his signing clock to Monday 1:00 PM CDT, and hangs up refusing charity or lectures.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to trace Becker's Rio footage without lecturing; Tarek wants $25k to clear his truck note and buy his own Austin freight desk unless signing genuinely endangers him.",
                    "what_if_they_fail": "Tarek signs Monday at 1:00 PM CDT, handing Becker an on-camera co-founder narrative spliced alongside third-party Rio clips.",
                    "why_now": "Tarek's 72-hour Austin signing window runs out Monday at 1:00 PM CDT, right ahead of Roman's Tuesday FTC declaration.",
                },
                "value_charge_flip": "footage_source_certainty: - -> sharp_clue",
                "active_opposition_and_clock": "Tarek's Monday 1:00 PM CDT $25k signing clock + mysterious Delaware clearinghouse licensing studio-clean 2023 Rio audio.",
                "someone_behaves_badly": "Tarek snaps resentfully at Roman's quiet moral stature ('Saint Roman', 'quoting flatbed pallet rates') and hangs up flatly rather than playing loyal sidekick.",
            },
            "core_problem": "IS: Tarek is an unrepentant pragmatist who stayed legally clean yet genuinely needs $25k; appeals to conscience will fail completely. SHOULD: Only concrete self-interest math will ever make Tarek refuse Becker.",
            "pressure_and_dilemma": "Roman has zero cash to match $25k and zero moral claim on Tarek, yet Becker already holds third-party studio-clean 2023 Rio board audio spliced out of context.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Tarek jabs at Roman's 'magazine girlfriend'; Roman keeps Hannah's real schedule private."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Third-party Rio clip directly threatens Roman's Tuesday FTC declaration."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Fires live in Austin as Tarek confirms Monday 1 PM CDT signing clock and Becker's Delaware clearinghouse Rio footage."},
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Becker offered $25k expiring Monday 1 PM CDT", "Becker showed a spliced Oct 2023 Rio hotel-bar clip licensed via a Delaware clearinghouse", "K Street lobbyists are also eyeing 2023 Rio tapes"],
                    "falsely_believes": ["Signing Becker's standard release carries zero personal legal risk in Texas as long as he tells his own Vegas memories"],
                    "hides": ["Genuine unease at how cleanly Becker chopped off the second half of Roman's October 2023 sentence"],
                    "must_not_know": ["About Hannah landing at Sky Harbor in three hours or Clark County Bankruptcy Docket 26-BK-11408"],
                    "nested_tom": ["Tarek thinks Roman has no leverage left in Austin except guilt, which Tarek refuses to buy."],
                },
            },
            "cause_and_effect": "Nolan Becker claimed he met Tarek in Austin in Beat 193 -> Because Roman confronts Tarek unsentimentally about the $25k release, Tarek exposes that Becker already acquired studio-clean Oct 2023 Rio audio from a Delaware clearinghouse and cut off the second half of Roman's sentence -> Sets up the exact acoustic forensics link when K Street drops its reel tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Dramatically tears up the $25,000 check out of sudden brotherly loyalty.",
                    "original_chosen_reaction": "Stays prickly, mercenary, and completely grounded in his Laredo-to-Dallas freight grind, demanding concrete self-interest proof before Monday 1 PM CDT.",
                    "new_light_reframe": "Preserves Tarek's Season 1 Beat 59 voice and forces Roman to solve Austin with real contract intelligence rather than sentimental speeches.",
                    "voice_fingerprint_check": "Unmistakable Tarek Haddad ('flatbed pallet rates from Laredo to Dallas', 'Saint Roman', 'Don't call back selling me Sunday school').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Filing away Tarek's exact words ('unless his contract burns ME in Texas') as the sole rational lock.",
                    "whole_life_pressure": "Driving to Sky Harbor Terminal 4 in two hours to pick up Hannah for March 19-25 week.",
                    "sensory_perceptions": {
                        "sight": "Dry stucco courtyard, heat shimmer over parking asphalt.",
                        "hearing": "Austin click-off, distant lawn trimmer.",
                        "touch_and_kinesthetics": "Warm phone casing against his ear.",
                        "smell": "Creosote and dry desert wind.",
                        "taste": "Dry afternoon heat.",
                    },
                    "triggered_memories": ["Beat 59 Sahara Avenue coffee counter where Tarek flicked a crisp $100 bill onto Formica."],
                    "emotions": {"surface_emotion": "wry_unsentimental_probe", "hidden_underlying_emotion": "focused_curiosity_about_delaware_clearinghouse"},
                    "needs": ["Identify the Delaware clearinghouse and see if Becker's release exposes Tarek personally"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Resents working an ordinary freight desk while Roman's modest studio became national news.",
                    "whole_life_pressure": "Three late Laredo flatbed manifests waiting on his desk before 5 PM CDT.",
                    "sensory_perceptions": {"sight": "Glass House Pictures 14-page release sitting under his coffee mug.", "hearing": "Dispatch headset buzzing.", "touch_and_kinesthetics": "Stiff swivel chair.", "smell": "Brisket leftovers and toner.", "taste": "Warm Dr Pepper."},
                    "triggered_memories": ["October 2023 Rio bar Q-and-A when Roman actually meant the second half of that sentence."],
                    "emotions": {"surface_emotion": "prickly_unsentimental_friction", "hidden_underlying_emotion": "quiet_suspicion_of_hollywood_fine_print"},
                    "needs": ["Pay off his truck and buy his own brokerage desk without getting burned"],
                    "intentions": "Read the release over the weekend and sign Monday at 1 PM CDT unless someone proves real legal blowback.",
                    "internal_monologue": "Twenty-five grand is real money in Texas, not coffee-shop philosophy. Still, I haven't read past page five of Becker's fine print yet.",
                    "offscreen_activity": "Tosses the 14-page Glass House Pictures release into his backpack before driving home through Austin traffic.",
                },
            ],
        },
        "screenplay_beat": {"script": s195},
        "player_handoff": {
            "active_dilemma": "Tarek intends to sign Becker's $25,000 Austin release Monday at 1:00 PM CDT unless it exposes him personally, and Becker already holds spliced Oct 2023 Rio board audio from a mysterious Delaware clearinghouse.",
            "prompt": "Pick Hannah up from Sky Harbor for your circled March 19-25 Phoenix week as Washington's Friday evening news cycle breaks.",
        },
    }
    beats.append((p195, b195))

    # =========================================================================
    # BEAT 196: The Spliced Rio Reel (PLANTS trg_s4_kstreet_rio_clip_smear)
    # (Fri Mar 19, 2027, 6:10 PM MST / 9:10 PM EDT / 2027-03-20T01:10:00Z)
    # =========================================================================
    p196 = (
        "Three hours and forty minutes later at Friday, March 19 at 6:10 PM MST (9:10 PM EDT, Saturday 01:10 UTC), desert twilight cools my plain Phoenix kitchen thirty minutes after I picked Hannah Cole up outside Sky Harbor Terminal Four for our circled March nineteenth through twenty-fifth week. "
        "Her canvas tote rests beside our black-inked wall calendar and a clean printed copy of her logged Arthur Glick travel disclosure sheet, honoring our bi-coastal firewall to the millimeter while two mugs of hot mint tea steam across the oak. "
        "Before we even sit down, both of our phones light up simultaneously with an alert from Dennis in San Jose and a breaking Washington policy wire carrying a ninety-second video teaser dropped at nine p.m. Eastern by Grant Halstead's Interactive Consumer Platform Alliance. "
        "Keeping my voice utterly flat so zero private legal strategy crosses her reporting wall, I turn my phone screen face-up toward the kitchen lamp so we both read strictly the public wire headline: "
        "\"Happy March nineteenth, Hannah, and notice our phones couldn't even give us thirty quiet minutes off the Sky Harbor ramp. "
        "Strictly on public wire record, zero private counsel talk crossing your desk: Grant Halstead's Silicon Valley trade lobby just dropped a ninety-second video teaser on Washington policy feeds splicing my October twenty twenty-three Rio bar Q-and-A, paired with a formal Section Eighteen letter demanding the FTC strike both me and Priya Subramanian from May's witness list. "
        "Play strictly the public wire link on your own phone right now, tell me straight what K Street just cut out of that sentence, and tell me whether Claire Bennett already has a second problem sitting on West Twenty-Third Street.\""
    )
    s196 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - DUSK",
        "",
        "Dusk light crosses plain oak beside Hannah's canvas tote and Arthur Glick's logged sheet. HANNAH plays the public ICPA video clip on her phone.",
        "",
        "ROMAN",
        "Happy March nineteenth, Hannah, and notice our phones couldn't even give us thirty quiet minutes off the Sky Harbor ramp. Strictly on public wire record, zero private counsel talk crossing your desk: Grant Halstead's Silicon Valley trade lobby just dropped a ninety-second video teaser on Washington policy feeds splicing my October twenty twenty-three Rio bar Q-and-A, paired with a formal Section Eighteen letter demanding the FTC strike both me and Priya Subramanian from May's witness list. Play strictly the public wire link on your own phone right now, tell me straight what K Street just cut out of that sentence, and tell me whether Claire Bennett already has a second problem sitting on West Twenty-Third Street. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "wry_unsentimental_probe -> taut_razor_focus"}, "Roman confronts ICPA's viral 90-second spliced Rio clip cleanly beside Hannah"),
        "",
        "From Hannah's speaker, Roman's younger 2023 voice rings out crisp over faint hotel-bar glass clinks.",
        "",
        "ARCHIVE ROMAN (V.O.)",
        "Every lonely guy in this room chases manufactured scarcity faster than honesty, gentlemen! Build the loop right, control the reward clock, and nobody walks away from your table!",
        "",
        "Hannah pauses the video sharply, scanning the formal ICPA PDF attached beneath the Washington wire.",
        "",
        "HANNAH",
        "Jesus, Halek, listen to that clean studio room tone; that isn't somebody's grainy phone bootleg from the Rio bar! Grant Halstead chopped off the exact half of your sentence where you told the room that trick ruins lives, spliced it straight over clips of Alder's retention slides, and filed a formal Section Eighteen disqualification motion claiming an admitted seduction hustler and a biased fired engineer are rigging federal rulemaking! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "roman_phoenix_apartment_kitchen", "emotional": "focused_pre_flight_calm -> sharp_investigative_alarm", "knowledge_gained": "icpa_dropped_spliced_90s_oct_2023_rio_clip_and_section_18_disqualification_motion"}, "Hannah recognizes the studio-clean splice and formal Section 18 disqualification attack")
        + " "
        + sc("N", "rule_or_effect", "trg_s4_kstreet_rio_clip_smear", 75, {"name": "The Spliced Rio Opposition Dossier", "activation_status": "active", "condition": "ICPA Senior Policy Counsel Grant Halstead drops a studio-clean 90-second spliced Oct 2023 Rio clip onto Washington policy feeds paired with a formal Section 18 FTC disqualification filing attacking both Roman's credibility and Priya Subramanian's technical neutrality ahead of Tuesday's witness declaration deadline.", "exceptions": ["Cannot invalidate sworn federal orders (Judge Takahashi's v2.4.1 spoliation ruling or Justice Lin's countersigned Schedule D)", "Loses procedural bite if Roman places complete unedited Rio admissions and forensic splice proof cleanly onto the public FTC record"], "hard_invariants": ["Roman never lies, alters, or buys back his 2023-2024 Rio past to appear respectable", "Priya Subramanian's 18 U.S.C. 1833(b) federal immunity cannot be retroactively erased by K Street PR"], "intensity_driver": "90s_spliced_rio_clip_live_on_dc_feeds_plus_section_18_motion_filed", "cooldown_or_timer_hours": 96.0}, "Grant Halstead plants Season 4's K Street Rio clip smear trigger colliding with FTC rulemaking", trigger_id="trg_s4_kstreet_rio_clip_smear", targets=["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "DENNIS (TEXT)",
        "Roman! Maya and I pulled the audio stream off Halstead's ICPA video. That 90-second clip has 44.1 kHz mixing-board room tone AND a hard 18-millisecond splice cut at 0:41! Call Sunnyvale tomorrow after your Saturday workshop; Priya and Maya are running full phase analysis tonight.",
        "",
        "Hannah lowers her phone onto the oak beside her Arthur Glick sheet, her gaze suddenly grave.",
        "",
        "HANNAH",
        "And to answer your second question strictly within our firewall, Roman: yes, West Twenty-Third Street has a live headache. Nolan Becker didn't email Claire's newsroom; he went straight over Claire's head to our corporate holding company's business chief pitching a big licensing partnership on my reporting! Claire set a formal recorded ethics bridge for tomorrow afternoon, so keep your notebook shut tonight and let's figure out how we survive five days in Phoenix without setting our own wall on fire.",
    ])
    b196 = {
        "turn_metadata": {
            "beat_id": 196,
            "scene_title": "The Spliced Rio Reel",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-20T01:10:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 6:10 PM MST / 9:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h40m from Beat 195 (2027-03-19T21:30Z -> 2027-03-20T01:10Z = Fri Mar 19, 6:10 PM MST / 9:10 PM EDT).",
            "why_cut_here": "Cuts right as Grant Halstead's spliced 90-second Rio clip plants `trg_s4_kstreet_rio_clip_smear`, Dennis spots the 44.1 kHz studio splice, and Hannah confirms Nolan Becker bypassed Claire to pitch Pacific Monthly's corporate parent.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Halstead wants the viral Rio clip to force Roman and Priya off the FTC panel; Roman and Hannah want to keep their firewall unbroken while both Washington and corporate media close in.",
                    "what_if_they_fail": "The spliced clip poisons Roman's Saturday twelve-chair room, scares off Priya's Seattle offer, and pressures Claire's corporate parent into licensing Hannah's reporting to Becker.",
                    "why_now": "Halstead timed the 9:00 PM EDT drop for Friday night policy feeds right as Hannah lands for March 19-25 week.",
                },
                "value_charge_flip": "reunion_warmth: + -> besieged",
                "active_opposition_and_clock": "ICPA's viral 90-second spliced Rio video + formal Section 18 disqualification motion + Claire's Saturday recorded ethics bridge.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The exact studio-clean October 2023 Rio audio Tarek saw on Becker's iPad in Austin just appeared in Grant Halstead's K Street opposition reel! SHOULD: Hollywood documentaries and Washington trade lobbies aren't supposed to share identical spliced footage.",
            "pressure_and_dilemma": "Roman cannot spill Tarek's private Austin conversation into Hannah's newsroom notebook without violating `trg_s2_bicoastal_firewall_pact`, even as both threats visibly converge.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Fires live on Hannah's arrival in Phoenix as both stay strictly on public wire facts while Claire schedules Saturday's recorded ethics bridge."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Collides directly with newly planted `trg_s4_kstreet_rio_clip_smear` via ICPA's formal Section 18 disqualification motion."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker bypasses Claire directly to Pacific Monthly's corporate holding board while Dennis detects 44.1 kHz Rio audio matching Tarek's Austin description."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Planted live via inline state_change as ICPA drops the spliced 90-second Rio clip onto Washington feeds."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["ICPA dropped a studio-clean 90s spliced Oct 2023 Rio clip and filed a Section 18 motion", "Nolan Becker went over Claire's head to Pacific Monthly's corporate holding board", "Claire scheduled a recorded ethics bridge for Saturday afternoon"],
                    "falsely_believes": ["Halstead obtained the Rio clip purely through Vegas opposition researchers unconnected to Becker"],
                    "hides": ["Sharp exhaustion that their March 19 Phoenix week got ambushed thirty minutes after landing"],
                    "must_not_know": ["What Tarek privately told Roman on the phone from Austin about seeing that same clip on Becker's iPad"],
                    "nested_tom": ["Hannah knows Roman noticed the studio room tone instantly and is deliberately keeping his private legal hunches outside her notebook."],
                },
                "npc_dennis": {
                    "knows": ["ICPA's 90-second video contains 44.1 kHz mixing-board room tone and an 18ms splice cut at 0:41"],
                    "falsely_believes": ["The room tone probably came from old Biscayne/Rio files leaked during Season 2"],
                    "hides": ["Fierce loyalty stepping straight back into forensic armor for Roman and Priya"],
                    "must_not_know": ["About Nolan Becker showing the exact same cut to Tarek in Austin yesterday"],
                    "nested_tom": ["Dennis knows Maya and Priya will isolate the exact audio provenance before Saturday afternoon."],
                },
            },
            "cause_and_effect": "Grant Halstead approved the 9:00 PM EDT opposition drop -> Because the 90-second spliced Rio clip hits policy feeds right as Hannah arrives and Dennis flags its 44.1 kHz studio room tone, Roman sees the exact match to Tarek's Austin warning -> Saturday morning's twelve-chair workshop and Sunnyvale's forensic lab become immediate battlegrounds.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Breaks her own firewall immediately to plot a joint counter-article with Roman.",
                    "original_chosen_reaction": "Diagnoses the studio-clean audio splice clinically, discloses only the institutional fact of Becker's parent-company pitch within firewall bounds, and protects both their week and her desk.",
                    "new_light_reframe": "Shows two seasoned adults navigating a real institutional vise with zero melodrama.",
                    "voice_fingerprint_check": "Crisp investigative journalist voice ('studio room tone', 'went straight over Claire's head', 'without setting our own wall on fire').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant pattern recognition links Becker's Austin tablet clip to Halstead's K Street video via Dennis's 44.1 kHz text.",
                    "whole_life_pressure": "Saturday 9:30 AM twelve-chair workshop where every student will have seen Halstead's clip overnight.",
                    "sensory_perceptions": {
                        "sight": "Hannah's logged Arthur Glick sheet beside two mint tea mugs, Dennis's text glowing on screen.",
                        "hearing": "His own younger 2023 voice booming off Hannah's phone speaker.",
                        "touch_and_kinesthetics": "Ringless left hand resting steady against oak.",
                        "smell": "Steeped peppermint and cool desert evening through the screen door.",
                        "taste": "Hot mint tea.",
                    },
                    "triggered_memories": ["Beat 13 owning March 2024 on Hannah's glowing silver recorder; Beat 65 Evan playing cloned Rio audio inside Ray's roastery."],
                    "emotions": {"surface_emotion": "taut_razor_focus", "hidden_underlying_emotion": "cold_distaste_hearing_his_old_voice_weaponized_again"},
                    "needs": ["Face Saturday's twelve chairs transparently and verify the 44.1 kHz provenance in Sunnyvale"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fighting the sudden urge to resent how every Season 1 Vegas ghost still reaches her Manhattan desk.",
                    "whole_life_pressure": "Jet lag from LGA flight; Claire's Saturday recorded ethics bridge over Becker's parent-company pitch.",
                    "sensory_perceptions": {
                        "sight": "Roman's composed face beside his untouched ringless left hand.",
                        "hearing": "Pause click on the ICPA video, distant Phoenix traffic.",
                        "touch_and_kinesthetics": "Warm ceramic mug warming flight-chilled fingers.",
                        "smell": "Mint tea and desert dusk.",
                        "taste": "Dry airplane fatigue.",
                    },
                    "triggered_memories": ["Beat 192 walnut bar napkin 'Phoenix, Mar 19. No cameras in the room.'"],
                    "emotions": {"surface_emotion": "sharp_investigative_alarm", "hidden_underlying_emotion": "protective_fatigue_for_their_rare_week"},
                    "needs": ["Keep the firewall spotless tonight while preparing for Claire's Saturday call"],
                    "intentions": "Stay honest within boundaries and refuse to let K Street or Becker steal Friday night.",
                    "internal_monologue": "Thirty minutes off the plane and both K Street and our corporate publisher are already knocking on the glass. I am not letting either of them breach this wall.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic engineering pride ignited by spotting the 18ms splice cut immediately.",
                    "whole_life_pressure": "Running acoustic phase analysis alongside Priya while finishing April Sunnyvale retainer code.",
                    "sensory_perceptions": {"sight": "Dual spectrograms glowing green in Sunnyvale.", "hearing": "Priya clicking through FFT bins.", "touch_and_kinesthetics": "Cool aluminum desk.", "smell": "Solder and coffee.", "taste": "Dark chocolate."},
                    "triggered_memories": ["Catching SignalLoom's v2.4.1 wipe at 11:52 PM in Season 3."],
                    "emotions": {"surface_emotion": "sharp_forensic_focus", "hidden_underlying_emotion": "fierce_solidarity_with_priya_and_roman"},
                    "needs": ["Match the 44.1 kHz room-tone floor before Saturday afternoon"],
                    "intentions": "Isolate the exact audio provenance signature with Priya overnight.",
                    "internal_monologue": "Eighteen milliseconds of sloppy crossfade on a 44.1 kilohertz board feed. Let's see whose mixing console recorded that room.",
                    "offscreen_activity": "Runs full spectral phase and room-tone analysis on Halstead's 90-second video alongside Priya and Dennis in Sunnyvale.",
                },
            ],
        },
        "screenplay_beat": {"script": s196},
        "player_handoff": {
            "active_dilemma": "ICPA's viral spliced 2023 Rio clip just triggered `trg_s4_kstreet_rio_clip_smear`, Dennis caught an 18ms studio-board splice, and Nolan Becker went over Claire's head to Pacific Monthly's corporate parent.",
            "prompt": "Walk into Saturday morning's twelve-chair workshop in Scottsdale where your students have already watched Halstead's clip overnight.",
        },
    }
    beats.append((p196, b196))

    return beats


def _build_beats_197_200() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 197: Twelve Chairs in Broad Daylight
    # (Sat Mar 20, 2027, 9:30 AM MST / 12:30 PM EDT / 16:30 UTC - Ray's Roastery)
    # =========================================================================
    p197 = (
        "Fifteen hours and twenty minutes later at Saturday, March 20, 2027 at 9:30 AM MST (12:30 PM EDT, 16:30 UTC), crisp desert morning sun fills Ray Mendoza's Scottsdale roastery as twelve paid men settle onto folding steel chairs, including Kyle, Evan Prieto, Marcus beside the blank whiteboard, and Walter (thirty-nine, a Phoenix civil engineer attending his second session) staring down at Grant Halstead's viral ninety-second Rio clip glowing on his phone while Ray watches a matte-gray production van parked strictly across the alley street on public asphalt. "
        "Before Walter even finishes lifting his thumb off play, I set two hundred seventy-five dollars in plain cash cleanly onto the cedar counter right beside my ringless left hand, echoing the morning in Las Vegas I slid Gavin's four-thousand-dollar cashier's check across the glass, and address all twelve chairs without a trace of spin: "
        "\"Turn the volume up, Walter, do not hide your screen under your knee. "
        "Every word you just heard in that forty-second burst came out of my own mouth inside a Las Vegas hotel bar in October twenty twenty-three, not an AI clone and not an actor. "
        "What Washington's tech lobby chopped off at the forty-one-second splice mark is the second half of my sentence telling that room that running scarcity games leaves everybody lonely, which is why I shut that business down in October and sat beside twelve honest chairs here. "
        "Two hundred seventy-five dollars is sitting flat on Ray's cedar counter right now: if seeing who I used to be makes you think this room is a hustle, take your refund cleanly with zero hard feelings before we start, or set your phone face-down and let us do real work.\""
    )
    s197 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Sun warms twelve folding chairs. WALTER, 39, holds his phone as Roman lays $275 cash on cedar beside KYLE, EVAN PRIETO, MARCUS, and RAY MENDOZA.",
        "",
        "ROMAN",
        "Turn the volume up, Walter, do not hide your screen under your knee. Every word you just heard in that forty-second burst came out of my own mouth inside a Las Vegas hotel bar in October twenty twenty-three, not an AI clone and not an actor. What Washington's tech lobby chopped off at the forty-one-second splice mark is the second half of my sentence telling that room that running scarcity games leaves everybody lonely, which is why I shut that business down in October and sat beside twelve honest chairs here. Two hundred seventy-five dollars is sitting flat on Ray's cedar counter right now: if seeing who I used to be makes you think this room is a hustle, take your refund cleanly with zero hard feelings before we start, or set your phone face-down and let us do real work. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "taut_razor_focus -> calm_unperformed_candor"}, "Roman owns his 2023 Rio audio flatly before twelve chairs and offers an unconditional $275 refund"),
        "",
        "Walter studies the cash on cedar, then looks squarely at Roman with blunt civil-engineer skepticism.",
        "",
        "WALTER",
        "Hold on, Roman, I am not asking for a speech about your redemption arc, and I didn't pay two seventy-five to sit inside somebody's Washington political fight either! My sister sent me that lobbyist clip at seven a.m. asking if I joined a pickup cult! If you actually go testify in D.C. next month, tell me straight whether our names or faces end up on some streaming camera van parked across Ray's alley!",
        "",
        "Kyle leans slightly forward on his metal chair, speaking quietly without raising his voice.",
        "",
        "KYLE",
        "I am still waiting on Arizona's sixty-to-ninety-day restitution check from a real fourteen-hundred-dollar wellness hustle five blocks north of here, Walter. Three weeks ago a Hollywood producer offered Roman forty grand to stick cameras in this exact room, and Roman slammed the door in two sentences. Nobody writes your last name on a whiteboard here, and nobody sells your chair.",
        "",
        "RAY MENDOZA",
        "And that gray van across the alley is sitting on public asphalt because Nolan Becker knows I'll call Scottsdale patrol the second a shoe touches my gravel! Nobody films inside my coffee shop, Walter. Period. "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 25, {"activation_status": "firing", "intensity_level": "becker_van_hovering_on_public_alley_asphalt_outside_roastery"}, "Becker's production van hovers on public asphalt outside Ray's roastery", trigger_id="trg_s4_documentary_spotlight_temptation"),
        "",
        "Walter lets out a dry breath, clicks his phone dark, and slides it face-down into his jacket pocket without touching the cash.",
        "",
        "WALTER",
        "Keep the two seventy-five on your counter, Roman; I actually hated how loud that lobbyist clip sounded anyway. Just keep those cameras across the asphalt and teach me how to get through a Tuesday dinner without rehearsing three backup topics in my head.",
        "",
        "MARCUS",
        "Welcome back to twelve honest chairs, Walter. Everyone put your notebooks away; let's run the room clean.",
    ])
    b197 = {
        "turn_metadata": {
            "beat_id": 197,
            "scene_title": "Twelve Chairs in Broad Daylight",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-20T16:30:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 9:30 AM MST / 12:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 20 minutes",
            "calendar_check": "Advances monotonically +15h20m from Beat 196 (2027-03-20T01:10Z -> 16:30Z = Sat Mar 20, 9:30 AM MST / 12:30 PM EDT).",
            "why_cut_here": "Cuts right as skeptical civil engineer Walter pockets his phone, refuses the refund, and commits to twelve honest chairs while Becker's van stays pinned across public asphalt.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Walter wants proof he isn't sitting inside a pickup cult or streaming TV ambush; Roman wants honest student consent without spin.",
                    "what_if_they_fail": "Halstead's viral Rio clip and Becker's alley van fracture trust inside the twelve-chair studio itself.",
                    "why_now": "Saturday morning workshop convenes twelve hours after Halstead's viral Friday night drop.",
                },
                "value_charge_flip": "studio_trust: shaken -> earned_firmer",
                "active_opposition_and_clock": "ICPA's viral spliced clip circulating to students' families + Nolan Becker's production van loitering across Ray's alley asphalt.",
                "someone_behaves_badly": "Walter challenges Roman bluntly in front of the entire circle, refusing smooth redemption rhetoric.",
            },
            "core_problem": "IS: K Street's clip and Becker's van bleed directly into the quiet refuge of Ray's roastery. SHOULD: Radical transparency and zero cameras protect ordinary adult dignity without spectacle.",
            "pressure_and_dilemma": "Roman risks losing paying students and his modest $4,620 cushion by placing $275 cash upfront, yet spinning the clip would instantly betray everything the twelve chairs stand for.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah stays cleanly off-site ahead of Claire's afternoon recorded ethics bridge."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Walter directly questions whether Roman's DC testimony will drag students onto television."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's gray production van sits across the public alley asphalt; Ray enforces the hard no-camera invariant."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead's viral 90-second clip reaches Walter via his sister overnight, forcing Roman to own 2023 straight without hedging."},
            ],
            "who_knows_what": {
                "npc_kyle": {
                    "knows": ["Roman rejected $40k from Becker to keep cameras out of the studio", "His own Arizona restitution check is realistically 60-90 days out"],
                    "falsely_believes": ["Keeping the van across the alley stops Becker from filming anything useful in Scottsdale"],
                    "hides": ["Quiet pride standing up calmly for the room the way Gavin taught him"],
                    "must_not_know": ["About Hannah's corporate licensing pressure on West 23rd Street"],
                    "nested_tom": ["Kyle knows Roman's unconditional refund offer proves to Walter this room is nothing like Meridian."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Becker's gray production van is sitting strictly on public asphalt across the alley"],
                    "falsely_believes": ["Local trespass boundaries are enough to keep Becker's lenses from hurting Roman"],
                    "hides": ["Irritation checking the alley glass every ten minutes"],
                    "must_not_know": ["That Becker is already pitching Pacific Monthly's corporate holding board"],
                    "nested_tom": ["Ray knows Walter respected the straight refund offer more than any slick defense."],
                },
            },
            "cause_and_effect": "Halstead's spliced Rio clip went viral overnight -> Because Walter confronts Roman live in front of twelve chairs while Becker's van watches across the alley, Roman owns 2023 flatly and puts $275 cash on the cedar counter (echoing Beat 13 Gavin's refund) -> Twelve chairs stay intact and Roman moves immediately to Sunnyvale's forensic lab results.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Gives a tearful testimonial praising Roman as his savior.",
                    "original_chosen_reaction": "Gives three unsentimental practical facts: his slow 60-90 day state refund, Roman slamming the door on $40k, and zero last names on the whiteboard.",
                    "new_light_reframe": "Shows genuine adult parity and honors Kyle's grounded Scottsdale voice.",
                    "voice_fingerprint_check": "Plain working-man Arizona cadence ('still waiting on Arizona's sixty-to-ninety-day restitution check', 'nobody sells your chair').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant echo of Beat 13 placing Gavin's check on glass; refusing to flinch dissolves defensive posture across the room.",
                    "whole_life_pressure": "Sunnyvale acoustic forensics call at 1:15 PM; Claire's recorded ethics bridge at 4:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Crisp $275 bills flat on cedar, Walter clicking his phone dark, gray van roof across the alley.",
                        "hearing": "Soft scrape of metal chairs settling back into circle.",
                        "touch_and_kinesthetics": "Warm sunlit concrete beneath his boots.",
                        "smell": "Guatemalan roast and clean whiteboard marker.",
                        "taste": "Black drip coffee.",
                    },
                    "triggered_memories": ["Beat 13 Gavin sliding his signed $4,000 refund receipt across penthouse glass."],
                    "emotions": {"surface_emotion": "calm_unperformed_candor", "hidden_underlying_emotion": "quiet_gratitude_for_kyle_and_ray"},
                    "needs": ["Run a clean, grounded Saturday workshop then inspect Maya and Priya's audio forensics"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kyle",
                    "entity_type": "human",
                    "unconscious_effects": "Protective instinct for the first room that never treated his wallet as leverage.",
                    "whole_life_pressure": "Afternoon freight pickup run down in Mesa at 2:00 PM.",
                    "sensory_perceptions": {"sight": "Walter's skeptical eyebrows easing, Roman's ringless left hand beside the bills.", "hearing": "Espresso grinder humming softly.", "touch_and_kinesthetics": "Cool folding steel rail under his hands.", "smell": "Roasted beans.", "taste": "Warm drip coffee."},
                    "triggered_memories": ["Signing Meridian's $10k NDA at 5:55 AM and waiting for Arizona AG to void it cleanly."],
                    "emotions": {"surface_emotion": "grounded_unbought_pride", "hidden_underlying_emotion": "steady_brotherhood_without_dependence"},
                    "needs": ["Keep twelve chairs honest and free of television lenses"],
                    "intentions": "Speak plain facts to Walter and get back to real work.",
                    "internal_monologue": "Guy deserves a straight answer after watching that ugly lobbyist clip. Telling him Roman walked away from forty grand says everything.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Fascinated by Roman refusing to walk out and yell at the van.",
                    "whole_life_pressure": "Checking Manhattan legal emails awaiting Pacific Monthly's board feedback.",
                    "sensory_perceptions": {"sight": "Roastery brick alley through tinted van glass.", "hearing": "Air conditioning hum.", "touch_and_kinesthetics": "Cool iPad bezel.", "smell": "Rental van upholstery.", "taste": "Iced americano."},
                    "triggered_memories": ["Roman calmly saying 'zero cameras' on the curb yesterday."],
                    "emotions": {"surface_emotion": "patient_observational_calm", "hidden_underlying_emotion": "mounting_impatience_with_tarek_and_manhattan"},
                    "needs": ["Capture legal public-street establishing shots without triggering police trespass"],
                    "intentions": "Grab five minutes of empty public-sidewalk B-roll and head to his Scottsdale hotel to prepare Manhattan's licensing terms.",
                    "internal_monologue": "Not one guy came out swinging at the van. Fine. Let's see how calm Roman stays once West Twenty-Third's parent company signs our term sheet.",
                    "offscreen_activity": "Wraps legal public-asphalt establishing shots outside the alley and emails his 48-hour licensing term sheet draft to Pacific Monthly's corporate holding chief.",
                },
            ],
        },
        "screenplay_beat": {"script": s197},
        "player_handoff": {
            "active_dilemma": "Twelve chairs held cleanly in daylight despite Halstead's viral clip and Becker's van across the alley; now Sunnyvale's forensic lab has finished analyzing the 44.1 kHz Rio audio splice.",
            "prompt": "Connect with Dennis, Maya, and Priya in Sunnyvale to uncover where K Street and Nolan Becker got that exact Rio mixing-board audio.",
        },
    }
    beats.append((p197, b197))

    # =========================================================================
    # BEAT 198: The Splice Artifact in Sunnyvale
    # (Sat Mar 20, 2027, 1:15 PM MST / 1:15 PM PDT / 4:15 PM EDT / 20:15 UTC)
    # =========================================================================
    p198 = (
        "Three hours and forty-five minutes later at Saturday, March 20 at 1:15 PM MST (1:15 PM PDT in Sunnyvale, 4:15 PM EDT in New York, 20:15 UTC), after wrapping our Saturday workshop cleanly with every chair intact, I sit at Ray's quiet back cedar table and open a video bridge straight into Maya's Sunnyvale acoustics lab where Dennis, Maya, and Priya Subramanian lean over dual spectrum monitors beside Priya's part-time embedded-signal bench. "
        "Before Maya zooms in on the eighteen-millisecond splice artifact at zero-forty-one, I put my Austin discovery cleanly on the table alongside our public-record rule: "
        "\"Twelve chairs stayed solid this morning even after Walter's sister texted him Halstead's Rio clip, so thank you all for staying sharp. "
        "Here is the piece that connects yesterday's dots before you show me your spectrograms: Tarek told me from Austin that Nolan Becker played him the exact same October twenty twenty-three Rio bar cut with studio-clean room tone, claiming Glass House Pictures licensed archival pulls lawfully from a Delaware clearinghouse. "
        "Give me the exact forensic readout on Halstead's video, Maya and Dennis, and Priya, do not sugarcoat it: what did ICPA's Section Eighteen motion just cost you in California or Washington?\""
    )
    s198 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "Afternoon light slants over stacked chairs. On Roman's laptop from Sunnyvale's lab: MAYA, DENNIS, and PRIYA SUBRAMANIAN flank dual green spectral waveforms.",
        "",
        "ROMAN",
        "Twelve chairs stayed solid this morning even after Walter's sister texted him Halstead's Rio clip, so thank you all for staying sharp. Here is the piece that connects yesterday's dots before you show me your spectrograms: Tarek told me from Austin that Nolan Becker played him the exact same October twenty twenty-three Rio bar cut with studio-clean room tone, claiming Glass House Pictures licensed archival pulls lawfully from a Delaware clearinghouse. Give me the exact forensic readout on Halstead's video, Maya and Dennis, and Priya, do not sugarcoat it: what did ICPA's Section Eighteen motion just cost you in California or Washington? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "calm_unperformed_candor -> sharp_forensic_alertness"}, "Roman links Tarek's Austin clearinghouse clue with Sunnyvale's audio analysis"),
        "",
        "Maya taps two overlaid yellow frequency spikes on her screen, triumphant and sharp.",
        "",
        "MAYA (ON SCREEN)",
        "That explains why my sixty-hertz hum match felt impossible last night, Roman! Look at the noise floor on Grant Halstead's ninety-second K Street video: forty-four point one kilohertz mono mixing-board capture with a distinctive six-hundred-eighty-hertz Rio ballroom ballast notch AND an exact eighteen-millisecond linear crossfade splice at zero-forty-one! That wasn't scraped off social media! Both Nolan Becker's streaming production house AND Grant Halstead's K Street trade lobby pulled identical master timecodes from the exact same Las Vegas audio-visual liquidator! "
        + sc("M", "person_or_agent", "npc_maya", 50, {"emotional": "sharp_forensic_focus -> electric_engineering_proof", "knowledge_gained": "icpa_video_and_becker_clip_share_identical_44_1khz_rio_board_master_and_18ms_splice"}, "Maya proves K Street's clip and Becker's footage share identical 44.1 kHz master board provenance"),
        "",
        "DENNIS (ON SCREEN)",
        "And here is the cleaner catch, Roman: because we have the exact eighteen-millisecond splice boundary and ballroom ballast hum phase jump, any independent audio engineer can verify in ninety seconds flat that Halstead artificially glued sentence one straight onto sentence three to invert your meaning! If Valeria or Miriam can pull public Clark County bankruptcy records for whoever liquidated the old Rio AV contractor, we can pin both Halstead and Becker to the exact broker in broad daylight! "
        + sc("W", "object", "obj_rio_splice_forensic_report", 50, {"spatial_location": "sunnyvale_lab_and_roman_laptop", "functional_or_digital_state": "signed_44_1khz_phase_audit_proving_18ms_splice_at_041_and_shared_rio_master_provenance"}, "Maya and Dennis generate a verifiable 44.1 kHz forensic splice report"),
        "",
        "Priya sets her soldering iron down gently, her expression stripped of all illusion.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Now hear the ugly cost side, Roman, because nobody should pretend K Street shoots blanks. Ten minutes ago the engineering VP at that clean Seattle acoustics startup, the only firm outside Sand Hill Road that didn't ghost my resume after Alder fired me, emailed to pause my final panel interview! Their general counsel read Grant Halstead's Section Eighteen filing calling me a 'coordinated media activist' and panicked over potential federal subpoena drag! "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 50, {"emotional": "composed_technical_resolve -> bruised_unblinking_grit", "knowledge_gained": "seattle_startup_paused_final_interview_over_icpa_section_18_activist_smear"}, "ICPA's smear stalls Priya's sole clean Seattle engineering prospect"),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Maya's part-time Sunnyvale check keeps my groceries paid, so I am not folding on Tuesday's FTC declaration. Just tell Diane Okafor we aren't fighting polite policy scholars; Halstead is trying to starve whistleblowers quietly out of the industry.",
    ])
    b198 = {
        "turn_metadata": {
            "beat_id": 198,
            "scene_title": "The Splice Artifact in Sunnyvale",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-20T20:15:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 1:15 PM MST / 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 197 (2027-03-20T16:30Z -> 20:15Z = Sat Mar 20, 1:15 PM MST / 1:15 PM PDT / 4:15 PM EDT).",
            "why_cut_here": "Cuts right as Maya/Dennis prove K Street and Becker share identical 44.1 kHz master provenance with an 18ms splice, while Priya reveals Halstead's filing just froze her only clean Seattle engineering offer.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable technical proof of the Rio splice; Priya wants to hold her ground despite K Street freezing her Seattle job lifeline.",
                    "what_if_they_fail": "Halstead's smear permanently locks Priya out of mainstream engineering and discredits Roman's FTC witness standing.",
                    "why_now": "Tuesday's FTC declaration deadline is seventy-two hours away and Seattle just paused Priya's interview ten minutes ago.",
                },
                "value_charge_flip": "technical_leverage: + / personal_cost: -",
                "active_opposition_and_clock": "Grant Halstead's Section 18 filing chilling Priya's Seattle employer + need to locate the bankrupt Las Vegas AV liquidator.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning a forensic proof still does not undo real-world corporate cowardice chilling Priya's career. SHOULD: Exposing K Street's deliberate splice on the public federal record turns their smear back onto themselves.",
            "pressure_and_dilemma": "Pushing forward onto the FTC docket protects consumers and clears the record, yet exposes Priya to even more short-term recruiter chill while Maya's small lab carries real payroll strain.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman keeps Sunnyvale's forensic findings strictly inside his own witness/legal lane, zero leak to Hannah."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Priya refuses to fold on Tuesday's FTC declaration even after ICPA's filing stalls her Seattle offer."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Forensic 44.1 kHz match links Nolan Becker's Delaware clearinghouse directly to the same Vegas AV master pull K Street used."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Fires painfully on Priya's Seattle job offer while Maya and Dennis produce the 18ms splice counter-proof."},
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["ICPA's 90s clip has a 44.1 kHz board capture, 680 Hz ballast notch, and 18ms crossfade splice at 0:41", "Becker showed Tarek the same studio-clean clip from a Delaware clearinghouse", "Priya's Seattle interview just paused"],
                    "falsely_believes": ["Halstead and Becker must have actively coordinated behind closed doors rather than buying from the same commercial broker"],
                    "hides": ["Quiet worry about stretching her Sunnyvale lab budget if Priya's Seattle search stalls another quarter"],
                    "must_not_know": ["About Claire Bennett's upcoming 4:45 PM West 23rd licensing bridge"],
                    "nested_tom": ["Maya knows Roman will immediately check public Clark County bankruptcy registries through clean channels."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her Seattle startup paused her final panel over ICPA's Section 18 filing", "Maya proved the 18ms audio splice"],
                    "falsely_believes": ["Halstead targeted her personally purely out of Alder loyalty rather than procedural APA strategy"],
                    "hides": ["Real sting of watching a clean job pause over three lines of K Street boilerplate"],
                    "must_not_know": ["About Nolan Becker's West 23rd parent-company licensing pitch"],
                    "nested_tom": ["Priya trusts Roman won't pity her and will put Maya's splice audit straight onto Diane Okafor's desk."],
                },
            },
            "cause_and_effect": "Tarek revealed Becker's studio-clean Delaware clearinghouse clip in Beat 195 -> Because Roman pairs that clue with Maya and Dennis's 44.1 kHz phase audit, they prove an 18ms splice and shared Las Vegas AV liquidator provenance while ICPA's motion freezes Priya's Seattle offer -> Roman has a clean public-registry hunt for Valeria/Miriam right before Claire's West 23rd ethics bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Quits the FTC panel in tears or shouts a cinematic speech about justice.",
                    "original_chosen_reaction": "Reports the Seattle interview pause bluntly like a bug ticket, acknowledges Maya's grocery lifeline honestly, and stays on Tuesday's FTC declaration without melodrama.",
                    "new_light_reframe": "Deepens Season 4's grounded realism where doing the right thing keeps exacting concrete career costs.",
                    "voice_fingerprint_check": "Crisp systems-engineer realism ('paused my final panel interview', 'potential federal subpoena drag', 'starve whistleblowers quietly out of the industry').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective anger rises cleanly under ice-cold analytical control hearing Priya's Seattle interview paused.",
                    "whole_life_pressure": "Claire Bennett's 4:45 PM recorded Pacific Monthly ethics bridge in three and a half hours.",
                    "sensory_perceptions": {
                        "sight": "Yellow spectral spikes on Maya's dual monitors, Priya setting her soldering iron flat.",
                        "hearing": "Clean San Jose bench hum over laptop speakers.",
                        "touch_and_kinesthetics": "Cedar table edge cool under his elbows.",
                        "smell": "Fresh espresso chaff and warm afternoon dust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 187 Priya sitting at San Jose's redwood kitchen table owning her Valley blacklisting without self-pity."],
                    "emotions": {"surface_emotion": "sharp_forensic_alertness", "hidden_underlying_emotion": "cold_resolve_to_expose_halstead_splice_publicly"},
                    "needs": ["Trace the liquidated Vegas AV vendor via public records and face West 23rd's recorded bridge cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Quietly recalculating her own April Sunnyvale retainer hours so Priya stays covered another month.",
                    "whole_life_pressure": "Permanent $15k Q1 Biscayne loss still makes cash-flow margin tight.",
                    "sensory_perceptions": {"sight": "680 Hz ballast notch glowing bright yellow.", "hearing": "Dennis clicking print on the signed PDF report.", "touch_and_kinesthetics": "Warm trackpad.", "smell": "Solder flux and green tea.", "taste": "Bitter sencha."},
                    "triggered_memories": ["Beat 175 catching SignalLoom's v2.4.1 wipe ten hours after FCC-ID-SLM-409."],
                    "emotions": {"surface_emotion": "electric_engineering_proof", "hidden_underlying_emotion": "protective_concern_for_priya_payroll"},
                    "needs": ["Get the signed forensic splice report into Miriam Cho's hands immediately"],
                    "intentions": "Send the dual-signed forensic report PDF to Roman and Miriam Cho cleanly.",
                    "internal_monologue": "Same arrogant sloppiness every single time. They never expect a small Sunnyvale bench to measure an eighteen-millisecond crossfade.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Furious that her corporate parent treated Becker's $180k check as a budget Band-Aid for Alder's libel friction.",
                    "whole_life_pressure": "Saturday evening executive call with Pacific Monthly's holding company CFO right after the 7:45 PM EDT bridge.",
                    "sensory_perceptions": {"sight": "Glass House Pictures $180k licensing memo sitting beside Arthur Glick's ethics binder on West 23rd.", "hearing": "Rain tapping Manhattan office glass.", "touch_and_kinesthetics": "Cool brass pen.", "smell": "Cold coffee and newsprint.", "taste": "Sharp black espresso."},
                    "triggered_memories": ["Standing behind Hannah and Samira when Alder filed its $15M libel suit on March 1."],
                    "emotions": {"surface_emotion": "grim_institutional_steel", "hidden_underlying_emotion": "cold_fury_at_corporate_parent_interference"},
                    "needs": ["Get Hannah's and Roman's formal on-record stances on Arthur's tape before confronting the board"],
                    "intentions": "Run a spotless 7:45 PM EDT recorded ethics bridge giving Arthur Glick airtight institutional ammunition.",
                    "internal_monologue": "If the holding company sells our live Washington beat to a Hollywood sizzle reel for a hundred eighty grand, we might as well close the investigative desk.",
                    "offscreen_activity": "Prepares West 23rd Street Conference Room B with Arthur Glick for the 7:45 PM EDT recorded licensing ethics bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s198},
        "player_handoff": {
            "active_dilemma": "Maya and Dennis proved K Street's spliced Rio clip shares identical 44.1 kHz Rio board provenance with Becker's footage, while ICPA's motion just paused Priya's clean Seattle offer; now Claire Bennett's recorded West 23rd ethics bridge begins.",
            "prompt": "Step onto Pacific Monthly's formal recorded ethics bridge with Claire Bennett, Arthur Glick, and Hannah Cole without breaching the firewall.",
        },
    }
    beats.append((p198, b198))

    # =========================================================================
    # BEAT 199: The West Twenty-Third Licensing Pitch
    # (Sat Mar 20, 2027, 4:45 PM MST / 7:45 PM EDT / 23:45 UTC)
    # =========================================================================
    p199 = (
        "Three hours and thirty minutes later at Saturday, March 20 at 4:45 PM MST (7:45 PM EDT, 23:45 UTC), sitting alone in my Phoenix kitchen with my door closed while Hannah dials cleanly from a separate downtown Scottsdale cafe booth so zero back-channel overlap touches Arthur Glick's tape, I join Pacific Monthly's formal recorded ethics bridge alongside Claire Bennett and General Counsel Arthur Glick on West Twenty-Third Street. "
        "Keeping my mouth hermetically sealed on Maya's Sunnyvale audio forensics and Tarek's Austin deadline so zero outside tips bleed across our editorial wall, I open strictly as an on-record named subject under our standing bi-coastal pact: "
        "\"Roman Halek on your recorded ethics bridge at seven-forty-five Eastern, Claire, Arthur, Hannah, alone at my Phoenix table. "
        "Zero outside legal facts or Sunnyvale notes are crossing this line, and I am not lobbying your newsroom on business decisions. "
        "Nolan Becker stood outside Ray Mendoza's Scottsdale sidewalk yesterday bragging that your corporate holding board returned his licensing call; give me strictly the institutional facts on Arthur's tape so I know whether Pacific Monthly is selling my old name and Hannah's federal reporting into Glass House Pictures' May streaming cut.\""
    )
    s199 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE AFTERNOON",
        "",
        "Low sun strikes plain oak beside Roman's speakerphone: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.) dialing separately from a cafe.",
        "",
        "ROMAN",
        "Roman Halek on your recorded ethics bridge at seven-forty-five Eastern, Claire, Arthur, Hannah, alone at my Phoenix table. Zero outside legal facts or Sunnyvale notes are crossing this line, and I am not lobbying your newsroom on business decisions. Nolan Becker stood outside Ray Mendoza's Scottsdale sidewalk yesterday bragging that your corporate holding board returned his licensing call; give me strictly the institutional facts on Arthur's tape so I know whether Pacific Monthly is selling my old name and Hannah's federal reporting into Glass House Pictures' May streaming cut. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "sharp_forensic_alertness -> formal_firewall_discipline"}, "Roman enters Pacific Monthly's recorded bridge cleanly while preserving strict separation"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Put the exact corporate numbers on my tape without romance, Mr. Halek. Even after Alder's eighty-five-thousand-dollar New York anti-SLAPP fee contribution, our holding company absorbed residual insurer friction from that fifteen-million-dollar suit. Yesterday Nolan Becker's Glass House Pictures offered our parent board one hundred eighty thousand dollars for archival licensing rights to Pacific Monthly's three investigative series PLUS behind-the-scenes access to our Washington and Brussels FTC coverage ahead of May! "
        + sc("W", "object", "obj_becker_180k_licensing_offer", 75, {"spatial_location": "west_23rd_holding_board_and_arthur_glick_desk", "functional_or_digital_state": "180k_glass_house_pictures_licensing_and_washington_access_pitch_before_parent_board"}, "Becker pitches a $180k licensing and DC access deal straight to Pacific Monthly's corporate parent"),
        "",
        "HANNAH (V.O.)",
        "And hear my formal on-record objection straight onto your tape, Arthur, Claire: if our parent board sells behind-the-scenes Washington access to a streaming producer who is simultaneously paying Tarek Haddad twenty-five grand and cutting a sensationalized three-part series called 'The Velvet Trap,' I cannot look Diane Okafor or Brussels staff in the eye as an independent journalist! I refuse any co-production credit, talent fee, or camera inside my notebook! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "sharp_investigative_alarm -> fierce_editorial_defiance", "knowledge_gained": "holding_board_weighing_180k_glass_house_licensing_and_dc_access_deal"}, "Hannah places her hard editorial refusal onto Arthur Glick's formal tape")
        + " "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "parent_board_180k_becker_pitch_tests_west_23rd_editorial_independence"}, "Corporate licensing offer collides live with West 23rd's institutional ethics firewall", trigger_id="trg_s2_bicoastal_firewall_pact"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Lower your voice one notch, Hannah, because I am already standing on your side of that trench! I told our holding company chief an hour ago that selling live rulemaking access violates our masthead charter AND collapses the firewall we just spent four months defending in court. Here is the cold reality, though: the corporate board meets Tuesday at four p.m. Eastern to vote on Becker's term sheet, and if I kill one hundred eighty thousand dollars of revenue on ethics grounds, they will carve it straight out of my Q-two investigative travel budget! "
        + sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "grim_institutional_steel -> hard_embattled_command"}, "Claire commits to fighting her own corporate parent knowing Q2 travel budgets are on the chopping block"),
        "",
        "ARTHUR GLICK (V.O.)",
        "One final warning for both of you on tape: Mr. Halek, stay completely clear of our corporate board and let Ms. Bennett fight her own institutional battle Tuesday. Any hint that a named federal witness leaned on our holding company hands Grant Halstead a headline neither coast survives.",
    ])
    b199 = {
        "turn_metadata": {
            "beat_id": 199,
            "scene_title": "The West Twenty-Third Licensing Pitch",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-20T23:45:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 4:45 PM MST / 7:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h30m from Beat 198 (2027-03-20T20:15Z -> 23:45Z = Sat Mar 20, 4:45 PM MST / 7:45 PM EDT).",
            "why_cut_here": "Cuts right as Arthur Glick locks Tuesday 4:00 PM EDT corporate board vote onto tape and warns Roman to stay strictly clear of West 23rd's internal budget war.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah and Claire want to kill Becker's $180k corporate licensing deal to preserve Washington editorial independence; the holding board wants to recoup Season 3's insurer friction.",
                    "what_if_they_fail": "Glass House Pictures absorbs Pacific Monthly's reporting into streaming entertainment, wrecking Hannah's Washington/Brussels beat; or winning costs Claire her Q2 travel budget.",
                    "why_now": "The holding company board votes Tuesday at 4:00 PM EDT, one hour before Roman's 5:00 PM EDT FTC declaration deadline.",
                },
                "value_charge_flip": "editorial_sanctuary: + -> threatened_from_within",
                "active_opposition_and_clock": "Pacific Monthly's corporate holding board $180k vote Tuesday at 4:00 PM EDT + lingering Season 3 Alder insurer friction.",
                "someone_behaves_badly": "Claire snaps sharply at Hannah ('Lower your voice one notch') under real institutional stress even while backing her.",
            },
            "core_problem": "IS: Season 3's $15M libel suit left real financial scar tissue on Pacific Monthly's holding company, giving Nolan Becker a $180k corporate backdoor right into Hannah's newsroom. SHOULD: Real investigative journalism cannot be packaged as streaming entertainment.",
            "pressure_and_dilemma": "Even if Claire kills the $180k deal Tuesday, her corporate parent will slash Q2 investigative travel budgets; meanwhile Roman is strictly barred by `trg_s2_bicoastal_firewall_pact` from intervening.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Fires at full voltage: Hannah dials from a separate cafe, Arthur warns Roman strictly off the corporate board fight, and Claire cites the firewall itself as her weapon against the $180k deal."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Becker's pitch explicitly targets behind-the-scenes Washington/Brussels FTC coverage ahead of May."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's $180k parent-company pitch directly threatens to convert Hannah's reporting into his three-part series 'The Velvet Trap'."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Arthur explicitly warns that any witness interference gives Grant Halstead a fatal headline."},
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Glass House Pictures offered the parent board $180k for archival licensing plus DC/Brussels access", "Board votes Tuesday 4 PM EDT", "Killing the deal risks Q2 investigative travel budget cuts"],
                    "falsely_believes": ["Roman knows nothing yet about where Becker sourced his 2023 Rio audio"],
                    "hides": ["Genuine dread that cutting Q2 travel means stripping Samira Patel off the Brussels leg"],
                    "must_not_know": ["About Maya's 44.1 kHz forensic splice report"],
                    "nested_tom": ["Claire knows Hannah is furious yet disciplined enough to keep her refusal strictly inside West 23rd channels."],
                },
                "npc_arthur_glick": {
                    "knows": ["Alder's $85k fee didn't erase parent-company insurer friction", "Hannah logged her March 19-25 travel sheet cleanly and dialed separately from a cafe"],
                    "falsely_believes": ["Becker's Tuesday 4 PM term sheet is purely a standard entertainment IP play rather than tied to K Street's rulemaking battle"],
                    "hides": ["Quiet respect that Roman never once tried to cross the line on tape"],
                    "must_not_know": ["About Roman's private plans to meet Grant Halstead or call Jonah Beckwith"],
                    "nested_tom": ["Arthur trusts Claire's institutional charter argument can beat $180k only if zero conflict scandals erupt before Tuesday at four."],
                },
            },
            "cause_and_effect": "Season 3's $15M Alder defamation suit left real corporate insurer friction -> Because Nolan Becker exploited that financial scar with a $180k holding-board licensing offer, Claire and Hannah must fight their own parent company Tuesday at 4 PM EDT while Roman stays strictly outside the wall -> Roman turns immediately to the one remaining flank he CAN touch lawfully tonight: Chicago (Jonah Beckwith).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Betrays Hannah overnight to take the $180,000 check.",
                    "original_chosen_reaction": "Fights her own corporate parent fiercely on editorial ethics while naming the exact ugly real-world price (Q2 travel budget cuts) without sugarcoating.",
                    "new_light_reframe": "Honors prestige-TV institutional realism where principled editors pay real budget costs rather than cartoon villainy.",
                    "voice_fingerprint_check": "Sharp Manhattan editor-in-chief edge ('Lower your voice one notch', 'standing on your side of that trench', 'carve it straight out of my Q-two investigative travel budget').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Acute discipline holding his tongue about Maya's 44.1 kHz match so Arthur's tape stays 100% pure.",
                    "whole_life_pressure": "Calling Dr. Jonah Beckwith and Howard Park in Chicago tonight; Grant Halstead's Western Tech Policy Summit in Scottsdale tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon orange light hitting oak beside his mute phone.",
                        "hearing": "Sharp Manhattan line click, espresso machine murmur behind Hannah's cafe booth.",
                        "touch_and_kinesthetics": "Flat palm steady on table edge.",
                        "smell": "Dry warm apartment air.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 179 hearing Arthur Glick explain West 23rd's real $250k insurer deductible."],
                    "emotions": {"surface_emotion": "formal_firewall_discipline", "hidden_underlying_emotion": "quiet_anger_at_becker_weaponizing_west_23rd_budget"},
                    "needs": ["Keep his hands completely off West 23rd's board while checking Jonah Beckwith's Chicago flank tonight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Tension building quietly from watching corporate money try to turn her life's work into a sizzle reel.",
                    "whole_life_pressure": "Drafting her written institutional objection memo to Claire before Tuesday's board vote.",
                    "sensory_perceptions": {"sight": "Cafe marble counter, capped felt-tip pen.", "hearing": "Milk steamer hiss.", "touch_and_kinesthetics": "Cold seltzer glass.", "smell": "Toasted almonds and espresso.", "taste": "Lemon seltzer."},
                    "triggered_memories": ["Beat 186 lifting Ruth Alvarez's blackout and thinking spring might breathe for two weeks."],
                    "emotions": {"surface_emotion": "fierce_editorial_defiance", "hidden_underlying_emotion": "simmering_exhaustion_at_becker_and_k_street"},
                    "needs": ["Get her refusal airtight in writing and walk back to Roman without bleeding work onto dinner"],
                    "intentions": "Email her concise editorial objection memo to Claire and Arthur before heading back.",
                    "internal_monologue": "A hundred eighty grand to put cameras over my notebook while K Street waves a twenty twenty-three bar tape. Not while my name sits on that byline.",
                    "offscreen_activity": "Types and sends her crisp three-paragraph written refusal of Glass House Pictures access to Claire Bennett and Arthur Glick from the Scottsdale cafe.",
                },
            ],
        },
        "screenplay_beat": {"script": s199},
        "player_handoff": {
            "active_dilemma": "Pacific Monthly's corporate holding board votes Tuesday at 4:00 PM EDT on Nolan Becker's $180,000 licensing and DC access pitch; Roman is barred from touching West 23rd's board, leaving Chicago (Jonah Beckwith) and Scottsdale (Grant Halstead) as the live flanks.",
            "prompt": "Dial Dr. Jonah Beckwith and his personal counsel Howard Park in Chicago tonight to find out what Nolan Becker pitched them Thursday.",
        },
    }
    beats.append((p199, b199))

    # =========================================================================
    # BEAT 200: Chicago Probation on Speaker
    # (Sat Mar 20, 2027, 8:00 PM MST / 10:00 PM CDT / 11:00 PM EDT / 2027-03-21T03:00:00Z)
    # =========================================================================
    p200 = (
        "Three hours and fifteen minutes later at Saturday, March 20 at 8:00 PM MST (10:00 PM CDT in Chicago, Sunday 03:00 UTC), while Hannah reads quietly out on the dark patio with headphones on so our firewall stays completely clean, I connect by video straight into Dr. Jonah Beckwith's sparse Chicago apartment where Jonah sits beside a stack of Illinois clinical-probation compliance forms while his attorney Howard Park joins on speaker from Evanston. "
        "Remembering how plain legal math reached Jonah on March first without a single word of moralizing, I skip small talk and put Becker's Scottsdale boast squarely across the screen: "
        "\"I am not calling Chicago to check up on your conscience, Jonah; you walked away from one point eight million dollars on March first and took your twelve months of Illinois probation like a grown man. "
        "Nolan Becker stood outside my Scottsdale studio yesterday boasting that he visited Howard's office Thursday ahead of May's FTC hearings, and twenty-four hours later Washington's tech lobby dropped a spliced twenty twenty-three Rio clip from the exact same audio liquidator Becker bought from. "
        "Tell me straight, Howard and Jonah: since Illinois probation bars Jonah from taking a dime of streaming money, what exact non-cash story did Nolan Becker offer to trade for an on-camera Chicago interview?\""
    )
    s200 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NIGHT",
        "",
        "Low amber lamp lights plain oak. On laptop screen from a sparse Chicago apartment: DR. JONAH BECKWITH sits beside probation binders with HOWARD PARK (V.O.) on speaker.",
        "",
        "ROMAN",
        "I am not calling Chicago to check up on your conscience, Jonah; you walked away from one point eight million dollars on March first and took your twelve months of Illinois probation like a grown man. Nolan Becker stood outside my Scottsdale studio yesterday boasting that he visited Howard's office Thursday ahead of May's FTC hearings, and twenty-four hours later Washington's tech lobby dropped a spliced twenty twenty-three Rio clip from the exact same audio liquidator Becker bought from. Tell me straight, Howard and Jonah: since Illinois probation bars Jonah from taking a dime of streaming money, what exact non-cash story did Nolan Becker offer to trade for an on-camera Chicago interview? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "formal_firewall_discipline -> cool_surgical_candor"}, "Roman probes Jonah and Howard Park on Becker's non-cash Chicago pitch"),
        "",
        "Jonah rubs one hand slowly over his probation binder, letting out a humorless laugh.",
        "",
        "JONAH BECKWITH (ON SCREEN)",
        "God, you really do read people like a ledger, Roman. Zero dollars offered, because Becker's lawyers already checked my Illinois Department of Financial and Professional Regulation consent order! Instead he sat in Howard's conference room wearing soft linen and pitched me 'clinical redemption framing' for Episode Two: go on camera for forty-five minutes explaining how old Vegas seduction-seminar culture inspired Meridian's behavioral retention hooks, paint myself as the naive clinician led astray by guys like twenty twenty-three Roman Halek, and watch my Chicago referral phone ring again in twenty twenty-eight! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"location": "chicago_apartment", "emotional": "sober_stripped_peace -> wry_tempted_self_awareness", "knowledge_gained": "becker_offered_episode_two_clinical_redemption_framing_blaming_old_vegas_culture"}, "Jonah admits Becker pitched non-cash clinical redemption framing blaming Roman's Vegas past"),
        "",
        "HOWARD PARK (V.O.)",
        "Wait a second, Mr. Halek! Back up ten words on what you just said about Washington's tech lobby! Are you telling me Nolan Becker's streaming production house and Grant Halstead's K Street lobbyist pulled their Rio audio clips from the exact same commercial source?! Because my Illinois clinical-ethics monitor explicitly bars Jonah from participating in ANY commercial media production tied to pending federal rulemaking or active New York witness-tampering cases! "
        + sc("M", "person_or_agent", "npc_howard_park", 50, {"emotional": "cold_ethical_alarm -> sharp_protective_cutoff", "knowledge_gained": "becker_sizzle_reel_overlaps_pending_ftc_rulemaking_and_halvorsen_criminal_file"}, "Howard Park realizes Becker's May FTC timing directly violates Jonah's Illinois probation monitor terms"),
        "",
        "JONAH BECKWITH (ON SCREEN)",
        "Stop shouting over speakerphone, Howard, I already heard him! Listen, Roman: for two whole hours Thursday night I actually pictured sitting under soft streaming lights sounding wise and contrite while blaming your old Vegas blazer for Clause Nine-B. Then I looked at my Illinois probation sheet and realized trading Greg Halvorsen's leash for Nolan Becker's editing room is the exact same disease! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"emotional": "wry_tempted_self_awareness -> dry_grounded_refusal", "social_relational": "refuses_becker_chicago_camera_interview_protecting_probation"}, "Jonah refuses Becker's redemption framing to protect his real probation and honesty"),
        "",
        "HOWARD PARK (V.O.)",
        "I am emailing Glass House Pictures a formal written refusal first thing Monday morning, Jonah, zero cameras in Chicago. Oh, and Mr. Halek: one public heads-up off my DC bar listserv tonight. Grant Halstead is already in Scottsdale staying at the Camelback Terrace Resort for tomorrow's Western Tech Policy Summit.",
    ])
    b200 = {
        "turn_metadata": {
            "beat_id": 200,
            "scene_title": "Chicago Probation on Speaker",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-21T03:00:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 8:00 PM MST / 10:00 PM CDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h15m from Beat 199 (2027-03-20T23:45Z -> 2027-03-21T03:00Z = Sat Mar 20, 8:00 PM MST / 10:00 PM CDT / 11:00 PM EDT).",
            "why_cut_here": "Cuts right as Jonah shuts Becker out of Chicago cleanly and Howard Park drops the live clue that ICPA's Grant Halstead is already in Scottsdale at Camelback Terrace Resort for Sunday's Western Tech Policy Summit.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Jonah and Howard Park to see the trap inside Becker's 'clinical redemption' pitch; Jonah wants a real path back to Chicago practice without repeating his Halvorsen compromise.",
                    "what_if_they_fail": "Jonah takes Becker's Episode Two camera chair, validating K Street's narrative that Roman's Vegas culture birthed Meridian while violating his Illinois probation.",
                    "why_now": "Howard Park is weighing Becker's Thursday pitch over the weekend, and Grant Halstead just checked into Scottsdale for Sunday morning.",
                },
                "value_charge_flip": "chicago_flank: exposed -> sealed_cleanly",
                "active_opposition_and_clock": "Becker's seduction of Jonah's professional vanity + Grant Halstead in Scottsdale Sunday morning for Western Tech Policy Summit.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Becker understood Jonah wouldn't take cash under Illinois probation, so he targeted Jonah's deeper hunger for public clinical absolution. SHOULD: Genuine accountability requires refusing flattering editing rooms too.",
            "pressure_and_dilemma": "Jonah faces a bleak, unglamorous year of Illinois probation with zero equity; saying no to Becker's free PR rehabilitation hurts, yet saying yes risks violating his Illinois monitor terms.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah stays outside on the patio with headphones so Roman's Chicago legal call never crosses her notebook."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Howard Park confirms Grant Halstead is in Scottsdale right now for Sunday's Western Tech Policy Summit."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Jonah and Howard Park slam the Chicago door on Becker's Episode Two 'clinical redemption' pitch."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Linking Becker's footage provenance to K Street's active FTC rulemaking triggers Howard Park's Illinois ethics-monitor cutoff."},
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Becker pitched Episode Two clinical redemption framing blaming Roman's Vegas culture", "Howard Park will formally reject Becker Monday morning", "His Illinois probation strictly bars media tied to pending rulemaking/criminal files"],
                    "falsely_believes": ["Refusing Becker permanently keeps his own name out of Glass House Pictures' May cut"],
                    "hides": ["Lingering ache of staring at a sparse apartment after losing five years of status"],
                    "must_not_know": ["About Hannah sitting on Roman's Phoenix patio or West 23rd's $180k corporate board fight"],
                    "nested_tom": ["Jonah appreciates that Roman respected his intelligence enough not to preach."],
                },
                "npc_howard_park": {
                    "knows": ["Grant Halstead is staying at Scottsdale's Camelback Terrace Resort for Sunday's Western Tech Policy Summit", "Becker's series overlaps pending FTC rulemaking"],
                    "falsely_believes": ["Roman will probably keep his distance from Halstead rather than meeting him face-to-face"],
                    "hides": ["Relief that Jonah spotted the trap on his own without needing to be forced"],
                    "must_not_know": ["About Maya's 44.1 kHz forensic report details"],
                    "nested_tom": ["Park knows sending a crisp written refusal Monday protects Jonah's Illinois license cleanly."],
                },
            },
            "cause_and_effect": "Nolan Becker visited Chicago Thursday pitching non-cash clinical redemption -> Because Roman alerts Howard Park and Jonah to the overlap between Becker's footage and active FTC rulemaking, Jonah refuses Becker's camera chair cleanly AND Park reveals Grant Halstead is in Scottsdale right now -> Roman sets up a direct Sunday morning face-to-face meeting with K Street's Grant Halstead.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Instantly claims he never even considered Becker's offer.",
                    "original_chosen_reaction": "Admits honestly that for two hours Thursday night he pictured sitting under soft streaming lights blaming Roman's old blazer before recognizing the same disease.",
                    "new_light_reframe": "Makes Jonah's ongoing Illinois probation feel deeply human, flawed, and earned.",
                    "voice_fingerprint_check": "Self-aware ex-clinician voice ('Illinois Department of Financial and Professional Regulation consent order', 'trading Greg Halvorsen's leash for Nolan Becker's editing room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old strategic pulse sharpens instantly hearing Grant Halstead is twenty minutes up Scottsdale Road.",
                    "whole_life_pressure": "Finding a clean Sunday morning window to face Halstead directly while honoring his weekend with Hannah.",
                    "sensory_perceptions": {
                        "sight": "Jonah's sparse Chicago shelves on screen, faint patio glass reflection of Hannah outside.",
                        "hearing": "Howard Park's crisp Evanston speakerphone cadence.",
                        "touch_and_kinesthetics": "Cool oak table beneath his fingertips.",
                        "smell": "Evening desert air drifting past the patio crack.",
                        "taste": "Plain herbal tea.",
                    },
                    "triggered_memories": ["Beat 177 giving Jonah plain legal math at 5:15 AM before Justice Deborah Lin convened."],
                    "emotions": {"surface_emotion": "cool_surgical_candor", "hidden_underlying_emotion": "sharp_readiness_to_meet_halstead_in_daylight"},
                    "needs": ["Request a direct daylight patio meeting with Grant Halstead tomorrow morning at Camelback Terrace"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jonah_beckwith",
                    "entity_type": "human",
                    "unconscious_effects": "Fighting the residual itch to be seen as the smartest healer in the room.",
                    "whole_life_pressure": "Weekly Monday 9 AM Illinois compliance check-in and rebuilding a modest solo insurance practice.",
                    "sensory_perceptions": {"sight": "Stack of gray state compliance folders.", "hearing": "Chicago El train distant rumble.", "touch_and_kinesthetics": "Worn cotton cardigan.", "smell": "Dry radiator heat.", "taste": "Chamomile tea."},
                    "triggered_memories": ["Closing Halvorsen's $1.8M DocuSign tab on March 1."],
                    "emotions": {"surface_emotion": "dry_grounded_refusal", "hidden_underlying_emotion": "quiet_relief_not_falling_for_soft_lighting"},
                    "needs": ["Keep his Chicago probation spotless and stop trading his integrity for framing"],
                    "intentions": "Let Howard send Monday's formal refusal to Glass House Pictures cleanly.",
                    "internal_monologue": "Two hours Thursday night I almost bought my own alibi again. Good thing Halek still calls out the math before the lighting crew arrives.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Amused to see Roman's email requesting ten minutes on Camelback Terrace's public patio Sunday morning.",
                    "whole_life_pressure": "Keynote panel on 'Innovation & Consumer Autonomy' at 11:00 AM MST Sunday.",
                    "sensory_perceptions": {"sight": "Scottsdale resort palms lit warm outside his terrace.", "hearing": "Soft jazz from resort bar.", "touch_and_kinesthetics": "Heavy glass tumbler.", "smell": "Desert citrus blossoms.", "taste": "Single-malt scotch."},
                    "triggered_memories": ["Reading Roman's calm Beat 184 federal transcript and sizing up a worthy adversary."],
                    "emotions": {"surface_emotion": "urbane_beltway_curiosity", "hidden_underlying_emotion": "quiet_confidence_in_his_k_street_offramp"},
                    "needs": ["Offer Roman a painless withdrawal from Diane Okafor's FTC panel before Tuesday"],
                    "intentions": "Accept Roman's 9:40 AM Sunday patio invitation over iced coffee before his keynote.",
                    "internal_monologue": "Twelve folding chairs and four grand in checking. Let's see whether Roman Halek actually wants a war with K Street once I show him the clean off-ramp.",
                    "offscreen_activity": "Receives Roman's brief public email via ICPA's press desk and replies confirming 9:40 AM Sunday on the public patio at Camelback Terrace Resort.",
                },
            ],
        },
        "screenplay_beat": {"script": s200},
        "player_handoff": {
            "active_dilemma": "Jonah Beckwith shut Becker out of Chicago cleanly, and Howard Park tipped you off that ICPA Senior Policy Counsel Grant Halstead is staying at Scottsdale's Camelback Terrace Resort for Sunday's Western Tech Policy Summit.",
            "prompt": "Meet Grant Halstead face-to-face Sunday morning at 9:40 AM on Camelback Terrace's public patio to hear K Street's real play.",
        },
    }
    beats.append((p200, b200))

    return beats



def _build_beats_201_204() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 201: The Hotel Patio Off-Ramp (PLANTS trg_s4_docuseries_source_crossfire)
    # (Sun Mar 21, 2027, 9:40 AM MST / 12:40 PM EDT / 16:40 UTC - Camelback Terrace Patio)
    # =========================================================================
    p201 = (
        "Thirteen hours and forty minutes later at Sunday, March 21, 2027 at 9:40 AM MST (12:40 PM EDT, 16:40 UTC), bright desert morning glare hits the limestone patio of Scottsdale's Camelback Terrace Resort eighty minutes before the Western Tech Policy Summit keynote. "
        "I buy my own six-dollar iced coffee straight at the public terrace bar so zero K Street expense receipt touches my glass, set my paper receipt flat beside my ringless left hand on the stone table, and sit directly opposite ICPA Senior Policy Counsel Grant Halstead (forty-eight, crisp slate wool suit, gold lapel pin, razor-polite beltway poise). "
        "Skipping every moral speech because I recognize an adversary who plays strictly for institutional outcomes, I open clean and direct: "
        "\"Bought my own iced coffee at the bar, Mr. Halstead, so keep your trade association receipt in your pocket. "
        "Two days ago you dropped a ninety-second spliced clip of my October twenty twenty-three Rio hotel bar Q-and-A onto Washington policy feeds and filed a Section Eighteen motion calling Priya Subramanian a coordinated activist, which just froze her only clean engineering interview in Seattle. "
        "Two independent San Jose engineers already measured your eighteen-millisecond splice cut at forty-one seconds and matched your forty-four-point-one-kilohertz room tone straight to the same Las Vegas archive Nolan Becker bought from. "
        "Save the keynote rhetoric for eleven o'clock and tell me straight what exact bargain you flew to Scottsdale hoping I would take before Tuesday at five.\""
    )
    s201 = "\n".join([
        "EXT. CAMELBACK TERRACE RESORT PATIO, SCOTTSDALE - MORNING",
        "",
        "Desert light crosses limestone. GRANT HALSTEAD, 48, in crisp slate wool, studies Roman's paid coffee receipt beside his ringless left hand.",
        "",
        "ROMAN",
        "Bought my own iced coffee at the bar, Mr. Halstead, so keep your trade association receipt in your pocket. Two days ago you dropped a ninety-second spliced clip of my October twenty twenty-three Rio hotel bar Q-and-A onto Washington policy feeds and filed a Section Eighteen motion calling Priya Subramanian a coordinated activist, which just froze her only clean engineering interview in Seattle. Two independent San Jose engineers already measured your eighteen-millisecond splice cut at forty-one seconds and matched your forty-four-point-one-kilohertz room tone straight to the same Las Vegas archive Nolan Becker bought from. Save the keynote rhetoric for eleven o'clock and tell me straight what exact bargain you flew to Scottsdale hoping I would take before Tuesday at five. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "camelback_terrace_resort_patio", "emotional": "cool_surgical_candor -> steady_unblinking_command"}, "Roman confronts K Street counsel Grant Halstead face-to-face on Scottsdale stone"),
        "",
        "Grant Halstead folds his linen napkin neatly, wholly unruffled and genuinely amused.",
        "",
        "GRANT HALSTEAD",
        "Sharp homework for a twelve-chair studio, Mr. Halek, though notice you still haven't grasped why Washington isn't Las Vegas. My coalition represents forty-two consumer platforms employing two hundred thousand engineers; we aren't defending Greg Halvorsen's sloppy wristbands. We are stopping Diane Okafor from letting federal bureaucrats dictate how every social app structures human attention! Five years ago you charged four grand on the Strip teaching men how attention and scarcity work; don't pretend modern optimization is a felony just because you traded cashmere for cotton twill! "
        + sc("W", "person_or_agent", "npc_grant_halstead", 50, {"location": "camelback_terrace_resort_patio", "age": 48, "role": "senior_policy_counsel_icpa_trade_lobby", "emotional": "urbane_beltway_curiosity -> icy_ideological_steel"}, "Grant Halstead enters live arguing consumer optimization mirrors Roman's old Vegas persuasion craft"),
        "",
        "GRANT HALSTEAD",
        "Still, I respect a rational adult who reads a balance sheet, so here is your painless K Street off-ramp: notify Diane Okafor by Tuesday noon that you are withdrawing voluntarily from May's FTC witness list to focus on your Scottsdale practice. By two p.m. Tuesday, ICPA withdraws our Section Eighteen motion, our Rio clip vanishes off every Washington feed, and Ms. Subramanian's Seattle general counsel stops worrying about federal subpoena drag! Stay in Washington, and congressional oversight checks every single timeline between you and West Twenty-Third Street. "
        + sc("N", "rule_or_effect", "trg_s4_kstreet_rio_clip_smear", 50, {"activation_status": "firing", "intensity_level": "halstead_offers_tuesday_noon_withdrawal_offramp_threatening_congressional_oversight"}, "Halstead offers a clean withdrawal bargain backed by congressional oversight pressure", trigger_id="trg_s4_kstreet_rio_clip_smear"),
        "",
        "Two urgent texts chime softly on Roman's phone face-up beside his paid receipt.",
        "",
        "MIRIAM CHO (TEXT)",
        "ALERT: Glass House Pictures just delivered its formal 48-hour $180k licensing term sheet to Pacific Monthly's holding board packet for Tuesday 4 PM EDT, attaching an Austin option letter claiming Tarek signs tomorrow at 1 PM CDT!",
        "",
        "Grant Halstead glances once at his steel watch and rises cleanly beside the stone table.",
        "",
        "GRANT HALSTEAD",
        "Sounds like Hollywood and Manhattan are both setting clocks on your week too, Mr. Halek. Twelve honest chairs in Arizona sound far quieter than May in Washington. Tuesday noon. "
        + sc("N", "rule_or_effect", "trg_s4_docuseries_source_crossfire", 75, {"name": "The Sizzle-Reel Rights & Firewall Trap", "activation_status": "active", "condition": "Nolan Becker delivers a 48-hour $180,000 licensing and DC-access term sheet to Pacific Monthly's corporate holding board for Tuesday 4 PM EDT while leveraging Tarek Haddad's Monday 1 PM CDT $25,000 Austin option, creating a multi-front crossfire where licensing Hannah's reporting destroys her Washington independence and splices Tarek against Roman's FTC testimony.", "exceptions": ["Claire Bennett and Arthur Glick hold editorial charter leverage to fight the parent board while federal rulemaking is active", "Tarek's streaming release includes Paragraph 7 factual indemnity exposing Tarek personally if Becker's edit contradicts sworn Clark County / NGC-26-4092 records"], "hard_invariants": ["Zero cameras ever enter Ray Mendoza's twelve-chair Scottsdale room", "Hannah Cole refuses any co-production credit or talent fee from Glass House Pictures", "Roman never breaches trg_s2_bicoastal_firewall_pact to lobby Pacific Monthly's corporate board"], "intensity_driver": "48h_180k_parent_board_term_sheet_paired_with_tarek_monday_1pm_cdt_austin_option", "cooldown_or_timer_hours": 48.0}, "Becker's synchronized Manhattan term sheet and Austin option plant Season 4's crossfire trigger colliding live with K Street and the FTC", trigger_id="trg_s4_docuseries_source_crossfire", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"]),
    ])
    b201 = {
        "turn_metadata": {
            "beat_id": 201,
            "scene_title": "The Hotel Patio Off-Ramp",
            "location_id": "camelback_terrace_resort_patio",
            "in_world_timestamp": "2027-03-21T16:40:00Z",
            "in_world_day_label": "Sunday, Mar 21, 2027 - 9:40 AM MST / 12:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 40 minutes",
            "calendar_check": "Advances monotonically +13h40m from Beat 200 (2027-03-21T03:00Z -> 16:40Z = Sun Mar 21, 9:40 AM MST / 12:40 PM EDT).",
            "why_cut_here": "Cuts at the exact multi-trigger collision: Grant Halstead lays down K Street's Tuesday noon withdrawal off-ramp right as Miriam's text plants `trg_s4_docuseries_source_crossfire` locking Becker's Tuesday 4 PM board vote and Tarek's Monday 1 PM CDT clock.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Halstead wants Roman off Diane Okafor's FTC witness list by Tuesday noon; Roman wants to gauge K Street's real threat without trading away public accountability.",
                    "what_if_they_fail": "Staying on the FTC panel triggers congressional oversight aimed at West 23rd Street AND stalls Priya's Seattle offer, while backing down lets K Street gut behavioral-design rulemaking.",
                    "why_now": "Halstead is in Scottsdale for an 11 AM keynote; Tarek's Austin clock hits Monday 1 PM CDT; West 23rd's corporate board votes Tuesday 4 PM EDT; FTC declarations close Tuesday 5 PM EDT.",
                },
                "value_charge_flip": "leverage: balanced -> compressed_five_ways",
                "active_opposition_and_clock": "Grant Halstead's Tuesday noon withdrawal ultimatum + Tarek's Monday 1 PM CDT Austin clock + West 23rd's Tuesday 4 PM EDT $180k corporate board vote.",
                "someone_behaves_badly": "Grant Halstead weaponizes Priya's stalled Seattle job offer and threatens congressional oversight against Hannah's magazine while smiling smoothly over linen.",
            },
            "core_problem": "IS: Halstead's offer is seductively rational: step back, save Priya's Seattle offer, spare Hannah's magazine, and protect twelve quiet chairs. SHOULD: Quiet craft cannot buy peace by handing Silicon Valley a blank check to run automated manipulation on millions of lonely people.",
            "pressure_and_dilemma": "Five active triggers collide simultaneously: withdrawing buys immediate personal relief at the cost of gutting May's rulemaking, while standing firm puts real heat on Priya, Hannah, and Claire.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Halstead directly threatens congressional oversight into timelines between Roman and West 23rd Street, testing the firewall from Capitol Hill."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Halstead offers to drop all attacks if Roman exits Diane Okafor's Tuesday FTC witness list."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Miriam's text confirms Becker synchronized his Manhattan board term sheet with Tarek's Monday Austin clock."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead holds Priya's Seattle interview and the Rio clip as live chips on the patio table."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Planted live via inline state_change as Becker's 48-hour $180k board term sheet and Austin option lock in."},
            ],
            "who_knows_what": {
                "npc_grant_halstead": {
                    "knows": ["Roman's engineers detected the 18ms splice and 44.1 kHz provenance", "Priya's Seattle interview stalled", "Roman's modest studio has twelve chairs"],
                    "falsely_believes": ["Roman's protective instinct toward Priya and Hannah will make him take the quiet Tuesday noon off-ramp"],
                    "hides": ["Actual unease that Roman already linked ICPA's audio vendor to Nolan Becker's clearinghouse"],
                    "must_not_know": ["That Valeria is about to pull Clark County Bankruptcy Docket 26-BK-11408 tomorrow morning"],
                    "nested_tom": ["Halstead believes Roman is calculating whether twelve chairs and Hannah's peace are worth a congressional oversight fight."],
                },
            },
            "cause_and_effect": "Howard Park tipped Roman off to Halstead's Scottsdale hotel in Beat 200 -> Because Roman confronts Halstead face-to-face on public limestone, Halstead reveals K Street's exact withdrawal bargain and congressional threat right as Becker locks his Tuesday 4 PM board term sheet and Monday 1 PM Austin option -> All five Season 4 triggers collide head-on heading into Sunday night with Hannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halstead",
                    "obvious_cliche_reaction": "Twirls a villain mustache and threatens to ruin Roman's life in a screaming rage.",
                    "original_chosen_reaction": "Delivers an articulate, genuinely seductive beltway argument equating modern platform optimization with Roman's old Vegas floorcraft, offering a painless exit that even helps Priya.",
                    "new_light_reframe": "Elevates the Season 4 conflict into a real ideological and moral crucible worthy of HBO drama.",
                    "voice_fingerprint_check": "Crisp K Street senior counsel cadence ('forty-two consumer platforms', 'painless K Street off-ramp', 'federal subpoena drag').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feels the cold precision of Halstead's trap: every button Halstead pushed (Priya's job, Hannah's desk, twelve quiet chairs) is real, not bluff.",
                    "whole_life_pressure": "Returning to Hannah for their Sunday evening while keeping strict firewall discipline over Miriam's text.",
                    "sensory_perceptions": {
                        "sight": "Crisp slate wool cuff beside Halstead's steel watch, Miriam's alert glowing next to his six-dollar coffee receipt.",
                        "hearing": "Resort fountain murmur, soft clink of breakfast silverware nearby.",
                        "touch_and_kinesthetics": "Warm Arizona sun on his shoulders, cold plastic iced-coffee cup.",
                        "smell": "Resort citrus trees and espresso.",
                        "taste": "Bitter iced black coffee.",
                    },
                    "triggered_memories": ["Beat 2 Hannah telling Marco 'I buy my own seltzer'; Beat 95 confronting Rafael Solis on a Scottsdale terrace."],
                    "emotions": {"surface_emotion": "steady_unblinking_command", "hidden_underlying_emotion": "heavy_clarity_measuring_real_cost_on_people_he_cares_for"},
                    "needs": ["Find the bankrupt Vegas AV docket tomorrow morning and face Hannah cleanly tonight without hiding the strain"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Mildly impressed Roman bought his own six-dollar coffee before sitting down.",
                    "whole_life_pressure": "11:00 AM keynote speech draft waiting on his iPad; two Silicon Valley CEOs texting for updates.",
                    "sensory_perceptions": {"sight": "Roman's ringless left hand resting steady beside the receipt.", "hearing": "Notification chime from Roman's phone.", "touch_and_kinesthetics": "Crisp starched cuff.", "smell": "Desert jasmine and roasted coffee.", "taste": "Clean sparkling water."},
                    "triggered_memories": ["Watching three former Hill witnesses fold cleanly once their employers got nervous."],
                    "emotions": {"surface_emotion": "icy_ideological_steel", "hidden_underlying_emotion": "watchful_unease_about_the_44_1khz_audio_link"},
                    "needs": ["Check quietly with Potomac Policy Media in Alexandria on whether their Vegas audio vendor left public bankruptcy tracks"],
                    "intentions": "Deliver his keynote and quietly alert his Alexandria vendor to tighten records.",
                    "internal_monologue": "He caught the eighteen-millisecond splice in twenty-four hours. Still, forty-two tech platforms against twelve metal chairs is not a fair fight once Congress starts asking questions.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp public-records instinct triggered by Roman's brief off-shift text asking for public Clark County bankruptcy dockets on liquidated Rio AV contractors.",
                    "whole_life_pressure": "Sunday night shift audit wrap at Nevada Gaming Compliance before Monday morning off-shift hours.",
                    "sensory_perceptions": {"sight": "Public federal PACER bankruptcy index glowing on her personal laptop at home in Las Vegas.", "hearing": "Ceiling fan click.", "touch_and_kinesthetics": "Warm tea mug.", "smell": "Mint soap.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 173 handing Roman the public A.R.S. 44-1797 bond sheet in plain navy cotton."],
                    "emotions": {"surface_emotion": "dry_amused_precision", "hidden_underlying_emotion": "quiet_satisfaction_pulling_public_dockets"},
                    "needs": ["Verify the exact Clark County Bankruptcy Court docket number before calling Roman Monday morning"],
                    "intentions": "Run a clean public PACER query on liquidated Las Vegas hotel AV contractors tonight strictly off shift.",
                    "internal_monologue": "Same Vegas town, different suit. Whoever liquidated the old Rio mixing boards had to file an asset schedule in bankruptcy court.",
                    "offscreen_activity": "Queries public Clark County Bankruptcy Court PACER indexes from home strictly off shift and locates Case 26-BK-11408 (Silver State Stage & Tape LLC).",
                },
            ],
        },
        "screenplay_beat": {"script": s201},
        "player_handoff": {
            "active_dilemma": "All five triggers just collided: Halstead gave you a Tuesday noon withdrawal off-ramp threatening congressional oversight, while Becker delivered a 48-hour $180k term sheet to Pacific Monthly's board alongside Tarek's Monday 1 PM CDT option.",
            "prompt": "Return to your Phoenix apartment Sunday night where Hannah is carrying the full weight of West 23rd's corporate pressure.",
        },
    }
    beats.append((p201, b201))

    # =========================================================================
    # BEAT 202: The Weight of the Wall (Earned Consensual Adult Intimacy: 50% Soft-Erotic / 50% Fade-to-Black)
    # (Sun Mar 21, 2027, 8:30 PM MST / 11:30 PM EDT / 2027-03-22T03:30:00Z)
    # =========================================================================
    p202 = (
        "Ten hours and fifty minutes later at Sunday, March 21 at 8:30 PM MST (11:30 PM EDT, Monday 03:30 UTC), low amber lamp light crosses my quiet Phoenix kitchen and bedroom after a long Sunday evening where neither of us pretended five days in Arizona escaped Washington or Manhattan. "
        "Hannah sets her phone face-down beside my kitchen sink looking genuinely raw and frayed after hearing her corporate publisher lean hard on Claire Bennett over Nolan Becker's hundred-eighty-thousand-dollar licensing check, and for ten sharp, unedited seconds she lets real resentment show that my old twenty twenty-three Rio ghost keeps handing both K Street and Hollywood weapons aimed right at her Washington desk. "
        "Instead of getting defensive, asking her to soften her anger, or leaking a single word of my private legal lane across our firewall, I power both phones completely dark inside the oak kitchen drawer, step calmly into the amber bedroom doorway beside her, and meet her fierce exhaustion with quiet, unperformed honesty: "
        "\"Say the ugly part straight out loud, Hannah, do not swallow it to protect my pride. "
        "That October twenty twenty-three hotel bar voice on K Street's reel was mine, I earned every ounce of the mess it left behind, and watching your corporate publisher wave Nolan Becker's check over Claire's head makes me furious too. "
        "Zero case files, zero Tuesday strategy, and both phones are powered completely dark in the kitchen drawer until morning. "
        "If you need space tonight I will sleep on the couch without a word; if you want me close, let me ease that weight off your shoulders right now and stay unhurried with you until desert daylight hits the wall.\""
    )
    s202 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamp light warms cotton linen. Both phones sit dark outside as HANNAH turns beside the doorway.",
        "",
        "ROMAN",
        "Say the ugly part straight out loud, Hannah, do not swallow it to protect my pride. That October twenty twenty-three hotel bar voice on K Street's reel was mine, I earned every ounce of the mess it left behind, and watching your corporate publisher wave Nolan Becker's check over Claire's head makes me furious too. Zero case files, zero Tuesday strategy, and both phones are powered completely dark in the kitchen drawer until morning. If you need space tonight I will sleep on the couch without a word; if you want me close, let me ease that weight off your shoulders right now and stay unhurried with you until desert daylight hits the wall. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "roman_phoenix_apartment_bedroom", "emotional": "steady_unblinking_command -> unguarded_grounded_tenderness"}, "Roman absorbs Hannah's real resentment without defensiveness and shuts both phones dark"),
        "",
        "Hannah steps two inches closer, holding his gaze steadily.",
        "",
        "HANNAH",
        "Fine, here is the ugly ten seconds I did not want to say out loud: part of me hates that every time I build a spotless Washington desk, somebody drags an old twenty twenty-three Las Vegas tape out of a closet and tries turning my life's work into a streaming circus! And I hate that telling you that out loud sounds unfair when you haven't lied to me once since October! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "roman_phoenix_apartment_bedroom", "emotional": "fierce_editorial_defiance -> stripped_raw_candor"}, "Hannah voices her raw resentment cleanly instead of hiding behind polite distance"),
        "",
        "She unbuttons his shirt collar and kisses him slowly.",
        "",
        "HANNAH",
        "Don't you dare walk out to that couch, Halek. You didn't argue, you didn't spin it, and you didn't ask me to pretend it doesn't sting. Kiss me again right there along my throat and collarbone until every Manhattan boardroom drops straight off the edge of the desert. Feel how warm your hands go along my waist and ribs the second we stop guarding two coasts at once. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "stripped_raw_candor -> unhurried_sensual_closeness"}, "Honest friction gives way to deeply earned mutual closeness"),
        "",
        "She slips her sweater aside; his lips trace her neck and shoulder.",
        "",
        "HANNAH",
        "Right there, Roman, keep your palms steady along my hips and caress slow down my spine without rushing past a single heartbeat of tonight. Warm linen, quiet breath against my lips, zero armor left on either of us while Tuesday waits forty-eight hours away. Stay close right here against me until morning light hits this room. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "raw_honest_friction_voiced_and_held_with_adult_parity_zero_wall_breach"}, "The Daylight Pact survives raw honest resentment without collapsing into polite silence or firewall breaches", trigger_id="trg_s2_bicoastal_firewall_pact"),
        "",
        "She eases him onto the pillows, kissing him softly before clicking the lamp dark.",
        "",
        "FADE TO BLACK.",
    ])
    b202 = {
        "turn_metadata": {
            "beat_id": 202,
            "scene_title": "The Weight of the Wall",
            "location_id": "roman_phoenix_apartment_bedroom",
            "in_world_timestamp": "2027-03-22T03:30:00Z",
            "in_world_day_label": "Sunday, Mar 21, 2027 - 8:30 PM MST / 11:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 50 minutes",
            "calendar_check": "Advances monotonically +10h50m from Beat 201 (2027-03-21T16:40Z -> 2027-03-22T03:30Z = Sun Mar 21, 8:30 PM MST / 11:30 PM EDT).",
            "why_cut_here": "Cuts cleanly via HBO FADE TO BLACK right after raw adult friction transforms into unhurried, consensual mutual closeness (50% non-graphic soft-erotic literary prose / 50% fade-to-black).",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants to speak her real resentment aloud without destroying trust; Roman wants total honesty rather than polite distance.",
                    "what_if_they_fail": "Unspoken bitterness over K Street and Becker's $180k corporate pitch silently corrodes `trg_s2_bicoastal_firewall_pact` from inside.",
                    "why_now": "Monday morning brings Tarek's Austin deadline, Tuesday brings West 23rd's corporate vote and the FTC cutoff; Sunday night is their sole unguarded breath.",
                },
                "value_charge_flip": "relational_strain: fractured -> deepened_earned_parity",
                "active_opposition_and_clock": "Monday 1 PM CDT Austin deadline + Tuesday 4 PM EDT West 23rd board vote + Tuesday 5 PM EDT FTC declaration waiting at sunrise.",
                "someone_behaves_badly": "Hannah voices raw, sharp resentment that Roman's 2023 Rio past keeps handing weapons aimed straight at her Washington desk.",
            },
            "core_problem": "IS: Real love across two embattled careers still breeds moments of honest resentment when old ghosts hit the other person's desk. SHOULD: Naming the ugly sting cleanly without defensiveness is the only thing that makes genuine intimacy durable.",
            "pressure_and_dilemma": "Hide the resentment behind polite charm and let the Daylight Pact rot, or put the sharp truth on the floor and risk bruising Sunday night.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Fires squarely on its core exception clause ('breaks if either hides real doubt behind polite distance'): voicing raw anger cleanly actually strengthens the pact while keeping zero editorial leaks."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Washington looms forty-eight hours ahead while both phones rest powered dark."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker's streaming circus fuels Hannah's raw resentment before they shut the world outside."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Roman owns his 2023 Rio tape flatly with zero spin, dissolving defensive heat."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Both phones stay dark in the kitchen drawer; zero board lobbying or source bleed occurs."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman absorbed her raw anger without defensiveness or spin", "Both phones are powered dark until sunrise", "Claire's board vote lands Tuesday 4 PM EDT"],
                    "falsely_believes": ["Monday morning will simply be quiet remote desk work before Tuesday's board vote"],
                    "hides": ["Deep relief that she doesn't have to be endlessly noble or fearless around Roman"],
                    "must_not_know": ["About Roman's private patio meeting with Grant Halstead this morning or Valeria's overnight Clark County PACER query"],
                    "nested_tom": ["Hannah knows Roman offering the couch without sulking proves he respects her boundary completely."],
                },
            },
            "cause_and_effect": "All five triggers collided Sunday morning -> Because Hannah voices her raw resentment cleanly instead of pretending politeness and Roman owns 2023 without flinching, their friction resolves into deeply earned consensual intimacy -> Cuts via FADE TO BLACK straight into Monday morning daylight and Valeria's bankruptcy docket bomb.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Pretends everything is magically fine and melts into generic romance prose.",
                    "original_chosen_reaction": "Voices the sharp, unfair-feeling resentment aloud first ('part of me hates that every time I build a spotless Washington desk...'), then chooses unhurried closeness on full adult parity once Roman absorbs it cleanly.",
                    "new_light_reframe": "Makes the intimacy earned through real emotional friction rather than escapist sugar.",
                    "voice_fingerprint_check": "Unmistakable Hannah Cole ('Don't you dare walk out to that couch, Halek', 'turning my life's work into a streaming circus').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total absence of old Vegas performance; standing still inside another adult's real anger feels stronger than any stage frame.",
                    "whole_life_pressure": "Monday 1 PM CDT Austin clock waiting at sunrise; Tuesday 5 PM EDT FTC cutoff.",
                    "sensory_perceptions": {
                        "sight": "Amber bedside glow across cotton sheets, Hannah's steady dark eyes two inches away.",
                        "hearing": "Soft click of the bedside lamp switch, desert night wind past the blinds.",
                        "touch_and_kinesthetics": "Warm palms at his collarbone, warm skin along her neck and waist, slow steady breath.",
                        "smell": "Clean cedar soap and warm cotton.",
                        "taste": "Soft lingering kiss.",
                    },
                    "triggered_memories": ["Beat 190 Phoenix bedroom night; Beat 62 Noe Valley moving boxes where they vowed never to hide real doubt."],
                    "emotions": {"surface_emotion": "unguarded_grounded_tenderness", "hidden_underlying_emotion": "fierce_quiet_devotion_without_illusion"},
                    "needs": ["Hold Hannah unhurriedly through the night before Monday's clocks start ringing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Tension dissolving rapidly the instant Roman doesn't defend himself or ask her to apologize for being tired.",
                    "whole_life_pressure": "Remote Washington calls at 9:00 AM MST tomorrow from a downtown Phoenix co-working room.",
                    "sensory_perceptions": {
                        "sight": "Warm amber shadow along Roman's jawline, dark cotton shirt falling open.",
                        "hearing": "Quiet breath close to her ear, distant Phoenix evening silence.",
                        "touch_and_kinesthetics": "Roman's steady palms warm along her waist and spine, lips warm at her throat and collarbone.",
                        "smell": "Warm skin, faint espresso and cedar.",
                        "taste": "Warm kiss.",
                    },
                    "triggered_memories": ["Beat 169 Greenpoint winter rain; Beat 191 Arizona sunlight on plain oak."],
                    "emotions": {"surface_emotion": "unhurried_sensual_closeness", "hidden_underlying_emotion": "deep_steady_certainty_in_this_man"},
                    "needs": ["Release the weight of two coasts in unhurried physical closeness with zero armor"],
                    "intentions": "Switch the bedside lamp dark and claim tonight completely.",
                    "internal_monologue": "He didn't flinch once when I threw the ugly truth at him. Right here, lamp dark, zero performance; this is the real thing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s202},
        "player_handoff": {
            "active_dilemma": "Raw honesty deepened your parity before Monday's clocks begin ringing across Austin, Washington, and Manhattan.",
            "prompt": "Fade in Monday morning as Hannah heads cleanly to her downtown co-working desk and Valeria calls from Nevada with public bankruptcy-court records.",
        },
    }
    beats.append((p202, b202))

    # =========================================================================
    # BEAT 203: Aftermath: The Bankruptcy Stamp
    # (Mon Mar 22, 2027, 8:10 AM MST / 11:10 AM EDT / 15:10 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p203 = (
        "Fade in eleven hours and forty minutes later at Monday, March 22, 2027 at 8:10 AM MST (11:10 AM EDT, 15:10 UTC) as bright Arizona morning light pours across my plain kitchen oak beside two steaming coffee mugs. "
        "Hannah already buttoned her dark blazer cleanly beside her canvas satchel, touching two warm fingers lightly to my wrist with calm morning parity before stepping out to work from a downtown Phoenix co-working room so zero firewall overlap touches our day ahead of Tuesday's West Twenty-Third board vote. "
        "Two minutes after the front latch clicks shut, my phone rings with Valeria calling strictly off shift from Las Vegas carrying a fresh public federal bankruptcy docket printout, right beside my banking app open to pay three hundred forty dollars in certified Clark County court-clerk copy fees and express verification, bringing my honest solvent checking balance from four thousand six hundred twenty cleanly down to four thousand two hundred eighty dollars. "
        "Setting my coffee mug flat beside my pen, I greet Valeria cleanly on speaker: "
        "\"Morning, Valeria, and thanks for keeping this strictly on public federal PACER off shift. "
        "Hannah already headed out to her downtown co-working room so my kitchen stays completely clear of West Twenty-Third Street, and my checking just dropped three hundred forty bucks to four thousand two hundred eighty paying certified Clark County clerk copy fees. "
        "Give me the exact bankruptcy docket number and asset schedule you pulled overnight on that liquidated Rio audio-visual contractor, and tell me straight who bought my October twenty twenty-three master boards.\""
    )
    s203 = "\n".join([
        "FADE IN:",
        "",
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright sun hits plain oak. HANNAH, in a dark blazer, touches two warm fingers to Roman's wrist beside her canvas satchel before stepping cleanly out.",
        "",
        "HANNAH",
        "Last night stays right where it belongs, Halek, zero polite masks and zero leaks on Arthur's log. I am working strictly from the downtown co-working desk until five while Claire preps tomorrow's board fight. Keep your Tuesday clock clean.",
        "",
        "The front latch clicks shut. Seconds later, VALERIA (V.O.) connects crisp on speaker beside Roman's $4,280 checking balance.",
        "",
        "ROMAN",
        "Morning, Valeria, and thanks for keeping this strictly on public federal PACER off shift. Hannah already headed out to her downtown co-working room so my kitchen stays completely clear of West Twenty-Third Street, and my checking just dropped three hundred forty bucks to four thousand two hundred eighty paying certified Clark County clerk copy fees. Give me the exact bankruptcy docket number and asset schedule you pulled overnight on that liquidated Rio audio-visual contractor, and tell me straight who bought my October twenty twenty-three master boards. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "unguarded_grounded_tenderness -> crisp_daylight_precision", "knowledge_gained": "paid_340_certified_clerk_copy_fees_checking_now_4280"}, "Roman pays $340 certified court copy fees bringing checking honestly to $4,280"),
        "",
        "VALERIA (V.O.)",
        "Zero Strip badge touched, Roman, strictly public U-S Bankruptcy Court for the District of Nevada, Case Twenty-Six-B-K-one-one-four-zero-eight: Silver State Stage and Tape LLC, the exact AV contractor that ran mixing boards for the Rio hotel ballrooms until they went belly-up in January! Read Schedule B-Twenty-One of their public February tenth liquidation sale! "
        + sc("W", "object", "obj_clark_county_bk_11408", 75, {"spatial_location": "us_bankruptcy_court_nevada_public_pacer_and_roman_inbox", "functional_or_digital_state": "case_26_bk_11408_silver_state_stage_and_tape_sold_2023_rio_masters_to_vanguard_archival_licensing_llc_which_licensed_both_glass_house_and_potomac_policy_media"}, "Public Nevada bankruptcy docket 26-BK-11408 links Glass House Pictures and ICPA's vendor to identical Rio master drives"),
        "",
        "VALERIA (V.O.)",
        "The bankruptcy trustee auctioned forty unindexed hard drives of twenty twenty-three ballroom seminar audio for six thousand dollars to a Wilmington Delaware shell called Vanguard Archival Licensing LLC! And because Vanguard had to file a mandatory creditor royalty addendum ten days ago, their public court receipt lists EXACTLY TWO commercial licensees who paid for timecoded October twenty twenty-three pulls: Glass House Pictures in Los Angeles, AND Potomac Policy Media LLC in Alexandria, Virginia, Grant Halstead's registered K Street opposition vendor! "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"emotional": "dry_amused_precision -> sharp_vindicated_candor", "knowledge_gained": "vanguard_archival_licensed_rio_masters_simultaneously_to_glass_house_and_potomac_policy_media"}, "Valeria confirms both Becker and Halstead's vendor licensed identical Rio masters through Vanguard Archival"),
        "",
        "VALERIA (V.O.)",
        "Sending the certified PACER PDF to Miriam Cho right now, Roman. Oh, and read line fourteen of Silver State's bankruptcy order: the trustee sold those tapes strictly 'as-is with ZERO speaker releases or model clearances,' meaning neither Hollywood nor K Street holds a single valid release from you OR Tarek! Call Austin before one o'clock Central.",
    ])
    b203 = {
        "turn_metadata": {
            "beat_id": 203,
            "scene_title": "Aftermath: The Bankruptcy Stamp",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-22T15:10:00Z",
            "in_world_day_label": "Monday, Mar 22, 2027 - 8:10 AM MST / 11:10 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 40 minutes",
            "calendar_check": "Advances monotonically +11h40m from Beat 202 (2027-03-22T03:30Z -> 15:10Z = Mon Mar 22, 8:10 AM MST / 11:10 AM EDT).",
            "why_cut_here": "Cuts right as Valeria drops the knockout public Nevada bankruptcy finding (Case 26-BK-11408: sold 'as-is with ZERO speaker releases' to both Becker and Halstead's Alexandria vendor) ahead of Tarek's 1:00 PM CDT deadline.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable public provenance tying Becker and K Street to the 44.1 kHz Rio splice; Valeria wants to hand over clean public court records without touching her Nevada badge.",
                    "what_if_they_fail": "Tarek signs Becker's release at 1:00 PM CDT and Diane Okafor sees no public documentary trail behind Maya's audio splice.",
                    "why_now": "Tarek's Austin signing deadline expires in under three hours (1:00 PM CDT / 11:00 AM MST).",
                },
                "value_charge_flip": "provenance_mystery: opaque -> exposed_on_public_pacer",
                "active_opposition_and_clock": "Tarek's 1:00 PM CDT Austin signing deadline (under 3 hours left) + Tuesday's twin 4 PM board / 5 PM FTC deadlines.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both Becker and Halstead assumed buying through a Delaware archival clearinghouse hid the provenance and zero-clearance flaw of the 2023 Rio master drives. SHOULD: Public bankruptcy creditor addenda expose commercial shortcuts in broad daylight.",
            "pressure_and_dilemma": "Roman has under three hours to translate Case 26-BK-11408 into pure self-interest contract math that stops Tarek in Austin without preaching.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah leaves cleanly for a downtown co-working space before Valeria calls, preserving zero firewall bleed."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Bankruptcy Case 26-BK-11408 proves Halstead's Alexandria vendor Potomac Policy Media bought unindexed zero-release audio."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Zero speaker releases on the Rio drives explains why Becker desperately needs Tarek's signed 14-page release today at 1 PM CDT!"},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Potomac Policy Media's public purchase links Halstead's K Street opposition reel directly to the exact unverified bankruptcy tape."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Unlocks the Paragraph 7 factual-indemnity exception inside Tarek's Austin contract ahead of 1:00 PM CDT."},
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Nevada Bankruptcy Case 26-BK-11408 (Silver State Stage & Tape LLC) auctioned 2023 Rio drives as-is with zero speaker releases to Vanguard Archival Licensing LLC", "Vanguard licensed identical pulls to Glass House Pictures and Potomac Policy Media LLC"],
                    "falsely_believes": ["Exposing zero speaker releases alone stops Becker from releasing his trailer"],
                    "hides": ["Quiet amusement seeing another corporate shortcut collapse under dull public court paperwork"],
                    "must_not_know": ["About Hannah's corporate board fight on West 23rd Street"],
                    "nested_tom": ["Valeria knows Roman will use line fourteen straight on Tarek's Austin contract before one o'clock."],
                },
            },
            "cause_and_effect": "Maya proved identical 44.1 kHz provenance in Beat 198 -> Because Valeria queried public Nevada bankruptcy records off shift and uncovered Case 26-BK-11408 proving zero speaker releases on the Rio masters licensed to both Glass House Pictures and Potomac Policy Media, Roman suddenly sees WHY Becker needs Tarek's signed indemnity release before 1 PM CDT -> Roman dials Austin immediately with Miriam Cho.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Hacks a private database illegally to hand Roman a magic file.",
                    "original_chosen_reaction": "Uses 100% dull public federal bankruptcy PACER creditor addenda ('Schedule B-Twenty-One', 'as-is with ZERO speaker releases') keeping her compliance badge spotless.",
                    "new_light_reframe": "Stays completely faithful to *The Velvet Routine*'s grounded daylight procedural DNA.",
                    "voice_fingerprint_check": "Crisp Valeria compliance wit ('Zero Strip badge touched', 'went belly-up in January', 'Call Austin before one o'clock Central').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant structural click: 'zero speaker releases' means Becker's errors-and-omissions insurer needs Tarek's warranty signature to indemnify the Rio audio.",
                    "whole_life_pressure": "Honest checking now $4,280 after $340 certified court copies; calling Tarek before 1:00 PM CDT.",
                    "sensory_perceptions": {
                        "sight": "Morning sun gleaming across plain oak, $4,280 ledger line beside Valeria's PDF attachment.",
                        "hearing": "Front latch click followed by Valeria's crisp speakerphone voice.",
                        "touch_and_kinesthetics": "Warmth still lingering on his wrist where Hannah's fingertips rested.",
                        "smell": "Fresh black coffee and clean morning air.",
                        "taste": "Rich dark Guatemalan roast.",
                    },
                    "triggered_memories": ["Beat 173 Valeria sliding the public Arizona A.R.S. 44-1797 bond sheet across a sunlit patio."],
                    "emotions": {"surface_emotion": "crisp_daylight_precision", "hidden_underlying_emotion": "sharp_tactical_satisfaction"},
                    "needs": ["Call Tarek in Austin with Miriam Cho before 1:00 PM CDT and point straight to Paragraph Seven"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Steadier and clearer after letting the ugly resentment out cleanly last night.",
                    "whole_life_pressure": "Remote Washington pre-hearing source calls from a quiet Phoenix co-working booth.",
                    "sensory_perceptions": {"sight": "Glass booth wall, open notebook, cold lemon seltzer.", "hearing": "Soft office air vent.", "touch_and_kinesthetics": "Crisp blazer sleeve.", "smell": "Fresh paper and lemon.", "taste": "Sparkling water."},
                    "triggered_memories": ["Roman offering the couch without flinching last night before holding her until dawn."],
                    "emotions": {"surface_emotion": "composed_morning_clarity", "hidden_underlying_emotion": "quiet_resolve_heading_into_tuesday_board_vote"},
                    "needs": ["Finish her Washington rulemaking outline cleanly while Claire prepares for tomorrow's 4 PM board vote"],
                    "intentions": "Confirm two Brussels DSA staff quotes cleanly without breaking stride.",
                    "internal_monologue": "Clear head, clean wall, and Claire has my written refusal in ink. Let's work.",
                    "offscreen_activity": "Works remotely from a downtown Phoenix co-working desk conducting independent Brussels EU DSA staff interviews.",
                },
            ],
        },
        "screenplay_beat": {"script": s203},
        "player_handoff": {
            "active_dilemma": "Public Nevada Bankruptcy Case 26-BK-11408 proves both Glass House Pictures and K Street's vendor bought zero-release Rio master drives; now under three hours remain before Tarek signs Becker's $25,000 Austin release at 1:00 PM CDT.",
            "prompt": "Call Tarek Haddad in Austin with Miriam Cho thirty minutes before his 1:00 PM CDT deadline and point straight to Paragraph Seven of Becker's contract.",
        },
    }
    beats.append((p203, b203))

    # =========================================================================
    # BEAT 204: Indemnity Clause Seven
    # (Mon Mar 22, 2027, 10:30 AM MST / 12:30 PM CDT / 1:30 PM EDT / 17:30 UTC)
    # =========================================================================
    p204 = (
        "Two hours and twenty minutes later at Monday, March 22 at 10:30 AM MST (12:30 PM CDT in Austin, 1:30 PM EDT in New York, 17:30 UTC), thirty minutes before Tarek Haddad's one p.m. Central signing deadline on Nolan Becker's twenty-five-thousand-dollar release, I dial Tarek's Austin freight office on a clean three-way line with Miriam Cho joining strictly on public court records from Chambers Street. "
        "Honoring Tarek's Friday rule to never call Texas selling Sunday school, I hit pure self-interest contract math in my very first breath: "
        "\"Thirty minutes until one o'clock Central, Tarek, and zero Sunday school on this line; Miriam Cho is listening strictly on public Nevada bankruptcy records. "
        "You told me Friday you would cash Nolan Becker's twenty-five grand unless his contract actually burns YOU in Texas, so flip your fourteen-page Glass House Pictures release straight to Paragraph Seven, Warranties and Indemnification, right now. "
        "Public Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight just proved Silver State Stage and Tape auctioned our October twenty twenty-three Rio master drives 'as-is with ZERO speaker releases' to Vanguard Archival Licensing, which sold identical cuts to BOTH Becker AND Grant Halstead's K Street vendor! "
        "Read Paragraph Seven out loud with Miriam on the line, Tarek, and see why Becker's insurer needs your signature today to dump every dime of federal defamation and copyright liability straight onto your Austin truck note.\""
    )
    s204 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Roman sits beside certified Case 26-BK-11408 printouts with MIRIAM CHO (V.O.) and TAREK HADDAD (V.O.) live on speakerphone.",
        "",
        "ROMAN",
        "Thirty minutes until one o'clock Central, Tarek, and zero Sunday school on this line; Miriam Cho is listening strictly on public Nevada bankruptcy records. You told me Friday you would cash Nolan Becker's twenty-five grand unless his contract actually burns YOU in Texas, so flip your fourteen-page Glass House Pictures release straight to Paragraph Seven, Warranties and Indemnification, right now. Public Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight just proved Silver State Stage and Tape auctioned our October twenty twenty-three Rio master drives 'as-is with ZERO speaker releases' to Vanguard Archival Licensing, which sold identical cuts to BOTH Becker AND Grant Halstead's K Street vendor! Read Paragraph Seven out loud with Miriam on the line, Tarek, and see why Becker's insurer needs your signature today to dump every dime of federal defamation and copyright liability straight onto your Austin truck note. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "crisp_daylight_precision -> surgical_psychological_command"}, "Roman bypasses sentimentality and hits Tarek's Austin self-interest using Case 26-BK-11408 and Paragraph 7"),
        "",
        "Paper pages riffle sharply over the Austin speakerphone.",
        "",
        "TAREK (V.O.)",
        "Hold everything, let me find page six... damn it, here is Paragraph Seven-B: 'Participant represents and warrants full co-ownership authority over prior Velvet seminar recordings referenced herein, grants Producer absolute editorial discretion without right of final cut, and agrees to indemnify and hold harmless Producer and its Errors and Omissions carrier against any third-party claims, right-of-publicity suits, or regulatory penalties arising from Participant's statements or authenticated clips!' "
        + sc("M", "person_or_agent", "npc_tarek", 75, {"emotional": "prickly_unsentimental_friction -> sharp_alarmed_recognition", "knowledge_gained": "becker_paragraph_7b_shifts_zero_release_rio_indemnity_onto_tarek_personally"}, "Tarek reads Paragraph 7-B aloud and realizes Becker is using him as an errors-and-omissions shield"),
        "",
        "MIRIAM CHO (V.O.)",
        "Hear the exact legal trap without drama, Mr. Haddad: Glass House Pictures bought zero-release Rio drives out of a Nevada bankruptcy auction, so their production insurer will not clear those audio cuts unless a former Velvet co-founder signs Paragraph Seven-B warranting authority! The second Becker edits your Austin interview against K Street's eighteen-millisecond splice contradicting your own sworn Clark County and Nevada Gaming Control docket, his insurer pushes every dollar of legal defense straight onto your Austin freight business!",
        "",
        "Silence hangs three crisp seconds in Texas before Tarek lets out a sharp, dry curse.",
        "",
        "TAREK (V.O.)",
        "That smooth-talking Burbank bastard bought me brisket and handed me a twenty-five-thousand-dollar bear trap! Listen close, Halek: I am still not turning into a choirboy for you, and if Becker puts a lawyer-vetted final-cut approval clause and strikes Paragraph Seven-B in writing, maybe I still look at his money. Which both of us know Hollywood will NEVER sign in twenty-five minutes! "
        + sc("M", "person_or_agent", "npc_tarek", 50, {"emotional": "sharp_alarmed_recognition -> dry_cynical_respect", "social_relational": "refuses_to_sign_becker_paragraph_7b_release_demanding_final_cut_carveout"}, "Tarek refuses Becker's unedited-cut waiver strictly out of rational Texas self-protection")
        + " "
        + sc("N", "rule_or_effect", "trg_s4_docuseries_source_crossfire", 50, {"activation_status": "firing", "intensity_level": "tarek_rejected_paragraph_7b_waiver_blocking_becker_austin_indemnity_shield"}, "Paragraph 7-B exception fires cleanly in Austin denying Becker his co-founder warranty", trigger_id="trg_s4_docuseries_source_crossfire"),
        "",
        "TAREK (V.O.)",
        "I am texting Becker's line producer right now that my pen stays capped until Paragraph Seven-B disappears. That makes us square for Sahara Avenue, Roman; go handle your FTC call at two-fifteen.",
    ])
    b204 = {
        "turn_metadata": {
            "beat_id": 204,
            "scene_title": "Indemnity Clause Seven",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-22T17:30:00Z",
            "in_world_day_label": "Monday, Mar 22, 2027 - 10:30 AM MST / 12:30 PM CDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h20m from Beat 203 (2027-03-22T15:10Z -> 17:30Z = Mon Mar 22, 10:30 AM MST / 12:30 PM CDT / 1:30 PM EDT).",
            "why_cut_here": "Cuts right as Tarek reads Paragraph 7-B aloud, realizes Becker was turning him into an E&O insurance shield for zero-release bankruptcy audio, and caps his pen twenty-five minutes before deadline.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Tarek to see Becker's indemnity trap strictly through Texas self-interest; Tarek wants $25k without risking his freight desk.",
                    "what_if_they_fail": "Tarek signs at 1:00 PM CDT, giving Becker legal cover to clear the zero-release Rio tapes and splice Tarek against Roman's FTC testimony.",
                    "why_now": "Thirty minutes remain on Tarek's 1:00 PM CDT signing cutoff.",
                },
                "value_charge_flip": "austin_flank: losing -> flipped_cleanly",
                "active_opposition_and_clock": "1:00 PM CDT Austin signing cutoff + Glass House Pictures' Paragraph 7-B E&O indemnity trap.",
                "someone_behaves_badly": "Tarek stays brazenly unsentimental ('I am still not turning into a choirboy for you'), refusing any fake moral redemption while shutting Becker down.",
            },
            "core_problem": "IS: Becker needed a Velvet co-founder signature to satisfy his production insurer over zero-release bankruptcy tapes. SHOULD: Showing an intelligent pragmatist the real financial trap in his own contract beats moral lecturing every time.",
            "pressure_and_dilemma": "Even with Tarek refusing Paragraph 7-B, Becker still holds public-sidewalk B-roll and his Tuesday 4 PM corporate board vote on West 23rd Street.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah works independently downtown; zero Austin details touch West 23rd Street."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Tarek explicitly flags Roman's 2:15 PM MST FTC conference call."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Tarek caps his pen on the $25,000 Austin offer once Paragraph 7-B is exposed."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Miriam links K Street's 18ms splice directly to Tarek's sworn Clark County exposure if Becker edits them together."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Paragraph 7-B factual-indemnity exception fires live, neutralizing Becker's Austin option."},
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Nevada Bankruptcy Case 26-BK-11408 sold Rio drives with zero speaker releases", "Paragraph 7-B shifts E&O indemnity directly onto him", "He refused to sign unless Becker deletes 7-B and grants final-cut approval"],
                    "falsely_believes": ["Blocking Paragraph 7-B leaves Becker with nobody left from March 2024 willing to sign"],
                    "hides": ["Genuine wry admiration that Roman still beats hustlers strictly by reading the fine print"],
                    "must_not_know": ["That Nolan Becker is already hunting another March 2024 Rio figure willing to take $25,000"],
                    "nested_tom": ["Tarek knows Becker will never strike Paragraph 7-B in twenty-five minutes."],
                },
            },
            "cause_and_effect": "Valeria's Beat 203 bankruptcy docket proved zero speaker releases on the Rio drives -> Because Roman and Miriam show Tarek Paragraph 7-B's E&O indemnity trap twenty-five minutes before 1:00 PM CDT, Tarek refuses to sign Becker's release -> Roman heads into his 2:15 PM MST FTC call with Diane Okafor holding certified Case 26-BK-11408 AND Maya's 18ms splice audit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Apologizes tearfully for almost betraying Roman.",
                    "original_chosen_reaction": "Curses Becker for hiding an E&O bear trap under Austin brisket, insists he's no choirboy, and refuses to sign purely to protect his truck note and freight desk.",
                    "new_light_reframe": "Pure *Succession*/*The Wire* character fidelity: Tarek stays 100% Tarek while moving the plot forward cleanly.",
                    "voice_fingerprint_check": "Sharp Austin pragmatist cadence ('bought me brisket and handed me a twenty-five-thousand-dollar bear trap', 'still not turning into a choirboy').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Pure intellectual clarity: understanding another person's actual incentive beats moral pressure every single time.",
                    "whole_life_pressure": "2:15 PM MST (5:15 PM EDT) FTC conference call with Diane Okafor, Miriam Cho, and Priya twenty-four hours before the Tuesday declaration lock.",
                    "sensory_perceptions": {
                        "sight": "Certified Case 26-BK-11408 pages neatly stacked beside Maya's 44.1 kHz forensic PDF.",
                        "hearing": "Austin pages riffling over speakerphone, then Tarek's dry laugh.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady beside his binder.",
                        "smell": "Clean morning coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 59 Sahara Avenue $100 Carbone bill; Beat 49 Scottsdale Sunset Grill reading Tarek's poison-pill page two."],
                    "emotions": {"surface_emotion": "surgical_psychological_command", "hidden_underlying_emotion": "steady_readiness_for_washington_call"},
                    "needs": ["Put unedited Rio truth, Case 26-BK-11408, and Maya's 18ms splice audit straight onto Diane Okafor's public FTC docket"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Angry at himself for almost skimming past page six over brisket.",
                    "whole_life_pressure": "Two Dallas-bound freight brokers waiting on hold.",
                    "sensory_perceptions": {"sight": "Paragraph 7-B circled twice in red Sharpie on his Austin desk.", "hearing": "Text ping sent to Becker's line producer.", "touch_and_kinesthetics": "Plastic pen cap snapping shut.", "smell": "Diesel lot breeze through open window.", "taste": "Iced tea."},
                    "triggered_memories": ["Dante Morales trying to trap him with a forged notary page in Season 1."],
                    "emotions": {"surface_emotion": "dry_cynical_respect", "hidden_underlying_emotion": "sharp_relief_dodging_hollywood_indemnity"},
                    "needs": ["Keep his freight desk spotless and watch Becker scramble from afar"],
                    "intentions": "Send the crisp rejection text demanding deletion of Paragraph 7-B and get back to dispatching trucks.",
                    "internal_monologue": "Nearly let twenty-five grand blind me to an open indemnity trap. Hate to admit it, but Halek still spots the fine print faster than anybody.",
                    "offscreen_activity": "Texts Glass House Pictures' line producer refusing to sign before 1:00 PM CDT unless Paragraph 7-B is struck and full final-cut factual sign-off is added.",
                },
            ],
        },
        "screenplay_beat": {"script": s204},
        "player_handoff": {
            "active_dilemma": "Tarek shut down Becker's Austin indemnity shield and Jonah shut down Chicago; now Diane Okafor convenes the Monday afternoon FTC call twenty-four hours before Tuesday's 5:00 PM EDT declaration cutoff.",
            "prompt": "Go live with FTC Deputy Director Diane Okafor, Miriam Cho, and Priya Subramanian to counter Grant Halstead's Section 18 disqualification motion using unedited daylight truth.",
        },
    }
    beats.append((p204, b204))

    return beats


def _build_beats_205_208() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 205: Unedited on the Public Docket
    # (Mon Mar 22, 2027, 2:15 PM MST / 5:15 PM EDT / 2:15 PM PDT / 21:15 UTC)
    # =========================================================================
    p205 = (
        "Three hours and forty-five minutes later at Monday, March 22 at 2:15 PM MST (5:15 PM EDT in Washington and New York, 2:15 PM PDT in Sunnyvale, 21:15 UTC), twenty-four hours before Diane Okafor's Tuesday five p.m. Eastern witness cutoff, I sit before my laptop in my quiet Phoenix kitchen beside my certified Nevada bankruptcy packet and connect live with FTC Deputy Staff Director Diane Okafor, Miriam Cho at Chambers Street, and Priya Subramanian beside Maya in Sunnyvale. "
        "Instead of taking Grant Halstead's Tuesday noon Scottsdale off-ramp or begging Washington to seal my old twenty twenty-three Vegas past, I click upload on my signed sworn Section Eighteen behavioral-mechanics declaration attaching the complete unedited October twenty twenty-three Rio transcript, my Beat Thirteen Pacific Monthly admission, Maya's signed eighteen-millisecond audio splice audit, AND certified Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight, and put the whole reversal flatly onto the federal record: "
        "\"Skip the damage-control playbook, Ms. Okafor, because I just uploaded my signed preliminary declaration twenty-four hours early with zero redactions. "
        "Instead of hiding my October twenty twenty-three Rio bar clip from Grant Halstead's Section Eighteen motion, I attached the complete unedited sentence straight beside Maya's signed forty-four-point-one-kilohertz splice audit proving an eighteen-millisecond crossfade cut at forty-one seconds AND certified Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight showing Halstead's own Alexandria vendor, Potomac Policy Media LLC, bought zero-release bankruptcy audio alongside Nolan Becker's production company! "
        "Halstead wanted my old Vegas voice on your federal docket; now K Street's own doctored clip sits on your public record as Exhibit A of selective behavioral framing. "
        "Tell Priya and me straight whether that filing survives your APA review tomorrow, and tell us where Halstead swings next once Rio stops working.\""
    )
    s205 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon sun strikes Roman's laptop. On split screen: DIANE OKAFOR in Washington, MIRIAM CHO in Manhattan, PRIYA SUBRAMANIAN and MAYA in Sunnyvale.",
        "",
        "ROMAN",
        "Skip the damage-control playbook, Ms. Okafor, because I just uploaded my signed preliminary declaration twenty-four hours early with zero redactions. Instead of hiding my October twenty twenty-three Rio bar clip from Grant Halstead's Section Eighteen motion, I attached the complete unedited sentence straight beside Maya's signed forty-four-point-one-kilohertz splice audit proving an eighteen-millisecond crossfade cut at forty-one seconds AND certified Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight showing Halstead's own Alexandria vendor, Potomac Policy Media LLC, bought zero-release bankruptcy audio alongside Nolan Becker's production company! Halstead wanted my old Vegas voice on your federal docket; now K Street's own doctored clip sits on your public record as Exhibit A of selective behavioral framing. Tell Priya and me straight whether that filing survives your APA review tomorrow, and tell us where Halstead swings next once Rio stops working. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "roman_phoenix_apartment_kitchen", "emotional": "surgical_psychological_command -> calm_public_docket_resolve", "knowledge_gained": "filed_unedited_rio_declaration_splice_audit_and_bk_11408_onto_public_ftc_docket"}, "Roman files unedited Rio admissions, Maya's splice audit, and Case 26-BK-11408 straight onto the public FTC record")
        + " "
        + sc("W", "object", "obj_ftc_section18_declaration", 75, {"spatial_location": "ftc_bcp_public_rulemaking_docket_2027_bd_04", "functional_or_digital_state": "sworn_roman_halek_declaration_attaching_unedited_rio_transcript_18ms_splice_audit_and_nevada_bk_11408"}, "Roman's complete unedited declaration and splice proof enter the public FTC rulemaking docket"),
        "",
        "Diane Okafor scans the incoming ECF timestamp on her secondary Washington monitor, allowing one brief, razor-dry smile.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Clever procedural judo, Mr. Halek. Under Section Eighteen, an adversary who submits selectively spliced third-party bankruptcy audio while demanding witness disqualification just handed my rulemaking staff an airtight evidentiary rebuttal! Our Chairman's office accepts both your declaration and Ms. Subramanian's telemetry exhibit cleanly into the public record, and ICPA's Rio smear loses its procedural teeth the minute reporters pull Case Twenty-Six-B-K-one-one-four-zero-eight! "
        + sc("M", "person_or_agent", "npc_diane_okafor", 50, {"emotional": "clinical_civil_service_steel -> sharp_unsentimental_respect", "knowledge_gained": "potomac_policy_media_bought_zero_release_bankruptcy_audio_and_spliced_18ms_cut"}, "Diane Okafor accepts Roman's and Priya's filings and confirms K Street's Rio smear lost procedural teeth")
        + " "
        + sc("N", "rule_or_effect", "trg_s4_kstreet_rio_clip_smear", 50, {"activation_status": "firing", "intensity_level": "unedited_rio_transcript_and_bk_11408_neutralize_icpa_clip_disqualification_triggering_pivot"}, "Roman invokes the scope exception of trg_s4_kstreet_rio_clip_smear placing complete unedited Rio truth and splice forensics onto the public FTC record", trigger_id="trg_s4_kstreet_rio_clip_smear"),
        "",
        "Diane Okafor taps her blue federal folder twice, immediately extinguishing any victory lap.",
        "",
        "DIANE OKAFOR (ON SCREEN)",
        "Do not misread Washington, though. Grant Halstead doesn't bill forty-two platforms twelve hundred dollars an hour to fold after one docket bounce. Once Rio stops working tonight, expect ICPA to pivot tomorrow toward an Administrative Procedure Act bias challenge targeting Ms. Subramanian's San Jose whistleblower immunity AND quiet congressional oversight inquiries asking whether FTC staff coordinated witness timelines with Pacific Monthly! "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "roman_and_priya_declarations_accepted_icpa_pivoting_to_apa_bias_and_hill_oversight"}, "FTC accepts declarations while warning of Halstead's imminent APA and House Commerce oversight pivot", trigger_id="trg_s4_federal_behavioral_rulemaking"),
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Good. Let Halstead file his bias challenge on public paper where my Seattle startup's general counsel can read Judge Carol Takahashi's federal spoliation order right beside it. My telemetry addendum uploads at nine a.m. Pacific tomorrow.",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "And remember, Roman: Tarek capped his pen in Austin and Jonah shut Chicago down, which means Nolan Becker is cornered in Scottsdale right before Pacific Monthly's four p.m. corporate board vote tomorrow. Expect Becker to come hunting you one last time in the morning.",
    ])
    b205 = {
        "turn_metadata": {
            "beat_id": 205,
            "scene_title": "Unedited on the Public Docket",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-22T21:15:00Z",
            "in_world_day_label": "Monday, Mar 22, 2027 - 2:15 PM MST / 5:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 204 (2027-03-22T17:30Z -> 21:15Z = Mon Mar 22, 2:15 PM MST / 5:15 PM EDT / 2:15 PM PDT).",
            "why_cut_here": "Cuts right as Diane Okafor validates Roman's unedited judo filing yet warns of Halstead's imminent APA/congressional oversight pivot while Miriam flags Becker's cornered move tomorrow morning.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to neutralize K Street's Rio clip without lying or stepping off the docket; Diane Okafor wants an APA-proof record while warning truthfully about Capitol Hill escalation.",
                    "what_if_they_fail": "Halstead pivots successfully to congressional oversight and APA bias challenges that crush Priya's testimony and drag West 23rd Street into Hill subpoenas.",
                    "why_now": "Twenty-four hours before Tuesday's 5 PM EDT declaration deadline and West 23rd's 4 PM EDT corporate board vote.",
                },
                "value_charge_flip": "ftc_credibility: threatened -> inverted_but_scope_widens",
                "active_opposition_and_clock": "Grant Halstead pivoting from Rio smears to APA bias challenges and House Commerce Subcommittee oversight + Nolan Becker cornered in Scottsdale.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning the Rio clip round cleanly immediately pushes K Street to higher, colder institutional weapons (APA court challenges and congressional oversight). SHOULD: Turning an adversary's manipulation into public Exhibit A holds firm only if every firewall stays spotless.",
            "pressure_and_dilemma": "Standing on the public docket secures consumer-protection rulemaking yet invites both Hill oversight onto West 23rd Street and Becker's last desperate Scottsdale gambit.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Okafor warns explicitly that Halstead will probe for any hint of witness-timeline coordination between FTC staff and Pacific Monthly."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Roman and Priya's declarations enter the public Section 18 docket ahead of Tuesday 5 PM EDT."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Miriam warns that losing Tarek and Jonah leaves Becker cornered right before tomorrow's Manhattan vote."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Scope exception fires cleanly: filing complete unedited Rio truth + 18ms splice audit + Case 26-BK-11408 strips K Street's clip of disqualification bite, forcing an APA pivot."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Bankruptcy Case 26-BK-11408 now sits on public federal paper linking Glass House Pictures directly to Potomac Policy Media's archival broker."},
            ],
            "who_knows_what": {
                "npc_diane_okafor": {
                    "knows": ["Roman filed complete unedited Rio admissions, Maya's 18ms splice audit, and Case 26-BK-11408", "Potomac Policy Media bought zero-release bankruptcy audio alongside Glass House Pictures", "ICPA will likely pivot to APA bias challenges and Hill oversight"],
                    "falsely_believes": ["Halstead will need at least a full week to organize a House Commerce Subcommittee inquiry"],
                    "hides": ["Genuine admiration for Roman turning K Street's smear into Exhibit A without a single histrionic sentence"],
                    "must_not_know": ["About Hannah currently spending March 19-25 in Phoenix on logged comp/remote time"],
                    "nested_tom": ["Okafor believes Roman's spotless transparency just saved her May panel's credibility."],
                },
                "npc_miriam_cho": {
                    "knows": ["Tarek rejected Paragraph 7-B", "Jonah refused Chicago cameras", "Roman's FTC declaration is uploaded clean"],
                    "falsely_believes": ["Losing Tarek and Jonah forces Becker to delay his streaming teaser past March"],
                    "hides": ["Sharp vigilance expecting Becker to ambush Roman in Scottsdale tomorrow morning"],
                    "must_not_know": ["That Becker already found another March 2024 figure willing to take $25,000"],
                    "nested_tom": ["Miriam knows Roman won't hand Becker a single angry soundbite tomorrow."],
                },
            },
            "cause_and_effect": "Tarek shut down Austin and Roman obtained certified Case 26-BK-11408 -> Because Roman files unedited Rio truth beside Maya's splice audit and the bankruptcy schedule straight onto the FTC docket, Diane Okafor neutralizes K Street's clip disqualification while warning of an APA/congressional pivot -> Cornered ahead of Tuesday's 4 PM board vote, Nolan Becker tracks Roman down in Scottsdale Tuesday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_okafor",
                    "obvious_cliche_reaction": "Declares total victory over K Street lobbyists forever.",
                    "original_chosen_reaction": "Credits Roman's procedural judo in two dry sentences, then immediately maps Halstead's colder next moves (APA bias challenge + congressional oversight).",
                    "new_light_reframe": "Maintains HBO *The Wire*/*Succession* realism where beating tactic A simply reveals tactic B.",
                    "voice_fingerprint_check": "Crisp Washington bureau chief voice ('Clever procedural judo', 'twelve hundred dollars an hour', 'Administrative Procedure Act bias challenge').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet certainty from Season 1 Beat 13 and Beat 184: owning your worst past completely removes every handle an adversary tries to grab.",
                    "whole_life_pressure": "Tuesday evening twelve-chair workshop; Hannah flying back east Wednesday morning; waiting on West 23rd's 4 PM board vote tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Green federal upload confirmation stamp on screen, Diane Okafor's crisp blue folder.",
                        "hearing": "Priya's steady Sunnyvale voice over speakers.",
                        "touch_and_kinesthetics": "Ringless left hand resting calm beside the keyboard.",
                        "smell": "Warm laptop vent and clean desert afternoon air.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 184 answering Nikhil Rao's March 2024 Rio impeachment in two flat sentences before Judge Carol Takahashi."],
                    "emotions": {"surface_emotion": "calm_public_docket_resolve", "hidden_underlying_emotion": "watchful_bracing_for_becker_and_hill_oversight"},
                    "needs": ["Hold firm against Becker tomorrow morning and stay strictly clear of Claire's 4 PM board vote"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Rare flicker of professional pleasure watching K Street overreach on a public bankruptcy record.",
                    "whole_life_pressure": "Drafting the April 16 technical panel roster memo for the FTC Commissioners by tomorrow evening.",
                    "sensory_perceptions": {"sight": "Certified Nevada PACER seal glowing on monitor two.", "hearing": "Keyboard clicks from her junior counsel outside her door.", "touch_and_kinesthetics": "Cool desk surface.", "smell": "Paper toner.", "taste": "Mint lozenge."},
                    "triggered_memories": ["Five years of watching tech trade groups intimidate small witnesses out of Washington."],
                    "emotions": {"surface_emotion": "sharp_unsentimental_respect", "hidden_underlying_emotion": "steely_readiness_for_hill_appropriators"},
                    "needs": ["Lock Roman and Priya onto the April 16 panel roster before Halstead files his APA brief"],
                    "intentions": "Finalize the April 16 technical panel invitation letters for Tuesday evening release.",
                    "internal_monologue": "He didn't hire a PR firm or beg for redactions; he put his own worst tape on the public docket beside their splice timestamps. That man belongs on April sixteenth.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold fury beneath tailored charm after losing both Tarek's Paragraph 7-B waiver and Jonah's Chicago chair in forty-eight hours.",
                    "whole_life_pressure": "Streaming network chief expecting a rough-cut trailer drop before Tuesday midnight; West 23rd board voting at 4 PM EDT tomorrow.",
                    "sensory_perceptions": {"sight": "Howard Park's crisp written refusal beside Tarek's text refusing Paragraph 7-B.", "hearing": "Ice clinking in hotel room glass.", "touch_and_kinesthetics": "Tightly gripped phone.", "smell": "Scottsdale resort cedar.", "taste": "Dry gin and tonic."},
                    "triggered_memories": ["Paying a backup March 2024 Vegas contact earlier this month just in case Tarek flaked."],
                    "emotions": {"surface_emotion": "controlled_producer_irritation", "hidden_underlying_emotion": "cold_determination_to_force_roman_hand"},
                    "needs": ["Confront Roman one last time Tuesday morning in Old Town Scottsdale before cutting the trailer loose"],
                    "intentions": "Catch Roman at his usual morning coffee courtyard Tuesday before West 23rd's board convenes.",
                    "internal_monologue": "He torpedoed Austin with Paragraph Seven-B and shut down Chicago. Fine. One last sit-down offer tomorrow morning; if he refuses again, we lock the trailer with March twenty twenty-four's backup voice.",
                    "offscreen_activity": "Confirms his backup March 2024 Rio interview release with his Burbank editor and sets his trailer lock for Tuesday evening.",
                },
            ],
        },
        "screenplay_beat": {"script": s205},
        "player_handoff": {
            "active_dilemma": "Diane Okafor accepted your unedited FTC declaration and splice proof, neutralizing K Street's Rio clip while warning of an APA and congressional pivot; meanwhile Nolan Becker has lost Austin and Chicago right before West 23rd's Tuesday 4 PM vote.",
            "prompt": "Face a cornered Nolan Becker Tuesday morning in Old Town Scottsdale when he drops his silky LA charm.",
        },
    }
    beats.append((p205, b205))

    # =========================================================================
    # BEAT 206: The Courtyard Ultimatum
    # (Tue Mar 23, 2027, 9:20 AM MST / 12:20 PM EDT / 16:20 UTC - Old Town Scottsdale Courtyard)
    # =========================================================================
    p206 = (
        "Nineteen hours and five minutes later at Tuesday, March 23, 2027 at 9:20 AM MST (12:20 PM EDT, 16:20 UTC), bright morning sun crosses an Old Town Scottsdale brick coffee courtyard three blocks south of Ray Mendoza's roastery as I pick up two black drip coffees before prepping tonight's twelve-chair circle. "
        "Nolan Becker steps smoothly out from beside a shaded ficus planter without his stills scout, his smooth Burbank linen poise stripped noticeably thinner after losing Tarek Haddad's Paragraph Seven-B indemnity signature in Austin and receiving Howard Park's formal written refusal from Chicago yesterday afternoon. "
        "Setting my paper cup steadily onto a wrought-iron patio table without stepping back an inch, I recall pushing Greg Halvorsen's forty-five-thousand-dollar check back across cedar in November and meet Becker cold and level: "
        "\"Long week for Glass House Pictures, Mr. Becker. "
        "Howard Park shut Chicago's door over Jonah's Illinois probation monitor, Tarek actually read Paragraph Seven-B of your fourteen-page release before one o'clock Central, and Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight just hit the public FTC rulemaking docket proving Vanguard Archival sold you zero-release Rio drives right alongside Grant Halstead's K Street vendor. "
        "Put away the prestige-documentary pitch and tell me straight what you walked three blocks off Scottsdale Road to threaten this morning.\""
    )
    s206 = "\n".join([
        "EXT. OLD TOWN SCOTTSDALE COFFEE COURTYARD - MORNING",
        "",
        "Bright sun hits brick and wrought iron. NOLAN BECKER, 45, stops two feet across from Roman's paper coffee cup, smooth charm gone razor-thin.",
        "",
        "ROMAN",
        "Long week for Glass House Pictures, Mr. Becker. Howard Park shut Chicago's door over Jonah's Illinois probation monitor, Tarek actually read Paragraph Seven-B of your fourteen-page release before one o'clock Central, and Nevada Bankruptcy Case Twenty-Six-B-K-one-one-four-zero-eight just hit the public FTC rulemaking docket proving Vanguard Archival sold you zero-release Rio drives right alongside Grant Halstead's K Street vendor. Put away the prestige-documentary pitch and tell me straight what you walked three blocks off Scottsdale Road to threaten this morning. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "old_town_scottsdale_coffee_courtyard", "emotional": "calm_public_docket_resolve -> icy_unmovable_boundary"}, "Roman confronts a cornered Nolan Becker calmly in Old Town Scottsdale"),
        "",
        "Becker pulls out an iron chair uninvited.",
        "",
        "NOLAN BECKER",
        "Drop the monk posture, Roman, because you just burned two sources and think you killed a three-million-dollar streaming order! You didn't kill a damn thing! Public sidewalk B-roll outside Scottsdale, San Jose, and Sky Harbor is already cleared by fair-use counsel, Pacific Monthly's holding board votes in less than four hours on my hundred-eighty-thousand-dollar licensing offer, and you aren't the only man who remembers March twenty twenty-four in Las Vegas! "
        + sc("M", "person_or_agent", "npc_nolan_becker", 75, {"location": "old_town_scottsdale_coffee_courtyard", "emotional": "controlled_producer_irritation -> cold_predatory_frankness", "knowledge_gained": "roman_put_case_26_bk_11408_onto_public_ftc_docket"}, "Becker drops his polite LA veneer and shows cold commercial teeth"),
        "",
        "Becker leans forward over the iron rim.",
        "",
        "NOLAN BECKER",
        "Look at the real board before four o'clock Eastern, Halek. Back in November you pushed Greg Halvorsen's forty-five-grand check across Ray's counter and felt noble. Today you aren't turning down a check; you are turning down your sole chance to keep ten million streaming subscribers from watching 'The Velvet Trap' framed strictly through public Rio tapes, Halvorsen's sidewalk rage, and a March twenty twenty-four insider who actually cashed my check! "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 50, {"activation_status": "firing", "intensity_level": "becker_issues_final_20min_sitdown_ultimatum_threatening_march_2024_backup_source"}, "Becker delivers his final on-camera ultimatum hinting at a paid March 2024 backup witness", trigger_id="trg_s4_documentary_spotlight_temptation"),
        "",
        "NOLAN BECKER",
        "Give me one honest twenty-minute sit-down outside Ray's roastery before noon, zero money, zero students on lens, and you shape your own story ahead of Washington. Walk away again, and my rough-cut trailer drops on trade feeds tonight before you even stack tonight's twelve chairs! Last ask, Roman.",
        "",
        "Silence stretches three crisp beats as Becker pushes back from the table.",
        "",
        "NOLAN BECKER",
        "Fine. Keep pretending silence beats ten million viewers, maestro. Enjoy your twelve folding chairs tonight, because when the trades light up at eight o'clock, nobody in Washington or Manhattan is going to care how polite your roastery looks.",
    ])
    b206 = {
        "turn_metadata": {
            "beat_id": 206,
            "scene_title": "The Courtyard Ultimatum",
            "location_id": "old_town_scottsdale_coffee_courtyard",
            "in_world_timestamp": "2027-03-23T16:20:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 9:20 AM MST / 12:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 5 minutes",
            "calendar_check": "Advances monotonically +19h05m from Beat 205 (2027-03-22T21:15Z -> 2027-03-23T16:20Z = Tue Mar 23, 9:20 AM MST / 12:20 PM EDT).",
            "why_cut_here": "Cuts right as Roman refuses Becker's final zero-cash twenty-minute sit-down ultimatum in silence, and Becker reveals he already paid a backup March 2024 insider and will drop his rough-cut trailer tonight.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nolan Becker wants a 20-minute Roman sit-down to elevate his series; Roman refuses to trade unperformed craft for streaming narrative control.",
                    "what_if_they_fail": "Refusing guarantees Becker drops his sensationalized rough-cut trailer tonight featuring public Rio tapes, Sky Harbor sidewalk footage, and a paid March 2024 insider.",
                    "why_now": "Pacific Monthly's corporate holding board votes in under four hours (4:00 PM EDT), and Becker's Burbank trailer locks tonight.",
                },
                "value_charge_flip": "image_control: offered -> rejected_cleanly",
                "active_opposition_and_clock": "Nolan Becker's tonight rough-cut trailer drop + paid mystery March 2024 insider + West 23rd's 4:00 PM EDT corporate board vote.",
                "someone_behaves_badly": "Nolan Becker pulls up a chair uninvited, drops all LA politeness ('Drop the monk posture'), and explicitly threatens Roman with public Sky Harbor footage and a paid March 2024 insider.",
            },
            "core_problem": "IS: Even stripping money off the table, Becker pitches the subtler temptation of 'narrative self-defense' (sit down for 20 minutes so others don't define you). SHOULD: Performing for a streaming lens to control your image is just wearing the Beat 1 Vegas blazer in higher resolution.",
            "pressure_and_dilemma": "Sit for 20 minutes and feed Becker's spotlight machine, or refuse cleanly and absorb tonight's hostile rough-cut trailer drop in broad daylight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Becker reveals he shot public sidewalk B-roll near Sky Harbor and awaits West 23rd's 4 PM EDT board vote."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Becker confirms Roman's Case 26-BK-11408 FTC docket upload stung, yet pivots to fair-use public clips."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Fires at peak heat: Becker drops the $40k cash pitch for pure ego/self-defense temptation, and Roman refuses again."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Becker links Vanguard Archival's public FTC exposure straight into tonight's trailer escalation."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Becker counts down under four hours to Pacific Monthly's $180k corporate holding board vote."},
            ],
            "who_knows_what": {
                "npc_nolan_becker": {
                    "knows": ["Tarek rejected Paragraph 7-B", "Jonah refused via Howard Park", "Case 26-BK-11408 is on the FTC docket", "Roman refused his final 20-minute sit-down", "A backup March 2024 figure already signed his release"],
                    "falsely_believes": ["Pacific Monthly's holding company CFO will override Claire Bennett for $180,000 at 4 PM EDT"],
                    "hides": ["Exact identity of the March 2024 backup insider who cashed his $25,000 check"],
                    "must_not_know": ["That Claire and Arthur have airtight charter leverage to defeat his $180k board vote at 4 PM EDT"],
                    "nested_tom": ["Becker realizes Roman's refusal isn't a negotiating tactic; he genuinely won't perform for a lens."],
                },
            },
            "cause_and_effect": "Tarek and Jonah shut Becker out and Roman filed Case 26-BK-11408 on the FTC docket in Beats 204-205 -> Because Becker is cornered, he confronts Roman directly in Old Town Scottsdale dropping his polite mask and offering one final 20-minute self-defense sit-down -> Roman refuses silently, guaranteeing Becker triggers tonight's rough-cut trailer drop right after West 23rd's 4 PM EDT board vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nolan_becker",
                    "obvious_cliche_reaction": "Gives up gracefully and respects Roman's principles.",
                    "original_chosen_reaction": "Drops the smooth LA charm entirely ('Drop the monk posture'), mocks Beat 60's Halvorsen check, and pivots smoothly from cash bribery to ego/self-defense blackmail.",
                    "new_light_reframe": "Exposes the real ruthless appetite underneath prestige documentary packaging.",
                    "voice_fingerprint_check": "Sharp Hollywood producer pivot ('fair-use counsel', 'three-million-dollar streaming order', 'Watch the trades at eight o'clock').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition that Becker's 'shape your own story' pitch is identical to Beat 1's Vegas frame game; refusing to engage denies Becker even a reaction shot.",
                    "whole_life_pressure": "Waiting on Claire Bennett's 4:15 PM EDT recorded check-in after West 23rd's corporate board vote.",
                    "sensory_perceptions": {
                        "sight": "Becker's knuckles resting flat on green wrought iron, sun glaring off brick pavers.",
                        "hearing": "Crosswalk chirp on Scottsdale Road, crisp edge in Becker's lowered voice.",
                        "touch_and_kinesthetics": "Warm paper coffee cup steady in his ringless left hand.",
                        "smell": "Roasted espresso and hot brick.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 check cleanly back across Ray's cedar counter."],
                    "emotions": {"surface_emotion": "icy_unmovable_boundary", "hidden_underlying_emotion": "sharp_curiosity_about_who_from_march_2024_signed_becker_check"},
                    "needs": ["Keep his hands completely off West 23rd's 4 PM vote and prepare for tonight's twelve chairs"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nolan_becker",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely stung that neither $40,000 nor image-control vanity moved Roman an inch.",
                    "whole_life_pressure": "Burbank editor waiting on green light to drop the 3-minute trade rough-cut tonight.",
                    "sensory_perceptions": {"sight": "Roman looking straight past his shoulder toward the crosswalk without blinking.", "hearing": "Passing traffic.", "touch_and_kinesthetics": "Hot wrought iron beneath his palms.", "smell": "Coffee and desert heat.", "taste": "Dry mouth from anger."},
                    "triggered_memories": ["Every previous documentary subject who broke within five minutes once warned somebody else would narrate their past."],
                    "emotions": {"surface_emotion": "cold_predatory_frankness", "hidden_underlying_emotion": "bruised_ego_masked_as_commercial_certainty"},
                    "needs": ["Drop tonight's rough-cut trade trailer before Roman's FTC filing owns the narrative"],
                    "intentions": "Text Burbank immediately to lock the 3-minute trade teaser for 8 PM MST / 11 PM EDT.",
                    "internal_monologue": "He didn't even give me an angry quote to paraphrase. Fine. Let's see how steady he stays when that Sky Harbor sidewalk clip and the two-fourteen mark hit the trades tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Steeling herself for a bruising 4:00 PM EDT corporate holding board meeting with zero illusions about budget retaliation.",
                    "whole_life_pressure": "Holding company CFO already circulated a Q2 cost-reduction spreadsheet beside Becker's $180k term sheet.",
                    "sensory_perceptions": {"sight": "Pacific Monthly editorial charter open beside Arthur Glick's legal memo on West 23rd.", "hearing": "Elevator chime outside Conference Room A.", "touch_and_kinesthetics": "Cool leather binder.", "smell": "Sharpie ink and black coffee.", "taste": "Cold espresso."},
                    "triggered_memories": ["Refusing Alder's retraction demand at 9:58 AM in Season 3."],
                    "emotions": {"surface_emotion": "iron_editorial_command", "hidden_underlying_emotion": "grim_acceptance_of_coming_q2_budget_cuts"},
                    "needs": ["Kill Becker's $180k licensing deal cleanly at 4:00 PM EDT while keeping Hannah's solo Washington/Brussels beat alive"],
                    "intentions": "Walk into the 4:00 PM EDT boardroom with Arthur Glick and invoke the masthead editorial-independence charter.",
                    "internal_monologue": "They are going to punish my Q2 travel line by thirty percent for saying no to a hundred eighty grand. Pay the price and keep the masthead clean.",
                    "offscreen_activity": "Enters the holding company's 4:00 PM EDT boardroom with Arthur Glick to formally invoke Pacific Monthly's editorial charter against Becker's $180k deal.",
                },
            ],
        },
        "screenplay_beat": {"script": s206},
        "player_handoff": {
            "active_dilemma": "You refused Nolan Becker's final 20-minute sit-down ultimatum in silence, guaranteeing a rough-cut trade trailer drops tonight featuring a mystery March 2024 insider; now West 23rd Street's 4:00 PM EDT corporate board vote has just closed.",
            "prompt": "Join Pacific Monthly's formal 4:15 PM EDT recorded legal bridge with Claire Bennett, Arthur Glick, and Hannah Cole to hear the board's verdict and its real cost.",
        },
    }
    beats.append((p206, b206))

    # =========================================================================
    # BEAT 207: Four O'Clock on West Twenty-Third
    # (Tue Mar 23, 2027, 1:15 PM MST / 4:15 PM EDT / 20:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p207 = (
        "Three hours and fifty-five minutes later at Tuesday, March 23 at 1:15 PM MST (4:15 PM EDT, 20:15 UTC), fifteen minutes after Pacific Monthly's corporate holding board concluded its four o'clock vote in Manhattan and forty-five minutes before Diane Okafor's five p.m. Eastern FTC filing cutoff closes, I sit alone at my Phoenix kitchen oak beside my four-thousand-two-hundred-eighty-dollar checking ledger and join Pacific Monthly's formal recorded ethics bridge with Claire Bennett, General Counsel Arthur Glick, and Hannah Cole dialing strictly from her separate downtown Phoenix co-working booth. "
        "Keeping my own legal lane completely off West Twenty-Third's tape while giving Arthur the exact public docket timestamp he needs for his conflict log, I speak flatly onto the blinking recorder: "
        "\"Roman Halek on your recorded ethics bridge at four-fifteen Eastern, Claire, Arthur, Hannah, alone at my Phoenix table with zero private tips crossing your wall. "
        "Strictly for Arthur's public-record compliance file: my sworn Section Eighteen FTC behavioral-mechanics declaration and certified public court exhibits are already timestamped on the federal docket ahead of five o'clock, and I refused Nolan Becker's final twenty-minute camera ask in Scottsdale this morning with zero deal signed. "
        "Now give me West Twenty-Third Street's formal outcome from the four o'clock boardroom straight, Claire, and do not hide what killing Glass House Pictures just cost your desk.\""
    )
    s207 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - AFTERNOON",
        "",
        "Afternoon glare crosses plain oak beside Roman's $4,280 ledger. On recorded speakerphone: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.).",
        "",
        "ROMAN",
        "Roman Halek on your recorded ethics bridge at four-fifteen Eastern, Claire, Arthur, Hannah, alone at my Phoenix table with zero private tips crossing your wall. Strictly for Arthur's public-record compliance file: my sworn Section Eighteen FTC behavioral-mechanics declaration and certified public court exhibits are already timestamped on the federal docket ahead of five o'clock, and I refused Nolan Becker's final twenty-minute camera ask in Scottsdale this morning with zero deal signed. Now give me West Twenty-Third Street's formal outcome from the four o'clock boardroom straight, Claire, and do not hide what killing Glass House Pictures just cost your desk. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "roman_phoenix_apartment_kitchen", "emotional": "icy_unmovable_boundary -> grounded_institutional_clarity"}, "Roman confirms spotless FTC filing and Becker refusal onto Arthur Glick's formal tape"),
        "",
        "Claire Bennett exhales once on the Manhattan line, tired, dry, and completely unbowed.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Glass House Pictures' one-hundred-eighty-thousand-dollar licensing and Washington-access deal is officially dead as of four-oh-eight Eastern, Mr. Halek. Arthur and I invoked Section Four of Pacific Monthly's masthead ethics charter AND our active bi-coastal firewall filing; our corporate parent could not overrule editorial independence during live federal rulemaking without triggering a newsroom walkout! "
        + sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "iron_editorial_command -> bruised_unbowed_victory", "knowledge_gained": "killed_becker_180k_board_deal_at_cost_of_30_percent_q2_travel_budget_cut"}, "Claire kills Becker's $180k corporate deal using West 23rd's ethics charter")
        + " "
        + sc("N", "rule_or_effect", "trg_s4_docuseries_source_crossfire", 50, {"activation_status": "firing", "intensity_level": "180k_west_23rd_licensing_killed_q2_travel_slashed_30_percent_becker_pivoting_to_solo_trailer"}, "Claire defeats the $180k West 23rd board bid at steep Q2 budget cost, neutralizing live newsroom access", trigger_id="trg_s4_docuseries_source_crossfire"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Now hear the real invoice our holding company handed me ten seconds later, Hannah, because nobody gets a free win in New York media: to absorb Season Three's lingering Alder insurer friction without Becker's check, corporate just slashed West Twenty-Third's Q-two investigative travel and freelance budget by thirty percent! I have to pull Samira Patel off the Brussels leg to cover domestic desk gaps, which means you are carrying both Washington AND Brussels solo on economy fares and shoestring hotels starting Monday! "
        + sc("W", "object", "obj_becker_180k_licensing_offer", 75, {"spatial_location": "west_23rd_board_minutes_rejected", "functional_or_digital_state": "formally_rejected_by_editorial_charter_q2_investigative_travel_budget_cut_30_percent"}, "West 23rd formally kills Becker's $180k offer while absorbing a 30% Q2 travel budget slash"),
        "",
        "HANNAH (V.O.)",
        "I have slept in worse economy hotels than Brussels, Claire, and carrying Washington solo beats having Nolan Becker's boom mic leaning over my notepad by ten thousand miles! Put my train receipts on the budget line and keep Samira sharp on New York; my Wednesday morning flight lands at LaGuardia at five-twenty Eastern so I am at my desk Thursday at eight! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "composed_morning_clarity -> fierce_unbought_resolve", "knowledge_gained": "west_23rd_killed_becker_deal_carrying_washington_brussels_solo_on_30_percent_budget_cut"}, "Hannah absorbs the solo Washington/Brussels shoestring mandate without flinching"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Firewall compliance verified spotless across all four days, Mr. Halek. Enjoy your Tuesday workshop; call my ethics desk immediately if Becker's trade trailer tries using Pacific Monthly trademarks tonight.",
    ])
    b207 = {
        "turn_metadata": {
            "beat_id": 207,
            "scene_title": "Four O'Clock on West Twenty-Third",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-23T20:15:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 1:15 PM MST / 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h55m from Beat 206 (2027-03-23T16:20Z -> 20:15Z = Tue Mar 23, 1:15 PM MST / 4:15 PM EDT).",
            "why_cut_here": "Cuts cleanly on a classic 'yes, at a steep real cost' turn: West 23rd kills Becker's $180k licensing deal, yet corporate slashes Q2 travel 30% leaving Hannah carrying Washington and Brussels solo while Becker prepares tonight's trailer.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Hannah want to keep Glass House Pictures out of West 23rd's notebooks; the holding company wants $180k or equivalent Q2 budget blood.",
                    "what_if_they_fail": "Even winning costs 30% of Q2 travel, pulls Samira Patel off Brussels, and leaves Hannah flying solo across two continents on shoestring fares.",
                    "why_now": "Fifteen minutes after the 4:00 PM EDT corporate holding board vote and forty-five minutes before the 5:00 PM EDT FTC filing cutoff.",
                },
                "value_charge_flip": "editorial_independence: saved / operational_margin: slashed_30_percent",
                "active_opposition_and_clock": "30% Q2 corporate travel slash on West 23rd + Hannah's Wednesday morning flight east + Becker's 8 PM MST trade trailer drop.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Institutional ethics victories in real journalism never come free; rejecting $180k leaves real budget scars straight on Hannah's back. SHOULD: Carrying Washington and Brussels solo on economy fares still beats turning journalism into streaming spectacle.",
            "pressure_and_dilemma": "Hannah and Roman both defended their craft without taking a single dollar of tainted money, yet both enter April leaner, stretched, and directly in K Street's and Becker's sights.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Claire directly cites the active bi-coastal firewall filing to defeat the $180k parent-board deal; Arthur certifies 100% spotless compliance."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Roman's declaration is locked ahead of 5 PM EDT while Hannah commits to covering Washington and Brussels solo."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker is locked out of Ray's roastery, Austin, Chicago, and West 23rd's notebooks, leaving only his public-sidewalk and backup-source trailer tonight."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "active_latent", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Spotless West 23rd compliance denies Grant Halstead an easy conflict headline even as K Street prepares its APA/Hill strike."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "The $180k West 23rd licensing front is formally defeated at the real cost of a 30% Q2 travel budget cut."},
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Becker's $180k deal is formally dead", "Corporate cut Q2 investigative travel by 30%", "Samira Patel stays domestic while Hannah carries Washington/Brussels solo"],
                    "falsely_believes": ["Killing the $180k deal keeps West 23rd Street completely outside congressional oversight this spring"],
                    "hides": ["Deep pride in Hannah's immediate, zero-complaint readiness to fly solo on shoestring budgets"],
                    "must_not_know": ["That House Commerce Subcommittee staff are preparing an oversight inquiry touching West 23rd press scheduling"],
                    "nested_tom": ["Claire knows Hannah is worth ten corporate licensing checks."],
                },
                "npc_hannah": {
                    "knows": ["West 23rd killed Becker's $180k deal", "She now carries Washington and Brussels solo on 30% tighter Q2 travel", "Her flight back to LGA leaves tomorrow morning"],
                    "falsely_believes": ["Becker's trailer tonight won't have any personal footage connecting her directly to Roman in Phoenix"],
                    "hides": ["Quiet fatigue knowing April just got twice as hard right before leaving Arizona tomorrow"],
                    "must_not_know": ["That Becker's scout captured a telephoto public-sidewalk shot of her and Roman leaving Sky Harbor Terminal 4"],
                    "nested_tom": ["Hannah knows Roman respects her choice not to complain about budget cuts."],
                },
            },
            "cause_and_effect": "Claire invoked West 23rd's editorial charter and active firewall at 4:00 PM EDT -> Because she defeated Becker's $180k offer, corporate slashes Q2 travel by 30% forcing Hannah solo across Washington and Brussels while Roman's FTC declaration locks cleanly -> Sets up Beat 208's quiet Tuesday evening farewell shattered by three simultaneous Act I cliffhanger bombs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Dramatically threatens to quit journalism or asks Roman to move to Manhattan.",
                    "original_chosen_reaction": "Shrugs off the 30% Q2 budget cut in one crisp sentence ('I have slept in worse economy hotels than Brussels') and locks her Thursday 8 AM desk arrival cleanly.",
                    "new_light_reframe": "Honors Hannah's unbreakable Season 1-3 grit and adult craft parity.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('Put my train receipts on the budget line', 'carrying Washington solo beats having Nolan Becker's boom mic leaning over my notepad').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet awe watching Claire and Hannah eat real institutional costs without asking anyone for charity.",
                    "whole_life_pressure": "Running Tuesday night's twelve-chair Scottsdale workshop cleanly at 6:00 PM before meeting Hannah on the courtyard bench.",
                    "sensory_perceptions": {
                        "sight": "Modest $4,280 checking balance on his open notepad beside plain oak.",
                        "hearing": "Click of Arthur Glick's ethics recorder ending cleanly.",
                        "touch_and_kinesthetics": "Warm desert air stirring through the kitchen screen.",
                        "smell": "Clean cedar and plain black coffee.",
                        "taste": "Dry afternoon air.",
                    },
                    "triggered_memories": ["Beat 179 West 23rd absorbing real $250k insurer deductibles without blinking."],
                    "emotions": {"surface_emotion": "grounded_institutional_clarity", "hidden_underlying_emotion": "deep_unspoken_respect_for_hannah_and_claire"},
                    "needs": ["Run tonight's twelve-chair workshop cleanly and spend one honest hour with Hannah before her Wednesday flight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_grant_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Zero emotional attachment to the lost Rio round; pivots coldly to federal appellate and congressional machinery.",
                    "whole_life_pressure": "Filing ICPA's APA bias challenge before midnight and confirming House Commerce Subcommittee staff language.",
                    "sensory_perceptions": {"sight": "Draft APA bias motion glowing on his K Street laptop back in Washington.", "hearing": "DC rain against ninth-floor glass.", "touch_and_kinesthetics": "Crisp cufflinks.", "smell": "Fresh leather and espresso.", "taste": "Mineral water."},
                    "triggered_memories": ["Watching Diane Okafor accept Roman's bankruptcy docket yesterday afternoon."],
                    "emotions": {"surface_emotion": "clinical_beltway_execution", "hidden_underlying_emotion": "cold_professional_respect_for_roman_counterpunch"},
                    "needs": ["Disqualify Priya under APA neutrality standards and trigger House Commerce oversight on FTC/press scheduling"],
                    "intentions": "File ICPA's APA challenge and finalize House Commerce Subcommittee staff notice before evening.",
                    "internal_monologue": "He beat Potomac Policy Media on a Nevada bankruptcy slip. Let's see how well twelve folding chairs handle a House Commerce Subcommittee inquiry and a federal APA challenge.",
                    "offscreen_activity": "Files ICPA's emergency APA bias challenge against Priya Subramanian and briefs allied House Commerce Subcommittee counsel on FTC witness-vetting oversight.",
                },
            ],
        },
        "screenplay_beat": {"script": s207},
        "player_handoff": {
            "active_dilemma": "West 23rd killed Becker's $180k licensing deal at the real cost of a 30% Q2 travel slash leaving Hannah solo across Washington and Brussels; now Tuesday night's twelve-chair workshop wraps as 8:00 PM MST approaches.",
            "prompt": "Sit beside Hannah on the quiet Scottsdale courtyard bench after Tuesday's workshop before her Wednesday morning flight east as Washington, K Street, and Los Angeles all strike simultaneously.",
        },
    }
    beats.append((p207, b207))

    # =========================================================================
    # BEAT 208: Season 4 Act I Cliffhanger: The April Panel & The Rough Cut
    # (Tue Mar 23, 2027, 7:45 PM MST / 10:45 PM EDT / 2027-03-24T02:45:00Z)
    # =========================================================================
    p208 = (
        "Six hours and thirty minutes later at Tuesday, March 23, 2027 at 7:45 PM MST (10:45 PM EDT, Wednesday 02:45 UTC), cool desert evening settles over the quiet brick courtyard bench outside Ray Mendoza's alley after our Tuesday twelve-chair workshop wrapped cleanly with Kyle, Evan Prieto, Marcus, and even Walter walking out steady with zero cameras anywhere near Ray's glass. "
        "Hannah sits beside me in her dark jacket holding a paper cup of hot mint tea before her Wednesday morning economy flight back to LaGuardia, both of our phones resting face-down on the cedar bench between us beside my ringless left hand and our modest four-thousand-two-hundred-eighty-dollar reality. "
        "Looking across the quiet brick courtyard without checking a watch or spinning a single fairy tale about how hard April is about to get, I speak low and dry right before our screens light up at eight o'clock: "
        "\"Twelve chairs cleared clean, Walter stayed through the whole ninety minutes without checking his phone once, and Ray's alley stayed camera-free all week. "
        "You fly back to LaGuardia at sunrise carrying Washington and Brussels solo on thirty percent less budget, I still have forty-two hundred eighty bucks in checking, and five days in Phoenix went by too fast. "
        "Before Nolan Becker's eight o'clock trade clock strikes and Washington sends whatever comes next, tell me straight on this quiet bench whether flying without instruments still beats every glossy offer we just turned down.\""
    )
    s208 = "\n".join([
        "EXT. SCOTTSDALE COURTYARD BENCH - NIGHT",
        "",
        "Cool desert evening settles over brick and warm alley bulbs. HANNAH holds mint tea beside Roman's ringless hand as both phones rest face-down on wood.",
        "",
        "ROMAN",
        "Twelve chairs cleared clean, Walter stayed through the whole ninety minutes without checking his phone once, and Ray's alley stayed camera-free all week. You fly back to LaGuardia at sunrise carrying Washington and Brussels solo on thirty percent less budget, I still have forty-two hundred eighty bucks in checking, and five days in Phoenix went by too fast. Before Nolan Becker's eight o'clock trade clock strikes and Washington sends whatever comes next, tell me straight on this quiet bench whether flying without instruments still beats every glossy offer we just turned down. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_courtyard_bench", "emotional": "grounded_institutional_clarity -> serene_braced_parity"}, "Roman closes Tuesday's twelve-chair workshop cleanly beside Hannah before her Wednesday flight"),
        "",
        "Hannah rests one warm hand briefly atop his ringless wrist, smiling dryly in the porch glow.",
        "",
        "HANNAH",
        "Every single day of the week, Halek. Turning down forty grand in Scottsdale and killing a hundred eighty grand on West Twenty-Third left both of us broke, tired, and completely unbought, which turns out to be the only way I still recognize myself in a mirror. Keep your wall spotless while I hit Washington Thursday, and do not let K Street drag you off those twelve chairs.",
        "",
        "At 7:58 PM MST, three rapid alerts buzz across both phones simultaneously on the cedar bench.",
        "",
        "DIANE OKAFOR (TEXT)",
        "OFFICIAL FTC NOTICE: You and Priya Subramanian are formally locked onto the April 16 Washington DC Behavioral-Design Technical Panel ahead of May rulemaking. Urgent heads-up: ICPA allies on the House Commerce Subcommittee just noticed an oversight inquiry requesting FTC witness-vetting logs AND non-privileged press-scheduling records touching Pacific Monthly! "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 75, {"activation_status": "firing", "intensity_level": "april_16_dc_panel_locked_house_commerce_subcommittee_oversight_inquiry_launched"}, "FTC locks April 16 Washington panel while House Commerce Subcommittee launches oversight inquiry touching Pacific Monthly", trigger_id="trg_s4_federal_behavioral_rulemaking"),
        "",
        "MIRIAM CHO (TEXT)",
        "DOUBLE HIT: Grant Halstead just filed an emergency APA bias challenge trying to disqualify Priya over her San Jose whistleblower immunity, AND Glass House Pictures just dropped a 3-minute leaked rough-cut trailer for 'The Velvet Trap' on LA streaming trades splicing public 2023 Rio audio, Halvorsen's Scottsdale rant, AND a telephoto sidewalk clip of you and Hannah leaving Sky Harbor Terminal 4! "
        + sc("N", "rule_or_effect", "trg_s4_kstreet_rio_clip_smear", 75, {"activation_status": "firing", "intensity_level": "halstead_filed_emergency_apa_bias_challenge_against_priya_plus_hill_oversight_and_sky_harbor_trailer_collision"}, "Halstead's APA bias challenge collides live with Becker's telephoto Sky Harbor trailer drop", trigger_id="trg_s4_kstreet_rio_clip_smear"),
        "",
        "TAREK (TEXT)",
        "Told you Becker didn't need my signature once he got a public-sidewalk lens, partner. Freeze the 2:14 mark of that trade trailer before you fly to Washington: he found somebody from March 2024 who actually took his twenty-five grand.",
        "",
        "Hannah stares straight at the glowing screens beside Roman's unmoving ringless hand, zero panic in her eyes.",
        "",
        "HANNAH",
        "Telephoto shot outside Sky Harbor, a House Commerce inquiry aimed at West Twenty-Third, an APA strike on Priya, and a ghost from March twenty twenty-four sitting at two-fourteen. Looks like April sixteenth in Washington just started early, Roman.",
        "",
        "CUT TO BLACK.",
    ])
    b208 = {
        "turn_metadata": {
            "beat_id": 208,
            "scene_title": "Season 4 Act I Cliffhanger: The April Panel & The Rough Cut",
            "location_id": "scottsdale_courtyard_bench",
            "in_world_timestamp": "2027-03-24T02:45:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 7:45 PM MST / 10:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 30 minutes",
            "calendar_check": "Advances monotonically +6h30m from Beat 207 (2027-03-23T20:15Z -> 2027-03-24T02:45Z = Tue Mar 23, 7:45 PM MST / 10:45 PM EDT).",
            "why_cut_here": "Cuts cleanly to black on a taut, multi-front Season 4 Act I cliffhanger colliding all 5 active triggers: April 16 DC FTC panel locked, House Commerce oversight inquiry touching West 23rd, Halstead's APA challenge against Priya, Becker's Sky Harbor telephoto rough-cut trailer, and Tarek's warning about a paid March 2024 ghost at 2:14.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "K Street and House Commerce allies want to blow up the April 16 panel and intimidate West 23rd; Becker wants a viral trailer hook; Roman and Hannah must protect Priya, the firewall, and the April 16 Washington docket.",
                    "what_if_they_fail": "The telephoto Sky Harbor shot fuels House Commerce claims of witness-press collusion while the mystery March 2024 figure at 2:14 detonates right before Washington.",
                    "why_now": "Tuesday 8:00 PM MST hits hours before Hannah's sunrise flight back to LaGuardia and three weeks before April 16 in Washington D.C.",
                },
                "value_charge_flip": "hard_won_peace: + -> detonated_into_act_two",
                "active_opposition_and_clock": "April 16 Washington FTC panel + House Commerce Subcommittee oversight inquiry + Halstead's APA bias challenge on Priya + Nolan Becker's leaked 3-minute trailer featuring a mystery March 2024 witness at 2:14.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Turning down every check and keeping every firewall legally spotless still cannot stop a telephoto lens outside Sky Harbor and a House Commerce Subcommittee inquiry from colliding on the exact same minute. SHOULD: Only radical daylight proof, zero panic, and identifying the 2:14 March 2024 ghost can carry both coasts intact into Washington.",
            "pressure_and_dilemma": "All 5 active triggers converge into Season 4 Act II (Chunk 16, Beats 209-224): defend Priya's APA neutrality, survive House Commerce oversight without breaching `trg_s2_bicoastal_firewall_pact`, and unmask who from March 2024 cashed Becker's $25,000 check at 2:14.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Collides directly with Becker's telephoto Sky Harbor shot and House Commerce's request for press-scheduling logs touching Pacific Monthly."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "April 16 Washington D.C. FTC panel officially locked alongside a live House Commerce Subcommittee oversight inquiry."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Becker drops his 3-minute 'The Velvet Trap' trade trailer featuring public Rio audio, Sky Harbor footage, and a paid March 2024 insider at 2:14."},
                {"trigger_id": "trg_s4_kstreet_rio_clip_smear", "status": "firing", "targets": ["pc_roman", "npc_grant_halstead", "npc_diane_okafor", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halstead pivots immediately to an emergency APA bias challenge against Priya's 18 U.S.C. 1833(b) testimony plus Hill oversight."},
                {"trigger_id": "trg_s4_docuseries_source_crossfire", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_nolan_becker", "npc_tarek"], "interaction_or_collision": "Tarek flags the paid March 2024 backup witness at 2:14 while Becker's telephoto Sky Harbor clip hands K Street visual ammo against West 23rd."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman and Priya are locked for April 16 in Washington DC", "House Commerce Subcommittee requested non-privileged press-scheduling records touching Pacific Monthly", "Halstead filed an APA bias challenge against Priya", "Becker's 3-minute trailer dropped with a Sky Harbor telephoto shot and a mystery March 2024 witness at 2:14"],
                    "falsely_believes": ["The mystery figure at 2:14 is probably an anonymous ex-student rather than someone central to March 2024"],
                    "hides": ["Fierce quiet steadiness knowing her Arthur Glick travel disclosure sheet was logged before she ever boarded at LaGuardia"],
                    "must_not_know": ["Who exactly sits on camera at the 2:14 mark before they press play in Chunk 16"],
                    "nested_tom": ["Hannah knows Arthur Glick's contemporaneous travel log will be their primary shield against House Commerce."],
                },
                "npc_tarek": {
                    "knows": ["He watched Becker's 3-minute leaked trade trailer and recognized a March 2024 Vegas figure at the 2:14 mark who took Becker's $25,000"],
                    "falsely_believes": ["His warning text finishes his involvement before Washington"],
                    "hides": ["Genuine alarm seeing who Becker actually put on camera at 2:14"],
                    "must_not_know": ["About the House Commerce Subcommittee oversight inquiry hitting Washington tonight"],
                    "nested_tom": ["Tarek knows Roman will recognize the face at 2:14 instantly."],
                },
            },
            "cause_and_effect": "Roman refused Becker's final sit-down, Claire killed the $180k West 23rd deal, and Roman neutralized K Street's Rio clip on the FTC docket -> Because every opponent escalated simultaneously, Diane Okafor locks the April 16 DC panel right as House Commerce launches oversight, Halstead files his APA challenge on Priya, and Becker drops his Sky Harbor telephoto trailer with a paid March 2024 ghost at 2:14 -> CUT TO BLACK arming Season 4 Act II (Chunk 16, Beats 209-224).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Panics at seeing a telephoto shot of them outside Sky Harbor.",
                    "original_chosen_reaction": "Inventories all four converging threats in one crisp journalist sentence with zero panic, grounded by her spotless Arthur Glick travel logs.",
                    "new_light_reframe": "Delivers a taut prestige-TV Act I cliffhanger button that raises every stake cleanly without cheap melodrama.",
                    "voice_fingerprint_check": "Pure Hannah Cole ('broke, tired, and completely unbought', 'Looks like April sixteenth in Washington just started early, Roman').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand wholly steady on warm cedar beside glowing screens; zero Strip panic, full strategic alertness.",
                    "whole_life_pressure": "Season 4 Act I Complete (208 cumulative beats); Chunk 16 (Beats 209-224) armed for Washington DC, Sunnyvale, West 23rd, and the 2:14 March 2024 reveal.",
                    "sensory_perceptions": {
                        "sight": "Three glowing texts on cedar beside Hannah's warm fingers and his untouched ringless left hand.",
                        "hearing": "Quiet desert crickets and distant Scottsdale evening traffic.",
                        "touch_and_kinesthetics": "Cool night air across his shoulders, warm cedar rail.",
                        "smell": "Steeped mint tea and warm alley roast.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 1 blackjack terrace; Beat 13 March 2024 Rio confession; Beat 192 walnut bar napkin."],
                    "emotions": {"surface_emotion": "serene_braced_parity", "hidden_underlying_emotion": "razor_readiness_for_washington_and_214_reveal"},
                    "needs": ["End of Season 4 Act I (Chunk 15, Beat 208) - Season 4 Act II Launchpad ready"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Total clarity under fire: logged travel disclosures and zero breached firewalls keep her spine straight.",
                    "whole_life_pressure": "Sunrise economy flight to LGA; solo Washington/Brussels rulemaking desk on 30% tighter Q2 travel; House Commerce oversight notice.",
                    "sensory_perceptions": {"sight": "Glowing blue alert light crossing Roman's calm face.", "hearing": "Three simultaneous phone buzzes on cedar.", "touch_and_kinesthetics": "Warm paper tea cup.", "smell": "Mint steam and desert night.", "taste": "Warm peppermint tea."},
                    "triggered_memories": ["Logging her March 19-25 travel sheet with Arthur Glick before ever stepping onto her LaGuardia plane."],
                    "emotions": {"surface_emotion": "unflinching_investigative_poise", "hidden_underlying_emotion": "fierce_quiet_solidarity_heading_east"},
                    "needs": ["Get to Manhattan Thursday at eight and confront both House Commerce and Becker's trailer head-on"],
                    "intentions": "Meet April sixteenth with eyes wide open beside Roman.",
                    "internal_monologue": "Telephoto shot from public pavement, House Commerce asking for press logs, and a March twenty twenty-four ghost at two-fourteen. Good thing Arthur stamped my boarding sheet before I left Brooklyn.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s208},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT I CLIFFHANGER (Beat 208): All 5 Season 4 triggers collide simultaneously as Diane Okafor locks Roman and Priya onto the April 16 Washington DC FTC panel, House Commerce Subcommittee launches an oversight inquiry touching West 23rd Street, Grant Halstead files an emergency APA bias challenge against Priya, and Nolan Becker drops a leaked 3-minute 'The Velvet Trap' trailer featuring a Sky Harbor telephoto shot and a mystery March 2024 figure at the 2:14 mark who took $25,000.",
            "prompt": "Season 4 Act II Launchpad (Chunk 16 - Beats 209-224): Unmask who from March 2024 sits at the 2:14 mark of Becker's trailer, defeat Halstead's APA challenge and House Commerce oversight without breaching West 23rd's firewall, and carry twelve honest chairs into April 16 Washington DC.",
        },
    }
    beats.append((p208, b208))

    return beats


def build_chunk_15_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_193_196()
        + _build_beats_197_200()
        + _build_beats_201_204()
        + _build_beats_205_208()
    )


CHUNK_15_ARC_SUMMARY = {
    "chunk_index": 15,
    "beat_range": "193-208",
    "timespan": "2027-03-19T16:15:00Z -> 2027-03-24T02:45:00Z",
    "summary": (
        "Two weeks after Season 3 on the circled March 19-25 Phoenix week (honest checking $4,620 -> $4,280 after $340 certified court copies, zero windfalls), Season 4 Act I collided Washington rulemaking with Hollywood's documentary cut. "
        "Nolan Becker surfaced outside Ray Mendoza's curb while FTC Deputy Director Diane Okafor warned of K Street lobbyist Grant Halstead (ICPA), whose spliced 90-second Oct 2023 Rio clip (planting `trg_s4_kstreet_rio_clip_smear`) froze Priya Subramanian's clean Seattle job prospect even as Becker pitched Pacific Monthly's holding board $180k alongside Tarek's $25k Austin option (planting `trg_s4_docuseries_source_crossfire`). "
        "Roman owned 2023 flatly before twelve chairs, shared raw firewall honesty and an unhurried night with Hannah, shut Chicago via Jonah's Illinois probation, and paired Maya's 18ms splice audit with Valeria's Nevada Bankruptcy Case 26-BK-11408 (zero-release Rio drives sold to both Becker and K Street) to trigger Tarek's Paragraph 7-B refusal and flip the FTC docket. "
        "Claire killed Becker's $180k deal at a 30% Q2 travel cut leaving Hannah solo, closing on Beat 208's cliffhanger: April 16 DC panel locked, House Commerce oversight, Halstead's APA strike on Priya, and Becker's Sky Harbor trailer hiding a paid March 2024 witness at 2:14."
    ),
}


def build_chunk_15_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 4 Act I & Full Cross-Season (Beat 1->208) multi-hop, trigger-collision, and continuity QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_4_act_1_rio_splice_and_bankruptcy_provenance",
            "target_entity": "trg_s4_kstreet_rio_clip_smear",
            "evidence_beats": [13, 184, 185, 195, 196, 198, 203, 205],
            "question": "Trace how Roman, Maya, Dennis, and Valeria linked Grant Halstead's K Street spliced 90-second Rio video to Nolan Becker's Austin footage through public bankruptcy records, and explain how Roman neutralized ICPA's Section 18 disqualification motion in Beat 205.",
            "ground_truth": {
                "forensic_and_austin_link_beats_195_198": "Tarek revealed Becker played him studio-clean Oct 2023 Rio bar audio licensed from a Delaware clearinghouse with the second half of Roman's sentence chopped off (Beat 195); when Grant Halstead dropped the identical 90-second ICPA clip (Beat 196), Maya and Dennis proved a 44.1 kHz mixing-board capture, a 680 Hz Rio ballroom ballast notch, and an exact 18-millisecond crossfade splice at 0:41 (Beat 198).",
                "nevada_bankruptcy_docket_beat_203": "Valeria pulled public U.S. Bankruptcy Court for the District of Nevada Case 26-BK-11408 (Silver State Stage & Tape LLC), proving the trustee auctioned unindexed 2023 Rio master drives 'as-is with ZERO speaker releases' to Wilmington shell Vanguard Archival Licensing LLC, whose mandatory creditor royalty addendum listed exactly two commercial licensees: Glass House Pictures (Becker) and Potomac Policy Media LLC (Halstead's Alexandria vendor).",
                "public_ftc_judo_beat_205": "Rather than hiding his Season 1 Beat 13 / Beat 184 Rio history or taking Halstead's Beat 201 withdrawal off-ramp, Roman voluntarily filed his complete unedited Oct 2023 Rio transcript, Beat 13 Pacific Monthly admission, Maya's signed 18ms splice audit, and certified Case 26-BK-11408 directly onto Diane Okafor's public Section 18 docket, neutralizing K Street's clip disqualification and forcing Halstead to pivot to an APA bias challenge and House Commerce oversight.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_4_act_1_austin_chicago_and_west_23rd_crossfire",
            "target_entity": "trg_s4_docuseries_source_crossfire",
            "evidence_beats": [59, 60, 177, 188, 193, 199, 200, 201, 204, 206, 207],
            "question": "How were Nolan Becker's three external documentary flanks (Chicago/Jonah, Austin/Tarek, and West 23rd Street/$180k corporate board licensing) individually blocked without sentimental speeches or breached firewalls, and what permanent institutional cost did Pacific Monthly absorb in Beat 207?",
            "ground_truth": {
                "chicago_probation_cutoff_beat_200": "Becker offered Jonah Beckwith zero cash (respecting his 12-month Illinois clinical probation from Beat 177/187) and instead pitched Episode Two 'clinical redemption framing' blaming Roman's Vegas past; once Roman connected Becker's footage to pending FTC rulemaking, counsel Howard Park triggered Illinois ethics-monitor restrictions and Jonah refused Becker's editing room cleanly.",
                "austin_paragraph_7b_indemnity_beat_204": "Honoring Tarek's Beat 59/195 unsentimental pragmatism, Roman and Miriam pointed Tarek straight to Paragraph 7-B (Warranties & Indemnification) of Glass House Pictures' 14-page release alongside Case 26-BK-11408's zero-release flaw; realizing Becker's E&O insurer would shift federal/defamation liability directly onto his Austin freight desk and truck note, Tarek capped his pen 25 minutes before his Monday 1:00 PM CDT deadline.",
                "west_23rd_charter_and_30_percent_cost_beats_199_207": "Staying strictly outside West 23rd's corporate board under `trg_s2_bicoastal_firewall_pact`, Roman let Claire Bennett and Arthur Glick defeat Becker's $180,000 licensing and DC-access deal at 4:08 PM EDT Tuesday via Section 4 of Pacific Monthly's editorial charter; realistically, the holding company retaliated by slashing West 23rd's Q2 investigative travel budget by 30% to cover lingering Season 3 Alder insurer friction, pulling Samira Patel off Brussels and leaving Hannah covering Washington and Brussels solo on economy fares.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_ledger_scars_and_twelve_chairs_continuity",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 13, 60, 128, 182, 187, 188, 192, 193, 197, 198, 203, 208],
            "question": "Audit Roman's liquid checking ledger and permanent Season 1-3 scars across Beats 193-208, and explain how Beat 197's Scottsdale workshop echoed Beat 13's Las Vegas refund check.",
            "ground_truth": {
                "checking_ledger_beats_192_to_208": "Closed Season 3 at $3,939 (Beat 192); earned mid-March twelve-chair workshops netted modest solvent checking to $4,620 after Marcus's split and utilities (Beat 193); Monday March 22 Roman paid $340 in certified Clark County bankruptcy copy and verification fees, closing Beat 208 honestly at $4,280 with zero windfalls after refusing both Becker's $40k offer and his Beat 206 zero-cash 20-minute sit-down.",
                "permanent_scars_honored": "Ray Mendoza's $4,200 January padlock scar and strict no-camera roastery rule (Beats 193, 197); Maya's permanent $15k Q1 Biscayne scar and Priya Subramanian's zero-severance Alder termination, part-time Sunnyvale lab survival, and paused Seattle startup interview over Halstead's Section 18 filing (Beats 194, 198); Kyle's realistic 60-90 day Arizona restitution wait (Beat 197); Jonah's 12-month Illinois probation (Beat 200).",
                "beat_13_echo_in_beat_197": "When new student Walter confronted Roman in front of twelve chairs over Halstead's viral Rio clip, Roman owned the 2023 audio flatly without AI-clone excuses and placed $275 cash unconditionally on Ray's cedar counter (directly echoing sliding Gavin's $4,000 cashier's check across glass in Beat 13); Walter pocketed his phone, refused the refund, and stayed through Beat 208's Tuesday workshop.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_4_act_1_five_trigger_cliffhanger_convergence",
            "target_entity": "trg_s4_federal_behavioral_rulemaking",
            "evidence_beats": [186, 188, 192, 196, 201, 202, 207, 208],
            "question": "Identify all 5 active triggers colliding in Beat 208's Season 4 Act I cliffhanger and list the four simultaneous threats that land on Roman and Hannah's Scottsdale courtyard bench at 7:58 PM MST.",
            "ground_truth": {
                "five_active_triggers": "`trg_s2_bicoastal_firewall_pact` (sustained honestly through Beat 202 raw friction and Beat 207 charter defense), `trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`, `trg_s4_kstreet_rio_clip_smear` (planted Beat 196), and `trg_s4_docuseries_source_crossfire` (planted Beat 201).",
                "four_simultaneous_beat_208_threats": "(1) Diane Okafor formally locks Roman and Priya onto the April 16 Washington DC FTC Behavioral-Design Technical Panel while warning that ICPA allies on the House Commerce Subcommittee launched an oversight inquiry seeking FTC witness-vetting logs and non-privileged press-scheduling records touching Pacific Monthly; (2) Grant Halstead files an emergency APA bias challenge targeting Priya's 18 U.S.C. 1833(b) San Jose whistleblower immunity; (3) Nolan Becker drops a leaked 3-minute rough-cut trailer for 'The Velvet Trap' on LA streaming trades splicing public 2023 Rio audio, Halvorsen's Scottsdale rant, and a telephoto public-sidewalk clip of Roman and Hannah leaving Sky Harbor Terminal 4; (4) Tarek warns from Austin to freeze the 2:14 mark because Becker found somebody else from March 2024 who cashed his $25,000 check.",
            },
        },
    ]


SEASON_4_ACT_1_HANDOFF_PREAMBLE = """# Season 4 Act I Complete - Chunk 16 Handoff (Season 4 Act II: Beats 209-224)

> **Season 4 Act I Complete (`Beats 193-208`, Cumulative `208` Beats, `2027-03-19T16:15:00Z` -> `2027-03-24T02:45:00Z`)**
> *The Velvet Routine - Season 4 Act I: The Federal Rulemaking & The Documentary Cut* (`Chunk 15`, Beats `193-208`) launched both Season 4 arcs across Scottsdale, Sunnyvale, Austin, Chicago, Washington D.C., and West 23rd Street during the circled **March 19-25 Phoenix week**, introducing **Nolan Becker (45)** in full scene, **Grant Halstead (48, ICPA Senior Policy Counsel)**, and **Diane Okafor (44, FTC Bureau of Consumer Protection Deputy Staff Director)**. All **5 active conditional triggers** (`trg_s2_bicoastal_firewall_pact`, `trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`, plus newly planted `trg_s4_kstreet_rio_clip_smear` and `trg_s4_docuseries_source_crossfire`) collided head-on in Beat 208's taut four-front cliffhanger launching **Chunk 16 (Beats 209-224)**.

## Season 4 Act I Settled Continuity State (Beats 193-208)
1. **Honest Ledger & Permanent Scars Preserved (Zero Windfalls):**
   - **Roman Halek:** Modest solvent checking moved honestly from `$3,939` (Beat 192) -> `$4,620` (earned mid-March 12-chair workshops net of Marcus's split/utilities, Beat 193) -> **`$4,280`** after `$340` certified Nevada bankruptcy court-clerk copy/verification fees (Beat 203). Twelve chairs stayed intact after Roman offered skeptical new attendee **Walter (39)** an unconditional `$275` cash refund (Beat 197, echoing Beat 13 Gavin).
   - **Permanent Scars Honored:** **Ray Mendoza's** `$4,200` Jan scar & strict no-camera roastery rule; **Maya's** `$15k` Q1 scar; **Priya Subramanian's** zero-severance Alder firing, part-time Sunnyvale lab work, AND newly paused Seattle acoustics startup interview chilled by ICPA's Section 18 filing (Beat 198); **Kyle's** realistic 60-90 day Arizona restitution queue (Beat 197); **Dr. Jonah Beckwith's** 12-month Illinois probation & Chicago refusal of Becker (Beat 200); **Tarek Haddad** straight in Austin freight sales; **Camila Duarte's** 24-month Boston decree intact.
   - **West 23rd Street Cost (Beat 207):** **Claire Bennett** and **Arthur Glick** killed **Nolan Becker's `$180,000`** parent-board licensing & DC-access deal at 4:08 PM EDT Tuesday using Section 4 of the editorial charter and `trg_s2_bicoastal_firewall_pact`, **at the steep real cost** of corporate slashing West 23rd's Q2 investigative travel budget by **30%**, pulling **Samira Patel** off Brussels and leaving **Hannah Cole** carrying Washington and Brussels solo on economy fares.
2. **Forensic Breakthrough & Neutralized Flanks (Beats 198-206):**
   - **44.1 kHz / 18ms Splice & Nevada Bankruptcy Case `26-BK-11408` (Beats 198, 203):** **Maya** and **Dennis** proved ICPA's viral 90s Oct 2023 Rio clip contained an exact 18ms crossfade splice at 0:41 and 680 Hz Rio ballroom ballast hum; **Valeria** pulled public Nevada Bankruptcy Case `26-BK-11408` (*Silver State Stage & Tape LLC*) proving Wilmington shell **Vanguard Archival Licensing LLC** bought zero-release Rio drives and licensed identical pulls to **Glass House Pictures (Becker)** and **Potomac Policy Media LLC (Halstead's Alexandria vendor)**.
   - **Austin & FTC Reversals (Beats 204-205):** Showing **Tarek** **Paragraph 7-B (Indemnification)** beside Case `26-BK-11408` caused Tarek to cap his pen 25 minutes before his Monday 1:00 PM CDT `$25,000` deadline strictly to protect his Austin freight desk; filing complete unedited Oct 2023 Rio transcripts + Maya's splice audit + Case `26-BK-11408` onto **Diane Okafor's** public FTC docket neutralized K Street's clip disqualification.
   - **Adult Parity & Intimacy (Beats 202-203):** Raw resentment over Roman's 2023 Rio ghost hitting Hannah's Washington desk was spoken aloud cleanly without defensiveness, earning an unhurried Phoenix night (`Beat 202 -> Beat 203` morning aftermath) while keeping `trg_s2_bicoastal_firewall_pact` spotless.
3. **Active Conditional Triggers Entering Season 4 Act II (`5` Active, `0` Suppressed, `27` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - facing House Commerce press-scheduling inquiry + Becker's telephoto Sky Harbor shot)
   - `trg_s4_federal_behavioral_rulemaking` (`active` - **April 16 Washington DC FTC panel locked** + **House Commerce Subcommittee oversight inquiry**)
   - `trg_s4_documentary_spotlight_temptation` (`active` - Becker dropped his 3-minute `'The Velvet Trap'` trade trailer featuring Sky Harbor footage & a paid March 2024 witness at `2:14`)
   - `trg_s4_kstreet_rio_clip_smear` (`active` - Halstead pivoted to an emergency **APA bias challenge** against Priya Subramanian's `18 U.S.C. 1833(b)` testimony)
   - `trg_s4_docuseries_source_crossfire` (`active` - `$180k` West 23rd board bid defeated at 30% Q2 budget cost; **mystery March 2024 figure at `2:14`** took Becker's `$25,000`)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 14 Season 3 Finale checkpoint (beat_count == 192).
    # Auto-rebuild via build_chunk_14.py if beat_count != 192 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 192:
            import build_chunk_14

            build_chunk_14.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_14

        build_chunk_14.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 192, f"Expected Chunk 14 checkpoint beat_count == 192, got {engine.beat_count}"

    beats = build_chunk_15_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 15 (Beats 193-208), got {len(beats)}"

    chunk15_visible_words = 0
    chunk15_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=193):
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
        chunk15_visible_words += rec["visible_words"]
        chunk15_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 208, f"Expected 208 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 208, f"Expected 208 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 4 Act I chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_15_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 208 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-15 multi-hop QA)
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
        ("chunk15", build_chunk_15_multi_hop_qa),
    ]
    qa_counts: dict[str, int] = {}
    for label, fn in qa_builders:
        batch = fn(engine)
        qa_counts[label] = len(batch)
        with qa_path.open("a", encoding="utf-8") as f:
            for item in batch:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + sum(qa_counts.values())

    # Generate chunk_16_handoff.md (Season 4 Act II Launchpad: Beats 209-224)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=16,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_16_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_4_ACT_1_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_15_SEASON_4_ACT_1_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk15_beats_added": 16,
        "chunk15_visible_words": chunk15_visible_words,
        "chunk15_words_with_notes": chunk15_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_act_2": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_chunk15_multihop": qa_counts["chunk15"],
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 15 (SEASON 4 ACT I) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
