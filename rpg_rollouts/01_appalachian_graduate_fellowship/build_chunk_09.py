"""Build, validate, fold, and export Chunk 9 - Season 2 Act III: The Forty-Eight-Hour Charter & The Bern Summons
(Beats 97-112) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 8 checkpoint (beat_count == 96), rebuilding Chunk 8 first
if world_state.json is absent or not at beat 96.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "01_appalachian_graduate_fellowship"
for _p in (str(REPO_ROOT), str(OUT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import validate_beat


def sc(
    *,
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    trigger_id: str | None = None,
    targets: list[str] | None = None,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object for screenplay_beat.script."""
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


def build_beats_97_to_100() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 97-100 (Episode 1: The Firewall & The Surety Wall)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 97: Tue Dec 1, 2026 - 1:15 PM | Kowalski's Boston Law Conference Room | "The Firewall Table"
    # Establishes strict Bern censure firewall, 48h Dorchester charter sprint, and realistic team friction.
    # =========================================================================
    p97 = (
        "Advancing one hour and forty-five minutes to 1:15 PM Tuesday inside Daniel Kowalski's oak-paneled "
        "Boston utility law conference room with forty-six hours and forty-five minutes left on Dorchester's "
        "winter heating cliff, I deliberately leave my coat on and take a chair two feet outside the glass "
        "partition beside the hall coatrack rather than sitting at the main drafting table. Laying my red-bordered "
        "Bern Material Witness Summons face-up beside my unopened leather notebook, I tell Daniel Kowalski, Claire "
        "Hargrove, Miriam, Rachel, Nora, and Tobias plainly that my October 2028 Swiss censure forbids me from "
        "drafting one syllable of Boston utility tariff language or touching a single line of Dorchester code, so "
        "I am staying cleanly outside their commercial firewall while I audit my own 2024 Swiss timeline."
    )
    s97 = "\n".join([
        "INT. KOWALSKI BOSTON LAW CONFERENCE ROOM - AFTERNOON",
        "",
        "Winter glare hits oak. Konrad sits outside the open glass partition as Daniel Kowalski caps a red marker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_kowalski_war_room",
            magnitude=50,
            changes={
                "lighting": "pale_december_boston_glare_across_oak_tariff_binders",
                "atmosphere": "taut_48_hour_civic_build_split_by_strict_bern_glass_firewall",
                "access_security": "private_boston_public_utility_law_conference_suite",
            },
            cause="Coalition convenes inside Daniel Kowalski's suite under a strict Bern compliance partition",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "kowalski_war_room_outer_chair",
                "emotional": "braced_midpoint_clarity -> disciplined_unpaid_firewall_resolve",
            },
            cause="Konrad enforces his own Bern censure wall physically before anyone can risk a five-year European bar",
        ),
        "",
        "DANIEL KOWALSKI",
        "Thank you for drawing that line yourself, Mr. Lindner, because Bern's Boston liaison will ask under oath who sat inside this room today. For our clean time log: Konrad Lindner sits outside the drafting table, collects zero fee, touches zero Dorchester software, and gives zero tariff recommendations. Inside the glass, Ms. Hargrove drafts the emergency public-consortium charter, Dr. Solis builds the zero-friction routing package, Ms. Hale writes the bilingual plain-language exit protocol from Stowe, and Ms. Lindholm signs the independent econometric verification.",
        "",
        "Claire's phone buzzes sharply on the blotter. She scans an attachment, her tone turning brusque as Nora reaches for her tariff binder. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "kowalski_war_room",
                "emotional": "austere_unemployed_civic_alliance -> brittle_high_voltage_edge",
                "knowledge_gained": "halvorsen_counsel_just_filed_emergency_prejudgment_attachment_on_her_personal_accounts",
            },
            cause="Halvorsen's attorneys move immediately to freeze Claire's personal assets under the $2M clawback suit",
        ),
        "",
        "CLAIRE HARGROVE",
        "Do not reorganize my tariff tabs before I read section four, Ms. Lindholm. I just got served an emergency Suffolk pre-judgment attachment motion aimed at freezing my personal checking account before Friday, which means Grant Halvorsen is trying to bleed my legal defense dry in forty-eight hours. We do not have time for an academic seminar on elegant prose; Commissioner Diane Calloway needs an accredited Massachusetts public-interest charter filed by nine tomorrow morning or sixty thousand Dorchester households hit default at noon Thursday.",
        "",
        "Nora sets the binder back cleanly without flinching, eyes cool.",
        "",
        "NORA",
        "Nobody is holding an academic seminar, Ms. Hargrove, and I am sorry Halvorsen went after your bank account. Still, if section four quotes Meridian's old enrollment denominator without my footnote stripping out Cohort A, Commissioner Calloway's staff will bounce the whole filing before lunch. Let Sarah Alvarez look at your attachment motion while I fix table two cleanly.",
        "",
        "Miriam slides a mug of black tea across to Claire, then glances steadily through the glass at Konrad. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "kowalski_war_room",
                "emotional": "fierce_luminous_command -> steady_practical_focus",
            },
            cause="Miriam absorbs the sudden legal friction calmly and centers the team on the twin clocks",
        ),
        "",
        "MIRIAM",
        "Nora is right about table two, Claire, and you are right about nine AM tomorrow. Sarah is already reading Halvorsen's attachment motion in the corner. Tobias, call Basel right now before Dr. Keller leaves her office for the night; Konrad's seventy-two-hour Swiss summons is ticking right alongside Dorchester's forty-eight.",
        "",
        "TOBIAS",
        "Already dialing Basel on line two, Miriam. Claire, take a breath and let Sarah shred Halvorsen's attachment brief tonight. Nobody in this room works for Meridian anymore, and nobody is letting your mortgage get eaten while we wire Dorchester clean.",
    ])

    b97 = {
        "turn_metadata": {
            "beat_id": 97,
            "scene_title": "The Firewall Table",
            "location_id": "loc_kowalski_war_room",
            "in_world_timestamp": "2026-12-01T13:15:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 96 (2026-12-01T11:30:00Z) to Tuesday, Dec 1, 2026 at 1:15 PM UTC.",
            "why_cut_here": "Cuts right as the 48-hour Dorchester sprint locks in around Konrad's strict Bern compliance partition, Claire absorbs Halvorsen's brutal bank-attachment counter-stroke with realistic snapped friction, and Tobias dials Basel ahead of Konrad's 72-hour summons.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants to launch an accredited 48-hour Dorchester charter cleanly while keeping Konrad 100% outside Bern's commercial consulting bar; Claire wants immediate tariff velocity while fending off Halvorsen's asset freeze.",
                    "what_if_they_fail": "Dorchester's 60,000 families default at noon Thursday, Claire loses personal liquidity, and one misstep converts Konrad's two-year censure into a permanent European bar.",
                    "why_now": "46 hours 45 minutes left on Dorchester's default cliff and Halvorsen's lawyers just served an emergency asset-attachment motion.",
                },
                "value_charge_flip": "coalition_cohesion: triumphant_unity -> strained_under_real_financial_and_legal_fire",
                "active_opposition_and_clock": "46h 45m to Thu Dec 3 noon Dorchester default; 70h+ to Fri Dec 4 Bern Consulate summons; Halvorsen's emergency pre-judgment asset attachment on Claire.",
                "someone_behaves_badly": "Stung by Halvorsen's personal bank-account attachment filing, Claire Hargrove snaps sharply at Nora over touching her tariff binder.",
            },
            "core_problem": "Moving from evidentiary audit into real civic construction collides instantly with personal financial retaliation against Claire and the rigid legal firewall isolating Konrad from helping build the charter.",
            "pressure_and_dilemma": "Konrad must watch the people he loves sprint a 48-hour civic build from behind a literal glass wall while his own Swiss future hangs on Friday's Consulate summons.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Tobias dials Basel to pull Keller's primary 2021-2024 records ahead of Konrad's 72-hour Consulate summons while honoring Hard Invariant #1 (zero Basel funding/affiliation for Konrad).",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Drives Nora to insist table two strips out Meridian's tainted Cohort A baseline even when Claire snaps under pressure.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Keeps Claire anchored to Dorchester's zero-friction public tariff despite Halvorsen's personal bank-account attachment attack.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains legally suppressed under Exception #1 (Fifth Amendment federal proffer) as Chen's proffer drives Bern's summons against Konrad.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Grant Halvorsen's lawyers just filed an emergency Suffolk pre-judgment attachment targeting her personal bank accounts",
                        "Commissioner Diane Calloway requires an accredited public-interest charter draft by 9:00 AM Wednesday",
                    ],
                    "falsely_believes": [
                        "Once she files the charter cleanly tomorrow morning, no competing private billing vendor can stall the tariff before Thursday noon",
                    ],
                    "hides": [
                        "Sharp personal shock realizing how fast a $2M clawback threat turns into a frozen mortgage account",
                    ],
                    "must_not_know": [
                        "That New England Billing Services Managing Director Raymond Donovan is already drafting a $1.5M statutory surety objection at the State House",
                    ],
                    "nested_tom": [
                        "Claire believes Nora thinks she is still acting like a Meridian corporate partner when she snaps over tariff tabs",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Halvorsen filed an emergency asset attachment against Claire",
                        "Konrad is strictly barred from touching Dorchester's tariff or software",
                    ],
                    "falsely_believes": [
                        "Her own dissolved New Haven doctoral committee will have to wait months until after Boston clears",
                    ],
                    "hides": [
                        "Quiet steady resolve refusing to take Claire's snapped tone personally",
                    ],
                    "must_not_know": [
                        "That Prof. Gert and Margaret Hollis are already drafting an external inter-university accreditation path in Montpelier",
                    ],
                    "nested_tom": [
                        "Nora believes Claire needs Sarah Alvarez's legal shield far more than polite sympathy right now",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad voluntarily seated himself outside the glass wall to keep his Bern compliance record unassailable",
                        "Tobias is dialing Dr. Helene Keller in Basel right now",
                    ],
                    "falsely_believes": [
                        "Basel's primary 2024 Pages 1-6 archive will cleanly close Konrad's Consulate summons without fresh Zurich ambushes",
                    ],
                    "hides": [
                        "Tender quiet ache watching Konrad keep himself two paces outside the table to protect everyone else",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist's Zurich counsel just submitted a cropped September 18, 2024 email excerpt to Bern Deputy Prosecutor Dr. Annika Vogel",
                    ],
                    "nested_tom": [
                        "Miriam believes Dr. Keller will answer Tobias immediately because Bern's 90-day restitution ledger is wide open",
                    ],
                },
            },
            "cause_and_effect": "Beat 96's dual 48-hour Dorchester cliff and 72-hour Bern summons force immediate coalition mobilization -> Because of that, Konrad enforces a literal glass compliance wall in Kowalski's suite while Halvorsen's asset-attachment motion sparks real adult friction between Claire and Nora.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Turns instantly into a warm saintly teammate after resigning from Meridian.",
                    "original_chosen_reaction": "Snaps tartly at Nora over touching her tariff binder the second Halvorsen's pre-judgment bank attachment hits her phone, staying combative, proud, and fiercely pragmatic.",
                    "new_light_reframe": "Preserves Claire's unmistakable former-AG corporate steel even on the right side.",
                    "voice_fingerprint_check": "Sharp Massachusetts regulatory cadence ('Do not reorganize my tariff tabs', 'bleed my legal defense dry', 'bounce the whole filing').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Snaps back defensively or sulks about her own dissolved committee.",
                    "original_chosen_reaction": "Sets the binder down cleanly, expresses two words of unsentimental empathy, and holds firm on stripping Cohort A from table two.",
                    "new_light_reframe": "Shows Nora's Season 2 maturity: ego dropped, econometric rigor unshakeable.",
                    "voice_fingerprint_check": "Dry precise poise ('Nobody is holding an academic seminar', 'stripping out Cohort A', 'fix table two cleanly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined restraint overriding every old instinct to step to the head of the table and orchestrate the room.",
                    "whole_life_pressure": "Red-bordered Bern Material Witness Summons resting beside his closed notebook; strict zero-consulting wall monitored by Swiss compliance.",
                    "sensory_perceptions": {
                        "sight": "Glass conference wall dividing his coatrack chair from Miriam, Claire, Rachel, and Nora's oak table.",
                        "hearing": "Claire's clipped burst at Nora and the hum of Tobias dialing Basel.",
                        "touch_and_kinesthetics": "Cool wool sleeve over his forearm; stiff back against the hall chair.",
                        "smell": "Fresh printer toner and strong black tea.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 42 surrendering his Alder Ridge badge cleanly at noon without pleading for exception."],
                    "emotions": {"surface_emotion": "still unbothered discipline", "hidden_underlying_emotion": "sharp protective unease watching Miriam and Claire shoulder Boston's storm while his own Swiss clock ticks"},
                    "needs": ["Hear Basel's exact status on Bern's Consulate inquiry", "Keep his zero-consulting record spotless"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact locking her focus onto Dorchester while Halvorsen's asset freeze triggers raw defensive armor.",
                    "whole_life_pressure": "Her Brookline mortgage auto-draft clears on the fifth of the month; a bank freeze hits in seventy-two hours.",
                    "sensory_perceptions": {
                        "sight": "Suffolk Superior Court attachment stamp glowing on her phone beside tabbed utility statutes.",
                        "hearing": "Nora's unbothered factual pushback on table two.",
                        "touch_and_kinesthetics": "Hot ceramic tea mug slid cleanly into reach by Miriam.",
                        "smell": "Black tea and old legal leather.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Watching a hostile corporate firm try to starve out a state whistleblower in 2021."],
                    "emotions": {"surface_emotion": "clipped defensive sharpness", "hidden_underlying_emotion": "flustered embarrassment at snapping at Nora when she actually needs this room"},
                    "needs": ["Get Sarah Alvarez to block Halvorsen's attachment motion", "Finish section four before evening"],
                    "intentions": "Accept Sarah's review of the attachment filing and finish the public-consortium charter structure.",
                    "internal_monologue": "Halvorsen moved on my bank account in two hours flat. Breathe, Claire. Snapping at a twenty-four-year-old who just lost her PhD committee does not heat a single apartment in Dorchester.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact anchoring her identity to clean numbers rather than titles.",
                    "whole_life_pressure": "Unread email from New Haven's registrar sitting untouched in her inbox while she drafts table two.",
                    "sensory_perceptions": {
                        "sight": "Red ink circling Meridian's Cohort A rows on her spreadsheet printout.",
                        "hearing": "Claire's brusque edge softening half a degree as Miriam pours tea.",
                        "touch_and_kinesthetics": "Smooth graphite pencil balanced cleanly between her fingers.",
                        "smell": "Paper dust and black tea.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Beat 82 when Rachel called her out cleanly in Sarah Alvarez's office."],
                    "emotions": {"surface_emotion": "cool unruffled precision", "hidden_underlying_emotion": "unexpected respect watching Claire keep working five seconds after her bank account got targeted"},
                    "needs": ["Strip Cohort A cleanly from table two before Rachel runs code validation"],
                    "intentions": "Finish the denominator verification table without letting frayed nerves derail the math.",
                    "internal_monologue": "She got hit with a bank freeze at one-fifteen and still caught the nine AM filing deadline. Fine. We can survive a sharp elbow if the math stays spotless.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete grounded autonomy; zero active triggers; natural bridge holding fierce personalities aligned on real work.",
                    "whole_life_pressure": "Needs to translate Stowe's June bilingual opt-out card into Boston utility notice text by 5:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Konrad seated patiently outside the glass door beside his red-bordered Bern summons.",
                        "hearing": "Tobias's phone ringing through to Switzerland.",
                        "touch_and_kinesthetics": "Warmth of her wool sleeves rolled neatly to her elbows.",
                        "smell": "Tea steam and crisp winter air off the hallway.",
                        "taste": "Warm black tea.",
                    },
                    "triggered_memories": ["Drafting Stowe's plain-language dairy co-op notices at a kitchen table in June."],
                    "emotions": {"surface_emotion": "warm steady command", "hidden_underlying_emotion": "quiet vigilance waiting to hear what Dr. Keller says about Bern's summons"},
                    "needs": ["Get Basel's update on Konrad's summons", "Finish the bilingual exit text before BPL stress testing at 5:30 PM"],
                    "intentions": "Listen to Dr. Keller's Basel line right beside Konrad outside the glass wall.",
                    "internal_monologue": "Forty-six hours for Dorchester and seventy-two for Bern. Let Claire snap once, hand her tea, and keep every eye on what actually matters.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-four years of regulatory crisis work converting chaos into crisp ethical walls.",
                    "whole_life_pressure": "Pushed back two Worcester client calls to host this 48-hour build.",
                    "sensory_perceptions": {
                        "sight": "Konrad's seat visibly two feet beyond the conference room threshold.",
                        "hearing": "Sarah Alvarez quietly flipping pages of Halvorsen's attachment motion.",
                        "touch_and_kinesthetics": "Dry-erase marker capped neatly in his jacket pocket.",
                        "smell": "Legal folders and black tea.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Keeping an unlicensed utility consultant cleanly out of a 2017 DPU rate filing."],
                    "emotions": {"surface_emotion": "dry calm authority", "hidden_underlying_emotion": "quiet approval seeing Konrad draw his own Swiss firewall before anyone had to ask"},
                    "needs": ["Maintain an airtight time log proving Konrad gave zero commercial utility advice"],
                    "intentions": "Log the room roster cleanly and stand by for Basel's call.",
                    "internal_monologue": "Konrad drew the partition before I finished uncapping my pen. That single discipline may save his European career on Friday.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty paired with sharp procedural clarity.",
                    "whole_life_pressure": "Burlington appellate chambers emailed confirming his January start date requires zero pending Massachusetts ethics clouds.",
                    "sensory_perceptions": {
                        "sight": "Basel's international exchange connecting on his handset screen.",
                        "hearing": "Long European ringtone pulsing cleanly through the speaker.",
                        "touch_and_kinesthetics": "Cold desk edge under his palm.",
                        "smell": "Tea and wet winter wool.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Dialing Basel in Beat 58 during Saturday's AARC climax."],
                    "emotions": {"surface_emotion": "brisk steadiness", "hidden_underlying_emotion": "uneasy hunch that Bern's 72-hour summons carries more than David Chen's proffer"},
                    "needs": ["Connect Dr. Helene Keller directly to Konrad and Kowalski"],
                    "intentions": "Put Dr. Keller on speaker in the outer foyer so Konrad's Bern matter stays completely separate from the Boston charter table.",
                    "internal_monologue": "Basel is picking up at seven-twenty PM their time. Whatever Dr. Keller found in Bern's docket, she waited up for us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "trg_bern_restitution_ledger keeping her strictly anchored to open primary records while Hard Invariant #1 bars her from funding or representing Konrad.",
                    "whole_life_pressure": "Bern's 90-day restitution inspectors spent four hours indexing Basel's 2024 vault this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Bern Prosecutor Dr. Lukas Meier's docket notice listing Deputy Prosecutor Dr. Annika Vogel's Logan arrival and Martin Lindqvist's newly attached Exhibit Zurich-9.",
                        "hearing": "Tobias Marsh's Boston line ringing across her quiet Basel study.",
                        "touch_and_kinesthetics": "Cool brass lamp switch beside her archival printout.",
                        "smell": "Rain outside Basel windows and old paper.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Beat 35 realizing Zurich's administrators altered mail-manifest clocks by eleven minutes."],
                    "emotions": {"surface_emotion": "austere alarm", "hidden_underlying_emotion": "cold disgust watching Lindqvist's defense team submit a cropped September 2024 email to trap Konrad"},
                    "needs": ["Warn Konrad and Kowalski about Dr. Annika Vogel and Exhibit Zurich-9 while keeping Basel strictly inside Bern's non-affiliation rules"],
                    "intentions": "Answer Tobias's call and lay out every verified fact from Bern's 19:00 CET docket.",
                    "internal_monologue": "Lindqvist's counsel waited until Dr. Vogel boarded her Boston flight to slip a cropped September 2024 excerpt into the censure review. I cannot fund Konrad's defense, and I will not bend Bern's rule, yet I will place Basel's primary truth on the international record.",
                    "offscreen_activity": "Dr. Helene Keller reviews Bern's 19:00 CET Consulate docket confirming Deputy Prosecutor Dr. Annika Vogel has landed in Boston carrying David Chen's proffer plus Lindqvist's cropped September 2024 Exhibit Zurich-9.",
                },
            ],
        },
        "screenplay_beat": {"script": s97},
        "player_handoff": {
            "active_dilemma": "You enforced a strict physical glass firewall separating yourself from Dorchester's 48-hour tariff build as Halvorsen's bank-attachment attack strains Claire's nerves; now Tobias connects Dr. Helene Keller live from Basel.",
            "prompt": "Stepping into Daniel Kowalski's quiet outer foyer beside Kowalski and Tobias at 3:10 PM as Dr. Helene Keller opens her Basel audio line regarding your 72-hour Swiss Consulate summons, how do you receive her warning while honoring Bern's strict non-affiliation wall?",
        },
    }
    beats.append((p97, b97))

    # =========================================================================
    # BEAT 98: Tue Dec 1, 2026 - 3:10 PM | Kowalski's Outer Foyer | "The Basel Warning"
    # Dr. Helene Keller reveals Deputy Prosecutor Dr. Annika Vogel & Lindqvist's cropped Sep 2024 email!
    # =========================================================================
    p98 = (
        "Advancing one hour and fifty-five minutes to 3:10 PM inside Daniel Kowalski's quiet outer foyer with the "
        "glass conference door shut firmly behind us so zero Dorchester charter business crosses the Swiss line, I "
        "sit beside Daniel Kowalski and Tobias as Dr. Helene Keller speaks over speakerphone from Basel. Opening "
        "cleanly by confirming on our time log that Basel provides zero financial support, legal fee, or academic "
        "sponsorship to me before October 2028, I ask Dr. Keller strictly for the public docket entries from Bern's "
        "90-day restitution ledger explaining who is presiding at the Swiss Consulate and what exact 2024 material "
        "Martin Lindqvist's defense team attached alongside David Chen's federal proffer."
    )
    s98 = "\n".join([
        "INT. KOWALSKI OUTER FOYER - AFTERNOON",
        "",
        "Closed glass seals off the drafting room. Dr. Helene Keller's crisp Swiss voice carries clearly from the foyer speakerphone. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "public_docket_disclosure_under_strict_oct_2028_non_sponsorship_wall",
            },
            cause="Dr. Keller discloses public Bern restitution docket facts while rigidly honoring Hard Invariant #1",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good afternoon, Mr. Kowalski, Mr. Lindner. Let the tape note first that Basel provides zero funding, zero counsel, and zero employment promise to Mr. Lindner prior to October 2028. Everything I read now comes straight from Bern's public 90-day restitution docket posted at nineteen hundred Central European Time.",
        "First: Prosecutor Dr. Lukas Meier dispatched his senior deputy, Dr. Annika Vogel, on this morning's Zurich flight to Boston. She is forty-six, austere, utterly allergic to theatrics, and chairs your Consulate Censure-Review session tomorrow afternoon at five-fifteen. Second: do not mistake this solely for David Chen's American proffer. Four hours ago, Martin Lindqvist's Zurich defense counsel filed a supplemental censure exhibit labeled Exhibit Zurich-Nine.",
        "",
        "Daniel Kowalski taps his fountain pen once on his yellow legal pad, his voice level. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_exhibit_zurich_nine_notice",
            magnitude=75,
            changes={
                "ownership_possession": "bern_consulate_docket_served_to_daniel_kowalski",
                "spatial_location": "kowalski_outer_foyer_desk",
                "functional_or_digital_state": "lindqvist_supplemental_exhibit_citing_september_18_2024_konrad_email_excerpt_praising_confirmation_pause",
            },
            cause="Lindqvist's Zurich defense files a cropped September 18, 2024 email excerpt targeting Konrad's censure review",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "disciplined_unpaid_firewall_resolve -> ice_cold_forensic_alertness",
                "knowledge_gained": "dr_annika_vogel_chairs_wednesday_515pm_consulate_session_with_lindqvist_exhibit_zurich_nine",
            },
            cause="Konrad learns Lindqvist weaponized a cropped September 18, 2024 email right ahead of Dr. Annika Vogel's review",
        ),
        "",
        "DANIEL KOWALSKI",
        "Read the exact docket summary of Exhibit Zurich-Nine, Dr. Keller. If Lindqvist's lawyers are trying to turn a two-year administrative censure into a permanent European research bar, what date and header did they attach?",
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Date: September eighteenth, 2024, stamped fourteen-eleven Central European Time, three weeks prior to Pages One through Six. The docket abstract quotes one single paragraph under Mr. Lindner's Zurich address: 'A two-step confirmation pause holds eighty-eight percent retention cleanly without raising visible complaint logs.' Lindqvist's counsel claims that proves Mr. Lindner engineered commercial opt-out friction weeks before Page Seventeen ever existed.",
        "I have already triggered a Basel incoming-vault search under our Beat Eighteen co-funding ledger, Konrad, because Basel received mirror copies of Dr. Brunner's autumn 2024 correspondence. Yet Dr. Brunner's physical archive box sits under ninety-day audit indexing until Thursday afternoon. Do not ask me to expedite it privately; I will follow Swiss chain-of-custody law to the millimeter.",
        "",
        "Tobias leans forward softly, eyes flashing with sudden Season One recognition. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "emotional": "brisk_steadiness -> razor_sharp_season_one_recognition",
                "knowledge_gained": "exhibit_zurich_nine_carries_14_11_cet_stamp_echoing_beat_35_zurich_relay_offset",
            },
            cause="Tobias catches the structural echo between Exhibit Zurich-9's 14:11 CET stamp and Beat 35's 11-minute Zurich vault shift",
        ),
        "",
        "TOBIAS",
        "Fourteen-eleven Central European Time, Dr. Keller? Wait a second. Remember Beat Thirty-Five back in Vermont when Nora caught Zurich shifting Bern's vault manifest clock by eleven minutes to drop Page Seventeen? If Lindqvist's lawyers lifted one isolated paragraph out of a longer September eighteenth reply to Dr. Brunner, where are paragraphs one and three?",
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Precisely the question Dr. Annika Vogel will only ask if someone forces her to demand primary European provenance instead of cropped excerpts. Stay spotless inside Massachusetts law tonight, Mr. Lindner. Basel's line closes now.",
    ])

    b98 = {
        "turn_metadata": {
            "beat_id": 98,
            "scene_title": "The Basel Warning",
            "location_id": "loc_kowalski_war_room",
            "in_world_timestamp": "2026-12-01T15:10:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from Beat 97 (2026-12-01T13:15:00Z) to Tuesday, Dec 1, 2026 at 3:10 PM UTC.",
            "why_cut_here": "Cuts right as Dr. Helene Keller drops the Act III European bombshell (Senior Deputy Dr. Annika Vogel + Martin Lindqvist's cropped September 18, 2024 Exhibit Zurich-9) while Tobias connects its 14:11 CET timestamp straight back to Season 1 Beat 35's 11-minute Zurich shift.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Kowalski want verified Bern docket truth from Dr. Helene Keller without crossing Bern's non-affiliation wall; Lindqvist's Zurich defense wants to frame Konrad via Exhibit Zurich-9 before Dr. Annika Vogel.",
                    "what_if_they_fail": "Dr. Annika Vogel converts Konrad's two-year censure into a permanent European research bar by Friday noon.",
                    "why_now": "Dr. Vogel just landed in Boston for tomorrow's 5:15 PM Consulate session and Basel's incoming 2024 archive box is locked in audit indexing until Thursday afternoon.",
                },
                "value_charge_flip": "konrad_bern_defense: straightforward_pages_1_to_6_verification -> ambushed_by_cropped_september_18_exhibit_zurich_nine",
                "active_opposition_and_clock": "Wed Dec 2 5:15 PM Consulate session before Dr. Annika Vogel; Fri Dec 4 noon final ruling; Basel vault locked under audit indexing until Thursday afternoon.",
                "someone_behaves_badly": "Martin Lindqvist's Zurich counsel submits a surgically cropped single paragraph from September 18, 2024 knowing Basel's full mirror archive is temporarily tied up in Bern's own 90-day audit.",
            },
            "core_problem": "Konrad's clean Beat 93 testimony on Pages 1-6 is suddenly outflanked by an older September 18, 2024 cropped email excerpt timed precisely while Basel's mirror archive sits in indexing.",
            "pressure_and_dilemma": "Keller refuses any private favor or shortcut to preserve Basel's integrity and Konrad's censure rules, meaning Konrad must face Dr. Annika Vogel tomorrow afternoon without the uncropped original yet in hand.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Fires cleanly on Bern's public 19:00 CET restitution docket while strictly honoring Hard Invariant #1 (zero Basel sponsorship or private expedite for Konrad).",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora remains inside the glass drafting room preparing table two, unaware yet of the September 18 relay-offset echo to her Beat 35 discovery.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire remains inside the drafting room finalizing Dorchester's charter structure ahead of BPL evening stress testing.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed via Exception #1 as Chen's proffer pairs dangerously with Lindqvist's Exhibit Zurich-9 inside Dr. Vogel's file.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Dr. Annika Vogel landed in Boston to chair tomorrow's 5:15 PM Consulate Censure-Review session",
                        "Lindqvist's counsel filed cropped September 18, 2024 Exhibit Zurich-9",
                        "Dr. Brunner's physical Basel mirror archive sits under 90-day audit indexing until Thursday afternoon",
                    ],
                    "falsely_believes": [
                        "Bern's Zurich arrest investigation will stay strictly separate from Basel's Thursday afternoon indexing release",
                    ],
                    "hides": [
                        "Cold intellectual fury seeing Martin Lindqvist reuse his Beat 35 editing tactics against Konrad",
                    ],
                    "must_not_know": [
                        "That Bern federal agents are preparing an arrest warrant for Lindqvist's Zurich deputy that will seal Zurich's outgoing mail server on Thursday",
                    ],
                    "nested_tom": [
                        "Keller believes Konrad is disciplined enough to challenge Vogel on European provenance standards tomorrow without ever begging for leniency",
                    ],
                },
                "npc_daniel_kowalski": {
                    "knows": [
                        "Exhibit Zurich-9 quotes one isolated paragraph from September 18, 2024 at 14:11 CET",
                        "Konrad's Consulate session is set for 5:15 PM Wednesday",
                    ],
                    "falsely_believes": [
                        "Standard Massachusetts evidentiary motions can easily postpone a Swiss Consulate censure review",
                    ],
                    "hides": [
                        "Sharp concern seeing how devastating that single cropped sentence reads out of context",
                    ],
                    "must_not_know": [
                        "That NEBS is simultaneously moving at the State House to drop a $1.5M statutory surety bomb on Dorchester's charter tonight",
                    ],
                    "nested_tom": [
                        "Kowalski believes Dr. Annika Vogel will respect formal chain-of-custody demands if Konrad stays completely unemotional",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Exhibit Zurich-9's 14:11 CET timestamp echoes Beat 35's 11-minute Zurich manifest shift",
                        "He needs to check Massachusetts State House utility filings right after this call",
                    ],
                    "falsely_believes": [
                        "Dorchester's municipal tariff path has no competing private bidder left once Meridian withdrew",
                    ],
                    "hides": [
                        "Fierce protective grit refusing to let Lindqvist win a consolation kill on Konrad's career",
                    ],
                    "must_not_know": [
                        "That NEBS Managing Director Raymond Donovan just filed an emergency $1.5M statutory surety objection at the State House clerk's desk",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora will immediately spot the forensic server offset once he shares Exhibit Zurich-9 tonight",
                    ],
                },
            },
            "cause_and_effect": "Tobias dials Basel from Kowalski's isolated outer foyer -> Because of that, Dr. Helene Keller fires trg_bern_restitution_ledger publicly to warn of Dr. Annika Vogel's arrival and Lindqvist's cropped Exhibit Zurich-9, setting up Konrad's Wednesday Consulate crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Promises secretly to bend Swiss archive rules and leak the full email to Konrad tonight.",
                    "original_chosen_reaction": "Enforces Bern's non-affiliation wall and chain-of-custody indexing to the millimeter, handing Konrad only public docket truth and one razor insight into Dr. Vogel's prosecutorial mind.",
                    "new_light_reframe": "Honors Season 1's permanent cost and keeps Helene Keller formidable, austere, and 100% credible.",
                    "voice_fingerprint_check": "Crisp Basel institutional precision ('nineteen hundred Central European Time', 'utterly allergic to theatrics', 'follow Swiss chain-of-custody law to the millimeter').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Panics that Konrad is doomed without the original email tonight.",
                    "original_chosen_reaction": "Catches the 14:11 CET timestamp instantly and connects it back 63 beats to Nora's Beat 35 11-minute Zurich shift.",
                    "new_light_reframe": "Rewards long-horizon memory and sets up the Season 1->2 forensic bridge.",
                    "voice_fingerprint_check": "Sharp appellate litigator recall ('Fourteen-eleven Central European Time', 'eleven minutes to drop Page Seventeen', 'where are paragraphs one and three').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Exact structural memory surfacing a suppressed September 18, 2024 email where he quoted Lindqvist's claim only to dismantle it in paragraph three.",
                    "whole_life_pressure": "Twenty-six hours until Dr. Annika Vogel interrogates him at the Swiss Consulate while Basel's full mirror stays indexed until Thursday.",
                    "sensory_perceptions": {
                        "sight": "Glass wall behind him showing Miriam and Rachel leaned over glowing laptops in silence.",
                        "hearing": "Keller's crisp click hanging up the Basel line.",
                        "touch_and_kinesthetics": "Cool smooth paper of the Bern summons beneath his fingertips.",
                        "smell": "Foyer cedar coatrack and cold hall air.",
                        "taste": "Clean metallic chill.",
                    },
                    "triggered_memories": ["Sitting in Zurich on September 18, 2024 writing three sharp paragraphs to Heinrich Brunner rejecting Lindqvist's two-step pause."],
                    "emotions": {"surface_emotion": "ice-cold forensic clarity", "hidden_underlying_emotion": "quiet grim amusement realizing Lindqvist had to crop out paragraph three to make his trap work"},
                    "needs": ["Prepare to test Dr. Annika Vogel's Swiss primary-provenance standard tomorrow at 5:15 PM", "Deliver hot food and coffee to Miriam at BPL at 5:45 PM strictly as her partner without touching utility code"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran defense skepticism sharpening against cropped out-of-context prosecution exhibits.",
                    "whole_life_pressure": "Must split his Wednesday between Commissioner Calloway's 2:00 PM DPU tariff session and Konrad's 5:15 PM Swiss Consulate hearing.",
                    "sensory_perceptions": {
                        "sight": "His own handwritten note reading 'Sep 18 2024 14:11 CET - Ex. Z-9' underlined twice.",
                        "hearing": "Tobias already grabbing his wool coat for the State House clerk run.",
                        "touch_and_kinesthetics": "Stiff knuckles around his fountain pen.",
                        "smell": "Old mahogany and paper.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["Cross-examining an energy executive in 2016 who clipped the disclaimer paragraph off an engineering memo."],
                    "emotions": {"surface_emotion": "grave measured focus", "hidden_underlying_emotion": "respect seeing Konrad absorb a career-ending ambush without raising his pulse"},
                    "needs": ["Draft a formal chain-of-custody reservation notice for Dr. Vogel's Consulate clerk tonight"],
                    "intentions": "Check Swiss Consulate rules on primary-source authentication before evening.",
                    "internal_monologue": "One cropped paragraph out of three, timed while Basel's mirror is under audit lock. Classic dirty litigation, and Konrad already sees the seam.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp satisfaction connecting Season 1's Zurich clock drift straight to Exhibit Zurich-9.",
                    "whole_life_pressure": "Promised Claire he would pull Massachusetts State House municipal tariff filings before 5:00 PM close.",
                    "sensory_perceptions": {
                        "sight": "Snow starting to spit softly past Kowalski's foyer window onto Beacon Street.",
                        "hearing": "Elevated hum of the conference table inside the glass.",
                        "touch_and_kinesthetics": "Warm scarf wrapping tightly around his collar.",
                        "smell": "Cold wool and winter air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on Alder Ridge's snowy steps realizing good lawyering means checking the clerk's desk before opponents close it."],
                    "emotions": {"surface_emotion": "alert energized resolve", "hidden_underlying_emotion": "mounting urgency to walk over to the State House before 5:00 PM"},
                    "needs": ["Pull Massachusetts State House utility filings before clerk close and meet the team at BPL at 5:45 PM"],
                    "intentions": "Sprint up Beacon Hill to verify whether any competing vendor filed an emergency objection.",
                    "internal_monologue": "Let me grab the State House tariff docket before five o'clock just in case somebody besides Halvorsen smelled blood in the water.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_donovan",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of Boston municipal-finance territorial pride convincing him volunteer civic code is a February catastrophe waiting to happen.",
                    "whole_life_pressure": "NEBS's winter call-center staffing contract in Quincy needs signed Massachusetts municipal guarantees by Thursday.",
                    "sensory_perceptions": {
                        "sight": "Stamped Massachusetts Municipal Finance Act Section 14 surety objection resting crisp on the State House utility clerk's desk.",
                        "hearing": "Clerk's mechanical date stamp thumping cleanly at 4:40 PM.",
                        "touch_and_kinesthetics": "Heavy herringbone overcoat buttoned against Beacon Hill wind.",
                        "smell": "Wet wool and State House floor wax.",
                        "taste": "Strong Dunkin' dark roast.",
                    },
                    "triggered_memories": ["The 2015 February Boston blizzard when a small municipal billing contractor crashed and phones rang off the hook at City Hall."],
                    "emotions": {"surface_emotion": "gruff seasoned certainty", "hidden_underlying_emotion": "keen business appetite to capture Dorchester's 60,000 accounts cleanly by statutory default"},
                    "needs": ["Enforce the $1.5M statutory performance surety bond requirement before Thursday noon", "Lock Commissioner Diane Calloway into NEBS's turnkey fallback at tonight's 8:30 PM briefing"],
                    "intentions": "Serve copies of NEBS's statutory surety objection and wait for Claire Hargrove at the State House Rotunda Cafe briefing.",
                    "internal_monologue": "Claire Hargrove knows Section Fourteen as well as I do. Open-source math from Cambridge professors does not post a million-five municipal surety bond in forty hours.",
                    "offscreen_activity": "New England Billing Services Managing Director Raymond Donovan files a formal Massachusetts Municipal Finance Act Section 14 objection requiring a $1.5M performance surety bond and schedules an 8:30 PM utility-finance review with Commissioner Diane Calloway.",
                },
            ],
        },
        "screenplay_beat": {"script": s98},
        "player_handoff": {
            "active_dilemma": "Dr. Helene Keller revealed that austere Bern Deputy Prosecutor Dr. Annika Vogel chairs your Wednesday 5:15 PM Consulate review carrying Martin Lindqvist's cropped September 18, 2024 Exhibit Zurich-9 while Basel's uncropped mirror remains indexed until Thursday afternoon.",
            "prompt": "Walking into Boston Public Library's civic data annex at 5:45 PM carrying hot soup and dark Sumatran coffee for Miriam, Rachel, Nora, and Claire strictly as a private partner outside the coding wall, how do you greet them as Tobias bursts in from Beacon Hill with bad State House news?",
        },
    }
    beats.append((p98, b98))

    # =========================================================================
    # BEAT 99: Tue Dec 1, 2026 - 5:45 PM | Boston Public Library Civic Data Annex | "The Bilingual Exit"
    # Distant Callback to Beat 1 (dark Sumatran coffee) & Beat 58 (June 2026 Stowe bilingual exit).
    # Tobias drops the $1.5M NEBS statutory surety bomb!
    # =========================================================================
    p99 = (
        "Advancing two hours and thirty-five minutes to 5:45 PM inside the green-lamped Boston Public Library civic "
        "data annex as early December snow dusts Copley Square outside, I set down a brown paper bag of hot soup and "
        "a thermos of Beat One's coarse-ground dark Sumatran coffee cleanly on the back windowsill six feet from "
        "Rachel Solis's coding monitors so Bern's compliance wall stays absolute. Smiling quietly as Miriam walks "
        "two Dorchester neighborhood ward representatives through her June 2026 Stowe bilingual one-click exit card "
        "while Rachel and Nora verify zero-friction telemetry, I step calmly toward the door when Tobias hurries in "
        "shaking snow off his collar carrying a freshly stamped State House filing."
    )
    s99 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC DATA ANNEX - EVENING",
        "",
        "Green bankers' lamps warm long oak tables. Miriam finishes handing clean Spanish-and-English exit cards to two departing Dorchester ward delegates as Konrad sets hot soup beside the far windowsill. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=25,
            changes={
                "lighting": "warm_green_bankers_lamps_against_snowy_copley_square_evening",
                "atmosphere": "focused_unrigged_craft_interrupted_by_state_house_surety_ambush",
            },
            cause="Coalition builds Dorchester's open bilingual charter inside BPL before Tobias arrives with NEBS's statutory objection",
        ),
        "",
        "RACHEL SOLIS",
        "Look at those response times, Miriam, Nora. Zero drop-off across both English and Spanish plain-language exit screens, k locked clean at zero point zero zero zero, and both Dorchester ward reps actually laughed when they saw how one click printed a dated confirmation receipt. Also, thank you for staying six feet back by the windowsill with that dark Sumatran coffee, Konrad. Nobody on Beacon Hill can claim you touched a single line of our repository.",
        "",
        "Nora caps her red pen, eyeing the hallway door as Tobias bursts in holding a blue-backed statutory brief. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_nebs_surety_objection",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_carrying_stamped_state_house_copy",
                "spatial_location": "bpl_civic_annex_oak_table",
                "functional_or_digital_state": "nebs_section_14_statutory_objection_demanding_1_5m_municipal_surety_bond_before_thursday_noon",
            },
            cause="Raymond Donovan files a formal Massachusetts statutory surety objection threatening to kill the 48-hour open charter",
        ),
        "",
        "TOBIAS",
        "Hold the coffee celebration, everyone, because Beacon Hill just dropped a real brick onto our forty-two-hour clock. New England Billing Services Managing Director Raymond Donovan filed a formal objection under Massachusetts Municipal Finance Act Section Fourteen at four-forty PM. Under state tariff law, no replacement billing operator can take over sixty thousand municipal rebate accounts without posting a one-point-five-million-dollar liquid performance surety bond before noon Thursday.",
        "",
        "Claire Hargrove rises from her laptop, her face going taut with instant statutory recognition. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "brittle_high_voltage_edge -> sober_formidable_alarm",
                "knowledge_gained": "nebs_raymond_donovan_invoked_section_14_1_5m_surety_bond_and_meets_calloway_at_830pm",
            },
            cause="Claire recognizes Raymond Donovan's statutory surety move as a legitimate, lethal Massachusetts municipal hurdle",
        ),
        "",
        "CLAIRE HARGROVE",
        "Raymond Donovan is not Grant Halvorsen, Tobias, and do not underestimate him for one second. He ran municipal finance compliance in this state for twenty years, he genuinely believes volunteer open-source code crashes during February blizzards, and Section Fourteen is real black-letter law. Without a one-point-five-million-dollar municipal surety underwriter signed by Thursday noon, Commissioner Calloway legally cannot certify our code even if it scores ninety-nine percent.",
        "Worse, look at the hearing stamp on page three: Donovan secured an eight-thirty PM emergency winter-reliability briefing across from the State House with Commissioner Diane Calloway tonight to lock NEBS in as automatic fallback.",
        "",
        "MIRIAM",
        "Then we walk into that eight-thirty briefing with our eyes wide open, Claire. Rachel, keep running the Dorchester load metrics here with Nora while Claire and I meet Commissioner Calloway and Raymond Donovan. And Konrad, since Bern's rules only bar you from utility software and paid advice, come walk beside us strictly as a private citizen who knows how to read a prideful veteran across a coffee table.",
    ])

    b99 = {
        "turn_metadata": {
            "beat_id": 99,
            "scene_title": "The Bilingual Exit",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2026-12-01T17:45:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from Beat 98 (2026-12-01T15:10:00Z) to Tuesday, Dec 1, 2026 at 5:45 PM UTC.",
            "why_cut_here": "Cuts right after warm, genuine civic craft (Miriam's Beat 58 Stowe bilingual exit working seamlessly with Rachel's zero-friction code) collides with Tobias delivering Raymond Donovan's legitimate $1.5M Massachusetts Section 14 surety ambush.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants Dorchester's clean bilingual charter certified before Thursday noon; Raymond Donovan wants Commissioner Calloway to award NEBS automatic winter fallback under black-letter Section 14 surety law tonight.",
                    "what_if_they_fail": "Even spotless zero-friction code gets disqualified on statutory surety grounds, handing 60,000 Dorchester families to NEBS's 21% manual opt-in vendor.",
                    "why_now": "Donovan filed at 4:40 PM and meets Commissioner Diane Calloway at 8:30 PM tonight across from the State House.",
                },
                "value_charge_flip": "charter_build: warm_civic_momentum -> blocked_by_real_1_5m_statutory_surety_wall",
                "active_opposition_and_clock": "8:30 PM tonight (2h 45m) State House briefing with Raymond Donovan & Commissioner Diane Calloway; 42h 15m to Thursday noon default.",
                "someone_behaves_badly": "null (Donovan uses legitimate Massachusetts municipal finance law ruthlessly, forcing honest craft to beat real institutional inertia rather than a cartoon villain).",
            },
            "core_problem": "Building morally and mathematically clean open-source code is not enough in real Massachusetts governance: black-letter Section 14 municipal surety law threatens to disqualify the charter tonight.",
            "pressure_and_dilemma": "Claire cannot post $1.5M personally while Halvorsen freezes her bank accounts, and Konrad cannot give commercial utility consulting advice without violating Bern's five-year tripwire.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's incoming 2024 mirror archive remains indexed until Thursday while Konrad honors his strict six-foot firewall inside BPL.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora stays at BPL auditing Dorchester load tables with Rachel, preparing the econometric scrutiny that will ambush NEBS's shutoff ledgers tomorrow.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire refuses to let NEBS's 21% manual-enrollment system swallow Dorchester by statutory default and prepares to face Raymond Donovan at 8:30 PM.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Raymond Donovan invoked Massachusetts Municipal Finance Act Section 14 demanding a $1.5M performance surety bond by Thursday noon",
                        "Donovan meets Commissioner Diane Calloway at 8:30 PM across from the State House",
                    ],
                    "falsely_believes": [
                        "No private or community municipal credit pool in Massachusetts can underwrite $1.5M inside thirty-six hours",
                    ],
                    "hides": [
                        "Real dread recognizing Section 14 is the one statutory lock she cannot simply out-litigate",
                    ],
                    "must_not_know": [
                        "That Tobias and Kowalski will locate a lawful Dorchester credit-union & municipal weatherization surety pool tomorrow morning",
                    ],
                    "nested_tom": [
                        "Claire believes Donovan genuinely thinks her open-source build will collapse in February snow",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Miriam's Stowe bilingual exit card and k = 0.000 code passed initial Dorchester ward tests cleanly",
                        "Konrad strictly stayed six feet away by the windowsill honoring his Bern compliance wall",
                    ],
                    "falsely_believes": [
                        "Her code is already stress-tested for full 60,000-household production load",
                    ],
                    "hides": [
                        "Quiet joyous pride hearing Dorchester ward reps laugh in relief at an honest one-click exit receipt",
                    ],
                    "must_not_know": [
                        "That legacy Boston CSV billing pipes contain duplicate Dorchester triple-decker sub-meter IDs that will crash throughput tomorrow night",
                    ],
                    "nested_tom": [
                        "Rachel believes Claire Hargrove is the only lawyer in Boston tough enough to go toe-to-toe with Raymond Donovan tonight",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Dorchester ward delegates immediately trusted her June Stowe bilingual plain-language exit card",
                        "Donovan's 8:30 PM briefing is the real pivot point for keeping Thursday noon alive",
                    ],
                    "falsely_believes": [
                        "Konrad's Bern Consulate summons tomorrow is still mainly about David Chen's proffer rather than a cropped September 18 email",
                    ],
                    "hides": [
                        "Deep quiet happiness smelling Beat One's dark Sumatran roast beside honest civic work",
                    ],
                    "must_not_know": [
                        "The exact contents of Martin Lindqvist's Exhibit Zurich-9 until Konrad shares it with her back at the guesthouse tonight",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad can read Raymond Donovan's civic pride cleanly at 8:30 PM without crossing a single Bern compliance rail",
                    ],
                },
            },
            "cause_and_effect": "Raymond Donovan files his Section 14 surety objection at 4:40 PM -> Because of that, Tobias breaks up the BPL bilingual-exit celebration with the $1.5M bond cliff, sending Claire, Miriam, and Konrad (strictly as a private citizen) to face Donovan and Commissioner Calloway at 8:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Dismisses Donovan as a corrupt lobbyist they can easily expose.",
                    "original_chosen_reaction": "Respects Donovan immediately as a formidable 20-year municipal finance veteran wielding genuine black-letter law and real February-blizzard fears.",
                    "new_light_reframe": "Elevates Act III's obstacle into grounded HBO civic realism.",
                    "voice_fingerprint_check": "Crisp Massachusetts legal respect ('not Grant Halvorsen', 'real black-letter law', 'scores ninety-nine percent').",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Gives a speech about saving the world with open source.",
                    "original_chosen_reaction": "Delights specifically in Dorchester ward reps laughing at a dated confirmation receipt and notes Konrad's six-foot compliance margin cleanly.",
                    "new_light_reframe": "Grounds authentic scholarly/craft flow in concrete human utility.",
                    "voice_fingerprint_check": "Precise quant warmth ('Zero drop-off across both English and Spanish', 'printed a dated confirmation receipt', 'six feet back by the windowsill').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet earned joy watching Miriam's June Stowe craft touch real Dorchester families without any manipulative gimmickry.",
                    "whole_life_pressure": "Must tell Miriam honestly about Exhibit Zurich-9 tonight after the 8:30 PM briefing without ruining her focus right now.",
                    "sensory_perceptions": {
                        "sight": "Warm green bankers' lamps reflecting off bilingual exit cards and Rachel's telemetry graphs.",
                        "hearing": "Claire outlining Raymond Donovan's twenty-year municipal finance pedigree.",
                        "touch_and_kinesthetics": "Warm steel thermos of dark Sumatran coffee resting on the marble sill.",
                        "smell": "Coarse-ground dark Sumatran coffee and warm vegetable soup.",
                        "taste": "Rich coffee aroma.",
                    },
                    "triggered_memories": ["Beat 1's Montpelier roast deployed as a clever parlor trick versus setting that same thermos down today with zero hidden strings."],
                    "emotions": {"surface_emotion": "warm unhurried steadiness", "hidden_underlying_emotion": "sharp strategic curiosity sizing up Raymond Donovan's veteran municipal pride"},
                    "needs": ["Accompany Claire and Miriam to the 8:30 PM State House briefing strictly within Bern's non-consulting rails"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine craft flow replacing months of corporate dread.",
                    "whole_life_pressure": "Picked up her mother's prescriptions at noon before catching the Green Line to Copley.",
                    "sensory_perceptions": {
                        "sight": "Clean green latency bars beside Nora's red-penned Cohort A tables.",
                        "hearing": "Tobias laying out the $1.5M Section 14 surety requirement.",
                        "touch_and_kinesthetics": "Warm keyboard keys beneath tired fingertips.",
                        "smell": "Dark Sumatran coffee drifting from the sill.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": ["The dread of Meridian's Q3 opt-out smoothing request compared to the pride of watching ward delegates test real code."],
                    "emotions": {"surface_emotion": "bright clear pride", "hidden_underlying_emotion": "stubborn determination to keep the code ready while the lawyers fight the surety war"},
                    "needs": ["Prepare full 60,000-household production load simulations tonight with Nora"],
                    "intentions": "Stay at BPL with Nora to build the full-scale Boston CSV stress harness.",
                    "internal_monologue": "Wait until they try to tell Commissioner Calloway this code is amateur hour. Let Claire handle Donovan while Nora and I stress-test every single street in Dorchester.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact colliding with real municipal-finance law.",
                    "whole_life_pressure": "Sarah Alvarez is drafting her opposition to Halvorsen's bank freeze tonight.",
                    "sensory_perceptions": {
                        "sight": "Blue statutory cover of Donovan's Section 14 objection.",
                        "hearing": "Miriam's calm, unpanicked readiness to face Donovan at 8:30.",
                        "touch_and_kinesthetics": "Cold wool coat slung quickly over her forearm.",
                        "smell": "Library oak and melting snow on Tobias's jacket.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Negotiating a 2021 winter tariff extension across from Raymond Donovan when she was Assistant AG."],
                    "emotions": {"surface_emotion": "taut seasoned grit", "hidden_underlying_emotion": "quiet relief not having to walk into Beacon Hill alone tonight"},
                    "needs": ["Prevent Commissioner Calloway from awarding NEBS automatic fallback tonight at 8:30 PM", "Buy 24 hours to find a lawful $1.5M surety underwriter"],
                    "intentions": "Take Miriam and Konrad across from the State House to meet Calloway and Donovan.",
                    "internal_monologue": "I know Raymond Donovan's pride. He hates looking like he hid behind a technicality when South Boston treasurers are watching. Let us see what Konrad spots across that table.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete free-willed focus; zero active triggers.",
                    "whole_life_pressure": "Stowe field director emailed asking whether her Dorchester pilot data can be cited in spring rural-urban comparative notes.",
                    "sensory_perceptions": {
                        "sight": "Konrad's dark Sumatran thermos resting respectfully six feet from the laptops.",
                        "hearing": "Snow ticking softly against BPL's arched stone windows.",
                        "touch_and_kinesthetics": "Crisp bilingual laminated exit cards tucked inside her satchel.",
                        "smell": "Dark coffee and warm soup.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 58 laying June Stowe consent sheets cleanly on oak."],
                    "emotions": {"surface_emotion": "calm luminous grit", "hidden_underlying_emotion": "deep warmth noticing Konrad brought dark Sumatran coffee without a single flourish"},
                    "needs": ["Show Commissioner Calloway real bilingual Dorchester exit cards tonight at 8:30 PM"],
                    "intentions": "Walk with Claire and Konrad up Beacon Hill for the 8:30 PM winter-reliability briefing.",
                    "internal_monologue": "Donovan wants to turn this into bond paperwork so nobody asks how many Dorchester families his company leaves out in the cold. Let us bring the real cards into the room.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Restless litigator drive hunting a lawful municipal surety workaround before morning.",
                    "whole_life_pressure": "Soaked winter shoes from sprinting down Beacon Street.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes melting across the blue cover of Donovan's filing.",
                        "hearing": "Claire acknowledging Section 14 is black-letter law.",
                        "touch_and_kinesthetics": "Cold wet collar sticking against his neck.",
                        "smell": "Wet wool and warm soup.",
                        "taste": "Cold snow air.",
                    },
                    "triggered_memories": ["Reading Massachusetts municipal credit-union energy co-op statutes during law review."],
                    "emotions": {"surface_emotion": "urgent analytical energy", "hidden_underlying_emotion": "spark of a statutory idea about municipal energy credit pools"},
                    "needs": ["Check Massachusetts municipal weatherization reserve and credit-union surety statutes with Kowalski tonight"],
                    "intentions": "Head back to Kowalski's library immediately to test whether Dorchester credit unions can co-sign a Section 14 surety pool.",
                    "internal_monologue": "Section Fourteen requires a liquid Massachusetts surety obligor, not a corporate balance sheet. Let me pull the municipal credit-union reserve statute with Kowalski tonight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s99},
        "player_handoff": {
            "active_dilemma": "Raymond Donovan's legitimate Section 14 objection threatens to lock NEBS in as Dorchester's automatic winter fallback at 8:30 PM tonight because your coalition lacks a $1.5M performance surety bond.",
            "prompt": "Entering the wood-paneled State House Rotunda Cafe at 8:30 PM beside Claire Hargrove and Miriam as Raymond Donovan and Commissioner Diane Calloway review NEBS's fallback contract, how do you test Donovan's twenty-year municipal-audit pride without crossing Bern's zero-consulting boundary?",
        },
    }
    beats.append((p99, b99))

    # =========================================================================
    # BEAT 100: Tue Dec 1, 2026 - 8:30 PM | State House Rotunda Cafe | "The Surety Wall"
    # PLANT NEW TRIGGER #1: trg_surety_daylight_test on npc_raymond_donovan!
    # =========================================================================
    p100 = (
        "Advancing two hours and forty-five minutes to 8:30 PM inside the quiet wood-paneled Beacon Street cafe "
        "across from the Massachusetts State House where snow gathers on the sill, I keep both hands flat on the "
        "table beside Miriam and Claire Hargrove strictly as an unpaid private observer while Commissioner Diane "
        "Calloway listens to NEBS Managing Director Raymond Donovan press his Section 14 surety objection. When "
        "Donovan mocks Cambridge theorists who never survived a February freeze and urges Calloway to sign NEBS's "
        "fallback contract tonight without wasting Wednesday on open-source volunteers, I offer zero software or "
        "tariff advice under Bern's rules and ask Donovan one quiet, respectful question aimed squarely at his "
        "twenty-year South Boston municipal-audit reputation: if NEBS's private manual system truly beats honest "
        "defaults in a hard winter, why ask Commissioner Calloway to sign in the dark tonight instead of laying "
        "NEBS's own 2023-through-2025 Dorchester winter shutoff and opt-in ledgers side-by-side at tomorrow's two PM "
        "public tariff session?"
    )
    s100 = "\n".join([
        "INT. STATE HOUSE ROTUNDA CAFE - NIGHT",
        "",
        "Snow coats Beacon Street glass. Raymond Donovan taps his thick Section 14 binder cleanly beside Commissioner Diane Calloway's saucer. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_state_house_rotunda_cafe",
            magnitude=50,
            changes={
                "lighting": "warm_amber_booth_lamps_against_snowy_beacon_hill_night",
                "atmosphere": "high_stakes_municipal_tariff_showdown_across_wooden_booth",
                "access_security": "public_beacon_street_cafe_opposite_massachusetts_state_house",
            },
            cause="Emergency municipal winter-reliability briefing convenes with Calloway, Donovan, Hargrove, Miriam, and Konrad",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_diane_calloway",
            magnitude=50,
            changes={
                "location": "state_house_rotunda_cafe",
                "age": 53,
                "role": "massachusetts_dpu_emergency_winter_reliability_chair",
                "emotional": "sober_fiscally_guarded_command",
                "knowledge_gained": "hargrove_and_miriam_contested_nebs_automatic_fallback_ahead_of_wednesday_tariff_session",
            },
            cause="Commissioner Diane Calloway weighs statutory surety compliance against real Dorchester heating outcomes",
        ),
        "",
        "RAYMOND DONOVAN",
        "Nothing personal, Claire, you were a damned fine Assistant AG when we worked Worcester in twenty-one. Yet Section Fourteen does not care about noble open-source speeches. Come February fifteenth at twelve below zero, if a volunteer billing server drops one batch file, Dorchester city councilors do not call Cambridge professors; they call Commissioner Calloway and they call me. NEBS already holds a three-million-dollar Massachusetts surety bond on file. Sign the fallback tariff tonight, Diane, and every pipe stays warm Thursday at noon.",
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "I am not signing a sixty-thousand-household winter tariff on a cafe napkin at eight-thirty PM, Raymond, even if your surety bond is clean. Still, Claire, his statutory point stands: unless your public-interest coalition puts a verifiable one-point-five-million-dollar municipal surety guarantee on my bench before Wednesday afternoon closes, Massachusetts law ties my hands completely.",
        "",
        "Donovan turns his steady veteran gaze toward Konrad's quiet challenge naming his South Boston audit standing, his pride unmistakably hooked. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_raymond_donovan",
            magnitude=75,
            changes={
                "location": "state_house_rotunda_cafe",
                "age": 59,
                "role": "nebs_managing_director_and_former_ma_municipal_finance_deputy",
                "emotional": "gruff_seasoned_certainty -> stung_veteran_pride_accepting_daylight_duel",
                "knowledge_gained": "konrad_challenged_him_to_lay_nebs_2023_2025_dorchester_ledgers_on_wednesday_2pm_record",
            },
            cause="Konrad invokes Donovan's twenty-year South Boston municipal-audit reputation without a single word of utility consulting",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_surety_daylight_test",
            trigger_id="trg_surety_daylight_test",
            targets=["npc_raymond_donovan"],
            magnitude=100,
            changes={
                "name": "The Winter Surety Daylight Test",
                "activation_status": "active",
                "targets": ["npc_raymond_donovan"],
                "condition": "Whenever Raymond Donovan moves before Massachusetts municipal bond officers or DPU Chair Diane Calloway to disqualify an open-source Dorchester heating charter as fiscally reckless compared to NEBS's private manual-enrollment system, his twenty-year reputation among South Boston and Dorchester municipal treasurers as the man who never misses a winter reliability audit compels him to submit NEBS's own 2023-2025 Dorchester winter shutoff and manual opt-in dropout ledgers alongside the open charter's live stress-test metrics rather than relying solely on behind-closed-doors procurement delays.",
                "exceptions": [
                    "Suspended if the Massachusetts State Treasurer invokes an emergency liquidity moratorium barring disclosure of active municipal credit bids during a declared regional bond downgrade",
                    "Does not require NEBS to disclose proprietary non-Massachusetts private commercial billing contracts outside municipal utility tariffs",
                ],
                "hard_invariants": [
                    "Raymond Donovan retains full ruthless Massachusetts legislative and bond-market agency to lobby lawmakers, enforce statutory surety requirements, and challenge technical readiness without ever collapsing into a cartoon crook",
                    "Cannot be dissolved until Dorchester's December 2026 winter heating routing is formally assigned under a certified public tariff or NEBS withdraws its competing municipal bid",
                ],
                "intensity_driver": "twenty_year_south_boston_audit_pride_stung_by_konrad_asking_why_sign_in_the_dark",
            },
            cause="Konrad plants trg_surety_daylight_test straight into Raymond Donovan's authentic veteran municipal-reliability pride",
        ),
        "",
        "RAYMOND DONOVAN",
        "Listen carefully, Mr. Lindner, whoever is signing your Swiss passbook these days: nobody in South Boston or Dorchester has ever accused Ray Donovan of hiding behind a dark room. My company posted ninety-nine-point-one percent billing uptime across three straight Massachusetts winters. You want NEBS's 2023-through-2025 Dorchester winter reliability and shutoff ledgers laid right on Diane's oak bench at two o'clock tomorrow afternoon? Fine. I will bring every bound page myself, and we will see how pretty your friends' bilingual cards look next to real winter uptime and a real surety bond.",
        "",
        "CLAIRE HARGROVE",
        "Done, Raymond. Two o'clock tomorrow afternoon, full ledgers in plain daylight, and my team brings both the live zero-friction telemetry and a Massachusetts-backed Section Fourteen surety guarantee. Let Dorchester city councilors compare ninety-nine-percent server uptime on twenty-one percent of homes against honest seventy-eight-point-six-percent winter retention with zero paper traps. Good night, Commissioner.",
        "",
        "MIRIAM",
        "Thank you for keeping the hearing room open until two o'clock tomorrow, Commissioner Calloway. Dorchester residents deserve numbers laid flat on oak before anyone signs a winter contract. Come on, Konrad; let us get back across the river while you finally tell me what Basel really said this afternoon.",
    ])

    b100 = {
        "turn_metadata": {
            "beat_id": 100,
            "scene_title": "The Surety Wall",
            "location_id": "loc_state_house_rotunda_cafe",
            "in_world_timestamp": "2026-12-01T20:30:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 8:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 99 (2026-12-01T17:45:00Z) to Tuesday, Dec 1, 2026 at 8:30 PM UTC.",
            "why_cut_here": "Cuts right as Konrad stays 100% inside Bern's zero-consulting rails yet plants new conditional trigger trg_surety_daylight_test straight into Raymond Donovan's authentic twenty-year municipal-audit pride, locking Wednesday's 2:00 PM public ledger clash while Miriam notices Konrad is still holding back Basel's afternoon news.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Raymond Donovan wants Commissioner Calloway to award NEBS automatic fallback tonight under Section 14; Konrad wants Donovan's municipal pride to force NEBS's 2023-2025 Dorchester ledgers onto tomorrow's open record without uttering a syllable of utility advice.",
                    "what_if_they_fail": "Calloway awards NEBS the fallback tariff tonight or tomorrow on unchallenged uptime claims.",
                    "why_now": "Donovan's 8:30 PM briefing is the exact hinge before Wednesday's 2:00 PM emergency DPU tariff hearing.",
                },
                "value_charge_flip": "nebs_ambush: silent_statutory_knockout -> bound_to_public_2023_2025_dorchester_ledger_duel",
                "active_opposition_and_clock": "Wed Dec 2 2:00 PM DPU tariff & surety hearing (17h 30m); Wed Dec 2 5:15 PM Swiss Consulate review (20h 45m); Thu Dec 3 noon default (39h 30m).",
                "someone_behaves_badly": "Donovan fires a sharp partisan jab at Konrad ('whoever is signing your Swiss passbook these days') while trying to rush a 60,000-home tariff onto a cafe napkin.",
            },
            "core_problem": "Donovan's statutory $1.5M surety hurdle is genuinely formidable, and his 99.1% uptime slogan hides who never cleared manual enrollment in the first place.",
            "pressure_and_dilemma": "Claire has just promised Commissioner Calloway a $1.5M Massachusetts-backed surety guarantee by 2:00 PM tomorrow without having one yet, while Konrad now owes Miriam the unvarnished truth about Exhibit Zurich-9 tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active in Basel; Konrad honors Bern's non-consulting wall completely across the cafe table.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Primed for Beat 104 collision! Once Donovan brings NEBS's 2023-2025 Dorchester ledgers tomorrow, Nora's denominator rigor can audit his 99.1% claim live.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire refuses to cede Dorchester to NEBS's 21% manual-enrollment vendor and commits publicly to bringing both live telemetry and statutory surety tomorrow at 2:00 PM.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "NEWLY PLANTED! Hooks onto Donovan's twenty-year South Boston audit pride, compelling him to lay NEBS's 2023-2025 Dorchester shutoff and opt-in ledgers onto tomorrow's 2:00 PM DPU record.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_donovan": {
                    "knows": [
                        "Commissioner Calloway refused to sign tonight and set a 2:00 PM Wednesday tariff session",
                        "He committed on-record to bringing NEBS's 2023-2025 Dorchester winter reliability and shutoff ledgers tomorrow",
                    ],
                    "falsely_believes": [
                        "NEBS's 99.1% uptime metric on enrolled accounts will crush an open-source coalition in front of Diane Calloway",
                    ],
                    "hides": [
                        "Genuine disdain for Cambridge academics paired with unshakeable confidence that Claire cannot raise a $1.5M surety bond by 2:00 PM tomorrow",
                    ],
                    "must_not_know": [
                        "That Nora Lindholm will instantly isolate the 14,800 manual-enrollment dropouts hidden outside NEBS's 99.1% denominator",
                    ],
                    "nested_tom": [
                        "Donovan believes Claire is bluffing about bringing a Massachusetts-backed $1.5M surety guarantee tomorrow afternoon",
                    ],
                },
                "npc_diane_calloway": {
                    "knows": [
                        "Both Claire Hargrove and Raymond Donovan agreed to bring full numbers and surety proof to 2:00 PM Wednesday",
                    ],
                    "falsely_believes": [
                        "Claire probably already has a foundation or municipal bank lined up for the $1.5M surety bond",
                    ],
                    "hides": [
                        "Dry quiet respect watching Miriam stay utterly calm while two Massachusetts utility veterans traded blows",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen just froze Claire's personal bank accounts this afternoon",
                    ],
                    "nested_tom": [
                        "Calloway believes Donovan genuinely welcomes a daylight reliability audit of his 2023-2025 ledgers",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad just hooked Donovan's municipal pride cleanly without violating a single Bern compliance rule",
                        "Konrad has been holding back something heavy from Basel's 3:10 PM speakerphone call",
                    ],
                    "falsely_believes": [
                        "Konrad waited to tell her only to avoid alarming Claire before the 8:30 PM meeting",
                    ],
                    "hides": [
                        "Fierce affectionate clarity intending to draw the whole Swiss truth out of him tonight at the guesthouse",
                    ],
                    "must_not_know": [
                        "The exact September 18, 2024 wording of Exhibit Zurich-9 until Konrad opens his notebook back in Cambridge",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad is slipping back into trying to carry his European exposure alone so he does not burden her 48-hour Dorchester build",
                    ],
                },
            },
            "cause_and_effect": "Raymond Donovan presses Calloway to lock NEBS in tonight under Section 14 -> Because of that, Konrad uses pure public-transparency curiosity (zero consulting advice) to plant trg_surety_daylight_test into Donovan's South Boston pride, buying 17.5 hours and forcing NEBS's 2023-2025 Dorchester ledgers into tomorrow's daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_donovan",
                    "obvious_cliche_reaction": "Twirls his mustache and refuses to share NEBS's data like a guilty cartoon lobbyist.",
                    "original_chosen_reaction": "Proudly vows to carry every bound page of NEBS's 2023-2025 Dorchester ledgers onto Diane Calloway's bench himself because he genuinely believes his 99.1% uptime proves his craft.",
                    "new_light_reframe": "Makes trg_surety_daylight_test psychologically inevitable — his blind spot is his own selective denominator, not cartoonish corruption.",
                    "voice_fingerprint_check": "Gruff Boston utility veteran ('twelve below zero', 'signing your Swiss passbook', 'every bound page myself').",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "obvious_cliche_reaction": "Instantly sides with the idealistic protagonists and waives state law.",
                    "original_chosen_reaction": "Refuses Donovan's cafe-napkin rush AND refuses to waive Section 14 surety law for Claire, holding both sides to hard institutional standards.",
                    "new_light_reframe": "Keeps Massachusetts governance wholly realistic and high-stakes.",
                    "voice_fingerprint_check": "Sober regulatory command ('on a cafe napkin', 'Massachusetts law ties my hands completely').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Old precision redirected purely toward daylight parity; instantly aware Miriam caught his quiet reserve about Basel.",
                    "whole_life_pressure": "Must cross the snowy Charles River back to Cambridge and lay Exhibit Zurich-9 completely open beside Miriam.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes drifting past yellow Beacon Street streetlamps; Miriam's warm steady eyes reading his silence.",
                        "hearing": "Donovan's chair scraping back cleanly across wood floorboards.",
                        "touch_and_kinesthetics": "Warmth of Miriam's hand resting briefly over his wool cuff as they stand.",
                        "smell": "Roast coffee and damp Beacon Hill wool.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Beat 7 on Alder Ridge's foggy balcony realizing withholding bad news to 'protect' Miriam only hurts her trust."],
                    "emotions": {"surface_emotion": "composed quiet focus", "hidden_underlying_emotion": "deep grateful relief knowing he does not have to carry Exhibit Zurich-9 through the night alone"},
                    "needs": ["Tell Miriam everything about Dr. Annika Vogel and Exhibit Zurich-9 honestly tonight", "Keep his Bern wall untouched"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_donovan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_surety_daylight_test taking deep root in his twenty-year municipal-audit pride.",
                    "whole_life_pressure": "Has to call his Quincy operations deputy tonight to pull all three bound Dorchester winter binders before 9:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's steady unblinking chin across the cafe wood.",
                        "hearing": "Konrad's calm European question cutting straight past his Section 14 talking points.",
                        "touch_and_kinesthetics": "Thick leather handle of his Section 14 binder solid in his grip.",
                        "smell": "Strong black coffee and snow.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Standing in front of South Boston's municipal treasury board in 2019 defending his billing uptime without flinching."],
                    "emotions": {"surface_emotion": "gruff confident challenge", "hidden_underlying_emotion": "stung pride determined to bury Cambridge theorists with real Massachusetts winter spreadsheets tomorrow"},
                    "needs": ["Pull NEBS's 2023-2025 Dorchester winter ledgers tonight", "Check quietly whether Claire actually has a Massachusetts surety obligor"],
                    "intentions": "Walk straight back to his car, call Quincy for the 2023-2025 binders, and crush the 2:00 PM session tomorrow.",
                    "internal_monologue": "Ninety-nine-point-one percent uptime across three straight winters. Let the Swiss professor and Claire Hargrove stare at real Dorchester spreadsheets at two o'clock tomorrow.",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Public-service pragmatism refusing shortcuts from either private vendors or civic idealists.",
                    "whole_life_pressure": "Dorchester's city councilor has already left three voicemails demanding assurance that zero elderly residents lose heat Thursday.",
                    "sensory_perceptions": {
                        "sight": "Snow piling fast along Beacon Street curbstone.",
                        "hearing": "Both sides committing cleanly to 2:00 PM Wednesday.",
                        "touch_and_kinesthetics": "Heavy winter gloves tucked neatly into her coat pockets.",
                        "smell": "Cafe espresso and cold night air.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Signing an emergency winter gas-shutoff stay in 2020 with four hours to spare."],
                    "emotions": {"surface_emotion": "cool impartial firmness", "hidden_underlying_emotion": "quiet hope that Claire actually delivers a lawful $1.5M surety bond tomorrow"},
                    "needs": ["Verify both sides' numbers and surety legality at 2:00 PM Wednesday"],
                    "intentions": "Return to her DPU office to draft tomorrow's 2:00 PM public tariff order.",
                    "internal_monologue": "Good. Let Raymond put his Dorchester ledgers on oak and let Claire prove she can actually back a zero-friction charter with real Massachusetts surety.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact locking her into finding a $1.5M surety solution before 2:00 PM tomorrow.",
                    "whole_life_pressure": "Her personal bank accounts are under emergency attachment threat by Halvorsen while she just promised $1.5M in municipal surety.",
                    "sensory_perceptions": {
                        "sight": "Donovan striding confidently out into the snow toward Tremont Street.",
                        "hearing": "Miriam quietly steering Konrad toward Cambridge.",
                        "touch_and_kinesthetics": "Cold phone buzzing with a text from Tobias about Massachusetts municipal credit-union statutes.",
                        "smell": "Cold December snow and coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Pulling an all-nighter at the Attorney General's office when the odds looked ten to one."],
                    "emotions": {"surface_emotion": "crisp fearless resolve", "hidden_underlying_emotion": "fierce gratitude for how effortlessly Konrad forced Donovan's ledgers into daylight"},
                    "needs": ["Call Tobias and Daniel Kowalski immediately about the Massachusetts credit-union surety idea"],
                    "intentions": "Head straight back to Kowalski's office to build the $1.5M Dorchester credit-union surety pool overnight.",
                    "internal_monologue": "Konrad just got Ray Donovan to carry his own Dorchester opt-in ledgers straight into Nora Lindholm's lap tomorrow. Now I just have to raise a million-five in Massachusetts municipal surety by two o'clock.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear loving perception reading Konrad's quiet tension across the whole dinner hour.",
                    "whole_life_pressure": "Tomorrow morning brings final bilingual card sign-off and 2:00 PM DPU tariff testimony.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching lightly along Konrad's wool coat shoulders as they step toward the door.",
                        "hearing": "Claire already dialing Tobias on the sidewalk.",
                        "touch_and_kinesthetics": "Warmth of Konrad's wrist solid beneath her gloved fingers.",
                        "smell": "Crisp falling snow and cedar.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept. Still choosing the room.' on a creased white card."],
                    "emotions": {"surface_emotion": "warm unhurried steadiness", "hidden_underlying_emotion": "quiet fierce determination not to let Konrad hide inside stoic armor over Basel's news tonight"},
                    "needs": ["Hear the unvarnished truth about Basel's afternoon call once they reach Cambridge"],
                    "intentions": "Ride back to the Cambridge guesthouse with Konrad and strip away the day's cold armor together.",
                    "internal_monologue": "Whatever Helene Keller told him at three-ten, he carried it silently through BPL and Beacon Hill so he would not rattle Claire. Not tonight. Tonight we put it on the bedside table together.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s100},
        "player_handoff": {
            "active_dilemma": "You planted trg_surety_daylight_test cleanly into Raymond Donovan's veteran pride, securing tomorrow's 2:00 PM public Dorchester ledger duel while staying 100% inside Bern's compliance rails; now Miriam walks you back across the snowy river to Cambridge asking for the whole truth about Basel's afternoon call.",
            "prompt": "Returning to the quiet top-floor Cambridge guesthouse room at 10:40 PM as December snow drifts past the dormer glass, how do you share Lindqvist's cropped September 18 Exhibit Zurich-9 honestly with Miriam and meet her unguarded warmth tonight?",
        },
    }
    beats.append((p100, b100))

    return beats


def build_beats_101_to_104() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 101-104 (Episode 2: Unarmored Hours & The Shutoff Ledgers)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 101: Tue Dec 1, 2026 - 10:40 PM | Cambridge Guesthouse Room | "Unarmored Hours"
    # EARNED CONSENSUAL ADULT INTIMACY SEQUENCE #1 (50% non-graphic soft-erotic literary prose).
    # Distant Callback to Beat 16's creased index card & Beat 35's 11-minute Zurich shift.
    # =========================================================================
    p101 = (
        "Advancing two hours and ten minutes to 10:40 PM Tuesday inside our warm lamp-lit Cambridge guesthouse "
        "room as heavy snow drifts past the brick dormer, I stop guarding Basel's afternoon news completely and "
        "lay my leather notebook open beside Beat Sixteen's creased white index card, reading Miriam every harsh "
        "word of Martin Lindqvist's cropped September eighteenth Exhibit Zurich-Nine and Dr. Annika Vogel's "
        "five-fifteen PM Consulate summons tomorrow. When Miriam closes my notebook cleanly with both warm palms, "
        "reminds me softly that nobody sitting on her side of the table gets to fight tomorrow behind cold glass, "
        "and steps straight into my reach with unhurried adult certainty, I slide my fingers warmly along her waist "
        "and draw her close."
    )
    s101 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Snow drifts silently past narrow dormer panes. Miriam closes Konrad's open September 2024 notebook cleanly, setting Beat Sixteen's creased white index card square on top. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_against_quiet_december_snowfall",
                "atmosphere": "unhurried_unguarded_adult_closeness_after_honest_swiss_disclosure",
            },
            cause="Konrad lays Exhibit Zurich-9 completely open beside Miriam instead of carrying his Swiss exposure alone",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "steady_practical_focus -> warm_unguarded_chosen_desire",
                "knowledge_gained": "lindqvist_filed_cropped_september_18_2024_exhibit_zurich_nine_for_wednesday_515pm_vogel_session",
                "physiological": "flushed_warm_unhurried_closeness_beneath_bedside_lamp",
            },
            cause="Miriam absorbs the full truth of Exhibit Zurich-9 without flinching and meets Konrad in unshielded adult intimacy",
        ),
        "",
        "MIRIAM",
        "Thank you for not hiding Exhibit Zurich-Nine inside your coat pocket until five o'clock tomorrow, Konrad. Martin Lindqvist lifted one cropped paragraph off a server whose clock he already shifted by eleven minutes in October, and Dr. Annika Vogel is about to learn you do not fold under cropped paper. Now leave Zurich shut on the desk until seven in the morning.",
        "Look at me instead of that summons border. All afternoon you sat two feet outside Daniel Kowalski's glass door keeping every rule spotless so Dorchester and I stayed untouched. You do not sit outside any glass wall in this room.",
        "",
        "She rises onto her toes slowly, pressing her warm mouth against his as her fingertips slide softly into the dark hair at his nape. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "ice_cold_forensic_alertness -> deeply_present_unshielded_tenderness",
            },
            cause="Konrad drops every last shred of European stoic distance to meet Miriam in complete mutual equality",
        ),
        "",
        "MIRIAM",
        "Yes... kiss me slowly like that, letting your breath warm my lips before you move down along my jaw and throat. Unbutton your dark wool shirt and slide both hands cleanly under my soft sweater onto the warmth of my waist and ribs.",
        "Mmm... feel how completely Boston and Bern drop away when your mouth lingers right here across my collarbone? Pull me gently onto the quilt beside you, Konrad. No stoic distance between us, no timers clicking across an ocean, just your palms warm along my spine and my lips tracing slowly down the side of your neck.",
        "",
        "Wool sweaters fold quietly across the wooden chair as amber lamplight settles over unhurried, warm closeness beside the snow-lit window.",
        "",
        "MIRIAM",
        "Stay right here inside this quiet warmth with me, skin flush against skin, slow breath matching mine while December snow seals off the whole brick street outside. Feel how steady my hands stay over your shoulders when you stop guarding every flank by yourself. Tomorrow morning we brew dark Sumatran coffee, answer Montpelier's call, face Raymond Donovan at two, and meet Dr. Annika Vogel at five-fifteen with zero secrets left between us. Tonight just kiss me deeper, hold me close against you, and let the room belong purely to us.",
    ])

    b101 = {
        "turn_metadata": {
            "beat_id": 101,
            "scene_title": "Unarmored Hours",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-12-01T22:40:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 10:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h 10m from Beat 100 (2026-12-01T20:30:00Z) to Tuesday, Dec 1, 2026 at 10:40 PM UTC.",
            "why_cut_here": "Cuts at the warm emotional apex of earned consensual adult intimacy (50% non-graphic soft-erotic literary prose) setting up Beat 102's crisp +8h 30m HBO fade-to-black into Wednesday morning's Montpelier bombshell.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad to drop the solitary stoic glass wall he sat behind all day and meet her in full mutual vulnerability; Konrad wants to share Exhibit Zurich-9 honestly without hiding behind tactical poise.",
                    "what_if_they_fail": "Old European isolation creeps back between them right when twin 48h and 72h storms peak.",
                    "why_now": "Late Tuesday night before Wednesday's twin showdowns (2:00 PM Donovan/Calloway and 5:15 PM Annika Vogel).",
                },
                "value_charge_flip": "relational_armor: guarded_solitary_shielding -> wholly_chosen_mutual_warmth",
                "active_opposition_and_clock": "Snowy quiet breath between Tuesday's dual ambushes and Wednesday's 2:00 PM DPU tariff session + 5:15 PM Swiss Consulate interrogation.",
                "someone_behaves_badly": "null (earned contrast breath honoring authentic belonging over hollow control).",
            },
            "core_problem": "After sitting physically behind a compliance glass wall all afternoon while hiding Basel's bad news until dark, Konrad risks slipping back into solitary control instead of equal human belonging.",
            "pressure_and_dilemma": "Tomorrow brings simultaneous existential threats to Dorchester's heat, Claire's solvency, and Konrad's European future; tonight offers one quiet window of unguarded presence.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active in Basel; zero active triggers on Miriam Hale (100% trigger-free consensual adult intimacy).",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora works late at BPL auditing Dorchester load baselines ahead of tomorrow's 2:00 PM NEBS clash.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire works overnight with Tobias and Kowalski on the $1.5M Massachusetts credit-union surety structure.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan's Quincy staff pull NEBS's 2023-2025 Dorchester winter ledgers overnight for 2:00 PM Wednesday.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Martin Lindqvist's Zurich counsel filed cropped September 18, 2024 Exhibit Zurich-9 for Dr. Annika Vogel's 5:15 PM Wednesday Consulate session",
                        "Konrad chose full honesty over carrying his European risk in silence",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove's personal checking accounts will stay liquid at least until Friday's court hearing",
                    ],
                    "hides": [
                        "Deep unhurried tenderness loving the man Konrad chose to become after abandoning parlor games",
                    ],
                    "must_not_know": [
                        "That Prof. Gert and Margaret Hollis are calling at 7:10 AM tomorrow with both Nora's doctoral lifeline and news of Claire's dawn bank freeze",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad finally feels safe letting himself be held without keeping a tactical exit open",
                    ],
                },
            },
            "cause_and_effect": "Miriam asked Konrad for the full Basel truth leaving Beacon Hill in Beat 100 -> Because of that, Konrad lays Exhibit Zurich-9 completely open beside Beat 16's creased card, earning warm unarmored consensual closeness before Wednesday's dawn reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Offers melodramatic vows or loses her crisp grounded voice during an intimate beat.",
                    "original_chosen_reaction": "Links the literal glass wall Konrad sat outside all day directly to refusing glass walls inside their room, blending sharp forensic loyalty with warm unhurried adult sensuality.",
                    "new_light_reframe": "Deepens the thematic contrast between sterile control and freely chosen human belonging without ever naming any theory aloud.",
                    "voice_fingerprint_check": "Luminous, direct, sensory adult warmth ('cropped paragraph off a server', 'outside any glass wall in this room', 'dark Sumatran coffee').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Full emotional exhale letting go of solitary vigilance inside completely chosen adult parity.",
                    "whole_life_pressure": "Red-bordered Consulate summons resting shut beneath Beat 16's creased card until 7:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber bedside lamplight warming Miriam's face and dark hair against snow-lit brick outside.",
                        "hearing": "Soft hush of snow on dormer glass and Miriam's unhurried voice beside his ear.",
                        "touch_and_kinesthetics": "Warmth of her palms along his nape and ribs, steady pulse against his chest.",
                        "smell": "Wool, winter air, and faint cedar soap.",
                        "taste": "Warm lips.",
                    },
                    "triggered_memories": ["Beat 61's first quiet night after Season 1's storm when parlor tricks ended for good."],
                    "emotions": {"surface_emotion": "warm unguarded stillness", "hidden_underlying_emotion": "profound quiet gratitude for an equal who refuses to let him retreat behind glass"},
                    "needs": ["Rest wholly present beside Miriam before Wednesday's twin hearings"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free chosen devotion and calm sensual confidence.",
                    "whole_life_pressure": "Morning alarm set for 6:45 AM ahead of Wednesday's 2:00 PM DPU tariff showdown.",
                    "sensory_perceptions": {
                        "sight": "Konrad's dark eyes finally free of courtroom frost beneath warm lamp glow.",
                        "hearing": "Steady slow breath beside her collarbone.",
                        "touch_and_kinesthetics": "Warmth of his palms along her waist and spine against soft quilt cotton.",
                        "smell": "Winter snow and warm wool.",
                        "taste": "Warm kiss.",
                    },
                    "triggered_memories": ["Beat 91 three nights ago watching him let go of stoicism under this same dormer."],
                    "emotions": {"surface_emotion": "deep warm tenderness", "hidden_underlying_emotion": "quiet fierce joy knowing their intimacy carries zero scorekeeping or leverage"},
                    "needs": ["Hold Konrad completely in the present before Wednesday breaks"],
                    "intentions": "Stay wrapped in unhurried warmth with him until dawn.",
                    "internal_monologue": "He sat outside glass all afternoon so nobody could touch our work. Tonight there is no glass, no Bern, and no Boston, only the two of us choosing the room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry enduring craft pride operating cleanly from his zero-dollar Honorary Senior Fellow chair in Montpelier.",
                    "whole_life_pressure": "Late-night call with Faculty Senate Chair Margaret Hollis drafting an inter-university doctoral reconstitution memorandum for Nora.",
                    "sensory_perceptions": {
                        "sight": "Signed inter-university doctoral bylaw clause beside a fresh Massachusetts electronic docket alert.",
                        "hearing": "Snow sleeting quietly against his Montpelier study window.",
                        "touch_and_kinesthetics": "Stiff fingers tapping out a crisp morning briefing note.",
                        "smell": "Old walnut desk and faint chamomile.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 56 forfeiting his Emeritus pension supplement cleanly knowing a clean institution outlives any paycheck."],
                    "emotions": {"surface_emotion": "shrewd dry satisfaction", "hidden_underlying_emotion": "sharp alarm seeing an overnight Suffolk Superior Court ex-parte freeze hit Claire Hargrove's checking account"},
                    "needs": ["Call Miriam and Konrad at 7:10 AM with Nora's doctoral lifeline and Claire's dawn bank-freeze alert"],
                    "intentions": "Finalize Margaret Hollis's co-signature and dial Cambridge first thing at seven-ten.",
                    "internal_monologue": "Nora's five years of doctoral work will not die because David Chen burned his bridges. And somebody had better warn Claire Hargrove before she tries to buy coffee with a frozen debit card at eight AM.",
                    "offscreen_activity": "Prof. Gert and Faculty Senate Chair Margaret Hollis finalize an accredited inter-university external doctoral accreditation path for Nora Lindholm and catch an overnight ex-parte Suffolk bank-freeze order hitting Claire Hargrove's personal account.",
                },
            ],
        },
        "screenplay_beat": {"script": s101},
        "player_handoff": {
            "active_dilemma": "After honest disclosure of Exhibit Zurich-9 and warm unguarded adult closeness beside Miriam, snow settles over Cambridge through the night.",
            "prompt": "Cutting across an eight-hour-and-thirty-minute crisp HBO fade-to-black into pale snowy Wednesday morning at 7:10 AM as fresh dark Sumatran coffee brews and Prof. Gert calls on speaker from Montpelier beside Margaret Hollis, how do you receive their twin morning dispatches?",
        },
    }
    beats.append((p101, b101))

    # =========================================================================
    # BEAT 102: Wed Dec 2, 2026 - 7:10 AM | Cambridge Guesthouse Parlor | "The Montpelier Wire"
    # CRISP HBO FADE-TO-BLACK (+8h 30m) + Season 1 Callbacks (Prof. Gert's forfeited Emeritus pension
    # & Faculty Senate Chair Margaret Hollis from Beat 55-56)!
    # =========================================================================
    p102 = (
        "Cutting cleanly across an eight-hour-and-thirty-minute overnight fade-to-black into crisp snowy Wednesday "
        "morning at 7:10 AM with twenty-eight hours and fifty minutes left on Dorchester's winter cliff, I pour two "
        "mugs of Beat One's dark Sumatran coffee beside Miriam in her wool cardigan and tap speakerphone as Prof. "
        "Gert calls from Montpelier alongside Faculty Senate Chair Margaret Hollis. Greeting both of them with warm "
        "unsentimental respect knowing Prof. Gert still holds his zero-dollar Honorary Senior Fellow chair cleanly "
        "after forfeiting his Emeritus pension supplement in October, I listen closely as they deliver both a "
        "doctoral lifeline for Nora and an urgent Suffolk court warning about Claire Hargrove."
    )
    s102 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright snow glare fills the brick parlor. Miriam hands Konrad dark Sumatran coffee as Prof. Gert's crisp Vermont voice clicks live on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "bright_snow_reflected_wednesday_dawn_across_parlor_table",
                "atmosphere": "lucid_morning_after_clarity_meeting_twin_montpelier_dispatches",
            },
            cause="Crisp HBO fade-to-black cuts straight from night warmth to Wednesday morning's Montpelier call",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deeply_present_unshielded_tenderness -> lucid_wednesday_morning_readiness",
                "knowledge_gained": "gert_and_hollis_secured_external_doctoral_path_for_nora_and_halvorsen_froze_claire_checking_at_dawn",
            },
            cause="Konrad moves cleanly from morning warmth into Wednesday's dual regulatory and Swiss challenges",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good morning, you two, and spare me any pity about Vermont snow; an unsalaried Honorary Senior Fellow without his Emeritus pension supplement gets remarkable quiet before eight o'clock. I have Chairwoman Margaret Hollis sitting beside me in Montpelier because we read New Haven's committee-dissolution bylaws overnight.",
        "Good news first, strictly on academic merit with zero favors traded: under New England inter-university graduate reciprocity Rule Nine, New Haven cannot erase five years of completed doctoral credits if three accredited external economists certify Ms. Lindholm's published unredacted open-denominator replication audit. Margaret already secured preliminary co-signers from Amherst and Basel's independent European Econometrics Panel.",
        "",
        "Miriam leans toward the handset, smiling with sudden bright relief before Margaret Hollis's brisk tone shifts the room. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "emotional": "brisk_shrewd_triumph -> dry_unyielding_civic_vigilance",
                "knowledge_gained": "secured_inter_university_rule_9_reconstitution_path_for_nora_and_flagged_claire_dawn_account_freeze",
            },
            cause="Prof. Gert uses his unpaid Honorary Senior Fellow stature and Margaret Hollis's governance reach to shield Nora and warn Boston",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_claire_bank_freeze_order",
            magnitude=75,
            changes={
                "ownership_possession": "suffolk_ex_parte_clerk_order_served_on_claire_bank",
                "spatial_location": "suffolk_superior_electronic_docket_0630_est",
                "functional_or_digital_state": "ex_parte_prejudgment_attachment_freezing_claire_hargrove_personal_checking_under_halvorsen_2m_clawback",
            },
            cause="Grant Halvorsen obtains a dawn ex-parte bank attachment freezing Claire Hargrove's personal liquidity",
        ),
        "",
        "MARGARET HOLLIS (OVER SPEAKER)",
        "Tell Nora she still has to publish that full unredacted public-interest replication audit cleanly, Miriam; nobody hands out shortcuts on my signature. Now the urgent Suffolk docket alert Gert pulled at six-thirty: Grant Halvorsen's outside lawyers walked an ex-parte pre-judgment attachment past an overnight Suffolk duty magistrate. Claire Hargrove's personal checking account froze twenty minutes ago, and Halvorsen's affidavit conveniently omitted Bern's active criminal fraud indictment against him.",
        "",
        "MIRIAM",
        "Halvorsen left out his own Swiss fraud indictment on a sworn Massachusetts attachment affidavit? Margaret, Prof. Gert, thank you both more than I can say. Sarah Alvarez is going to tear that order to shreds at ten-thirty, and Claire is walking straight into a coffee counter right now without knowing her card is dead. I am texting Sarah and Nora the moment we hang up so nobody walks into morning blindsided.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Then call Sarah Alvarez first and Nora second, Miriam, and tell Nora to keep her math clean and her temper steady when Raymond Donovan steps up at two o'clock. And Konrad, keep both hands visibly inside Bern's compliance rails when you sit across from Dr. Annika Vogel at five-fifteen today. Remember what cost me my pension in October: sometimes the cleanest record in the world is the only armor that holds.",
    ])

    b102 = {
        "turn_metadata": {
            "beat_id": 102,
            "scene_title": "The Montpelier Wire",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-12-02T07:10:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 7:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h 30m via crisp HBO fade-to-black from Beat 101 (2026-12-01T22:40:00Z) to Wednesday, Dec 2, 2026 at 7:10 AM UTC.",
            "why_cut_here": "Cuts cleanly after an 8.5-hour fade-to-black directly into Wednesday morning's dual Montpelier dispatches — honoring Prof. Gert's permanently forfeited Emeritus pension and bringing back Margaret Hollis (Beat 55-56) with Nora's Rule 9 doctoral lifeline AND Halvorsen's dawn bank freeze on Claire.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert and Margaret Hollis want to protect Nora's five-year doctoral craft strictly on merit AND arm Sarah Alvarez against Halvorsen's dishonest dawn attachment order.",
                    "what_if_they_fail": "Claire gets blindsided financially hours before facing Raymond Donovan at 2:00 PM, while Nora thinks her PhD is dead.",
                    "why_now": "6:30 AM Suffolk ex-parte freeze just hit Claire's bank twenty minutes ago; 28h 50m left to Dorchester noon Thursday.",
                },
                "value_charge_flip": "morning_outlook: trapped_on_every_front -> nora_merit_lifeline_opened_while_claire_hit_by_dawn_freeze",
                "active_opposition_and_clock": "10:30 AM Sarah Alvarez emergency conference; 2:00 PM DPU tariff & surety session; 5:15 PM Swiss Consulate interrogation.",
                "someone_behaves_badly": "Grant Halvorsen's outside counsel secures an overnight ex-parte bank freeze against Claire by omitting Bern's active fraud indictment against Halvorsen from a sworn Massachusetts affidavit.",
            },
            "core_problem": "Halvorsen's personal financial ambush tries to break Claire's nerve on the exact morning she must assemble a $1.5M municipal surety guarantee for Dorchester.",
            "pressure_and_dilemma": "Nora's doctoral path stays strictly conditional on publishing her full unredacted public-interest audit (honoring trg_open_denominator_compact's Hard Invariant #2!), while Claire needs legal defense without feeling pitied.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's independent European Econometrics Panel stands ready to co-evaluate Nora's published audit purely on open peer review without violating Konrad's Oct 2028 wall.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Margaret Hollis explicitly confirms Rule 9 requires Nora's full unredacted public-interest replication audit — aligning Nora's personal academic rescue 100% with Hard Invariant #2!",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Tested brutally as Halvorsen freezes Claire's personal checking account six hours before her 2:00 PM DPU clash with Raymond Donovan.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan's 2023-2025 Dorchester ledgers are being boxed in Quincy for 2:00 PM.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Rule 9 inter-university graduate reciprocity preserves Nora's five doctoral years if three external economists certify her published unredacted audit",
                        "Halvorsen's dawn ex-parte attachment omitted Bern's criminal fraud indictment from its sworn Suffolk affidavit",
                    ],
                    "falsely_believes": [
                        "Claire has already seen the bank alert on her phone",
                    ],
                    "hides": [
                        "Warm quiet pride watching Miriam and Konrad build something far bigger than Alder Ridge",
                    ],
                    "must_not_know": [
                        "That legacy Boston CSV billing pipes contain a triple-decker sub-meter bug waiting to explode tonight",
                    ],
                    "nested_tom": [
                        "Gert believes Sarah Alvarez will turn Halvorsen's material omission into a devastating Massachusetts sanctions counter-motion",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Nora has an accredited Rule 9 doctoral rescue path contingent strictly on publishing her full unredacted audit",
                        "Claire's personal checking account just froze via an ex-parte affidavit hiding Halvorsen's Bern indictment",
                    ],
                    "falsely_believes": [
                        "Claire will accept Sarah Alvarez's legal counter-motion calmly without prickly pride",
                    ],
                    "hides": [
                        "Bright energized resolve after a restful, wholly unguarded night beside Konrad",
                    ],
                    "must_not_know": [
                        "That Tobias and Kowalski stayed up until 2:00 AM assembling a $1.5M Dorchester credit-union surety term sheet",
                    ],
                    "nested_tom": [
                        "Miriam believes Margaret Hollis never puts her signature on anything less than bulletproof academic governance",
                    ],
                },
            },
            "cause_and_effect": "Prof. Gert and Margaret Hollis pull overnight bylaws and Suffolk dockets in Montpelier -> Because of that, Wednesday dawn opens with both Nora's strict merit-based doctoral lifeline and the exact procedural flaw Sarah Alvarez needs to strike Halvorsen's bank freeze at 10:30 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a sentimental speech thanking Konrad for redeeming himself.",
                    "original_chosen_reaction": "Dismisses any pity over his permanently forfeited Emeritus pension with dry Vermont steel and warns Konrad bluntly that a spotless record is the only armor that survives Annika Vogel.",
                    "new_light_reframe": "Honors Season 1's real permanent cost while preserving Gert's unmistakable dry dignity.",
                    "voice_fingerprint_check": "Dry austere Montpelier wit ('spare me any pity about Vermont snow', 'gets remarkable quiet before eight o'clock', 'only armor that holds').",
                },
                {
                    "character_id": "npc_margaret_hollis",
                    "obvious_cliche_reaction": "Hands Nora an easy automatic replacement degree out of sympathy.",
                    "original_chosen_reaction": "Specifies strictly that nobody gets shortcuts on her signature: Nora must still publish the full unredacted public-interest audit to trigger Rule 9.",
                    "new_light_reframe": "Protects earned scholarly integrity and locks seamlessly with trg_open_denominator_compact.",
                    "voice_fingerprint_check": "Crisp faculty-senate rigor ('nobody hands out shortcuts on my signature', 'conveniently omitted Bern's active criminal fraud indictment').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested steadiness; zero self-pity over his Swiss summons, full appreciation for Gert and Hollis's unsentimental integrity.",
                    "whole_life_pressure": "Ten hours until Dr. Annika Vogel chairs his 5:15 PM Consulate review.",
                    "sensory_perceptions": {
                        "sight": "Bright morning snow glare across the brick parlor table and steaming dark Sumatran coffee.",
                        "hearing": "Prof. Gert's dry Vermont baritone clicking off the speakerphone.",
                        "touch_and_kinesthetics": "Warm stoneware mug cradled steady in both hands.",
                        "smell": "Fresh coarse-ground dark Sumatran roast.",
                        "taste": "Rich bitter coffee.",
                    },
                    "triggered_memories": ["Beat 56 watching Prof. Gert trade his Emeritus pension supplement cleanly for an unsealed 2019 transcript."],
                    "emotions": {"surface_emotion": "lucid quiet readiness", "hidden_underlying_emotion": "deep enduring respect for elders who pay real costs without demanding applause"},
                    "needs": ["Accompany Miriam to Sarah Alvarez's Cambridge office at 10:30 AM before afternoon DPU and Consulate hearings"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear joyful balance between personal warmth and sharp civic urgency.",
                    "whole_life_pressure": "Needs to call Sarah Alvarez immediately and bring Nora the Rule 9 news before 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Fresh snow sparkling off Cambridge slate roofs outside the parlor glass.",
                        "hearing": "Margaret Hollis detailing Halvorsen's fatal omission in his Suffolk affidavit.",
                        "touch_and_kinesthetics": "Soft knit cuff of her wool cardigan warm over her wrist.",
                        "smell": "Dark Sumatran coffee and crisp dawn air.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Beat 55 watching Margaret Hollis silence Arthur Caldwell with one calm procedural sentence."],
                    "emotions": {"surface_emotion": "bright galvanized focus", "hidden_underlying_emotion": "warm lingering glow from an unhurried night beside Konrad"},
                    "needs": ["Alert Sarah Alvarez to Halvorsen's affidavit omission", "Meet Claire, Tobias, and Kowalski at 10:30 AM"],
                    "intentions": "Dial Sarah Alvarez right now while Konrad packs his Swiss Consulate chronology folder.",
                    "internal_monologue": "Rule Nine saves Nora purely on real scholarship, and Halvorsen lied by omission to a Suffolk duty magistrate. Let us call Sarah before Claire's debit card bounces at breakfast.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Raw proud humiliation colliding with trg_winter_heat_compact after her debit card declines at a Harvard Square counter.",
                    "whole_life_pressure": "Personal checking frozen at 6:30 AM; Brookline mortgage due in 72 hours; 2:00 PM DPU showdown in four hours.",
                    "sensory_perceptions": {
                        "sight": "Red 'DECLINED - ACCOUNT RESTRICTED' receipt staring up from a counter tray.",
                        "hearing": "Espresso steam hissing while a line of commuters waits politely behind her.",
                        "touch_and_kinesthetics": "Cold debit card sliding stiffly back into her leather wallet.",
                        "smell": "Burnt coffee and wet winter boots.",
                        "taste": "Bitter pride.",
                    },
                    "triggered_memories": ["Twenty years of earning every dollar cleanly since law school without asking anyone for a cent."],
                    "emotions": {"surface_emotion": "icy bruised pride", "hidden_underlying_emotion": "white-hot fury at Grant Halvorsen trying to humiliate her at a coffee counter"},
                    "needs": ["Reach Sarah Alvarez's office at 10:30 AM without accepting a penny of personal charity", "Lock the $1.5M Dorchester surety term sheet before 2:00 PM"],
                    "intentions": "Walk straight up Massachusetts Avenue to Sarah Alvarez's office with her chin up and fight back cleanly.",
                    "internal_monologue": "Declined for a three-dollar black coffee because Grant Halvorsen hid a Swiss fraud indictment from a night magistrate. Fine. Nobody is buying my lunch, and nobody is stopping two o'clock.",
                    "offscreen_activity": "Claire Hargrove's personal debit card declines at a Harvard Square coffee counter under Halvorsen's dawn bank freeze; she walks straight to Sarah Alvarez's Cambridge office.",
                },
            ],
        },
        "screenplay_beat": {"script": s102},
        "player_handoff": {
            "active_dilemma": "Prof. Gert and Margaret Hollis handed you Nora's merit-based Rule 9 doctoral lifeline AND exposed Halvorsen's fatal omission in his dawn bank-freeze affidavit against Claire.",
            "prompt": "Arriving at Sarah Alvarez's Cambridge law office at 10:30 AM beside Miriam, Nora, Rachel, Tobias, and Daniel Kowalski right as Claire Hargrove walks in stung by her frozen checking account, how do you hold space cleanly outside the Boston charter wall while Sarah, Tobias, and Kowalski unveil their two-front counter-strike?",
        },
    }
    beats.append((p102, b102))

    # =========================================================================
    # BEAT 103: Wed Dec 2, 2026 - 10:30 AM | Sarah Alvarez's Cambridge Office | "The Frozen Account"
    # Grounded adult pride friction (Claire's declined card) + Sarah Alvarez catches Halvorsen's
    # omitted Bern fraud indictment + Tobias/Kowalski unveil $1.5M Dorchester Credit-Union Surety Pool!
    # =========================================================================
    p103 = (
        "Advancing three hours and twenty minutes to 10:30 AM Wednesday inside Sarah Alvarez's sunlit Cambridge law "
        "suite three and a half hours before Commissioner Diane Calloway convenes the two PM tariff hearing, I stay "
        "quietly near the bookshelves holding my sealed Swiss Consulate binder without uttering a word of utility "
        "advice or offering Claire Hargrove hollow sympathy as she walks in stiff-shouldered after her personal "
        "debit card declined down the block. Watching with quiet respect as Nora hands Claire Margaret Hollis's "
        "docket note first, I let Sarah Alvarez, Tobias, and Daniel Kowalski deliver both the statutory cure for "
        "Claire's bank freeze and the lawful Massachusetts surety breakthrough for Dorchester."
    )
    s103 = "\n".join([
        "INT. SARAH ALVAREZ CAMBRIDGE OFFICE - MORNING",
        "",
        "Bright snow light crosses brass desk lamps. Claire Hargrove sets her leather wallet down sharply as Rachel extends a fresh paper cup of coffee. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_alvarez_cambridge_office",
            magnitude=25,
            changes={
                "lighting": "crisp_wednesday_morning_snowlight_over_brass_lamps",
                "atmosphere": "raw_proud_friction_turning_into_lawful_two_front_breakthrough",
            },
            cause="Coalition regroups at Sarah Alvarez's Cambridge suite three hours before the 2:00 PM DPU tariff showdown",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "emotional": "sober_formidable_alarm -> stung_fierce_proud_determination",
                "knowledge_gained": "halvorsen_omitted_bern_indictment_from_attachment_affidavit_and_dorchester_credit_unions_pledged_1_5m_surety",
            },
            cause="Claire absorbs the humiliation of a frozen debit card before learning both legal and municipal surety weapons are ready",
        ),
        "",
        "CLAIRE HARGROVE",
        "Keep your coffee budget, Dr. Solis, I am not taking charity because Grant Halvorsen got a night magistrate to freeze my checking account over a three-dollar dark roast. Yes, my debit card just bounced in front of four law students on Mass Ave. No, I do not need anyone patting my shoulder. Tell me what we actually have before Raymond Donovan walks into DPU at two o'clock.",
        "",
        "Sarah Alvarez does not blink, sliding a crimson-tabbed emergency sanctions motion cleanly across her desk. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sarah_alvarez",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "emotional": "crisp_unflappable_trial_command -> razor_pleased_litigation_focus",
                "knowledge_gained": "filed_emergency_suffolk_motion_to_vacate_halvorsen_freeze_citing_material_omission_of_bern_indictment",
            },
            cause="Sarah Alvarez weaponizes Margaret Hollis and Prof. Gert's 6:30 AM catch against Halvorsen's defective affidavit",
        ),
        "",
        "SARAH ALVAREZ",
        "Nobody is offering charity, Claire; take the coffee because Rachel already paid for a pot and we have work. Prof. Gert and Margaret Hollis caught a fatal defect in Halvorsen's sworn Suffolk affidavit at six-thirty AM: his lawyers swore Meridian faces irreparable harm from your breach while omitting that Bern's federal grand jury indicted Grant Halvorsen himself for transatlantic fraud yesterday morning. I just filed an emergency motion to vacate your freeze and seek Rule Eleven fees; Suffolk Superior Court set our hearing for ten AM Friday.",
        "",
        "Daniel Kowalski lays a thick blue-ribboned term sheet beside Sarah's motion as Tobias beams quietly. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_dorchester_surety_pool",
            magnitude=100,
            changes={
                "ownership_possession": "npc_daniel_kowalski_and_dorchester_credit_union_consortium",
                "spatial_location": "alvarez_cambridge_office_conference_desk",
                "functional_or_digital_state": "signed_1_5m_massachusetts_section_14_surety_commitment_backed_by_dorchester_credit_unions_and_municipal_weatherization_reserve",
            },
            cause="Tobias and Daniel Kowalski assemble a wholly lawful $1.5M Massachusetts municipal credit-union surety pool overnight",
        ),
        "",
        "TOBIAS",
        "And here is your two o'clock hammer for Raymond Donovan, Claire. Massachusetts Municipal Finance Act Section Fourteen does not require a corporate venture balance sheet; it accepts a pooled liquid letter of credit from state-chartered Massachusetts credit unions paired with a municipal weatherization reserve. Daniel and I stayed up until two AM with two Dorchester credit-union presidents and the ward treasurer. They signed a binding one-point-five-million-dollar surety commitment at nine-fifteen this morning, conditioned strictly on passing Commissioner Calloway's live zero-friction reliability test.",
        "",
        "Nora sets her closed red ledger squarely beside the signed credit-union term sheet, eyes cool and luminous. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "emotional": "cool_unruffled_precision -> quiet_electrified_resolve",
                "knowledge_gained": "gert_and_hollis_secured_rule_9_external_doctoral_accreditation_path_upon_publishing_unredacted_audit",
            },
            cause="Nora learns her five-year doctorate can survive purely through publishing her unredacted replication audit",
        ),
        "",
        "NORA",
        "And Miriam just showed me Margaret Hollis's Rule Nine memorandum from Montpelier. If I publish my full unredacted public-interest opt-out replication audit, my five years of doctoral work stay alive without begging David Chen or New Haven for a single favor. Now let Raymond Donovan carry his precious 2023-through-2025 Dorchester ledgers into room three at two o'clock, because I want to count every household his ninety-nine-point-one percent uptime left off the page.",
    ])

    b103 = {
        "turn_metadata": {
            "beat_id": 103,
            "scene_title": "The Frozen Account",
            "location_id": "loc_alvarez_cambridge_office",
            "in_world_timestamp": "2026-12-02T10:30:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h 20m from Beat 102 (2026-12-02T07:10:00Z) to Wednesday, Dec 2, 2026 at 10:30 AM UTC.",
            "why_cut_here": "Cuts cleanly after Claire's sharp adult pride friction over her frozen debit card breaks into two concrete institutional breakthroughs — Sarah Alvarez's Friday 10:00 AM Rule 11 motion against Halvorsen and Tobias/Kowalski's binding $1.5M Dorchester credit-union surety commitment — locking the stage for Beat 104's live 2:00 PM trigger collision.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire wants real legal and financial ammunition before 2:00 PM without pity; Sarah, Tobias, and Kowalski want to clear both Halvorsen's freeze and Section 14's $1.5M surety wall.",
                    "what_if_they_fail": "Without the Dorchester credit-union surety pool, Donovan wins Section 14 automatically at 2:00 PM.",
                    "why_now": "Three and a half hours until Commissioner Diane Calloway convenes the emergency DPU tariff session.",
                },
                "value_charge_flip": "coalition_leverage: financially_cornered -> armed_with_lawful_1_5m_surety_and_friday_court_date",
                "active_opposition_and_clock": "2:00 PM DPU tariff & ledger clash (3h 30m); 5:15 PM Swiss Consulate review (6h 45m); Fri 10:00 AM Suffolk Superior Court hearing on Claire's bank freeze.",
                "someone_behaves_badly": "Stung by public coffee-counter humiliation, Claire bristles sharply at Rachel offering her a cup of coffee ('Keep your coffee budget, Dr. Solis, I am not taking charity').",
            },
            "core_problem": "Halvorsen's asset freeze inflicts real day-to-day adult humiliation on Claire, yet cannot stop Massachusetts municipal credit unions from backing honest winter heat.",
            "pressure_and_dilemma": "The $1.5M Dorchester surety commitment is real, YET strictly conditioned on passing Commissioner Calloway's live zero-friction reliability stress test — meaning Rachel and Miriam's code cannot afford a single glitch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Konrad stays strictly silent by the bookshelves with his sealed Swiss Consulate packet, honoring every Bern compliance rail.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Energized by Rule 9's pure-merit alignment, Nora sharpens her econometric sights directly onto Raymond Donovan's 99.1% NEBS denominator for 2:00 PM.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Armed with the $1.5M Dorchester credit-union surety pool, Claire enters 2:00 PM ready to collide head-on with Donovan's trg_surety_daylight_test.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan is en route to DPU carrying three bound 2023-2025 Dorchester winter ledgers straight into Nora's denominator audit.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Suffolk Superior Court set her emergency bank-freeze vacation & Rule 11 hearing for 10:00 AM Friday",
                        "Two Dorchester credit unions and the ward weatherization reserve signed a binding $1.5M Section 14 surety commitment conditioned on passing Calloway's live stress test",
                    ],
                    "falsely_believes": [
                        "Passing tomorrow's stress test will be straightforward once Rachel uploads her clean BPL code",
                    ],
                    "hides": [
                        "Deep fierce relief seeing Dorchester's own local credit unions step up where private equity ran",
                    ],
                    "must_not_know": [
                        "That legacy Boston CSV pipes will choke on Dorchester triple-decker duplicate sub-meters tonight at 11:20 PM",
                    ],
                    "nested_tom": [
                        "Claire believes Raymond Donovan has no idea two Dorchester credit-union presidents just cleared Section 14 overnight",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Margaret Hollis and Prof. Gert secured an accredited Rule 9 external doctoral path contingent strictly on publishing her full unredacted audit",
                        "Raymond Donovan is bringing NEBS's 2023-2025 Dorchester winter ledgers at 2:00 PM",
                    ],
                    "falsely_believes": [
                        "Publishing her unredacted audit will take another week after Boston settles",
                    ],
                    "hides": [
                        "Quiet steady joy realizing she will finish her doctorate without compromising a single denominator",
                    ],
                    "must_not_know": [
                        "That auditing Donovan's ledgers today will give her the exact final table completing her public replication audit by tomorrow noon",
                    ],
                    "nested_tom": [
                        "Nora believes Donovan genuinely thinks his 99.1% uptime number is unassailable",
                    ],
                },
                "npc_sarah_alvarez": {
                    "knows": [
                        "Halvorsen's lawyers omitted Bern's active fraud indictment from their sworn Suffolk attachment affidavit",
                        "Suffolk Superior Court set the vacation hearing for 10:00 AM Friday",
                    ],
                    "falsely_believes": [
                        "Halvorsen's counsel will quietly withdraw the attachment rather than face Rule 11 sanctions Friday",
                    ],
                    "hides": [
                        "Dry enjoyment watching Claire bristle at free coffee and immediately pivot back to fighting form",
                    ],
                    "must_not_know": [
                        "That Halvorsen's lawyers are preparing a retaliatory defamation counterclaim naming both Rachel Solis and Claire for Friday morning",
                    ],
                    "nested_tom": [
                        "Alvarez believes Claire respects blunt unsentimental counsel far more than gentle reassurance",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen's dawn bank freeze triggers Claire's coffee-counter humiliation -> Because of that, Sarah Alvarez leverages Margaret Hollis's affidavit catch for a Friday 10:00 AM court date while Tobias and Kowalski unveil the binding $1.5M Dorchester credit-union surety commitment ahead of 2:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Breaks down tearfully about losing her savings and hugs Rachel.",
                    "original_chosen_reaction": "Bristles tartly at taking a free cup of coffee out of fierce professional pride, refusing pity while demanding immediate tactical ammo for 2:00 PM.",
                    "new_light_reframe": "Keeps Claire sharp, unsentimental, and completely consistent with her former-AG biography.",
                    "voice_fingerprint_check": "Crisp Boston steel ('Keep your coffee budget', 'bounced in front of four law students on Mass Ave', 'patting my shoulder').",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "obvious_cliche_reaction": "Apologizes to Claire for offering coffee and speaks softly.",
                    "original_chosen_reaction": "Matches Claire's unsentimental grit beat-for-beat ('take the coffee because Rachel already paid for a pot and we have work') and lays down the Rule 11 hammer.",
                    "new_light_reframe": "Creates electric prestige-TV peer chemistry between two veteran Massachusetts litigators.",
                    "voice_fingerprint_check": "Dry trial-counsel command ('Rachel already paid for a pot', 'omitting that Bern's federal grand jury indicted Grant Halvorsen', 'Rule Eleven fees').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet genuine pride watching this coalition operate with zero orchestration from him.",
                    "whole_life_pressure": "Less than seven hours until Dr. Annika Vogel opens his Swiss Consulate review at 5:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Signed blue-ribboned Dorchester credit-union surety sheet lying beside Sarah's crimson-tabbed motion.",
                        "hearing": "Claire snapping once and Sarah answering with razor calm.",
                        "touch_and_kinesthetics": "Leather spine of his own sealed 2024 Swiss chronology firm against his palm.",
                        "smell": "Fresh pot of black coffee and old Massachusetts law reporters.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 60 in Vermont realizing belonging means standing beside equals who do not need anyone pulling their strings."],
                    "emotions": {"surface_emotion": "still appreciative respect", "hidden_underlying_emotion": "quiet awe seeing Tobias and Kowalski pull a real community surety pool out of municipal statutes overnight"},
                    "needs": ["Observe 2:00 PM DPU strictly from behind the unpaid public rail before walking to the Swiss Consulate at 5:15 PM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact surging back into full command as Section 14's surety wall cracks open.",
                    "whole_life_pressure": "Still needs Friday's 10:00 AM vacation order before her Brookline mortgage drafts on Saturday.",
                    "sensory_perceptions": {
                        "sight": "Two Dorchester credit-union presidents' ink signatures bold across page one of the surety commitment.",
                        "hearing": "Tobias walking calmly through Massachusetts Municipal Finance Act Section 14.",
                        "touch_and_kinesthetics": "Warm paper cup finally accepted in her fingers.",
                        "smell": "Fresh roast coffee.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Walking Dorchester Avenue as Assistant AG realizing local credit unions know every block better than State Street banks."],
                    "emotions": {"surface_emotion": "crisp triumphant focus", "hidden_underlying_emotion": "unexpected warm gratitude toward Sarah, Tobias, and Rachel"},
                    "needs": ["Enter the $1.5M Dorchester surety commitment on Commissioner Calloway's oak bench at 2:00 PM"],
                    "intentions": "Review every line of the credit-union commitment with Kowalski before heading downtown to DPU.",
                    "internal_monologue": "Local Dorchester credit unions backed our charter for a million-five overnight. Wait until Raymond Donovan sees those signatures at two o'clock.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact aligning her personal doctoral survival cleanly with public truth.",
                    "whole_life_pressure": "Drafting the final methodological appendix of her unredacted public replication audit tonight.",
                    "sensory_perceptions": {
                        "sight": "Margaret Hollis's crisp Rule 9 memo folded cleanly inside her jacket pocket.",
                        "hearing": "Rachel checking load scripts on her laptop in the corner.",
                        "touch_and_kinesthetics": "Cool red pen turning steadily between her fingers.",
                        "smell": "Coffee and crisp paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 72 declining the $115k Belmont Chair believing it might end her academic career."],
                    "emotions": {"surface_emotion": "cool razor readiness", "hidden_underlying_emotion": "fierce luminous vindication realizing honest craft just saved her doctorate"},
                    "needs": ["Audit NEBS's 2023-2025 Dorchester ledgers live in front of Commissioner Diane Calloway at 2:00 PM"],
                    "intentions": "Sit beside Claire at 2:00 PM and isolate NEBS's missing manual-enrollment denominator.",
                    "internal_monologue": "Five years of work saved purely on open math, zero favors asked. Now bring on Raymond Donovan's ninety-nine-point-one percent uptime binders.",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned trial-counsel calm turning Halvorsen's aggressive bank freeze into courtroom ammunition.",
                    "whole_life_pressure": "Filing an amended Chapter 149 protection notice for Rachel alongside Claire's Rule 11 motion.",
                    "sensory_perceptions": {
                        "sight": "Claire finally lifting Rachel's coffee cup without another prickly word.",
                        "hearing": "Kowalski confirming the 2:00 PM DPU hearing room roster.",
                        "touch_and_kinesthetics": "Stamped Suffolk Superior Court docket receipt smooth under her thumb.",
                        "smell": "Coffee and old leather briefs.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Winning Rule 11 fee sanctions in Suffolk Superior Court in 2022 against a reckless corporate creditor."],
                    "emotions": {"surface_emotion": "dry unshakeable poise", "hidden_underlying_emotion": "quiet protective pride in how well this unlikely team fights"},
                    "needs": ["Prepare Friday 10:00 AM oral argument to vacate Claire's bank freeze cleanly"],
                    "intentions": "Send Rachel and Claire downtown cleanly and prepare for Friday's Suffolk hearing.",
                    "internal_monologue": "Omitted a Swiss criminal fraud indictment on a sworn ex-parte affidavit. Friday morning at ten o'clock is going to be very uncomfortable for Grant Halvorsen's Boston lawyers.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned craft joy after an all-night municipal statute sprint paid off.",
                    "whole_life_pressure": "Running on three hours of sleep after signing credit-union commitments at 9:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Claire's posture straightening the instant she read the ward treasurer's signature.",
                        "hearing": "Nora's quiet fierce anticipation for 2:00 PM.",
                        "touch_and_kinesthetics": "Warm mug steadying tired hands.",
                        "smell": "Strong coffee.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Pulling his first all-nighter with Prof. Gert back in Vermont realizing clean statutes beat cynicism every time."],
                    "emotions": {"surface_emotion": "tired bright grin", "hidden_underlying_emotion": "quiet anxiety about Konrad's 5:15 PM Swiss Consulate hearing later today"},
                    "needs": ["See Dorchester through 2:00 PM DPU and then walk straight over to the Swiss Consulate with Kowalski and Konrad"],
                    "intentions": "Pack the certified surety copies for Commissioner Calloway's bench.",
                    "internal_monologue": "One storm at two o'clock, the Swiss Consulate at five-fifteen. Let us clear Dorchester first so Konrad walks across the river knowing sixty thousand homes have a fighting chance.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s103},
        "player_handoff": {
            "active_dilemma": "Armed with Sarah Alvarez's Friday 10:00 AM bank-freeze hearing and Tobias/Kowalski's binding $1.5M Dorchester credit-union surety pool, the coalition marches into Commissioner Diane Calloway's 2:00 PM emergency DPU tariff session where Raymond Donovan brings NEBS's 2023-2025 Dorchester winter ledgers.",
            "prompt": "Taking a silent seat behind the unpaid public rail at 2:30 PM inside the packed Boston DPU chamber as Raymond Donovan's trg_surety_daylight_test collides head-on with Nora's trg_open_denominator_compact and Claire's trg_winter_heat_compact before Commissioner Diane Calloway, how do you watch the three-way trigger collision unfold strictly inside your Bern compliance wall?",
        },
    }
    beats.append((p103, b103))

    # =========================================================================
    # BEAT 104: Wed Dec 2, 2026 - 2:30 PM | Boston DPU Hearing Room | "The Shutoff Ledgers"
    # LIVE TRIGGER COLLISION #1: trg_surety_daylight_test (Donovan) x trg_open_denominator_compact (Nora)
    #                            x trg_winter_heat_compact (Claire)!
    # =========================================================================
    p104 = (
        "Advancing four hours to 2:30 PM Wednesday inside the packed Massachusetts Department of Public Utilities "
        "hearing room twenty-one hours and thirty minutes before Dorchester's winter bond default, I remain seated "
        "completely silent behind the public rail beside Miriam with my hands folded neatly in plain view of every "
        "reporter and Swiss compliance listener, refusing to utter one syllable of utility commentary. Watching in "
        "still focus as Raymond Donovan honors his own South Boston audit pride by laying NEBS's three bound "
        "2023-through-2025 Dorchester winter ledgers straight onto Commissioner Diane Calloway's oak bench, I let "
        "Nora Lindholm's open-denominator rigor and Claire Hargrove's Dorchester credit-union surety commitment "
        "meet Donovan's uptime claim head-on in full daylight."
    )
    s104 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - AFTERNOON",
        "",
        "Winter sun cuts across stacked oak tables. Raymond Donovan sets three thick black 2023-2025 NEBS binders squarely before Commissioner Diane Calloway. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_surety_daylight_test",
            trigger_id="trg_surety_daylight_test",
            targets=["npc_raymond_donovan"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "head_on_collision_submitting_nebs_2023_2025_dorchester_ledgers_on_dpu_record",
            },
            cause="Donovan honors his twenty-year municipal-audit pride by placing NEBS's complete 2023-2025 Dorchester ledgers onto Calloway's bench",
        ),
        "",
        "RAYMOND DONOVAN",
        "As promised in plain daylight last night, Madam Chair: NEBS's complete 2023, 2024, and 2025 Dorchester winter billing ledgers, certified by our Quincy operations desk. Ninety-nine-point-one percent uptime on every enrolled household across three straight New England winters, zero server crashes during February freezes, backed by our active three-million-dollar surety bond. Now unless Ms. Hargrove miraculously printed a million-five in liquid surety overnight, Section Fourteen ends this debate cleanly.",
        "",
        "Nora flips straight to Appendix B of Donovan's 2025 binder, laying a highlighted yellow tab cleanly under Commissioner Calloway's reading lamp. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "live_collision_exposing_14800_manual_enrollment_dropouts_outside_nebs_99_1_uptime_denominator",
            },
            cause="Nora's open-denominator rigor audits Donovan's live ledger and exposes 14,800 dropped Dorchester applications",
        ),
        "",
        "NORA",
        "Look at line fourteen of Mr. Donovan's own 2025 Appendix B, Madam Chair. His ninety-nine-point-one percent uptime counts only households that survived NEBS's three-page paper mail-in manual opt-in screen. Right below the footnote sit fourteen thousand eight hundred eligible Dorchester rebate households dropped as 'incomplete paper verification' before January fifteenth last winter. Keeping servers running at ninety-nine percent for the twenty-one percent who clear your paper maze leaves nearly fifteen thousand families cold in plain sight.",
        "",
        "Donovan's face hardens, stung squarely by his own ink, as Claire slides the blue-ribboned Dorchester credit-union surety commitment onto oak. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_winter_heat_compact",
            trigger_id="trg_winter_heat_compact",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "live_collision_entering_1_5m_dorchester_credit_union_surety_commitment_for_open_charter",
            },
            cause="Claire enters the lawful $1.5M Dorchester credit-union surety pool alongside zero-friction charter terms",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_diane_calloway",
            magnitude=75,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "sober_fiscally_guarded_command -> decisive_demanding_impartiality",
                "knowledge_gained": "nebs_dropped_14800_manual_applicants_and_hargrove_secured_1_5m_dorchester_credit_union_surety",
            },
            cause="Calloway sees both NEBS's hidden dropout toll and Claire's lawful local surety commitment",
        ),
        "",
        "CLAIRE HARGROVE",
        "And here is our Section Fourteen liquid surety commitment, Madam Chair: one point five million dollars co-signed at nine-fifteen this morning by two state-chartered Dorchester credit unions and the municipal weatherization reserve. Zero corporate venture debt, zero hidden opt-out delay, backed directly by the neighborhoods receiving the heat.",
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "That is a real Section Fourteen instrument, Raymond, and fourteen thousand eight hundred dropped Dorchester applications is an ugly footnote to hide behind ninety-nine percent uptime. Still, Ms. Hargrove, I am not gambling sixty thousand winter homes on a library demo. Your coalition gets an eighteen-hour conditional green light: at nine AM sharp tomorrow morning, three hours before default, Dr. Solis's code runs live on Boston's real sixty-thousand-household municipal billing pipe under cold-snap stress. Clear seventy-four percent honest retention with zero friction and zero drops, and Dorchester is yours. Fail one meter batch, and NEBS takes noon automatically.",
    ])

    b104 = {
        "turn_metadata": {
            "beat_id": 104,
            "scene_title": "The Shutoff Ledgers",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-12-02T14:30:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours",
            "calendar_check": "Advances monotonically +4h from Beat 103 (2026-12-02T10:30:00Z) to Wednesday, Dec 2, 2026 at 2:30 PM UTC.",
            "why_cut_here": "Cuts at the exact climax of Live Trigger Collision #1 (trg_surety_daylight_test x trg_open_denominator_compact x trg_winter_heat_compact) as Commissioner Diane Calloway strips away NEBS's uptime illusion yet locks an unforgiving 9:00 AM Thursday live 60,000-household municipal pipe stress test right before Konrad must cross the river for Dr. Annika Vogel's 5:15 PM Swiss Consulate hearing.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Donovan wants Section 14 to award NEBS automatic fallback; Nora and Claire want Commissioner Calloway to expose NEBS's missing denominator and certify the Dorchester credit-union surety commitment.",
                    "what_if_they_fail": "NEBS wins automatic fallback today, or tomorrow's 9:00 AM live municipal pipe stress test fails and hands NEBS noon anyway.",
                    "why_now": "21 hours 30 minutes until Dorchester's Thursday noon bond default.",
                },
                "value_charge_flip": "tariff_control: nebs_statutory_lock -> 18_hour_live_production_stress_test_gauntlet",
                "active_opposition_and_clock": "5:15 PM TODAY (2h 45m) Swiss Consulate hearing before Dr. Annika Vogel; 9:00 AM TOMORROW (18h 30m) live 60,000-household Boston billing pipe stress test.",
                "someone_behaves_badly": "Donovan dismissively challenges Claire's solvency ('unless Ms. Hargrove miraculously printed a million-five overnight') while framing 14,800 excluded families as 'incomplete paper verification'.",
            },
            "core_problem": "Exposing NEBS's 14,800 manual-enrollment dropouts and clearing Section 14 surety wins only an unforgiving 18-hour live technical trial on Boston's real legacy municipal billing pipe.",
            "pressure_and_dilemma": "Rachel, Miriam, and Nora have 18 hours to pass Boston's live 60,000-account billing pipe without a single drop — while Konrad and Kowalski must walk out the door right now to face Dr. Annika Vogel at 5:15 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "firing",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "LIVE COLLISION #1: Fires as Donovan proudly lays NEBS's bound 2023-2025 Dorchester ledgers onto oak, directly exposing Appendix B's 14,800 excluded households to Nora's audit.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "LIVE COLLISION #1: Fires cleanly as Nora isolates NEBS's missing manual-enrollment denominator (14,800 dropped Dorchester households) right on Commissioner Calloway's public record.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "LIVE COLLISION #1: Fires cleanly as Claire submits the $1.5M Dorchester credit-union surety commitment, winning Calloway's conditional 18-hour live production test.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Konrad stays 100% silent behind the public rail honoring every Bern compliance rail ahead of his 5:15 PM Consulate session.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_donovan": {
                    "knows": [
                        "Nora just exposed NEBS's 14,800 dropped manual-enrollment applications right off his own Appendix B",
                        "Claire secured a binding $1.5M Dorchester credit-union surety commitment",
                        "Commissioner Calloway ordered a live 9:00 AM Thursday 60,000-household production stress test",
                    ],
                    "falsely_believes": [
                        "Boston's notorious legacy triple-decker CSV billing pipe will break Rachel Solis's volunteer code before 9:00 AM anyway",
                    ],
                    "hides": [
                        "Stung professional mortification seeing a 24-year-old economist dissect his own Appendix B in sixty seconds — plus quiet resolve to lobby State Treasury overnight just in case",
                    ],
                    "must_not_know": [
                        "Whether Rachel Solis can actually solve Dorchester's duplicate sub-meter CSV collision overnight",
                    ],
                    "nested_tom": [
                        "Donovan believes Diane Calloway gave Claire enough rope to hang herself on Boston's real legacy utility pipe tomorrow morning",
                    ],
                },
                "npc_diane_calloway": {
                    "knows": [
                        "NEBS left 14,800 eligible Dorchester households outside its 99.1% uptime denominator",
                        "Claire's $1.5M Dorchester credit-union surety instrument satisfies Section 14 lawfully",
                    ],
                    "falsely_believes": [
                        "The 9:00 AM live stress test will settle Dorchester's vendor cleanly without outside legislative interference tonight",
                    ],
                    "hides": [
                        "Genuine admiration for Dorchester credit unions stepping up alongside sharp determination not to risk one frozen pipe",
                    ],
                    "must_not_know": [
                        "That Donovan's legislative allies will attempt an emergency State Treasurer bond-moratorium call at midnight",
                    ],
                    "nested_tom": [
                        "Calloway believes Claire and Dr. Solis understand she will fail them without hesitation if a single meter batch drops at 9:00 AM",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Her Appendix B denominator catch just broke NEBS's automatic fallback momentum",
                        "She now has the final comparative table needed to publish her unredacted public-interest replication audit",
                    ],
                    "falsely_believes": [
                        "Tonight's BPL live pipe run with Rachel will be a clean final check before morning",
                    ],
                    "hides": [
                        "Thrilled pure scholarly flow watching honest denominator math protect fifteen thousand real winter kitchens",
                    ],
                    "must_not_know": [
                        "That Boston's legacy multi-family CSV pipe will drop opt-out receipts to 61% at 11:20 PM tonight",
                    ],
                    "nested_tom": [
                        "Nora believes Raymond Donovan underestimated her purely because she did not hold a Boston corporate badge",
                    ],
                },
            },
            "cause_and_effect": "trg_surety_daylight_test brings NEBS's 2023-2025 Dorchester ledgers onto oak -> Because of that, Nora's trg_open_denominator_compact exposes 14,800 dropped manual applicants while Claire's trg_winter_heat_compact enters the $1.5M Dorchester surety pool, winning Calloway's unforgiving 9:00 AM Thursday live 60,000-household production gauntlet.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_calloway",
                    "obvious_cliche_reaction": "Applauds Nora and immediately awards the contract to the heroes on the spot.",
                    "original_chosen_reaction": "Rebukes Donovan's ugly 14,800-household footnote sharply AND refuses to hand 60,000 winter homes to a library demo without passing Boston's live 60,000-account municipal billing pipe at 9:00 AM tomorrow.",
                    "new_light_reframe": "Turns an Act III win into a razor-edged engineering & political cliffhanger.",
                    "voice_fingerprint_check": "Unflinching regulator realism ('ugly footnote to hide behind ninety-nine percent uptime', 'not gambling sixty thousand winter homes on a library demo', 'Fail one meter batch').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Delivers a moralizing lecture calling Donovan evil.",
                    "original_chosen_reaction": "Points calmly to line fourteen of Donovan's own 2025 Appendix B and lets raw arithmetic ('fourteen thousand eight hundred dropped as incomplete paper verification') speak with lethal elegance.",
                    "new_light_reframe": "Cements Nora's transformation into an unshakeable public-interest econometrician.",
                    "voice_fingerprint_check": "Surgical quantitative poise ('three-page paper mail-in manual opt-in screen', 'leaves nearly fifteen thousand families cold in plain sight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unguarded pride watching Nora, Claire, and Miriam beat a 20-year municipal veteran on honest daylight arithmetic while he stayed wholly silent.",
                    "whole_life_pressure": "Two hours and forty-five minutes until Dr. Annika Vogel chairs his Swiss Consulate review across the Charles River.",
                    "sensory_perceptions": {
                        "sight": "Three thick black NEBS binders lying open beside Claire's blue-ribboned credit-union term sheet.",
                        "hearing": "Commissioner Calloway's gavel closing the emergency tariff session at 2:35 PM.",
                        "touch_and_kinesthetics": "Cold rail wood under his folded hands; Swiss Consulate binder resting heavy beside his knee.",
                        "smell": "Hearing room oak and crisp wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 1's ninety-percent social-gravity lecture, seeing how differently honest choice works when nobody hides the denominator."],
                    "emotions": {"surface_emotion": "still quiet satisfaction", "hidden_underlying_emotion": "razor calm steel turning now toward Dr. Annika Vogel at the Swiss Consulate"},
                    "needs": ["Cross the Charles River to Cambridge with Daniel Kowalski for Dr. Annika Vogel's 5:15 PM Consulate Censure-Review session"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_donovan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_surety_daylight_test stung sharply by his own Appendix B, yet veteran pragmatism immediately spots Boston's legacy billing pipe weakness.",
                    "whole_life_pressure": "Needs to call his Beacon Hill bond-committee friend tonight while his Quincy engineers monitor tomorrow's 9:00 AM test.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter tab sticking cleanly out of his own 2025 Appendix B.",
                        "hearing": "Calloway saying 'Fail one meter batch, and NEBS takes noon automatically.'",
                        "touch_and_kinesthetics": "Heavy binder clasps snapping shut cleanly in his hands.",
                        "smell": "Old oak and sharp December air.",
                        "taste": "Dry bitterness.",
                    },
                    "triggered_memories": ["Watching a municipal IT vendor choke on Boston's multi-family CSV sub-meter pipe back in 2019."],
                    "emotions": {"surface_emotion": "gruff stony composure", "hidden_underlying_emotion": "grim grudging respect for Nora's math mixed with hardened confidence that Boston's legacy CSV pipe will break them overnight"},
                    "needs": ["Watch Rachel Solis hit Boston's real triple-decker billing pipe tomorrow at 9:00 AM", "Keep State Treasury alert to any municipal credit wobble"],
                    "intentions": "Pack his binders cleanly without complaining and wait for Boston's real CSV pipe to test Cambridge's code tonight.",
                    "internal_monologue": "Fourteen thousand eight hundred on my own page. That girl is sharp. Fine, Diane. Let them run sixty thousand Dorchester triple-decker meters through Boston's 2009 CSV pipe at nine AM and see who is still standing.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact locking onto the 18-hour countdown to 9:00 AM tomorrow.",
                    "whole_life_pressure": "Eighteen hours to pass live production load testing while her personal bank account stays frozen until Friday.",
                    "sensory_perceptions": {
                        "sight": "Commissioner Calloway stamping the conditional 9:00 AM stress-test order.",
                        "hearing": "Rachel already whispering live CSV pipe schemas to Nora at counsel's table.",
                        "touch_and_kinesthetics": "Cold leather satchel gripped firmly.",
                        "smell": "Paper and wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Running live emergency grid drills as Assistant AG knowing eighteen hours flies past like twenty minutes."],
                    "emotions": {"surface_emotion": "razor energized urgency", "hidden_underlying_emotion": "fierce protective hope for Konrad as he heads over to the Swiss Consulate now"},
                    "needs": ["Get Rachel, Miriam, and Nora straight back to BPL with Boston's official 60,000-account municipal CSV feed"],
                    "intentions": "Escort the municipal data feed back to BPL immediately while wishing Konrad steady ground at 5:15 PM.",
                    "internal_monologue": "Eighteen hours to pass live production on Boston's ugly municipal pipe. Go beat Bern, Konrad; we will keep Dorchester standing until nine AM.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact firing at pure peak clarity.",
                    "whole_life_pressure": "Must pull Boston's municipal test feed with Rachel AND polish her unredacted replication audit for Rule 9.",
                    "sensory_perceptions": {
                        "sight": "Donovan's face tightening by one millimeter as she read line fourteen.",
                        "hearing": "Reporters scribbling '14,800 dropped Dorchester households' behind the rail.",
                        "touch_and_kinesthetics": "Warm pen steady in her fingers.",
                        "smell": "Hearing room oak.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Beat 95 reading Elm City Cohort A aloud knowing numbers in daylight never apologize."],
                    "emotions": {"surface_emotion": "cool quiet triumph", "hidden_underlying_emotion": "deep joyful steadiness knowing her work actually protects people now"},
                    "needs": ["Run full 60,000-household Boston CSV load validation with Rachel at BPL tonight"],
                    "intentions": "Head straight back to BPL with Rachel, Miriam, and Claire.",
                    "internal_monologue": "Fourteen thousand eight hundred missing households right off his own Appendix B. Now let us make sure tomorrow's nine AM pipe test is just as airtight.",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Iron public accountability refusing both bad uptime myths and untested civic optimism.",
                    "whole_life_pressure": "Needs to sign a bulletproof tariff order before 12:00 PM noon Thursday so zero winter bond lines default.",
                    "sensory_perceptions": {
                        "sight": "Both sides packing swiftly without melodrama.",
                        "hearing": "Clerk stamping the 9:00 AM Thursday live telemetry order.",
                        "touch_and_kinesthetics": "Heavy wooden gavel resting cleanly on her blotter.",
                        "smell": "Oak polish and winter rain-melt.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Every February morning she walked into a hearing room accountable to real working families."],
                    "emotions": {"surface_emotion": "sober exacting fairness", "hidden_underlying_emotion": "quiet hope that Dr. Solis's code actually clears Boston's ugly CSV pipe at nine AM"},
                    "needs": ["Monitor tomorrow morning's 9:00 AM live telemetry test personally"],
                    "intentions": "Order DPU IT staff to release Boston's anonymized 60,000-meter stress sandbox feed to Rachel Solis at 3:30 PM sharp.",
                    "internal_monologue": "Donovan's footnote was indefensible, and Dorchester's credit unions stepped up cleanly. Now let us see if their software survives real Boston winter infrastructure at nine AM.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s104},
        "player_handoff": {
            "active_dilemma": "Live Trigger Collision #1 shattered NEBS's uptime shield and won an 18-hour live stress test on Boston's real 60,000-household pipe for 9:00 AM tomorrow; now your own 72-hour Swiss clock strikes first at 5:15 PM inside the Swiss Consulate General in Cambridge.",
            "prompt": "Entering the frost-lit Swiss Consulate conference room in Cambridge at 5:15 PM beside observer counsel Daniel Kowalski as Bern Senior Deputy Prosecutor Dr. Annika Vogel lays David Chen's sworn federal proffer beside Martin Lindqvist's cropped Exhibit Zurich-9, how do you meet her unsparing Swiss interrogation without blinking?",
        },
    }
    beats.append((p104, b104))

    return beats


def build_beats_105_to_108() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 105-108 (Episode 3: The Consulate & The Midnight Pipe)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 105: Wed Dec 2, 2026 - 5:15 PM | Swiss Consulate General, Cambridge | "Exhibit Zurich-Nine"
    # Bern Senior Deputy Prosecutor Dr. Annika Vogel opens Konrad's Censure-Review Inquiry with
    # Chen's federal proffer + Lindqvist's cropped Sep 18, 2024 Exhibit Zurich-9 (Beat 35 11-min callback!).
    # =========================================================================
    p105 = (
        "Advancing two hours and forty-five minutes to 5:15 PM Wednesday inside the stark frost-lit conference room "
        "of the Swiss Consulate General in Cambridge beside observer counsel Daniel Kowalski, I place my October "
        "twenty-first Bern censure order neatly beside my passport and keep my tone completely calm and unadorned "
        "as Bern Senior Deputy Prosecutor Dr. Annika Vogel opens my compulsory Material Witness and Censure-Review "
        "session. Listening without interruption as she lays David Chen's sworn American federal proffer beside "
        "Martin Lindqvist's cropped September eighteenth, 2024 Exhibit Zurich-Nine, I note the exact fourteen-eleven "
        "Central European Time stamp on the header and calmly confirm that while I co-authored Pages One through Six "
        "in autumn 2024, that isolated September eighteenth paragraph is missing both its opening quotation marks "
        "and its third paragraph."
    )
    s105 = "\n".join([
        "INT. SWISS CONSULATE GENERAL CONFERENCE ROOM, CAMBRIDGE - EVENING",
        "",
        "Frost rims tall glass overlooking Kendall Square. Dr. Annika Vogel sets two crisp federal dossiers square across pale birch wood before Konrad and Daniel Kowalski. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_cambridge",
            magnitude=50,
            changes={
                "lighting": "stark_cold_fluorescent_and_blue_december_dusk_over_birch_table",
                "atmosphere": "austere_swiss_federal_censure_review_under_lifetime_bar_threat",
                "access_security": "accredited_swiss_consular_inquiry_room_cambridge",
            },
            cause="Bern Deputy Prosecutor Dr. Annika Vogel convenes Konrad's compulsory Material Witness & Censure-Review Inquiry",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=75,
            changes={
                "location": "swiss_consulate_cambridge",
                "age": 46,
                "role": "bern_senior_deputy_federal_prosecutor",
                "emotional": "austere_unsparing_prosecutorial_stillness",
                "knowledge_gained": "konrad_identified_exhibit_zurich_nine_as_missing_opening_quotes_and_paragraph_three",
            },
            cause="Dr. Annika Vogel confronts Konrad directly with Chen's proffer and Lindqvist's cropped September 18 email",
        ),
        "",
        "DR. ANNIKA VOGEL",
        "Let us dispense with American courtroom theater, Mr. Lindner, and keep the Swiss record exact. Your October twenty-first two-year administrative censure assumed two mitigating facts: that you authored only baseline Pages One through Six in autumn 2024, and that you never designed or endorsed opt-out friction mechanics. Yesterday, two sworn submissions reached Bern's Boston desk.",
        "Submission one: Dr. David Chen's federal criminal proffer under Boston defense counsel Elliot Marcus, swearing your 2024 Pages One through Six operated as an unlicensed foundational retention kernel exported to Massachusetts. Submission two: Exhibit Zurich-Nine, produced by Dr. Martin Lindqvist's Zurich defense team, dated September eighteenth, 2024 at fourteen-eleven Central European Time under your institutional header. Read the printed sentence aloud if you prefer: 'A two-step confirmation pause holds eighty-eight percent retention cleanly without raising visible complaint logs.' Under Swiss Federal Research Integrity Article Twelve, concealed prior authorship converts a two-year censure into a permanent lifetime European research bar.",
        "",
        "Daniel Kowalski taps the fourteen-eleven timestamp lightly with one steady knuckle, speaking strictly as observer counsel. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "swiss_consulate_cambridge",
                "emotional": "still_quiet_satisfaction -> austere_razor_precision",
                "knowledge_gained": "vogel_invoked_swiss_article_12_lifetime_european_bar_threat_citing_chen_proffer_and_exhibit_zurich_nine",
            },
            cause="Konrad faces an explicit Swiss Article 12 lifetime European research bar based on Chen's proffer and Lindqvist's cropped email",
        ),
        "",
        "DANIEL KOWALSKI",
        "For the consular transcript, Dr. Vogel, Mr. Lindner waives zero factual candor today and asks zero reduction of his October 2028 censure. Look solely at the metadata footer on Exhibit Zurich-Nine: fourteen-eleven Central European Time on Zurich's outgoing mail relay, printed as a four-line plain-text extract with zero cryptographic DKIM signature and zero preceding or trailing paragraphs.",
        "",
        "DR. ANNIKA VOGEL",
        "Plain-text printouts from an active criminal defendant's counsel do not automatically earn my blessing, Mr. Kowalski, nor do they vanish merely because your client insists a missing third paragraph exonerates him. I have heard forty accused European academics claim their damaging email was quoted out of context. Your client admitted signing Pages One through Six; he spent six weeks in Vermont running behavioral parlor tests before surrendering his badge; and now a plea-bargained American professor and a Zurich timestamp both point straight at his desk. Give me one concrete Swiss prosecutorial reason not to draft an Article Twelve permanent-bar recommendation tonight.",
    ])

    b105 = {
        "turn_metadata": {
            "beat_id": 105,
            "scene_title": "Exhibit Zurich-Nine",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-02T17:15:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 104 (2026-12-02T14:30:00Z) to Wednesday, Dec 2, 2026 at 5:15 PM UTC.",
            "why_cut_here": "Cuts right on Dr. Annika Vogel's chilling, wholly grounded prosecutorial challenge: citing Konrad's real Season 1 sins (Pages 1-6 + his Vermont parlor tests!), Chen's federal proffer, and Exhibit Zurich-9, she demands one concrete Swiss prosecutorial reason not to draft a lifetime European research bar under Article 12 tonight.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Annika Vogel wants unvarnished European provenance proving Konrad did not conceal prior opt-out friction authorship; Konrad wants to stop a permanent Article 12 lifetime European bar without asking for a day off his honest October 2028 censure.",
                    "what_if_they_fail": "Vogel drafts an Article 12 permanent European research bar tonight, destroying Konrad's scholarly life across Europe permanently.",
                    "why_now": "Konrad's compulsory 5:15 PM Swiss Consulate Censure-Review session is live right now.",
                },
                "value_charge_flip": "konrad_european_future: two_year_censure_ending_2028 -> staring_at_permanent_article_12_lifetime_bar",
                "active_opposition_and_clock": "Live interrogation before Dr. Annika Vogel; 42 hours to Fri Dec 4 noon ruling; 15h 45m to Thu 9:00 AM Dorchester live stress test.",
                "someone_behaves_badly": "null (Dr. Annika Vogel is rigorously fair and mercilessly skeptical — an incorruptible institutional prosecutor testing real past mistakes).",
            },
            "core_problem": "Konrad's genuine past compromises (Pages 1-6 and early Season 1 parlor experiments) make Lindqvist's cropped September 18 email look devastatingly plausible to an impartial Swiss federal prosecutor.",
            "pressure_and_dilemma": "Konrad cannot produce the uncropped Basel mirror tonight because it stays under Bern's own 90-day audit indexing until Thursday afternoon — so his only chance is to bind Vogel's own Swiss prosecutorial rigor to primary-archive authentication.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's incoming 2024 mirror sits under Bern's 90-day audit lock until Thursday afternoon; Keller honors non-affiliation strictly.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora and Rachel are back at BPL preparing Boston's live 60,000-household municipal CSV stress harness.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire coordinates Dorchester credit-union compliance ahead of 9:00 AM tomorrow.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan monitors Boston's legacy CSV test window waiting for tomorrow's 9:00 AM stress run.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1 while Chen's federal proffer actively fuels Dr. Vogel's Article 12 inquiry against Konrad.",
                },
            ],
            "who_knows_what": {
                "npc_annika_vogel": {
                    "knows": [
                        "Konrad co-authored 2024 Pages 1-6, received a two-year Bern censure, and conducted early behavioral parlor tests in Vermont",
                        "David Chen's federal proffer blames Pages 1-6 as an unlicensed kernel and Lindqvist's counsel submitted cropped Exhibit Zurich-9 dated Sep 18, 2024 at 14:11 CET",
                    ],
                    "falsely_believes": [
                        "Exhibit Zurich-9's 14:11 CET stamp is probably an ordinary Zurich institutional mail header rather than a repeat of an altered relay clock",
                    ],
                    "hides": [
                        "Quiet skepticism toward both Elliot Marcus's plea-bargained proffer AND Lindqvist's unverified plain-text printout — waiting to see if Konrad panics or gives her real forensic steel",
                    ],
                    "must_not_know": [
                        "That Beat 35's 11-minute Zurich vault manifest discrepancy sits directly inside Dr. Lukas Meier's own October 21 docket until Konrad cites the exact Bern case number",
                    ],
                    "nested_tom": [
                        "Vogel believes Konrad is about to either plead for mercy or try to lecture her on American free-will philosophy",
                    ],
                },
                "npc_daniel_kowalski": {
                    "knows": [
                        "Exhibit Zurich-9 lacks DKIM cryptographic headers and trailing paragraphs",
                        "Vogel just threw the floor straight onto Konrad to name one Swiss prosecutorial standard halting an Article 12 permanent bar",
                    ],
                    "falsely_believes": [
                        "Vogel has already practically made up her mind to recommend a lifetime bar tonight",
                    ],
                    "hides": [
                        "Cold tense admiration watching Konrad keep his breathing completely even under an Article 12 threat",
                    ],
                    "must_not_know": [
                        "That Bern federal agents will arrest Lindqvist's Zurich deputy tomorrow morning, temporarily sealing Zurich's outgoing server",
                    ],
                    "nested_tom": [
                        "Kowalski believes Konrad is holding one sharp Swiss procedural counter-question from October's Bern filing",
                    ],
                },
            },
            "cause_and_effect": "Chen's federal proffer and Lindqvist's cropped Exhibit Zurich-9 reach Bern's Boston desk -> Because of that, Dr. Annika Vogel invokes Swiss Article 12 citing Konrad's genuine Season 1 mistakes and demands one concrete prosecutorial reason not to recommend a lifetime European research bar tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annika_vogel",
                    "obvious_cliche_reaction": "Acts like a hostile bureaucratic villain blindly believing Lindqvist's forgery.",
                    "original_chosen_reaction": "Admits openly that defense printouts do not automatically earn her blessing YET mercilessly weighs Konrad's real documented Season 1 flaws alongside the new exhibits, demanding real Swiss prosecutorial proof.",
                    "new_light_reframe": "Establishes Vogel as an extraordinary prestige-TV institutional counterweight whose standards cannot be charmed — only met.",
                    "voice_fingerprint_check": "Austere Swiss prosecutorial steel ('dispense with American courtroom theater', 'heard forty accused European academics', 'Swiss Federal Research Integrity Article Twelve').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total absence of panic; recognizing instantly that Vogel's incorruptible rigor is not his enemy — it is the exact fulcrum for a clean provenance standard.",
                    "whole_life_pressure": "Miriam, Rachel, and Nora are racing the 9:00 AM Dorchester pipe test across town while his European career hangs on the next ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Four-line plain-text printout of Exhibit Zurich-9 stamped 14:11 CET resting under Vogel's cold palm.",
                        "hearing": "Faint hum of Kendall Square traffic beneath frosted consular glass.",
                        "touch_and_kinesthetics": "Cool smooth birch tabletop beneath his fingers.",
                        "smell": "Clean alpine disinfectant and crisp bond paper.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 35 watching Nora lay Zurich's 11-minute vault deletion discrepancy onto oak in Vermont."],
                    "emotions": {"surface_emotion": "austere unblinking calm", "hidden_underlying_emotion": "sharp clear respect realizing Dr. Annika Vogel is the exact kind of judge honest math can survive"},
                    "needs": ["Cite Dr. Lukas Meier's October 21 Beat 35 11-minute Zurich tampering docket cleanly and bind Vogel to primary Zurich-Basel provenance authentication"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong Swiss federal prosecutorial pride that despises both sloppy plea-bargained shortcuts and slick academic self-pity.",
                    "whole_life_pressure": "Jet-lagged off a morning Zurich flight; Dr. Lukas Meier expects her interim Boston report by 8:00 PM EST.",
                    "sensory_perceptions": {
                        "sight": "Konrad's utterly composed posture — neither slumping nor posturing.",
                        "hearing": "Kowalski keeping his commentary crisp and strictly non-theatrical.",
                        "touch_and_kinesthetics": "Heavy steel fountain pen poised above her yellow Swiss docket sheet.",
                        "smell": "Cold winter air and paper.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Prosecuting a Geneva pharmaceutical falsification case in 2022 where a cropped lab email nearly framed a junior chemist."],
                    "emotions": {"surface_emotion": "icy judicial detachment", "hidden_underlying_emotion": "focused keen curiosity testing whether Konrad will defend himself with rhetoric or verifiable Swiss chain-of-custody"},
                    "needs": ["Determine cleanly tonight whether to recommend an Article 12 lifetime bar or grant a strict primary-provenance authentication window"],
                    "intentions": "Listen to Konrad's exact answer with zero interruption.",
                    "internal_monologue": "He did not whine about his October censure and he did not insult David Chen. Let us hear whether he actually has a Swiss forensic argument or just charm.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Protective courtroom restraint letting his client meet an austere European prosecutor directly.",
                    "whole_life_pressure": "Phone buzzing silently in his breast pocket with BPL stress-test updates he cannot check during a consular hearing.",
                    "sensory_perceptions": {
                        "sight": "Dr. Vogel's steel pen hovering one inch over an Article 12 recommendation form.",
                        "hearing": "Stark silence across the birch table.",
                        "touch_and_kinesthetics": "Cool wool sleeve pressed against his notepad.",
                        "smell": "Crisp paper and floor polish.",
                        "taste": "Dry tongue.",
                    },
                    "triggered_memories": ["Watching a brilliant witness turn an unforgiving federal examiner in one calm factual sentence."],
                    "emotions": {"surface_emotion": "steady guarded silence", "hidden_underlying_emotion": "taut anxiety knowing Vogel really will sign an Article 12 bar tonight if Konrad misses"},
                    "needs": ["Record every word of Vogel's procedural commitment cleanly on his notepad"],
                    "intentions": "Stay silent while Konrad delivers his Swiss provenance challenge.",
                    "internal_monologue": "Come on, Konrad. Give her Beat Thirty-Five's exact Bern docket stamp.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s105},
        "player_handoff": {
            "active_dilemma": "Dr. Annika Vogel has her steel pen poised over a Swiss Article 12 permanent lifetime research bar citing David Chen's federal proffer and Lindqvist's cropped Exhibit Zurich-9, demanding one concrete Swiss prosecutorial reason to halt her recommendation tonight.",
            "prompt": "Meeting Dr. Annika Vogel's unsparing gaze across the consular birch table at 6:05 PM, how do you own your 2024 Pages 1-6 without excuse, invoke Beat 35's 11-minute Zurich tampering docket, and plant trg_bern_primary_ledger_oath squarely into her Swiss prosecutorial rigor?",
        },
    }
    beats.append((p105, b105))

    # =========================================================================
    # BEAT 106: Wed Dec 2, 2026 - 6:05 PM | Swiss Consulate General, Cambridge | "The Primary Provenance Test"
    # PLANT NEW TRIGGER #2: trg_bern_primary_ledger_oath on npc_annika_vogel!
    # Distant Callback to Season 1 Beat 35 (11-minute Zurich vault shift) & Beat 18/58 (Brunner archive).
    # =========================================================================
    p106 = (
        "Advancing fifty minutes to 6:05 PM inside the Swiss Consulate General conference room as snow thickens "
        "against the Kendall Square windows, I do not ask Dr. Annika Vogel for sympathy or a single day off my "
        "October 2028 censure, nor do I deny one flaw in my 2024 Pages One through Six or my early Vermont hubris. "
        "Instead, I lay open the exact October twenty-first Bern docket number from Beat Thirty-Five proving Martin "
        "Lindqvist's Zurich office previously altered a mail-manifest timestamp by eleven minutes to delete Page "
        "Seventeen, and put one unvarnished Swiss prosecutorial question straight across the birch table: will Bern "
        "write a permanent Article Twelve lifetime bar off a plea-bargained American proffer and a four-line "
        "unsigned defense printout stamped fourteen-eleven, or will Dr. Annika Vogel uphold Swiss federal provenance "
        "by authenticating Exhibit Zurich-Nine against Dr. Heinrich Brunner's complete, chronologically hashed "
        "Zurich-Basel primary server archive before Friday noon?"
    )
    s106 = "\n".join([
        "INT. SWISS CONSULATE GENERAL CONFERENCE ROOM, CAMBRIDGE - EVENING",
        "",
        "Snow streaks frosted Kendall Square panes. Dr. Annika Vogel sets her steel pen cleanly onto her blotter, studying the October twenty-first Bern docket citation Konrad just laid beside Exhibit Zurich-Nine. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_primary_ledger_oath",
            trigger_id="trg_bern_primary_ledger_oath",
            targets=["npc_annika_vogel"],
            magnitude=100,
            changes={
                "name": "The Zurich-Basel Primary Provenance Standard",
                "activation_status": "active",
                "targets": ["npc_annika_vogel"],
                "condition": "Whenever Swiss Deputy Prosecutor Dr. Annika Vogel relies on a derivative American criminal proffer (such as David Chen's testimony) or a selective Zurich defense exhibit to expand Konrad Lindner's two-year Bern censure into a permanent European research bar, her austere Swiss federal prosecutorial rigor compels her to authenticate the contested 2024 passage against the complete, chronologically hashed Zurich-Basel primary server archive rather than accepting cropped defense excerpts or plea-bargained American paraphrases.",
                "exceptions": [
                    "Suspended if an active Swiss federal court seals a specific diplomatic annex under Article 80 international mutual-legal-assistance confidentiality pending arrest warrants",
                    "Does not reduce, waive, or shorten Konrad Lindner's already final October 2028 two-year Swiss censure or allow Basel to employ or fund him prior to expiration",
                ],
                "hard_invariants": [
                    "Dr. Annika Vogel retains full unsparing Swiss prosecutorial autonomy to interrogate Konrad relentlessly on his 2024 Pages 1-6 and enforce every censure rail with zero sentimentality",
                    "Cannot be dissolved until Bern's Consulate Censure-Review Panel enters a formal written provenance ruling on Konrad's 2024 Pages 1-6 and the September 2024 Zurich archive mail log",
                ],
                "intensity_driver": "austere_swiss_prosecutorial_pride_confronted_with_beat_35_eleven_minute_zurich_manifest_tampering",
            },
            cause="Konrad invokes Beat 35's Bern docket on Zurich's 11-minute tampering, locking Dr. Annika Vogel's Swiss rigor onto primary archive provenance",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=75,
            changes={
                "emotional": "austere_unsparing_prosecutorial_stillness -> cold_impressed_prosecutorial_rigor",
                "knowledge_gained": "exhibit_zurich_nine_originates_from_same_zurich_relay_caught_in_october_eleven_minute_tampering",
            },
            cause="Dr. Vogel verifies Konrad's October 21 Bern docket reference and refuses to sign a lifetime bar on an unverified cropped printout",
        ),
        "",
        "DR. ANNIKA VOGEL",
        "Docket Bern-2026-4418, verified on my own clerk's tablet just now: Zurich Behavioral Advisory's outgoing mail manifest showed an eleven-minute clock offset on October twentieth when Page Seventeen vanished from their submission. And here sits Exhibit Zurich-Nine from that very same office stamped fourteen-eleven with zero DKIM hash and zero paragraph three. No, Mr. Lindner, I do not sign a Swiss federal lifetime bar on a cropped defense printout or an indicted American professor's plea bargain.",
        "Do not mistake prosecutorial standards for leniency. Your October 2028 two-year censure stands untouched, Basel remains barred from funding or sponsoring you by one cent, and I am not closing this inquiry today. You and your counsel have exactly forty-two hours, until twelve noon Friday, December fourth, to place a cryptographically authenticated, uncropped copy of that September eighteenth, 2024 message from Dr. Heinrich Brunner's primary Zurich-Basel archive onto my consular table. If paragraph three confirms you rejected opt-out friction, Article Twelve closes. If it does not arrive authenticated by Friday noon, my permanent-bar recommendation transmits to Bern at twelve-zero-one.",
        "",
        "Daniel Kowalski exhales once quietly, signing the consular scheduling order as Vogel stamps it cleanly. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_vogel_provenance_order",
            magnitude=75,
            changes={
                "ownership_possession": "npc_annika_vogel_stamped_42_hour_consular_provenance_order",
                "spatial_location": "swiss_consulate_cambridge_birch_table",
                "functional_or_digital_state": "grants_42_hours_until_friday_dec_4_noon_for_cryptographically_authenticated_brunner_primary_september_18_archive",
            },
            cause="Dr. Annika Vogel halts an immediate Article 12 lifetime bar and sets a strict 42-hour primary-provenance deadline",
        ),
        "",
        "DANIEL KOWALSKI",
        "Twelve noon Friday, December fourth, cryptographically authenticated from Dr. Heinrich Brunner's primary Zurich-Basel archive, strictly adhering to every October 2028 censure rule with zero Swiss funding or sponsorship for Mr. Lindner. We accept those exact terms completely, Dr. Vogel, and we will transmit your stamped consular order straight to Basel's public audit docket within the hour.",
        "",
        "DR. ANNIKA VOGEL",
        "Good. See that Basel respects every millimeter of Swiss chain-of-custody law, because I will inspect the raw DKIM signatures and archival timestamps personally before signing a single line. One final warning before you step back into Boston snow, Mr. Lindner: Elliot Marcus informed my clerk at five o'clock that Dr. David Chen reserves the right to request rebuttal witness subpoenas for Friday's consular session. Keep your Massachusetts boundaries spotless tonight, because Bern watches every public step you take. Good evening.",
    ])

    b106 = {
        "turn_metadata": {
            "beat_id": 106,
            "scene_title": "The Primary Provenance Test",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-02T18:05:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 6:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from Beat 105 (2026-12-02T17:15:00Z) to Wednesday, Dec 2, 2026 at 6:05 PM UTC.",
            "why_cut_here": "Cuts right as Konrad plants New Trigger #2 (trg_bern_primary_ledger_oath) straight into Dr. Annika Vogel's incorruptible Swiss rigor using Season 1 Beat 35's 11-minute Zurich tampering docket, halting an immediate lifetime bar and winning a razor-thin 42-hour Friday noon provenance clock while Vogel drops an ominous warning about Elliot Marcus's rebuttal witness subpoenas.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Dr. Annika Vogel to hold Bern to primary Zurich-Basel cryptographic provenance instead of cropped defense printouts; Vogel wants verified European truth by Friday noon with zero softening of Konrad's 2028 censure.",
                    "what_if_they_fail": "If authenticated primary mail headers fail to land by Friday 12:00 PM, Article 12 permanent European bar transmits at 12:01 PM.",
                    "why_now": "Vogel's pen was hovering over an immediate tonight Article 12 recommendation.",
                },
                "value_charge_flip": "bern_consulate_hearing: imminent_tonight_lifetime_bar -> 42_hour_primary_provenance_race_until_friday_noon",
                "active_opposition_and_clock": "Fri Dec 4 12:00 PM Swiss Consulate provenance cliff (42h); Thu Dec 3 9:00 AM Boston live municipal pipe stress test (15h); Elliot Marcus threatening Friday rebuttal subpoenas.",
                "someone_behaves_badly": "null (pure razor-sharp Swiss prosecutorial discipline colliding with honest memory and Beat 35's distant callback).",
            },
            "core_problem": "Winning a 42-hour primary-provenance window saves Konrad tonight, yet leaves his entire European future riding on Basel's Thursday archive release — right as Bern's Zurich arrest warrant prepares to complicate European mail servers.",
            "pressure_and_dilemma": "Konrad leaves Kendall Square with 42 hours to live on his Swiss clock and walks toward BPL where Dorchester's 9:00 AM stress test is about to hit a midnight engineering catastrophe he legally cannot touch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "active_latent",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "NEWLY PLANTED! Locks Dr. Annika Vogel's Swiss federal rigor to primary Zurich-Basel cryptographic archive authentication before Friday noon, explicitly preserving Konrad's Oct 2028 censure under Exception #2.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Primed to collide directly with trg_bern_primary_ledger_oath once Basel's incoming archive unlocks Thursday afternoon!",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora runs live Dorchester pipe validations with Rachel at BPL.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire monitors the overnight BPL live production sprint ahead of 9:00 AM Thursday.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan waits for Boston's legacy CSV pipe to hit Rachel's code overnight.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1 while Elliot Marcus warns of Friday rebuttal subpoenas.",
                },
            ],
            "who_knows_what": {
                "npc_annika_vogel": {
                    "knows": [
                        "Bern Docket 2026-4418 confirms Zurich's mail manifest had an 11-minute tampering offset in October",
                        "She gave Konrad strictly 42 hours until Friday Dec 4 at 12:00 PM for an authenticated uncropped primary copy from Dr. Brunner's archive",
                        "Elliot Marcus reserved the right to request rebuttal witness subpoenas for Friday",
                    ],
                    "falsely_believes": [
                        "Zurich's outgoing server archive will remain accessible for routine verification tomorrow",
                    ],
                    "hides": [
                        "Cool grudging respect realizing Konrad neither begged nor bluffed, and pointed her straight at an authentic Swiss docket defect",
                    ],
                    "must_not_know": [
                        "That Dr. Lukas Meier is about to sign an overnight Zurich arrest warrant placing an Article 80 diplomatic seal over Zurich's outgoing server tomorrow morning",
                    ],
                    "nested_tom": [
                        "Vogel believes Konrad's October 2028 censure genuinely changed how he approaches truth under oath",
                    ],
                },
                "npc_daniel_kowalski": {
                    "knows": [
                        "Konrad just halted an immediate Article 12 lifetime bar and won a 42-hour Friday noon authentication deadline",
                        "Elliot Marcus is eyeing Friday rebuttal witness subpoenas",
                    ],
                    "falsely_believes": [
                        "Elliot Marcus will probably subpoena Tobias or Daniel Kowalski rather than Miriam Hale",
                    ],
                    "hides": [
                        "Deep relief stepping out of that birch conference room with Konrad's European future still breathing",
                    ],
                    "must_not_know": [
                        "That Elliot Marcus will subpoena Miriam Hale personally tomorrow afternoon to attack Konrad's character",
                    ],
                    "nested_tom": [
                        "Kowalski believes Basel's Thursday afternoon indexing release will land cleanly inside Vogel's 42-hour window",
                    ],
                },
            },
            "cause_and_effect": "Konrad owns Pages 1-6 without excuse and cites Beat 35's Bern docket on Zurich's 11-minute tampering -> Because of that, trg_bern_primary_ledger_oath locks onto Dr. Annika Vogel's Swiss rigor, halting an immediate lifetime bar and setting a razor-sharp 42-hour Friday noon provenance deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annika_vogel",
                    "obvious_cliche_reaction": "Softens warmly and promises to clear Konrad's October 2028 censure too.",
                    "original_chosen_reaction": "Stays ice-cold and exact ('Do not mistake prosecutorial standards for leniency. Your October 2028 two-year censure stands untouched'), giving Konrad strictly 42 hours to produce cryptographic primary proof or face transmission at 12:01 PM.",
                    "new_light_reframe": "Protects every permanent Season 1 cost while making Vogel's trigger completely grounded and earned.",
                    "voice_fingerprint_check": "Crisp Swiss federal precision ('Docket Bern-2026-4418', 'zero DKIM hash', 'transmits to Bern at twelve-zero-one').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear austere equilibrium: buying 42 hours honestly without a single manipulative ploy, solely through primary truth.",
                    "whole_life_pressure": "42 hours on Bern's clock, Elliot Marcus plotting Friday rebuttal subpoenas, and Miriam working late into Boston snow at BPL.",
                    "sensory_perceptions": {
                        "sight": "Fresh consular stamp drying clean on Vogel's 42-hour provenance order.",
                        "hearing": "Heavy frosted glass door clicking shut behind them into the warm Consulate corridor.",
                        "touch_and_kinesthetics": "Cold wool coat pulled snug over his shoulders.",
                        "smell": "Crisp winter snow drifting in from Kendall Square lobby doors.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 35 watching Nora hand him the 11-minute Zurich manifest log in Alder Ridge's lounge — saving him seventy-one beats later."],
                    "emotions": {"surface_emotion": "composed weathered focus", "hidden_underlying_emotion": "quiet cold vigilance over Vogel's warning about Elliot Marcus's Friday rebuttal subpoenas"},
                    "needs": ["Relay the Friday noon provenance order to Basel immediately", "Bring warm coats and hot tea to Miriam at BPL tonight strictly outside the coding wall"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_bern_primary_ledger_oath actively holding her prosecutorial pride to uncompromised European provenance.",
                    "whole_life_pressure": "Needs to transmit her interim Boston cable to Dr. Lukas Meier in Bern within the hour.",
                    "sensory_perceptions": {
                        "sight": "Bern Docket 2026-4418 open beside Exhibit Zurich-9 on her consular tablet.",
                        "hearing": "Footsteps fading cleanly down the quiet marble corridor.",
                        "touch_and_kinesthetics": "Cool smooth steel barrel of her pen clicking neatly closed.",
                        "smell": "Clean birch and alpine paper.",
                        "taste": "Still mineral water.",
                    },
                    "triggered_memories": ["Her mentor in Bern reminding her that a prosecutor who convicts on cropped paper ruins the ministry, not the defendant."],
                    "emotions": {"surface_emotion": "austere clinical focus", "hidden_underlying_emotion": "sharp professional irritation at Martin Lindqvist's counsel for daring to submit an unhashed printout from a tainted server"},
                    "needs": ["Cable Bern regarding the 42-hour primary-archive verification window before Friday noon"],
                    "intentions": "Transmit her consular order to Dr. Lukas Meier and review Elliot Marcus's pending witness list.",
                    "internal_monologue": "Lindqvist's lawyers handed me a plain-text extract off the exact server that drifted eleven minutes in October. Friday at noon we settle this on Brunner's primary archive, one way or the other.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate adrenaline steadying after averting an immediate Article 12 disaster.",
                    "whole_life_pressure": "Needs to check his buzzing phone from BPL the second they step onto Kendall Square sidewalk.",
                    "sensory_perceptions": {
                        "sight": "Signed 42-hour consular order tucked carefully inside his leather portfolio.",
                        "hearing": "Snow wind whistling across Kendall Square plaza.",
                        "touch_and_kinesthetics": "Phone vibrating sharply inside his coat pocket.",
                        "smell": "Cold December sleet.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": ["Surviving a brutal federal appellate panel by sticking solely to verified record citations."],
                    "emotions": {"surface_emotion": "dry relieved focus", "hidden_underlying_emotion": "growing alarm feeling his phone vibrate three straight times from BPL"},
                    "needs": ["Read Rachel and Claire's urgent texts from BPL as soon as they step outside"],
                    "intentions": "Forward Vogel's stamped order to Basel's open docket and check on the BPL stress run.",
                    "internal_monologue": "Konrad just bought forty-two hours purely on Docket 4418. Now why is Rachel Solis texting my phone three times at six-fifteen?",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s106},
        "player_handoff": {
            "active_dilemma": "You planted trg_bern_primary_ledger_oath cleanly using Beat 35's Bern docket, halting an immediate lifetime bar and winning 42 hours until Friday noon; yet five hours later at 11:20 PM, snow hammers Copley Square as Rachel Solis's 60,000-household Boston CSV stress test hits a catastrophic midnight bottleneck.",
            "prompt": "Walking into the Boston Public Library civic annex at 11:20 PM carrying warm coats and hot tea strictly six feet outside Rachel's monitors under Bern's strict non-coding firewall, how do you steady the room without touching a single line of Dorchester code as the live billing pipe crashes to 61%?",
        },
    }
    beats.append((p106, b106))

    # =========================================================================
    # BEAT 107: Wed Dec 2, 2026 - 11:20 PM | Boston Public Library Civic Annex | "The Midnight Bottleneck"
    # ALL-IS-LOST / PINCH POINT ON THE 48-HOUR BUILD!
    # Legacy Boston CSV pipe chokes on Dorchester triple-decker duplicate sub-meters (dropping to 61%!).
    # Konrad CANNOT touch the code under Bern's 5-year bar — forcing Rachel, Miriam & Nora to solve it cleanly!
    # =========================================================================
    p107 = (
        "Advancing five hours and fifteen minutes to 11:20 PM Wednesday inside Boston Public Library's civic data "
        "annex with less than ten hours left before Commissioner Diane Calloway's nine AM live production stress "
        "test, I set down hot ginger tea and wool scarves squarely on the far back windowsill six full feet away "
        "from Rachel Solis's glowing terminals so Bern's compliance wall stays unbreakable even in an emergency. "
        "Hearing Rachel's tired, fierce frustration as Boston's legacy 2009 municipal CSV pipe drops automated "
        "receipts to sixty-one percent while Claire takes an ominous midnight call about Beacon Hill lobbyists "
        "probing the State Treasurer, I refuse to cross the line or suggest a single line of software code, simply "
        "reminding Miriam and Rachel calmly from across the room how Miriam's Vermont co-op solved shared dairy-barn "
        "households on plain paper back in June."
    )
    s107 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC DATA ANNEX - NIGHT",
        "",
        "Snow lashes arched windows. Red error logs scroll fast across Rachel's monitor as Konrad stops six feet back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=50,
            changes={
                "lighting": "harsh_red_terminal_warnings_against_midnight_blizzard_glass",
                "atmosphere": "all_is_lost_engineering_bottleneck_ten_hours_before_live_dpu_test",
            },
            cause="Boston's 2009 municipal CSV pipe chokes on Dorchester triple-decker duplicate sub-meters at 11:20 PM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=75,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "bright_clear_pride -> raw_exhausted_midnight_frustration",
                "knowledge_gained": "boston_legacy_csv_pipe_collides_on_dorchester_triple_decker_shared_street_meters_dropping_receipts_to_61_percent",
            },
            cause="Legacy Boston municipal billing schema breaks Rachel's clean automated receipt throughput below Calloway's 74% floor",
        ),
        "",
        "RACHEL SOLIS",
        "Stay right back there by the sill, Konrad, I swear if Bern flags you for looking at my screen I will throw this keyboard into Copley Square myself. Here is why Raymond Donovan smiled walking out of DPU today: Boston's 2009 municipal CSV pipe stores Dorchester triple-deckers under one shared street-address key with unindexed apartment sub-meters. Every time floor two and floor three hit opt-out or confirmation inside the same hour, the legacy batch parser flags a duplicate-key collision and drops both receipts. Our clean retention just cratered to sixty-one percent, thirteen points below Calloway's nine AM floor.",
        "",
        "Claire lowers her phone by the door, voice clipped. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "razor_energized_urgency -> taut_midnight_resolve",
                "knowledge_gained": "donovan_allies_probing_state_treasurer_liquidity_moratorium_to_delay_credit_union_surety",
            },
            cause="Claire learns Donovan's Beacon Hill allies are probing a State Treasurer moratorium while code sits at 61%",
        ),
        "",
        "CLAIRE HARGROVE",
        "Make it worse: a deputy clerk from Beacon Hill just tipped Tobias that Donovan's legislative allies are calling the State Treasurer's office trying to trigger an emergency municipal credit review before nine AM. If we miss even one percent on that live pipe test tomorrow morning, Commissioner Calloway has zero political room to hold off NEBS.",
        "",
        "Miriam halts at Konrad's mention of June farm meters, eyes bright. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "calm_luminous_grit -> electrified_craft_breakthrough",
                "knowledge_gained": "stowe_june_dual_key_apartment_and_language_token_solves_dorchester_triple_decker_meter_collision",
            },
            cause="Miriam translates her June 2026 Stowe shared-property household ledger directly into Rachel's Dorchester sub-meter schema",
        ),
        "",
        "MIRIAM",
        "Wait. Stop rewriting the whole parser, Rachel, and listen to me, not Konrad's Bern-barred side of the room. In Stowe in June, three generational families lived on one shared dairy-farm electric pole with one billing address and three separate kitchen meters. Instead of keying confirmations by street address, we paired the physical utility meter serial with a two-character floor unit stamp and printed it right onto the bilingual receipt card. Nora, pull the raw Dorchester meter-serial column off Boston's CSV right now.",
        "",
        "Nora taps three keys swiftly, smiling as Rachel leans in.",
        "",
        "NORA",
        "The eight-digit physical meter serial is sitting right there in column nine, completely untouched by the street-address collision! Pair column nine with a two-character floor unit code and zero Dorchester triple-deckers collide even at peak cold-snap load. Rachel, you have nine hours until nine AM; let us patch that composite key cleanly, update Miriam's bilingual receipt line, and run all sixty thousand households before sunrise.",
    ])

    b107 = {
        "turn_metadata": {
            "beat_id": 107,
            "scene_title": "The Midnight Bottleneck",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2026-12-02T23:20:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026, 11:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Beat 106 (2026-12-02T18:05:00Z) to Wednesday, Dec 2, 2026 at 11:20 PM UTC.",
            "why_cut_here": "Cuts right after an authentic, grounded Season 2 engineering All-Is-Lost crisis (Boston's 2009 triple-decker CSV collision cratering receipts to 61% while Donovan's allies probe the State Treasurer) breaks cleanly through Miriam's own Season 1 June Stowe fieldwork craft and Nora/Rachel's math while Konrad honors Bern's six-foot zero-coding firewall completely.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel, Miriam, Nora, and Claire must clear Boston's real 60,000-account municipal billing pipe above 74% before 9:00 AM without Konrad touching a single line of utility code.",
                    "what_if_they_fail": "At 61%, Calloway fails the charter at 9:00 AM and NEBS captures Dorchester's 60,000 homes automatically at noon.",
                    "why_now": "11:20 PM Wednesday — 9 hours 40 minutes before Calloway's live 9:00 AM stress test, while Donovan's allies are already calling the State Treasurer.",
                },
                "value_charge_flip": "live_pipe_readiness: catastrophic_61_percent_crash -> composite_meter_serial_breakthrough_for_overnight_sprint",
                "active_opposition_and_clock": "9h 40m to Thu 9:00 AM live DPU stress test; 12h 40m to Thu noon Dorchester default; 36h 40m to Fri noon Bern Consulate provenance deadline.",
                "someone_behaves_badly": "Donovan's Beacon Hill legislative allies try an overnight backchannel push on the State Treasurer's office to stall Dorchester's credit-union surety before 9:00 AM.",
            },
            "core_problem": "Real civic software fails on ugly legacy municipal infrastructure (Dorchester triple-decker shared street keys), and Bern's censure forbids Konrad from stepping across the room to fix it.",
            "pressure_and_dilemma": "Only authentic interdisciplinary craft — Miriam's rural Vermont anthropology meeting Nora's data table and Rachel's engineering — can save Dorchester overnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "active_latent",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Konrad keeps six full feet away from every monitor so Dr. Vogel's compliance officers have zero Massachusetts breach to add to Friday's review.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Waiting on Basel's Thursday afternoon indexing unlock for Brunner's primary September 18 email.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora spots the untouched eight-digit meter-serial column in column nine, joining Rachel for the overnight 60,000-account validation run.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Drives Claire to block Donovan's overnight State Treasurer moratorium push while Rachel and Nora race sunrise.",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "active_latent",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "Donovan's allies probe Exception #1 (State Treasurer liquidity moratorium) overnight, yet fail to trigger an official regional bond downgrade.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": [
                        "Boston's 2009 CSV street-address key caused Dorchester triple-decker collisions cratering receipts to 61%",
                        "Pairing column nine's eight-digit meter serial with floor unit code eliminates duplicate-key drops cleanly",
                    ],
                    "falsely_believes": [
                        "Once she clears tomorrow's 9:00 AM test, Grant Halvorsen's legal retaliation against her is finally over",
                    ],
                    "hides": [
                        "Deep exhausted gratitude watching Miriam's rural Vermont fieldwork unlock an urban Boston database bug in thirty seconds",
                    ],
                    "must_not_know": [
                        "That Halvorsen's attorneys are drafting a retaliatory defamation counterclaim naming her alongside Claire for Friday morning",
                    ],
                    "nested_tom": [
                        "Rachel believes Konrad stayed six feet away not out of detachment, but so nobody could ever taint her clean code or break his Swiss rail",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Her June 2026 Stowe shared-farm meter ledger directly inspired Dorchester's composite meter-unit fix",
                        "Konrad bought 42 hours at the Swiss Consulate until Friday noon using Beat 35's Bern docket",
                    ],
                    "falsely_believes": [
                        "Her only role on Friday is sitting quietly beside Konrad at the Consulate while Basel authenticates September 18",
                    ],
                    "hides": [
                        "Radiant quiet pride seeing anthropology, econometrics, law, and engineering solve a real blizzard crisis together",
                    ],
                    "must_not_know": [
                        "That Elliot Marcus is preparing to subpoena Miriam personally tomorrow afternoon as a hostile rebuttal witness",
                    ],
                    "nested_tom": [
                        "Miriam believes Rachel and Nora will beat sunrise with at least two hours to spare",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "Donovan's legislative allies tried probing the State Treasurer's office tonight",
                        "Miriam, Nora, and Rachel just cracked the Dorchester triple-decker collision cleanly",
                    ],
                    "falsely_believes": [
                        "Passing 9:00 AM tomorrow will put Grant Halvorsen completely on the defensive before Friday's bank-freeze hearing",
                    ],
                    "hides": [
                        "Pure thrilled awe watching three young women crack a 2009 Boston municipal database bug at eleven-thirty PM",
                    ],
                    "must_not_know": [
                        "That Halvorsen's lawyers will file an emergency Friday defamation countersuit right as she wins Dorchester",
                    ],
                    "nested_tom": [
                        "Claire believes the State Treasurer will refuse Donovan's legislative push because there is zero regional bond downgrade",
                    ],
                },
            },
            "cause_and_effect": "Boston's 2009 legacy CSV pipe collides on Dorchester triple-decker shared street keys cratering receipts to 61% -> Because of that, Konrad keeps strictly behind Bern's six-foot firewall while Miriam's June Stowe fieldwork cue lets Nora and Rachel locate column nine's eight-digit meter serial for an overnight patch before 9:00 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Hands the laptop to Konrad so the protagonist miraculously fixes the code.",
                    "original_chosen_reaction": "Warns Konrad fiercely to stay six feet back by the stone sill ('I will throw this keyboard into Copley Square myself'), explains the authentic 2009 triple-decker duplicate-key CSV bug, and builds the fix strictly with Miriam and Nora.",
                    "new_light_reframe": "Honors Konrad's permanent Bern censure AND turns the climax of the 48-hour build into genuine team craft rather than a one-man power fantasy.",
                    "voice_fingerprint_check": "Tired fierce engineering candor ('throw this keyboard into Copley Square myself', 'shared street-address key with unindexed apartment sub-meters', 'cratered to sixty-one percent').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Stands by encouraging the coders without contributing real domain expertise.",
                    "original_chosen_reaction": "Draws directly on her real June 2026 Stowe dairy-farm anthropology fieldwork (three generational families sharing one electric pole) to solve Dorchester's triple-decker indexing schema.",
                    "new_light_reframe": "Weaves Season 1's Vermont fieldwork seamlessly into Season 2's Boston civic rescue.",
                    "voice_fingerprint_check": "Grounded practical brilliance ('three generational families lived on one shared dairy-farm electric pole', 'two-character floor unit stamp').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned meaning witnessing three brilliant women crack a real civic crisis without him steering a single keystroke.",
                    "whole_life_pressure": "Bern's 42-hour Consulate clock ticking steadily alongside Thursday's 9:00 AM DPU stress test.",
                    "sensory_perceptions": {
                        "sight": "Snow hammering arched BPL stone glass; Miriam, Rachel, and Nora huddled tightly over column nine under green lamps.",
                        "hearing": "Rapid rhythmic keyboard clicks resuming as red warning logs turn clean green.",
                        "touch_and_kinesthetics": "Warm wool scarf resting neatly beside hot ginger tea on the far windowsill.",
                        "smell": "Ginger tea, library oak, and wet winter snow.",
                        "taste": "Warm ginger.",
                    },
                    "triggered_memories": ["Beat 64 in Vermont realizing real meaning never needs covert levers — only honest rooms."],
                    "emotions": {"surface_emotion": "warm still pride", "hidden_underlying_emotion": "profound quiet joy watching Miriam's June Stowe notes save Dorchester triple-deckers"},
                    "needs": ["Keep six feet back cleanly while they finish the overnight validation run", "Be at the DPU public rail at 9:00 AM sharp"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure deep engineering flow overtaking midnight exhaustion.",
                    "whole_life_pressure": "Has not slept since 6:00 AM; nine hours left to run 60,000 live accounts cleanly.",
                    "sensory_perceptions": {
                        "sight": "Column nine's eight-digit meter serials scrolling crisp and unique across her terminal.",
                        "hearing": "Nora calling out floor-unit hash rates beside her shoulder.",
                        "touch_and_kinesthetics": "Quick steady fingers flying cleanly across her laptop keys.",
                        "smell": "Ginger tea drifting over from the far sill.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Her late-night graduate systems lab when an ugly real-world schema finally snapped into elegance."],
                    "emotions": {"surface_emotion": "fierce focused relief", "hidden_underlying_emotion": "electric craft exhilaration knowing Raymond Donovan's 2009 pipe trap just broke"},
                    "needs": ["Deploy the composite meter-unit patch and complete full 60,000-household cold-snap rehearsal before 7:00 AM"],
                    "intentions": "Patch the parser cleanly with Nora and test every single Dorchester ward overnight.",
                    "internal_monologue": "Column nine plus floor unit stamp. Zero duplicate keys across three-family houses. Watch this live pipe fly at nine AM, Raymond Donovan.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign joy seeing Vermont rural craft meet Boston urban winter survival.",
                    "whole_life_pressure": "Needs to print updated bilingual cards reflecting the two-character floor unit stamp before 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Rachel's error log turning from red collisions to steady green confirmations.",
                        "hearing": "Konrad quietly pouring hot ginger tea six feet away without interfering.",
                        "touch_and_kinesthetics": "Warm pen scribbling bilingual floor-unit phrasing neatly onto a fresh index card.",
                        "smell": "Ginger tea and library cedar.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Sitting at a Stowe farmhouse kitchen table in June realizing people always honor systems built to respect how they actually live."],
                    "emotions": {"surface_emotion": "luminous quiet joy", "hidden_underlying_emotion": "deep love watching Konrad respect the six-foot wall completely while still bringing them warm tea at midnight"},
                    "needs": ["Update the bilingual receipt template cleanly for 9:00 AM DPU live testing"],
                    "intentions": "Stay through the overnight sprint with Rachel and Nora until all 60,000 accounts run clean.",
                    "internal_monologue": "Stowe dairy farms just saved Dorchester triple-deckers. Let us stay up until dawn and watch Commissioner Calloway see seventy-nine percent live.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact locking her focus onto blocking Beacon Hill's overnight moratorium call.",
                    "whole_life_pressure": "Personal bank account still frozen; nine hours to 9:00 AM live certification.",
                    "sensory_perceptions": {
                        "sight": "Nora's rare fierce grin beside Rachel's suddenly green terminal screen.",
                        "hearing": "Snow sleeting hard against arched BPL glass.",
                        "touch_and_kinesthetics": "Cold cell phone warming in her palm as she dials the State Treasurer's deputy counsel.",
                        "smell": "Wet winter wool and ginger tea.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Blocking a midnight legislative rider back in her Assistant AG days with one crisp statutory phone call."],
                    "emotions": {"surface_emotion": "steely energized calm", "hidden_underlying_emotion": "fierce admiration realizing she would trade ten corporate partnerships for one night like this"},
                    "needs": ["Confirm on the record with State Treasury counsel that zero regional bond downgrade exists to justify a Section 14 moratorium"],
                    "intentions": "Step into the hallway and shut down Donovan's Beacon Hill moratorium probe before midnight.",
                    "internal_monologue": "Zero regional bond downgrade means zero legal Exception One moratorium for Ray Donovan. Let me put that cleanly on State Treasury's voicemail right now.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact humming in effortless scholarly flow.",
                    "whole_life_pressure": "Full overnight sprint ahead of 9:00 AM live validation AND noon publication of her unredacted replication audit.",
                    "sensory_perceptions": {
                        "sight": "Unique eight-digit meter IDs passing cleanly through Rachel's parser without one dropped family.",
                        "hearing": "Claire striding into the hallway to block Beacon Hill.",
                        "touch_and_kinesthetics": "Warm keyboard frame vibrating lightly under her wrist.",
                        "smell": "Old library wood and ginger tea.",
                        "taste": "Sharp peppermint.",
                    },
                    "triggered_memories": ["Remembering when econometrics felt like a status tournament in New Haven versus tonight, saving sixty thousand winter kitchens."],
                    "emotions": {"surface_emotion": "sharp electric focus", "hidden_underlying_emotion": "profound unforced belonging knowing she finally belongs to real work"},
                    "needs": ["Complete the 60,000-household validation batch and finalize her published unredacted audit table before 9:00 AM"],
                    "intentions": "Stay shoulder-to-shoulder with Rachel until the sunrise stress log hits zero errors.",
                    "internal_monologue": "No New Haven committee, no Belmont stipend, just sixty thousand real Dorchester households passing column nine with zero friction. This is what craft actually feels like.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s107},
        "player_handoff": {
            "active_dilemma": "Miriam's June Stowe fieldwork unlocked Dorchester's triple-decker meter collision cleanly while you stayed six feet behind Bern's compliance wall; now Thursday morning arrives two hours and forty-five minutes before the noon default cliff.",
            "prompt": "Taking your silent seat behind the public rail at 9:15 AM Thursday inside the packed Boston DPU chamber as Commissioner Diane Calloway runs the live 60,000-household cold-snap telemetry test under Raymond Donovan's unblinking eye, how do you witness the resolution of the 48-hour Dorchester charter sprint?",
        },
    }
    beats.append((p107, b107))

    # =========================================================================
    # BEAT 108: Thu Dec 3, 2026 - 9:15 AM | Boston DPU Hearing Room | "Seventy-Nine Point Four"
    # LIVE TRIGGER COLLISION #2 & EXPLICIT DUAL RESOLUTION:
    # trg_winter_heat_compact (Claire) & trg_surety_daylight_test (Donovan) BOTH EXPIRE EXPLICITLY ON-RECORD!
    # =========================================================================
    p108 = (
        "Advancing nine hours and fifty-five minutes to 9:15 AM Thursday, December third inside the packed "
        "Massachusetts Department of Public Utilities hearing room two hours and forty-five minutes before "
        "Dorchester's noon bond default cliff, I sit completely still and silent behind the public rail beside "
        "Tobias with zero utility remarks on the tape as Commissioner Diane Calloway watches Boston's live "
        "sixty-thousand-household cold-snap stress test scroll across the chamber wall monitor. Feeling quiet "
        "unhurried pride as Rachel Solis's overnight composite meter-serial patch and Miriam's Stowe bilingual "
        "one-click exit clear every Dorchester triple-decker with zero friction and seventy-nine-point-four percent "
        "honest retention, I watch Claire Hargrove and Raymond Donovan meet the final verdict cleanly in daylight."
    )
    s108 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING",
        "",
        "Bright snow light fills the packed chamber. Live municipal telemetry hits 60,000 processed Dorchester accounts on the wall screen: zero dropped batches, k = 0.000, 79.4 percent honest retention. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_dorchester_open_charter",
            magnitude=100,
            changes={
                "ownership_possession": "commissioner_diane_calloway_certified_massachusetts_public_tariff",
                "spatial_location": "boston_dpu_hearing_room_commissioner_bench",
                "functional_or_digital_state": "certified_zero_friction_dorchester_open_winter_heating_charter_79_4_percent_backed_by_1_5m_credit_union_surety",
            },
            cause="Commissioner Diane Calloway certifies the zero-friction Dorchester Open Winter Heating Charter two hours before noon default",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_winter_heat_compact",
            trigger_id="trg_winter_heat_compact",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "explicitly_dissolved_under_hard_invariant_2_dorchester_60000_rebates_secured_under_audited_zero_friction_charter",
            },
            cause="Dorchester's 60,000 winter heating rebates are formally certified under a publicly audited zero-friction charter, fulfilling Hard Invariant #2",
        ),
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "Let the permanent docket show nine-fifteen AM, December third, two hours and forty-five minutes ahead of statutory default: sixty thousand Dorchester municipal accounts processed live across Boston's 2009 billing pipe with zero triple-decker collisions, k verified at zero point zero zero zero, bilingual plain-language exit live, and seventy-nine-point-four percent unforced retention backed by one point five million dollars in Dorchester credit-union surety. By emergency authority of this Commission, I hereby certify the Dorchester Open Winter Heating Charter effective noon today.",
        "",
        "Raymond Donovan rises slowly from row one, studying the clean wall numbers before turning toward Calloway and Claire with gruff, unsparing Boston professionalism. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_surety_daylight_test",
            trigger_id="trg_surety_daylight_test",
            targets=["npc_raymond_donovan"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "explicitly_dissolved_under_hard_invariant_2_dorchester_tariff_assigned_and_nebs_withdrawing_competing_bid",
            },
            cause="Donovan formally withdraws NEBS's competing municipal fallback bid cleanly on the open record, fulfilling Hard Invariant #2",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_raymond_donovan",
            magnitude=75,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "stung_veteran_pride_accepting_daylight_duel -> gruff_honorable_veteran_concession",
                "social_relational": "withdrew_nebs_competing_dorchester_bid_with_grudging_craft_respect",
            },
            cause="Donovan concedes defeat cleanly after watching Rachel and Miriam beat Boston's 2009 triple-decker pipe live",
        ),
        "",
        "RAYMOND DONOVAN",
        "Nobody at NEBS ever bet against a crew that fixed Boston's 2009 triple-decker CSV collision overnight without dropping one single floor meter, Diane. Seventy-nine-point-four percent clean with zero paper maze beats my twenty-one-percent manual baseline fair and square. NEBS formally withdraws its competing Dorchester fallback bid for the record, and we will keep our Quincy call center standing by strictly as paid overflow only if your credit unions ask. Good work, Dr. Solis, Ms. Hale.",
        "One quick word off the record before you celebrate, Claire: Halvorsen's Boston firm is not folding like I just did. Word on State Street ten minutes ago is they are serving a retaliatory defamation countersuit ahead of your ten AM Suffolk hearing tomorrow, naming both you and Dr. Solis.",
        "",
        "CLAIRE HARGROVE",
        "Thank you for taking defeat like a Massachusetts professional, Raymond, and thank you for the heads-up on State Street. Sixty thousand Dorchester families keep their heat cleanly at noon today, our winter compact is fulfilled on the open record, and Sarah Alvarez will meet Grant Halvorsen's countersuit head-on at ten o'clock tomorrow morning.",
        "",
        "MIRIAM",
        "Seventy-nine-point-four percent, Claire, Rachel, Nora, and not one hidden friction wall anywhere in the code. Now let us get out into that corridor at noon, publish Nora's unredacted audit for Montpelier, and turn every single ounce of focus onto Konrad's Bern summons before Friday.",
    ])

    b108 = {
        "turn_metadata": {
            "beat_id": 108,
            "scene_title": "Seventy-Nine Point Four",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-12-03T09:15:00Z",
            "in_world_day_label": "Thursday, Dec 3, 2026, 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from Beat 107 (2026-12-02T23:20:00Z) to Thursday, Dec 3, 2026 at 9:15 AM UTC.",
            "why_cut_here": "Cuts at the exhilarating civic climax of the 48-hour Dorchester build: live 79.4% zero-friction certification cleanly expires BOTH trg_winter_heat_compact AND trg_surety_daylight_test under Hard Invariant #2 as Raymond Donovan concedes with genuine prestige-TV dignity — while planting the grim Friday Finale warning of Halvorsen's retaliatory defamation countersuit against Claire and Rachel!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants live certification of Dorchester's zero-friction charter before noon; Calloway demands verified 60,000-account performance; Donovan tests whether his pride can honor a fair loss.",
                    "what_if_they_fail": "Dorchester defaults into NEBS's 21% manual opt-in system at noon.",
                    "why_now": "9:15 AM Thursday — two hours and forty-five minutes before statutory bond default.",
                },
                "value_charge_flip": "dorchester_60000_homes: cliff_edge_default -> certified_79_4_percent_zero_friction_charter_with_new_friday_countersuit_threat",
                "active_opposition_and_clock": "26h 45m to Fri Dec 4 noon Bern Consulate provenance deadline; Fri Dec 4 10:00 AM Suffolk Superior Court hearing on Halvorsen's bank freeze & retaliatory defamation countersuit.",
                "someone_behaves_badly": "Grant Halvorsen's Boston law firm prepares a retaliatory defamation countersuit naming both Claire Hargrove and whistleblower Rachel Solis ahead of Friday's 10:00 AM hearing.",
            },
            "core_problem": "Winning Dorchester's 48-hour civic build cleanly proves honest choice works at municipal scale — yet triggers immediate scorched-earth legal retaliation from Halvorsen while Konrad's 26-hour Bern clock races toward Friday noon.",
            "pressure_and_dilemma": "Two major Act III triggers dissolve cleanly in daylight, shifting all remaining tension onto Nora's noon publication, Claire and Rachel's Friday Suffolk battle, and Konrad's Swiss Consulate survival.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "expired_explicitly",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "EXPLICITLY DISSOLVED ON-RECORD under Hard Invariant #2: Dorchester's 60,000 winter heating rebates are formally certified under a publicly audited zero-friction charter (79.4%) backed by $1.5M local credit-union surety!",
                },
                {
                    "trigger_id": "trg_surety_daylight_test",
                    "status": "expired_explicitly",
                    "targets": ["npc_raymond_donovan"],
                    "interaction_or_collision": "EXPLICITLY DISSOLVED ON-RECORD under Hard Invariant #2: Dorchester's December 2026 winter heating tariff is formally assigned and Raymond Donovan withdraws NEBS's competing municipal bid cleanly.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Ready to resolve cleanly at noon once Nora publishes her complete unredacted public-interest replication audit incorporating Dorchester's 79.4% validation table!",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "active_latent",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "26h 45m remaining on Vogel's Friday noon cryptographic provenance deadline — about to be struck by Bern's Zurich arrest warrant in Beat 109!",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's incoming 2024 mirror archive unlocks this afternoon.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_donovan": {
                    "knows": [
                        "Rachel Solis and Miriam Hale cleared 60,000 Dorchester accounts live at 79.4% with zero triple-decker drops",
                        "NEBS withdrew its competing bid cleanly",
                        "Grant Halvorsen's Boston firm is preparing a retaliatory defamation countersuit naming Claire and Rachel ahead of Friday 10:00 AM",
                    ],
                    "falsely_believes": [
                        "His role in Boston's winter tariff drama is completely finished now that he conceded gracefully",
                    ],
                    "hides": [
                        "Genuine gruff admiration for a crew that solved Boston's 2009 triple-decker CSV bug in one snowy night",
                    ],
                    "must_not_know": [
                        "Whether Halvorsen's defamation countersuit will collapse under Massachusetts anti-SLAPP law in Chunk 10",
                    ],
                    "nested_tom": [
                        "Donovan believes Claire Hargrove just proved she belongs back in public service rather than private equity",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "Dorchester's 60,000 heating rebates are officially certified at 79.4% effective noon today",
                        "Halvorsen's firm plans a retaliatory defamation countersuit naming both her and Rachel Solis ahead of Friday 10:00 AM",
                    ],
                    "falsely_believes": [
                        "Sarah Alvarez will only have to argue the bank-freeze vacation plus anti-SLAPP defense tomorrow",
                    ],
                    "hides": [
                        "Fierce luminous joy over saving Dorchester — immediately tempered by protective anger that Halvorsen is dragging Rachel into a countersuit",
                    ],
                    "must_not_know": [
                        "That Bern Prosecutor Dr. Lukas Meier just sealed Zurich's outgoing mail server during an arrest in Switzerland",
                    ],
                    "nested_tom": [
                        "Claire believes Raymond Donovan gave her that State Street warning out of real professional respect",
                    ],
                },
                "npc_diane_calloway": {
                    "knows": [
                        "79.4% unforced zero-friction retention cleared Boston's real 2009 billing pipe with $1.5M local surety",
                        "NEBS withdrew gracefully without litigation delay",
                    ],
                    "falsely_believes": [
                        "The coalition gets a quiet afternoon to celebrate saving Dorchester",
                    ],
                    "hides": [
                        "Rare deep pride signing a public-interest utility charter that actually works on hard numbers",
                    ],
                    "must_not_know": [
                        "That Bern's Swiss Consulate showdown tomorrow morning still threatens Konrad's entire European future",
                    ],
                    "nested_tom": [
                        "Calloway believes Donovan's graceful exit saved Massachusetts weeks of ugly tariff appeals",
                    ],
                },
            },
            "cause_and_effect": "Rachel, Miriam, and Nora's overnight composite meter-serial fix passes Boston's live 60,000-account test at 79.4% -> Because of that, Calloway certifies the Dorchester Open Winter Heating Charter and Donovan withdraws NEBS gracefully (explicitly expiring both trg_winter_heat_compact and trg_surety_daylight_test), while warning Claire of Halvorsen's Friday retaliatory countersuit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_donovan",
                    "obvious_cliche_reaction": "Storms out screaming threats to sue Commissioner Calloway.",
                    "original_chosen_reaction": "Concedes cleanly with gruff Boston respect ('fixed Boston's 2009 triple-decker CSV collision overnight without dropping one single floor meter'), withdraws NEBS's bid on-record, and quietly warns Claire about Halvorsen's State Street countersuit.",
                    "new_light_reframe": "Elevates Donovan into a deeply memorable, three-dimensional prestige-TV adversary who respects real craft.",
                    "voice_fingerprint_check": "Gruff seasoned Massachusetts candor ('fair and square', 'standing by strictly as paid overflow', 'Word on State Street ten minutes ago').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep luminous stillness watching unrigged human choice win 79.4% across sixty thousand real homes without a single parlor trick or hidden lever.",
                    "whole_life_pressure": "26 hours and 45 minutes left on Dr. Annika Vogel's Friday noon Swiss Consulate provenance deadline.",
                    "sensory_perceptions": {
                        "sight": "79.4% glowing crisp and green across the hearing room wall; Donovan extending a gruff nod toward Rachel and Miriam.",
                        "hearing": "Commissioner Calloway's gavel certifying the Dorchester Open Winter Heating Charter.",
                        "touch_and_kinesthetics": "Warmth of Tobias's brief steady pat on his wool sleeve behind the rail.",
                        "smell": "Hearing room oak and bright cold winter air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1's ninety-percent social-gravity seminar lecture — realizing 79.4% honest choice beats ninety percent coerced inertia every single day."],
                    "emotions": {"surface_emotion": "still radiant quietude", "hidden_underlying_emotion": "sharp protective focus turning immediately toward Basel and tomorrow's Consulate deadline"},
                    "needs": ["Celebrate Nora's noon publication in the corridor and check Basel's incoming archive status with Daniel Kowalski"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_donovan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_surety_daylight_test cleanly dissolved; genuine South Boston respect for real working craftsmanship.",
                    "whole_life_pressure": "Needs to inform Quincy ops that NEBS stands down to standby overflow.",
                    "sensory_perceptions": {
                        "sight": "Zero dropped triple-decker batches scrolling across Boston's notoriously finicky 2009 CSV telemetry.",
                        "hearing": "Claire thanking him without gloating.",
                        "touch_and_kinesthetics": "Heavy leather handle of his closed binder resting balanced in his hand.",
                        "smell": "Oak and winter wool.",
                        "taste": "Clean coffee.",
                    },
                    "triggered_memories": ["Losing a fair municipal bid in 2014 to a better engineer and shaking his hand on the steps."],
                    "emotions": {"surface_emotion": "gruff honorable dignity", "hidden_underlying_emotion": "quiet disgust at Grant Halvorsen trying to bury two honest women under a Friday defamation countersuit"},
                    "needs": ["Stand down NEBS's municipal bid cleanly"],
                    "intentions": "Step out onto Beacon Street with his reputation intact.",
                    "internal_monologue": "They cracked Boston's 2009 triple-decker bug in nine hours on ginger tea and Stowe farm cards. Fair win. And Claire deserves to know Halvorsen's dogs are barking on State Street.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact explicitly fulfilled; unburdened civic freedom meeting Halvorsen's fresh retaliation head-on.",
                    "whole_life_pressure": "10:00 AM Suffolk Superior Court tomorrow for both her bank freeze and Halvorsen's threatened countersuit.",
                    "sensory_perceptions": {
                        "sight": "Signed Dorchester Open Winter Heating Charter resting crisp under Commissioner Calloway's seal.",
                        "hearing": "Donovan's low State Street warning about a defamation countersuit naming Rachel too.",
                        "touch_and_kinesthetics": "Warmth of her hands finally relaxing off the podium edge.",
                        "smell": "Oak and crisp December air.",
                        "taste": "Dry relief.",
                    },
                    "triggered_memories": ["Signing her first public-interest consent decree as Assistant AG six years ago."],
                    "emotions": {"surface_emotion": "luminous austere pride", "hidden_underlying_emotion": "white-hot protective steel refusing to let Halvorsen touch Rachel Solis tomorrow"},
                    "needs": ["Alert Sarah Alvarez immediately about Halvorsen's defamation countersuit before noon"],
                    "intentions": "Walk out with Miriam, Rachel, and Nora to mark noon without default and brief Sarah.",
                    "internal_monologue": "Sixty thousand Dorchester families stay warm cleanly at noon. Now let Halvorsen try a retaliatory countersuit in front of a Suffolk judge tomorrow morning.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free joy pivoting straight into fierce loyalty for Konrad's Friday Bern deadline.",
                    "whole_life_pressure": "Needs to verify Nora's noon publication and get Basel's primary September 18 email onto Dr. Vogel's desk before Friday noon.",
                    "sensory_perceptions": {
                        "sight": "79.4% glowing steady above the oak bench; Konrad's calm smiling eyes meeting hers across the public rail.",
                        "hearing": "Rachel letting out one soft exhausted laugh beside Nora.",
                        "touch_and_kinesthetics": "Warm wool scarf draped lightly across her shoulders.",
                        "smell": "Crisp snow light and old courtroom oak.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 58 hearing AARC reinstate her Stowe grant — seeing how far honest work has traveled since October."],
                    "emotions": {"surface_emotion": "radiant grounded triumph", "hidden_underlying_emotion": "sharp protective alertness turning now to Konrad's 26-hour Bern countdown"},
                    "needs": ["Witness Dorchester cross noon without default and check Basel's archive update with Kowalski"],
                    "intentions": "Step into the DPU corridor with Nora, Claire, Rachel, and Konrad.",
                    "internal_monologue": "Dorchester is safe. Now every single ounce of this room belongs to Nora's audit and clearing Konrad before Friday noon.",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep public-service satisfaction signing a rock-solid municipal winter order.",
                    "whole_life_pressure": "Press release due to Dorchester city councilors by 11:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Two former rivals exchanging a genuine respectful nod across row one.",
                        "hearing": "Quiet applause quickly hushed by her clerk.",
                        "touch_and_kinesthetics": "Heavy fountain pen signing the final municipal certification stamp.",
                        "smell": "Fresh ink and oak.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Twenty years waiting for a municipal hearing where numbers and decency actually pointed the same way."],
                    "emotions": {"surface_emotion": "sober satisfied command", "hidden_underlying_emotion": "warm civic pride"},
                    "needs": ["Transmit certified tariff notice to Dorchester ward treasurers before noon"],
                    "intentions": "File the signed order immediately.",
                    "internal_monologue": "Seventy-nine-point-four percent clean with zero dropped triple-deckers and a million-five in local credit-union surety. That is how Massachusetts winter governance ought to work.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s108},
        "player_handoff": {
            "active_dilemma": "Dorchester's 60,000 heating rebates are officially certified at 79.4% zero-friction retention (explicitly dissolving both trg_winter_heat_compact and trg_surety_daylight_test) as Donovan withdraws gracefully — yet Halvorsen prepares a Friday defamation countersuit and Bern's 26-hour clock ticks.",
            "prompt": "Standing in the sunlit Boston DPU granite corridor at 12:30 PM thirty minutes past the defeated noon default cliff as Nora publishes her unredacted public-interest replication audit to save her doctorate, how do you meet Sarah Alvarez and Daniel Kowalski stepping off the elevator with chilling Swiss news?",
        },
    }
    beats.append((p108, b108))

    return beats


def build_beats_109_to_112() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 109-112 (Episode 4: The Eleven-Minute Echo & Eve of the Finale)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 109: Thu Dec 3, 2026 - 12:30 PM | Boston DPU Granite Corridor | "Noon Without Default"
    # EXPLICIT RESOLUTION: trg_open_denominator_compact DISSOLVES cleanly on-record under Hard Invariant #2!
    # EXCEPTION #1 SUPPRESSION: Bern's Zurich arrest warrant seals Zurich's outgoing server,
    # legally suppressing trg_bern_primary_ledger_oath via Exception #1 right before Friday noon!
    # =========================================================================
    p109 = (
        "Advancing three hours and fifteen minutes to 12:30 PM Thursday inside the sunlit Boston DPU granite "
        "corridor thirty minutes after Dorchester's sixty thousand winter heating rebates crossed noon without "
        "default under our certified open charter, I stand quietly beside Miriam and Tobias as Nora taps transmit "
        "on her complete unredacted public-interest opt-out replication audit and reads Montpelier's co-signed "
        "Rule Nine external doctoral accreditation letter aloud. Celebrating Nora's hard-won triumph cleanly "
        "without stealing a second of her spotlight, I turn sharp and still as Daniel Kowalski and Sarah Alvarez "
        "step off the brass elevator holding an urgent Bern consular cable."
    )
    s109 = "\n".join([
        "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - AFTERNOON",
        "",
        "Bright December noon sun crosses granite tiles. Nora shuts her laptop cleanly, raising her phone screen so Miriam, Rachel, Claire, and Konrad see Montpelier's stamped Rule Nine seal. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_nora_public_replication_audit",
            magnitude=100,
            changes={
                "ownership_possession": "npc_nora_published_open_access_replication_archive",
                "spatial_location": "public_econometrics_repository_and_dpu_docket",
                "functional_or_digital_state": "published_full_unredacted_public_interest_opt_out_replication_audit_covering_elm_city_beacon_grid_nebs_and_dorchester_79_4",
            },
            cause="Nora publishes her complete unredacted public-interest opt-out replication audit cleanly on the open record",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "explicitly_dissolved_under_hard_invariant_2_full_unredacted_public_interest_replication_audit_published",
            },
            cause="Nora formally publishes her full unredacted public-interest opt-out replication audit, explicitly fulfilling Hard Invariant #2",
        ),
        "",
        "NORA",
        "Twelve-thirty PM, sixty thousand Dorchester apartments are warm on clean code, and my full unredacted public-interest replication audit just posted live with Elm City Cohort A, Beacon Grid's step-three discontinuity, NEBS's fourteen thousand eight hundred dropouts, and Dorchester's seventy-nine-point-four percent benchmark side by side. Read this reply just stamped by Prof. Gert, Margaret Hollis, Amherst, and Basel's independent Econometrics Panel: my external doctoral accreditation committee is formally reconstituted under Rule Nine. Five years of work saved without signing one single gag clause, and my open-denominator compact stands fulfilled on the public record.",
        "",
        "Miriam wraps one brief warm arm around Nora's shoulders before the brass elevator chimes and Daniel Kowalski steps out pale and brisk beside Sarah Alvarez. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "cool_quiet_triumph -> luminous_unburdened_sovereignty",
                "social_relational": "doctoral_committee_formally_reconstituted_under_rule_9_via_gert_hollis_amherst_and_basel_panel",
            },
            cause="Nora's published unredacted audit restores her doctorate wholly on pure econometric merit",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_primary_ledger_oath",
            trigger_id="trg_bern_primary_ledger_oath",
            targets=["npc_annika_vogel"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "legally_suppressed_by_exception_1_swiss_article_80_diplomatic_seal_on_zurich_server_pending_deputy_arrest",
            },
            cause="Bern Prosecutor Dr. Lukas Meier seals Zurich's 2024 outgoing mail server under Article 80 during an active arrest warrant",
        ),
        "",
        "DANIEL KOWALSKI",
        "Congratulations, Nora, truly earned. Now brace yourselves, because Bern just threw a wall straight across Konrad's twenty-three-hour clock. One hour ago in Switzerland, Federal Prosecutor Dr. Lukas Meier executed an arrest warrant against Martin Lindqvist's Zurich administrative deputy for destroying export logs. Under Swiss Article Eighty mutual-legal-assistance law, Bern's federal court immediately slapped a twenty-four-hour diplomatic seal over Zurich's entire 2024 outgoing mail server.",
        "",
        "SARAH ALVAREZ",
        "Read what Dr. Annika Vogel's consular clerk just emailed Daniel under that Article Eighty seal: because Zurich's outgoing mail archive is frozen pending criminal arrest processing, Vogel's primary provenance verification stands legally suspended under her own Article Eighty exception while the Friday noon deadline stays untouched. Unless an independent non-Zurich mirror of September eighteenth, 2024 authenticates before noon tomorrow, Article Twelve's permanent European bar transmits automatically.",
        "",
        "TOBIAS",
        "Wait a second, Daniel, Sarah, stop and read the scope of Bern's warrant cleanly. Dr. Lukas Meier sealed Zurich's outgoing mail server because Lindqvist's Zurich deputy worked inside that office, NOT Basel's independent incoming archive under Beat Eighteen's co-funding ledger! Remember what Dr. Helene Keller told us on Tuesday afternoon: Dr. Heinrich Brunner's physical Basel mirror box unlocks from ninety-day audit indexing this exact afternoon at four-thirty our time. Get back to Sarah's Cambridge office and dial Basel right now before evening hits Switzerland.",
    ])

    b109 = {
        "turn_metadata": {
            "beat_id": 109,
            "scene_title": "Noon Without Default",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-12-03T12:30:00Z",
            "in_world_day_label": "Thursday, Dec 3, 2026, 12:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h 15m from Beat 108 (2026-12-03T09:15:00Z) to Thursday, Dec 3, 2026 at 12:30 PM UTC.",
            "why_cut_here": "Cuts on a classic HBO double beat: Nora publishes her full unredacted replication audit restoring her doctorate and explicitly expiring trg_open_denominator_compact under Hard Invariant #2 — immediately struck by Bern's Swiss Article 80 arrest-warrant seal suppressing trg_bern_primary_ledger_oath via Exception #1 less than 24 hours before Konrad's Friday noon lifetime-bar cliff!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora seals her doctoral recovery cleanly; Kowalski and Konrad must overcome Bern's unexpected Article 80 diplomatic seal on Zurich's server before Friday noon.",
                    "what_if_they_fail": "Article 12 permanent European research bar transmits against Konrad automatically at 12:01 PM Friday.",
                    "why_now": "Bern just arrested Lindqvist's Zurich deputy an hour ago, sealing Zurich's 2024 outgoing server with 23 hours 30 minutes left on Vogel's deadline.",
                },
                "value_charge_flip": "noon_relief: dorchester_and_nora_saved -> konrad_zurich_server_sealed_under_article_80",
                "active_opposition_and_clock": "23h 30m to Fri Dec 4 noon Bern Consulate Article 12 deadline; Basel incoming archive unlocking at 4:40 PM today; Fri 10:00 AM Suffolk Superior Court hearing.",
                "someone_behaves_badly": "null (an unintended, realistic institutional collision: Bern's own arrest of Lindqvist's deputy locks the very Zurich server Konrad needed!).",
            },
            "core_problem": "Dorchester's 60,000 homes and Nora's doctorate are saved on pure daylight craft — yet Bern's legitimate criminal arrest in Zurich accidentally triggers Exception #1 on trg_bern_primary_ledger_oath, locking Konrad's exculpatory Zurich outgoing server right before Friday noon.",
            "pressure_and_dilemma": "Only Basel's independent incoming archive (Beat 18's co-funding mirror!) sits outside Zurich's arrest seal — forcing a direct live collision between trg_bern_restitution_ledger and trg_bern_primary_ledger_oath this afternoon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "expired_explicitly",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "EXPLICITLY DISSOLVED ON-RECORD under Hard Invariant #2! Nora published her full unredacted public-interest opt-out replication audit and secured external Rule 9 doctoral reconstitution.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "LEGALLY SUPPRESSED VIA EXCEPTION #1! Bern's Article 80 arrest-warrant diplomatic seal freezes Zurich's 2024 outgoing server while leaving Friday noon's Article 12 clock ticking.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Now the sole European key outside Zurich's arrest seal! Basel's physical incoming 2024 mirror unlocks from 90-day audit indexing this afternoon.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Her full unredacted public-interest replication audit is published live and her external doctoral committee is formally reconstituted under Rule 9",
                        "Bern's Zurich arrest warrant just triggered an Article 80 diplomatic seal freezing Zurich's outgoing 2024 mail server",
                    ],
                    "falsely_believes": [
                        "Basel's incoming copy can simply be emailed over to Dr. Vogel once Dr. Keller unlocks the box this afternoon",
                    ],
                    "hides": [
                        "Overwhelming quiet joy at saving her five-year doctorate immediately pivoting into fierce loyalty for Konrad",
                    ],
                    "must_not_know": [
                        "That Dr. Vogel requires Dr. Heinrich Brunner's physically notarized Basel courier attestation to pierce an Article 80 seal",
                    ],
                    "nested_tom": [
                        "Nora believes Dr. Helene Keller will fight to the millimeter inside Swiss law to pull Beat 18's incoming mirror today",
                    ],
                },
                "npc_daniel_kowalski": {
                    "knows": [
                        "Bern's arrest of Lindqvist's Zurich deputy triggered an Article 80 seal suspending Vogel's Zurich server lookup under Exception #1",
                        "Tobias just spotted the exact jurisdictional carve-out: Basel's independent incoming archive sits outside Zurich's arrest warrant",
                    ],
                    "falsely_believes": [
                        "Elliot Marcus has gone quiet now that Chen resigned and Meridian withdrew",
                    ],
                    "hides": [
                        "Tight cold dread seeing how cleanly a lawful Swiss arrest warrant could accidentally destroy an innocent witness's defense",
                    ],
                    "must_not_know": [
                        "That Elliot Marcus just got a Friday 11:00 AM hostile consular rebuttal subpoena issued against Miriam Hale personally",
                    ],
                    "nested_tom": [
                        "Kowalski believes Dr. Helene Keller and retired Dr. Brunner are Konrad's last clean bridge before noon tomorrow",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Beat 18's Basel co-funding incoming mirror sits outside Zurich's criminal server seal and unlocks from 90-day audit indexing this afternoon",
                    ],
                    "falsely_believes": [
                        "Konrad's consular fight is purely documentary now",
                    ],
                    "hides": [
                        "Bright fierce loyalty refusing to celebrate Burlington or Dorchester until Konrad stands safe past Friday noon",
                    ],
                    "must_not_know": [
                        "That Elliot Marcus is serving Miriam Hale a hostile rebuttal subpoena at Sarah's office at 4:40 PM",
                    ],
                    "nested_tom": [
                        "Tobias believes Dr. Brunner will not hesitate one second to sign whatever notarized attestation Basel needs",
                    ],
                },
            },
            "cause_and_effect": "Dorchester crosses noon safely and Nora publishes her full unredacted audit (expiring trg_open_denominator_compact) -> Because of that, joy lasts thirty seconds before Bern's arrest of Lindqvist's Zurich deputy imposes an Article 80 seal (suppressing trg_bern_primary_ledger_oath via Exception #1), sending the entire team racing to dial Basel's independent Beat 18 incoming archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Weeps loudly and credits Konrad for saving her doctorate.",
                    "original_chosen_reaction": "Lists all four empirical datasets in her published unredacted audit in crisp sovereign pride, notes zero gag clauses signed, and marks her compact fulfilled cleanly on the public record.",
                    "new_light_reframe": "Completes Nora's 109-beat arc from performative status rival into sovereign scholar without stealing an ounce of her agency.",
                    "voice_fingerprint_check": "Razor econometric sovereignty ('Elm City Cohort A, Beacon Grid's step-three discontinuity, NEBS's fourteen thousand eight hundred dropouts', 'without signing one single gag clause').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep clean happiness for Nora untouched by the cold iron irony that Bern's own arrest of Lindqvist's deputy just sealed Zurich's outgoing server.",
                    "whole_life_pressure": "23 hours 30 minutes left until Friday noon's Article 12 permanent-bar transmission.",
                    "sensory_perceptions": {
                        "sight": "Bright noon winter light over granite; Kowalski's crisp consular cable stamped Article 80.",
                        "hearing": "Tobias immediately naming Beat 18's Basel incoming archive outside Zurich's seal.",
                        "touch_and_kinesthetics": "Warm brief squeeze of Miriam's hand beside his wrist.",
                        "smell": "Granite dust and crisp December air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 18's faculty parlor afternoon when Helene Keller laid Basel's 2021-2024 co-funding addendum onto walnut."],
                    "emotions": {"surface_emotion": "steady unshaken poise", "hidden_underlying_emotion": "fierce grateful joy for Nora paired with sharp focus on Basel's 4:40 PM archive unlock"},
                    "needs": ["Reach Sarah Alvarez's Cambridge office to dial Dr. Helene Keller and Dr. Heinrich Brunner the moment Basel's audit box unlocks"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact cleanly fulfilled; unburdened academic adulthood.",
                    "whole_life_pressure": "Amherst and Basel co-signers expect her formal doctoral transfer packet Monday.",
                    "sensory_perceptions": {
                        "sight": "Rule Nine accreditation confirmation glowing on her phone beside Kowalski's red-stamped Article 80 notice.",
                        "hearing": "Tobias pivoting straight toward Beat 18's Basel incoming archive.",
                        "touch_and_kinesthetics": "Warmth of Miriam's arm still lingering across her wool shoulder.",
                        "smell": "Cold December corridor air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 35 catching Zurich's 11-minute manifest shift — ready to verify every millisecond of Basel's incoming headers today."],
                    "emotions": {"surface_emotion": "radiant clear strength", "hidden_underlying_emotion": "fierce determination not to let a Swiss arrest technicality burn Konrad after everything he endured cleanly"},
                    "needs": ["Verify the cryptographic mail headers once Dr. Keller opens Basel's incoming archive at 4:40 PM"],
                    "intentions": "Ride straight to Cambridge with Konrad, Miriam, Tobias, and Kowalski.",
                    "internal_monologue": "My doctorate is alive on pure open numbers. Now let us pull Basel's incoming mirror and prove those eleven minutes once and for all.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal admiration for Tobias catching the Basel incoming-archive jurisdictional distinction in five seconds.",
                    "whole_life_pressure": "Must coordinate both Basel's overnight Swiss notarization and Vogel's consular clerk.",
                    "sensory_perceptions": {
                        "sight": "Article 80 seal stamped crimson across Vogel's consular cable.",
                        "hearing": "Tobias reminding the hallway that Basel's co-funded mirror is outside Zurich's warrant.",
                        "touch_and_kinesthetics": "Heavy briefcase swinging cleanly toward the elevator.",
                        "smell": "Old granite and paper.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beating a federal sealing order by pulling the exact twin record from an unsealed municipal counter-party."],
                    "emotions": {"surface_emotion": "brisk urgent focus", "hidden_underlying_emotion": "quiet renewed hope seeing Beat 18's co-funding mirror give them a real lawful exit"},
                    "needs": ["Dial Dr. Helene Keller at 4:40 PM when Basel's 90-day audit box unlocks"],
                    "intentions": "Lead everyone back to Sarah Alvarez's Cambridge suite immediately.",
                    "internal_monologue": "Zurich's outgoing server is under Article Eighty, not Basel's incoming co-funded mirror. Smart catch, Tobias.",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Dual-track trial vigilance juggling Claire's Friday 10:00 AM Suffolk countersuit and Konrad's Friday noon Consulate cliff.",
                    "whole_life_pressure": "Drafting Massachusetts anti-SLAPP counter-briefs against Halvorsen's defamation threat tonight.",
                    "sensory_perceptions": {
                        "sight": "Claire's quiet nod confirming Halvorsen's countersuit warning.",
                        "hearing": "Nora's unshaken poise celebrating Rule Nine for ten seconds before turning back to Konrad.",
                        "touch_and_kinesthetics": "Cold brass elevator rail under her fingertips.",
                        "smell": "Winter wool and crisp corridor air.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Handling two parallel high-stakes Friday hearings in the same morning back in 2021."],
                    "emotions": {"surface_emotion": "crisp unflappable readiness", "hidden_underlying_emotion": "steady protective resolve guarding Claire, Rachel, and Konrad across tomorrow's double gauntlet"},
                    "needs": ["Host the 4:40 PM Basel call in her Cambridge suite and prepare Friday 10:00 AM anti-SLAPP motions"],
                    "intentions": "Open her Cambridge conference room to the coalition immediately.",
                    "internal_monologue": "Dorchester is safe, Nora is accredited, and now tomorrow morning brings Suffolk at ten and the Swiss Consulate at eleven. One clean step at a time.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Season 1->2 institutional memory snapping Beat 18 straight onto Article 80's loophole.",
                    "whole_life_pressure": "Waiting to celebrate his Burlington clerkship cleanly once Friday noon clears.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm steady eyes meeting his with unspoken gratitude.",
                        "hearing": "Miriam already grabbing her winter scarf to head straight back across the river.",
                        "touch_and_kinesthetics": "Crisp wool lapel tightened against Boston chill.",
                        "smell": "Cold December street air drifting up from the lobby.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 18's faculty parlor table where Basel's co-funding trail first changed everything."],
                    "emotions": {"surface_emotion": "energized tactical clarity", "hidden_underlying_emotion": "deep proud belonging standing with friends who never abandon a flank"},
                    "needs": ["Connect Dr. Helene Keller and retired Dr. Heinrich Brunner by 4:40 PM in Cambridge"],
                    "intentions": "Hail cabs straight back to Sarah Alvarez's Cambridge office.",
                    "internal_monologue": "Zurich locked its outgoing vault, so we pull Basel's incoming mirror. Beat Eighteen comes back to save us one more time.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s109},
        "player_handoff": {
            "active_dilemma": "Dorchester's 60,000 homes crossed noon safely and Nora published her unredacted audit restoring her doctorate (dissolving trg_open_denominator_compact), yet Bern's Zurich arrest warrant imposed an Article 80 seal legally suppressing trg_bern_primary_ledger_oath via Exception #1 less than 24 hours before Konrad's lifetime-bar cliff.",
            "prompt": "Gathering inside Sarah Alvarez's Cambridge office at 4:40 PM as Basel's 90-day audit box finally unlocks and Dr. Helene Keller dials live beside retired Dr. Heinrich Brunner, how do you meet Live Trigger Collision #3 and the sudden server at Sarah's door?",
        },
    }
    beats.append((p109, b109))

    # =========================================================================
    # BEAT 110: Thu Dec 3, 2026 - 4:40 PM | Sarah Alvarez's Cambridge Office | "The Eleven-Minute Echo"
    # LIVE TRIGGER COLLISION #3: trg_bern_restitution_ledger (Keller) x trg_bern_primary_ledger_oath (Vogel, Exception #1)!
    # Distant Callbacks: Beat 18 (Basel co-funding incoming archive), Beat 35 (11-min Zurich relay drift),
    # Beat 58 (retired Dr. Heinrich Brunner)!
    # TWIST: Elliot Marcus serves Miriam Hale personally with a hostile Friday 11:00 AM Consulate subpoena!
    # =========================================================================
    p110 = (
        "Advancing four hours and ten minutes to 4:40 PM Thursday inside Sarah Alvarez's lamp-lit Cambridge office "
        "nineteen hours and twenty minutes before Dr. Annika Vogel's Friday noon Article Twelve deadline, I sit "
        "beside Miriam, Nora, Tobias, and Daniel Kowalski as Dr. Helene Keller opens her Basel bridge alongside "
        "retired Dr. Heinrich Brunner the instant Basel's Beat Eighteen co-funding mirror unlocks outside Zurich's "
        "Article Eighty arrest seal. Confirming aloud once more that Basel provides me zero financial support or "
        "sponsorship prior to October 2028, I listen still and intent as Dr. Brunner reads the uncropped three "
        "paragraphs of my September eighteenth, 2024 email straight off Basel's incoming hash, right before Sarah "
        "Alvarez's front clerk knocks holding a freshly stamped consular witness subpoena."
    )
    s110 = "\n".join([
        "INT. SARAH ALVAREZ CAMBRIDGE OFFICE - LATE AFTERNOON",
        "",
        "Dusk snow deepens outside brass lamps. Dr. Helene Keller's crisp Basel bridge opens beside retired Dr. Heinrich Brunner's gravelly Swiss voice. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "live_collision_unlocking_basel_incoming_beat_18_archive_outside_zurich_article_80_seal",
            },
            cause="Dr. Helene Keller fires trg_bern_restitution_ledger through Basel's independent incoming archive outside Zurich's arrest seal",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_uncropped_sep_18_email",
            magnitude=100,
            changes={
                "ownership_possession": "npc_helene_keller_and_npc_heinrich_brunner_basel_incoming_vault",
                "spatial_location": "basel_foundation_notarized_courier_dispatch",
                "functional_or_digital_state": "uncropped_three_paragraph_sep_18_2024_email_proving_konrad_quoted_lindqvist_rejected_pause_and_flagged_11_min_relay_drift",
            },
            cause="Basel's independent incoming mirror reveals all three paragraphs of Konrad's September 18, 2024 email outside Zurich's arrest seal",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "For Bern's open restitution record, reiterating strictly zero Basel funding or employment for Mr. Lindner prior to October 2028: Basel's independent Beat Eighteen incoming vault unlocked ten minutes ago outside Zurich's Article Eighty arrest warrant. Seated beside me is retired Dr. Heinrich Brunner holding the cryptographically hashed incoming original of September eighteenth, 2024, received at fourteen-hundred Central European Time, eleven full minutes before Zurich's tampered fourteen-eleven stamp.",
        "",
        "DR. HEINRICH BRUNNER (OVER SPEAKER)",
        "Good evening, Konrad; do not thank an old man for keeping clean records. Listen to all three paragraphs Martin Lindqvist's lawyers carved down to one. Paragraph one: 'Heinrich, attached is Martin's proposed two-step confirmation draft.' Paragraph two, inside quotation marks they erased: 'A two-step confirmation pause holds eighty-eight percent retention cleanly without raising visible complaint logs.' And paragraph three, in your own plain voice: 'I reject this pause completely as coercive opt-out friction, and note Zurich's outgoing mail relay just drifted eleven minutes fast on my send log.'",
        "Because Zurich's arrest seal still legally suspends Dr. Vogel's routine server check under Article Eighty, Helene and I just notarized this incoming Basel hash before a Swiss federal notary and placed the physical diplomatic pouch onto tonight's overnight Zurich-to-Boston courier flight, clearing Logan customs by nine-thirty AM tomorrow. Only my sworn notarized primary hash can pierce Dr. Vogel's Article Eighty exception before noon.",
        "",
        "A sharp knock hits Sarah Alvarez's frosted oak door. Sarah opens it cleanly, returning pale-jawed with a blue-bordered federal-consular subpoena addressed directly to Miriam Hale. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_miriam_rebuttal_subpoena",
            magnitude=75,
            changes={
                "ownership_possession": "elliot_marcus_served_hostile_consular_subpoena_on_npc_miriam",
                "spatial_location": "alvarez_cambridge_office_conference_desk",
                "functional_or_digital_state": "compulsory_friday_11am_swiss_consulate_rebuttal_subpoena_calling_miriam_hale_regarding_konrad_october_vermont_methods",
            },
            cause="David Chen's defense counsel Elliot Marcus subpoenas Miriam Hale personally as a hostile rebuttal witness for Friday 11:00 AM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "emotional": "radiant_grounded_triumph -> razor_calm_protective_steel",
                "knowledge_gained": "elliot_marcus_subpoenaed_her_as_hostile_rebuttal_witness_for_friday_11am_consulate_session",
            },
            cause="Miriam receives Elliot Marcus's hostile rebuttal subpoena cleanly without flinching",
        ),
        "",
        "SARAH ALVAREZ",
        "Elliot Marcus just played his dirtiest card ahead of eleven AM tomorrow. David Chen's federal lawyer issued a compulsory consular rebuttal subpoena personally naming Miriam Hale to testify under oath at eleven AM Friday about Konrad's October fifteenth behavioral parlor tests in Vermont, trying to paint a pattern of covert coercion before Dr. Brunner's overnight Basel pouch even clears Logan customs.",
        "",
        "Miriam lifts the blue-bordered subpoena calmly, setting one steady palm over Konrad's wrist on the oak table.",
        "",
        "MIRIAM",
        "Good. Let Elliot Marcus put me under oath at eleven o'clock tomorrow morning right in front of Dr. Annika Vogel. He thinks my October fifteenth Vermont notes are a weapon against Konrad? Wait until Dr. Vogel hears the whole unredacted truth straight from the woman who lived through both October fifteenth and seventy-nine-point-four percent in Dorchester. Take me back to the guesthouse, Konrad; tonight we rest clean and tomorrow morning we finish Season Two.",
    ])

    b110 = {
        "turn_metadata": {
            "beat_id": 110,
            "scene_title": "The Eleven-Minute Echo",
            "location_id": "loc_alvarez_cambridge_office",
            "in_world_timestamp": "2026-12-03T16:40:00Z",
            "in_world_day_label": "Thursday, Dec 3, 2026, 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 10 minutes",
            "calendar_check": "Advances monotonically +4h 10m from Beat 109 (2026-12-03T12:30:00Z) to Thursday, Dec 3, 2026 at 4:40 PM UTC.",
            "why_cut_here": "Cuts on the breathtaking Season 1->2 double reveal: Dr. Helene Keller fires trg_bern_restitution_ledger alongside retired Dr. Heinrich Brunner (Beats 18, 35, 58!) unlocking the uncropped three-paragraph September 18 email (14:00 CET vs Zurich's 14:11 shift!) on an overnight Logan courier flight to pierce Vogel's Exception #1 seal — right as Elliot Marcus strikes personally by subpoenaing Miriam Hale as a hostile rebuttal witness for Friday 11:00 AM!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keller and Brunner dispatch the notarized overnight Basel hash to clear Konrad before noon Friday; Elliot Marcus subpoenas Miriam Hale to ambush Konrad's character at 11:00 AM before the Logan courier pouch clears customs.",
                    "what_if_they_fail": "If Marcus smears Konrad at 11:00 AM or the overnight Logan courier pouch misses noon, Vogel's Article 12 lifetime European bar transmits at 12:01 PM.",
                    "why_now": "Basel's 90-day audit box just unlocked at 4:30 PM EST and Marcus just served Miriam's subpoena for 11:00 AM tomorrow.",
                },
                "value_charge_flip": "bern_consulate_defense: blocked_by_article_80 -> exculpatory_pouch_flying_overnight_while_miriam_subpoenaed",
                "active_opposition_and_clock": "Fri Dec 4 9:30 AM Logan customs clearance for Brunner's notarized Basel pouch; Fri 10:00 AM Suffolk Superior Court hearing; Fri 11:00 AM Swiss Consulate session with Miriam under subpoena; Fri 12:00 PM Article 12 cliff.",
                "someone_behaves_badly": "David Chen's federal criminal defense lawyer Elliot Marcus weaponizes a personal hostile consular subpoena against Miriam Hale hoping to exploit Beat 1-2's Vermont parlor notes before Brunner's Basel pouch arrives.",
            },
            "core_problem": "The exculpatory uncropped September 18 original exists cleanly in Basel's incoming archive, YET sits on an overnight transatlantic diplomatic pouch racing Boston winter snow while Elliot Marcus drags Miriam directly onto Friday's 11:00 AM witness chair.",
            "pressure_and_dilemma": "Everything across 110 beats — Beat 1's Montpelier coffee, Beat 18's Basel co-funding mirror, Beat 35's 11-minute relay shift, Beat 58's Dr. Brunner, and Dorchester's 79.4% — converges onto one Friday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "LIVE COLLISION #3: Fires cleanly through Basel's Beat 18 incoming vault outside Zurich's Article 80 arrest seal, dispatching Dr. Brunner's notarized overnight courier pouch while strictly honoring Hard Invariant #1 (zero Basel sponsorship for Konrad prior to Oct 2028)!",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "LIVE COLLISION #3: Remains legally suppressed via Exception #1 (Zurich Article 80 arrest seal) until Dr. Brunner's notarized Basel incoming hash clears Logan customs and lands on Dr. Vogel's consular table tomorrow morning!",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains suppressed via Exception #1 as Chen's lawyer Elliot Marcus subpoenas Miriam Hale personally for Friday 11:00 AM.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Basel's incoming Beat 18 vault holds the uncropped three-paragraph September 18, 2024 original received at 14:00 CET (11 minutes ahead of Zurich's 14:11 stamp)",
                        "She and Dr. Brunner notarized the primary hash and placed it on tonight's overnight Zurich-to-Boston diplomatic courier flight clearing Logan customs by 9:30 AM Friday",
                    ],
                    "falsely_believes": [
                        "Once Brunner's notarized pouch reaches Vogel by 11:00 AM Friday, the Consulate session will be purely documentary",
                    ],
                    "hides": [
                        "Austere fierce satisfaction watching Martin Lindqvist's eleven-minute clock trick finally boomerang cleanly from Basel's own incoming ledger",
                    ],
                    "must_not_know": [
                        "That Boston winter squalls overnight may tighten Logan customs clearance right up against 11:00 AM in Chunk 10",
                    ],
                    "nested_tom": [
                        "Keller believes Dr. Annika Vogel will respect Dr. Heinrich Brunner's notarized primary hash instantly once it pierces Exception #1",
                    ],
                },
                "npc_heinrich_brunner": {
                    "knows": [
                        "Konrad's uncropped paragraph three explicitly rejected Lindqvist's two-step pause as coercive and logged Zurich's 11-minute outgoing clock drift",
                        "His notarized Basel pouch flies overnight to Boston tonight",
                    ],
                    "falsely_believes": [
                        "Konrad may still feel bitter about paying two full years of Bern censure despite being innocent of Page 17",
                    ],
                    "hides": [
                        "Deep quiet fatherly pride hearing Konrad neither beg nor ask to shorten October 2028 by one single day",
                    ],
                    "must_not_know": [
                        "That Elliot Marcus just subpoenaed Miriam Hale to testify live at 11:00 AM tomorrow",
                    ],
                    "nested_tom": [
                        "Brunner believes Dr. Annika Vogel will recognize the unmistakable integrity of a man who flagged Zurich's clock drift in September 2024",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad's uncropped September 18 paragraph three completely exonerates him of inventing opt-out friction",
                        "Elliot Marcus just subpoenaed her personally for 11:00 AM Friday to attack Konrad's October 15 Vermont parlor notes",
                    ],
                    "falsely_believes": [
                        "Elliot Marcus has no idea how cleanly she already defeated Martin Lindqvist using those exact same Beat 1-2 pages in Beat 58",
                    ],
                    "hides": [
                        "Fierce fearless love ready to walk into that Consulate chair tomorrow and tell Dr. Annika Vogel the whole truth without blinking",
                    ],
                    "must_not_know": [
                        "That Halvorsen's attorneys just finished filing their retaliatory defamation countersuit against Claire and Rachel at Suffolk Superior Court",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad's first instinct tonight will be to feel guilty that his October parlor tricks dragged her under a federal subpoena — and she intends to strip that guilt away completely tonight",
                    ],
                },
            },
            "cause_and_effect": "Tobias identifies Basel's Beat 18 incoming archive outside Zurich's Article 80 arrest seal -> Because of that, Dr. Helene Keller fires trg_bern_restitution_ledger beside Dr. Heinrich Brunner, exposing Konrad's uncropped September 18 rejection and 11-minute relay note onto an overnight Logan courier pouch — right as Elliot Marcus escalates by subpoenaing Miriam Hale personally for 11:00 AM Friday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_heinrich_brunner",
                    "obvious_cliche_reaction": "Offers tearful apologies and promises to clear Konrad's October 2028 censure.",
                    "original_chosen_reaction": "Cuts through sentimentality ('do not thank an old man for keeping clean records'), reads all three uncropped paragraphs with surgical moral clarity, and places his notarized primary hash onto tonight's diplomatic flight.",
                    "new_light_reframe": "Honors Brunner's Season 1 Beat 58 gravitas and links Beats 18, 35, 58, and 110 into one unforgettable archival chain.",
                    "voice_fingerprint_check": "Gravelly alpine scholarly authority ('do not thank an old man for keeping clean records', 'inside quotation marks they erased', 'drifted eleven minutes fast').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Panics at being subpoenaed by a federal criminal defense lawyer.",
                    "original_chosen_reaction": "Says 'Good.' calmly and rests a steady palm over Konrad's wrist, welcoming the chance to tell Dr. Annika Vogel the complete arc from October 15 to 79.4% in Dorchester.",
                    "new_light_reframe": "Shows Miriam's total trigger-free adult sovereignty and protective equality.",
                    "voice_fingerprint_check": "Luminous fearless candor ('Good. Let Elliot Marcus put me under oath', 'both October fifteenth and seventy-nine-point-four percent in Dorchester').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective sting seeing his own Season 1 Beat 1 Vermont hubris used by Elliot Marcus to pull Miriam into a federal consular chair — immediately steadied by her warm palm on his wrist.",
                    "whole_life_pressure": "19 hours 20 minutes until Friday noon's Article 12 cutoff while Brunner's overnight Basel pouch flies through winter cloud toward Logan.",
                    "sensory_perceptions": {
                        "sight": "Blue-bordered consular subpoena resting calmly beneath Miriam's steady fingers on oak.",
                        "hearing": "Dr. Brunner's gravelly Swiss baritone clicking off the speakerphone after reading paragraph three.",
                        "touch_and_kinesthetics": "Warm steady pulse of Miriam's hand covering his wrist.",
                        "smell": "Old law briefs, winter wool, and faint brass-lamp heat.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 35 in Vermont and Beat 58 hearing Dr. Brunner speak from Basel — every honest record kept in 2024 arriving right on time."],
                    "emotions": {"surface_emotion": "grave protective stillness", "hidden_underlying_emotion": "fierce quiet guilt over Marcus dragging Miriam onto the stand tomorrow, met by deep humbled love at her utter fearlessness"},
                    "needs": ["Walk back to the Cambridge guesthouse with Miriam and meet tomorrow's triple Finale morning completely unarmored"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free fearless love reading Konrad's sudden protective guilt instantly.",
                    "whole_life_pressure": "Subpoenaed for 11:00 AM Friday at the Swiss Consulate in Cambridge.",
                    "sensory_perceptions": {
                        "sight": "Konrad's dark quiet eyes locking onto the blue subpoena border with unmistakable self-reproach.",
                        "hearing": "Sarah Alvarez reassuring Kowalski she will prep Miriam's factual timeline in ten minutes tomorrow morning.",
                        "touch_and_kinesthetics": "Warmth of Konrad's wrist firm beneath her steady fingers.",
                        "smell": "Warm wool and winter dusk.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 58 taking AARC's witness chair without blinking and breaking Martin Lindqvist's projection cleanly."],
                    "emotions": {"surface_emotion": "calm bright fearlessness", "hidden_underlying_emotion": "fierce tender determination to strip every ounce of guilty martyrdom off Konrad's shoulders tonight"},
                    "needs": ["Take Konrad back to their quiet Cambridge guesthouse room tonight so neither of them carries guilt into Friday"],
                    "intentions": "Walk Konrad home through the snow and hold him close without armor tonight.",
                    "internal_monologue": "He is already blaming himself for October fifteenth dragging my name onto Elliot Marcus's subpoena. Not tonight. Tonight I remind him cleanly who chose this room.",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Razor litigator disdain for Elliot Marcus trying a cheap character smear on an anthropology fellow.",
                    "whole_life_pressure": "10:00 AM Suffolk Superior Court (Claire & Rachel) followed immediately by 11:00 AM Swiss Consulate.",
                    "sensory_perceptions": {
                        "sight": "Miriam's completely unruffled chin lifting off the subpoena.",
                        "hearing": "Kowalski already calling Logan diplomatic customs brokers for 9:30 AM tomorrow.",
                        "touch_and_kinesthetics": "Cool oak desktop beneath her forearms.",
                        "smell": "Fresh printer ink and tea.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Watching a calm truthful witness dismantle a slick defense lawyer's character ambush in three minutes flat."],
                    "emotions": {"surface_emotion": "cool sharp poise", "hidden_underlying_emotion": "quiet glee imagining Elliot Marcus walking headfirst into Miriam Hale under oath tomorrow"},
                    "needs": ["Finalize Claire's anti-SLAPP brief tonight and coordinate Logan pouch pickup at 9:30 AM with Tobias"],
                    "intentions": "Send Konrad and Miriam home to rest cleanly while Tobias handles Logan logistics.",
                    "internal_monologue": "Elliot Marcus actually subpoenaed Miriam Hale thinking she will fold over October fifteenth. He has no idea who he just put on the stand.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s110},
        "player_handoff": {
            "active_dilemma": "Dr. Helene Keller and retired Dr. Heinrich Brunner unlocked Konrad's uncropped three-paragraph September 18 email (14:00 CET vs Zurich's 14:11 drift!) onto an overnight Logan diplomatic pouch racing Friday noon — right as Elliot Marcus personally subpoenaed Miriam Hale as a hostile rebuttal witness for 11:00 AM.",
            "prompt": "Back inside the warm snow-lit Cambridge guesthouse room at 9:45 PM on the quiet eve of Season 2's Friday Finale, how do you drop guilty self-reproach over Elliot Marcus's subpoena cleanly beside Konrad's monograph notebook and meet Miriam in unhurried adult warmth?",
        },
    }
    beats.append((p110, b110))

    # =========================================================================
    # BEAT 111: Thu Dec 3, 2026 - 9:45 PM | Cambridge Guesthouse Room | "The Eve of Bern"
    # EARNED CONSENSUAL ADULT INTIMACY SEQUENCE #2 (50% non-graphic soft-erotic literary prose).
    # Distant Callbacks: Beat 16's creased index card & Beat 64's unaffiliated monograph notebook!
    # =========================================================================
    p111 = (
        "Advancing five hours and five minutes to 9:45 PM Thursday inside our quiet Cambridge guesthouse room as "
        "soft winter snow settles against the brick dormer fourteen hours before Friday's twin Suffolk and Swiss "
        "Consulate hearings, I set my unaffiliated monograph notebook beside Beat Sixteen's creased white index "
        "card and look straight at Miriam without letting guilty martyrdom pull me one inch back from her. Telling "
        "her softly that I will never apologize cheaply for who I was on October fifteenth yet refuse to let Elliot "
        "Marcus's blue subpoena turn our last quiet night before noon into grim penance, I reach out warmly when "
        "she sets the subpoena face-down across the cedar chest and steps straight into my arms."
    )
    s111 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Snow gathers on the dormer sill. Miriam flips the blue subpoena face-down beside Konrad's monograph notebook and Beat Sixteen's card. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "soft_gold_lamp_glow_against_quiet_eve_of_finale_snowfall",
                "atmosphere": "deep_unhurried_adult_belonging_before_friday_finale",
            },
            cause="Konrad and Miriam meet the eve of Season 2's Finale completely unarmored with zero guilt or distance",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "razor_calm_protective_steel -> deep_unhurried_chosen_desire",
                "physiological": "warm_flushed_calm_and_close_breath_under_amber_lamplight",
            },
            cause="Miriam meets Konrad's honesty with complete trigger-free warmth and unhurried physical closeness",
        ),
        "",
        "MIRIAM",
        "Look at page one of your monograph notebook lying right beside that silly blue subpoena, Konrad: 'On Social Gravity and Unrigged Choice.' Sixty thousand Dorchester households stayed warm tonight at seventy-nine-point-four percent without a single hidden friction click, Nora kept her doctorate cleanly without signing a gag, and Heinrich Brunner's overnight pouch is already crossing the Atlantic while you kept every single Swiss rule unbroken.",
        "So do not dare carry one ounce of grim penance over Elliot Marcus pulling my name for eleven o'clock tomorrow. I chose October fifteenth with my eyes wide open, I chose the ridge overlook with zero compacts left between us, and I am choosing right here tonight.",
        "",
        "She slides warm hands up his sweater lapels, lifting her mouth cleanly to meet his in a slow kiss. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "grave_protective_stillness -> deeply_present_unarmored_warmth",
            },
            cause="Konrad lets go of guilty self-reproach completely and meets Miriam in equal, unhurried intimacy",
        ),
        "",
        "MIRIAM",
        "Yes... hold me right against you like that, letting your mouth linger warm across my lips before you trace slowly down my throat onto the curve of my collarbone. Slip that dark wool sweater off cleanly and press your warm palms along the hollow of my back as we sink together onto the quilt.",
        "Mmm... feel how slow and clear your breath turns when you stop rehearsing Dr. Annika Vogel's questions in the dark? Kiss me along my jaw and neck, Konrad, slow and unhurried, my fingers warm along your shoulders while winter snow hushes every street outside Cambridge.",
        "",
        "Wool and cotton fold across the cedar chest as golden lamplight warms their closeness.",
        "",
        "MIRIAM",
        "Stay completely present with me right here, skin warm against skin, breath steady beside my ear with zero armor and zero scores kept anywhere on earth. Feel how completely we belong to this quiet room when neither of us guards a single flank. Tomorrow morning at seven-thirty we brew dark Sumatran coffee, stand beside Claire and Sarah at ten, walk into the Swiss Consulate at eleven with heads high, and watch Brunner's uncropped truth clear noon. Tonight just hold me close, kiss me slow and deep, and let the warmth belong wholly to us.",
    ])

    b111 = {
        "turn_metadata": {
            "beat_id": 111,
            "scene_title": "The Eve of Bern",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-12-03T21:45:00Z",
            "in_world_day_label": "Thursday, Dec 3, 2026, 9:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h 5m from Beat 110 (2026-12-03T16:40:00Z) to Thursday, Dec 3, 2026 at 9:45 PM UTC.",
            "why_cut_here": "Cuts cleanly at the warm sensual apex of Consensual Adult Intimacy Sequence #2 (50% non-graphic soft-erotic literary prose, zero triggers on Miriam, zero rolling tics) setting up Beat 112's crisp +9h 45m HBO fade-to-black into Friday dawn's Season 2 Finale cliffhanger!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad to drop guilty martyrdom over Elliot Marcus's subpoena and share unguarded adult belonging before Friday's triple climax; Konrad wants to meet her wholly present without hiding behind penance.",
                    "what_if_they_fail": "Old guilt creates cold emotional distance on the exact eve of Season 2's decisive Friday hearings.",
                    "why_now": "9:45 PM Thursday — last quiet night before 10:00 AM Suffolk Superior Court, 11:00 AM Swiss Consulate, and 12:00 PM Bern Article 12 deadline.",
                },
                "value_charge_flip": "pre_finale_tension: guilty_self_reproach -> wholly_chosen_mutual_belonging",
                "active_opposition_and_clock": "Quiet snowy breath 14 hours before Friday's triple Finale convergence (Logan customs 9:30 AM, Suffolk 10:00 AM, Swiss Consulate 11:00 AM, Bern noon).",
                "someone_behaves_badly": "null (earned thematic contrast breath showing authentic love and craft triumphing over cold control).",
            },
            "core_problem": "Elliot Marcus's personal subpoena against Miriam threatens to pull Konrad back into solitary guilt over his Season 1 hubris right on the eve of the Season 2 Finale.",
            "pressure_and_dilemma": "Tomorrow brings simultaneous decisive reckonings for Claire, Rachel, Konrad, Miriam, David Chen, and Bern's 90-day restitution audit; tonight proves why unrigged choice was worth every cost.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Dr. Brunner's notarized Basel diplomatic pouch is currently airborne over the Atlantic toward Logan Airport; zero triggers on Miriam Hale.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Remains suppressed under Exception #1 (Zurich Article 80 seal) until Brunner's notarized Basel incoming hash lands tomorrow morning.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1 ahead of Friday's Consulate & federal allocution.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Dorchester crossed noon safely at 79.4%, Nora restored her doctorate, and Brunner's uncropped September 18 pouch is crossing the Atlantic",
                        "She testifies at 11:00 AM tomorrow under Elliot Marcus's rebuttal subpoena with zero fear and zero active triggers",
                    ],
                    "falsely_believes": [
                        "Logan customs clearance at 9:30 AM tomorrow will be routine despite overnight Boston snow",
                    ],
                    "hides": [
                        "Deep luminous peace knowing Konrad finally lets himself be loved as an equal",
                    ],
                    "must_not_know": [
                        "That overnight coastal snow squalls will slow Logan's diplomatic customs lane tomorrow morning AND Halvorsen just filed his defamation countersuit formally at Suffolk Superior Court",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad's unaffiliated monograph already captures the truest version of both their journeys",
                    ],
                },
            },
            "cause_and_effect": "Elliot Marcus serves Miriam a hostile Friday subpoena in Beat 110 -> Because of that, Miriam flips the subpoena face-down beside Konrad's monograph notebook and Beat 16's card, dissolving his protective guilt into unhurried adult intimacy before Friday's dawn Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Reassures him with generic romance tropes disconnected from their concrete shared history.",
                    "original_chosen_reaction": "Anchors their physical closeness directly to page one of his monograph ('On Social Gravity and Unrigged Choice'), Dorchester's 79.4%, and Beat 16's ridge overlook before inviting unhurried warmth.",
                    "new_light_reframe": "Unites Season 1 and Season 2's thematic soul organically inside an intimate HBO scene without ever lecturing.",
                    "voice_fingerprint_check": "Grounded luminous warmth ('that silly blue subpoena', 'On Social Gravity and Unrigged Choice', 'chose the ridge overlook with zero compacts left between us').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete stillness and earned belonging; every trace of October's covert control mindset replaced by honest reciprocal presence.",
                    "whole_life_pressure": "Tomorrow morning brings 10:00 AM Suffolk Superior Court and 11:00 AM Swiss Consulate.",
                    "sensory_perceptions": {
                        "sight": "Golden lamp glow across Miriam's warm face and his open monograph notebook on the cedar chest.",
                        "hearing": "Soft hush of snow on brick eaves and Miriam's unhurried whisper beside his lips.",
                        "touch_and_kinesthetics": "Warmth of her hands gliding across his shoulders and ribs against soft quilt cotton.",
                        "smell": "Warm wool, cedar, and crisp winter night.",
                        "taste": "Warm lingering kiss.",
                    },
                    "triggered_memories": ["Beat 16 on the sunlit ridge overlook realizing unrigged belonging beats every calculated edge he ever invented."],
                    "emotions": {"surface_emotion": "deep unarmored warmth", "hidden_underlying_emotion": "quiet transcendent gratitude knowing whatever Friday noon brings, they meet it wholly free"},
                    "needs": ["Rest wholly close beside Miriam before Friday's decisive Finale dawn"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free loving confidence and quiet sensual grace.",
                    "whole_life_pressure": "7:30 AM Friday morning rally with Tobias, Claire, Nora, and Kowalski before 10:00 AM Suffolk and 11:00 AM Consulate.",
                    "sensory_perceptions": {
                        "sight": "Konrad's dark steady gaze completely free of cold penance under amber lamplight.",
                        "hearing": "Steady slow breath warming the hollow of her collarbone.",
                        "touch_and_kinesthetics": "Warmth of his palms settling smoothly along her waist and spine.",
                        "smell": "Cedar chest, wool, and winter snow.",
                        "taste": "Warm kiss.",
                    },
                    "triggered_memories": ["Beat 61's first quiet night after Season 1's storm knowing this man never slips back into parlor masks."],
                    "emotions": {"surface_emotion": "deep tender closeness", "hidden_underlying_emotion": "bright fearless certainty ahead of facing Elliot Marcus under oath tomorrow"},
                    "needs": ["Hold Konrad completely in quiet warmth until Friday morning breaks"],
                    "intentions": "Stay wrapped close beside him through the snowy Cambridge night.",
                    "internal_monologue": "Tomorrow at eleven I look Dr. Annika Vogel straight in the eye and tell her the whole truth. Tonight there is no Bern, no Marcus, only warm skin and unhurried breath.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Alert litigator vigilance tracking three overnight clocks ahead of 7:30 AM Cambridge briefing.",
                    "whole_life_pressure": "Monitoring Logan Airport winter weather delays on the Zurich overnight courier flight while reading Halvorsen's fresh Suffolk defamation filing.",
                    "sensory_perceptions": {
                        "sight": "Yellow coastal snow squall advisory flashing beside Zurich Flight LX-052's arrival tracker AND Halvorsen's stamped Suffolk defamation counterclaim.",
                        "hearing": "Wind rattling his Cambridge boardinghouse windowpane.",
                        "touch_and_kinesthetics": "Cold phone glass bright against his thumb.",
                        "smell": "Stale tea and rain-wet wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 52 the snowy Friday night before Season 1's Saturday finale when every single clock tightened simultaneously."],
                    "emotions": {"surface_emotion": "braced sharp alertness", "hidden_underlying_emotion": "fierce quiet resolve ready to sprint Logan customs himself at 9:30 AM tomorrow"},
                    "needs": ["Meet Konrad, Miriam, Claire, Nora, and Daniel Kowalski at 7:30 AM sharp to split tomorrow's triple Finale front cleanly"],
                    "intentions": "Pack the Suffolk anti-SLAPP copies and Logan diplomatic courier release form before grabbing four hours of sleep.",
                    "internal_monologue": "Flight LX-052 is pushed forty minutes by snow squalls, Halvorsen just filed his retaliatory defamation countersuit against Claire and Rachel, and Elliot Marcus subpoenaed Miriam for eleven. Tomorrow morning is Season Two's endgame.",
                    "offscreen_activity": "Tobias tracks coastal snow squalls delaying Zurich diplomatic Flight LX-052 by forty minutes while pulling Grant Halvorsen's freshly filed Suffolk defamation countersuit naming Claire Hargrove and Rachel Solis.",
                },
            ],
        },
        "screenplay_beat": {"script": s111},
        "player_handoff": {
            "active_dilemma": "After warm unarmored adult closeness on the quiet eve of Season 2's Finale, overnight coastal snow squalls tighten Friday's clocks across Logan Airport, Suffolk Superior Court, and the Swiss Consulate.",
            "prompt": "Cutting across a nine-hour-and-forty-five-minute crisp HBO fade-to-black into icy pale Friday dawn at 7:30 AM inside the Cambridge guesthouse parlor as dark Sumatran coffee brews and Tobias, Claire Hargrove, Nora, and Daniel Kowalski arrive locking in the three irreversible clocks of Season 2's Finale, how do you step straight onto the threshold of Chunk 10?",
        },
    }
    beats.append((p111, b111))

    # =========================================================================
    # BEAT 112: Fri Dec 4, 2026 - 7:30 AM | Cambridge Guesthouse Parlor | "The Final Morning"
    # CRISP HBO FADE-TO-BLACK (+9h 45m) -> SEASON 2 ACT III CLIFFHANGER!
    # Locks in all three irreversible clocks for Season 2 Finale (Chunk 10, Beats 113-128)!
    # =========================================================================
    p112 = (
        "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into bright snow-lit "
        "Friday dawn at 7:30 AM, December fourth inside the Cambridge guesthouse parlor, I pour fresh Beat One dark "
        "Sumatran coffee beside Miriam in her crisp winter wool coat and open the parlor door immediately as "
        "Tobias, Claire Hargrove, Nora, and Daniel Kowalski step in shaking fresh coastal snow off their shoulders. "
        "Absorbing all three irreversible Friday morning clocks without blinking, from Suffolk Superior Court at ten "
        "to Dr. Annika Vogel's Swiss Consulate showdown with Elliot Marcus and Miriam under subpoena at eleven and "
        "Dr. Heinrich Brunner's weather-delayed Basel diplomatic pouch racing Logan customs before noon, I pick "
        "up my October twenty-first Bern censure folder beside Beat Sixteen's creased card and tell them quietly "
        "that every permanent cost has already been paid, so today we finish in full daylight."
    )
    s112 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Sharp Friday snow glare crosses red brick rooftops. Tobias lays a flight-delay print and a blue Suffolk countersuit beside dark Sumatran coffee as Claire, Nora, Daniel Kowalski, Miriam, and Konrad gather cleanly around the oak parlor table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=50,
            changes={
                "lighting": "brilliant_cold_friday_dec_4_snow_dawn_across_parlor_oak",
                "atmosphere": "taut_irreversible_season_2_finale_eve_convergence",
            },
            cause="Crisp HBO fade-to-black cuts straight into Friday Dec 4 dawn launching Season 2's triple Finale gauntlet",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_halvorsen_defamation_countersuit",
            magnitude=75,
            changes={
                "ownership_possession": "halvorsen_counsel_filed_suffolk_superior_court_overnight",
                "spatial_location": "cambridge_guesthouse_parlor_table",
                "functional_or_digital_state": "retaliatory_defamation_countersuit_naming_claire_hargrove_and_rachel_solis_heard_10am_friday",
            },
            cause="Grant Halvorsen escalates overnight with a retaliatory defamation countersuit naming Claire and Rachel ahead of 10:00 AM Suffolk Superior Court",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_present_unarmored_warmth -> austere_luminous_finale_readiness",
                "knowledge_gained": "zurich_pouch_flight_lx_052_delayed_40_min_to_1010am_logan_while_halvorsen_sued_claire_and_rachel_and_vogel_opens_11am",
            },
            cause="Konrad locks onto Friday's three simultaneous Season 2 Finale clocks completely unarmored and unafraid",
        ),
        "",
        "TOBIAS",
        "Good morning, everyone, and drink that dark Sumatran fast because Friday just compressed into one single two-hour gauntlet. Clock one, ten AM at Suffolk Superior Court: Grant Halvorsen's Boston firm filed their retaliatory defamation countersuit overnight naming both Claire Hargrove and Rachel Solis, trying to turn Sarah Alvarez's bank-freeze vacation hearing into mutual financial ruin.",
        "Clock two, Logan Airport diplomatic customs: overnight coastal snow squalls pushed Zurich Flight LX-052 back forty minutes. Dr. Heinrich Brunner's notarized Basel diplomatic pouch carrying Konrad's uncropped September eighteenth original now touches down at ten-ten AM instead of nine-thirty, which leaves me less than fifty minutes to clear federal customs and sprint the Callahan Tunnel back to Kendall Square before Dr. Annika Vogel's noon cutoff.",
        "",
        "Claire buttons her wool coat smoothly, eyes bright with fearless former-AG steel. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "luminous_austere_pride -> cool_combative_finale_command",
                "knowledge_gained": "halvorsen_formally_filed_retaliatory_defamation_countersuit_naming_her_and_rachel_for_10am",
            },
            cause="Claire gears up to crush Halvorsen's retaliatory countersuit beside Sarah Alvarez at 10:00 AM",
        ),
        "",
        "CLAIRE HARGROVE",
        "Halvorsen just gave Sarah Alvarez an open-and-shut Massachusetts anti-SLAPP fee-shifting kill at ten AM, and Rachel is riding right beside me so nobody thinks a whistleblower stands alone in Boston. Nora is already linked to Dr. Helene Keller's Basel bridge for twelve noon when Bern closes its ninety-day restitution audit cleanly.",
        "",
        "DANIEL KOWALSKI",
        "Which leaves clock three at eleven AM sharp inside the Swiss Consulate General: Dr. Annika Vogel presiding, David Chen and Elliot Marcus pushing for an Article Twelve permanent European bar before Bern's federal allocution, Miriam Hale stepping onto the rebuttal witness chair under hostile subpoena, and Dr. Brunner's physical Basel hash racing Boston snow to pierce Article Eighty before twelve-zero-one.",
        "",
        "NORA",
        "Sixty thousand Dorchester homes stayed warm all night at seventy-nine-point-four percent, my external doctoral panel stands signed in Montpelier, and Dr. Helene Keller is waiting live in Basel to close Bern's ledger at noon. Tobias, take my winter car to Logan customs; do not miss that pouch.",
        "",
        "MIRIAM",
        "Check your coat pocket once, Konrad: October twenty-first censure order on the left, Beat Sixteen's creased card on the right, and zero hidden levers left anywhere in our lives. Suffolk at ten, the Swiss Consulate at eleven, Bern's final bell at noon. Open the front door and let us finish this cleanly in full daylight.",
    ])

    b112 = {
        "turn_metadata": {
            "beat_id": 112,
            "scene_title": "The Final Morning",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-12-04T07:30:00Z",
            "in_world_day_label": "Friday, Dec 4, 2026, 7:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m via crisp HBO fade-to-black from Beat 111 (2026-12-03T21:45:00Z) to Friday, Dec 4, 2026 at 7:30 AM UTC.",
            "why_cut_here": "Cuts on the definitive Season 2 Act III Cliffhanger launching Season 2 Finale (Chunk 10, Beats 113-128): all three irreversible Friday Dec 4 clocks lock cleanly into a single two-hour gauntlet — 10:00 AM Suffolk Superior Court (Claire & Rachel vs Halvorsen's bank freeze & retaliatory defamation countersuit), 10:10 AM Logan diplomatic customs sprint (Tobias racing Brunner's snow-delayed notarized Basel pouch through Boston traffic), and 11:00 AM–12:00 PM Swiss Consulate General (Dr. Annika Vogel, Elliot Marcus, David Chen, Miriam under hostile subpoena, and Bern's final 90-day restitution & Article 12 reckoning).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition must split cleanly to defeat Halvorsen's 10:00 AM Suffolk countersuit, clear Brunner's delayed Basel pouch through Logan customs before 12:00 PM, and survive Elliot Marcus's 11:00 AM hostile Consulate interrogation of Miriam before Dr. Annika Vogel transmits an Article 12 lifetime bar.",
                    "what_if_they_fail": "Halvorsen drains Claire and Rachel financially, Konrad suffers a permanent lifetime European research bar at 12:01 PM, and Chen/Lindqvist muddy Bern's final restitution close.",
                    "why_now": "7:30 AM Friday, December 4 — 2.5 hours to Suffolk Superior Court, 2h 40m to Logan touchdown, 3.5 hours to Swiss Consulate, 4.5 hours to Bern's noon cutoff.",
                },
                "value_charge_flip": "season_2_arc: act_3_civic_victory_in_dorchester -> locked_triple_clock_season_2_finale_gauntlet",
                "active_opposition_and_clock": "10:00 AM Suffolk Superior Court (Halvorsen bank freeze + defamation countersuit); 10:10 AM Logan Flight LX-052 snow-delayed diplomatic pouch; 11:00 AM Swiss Consulate (Dr. Vogel, Elliot Marcus, David Chen, Miriam subpoena); 12:00 PM Bern Article 12 & 90-day restitution close.",
                "someone_behaves_badly": "Grant Halvorsen files an overnight retaliatory defamation countersuit targeting both Claire Hargrove and whistleblower Rachel Solis right before 10:00 AM court.",
            },
            "core_problem": "After winning Dorchester's 60,000 winter homes and restoring Nora's doctorate purely through honest craft, Season 2's final morning compresses personal solvency, whistleblower protection, European scholarly survival, and transatlantic criminal accountability into one unforgiving two-hour storm.",
            "pressure_and_dilemma": "Entering Chunk 10 (Beats 113-128: Season 2 Finale), Konrad must walk into Dr. Annika Vogel's 11:00 AM chamber honoring every permanent Season 1 cost (2-year Oct 2028 censure untouched) while watching Miriam face Elliot Marcus under oath and trusting Tobias to beat Boston winter traffic from Logan before 12:00 PM!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active & poised for Season 2 Finale close at 12:00 PM Friday as Basel's 90-day restitution audit closes publicly on the open international record (honoring Hard Invariant #1: zero Basel funding/sponsorship for Konrad before Oct 2028).",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Legally suppressed via Exception #1 (Zurich Article 80 arrest seal) until Tobias sprints Dr. Brunner's snow-delayed notarized Basel diplomatic pouch from Logan customs onto Dr. Vogel's consular table before 12:00 PM in Chunk 10!",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains suppressed via Exception #1 (Fifth Amendment criminal proffer) entering Friday's Consulate & federal allocution finale in Chunk 10.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Zurich diplomatic Flight LX-052 carrying Dr. Brunner's notarized Basel hash is snow-delayed 40 minutes to 10:10 AM at Logan",
                        "Halvorsen filed his retaliatory defamation countersuit overnight naming Claire and Rachel for 10:00 AM Suffolk",
                    ],
                    "falsely_believes": [
                        "Once Flight LX-052 lands at 10:10 AM, Logan diplomatic customs clearance will take under fifteen minutes",
                    ],
                    "hides": [
                        "Fierce quiet adrenaline thrilled to run the decisive Boston customs sprint for Konrad",
                    ],
                    "must_not_know": [
                        "What last-minute customs or traffic obstacle awaits between Logan Terminal E and Kendall Square in Chunk 10",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam will hold Dr. Vogel's courtroom steady long enough for him to burst through the Consulate doors before noon",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "Halvorsen filed an overnight retaliatory defamation countersuit naming both her and Rachel Solis ahead of 10:00 AM Suffolk",
                        "Dorchester's 60,000 homes stayed warm all night at 79.4% cleanly",
                    ],
                    "falsely_believes": [
                        "Halvorsen himself will not appear physically in Boston before federal arraignment",
                    ],
                    "hides": [
                        "Pure electric combative clarity thrilled to crush a retaliatory countersuit under Massachusetts anti-SLAPP law beside Sarah Alvarez",
                    ],
                    "must_not_know": [
                        "What unexpected settlement or federal plea news awaits in Suffolk Superior Court at 10:00 AM in Chunk 10",
                    ],
                    "nested_tom": [
                        "Claire believes Rachel Solis finally knows nobody in this city is ever throwing her under a bus again",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "She takes the Swiss Consulate rebuttal chair at 11:00 AM under Elliot Marcus's hostile subpoena while Tobias sprints Brunner's snow-delayed pouch from Logan",
                        "Konrad holds Beat 16's creased card and his October 21 censure order with zero remaining illusions or hidden levers",
                    ],
                    "falsely_believes": [
                        "Elliot Marcus will only question her on Beat 1-2's Montpelier coffee and journal pages",
                    ],
                    "hides": [
                        "Radiant unshakeable love and calm courage stepping onto the threshold of Season 2's Finale beside Konrad",
                    ],
                    "must_not_know": [
                        "What exact surprise rebuttal question David Chen whispered to Elliot Marcus overnight for Chunk 10",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad's complete unshielded candor will outlast every corporate and academic maneuver left on the board today",
                    ],
                },
            },
            "cause_and_effect": "Overnight coastal snow delays Brunner's notarized Basel pouch to 10:10 AM while Halvorsen files a retaliatory defamation countersuit -> Because of that, Friday morning locks all three Season 2 Finale clocks (10:00 AM Suffolk, 10:10 AM Logan customs sprint, 11:00 AM–12:00 PM Swiss Consulate & Bern restitution close) into Chunk 10's decisive endgame.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a breathless melodramatic rallying speech about defeating evil.",
                    "original_chosen_reaction": "Checks Konrad's two coat pockets quietly — October 21 censure order on the left, Beat 16's creased card on the right — names the three exact morning clocks, and says simply: 'Open the front door and let us finish this cleanly in full daylight.'",
                    "new_light_reframe": "Delivers an iconic, unsentimental prestige-TV Finale-eve button tying Beats 1, 16, 39, and 112 together in one breath.",
                    "voice_fingerprint_check": "Luminous crisp grounding ('October twenty-first censure order on the left, Beat Sixteen's creased card on the right', 'zero hidden levers left anywhere in our lives').",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Panics about the fresh defamation countersuit ruining her.",
                    "original_chosen_reaction": "Buttons her coat cleanly, calls it 'an open-and-shut Massachusetts anti-SLAPP fee-shifting kill at ten AM', and makes sure Rachel rides right beside her.",
                    "new_light_reframe": "Completes Claire's Season 2 evolution from corporate counsel into fierce public-interest protector.",
                    "voice_fingerprint_check": "Crisp former-AG combativeness ('open-and-shut Massachusetts anti-SLAPP fee-shifting kill', 'nobody thinks a whistleblower stands alone in Boston').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear austere serenity standing on the threshold of Season 2's Finale: zero parlor tricks, zero fear, total accountability.",
                    "whole_life_pressure": "Three hours and thirty minutes to Dr. Annika Vogel's 11:00 AM Swiss Consulate showdown; four hours and thirty minutes to Article 12 noon cutoff.",
                    "sensory_perceptions": {
                        "sight": "Brilliant Friday snow glare across brick rooftops; Beat 16's creased card tucked right over his ribs beside his October 21 Bern censure order.",
                        "hearing": "Miriam's steady warm voice telling him to open the front door.",
                        "touch_and_kinesthetics": "Warm brass parlor doorknob cool-to-warm in his grip.",
                        "smell": "Fresh coarse-ground dark Sumatran coffee and crisp December snow.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Beat 52 on the eve of Season 1's Saturday finale — marveling at how much real honest belonging fills this room compared to October."],
                    "emotions": {"surface_emotion": "austere luminous calm", "hidden_underlying_emotion": "deep quiet pride looking around a parlor of equals who saved sixty thousand winter homes cleanly"},
                    "needs": ["Step straight into Season 2's Finale (Chunk 10, Beats 113-128) facing 10:00 AM Suffolk, 11:00 AM Swiss Consulate, and 12:00 PM Bern's final bell"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Razor calm urgency ready to sprint Logan diplomatic customs cleanly.",
                    "whole_life_pressure": "Less than fifty minutes between Flight LX-052's 10:10 AM snow-delayed landing and Kendall Square.",
                    "sensory_perceptions": {
                        "sight": "Nora tossing him her car keys cleanly across the oak table.",
                        "hearing": "Claire outlining her 10:00 AM anti-SLAPP offensive.",
                        "touch_and_kinesthetics": "Cold steel car key closing tight inside his gloved palm.",
                        "smell": "Dark Sumatran coffee and cold wool.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Running through Vermont sleet in Beat 54 knowing timing wins cases."],
                    "emotions": {"surface_emotion": "brisk focused grit", "hidden_underlying_emotion": "fierce loving loyalty vowing not to let Boston snow cost Konrad his European future"},
                    "needs": ["Reach Logan Terminal E diplomatic customs before 10:10 AM and sprint Dr. Brunner's notarized Basel pouch to Kendall Square before noon"],
                    "intentions": "Head straight out to Nora's car and stage at Logan early.",
                    "internal_monologue": "Ten-ten touchdown, diplomatic customs, Callahan Tunnel, Kendall Square before noon. I am not dropping this pouch.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unburdened former-AG combativeness after fulfilling trg_winter_heat_compact yesterday.",
                    "whole_life_pressure": "10:00 AM Suffolk Superior Court against Halvorsen's bank freeze AND overnight defamation countersuit.",
                    "sensory_perceptions": {
                        "sight": "Fresh snow glittering off Cambridge roofs; Sarah Alvarez waiting downtown beside Rachel.",
                        "hearing": "Kowalski ticking off 11:00 AM Consulate logistics calmly.",
                        "touch_and_kinesthetics": "Heavy leather litigation satchel balanced firm on her shoulder.",
                        "smell": "Dark coffee and winter air.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Standing on the Suffolk Superior Court steps six years ago before her proudest public-interest victory."],
                    "emotions": {"surface_emotion": "cool fearless readiness", "hidden_underlying_emotion": "deep quiet joy realizing she finally stands on wholly clean ground"},
                    "needs": ["Vacate her bank freeze and crush Halvorsen's retaliatory defamation countersuit under Massachusetts anti-SLAPP law at 10:00 AM"],
                    "intentions": "Head straight downtown with Sarah Alvarez and Rachel Solis for 10:00 AM court.",
                    "internal_monologue": "Dorchester slept warm last night. At ten o'clock we bury Grant Halvorsen's retaliatory countersuit and walk out free.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign post-audit clarity linking Basel's noon restitution ledger straight to Boston's courtrooms.",
                    "whole_life_pressure": "Needs to keep Dr. Helene Keller's live Basel audio bridge synced cleanly from 10:30 AM through noon.",
                    "sensory_perceptions": {
                        "sight": "Tobias catching her car keys effortlessly.",
                        "hearing": "Miriam's quiet unshakeable voice naming Beat 16's creased card.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug steady between her palms.",
                        "smell": "Dark Sumatran roast.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Beat 1's rainy October seminar table when she thought status was a zero-sum wager — smiling at how far everyone in this room has come."],
                    "emotions": {"surface_emotion": "luminous crisp calm", "hidden_underlying_emotion": "fierce gratitude standing with real friends on the final morning"},
                    "needs": ["Coordinate Dr. Helene Keller's 12:00 PM Basel restitution close while backing Miriam and Konrad at the Consulate"],
                    "intentions": "Accompany Konrad, Miriam, and Kowalski straight to Kendall Square after Tobias leaves for Logan.",
                    "internal_monologue": "My car goes to Logan, my bridge links to Basel, and by noon today Bern closes its ninety-day ledger in full daylight.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran trial-day stillness guiding a remarkable coalition into a three-front Finale.",
                    "whole_life_pressure": "11:00 AM Swiss Consulate General before austere Dr. Annika Vogel.",
                    "sensory_perceptions": {
                        "sight": "Konrad and Miriam standing shoulder-to-shoulder completely unruffled beside the parlor door.",
                        "hearing": "Tobias already pulling on his driving gloves.",
                        "touch_and_kinesthetics": "Crisp consular hearing folder locked inside his satchel.",
                        "smell": "Dark coffee and snow air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["His best courtroom mornings in twenty-four years of Massachusetts law."],
                    "emotions": {"surface_emotion": "dry steady command", "hidden_underlying_emotion": "profound quiet pride representing an honest man walking unarmored into an unforgiving room"},
                    "needs": ["Hold Dr. Annika Vogel's 11:00 AM floor cleanly until Tobias arrives from Logan with Dr. Brunner's notarized Basel pouch"],
                    "intentions": "Step out into the Friday dawn with Konrad, Miriam, and Nora.",
                    "internal_monologue": "Suffolk at ten, Logan at ten-ten, Swiss Consulate at eleven, Bern at noon. Let us go finish this.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free fearless belonging.",
                    "whole_life_pressure": "11:00 AM hostile rebuttal testimony under Elliot Marcus before Dr. Annika Vogel.",
                    "sensory_perceptions": {
                        "sight": "Bright Friday snow sparkling outside the parlor door; Konrad's dark calm eyes meeting hers completely unmasked.",
                        "hearing": "The quiet click of the parlor latch turning toward Friday morning.",
                        "touch_and_kinesthetics": "Warmth of her winter wool scarf resting neatly against her throat.",
                        "smell": "Dark Sumatran coffee and crisp December air.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Beat 1's coarse-ground dark Sumatran coffee cup — smiling softly at what honest choice turned it into."],
                    "emotions": {"surface_emotion": "bright unshakeable serenity", "hidden_underlying_emotion": "deep fierce love stepping into Season 2's Finale completely side by side"},
                    "needs": ["Take the 11:00 AM Consulate chair cleanly and watch Bern's final bell clear Konrad's European future"],
                    "intentions": "Step out into Cambridge snow beside Konrad into Chunk 10.",
                    "internal_monologue": "October twenty-first on the left, Beat Sixteen on the right, and seventy-nine-point-four percent keeping Dorchester warm. Let us finish in full daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s112},
        "player_handoff": {
            "active_dilemma": "Season 2 Act III closes on Friday morning's irreversible triple-clock Finale cliffhanger: Dorchester's 60,000 homes are safe at 79.4% and Nora's doctorate is restored, yet 10:00 AM Suffolk Superior Court pits Claire and Rachel against Halvorsen's bank freeze and retaliatory defamation countersuit, 10:10 AM snow-delayed Zurich Flight LX-052 forces Tobias into a Logan diplomatic customs sprint for Dr. Brunner's notarized Basel hash, and 11:00 AM Swiss Consulate puts Miriam under Elliot Marcus's hostile subpoena before Dr. Annika Vogel's noon Article 12 lifetime-bar cliff.",
            "prompt": "Season 2 Act III Complete (Beats 97-112). Entering Chunk 10 — Season 2 Finale (Beats 113-128) on Friday, Dec 4 at 7:30 AM with three simultaneous clocks locking onto noon, how do you launch the opening move of Season 2's Finale?",
        },
    }
    beats.append((p112, b112))

    return beats


def append_curated_season2_act3_qa(out_jsonl: Path) -> int:
    """Append 16 curated Season 2 Act III multi-hop, trigger-collision, and Season 1->2 distant-callback QA items (Beats 1-112)."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_zurich_hash_discrepancy",
            "evidence_beats": [35, 98, 105, 106, 110],
            "question": "Trace how Season 1 Beat 35's 11-minute Zurich vault manifest timestamp discrepancy resurfaces 70+ beats later in Beats 98, 105, 106, and 110 to save Konrad from an Article 12 lifetime European research bar.",
            "ground_truth": {
                "season_1_discovery": "In Beat 35, Nora uncovered that Zurich Behavioral Advisory shifted Bern's vault manifest clock by 11 minutes on Oct 20 while dropping Page 17, logged under Bern Docket 2026-4418.",
                "season_2_act3_payoff": "When Martin Lindqvist's Zurich defense filed cropped Sep 18, 2024 Exhibit Zurich-9 stamped 14:11 CET (Beat 98/105), Tobias spotted the 11-minute echo; Konrad cited Docket Bern-2026-4418 before Dr. Annika Vogel to plant trg_bern_primary_ledger_oath (Beat 106), and in Beat 110 Basel's incoming Beat 18 mirror proved the uncropped original arrived at 14:00 CET — 11 minutes earlier — containing Konrad's own paragraph three rejecting the pause and flagging Zurich's 11-minute outgoing relay drift.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_basel_co_funding_addendum",
            "evidence_beats": [18, 58, 95, 109, 110],
            "question": "Explain how Season 1 Beat 18's Basel-Zurich co-funding addendum creates the exact legal carve-out that overcomes Bern's Article 80 Zurich arrest seal in Beats 109-110.",
            "ground_truth": {
                "article_80_block": "In Beat 109, Bern Prosecutor Dr. Lukas Meier's arrest of Lindqvist's Zurich deputy triggered a 24-hour Article 80 diplomatic seal over Zurich's 2024 outgoing server, legally suppressing trg_bern_primary_ledger_oath via Exception #1.",
                "beat_18_incoming_carveout": "Tobias realized Basel's independent Beat 18 co-funded incoming archive sat outside Zurich's arrest warrant; in Beat 110 Dr. Helene Keller fired trg_bern_restitution_ledger beside retired Dr. Heinrich Brunner (Beat 58) to unlock the uncropped Sep 18 original and dispatch it notarized on overnight Zurich-to-Boston Flight LX-052.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_prof_gert",
            "evidence_beats": [8, 55, 56, 102, 109],
            "question": "How do Prof. Gert (still honoring his permanently forfeited Emeritus pension supplement from Beat 56) and Faculty Senate Chair Margaret Hollis (Beat 55) rescue Nora's dissolved doctorate and Claire Hargrove's bank account in Beats 102 and 109?",
            "ground_truth": {
                "nora_rule_9_rescue": "Operating from his zero-dollar Honorary Senior Fellow chair in Montpelier, Prof. Gert partnered with Margaret Hollis to invoke New England inter-university graduate reciprocity Rule 9 — strictly contingent on Nora publishing her full unredacted public-interest replication audit (honoring trg_open_denominator_compact Hard Invariant #2), formally reconstituting Nora's doctoral committee in Beat 109 via Amherst and Basel's independent Econometrics Panel.",
                "claire_affidavit_catch": "At 6:30 AM Wednesday (Beat 102), Gert and Hollis caught that Grant Halvorsen's dawn ex-parte Suffolk bank-freeze affidavit omitted Bern's active criminal fraud indictment against Halvorsen himself, giving Sarah Alvarez a Friday 10:00 AM Rule 11 motion to vacate.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 58, 99, 107, 108],
            "question": "Connect Miriam Hale's Season 1 June 2026 Stowe dairy-coop fieldwork (Beat 58) directly to solving Beat 107's midnight Dorchester triple-decker CSV bottleneck and winning Beat 108's 79.4% certification.",
            "ground_truth": {
                "stowe_fieldwork_bridge": "When Boston's legacy 2009 municipal CSV pipe collided on shared street-address keys in Dorchester triple-deckers and dropped receipts to 61% at 11:20 PM (Beat 107) while Konrad remained barred six feet away under Bern's censure, Miriam recalled how June 2026 Stowe dairy farms with three generational families on one electric pole paired physical utility meter serials with a two-character unit stamp — letting Nora locate column nine's untouched 8-digit meter serial and Rachel patch the parser overnight to clear 79.4% live at 9:15 AM (Beat 108).",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_surety_daylight_test",
            "targets": ["npc_raymond_donovan"],
            "evidence_beats": [99, 100, 104, 107, 108],
            "question": "Trace the complete lifecycle of newly planted trigger trg_surety_daylight_test on NEBS Managing Director Raymond Donovan across Beats 100-108.",
            "ground_truth": {
                "beat_100_planting": "Planted inside the State House Rotunda Cafe when Konrad (giving zero utility advice under Bern's wall) asked Donovan why a 20-year South Boston audit veteran wanted Commissioner Calloway to sign in the dark instead of laying NEBS's 2023-2025 Dorchester ledgers on tomorrow's 2:00 PM bench.",
                "beat_104_collision": "Fired live in Beat 104 as Donovan proudly placed NEBS's bound 2023-2025 Dorchester ledgers on oak, colliding with Nora's trg_open_denominator_compact (exposing 14,800 manual-enrollment dropouts in Appendix B) and Claire's trg_winter_heat_compact ($1.5M Dorchester credit-union surety pool).",
                "beat_108_clean_expiration": "Explicitly dissolved on-record under Hard Invariant #2 in Beat 108 after Rachel and Miriam cleared 60,000 live accounts at 79.4% and Donovan honorably withdrew NEBS's competing Dorchester bid.",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_bern_primary_ledger_oath",
            "targets": ["npc_annika_vogel"],
            "evidence_beats": [98, 105, 106, 109, 110, 112],
            "question": "Trace the planting, Exception #1 suppression, and Finale setup of newly planted trigger trg_bern_primary_ledger_oath on Swiss Deputy Prosecutor Dr. Annika Vogel across Beats 106-112.",
            "ground_truth": {
                "beat_106_planting": "Planted inside the Swiss Consulate in Cambridge when Konrad owned Pages 1-6 without excuse and cited Bern Docket 2026-4418 (Beat 35's 11-minute Zurich shift), locking Vogel's austere Swiss rigor onto primary cryptographic archive provenance and winning a 42-hour deadline until Friday Dec 4 noon while keeping Konrad's Oct 2028 censure untouched under Exception #2.",
                "beat_109_exception_1": "Legally suppressed via Exception #1 when Dr. Lukas Meier arrested Lindqvist's Zurich deputy and slapped a 24-hour Article 80 diplomatic seal over Zurich's 2024 outgoing mail server.",
                "beat_110_112_race": "Collides with Dr. Helene Keller's trg_bern_restitution_ledger as retired Dr. Heinrich Brunner dispatches the notarized Basel incoming original on snow-delayed Zurich Flight LX-052 (landing 10:10 AM Friday) to pierce Exception #1 before Vogel's noon cutoff.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_winter_heat_compact",
            "targets": ["npc_claire_hargrove"],
            "evidence_beats": [84, 97, 103, 104, 107, 108],
            "question": "How did Claire Hargrove's trg_winter_heat_compact survive Halvorsen's dawn bank freeze and NEBS's Section 14 surety wall to expire cleanly on-record in Beat 108?",
            "ground_truth": {
                "resilience_and_surety": "Despite Halvorsen freezing her personal checking account at 6:30 AM Wednesday (Beat 102-103), Tobias and Daniel Kowalski assembled a lawful $1.5M Dorchester credit-union & municipal weatherization surety pool under Section 14, which Claire entered in Beat 104.",
                "beat_108_dissolution": "After Rachel, Miriam, and Nora beat Boston's 2009 triple-decker CSV pipe overnight, Commissioner Diane Calloway certified the Dorchester Open Winter Heating Charter at 79.4% zero-friction retention (Beat 108), explicitly satisfying Hard Invariant #2 and dissolving trg_winter_heat_compact cleanly.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_open_denominator_compact",
            "targets": ["npc_nora"],
            "evidence_beats": [64, 72, 89, 95, 104, 109],
            "question": "Trace Nora Lindholm's complete Season 2 arc on trg_open_denominator_compact from Beat 64 through its explicit resolution in Beat 109.",
            "ground_truth": {
                "arc_to_resolution": "Planted Beat 64, fired rejecting Belmont's $115k chair (Beat 72), unsuppressed Nov 27 exposing Elm City Cohort A (Beat 89), fired Dec 1 (Beat 95), collided with Raymond Donovan's trg_surety_daylight_test exposing 14,800 NEBS manual-enrollment dropouts (Beat 104), and explicitly dissolved on-record under Hard Invariant #2 in Beat 109 when Nora published her complete unredacted public-interest opt-out replication audit — simultaneously reconstituting her dissolved doctorate under Montpelier's Rule 9 external committee.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_bern_restitution_ledger",
            "targets": ["npc_helene_keller"],
            "evidence_beats": [64, 95, 98, 110, 112],
            "question": "How did Dr. Helene Keller fire trg_bern_restitution_ledger twice in Chunk 09 (Beats 98 and 110) without ever violating Hard Invariant #1?",
            "ground_truth": {
                "strict_compliance": "Both times Dr. Keller placed explicit on-record disclaimers confirming zero Basel funding, employment, or legal sponsorship for Konrad prior to October 2028; in Beat 98 she read strictly from Bern's public 19:00 CET restitution docket and refused to expedite chain-of-custody privately, and in Beat 110 she waited until Basel's 90-day audit box legally unlocked before releasing the uncropped incoming Sep 18 original alongside Dr. Heinrich Brunner.",
            },
        },
        {
            "category": "permanent_cost_continuity",
            "target_entity": "pc_konrad",
            "evidence_beats": [39, 97, 99, 104, 106, 107, 108],
            "question": "Verify how Chunk 09 (Beats 97-112) strictly honored Konrad Lindner's two-year Bern censure (through Oct 2028) throughout the entire 48-hour Dorchester emergency.",
            "ground_truth": {
                "physical_and_legal_firewall": "Konrad sat physically two feet outside Daniel Kowalski's glass conference wall (Beat 97), stood six feet back by BPL's stone windowsill delivering coffee/tea without touching a line of Rachel's code even during Beat 107's midnight 61% crash, stayed silent behind the DPU public rail during Beats 104 and 108, spoke to Raymond Donovan strictly as a private citizen on daylight audits without software advice (Beat 100), and explicitly asked Dr. Annika Vogel for zero reduction of his October 2028 censure (Beat 106).",
            },
        },
        {
            "category": "character_friction_and_realism",
            "target_entity": "npc_claire_hargrove",
            "evidence_beats": [97, 102, 103, 108, 112],
            "question": "How did Beats 97-112 keep Claire Hargrove grounded in realistic adult financial pressure and prickly former-AG pride rather than turning her into a saintly ally?",
            "ground_truth": {
                "grounded_friction": "Claire snapped sharply at Nora over tariff tabs when Halvorsen filed his pre-judgment attachment (Beat 97), suffered genuine public humiliation when her personal debit card declined over a three-dollar coffee on Mass Ave, bristled proudly at Rachel offering free coffee ('Keep your coffee budget, Dr. Solis, I am not taking charity', Beat 103), and pivoted cleanly into Massachusetts anti-SLAPP combativeness when Halvorsen filed his overnight defamation countersuit naming both her and Rachel (Beat 108/112).",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "obj_uncropped_sep_18_email",
            "evidence_beats": [98, 105, 106, 109, 110, 112],
            "question": "Compare Martin Lindqvist's cropped Exhibit Zurich-9 with Dr. Heinrich Brunner's uncropped three-paragraph September 18, 2024 Basel original.",
            "ground_truth": {
                "cropped_trap": "Lindqvist's counsel submitted an unsigned four-line plain-text printout stamped 14:11 CET quoting only paragraph two ('A two-step confirmation pause holds eighty-eight percent retention cleanly without raising visible complaint logs') stripped of quotation marks.",
                "uncropped_original": "Basel's incoming Beat 18 vault hash (received at 14:00 CET, 11 minutes ahead of Zurich's shifted clock) proved paragraph one introduced Lindqvist's own draft, paragraph two quoted Lindqvist verbatim, and paragraph three recorded Konrad rejecting the pause completely as coercive opt-out friction while flagging Zurich's 11-minute outgoing mail relay drift.",
            },
        },
        {
            "category": "engineering_and_craft_realism",
            "target_entity": "obj_dorchester_open_charter",
            "evidence_beats": [99, 103, 104, 107, 108],
            "question": "Detail the exact two real-world hurdles that nearly killed Dorchester's 48-hour open heating charter and how the coalition lawfully overcame both without Konrad writing code.",
            "ground_truth": {
                "hurdle_1_surety": "Raymond Donovan invoked Massachusetts Municipal Finance Act Section 14 requiring a $1.5M liquid performance surety bond; Tobias and Daniel Kowalski solved it overnight via a pooled $1.5M commitment backed by two state-chartered Dorchester credit unions and the municipal weatherization reserve (Beat 103-104).",
                "hurdle_2_csv_pipe": "Boston's legacy 2009 CSV billing pipe keyed Dorchester triple-deckers by shared street address, causing duplicate-key drops to 61% at 11:20 PM (Beat 107); Miriam's June Stowe shared-farm meter ledger led Nora to column nine's untouched 8-digit physical meter serial and Rachel to patch a composite meter-unit key overnight, clearing 60,000 live accounts at 79.4% (Beat 108).",
            },
        },
        {
            "category": "intimacy_and_thematic_contrast",
            "target_entity": "npc_miriam",
            "evidence_beats": [101, 102, 111, 112],
            "question": "Compare Chunk 09's two consensual adult intimacy and HBO fade-to-black sequences (Beats 101-102 and Beats 111-112) and verify Miriam's trigger status.",
            "ground_truth": {
                "miriam_trigger_status": "Miriam Hale remained 100% trigger-free throughout Chunk 09 (zero active triggers).",
                "sequence_1_beats_101_102": "After Konrad lays Exhibit Zurich-9 completely open beside Beat 16's creased card instead of retreating behind glass, Miriam initiates unhurried warm intimacy (Beat 101); crisp +8h 30m fade-to-black cuts directly to Prof. Gert and Margaret Hollis's Wednesday 7:10 AM call with Nora's Rule 9 lifeline and Claire's dawn bank-freeze alert (Beat 102).",
                "sequence_2_beats_111_112": "After Elliot Marcus subpoenas Miriam personally for Friday 11:00 AM, Miriam flips the subpoena face-down beside Konrad's monograph notebook ('On Social Gravity and Unrigged Choice') to dissolve his guilty martyrdom into equal adult warmth (Beat 111); crisp +9h 45m fade-to-black cuts directly into Friday Dec 4 dawn's triple-clock Season 2 Finale cliffhanger (Beat 112).",
            },
        },
        {
            "category": "finale_eve_cliffhanger_stakes",
            "target_entity": "obj_halvorsen_defamation_countersuit",
            "evidence_beats": [108, 110, 112],
            "question": "List the exact three simultaneous Friday, Dec 4 clocks locked into Beat 112 ('The Final Morning') launching Season 2 Finale (Chunk 10, Beats 113-128).",
            "ground_truth": {
                "clock_1_10am_suffolk": "10:00 AM Suffolk Superior Court: Claire Hargrove, Rachel Solis, and Sarah Alvarez fight to vacate Halvorsen's defective bank freeze and crush his overnight retaliatory defamation countersuit under Massachusetts anti-SLAPP law.",
                "clock_2_1010am_logan": "10:10 AM Logan Airport diplomatic customs: Tobias races coastal snow squalls (40-minute delay on Zurich Flight LX-052) to clear Dr. Heinrich Brunner's notarized Basel diplomatic pouch and sprint the Callahan Tunnel to Kendall Square before noon.",
                "clock_3_11am_consulate_noon_bern": "11:00 AM Swiss Consulate General (Cambridge): Dr. Annika Vogel convenes the final Censure-Review ruling with Elliot Marcus and David Chen pushing for an Article 12 lifetime European bar, Miriam Hale testifying under hostile rebuttal subpoena, and Dr. Helene Keller closing Bern's 90-day restitution ledger at 12:00 PM.",
            },
        },
        {
            "category": "active_trigger_ledger_beat_112",
            "target_entity": "world_triggers_beat_112",
            "evidence_beats": [100, 104, 106, 108, 109, 110, 112],
            "question": "List the exact status of every Season 2 conditional trigger on the deterministic world ledger at Beat 112 entering Season 2 Finale (Chunk 10).",
            "ground_truth": {
                "trg_bern_restitution_ledger": "active (fired Beats 95, 98, 110 on Dr. Helene Keller; closes publicly at Bern's 90-day restitution finale in Chunk 10).",
                "trg_bern_primary_ledger_oath": "suppressed (planted Beat 106 on Dr. Annika Vogel; legally suppressed Beat 109 via Exception #1 Zurich Article 80 arrest seal; awaits Dr. Brunner's snow-delayed notarized Basel pouch before Friday noon in Chunk 10).",
                "trg_belmont_attribution_snare": "suppressed (planted Beat 83, fired Beat 87 on Dr. David Chen; suppressed Beat 94 via Exception #1 Fifth Amendment proffer; faces federal allocution in Chunk 10).",
                "expired_in_chunk_09": [
                    "trg_winter_heat_compact (explicitly dissolved Beat 108 upon 79.4% Dorchester Open Winter Heating Charter certification)",
                    "trg_surety_daylight_test (planted Beat 100, fired Beat 104, explicitly dissolved Beat 108 upon Raymond Donovan's honorable NEBS withdrawal)",
                    "trg_open_denominator_compact (explicitly dissolved Beat 109 upon Nora publishing her full unredacted public-interest replication audit & Rule 9 doctoral restoration)",
                ],
                "miriam_triggers": "Zero active triggers on Miriam Hale (permanently clear).",
            },
        },
    ]

    for item in curated:
        rec = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
        existing.append(rec)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for item in existing:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    return len(existing)


def _true_dialogue_ratio(clean_script: str) -> float:
    """Strict dialogue ratio that resets dialogue mode on blank lines as well as sluglines."""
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


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_8 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 96:
            needs_chunk_8 = False
    if needs_chunk_8:
        print("=== Rebuilding Chunk 8 checkpoint idempotently (beat_count != 96) ===")
        import build_chunk_08
        build_chunk_08.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 96, f"Expected Chunk 8 checkpoint beat_count == 96, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_97_to_100()
        + build_beats_101_to_104()
        + build_beats_105_to_108()
        + build_beats_109_to_112()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 9, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 9 - Season 2 Act III: The Forty-Eight-Hour Charter & The Bern Summons (Beats 97-112): {engine.title} ===")
    chunk9_visible_words = 0
    chunk9_dialogue_ratios: list[float] = []
    chunk9_true_dial_ratios: list[float] = []
    chunk9_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=97):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} (true={true_d:.2f}) | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {offset} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.80, f"Beat {offset} dialogue_ratio={d_ratio} below 0.80"
        assert true_d >= 0.80, f"Beat {offset} true_dialogue_ratio={true_d} below 0.80"
        assert "—" not in clean_txt, f"Beat {offset} clean_script contains em-dash"
        assert "—" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk9_visible_words += clean_words
        chunk9_dialogue_ratios.append(d_ratio)
        chunk9_true_dial_ratios.append(true_d)
        chunk9_sc_total += sc_count

    assert engine.beat_count == 112, f"Expected 112 cumulative beats, got {engine.beat_count}"

    # Append crisp ~140-word Season 2 Act III chronicle summary for Chunk 9 (Beats 97-112)
    engine.arc_summaries.append({
        "chunk_index": 9,
        "beat_range": "97-112",
        "time_span": (
            "2026-12-01T11:30:00Z -> 2026-12-04T07:30:00Z (2d 20h 00m across the 48h Dorchester build and "
            "Bern Consulate race, including +8h 30m and +9h 45m fade-to-black skips)"
        ),
        "summary": (
            "Season 2 Act III (The Forty-Eight-Hour Charter & The Bern Summons): Staying strictly behind a glass "
            "compliance wall for his Oct 2028 Bern censure, Konrad watches Claire Hargrove, Miriam, Rachel, and "
            "Nora race Thursday's Dorchester heating cliff while Halvorsen freezes Claire's bank account. NEBS "
            "veteran Raymond Donovan invokes Section 14's $1.5M surety bond, yet Konrad plants "
            "trg_surety_daylight_test; Tobias and Kowalski raise a $1.5M Dorchester credit-union surety pool, "
            "Nora exposes 14,800 NEBS dropouts, and Miriam's June Stowe fieldwork fixes Boston's midnight "
            "triple-decker CSV bug, certifying Dorchester at 79.4% (expiring trg_winter_heat_compact and "
            "trg_surety_daylight_test). Nora publishes her unredacted audit restoring her PhD via Gert and "
            "Hollis's Rule 9 (expiring trg_open_denominator_compact). At the Swiss Consulate, Konrad uses "
            "Beat 35's docket to plant trg_bern_primary_ledger_oath on Dr. Annika Vogel before Bern's arrest "
            "seals Zurich; Basel's Beat 18 mirror dispatches Konrad's uncropped Sep 18 rejection on a "
            "snow-delayed Logan pouch as Marcus subpoenas Miriam and Halvorsen countersues Claire and Rachel."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_text:
        fountain_text = fountain_text.replace("—", " - ")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    total_qa = append_curated_season2_act3_qa(qa_path)
    assert total_qa >= 350, f"Expected >= 350 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=10,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_10_handoff.md",
    )
    season2_finale_launchpad = """
---

## 3. Season 2 Act III Settled Ledger & Season 2 Finale Launchpad (Entering Beat 113)

- **Cumulative Status:** **112 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-04T07:30:00Z`, 50 days across Season 1 + Season 2 Acts I-III).
- **Permanent Irreversible Costs Still Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure legally binding through **October 2028** (untouched by `trg_bern_primary_ledger_oath` Exception #2); Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; stayed strictly outside Boston utility coding/tariff consulting throughout the entire 48-hour Dorchester sprint (zero fees, six-foot BPL firewall). **Finale Stake:** Faces **Dr. Annika Vogel's 11:00 AM–12:00 PM Friday Swiss Consulate Censure-Review Panel** where **David Chen & Elliot Marcus** push for an **Article 12 permanent lifetime European research bar** while **Dr. Heinrich Brunner's notarized Basel incoming hash** (proving Konrad's uncropped Sep 18, 2024 rejection & 11-minute Zurich relay drift) races coastal snow delays on Zurich Flight LX-052 (touchdown 10:10 AM Logan).
  2. **Miriam Hale (`npc_miriam`):** Stowe grant reinstated in full; **ZERO active triggers on Miriam**; her June 2026 Stowe shared-farm meter ledger cracked Boston's 2009 triple-decker CSV pipe overnight to certify Dorchester at **79.4% zero-friction retention**. **Finale Stake:** Personally subpoenaed by **Elliot Marcus** (`obj_miriam_rebuttal_subpoena`) as a hostile rebuttal witness at **11:00 AM Friday** inside the Swiss Consulate regarding Konrad's October 15 Vermont parlor notes.
  3. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement permanently forfeited; operating cleanly from his zero-dollar Honorary Senior Fellow chair in Montpelier alongside **Faculty Senate Chair Margaret Hollis**; reconstituted Nora's external doctoral panel under Rule 9 and caught Halvorsen's omitted Bern indictment in Suffolk Superior Court.
  4. **Nora Lindholm (`npc_nora`):** Exposed NEBS's **14,800 manual-enrollment dropouts** live (Beat 104), published her complete unredacted public-interest replication audit (`obj_nora_public_replication_audit`, explicitly expiring `trg_open_denominator_compact` in Beat 109), and restored her doctorate via Montpelier/Amherst/Basel Rule 9 accreditation.
  5. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Certified the **Dorchester Open Winter Heating Charter** at **79.4%** backed by a lawful **$1.5M Dorchester credit-union surety pool** (Beat 108, explicitly expiring `trg_winter_heat_compact`). **Finale Stake:** At **10:00 AM Friday inside Suffolk Superior Court**, Claire, Rachel, and **Sarah Alvarez** move to vacate Halvorsen's defective dawn bank freeze AND crush his overnight **retaliatory defamation countersuit** (`obj_halvorsen_defamation_countersuit`) under Massachusetts anti-SLAPP law.
  6. **Tobias Marsh (`npc_tobias`) & Daniel Kowalski (`npc_daniel_kowalski`):** Tobias holds his Burlington appellate clerkship offer and runs the **10:10 AM Logan Terminal E diplomatic customs sprint** through coastal snow to deliver Dr. Brunner's notarized Basel pouch to Kendall Square before 12:00 PM; Kowalski represents Konrad inside Dr. Vogel's 11:00 AM Consulate hearing.
  7. **Raymond Donovan (`npc_raymond_donovan`, age 59):** Conceded Dorchester with gruff honorable professionalism after 79.4% beat Boston's 2009 pipe live, withdrawing NEBS's competing bid cleanly (explicitly expiring `trg_surety_daylight_test` in Beat 108) and warning Claire of Halvorsen's State Street countersuit.
- **Exact Three Remaining Season 2 Conditional Triggers Entering Chunk 10 — Season 2 Finale (Beats 113-128):**
  1. **`trg_bern_restitution_ledger` (`active`, fired Beats 95, 98, 110, target: `npc_helene_keller`):** Active until Bern's 90-day restitution audit closes publicly on the open international record at **12:00 PM Friday** (strictly honoring Hard Invariant #1: zero Basel funding/sponsorship for Konrad before Oct 2028).
  2. **`trg_bern_primary_ledger_oath` (`suppressed` via Exception #1 Zurich Article 80 arrest seal Beat 109, target: `npc_annika_vogel`):** Awaits Tobias's Logan diplomatic customs sprint delivering **Dr. Heinrich Brunner's notarized Basel incoming hash** before 12:00 PM Friday to pierce Exception #1 and close Article 12!
  3. **`trg_belmont_attribution_snare` (`suppressed` via Exception #1 Fifth Amendment proffer Beat 94, target: `npc_david_chen`):** Faces final resolution during Friday's Consulate & federal criminal proffer allocution.
- **Explicitly Expired in Chunk 09:** `trg_winter_heat_compact` (Beat 108), `trg_surety_daylight_test` (Beat 108), and `trg_open_denominator_compact` (Beat 109).
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season2_finale_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_9_beats": 16,
        "chunk_9_visible_words": chunk9_visible_words,
        "chunk_9_avg_dialogue_ratio": round(sum(chunk9_dialogue_ratios) / len(chunk9_dialogue_ratios), 3),
        "chunk_9_avg_true_dialogue_ratio": round(sum(chunk9_true_dial_ratios) / len(chunk9_true_dial_ratios), 3),
        "chunk_9_inline_state_changes": chunk9_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk9_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_09.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_10_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 9 (SEASON 2 ACT III) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
