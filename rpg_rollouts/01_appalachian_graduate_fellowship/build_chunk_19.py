"""Build, validate, fold, and export Chunk 19 - Season 5 (Final Season) Act I:
The Archive, the Compact, and the Ridge (Beats 257-272) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 18 checkpoint (beat_count == 256), rebuilding Chunk 18 first
if world_state.json is absent or not at beat 256.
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


def build_beats_257_to_260() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 257-260 (Mon Apr 26 -> Wed Apr 28, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 257: Mon Apr 26, 2027 - 9:15 AM | Montpelier Public Reading Room | "Three Weeks to May Fourteenth"
    # =========================================================================
    p257 = (
        "Advancing twenty-two days past early April snowmelt into bright green Vermont spring at 9:15 AM Monday, "
        "April twenty-sixth inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus "
        "grounds, I set our freshly delivered first hardcover copy of New England University Press's On Social "
        "Gravity and Unrigged Choice, printing both my MIT-verified errata and Julian Ferrara's signed six-page "
        "dissent side by side, beside a thermos of openly bought Briggs dark Sumatran coffee, Beat Sixteen's creased "
        "white index card, and my intact October 2028 Bern censure slip (seventeen and a half honest months still "
        "remaining, one hundred percent of pre-October-2028 press royalties escrowed, zero early commutation sought). "
        "Sharing Ruth's warm spring rhubarb bread with Prof. Gert, lawfully cleared off-clock Tobias Marsh, Dr. Nora "
        "Lindholm, and wholly trigger-free Miriam eighteen days ahead of her Friday, May fourteenth Alder Ridge Stowe "
        "Dissertation Defense, I tap the municipal speakerphone as Claire Hargrove and Dr. Rachel Solis dial in from "
        "Boston right as Dr. Sabine Hofstetter's latest Zurich dispatch lands on Nora's screen."
    )
    s257 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Green spring sun crosses municipal oak. NEUP's crisp clothbound hardcover rests beside Briggs dark Sumatran coffee, Beat Sixteen's card, and Konrad's intact Bern slip as Gert, Tobias, Nora, and Miriam gather around Claire and Rachel on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_late_april_green_sunlight_across_municipal_oak",
                "atmosphere": "crisp_season_5_opening_converging_zurich_naic_and_may_14_defense",
            },
            cause="Three quiet April weeks end as printed NEUP copies arrive alongside dual Season 5 escalations",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_neup_published_monograph",
            magnitude=50,
            changes={
                "ownership_possession": "first_printed_hardcover_copy_on_montpelier_oak_table",
                "functional_or_digital_state": "published_unredacted_printing_both_konrad_errata_and_ferrara_6_page_dissent_with_100pct_pre_oct_2028_royalties_escrowed",
            },
            cause="New England University Press ships first bound copies of On Social Gravity and Unrigged Choice",
        ),
        "",
        "PROF. GERT",
        "First bound copy off the Cambridge press, Konrad, zero personal royalties touched before October 2028, my Emeritus pension still proudly gone, and Amherst's two deferred fellows still honestly bridged to autumn! Now eat Ruth's rhubarb bread before Boston and Zurich spoil Monday morning.",
        "",
        "TOBIAS",
        "Zero legal commentary from me under Judge Morales's clean clearance, everyone, strictly an off-duty friend admiring a published hardcover! Also, eighteen days until Alder Ridge's Anthropology Committee hears Miriam Hale defend Stowe completely on her own two feet, so nobody dare drop a transatlantic crisis on top of May fourteenth!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Good morning, Montpelier, and forgive me, Tobias, because Washington did not check Miriam's calendar! First, good news: Massachusetts Health Connector's zero-surcharge May first rates lock cleanly this Saturday across three hundred eighty thousand working adults, Baystate and Merrimack Valley sit safe, Commonwealth Metro lawfully keeps its nine-million-dollar Northstar track under open reporting, and our four-city utility board holds seventy-nine-point-six percent!",
        "Second, grab your notebooks! Pennsylvania Insurance Commissioner Harold Bellamy, who chairs our brand-new NAIC Six-State Open Actuarial Standard Working Group, just called an emergency Boston session for Wednesday afternoon at Boston Public Library! Why? Because National Healthcare Actuarial Alliance General Counsel Meredith O'Sullivan filed her coordinated Federal and Four-State Algorithmic Trade-Secret Preemption Act across Congress, New York, Illinois, Pennsylvania, and Texas overnight, AND she is waving Julian Ferrara's own published six-page dissent straight out of Konrad's brand-new hardcover to claim state transparency hikes small-group premiums twelve percent! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="NHAA General Counsel Meredith O'Sullivan files coordinated Federal and Four-State Preemption Act weaponizing Ferrara's printed NEUP dissent ahead of NAIC's Wednesday session",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "She literally ordered fifty copies of your book from New England University Press, Konrad, tabbed Ferrara's seventy-four-point-six-percent multi-comorbidity table in neon pink, and omitted every single page proving Northstar's thirteen-point-eight-percent ER surge! Wait until Harold Bellamy reads that memo Wednesday!",
        "",
        "Nora scrolls sharply through an encrypted Geneva dispatch on her laptop, her dry composure snapping taut. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Zurich Chair Dr. Christoph Baumann petitions Bern Chair Dr. Claudia Steiner for Article 47 Sealed 2024 Archive Closure and flies to Cambridge this week",
        ),
        "",
        "NORA",
        "And here is Europe's morning half straight off Dr. Sabine Hofstetter's Geneva wire, twenty-six thousand Six-University downloads and counting! Zurich's restructured Behavioral Economics Chair, Dr. Christoph Baumann, fifty-four, did NOT withdraw his Sealed 2024 Archive Closure petition after Konrad rejected early commutation! He invoked Swiss Commercial Secrecy Article Forty-Seven directly before Bern Commission Chair Dr. Claudia Steiner, AND he is flying into Boston tomorrow for a Cambridge economics conference asking to meet Konrad and me face-to-face Wednesday morning!",
        "",
        "MIRIAM",
        "Meredith O'Sullivan turning our own printed dissent into a four-state preemption weapon on Wednesday afternoon, Zurich's new chair flying across the Atlantic to seal 2024 client rosters on Wednesday morning, and eighteen quiet days until my Stowe defense! First things first, though: Prof. Simone Deschamps dials us from Basel across from Briggs at two-twenty today, and neither continent steals that afternoon from my own table.",
    ])
    beats.append((p257, {
        "turn_metadata": {
            "beat_id": 257,
            "scene_title": "Three Weeks to May Fourteenth",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-04-26T09:15:00Z",
            "in_world_day_label": "Monday, Apr 26, 2027 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 days 30 minutes",
            "calendar_check": "Advances monotonically +22d 00h 30m from Beat 256 (Sun Apr 4, 2027 8:45 AM) to Mon Apr 26, 2027 9:15 AM; 2027 weekday verified.",
            "why_cut_here": "Opens Season 5 Act I cleanly with NEUP's published hardcover printing both sides of the page, then immediately fires both active Season 5 triggers (O'Sullivan weaponizing Ferrara's printed dissent + Baumann invoking Swiss Article 47) while keeping Miriam's May 14 defense and independent fellowship crossroads squarely autonomous.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "NHAA's Meredith O'Sullivan wants Congress and four states to preempt Section 6(b) while Zurich Chair Christoph Baumann wants Bern Chair Claudia Steiner to seal 2024 client archives under Article 47",
                    "what_if_they_fail": "Massachusetts loses its Rutledge open-denominator standard nationwide AND Zurich's remaining 2024 commercial client rosters lock permanently in the dark",
                    "why_now": "Monday April 26 - five days before May 1 Health Connector rates lock, two days before Baumann and NAIC meet in Cambridge/Boston, and eighteen days before Miriam's May 14 defense",
                },
                "value_charge_flip": "post_season4_calm: tranquil -> twin_transatlantic_pressures_live",
                "active_opposition_and_clock": "Wed Apr 28 morning Baumann meeting + Wed Apr 28 afternoon NAIC Working Group + May 1 MA rate launch + Fri May 14 Miriam Stowe Defense.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Printing both sides of the page honestly at NEUP gave an astute national preemption strategist real material to crop, while Zurich's restructured chair is using Swiss commercial-secrecy law rather than Lindqvist's fraud.",
            "pressure_and_dilemma": "Confront two non-cartoonish, legally sophisticated adversaries in Cambridge and Boston without compromising Konrad's remaining 17.5 months of Bern censure or crowding Miriam's autonomous May 14 defense.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Fires immediately as Dr. Christoph Baumann escalates his Sealed 2024 Archive Closure petition under Swiss Article 47 ahead of Wednesday's Cambridge meeting."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires as Meredith O'Sullivan files the Federal and Four-State Preemption Act weaponizing Ferrara's printed NEUP dissent ahead of NAIC's Wednesday session."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["NEUP hardcover shipped with both his errata and Ferrara's signed 6-page dissent", "O'Sullivan filed Federal & Four-State Preemption Act citing Ferrara's 74.6% dissent", "Dr. Christoph Baumann petitioned Bern Chair Claudia Steiner under Article 47 and arrives in Cambridge Wednesday"],
                    "falsely_believes": ["Baumann may simply be defending Zurich's institutional prestige rather than shielding eighteen junior researchers' payroll"],
                    "hides": ["Quiet pride seeing Miriam wholly unhurried ahead of her May 14 defense"],
                    "must_not_know": ["What exact client still runs a 2024 Zurich opt-out curve in Europe in April 2027"],
                    "nested_tom": ["Konrad recognizes O'Sullivan's tactic of cropping Ferrara's published dissent is far sharper than Northstar's falsified Equation 4"],
                },
                "npc_miriam": {
                    "knows": ["Her Stowe defense stands 18 days away on Friday May 14", "Prof. Simone Deschamps dials from Basel at 2:20 PM across from Briggs", "Konrad refused early Bern commutation and refuses to steer her postdoctoral choice"],
                    "falsely_believes": ["She can keep Burlington vs. Basel/Geneva purely academic until after May 14"],
                    "hides": ["A genuine tug of war between wanting Burlington's proximity to Route 12 and wanting Basel/Geneva's European civic scope"],
                    "must_not_know": ["That both postdoctoral chairs will set a hard May 18 reply cutoff"],
                    "nested_tom": ["Miriam knows Konrad will not put half a gram of pressure on her scale even if Basel means an ocean apart until October 2028"],
                },
                "npc_nora": {
                    "knows": ["Baumann invoked Swiss Commercial Secrecy Article 47 before Dr. Claudia Steiner", "Her Six-University archive crossed 26,000 downloads", "O'Sullivan ordered 50 copies of NEUP's hardcover to quote Ferrara's 74.6% table"],
                    "falsely_believes": ["Baumann's Article 47 filing is just a polished European cover-up with no genuine internal human cost"],
                    "hides": ["Fierce determination not to let any 2024 Zurich export client close in the dark"],
                    "must_not_know": ["That Zurich's restructured department faces bankruptcy for 18 junior doctoral fellows if unindicted 2024 clients sue"],
                    "nested_tom": ["Nora believes Baumann is flying to Cambridge to intimidate her out of auditing Zurich's 2024 lineage"],
                },
            },
            "cause_and_effect": "Beat 256 Season 4 curtain -> Because NEUP ships bound hardcovers printing both sides of the page while Zurich and NHAA refuse to concede -> Both Season 5 clocks ignite simultaneously three weeks ahead of Miriam's May 14 defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Panics over the Congressional preemption bill and demands Konrad advise her strategy.",
                    "original_chosen_reaction": "Reports Massachusetts's May 1 zero-surcharge lock calmly first, then pinpoints how O'Sullivan is weaponizing Ferrara's printed NEUP dissent at NAIC while keeping Konrad cleanly inside his Oct 2028 rail.",
                    "new_light_reframe": "Shows the unintended ironical cost of Season 4's honest publication: printing your opponent's best critique hands national lobbyists ammunition.",
                    "voice_fingerprint_check": "Brisk former-AG regulatory precision ('zero-surcharge May first rates lock cleanly', 'tabbed Ferrara's table in neon pink').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Offers to postpone her postdoctoral calls to help fight Boston and Zurich.",
                    "original_chosen_reaction": "Holds her own afternoon boundary firmly for Prof. Simone Deschamps's Basel call at 2:20 PM across from Briggs.",
                    "new_light_reframe": "Establishes Miriam's wholly trigger-free, sovereign Season 5 trajectory immediately.",
                    "voice_fingerprint_check": "Grounded, clear-eyed boundary ('neither continent steals that afternoon from my own table').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded pride in holding NEUP's published clothbound book beside his intact October 2028 Bern slip with zero royalties touched and zero early commutation sought.",
                    "whole_life_pressure": "Seventeen and a half honest months still remaining on Bern; permanent Alder Ridge campus ban stays absolute as May 14 approaches.",
                    "sensory_perceptions": {"sight": "Crisp navy cloth spine of NEUP's hardcover beside openly bought Briggs dark Sumatran coffee and Beat 16's white card", "hearing": "Claire and Rachel's sharp Boston voices over municipal oak speakerphone", "touch_and_kinesthetics": "Warm ceramic mug and cool linen book cover beneath his fingertips", "smell": "Fresh rhubarb bread and dark roast Sumatran", "taste": "Rich black coffee"},
                    "triggered_memories": ["Beat 245 choosing to print Julian Ferrara's signed dissent right beside Chapter Four", "Beat 254 waving off Zurich's early-commutation bribe on the spot"],
                    "emotions": {"surface_emotion": "austere amused steadiness", "hidden_underlying_emotion": "sharp fascination watching an adversary weaponize the very honesty he insisted on printing"},
                    "needs": ["Keep Miriam's 2:20 PM afternoon wholly unweighted before Wednesday's Cambridge and Boston sessions"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free scholarly autonomy; balancing genuine excitement for May 14 against two life-shaping postdoctoral offers.",
                    "whole_life_pressure": "Eighteen days until her Alder Ridge Stowe defense plus Prof. Simone Deschamps calling from Basel at 2:20 PM.",
                    "sensory_perceptions": {"sight": "Green maples leafing outside Montpelier's tall municipal glass", "hearing": "Tobias teasing the table about keeping May 14 clean", "touch_and_kinesthetics": "Smooth cream cardstock of both fellowship letters tucked inside her satchel", "smell": "Warm rhubarb bread and old library oak", "taste": "Dark Sumatran coffee"},
                    "triggered_memories": ["Beat 253 opening both NDA-free fellowship offers beside her stamped Stowe receipt"],
                    "emotions": {"surface_emotion": "warm unhurried poise", "hidden_underlying_emotion": "quiet curiosity about what Deschamps will say about Basel's September start date"},
                    "needs": ["Protect her 2:20 PM afternoon call and keep her fellowship choice wholly unsteered"],
                    "intentions": "Walk across to the corner cafe opposite Briggs at 2:20 PM to take Simone Deschamps's call with clear eyes.",
                    "internal_monologue": "Two continents just knocked again, right on cue. Let them wait until Wednesday; two-twenty across from Briggs belongs strictly to my own future.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule running sharp against Baumann's Article 47 maneuver.",
                    "whole_life_pressure": "Grading Six-University seminar papers while preparing for Baumann's Wednesday morning arrival in Cambridge.",
                    "sensory_perceptions": {"sight": "Sabine Hofstetter's crisp Geneva dispatch glowing on her laptop screen", "hearing": "Rachel describing O'Sullivan's fifty pink-tabbed NEUP hardcovers", "touch_and_kinesthetics": "Fountain pen clicking cleanly between her fingers", "smell": "Coffee and spring air through the cracked municipal sash", "taste": "Tart rhubarb bread"},
                    "triggered_memories": ["Beat 254 binding her Six-University cross-border provenance rule across from Briggs"],
                    "emotions": {"surface_emotion": "razor econometric alertness", "hidden_underlying_emotion": "annoyed admiration for how quickly Zurich swapped Lindqvist's lies for statutory Article 47 armor"},
                    "needs": ["Audit Basel's open 2021-2024 export hashes before facing Christoph Baumann Wednesday morning"],
                    "intentions": "Meet Baumann in Cambridge Wednesday on neutral municipal ground and press him on Zurich's remaining 2024 commercial client rosters.",
                    "internal_monologue": "Article Forty-Seven commercial secrecy instead of cropped timestamps. Fine, Dr. Baumann, let us see what you are hiding in Cambridge Wednesday morning.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry emeritus pride watching honest books ship without shortcuts.",
                    "whole_life_pressure": "Left knee stiff in damp spring thaw; chairing Miriam's Stowe committee prep quietly alongside Margaret Hollis and Beatrice O'Connor.",
                    "sensory_perceptions": {"sight": "Konrad's published hardcover lying cleanly beside his intact Bern censure order", "hearing": "Tobias laughing warmly off-clock", "touch_and_kinesthetics": "Warm linen towel wrapped around Ruth's rhubarb loaf", "smell": "Baked rhubarb and dark coffee", "taste": "Sweet crust"},
                    "triggered_memories": ["Beat 253 tallying every honest scar beside every earned victory"],
                    "emotions": {"surface_emotion": "dry warm humor", "hidden_underlying_emotion": "fierce protective pride in Miriam's approaching May 14 defense"},
                    "needs": ["Keep Montpelier's public archive ready for both Nora's European hash search and Miriam's defense week"],
                    "intentions": "Help Nora cross-check Basel's public 2021-2024 export metadata once Miriam steps out for her 2:20 PM call.",
                    "internal_monologue": "O'Sullivan bought fifty copies of Konrad's book to weaponize Ferrara's dissent. That is the highest compliment honest scholarship ever gets, and the sharpest headache.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Clean relief honoring Judge Morales's written post-dismissal ethics clearance with strictly zero legal shop talk.",
                    "whole_life_pressure": "Packing his Burlington apartment ahead of his upcoming First Circuit clerkship transition.",
                    "sensory_perceptions": {"sight": "Miriam's quiet steadiness eighteen days out from her defense", "hearing": "Claire confirming Commonwealth Metro lawfully kept its $9M contract under open reporting", "touch_and_kinesthetics": "Warm coffee mug in both hands", "smell": "Rhubarb bread and spring thaw", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 253 returning to Montpelier's table with Judge Morales's dry ink clearance"],
                    "emotions": {"surface_emotion": "easy warm camaraderie", "hidden_underlying_emotion": "quiet determination to drive Miriam up Alder Ridge himself on May 14"},
                    "needs": ["Enjoy ordinary non-legal friendship cleanly and keep zero legal opinions on the table"],
                    "intentions": "Head back north to Burlington after coffee without touching a single Massachusetts or Swiss legal question.",
                    "internal_monologue": "Zero legal advice, warm rhubarb bread, and eighteen days until Dr. Miriam Hale walks off that ridge. Feels good just being a friend at this table.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact driving fierce multi-state readiness.",
                    "whole_life_pressure": "Preparing Massachusetts's May 1 Health Connector rollout alongside NAIC's Wednesday Boston summit.",
                    "sensory_perceptions": {"sight": "Four thriving Massachusetts city utility charts holding 79.6%", "hearing": "Rachel printing O'Sullivan's 4-state preemption bill text", "touch_and_kinesthetics": "Cool metal desk edge on State Street", "smell": "Office coffee", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 254 binding her Multi-State Empirical Verification Compact"],
                    "emotions": {"surface_emotion": "focused command", "hidden_underlying_emotion": "sharp anger watching NHAA twist Ferrara's dissent"},
                    "needs": ["Prepare Massachusetts's uncropped NEUP & May 1 proof for Harold Bellamy Wednesday"],
                    "intentions": "Coordinate with Martha Delgado and Rachel Solis ahead of Wednesday's BPL NAIC session.",
                    "internal_monologue": "Meredith O'Sullivan thinks fifty pink-tabbed hardcovers scare Harold Bellamy off Section Six-B. Wait until she reads the rest of Ferrara's six pages.",
                    "offscreen_activity": "Briefs Chief Examiner Martha Delgado on State Street and pulls Massachusetts's uncropped small-group rate schedules ahead of Wednesday's NAIC Working Group.",
                },
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "Deep fiduciary dread over eighteen junior Zurich PhD researchers' stipends if unindicted 2024 commercial clients sue.",
                    "whole_life_pressure": "Boarding tomorrow's Swiss flight to Boston while seven 2024 corporate sponsors press Zurich's rectorate.",
                    "sensory_perceptions": {"sight": "NEUP's printed hardcover lying open on his Zurich office desk beside Article 47 briefs", "hearing": "Rain tapping Zurich lakefront glass", "touch_and_kinesthetics": "Heavy fountain pen poised over departmental payroll sheets", "smell": "Dry wool and Swiss espresso", "taste": "Bitter espresso"},
                    "triggered_memories": ["Taking over Zurich's shattered chair after Martin Lindqvist's suspension and arrest"],
                    "emotions": {"surface_emotion": "grave academic restraint", "hidden_underlying_emotion": "quiet resentment toward American moralism that never pays Swiss payroll"},
                    "needs": ["Persuade Konrad and Nora in Cambridge to let unindicted 2024 client rosters seal cleanly under Article 47"],
                    "intentions": "Fly to Boston Tuesday night carrying Zurich's departmental payroll ledger and Article 47 filing.",
                    "internal_monologue": "Lindqvist belonged in handcuffs, not my eighteen graduate students. If Dr. Lindholm burns seven unindicted corporate contracts for a Six-University headline, my whole department closes before autumn.",
                    "offscreen_activity": "Files Zurich's formal Article 47 Commercial Secrecy memorandum with Bern Chair Dr. Claudia Steiner and boards his Boston itinerary.",
                },
            ],
        },
        "screenplay_beat": {"script": s257},
        "player_handoff": {
            "active_dilemma": "Miriam takes Prof. Simone Deschamps's 2:20 PM Basel/Geneva fellowship call across from Briggs right beside Burlington's competing NDA-free offer, while Wednesday looms in Cambridge and Boston.",
            "prompt": "How do you accompany Miriam to the 2:20 PM call across from Briggs without putting a gram of weight on her scale?",
        },
    }))

    # =========================================================================
    # BEAT 258: Mon Apr 26, 2027 - 2:20 PM | Montpelier Corner Cafe | "Two Cities on One Table"
    # =========================================================================
    p258 = (
        "Advancing five hours and five minutes into sunny April afternoon light at 2:20 PM inside the warm wooden "
        "back booth of Montpelier's corner cafe directly across the street from Briggs Coffee Roasters, I set two "
        "steaming mugs of openly bought dark Sumatran coffee with the store receipt face-up beside Beat Sixteen's "
        "creased white index card and keep my hands folded quietly on my side of the pine table while wholly "
        "trigger-free Miriam takes Geneva-Basel Visiting Chair convenor Prof. Simone Deschamps on speakerphone right "
        "beside Burlington's printed Rural Civic Ethnography Fellowship contract. Refusing to nudge, frown, or angle "
        "a single syllable toward either city even when Deschamps lays out Basel's September start date against the "
        "thirteen honest months still left on my October 2028 Bern censure after autumn begins, I let Miriam test the "
        "real human geometry of both offers completely on her own two feet."
    )
    s258 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "April sun warms storefront glass opposite Briggs Coffee Roasters. Two steaming dark Sumatran mugs rest beside the face-up store receipt, Burlington's cream fellowship folder, and Miriam's phone as Prof. Simone Deschamps speaks live from Geneva. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "clear_late_april_sun_across_pine_booth_opposite_briggs",
                "atmosphere": "quiet_honest_adult_crossroads_over_two_independent_fellowships",
            },
            cause="Miriam weighs Burlington vs. Basel/Geneva openly with Konrad keeping zero weight on her scale",
        ),
        "",
        "PROF. SIMONE DESCHAMPS (OVER SPEAKER)",
        "Good afternoon, Miriam. First, let me confirm what our Basel and Geneva committee voted unanimously: this visiting European Civic-Anthropology chair is one hundred percent NDA-free, wholly independent of Bern's 2028 Commission, and carries zero institutional tie to Konrad Lindner's Swiss calendar.",
        "Now let me speak plainly, not like a recruiter. Following Europe's 2027 Open Interface Charter, fifteen ministries are rebuilding citizen consent portals from Lisbon to Antwerp starting September first. We want the ethnographer who proved seventy-nine-point-three percent at minus eighteen degrees in Stowe inside those rooms while those rules are written. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_simone_deschamps",
            magnitude=25,
            changes={
                "location": "geneva_university_seminar_office",
                "age": 52,
                "role": "basel_geneva_civic_anthropology_chair_convenor",
                "emotional": "warm_candid_european_collegiality",
            },
            cause="Deschamps lays out the European Civic-Anthropology chair terms transparently without romanticizing the distance",
        ),
        "",
        "Miriam rests her fingertips on Burlington's green-tabbed contract beside the speakerphone, steady across oak at Konrad.",
        "",
        "MIRIAM",
        "Thank you for skipping sales polish, Professor Deschamps, and thank you for serving as external examiner on May fourteenth. One blunt calendar question: Burlington's endowed Rural Civic Ethnography Fellowship gives me open fieldwork across Vermont, Maine, and New Hampshire thirty-five minutes up the road. If I choose Basel and Geneva starting September first, how strict is residency through autumn 2028?",
        "",
        "PROF. SIMONE DESCHAMPS (OVER SPEAKER)",
        "Nine months in residence between Geneva and Basel from September through May, Miriam, summer travel yours. I will not pretend we do not see the map: September 2027 through October 2028 is thirteen honest months while Mr. Lindner serves out his Swiss exile off-campus in Vermont, barred from any Swiss affiliation or franc. Take until Tuesday, May eighteenth at noon, four days after your defense, and choose purely where your craft belongs. See you on Alder Ridge May fourteenth!",
        "",
        "The speaker clicks silent. Warm breeze brushes the transom as Miriam sets her palm between both folders, studying Konrad's quiet stillness. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "knowledge_gained": "basel_geneva_chair_requires_nine_months_european_residence_starting_sept_1_with_may_18_noon_reply_deadline",
                "emotional": "clear_eyed_gratitude -> candid_unsteered_adult_reckoning",
            },
            cause="Deschamps confirms both the historic European scope and the 13-month Atlantic distance before October 2028",
        ),
        "",
        "MIRIAM",
        "There is the real geometry laid flat in daylight, Konrad. Zero strings, zero NDAs, and a Tuesday May eighteenth noon deadline four days after my defense. Burlington keeps us thirty-five minutes apart along Route Twelve deepening New England civic work. Basel and Geneva put me inside fifteen countries' consent rules, AND put an ocean between us for thirteen honest months while you finish October 2028 cleanly in Vermont.",
        "Look at you keeping both hands flat beside Beat Sixteen's card without steering me half an inch toward either city. I am not asking you to tip the scale today. Just promise me one thing before we drive down to Cambridge for Baumann and Bellamy: do not hide behind European stoicism when May eighteenth gets close. When I ask what it costs you, tell me the human truth, not a martyr's speech.",
    ])
    beats.append((p258, {
        "turn_metadata": {
            "beat_id": 258,
            "scene_title": "Two Cities on One Table",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-04-26T14:20:00Z",
            "in_world_day_label": "Monday, Apr 26, 2027 - 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h 05m from Beat 257 (Mon Apr 26 9:15 AM) to Mon Apr 26 2:20 PM.",
            "why_cut_here": "Crystallizes Miriam's wholly trigger-free Season 5 crossroads (Burlington 35 min away vs. Basel/Geneva 9-month European residency while Konrad finishes his final 13 months of Bern censure off-campus), locking a concrete Tuesday May 18 noon reply clock.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants unvarnished residency facts from Deschamps and authentic human candor (without steering) from Konrad",
                    "what_if_they_fail": "Choosing out of covert guilt or stoic self-erasure would betray Beat 16's unrigged-choice compact from either direction",
                    "why_now": "Monday April 26 - Deschamps just locked the May 18 noon deadline four days after May 14 defense",
                },
                "value_charge_flip": "postdoc_crossroads: abstract_luxury -> concrete_13_month_atlantic_cost",
                "active_opposition_and_clock": "Tue May 18 noon postdoc reply deadline + Fri May 14 Alder Ridge Stowe defense + Wed Apr 28 Cambridge/Boston clashes.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Two genuinely magnificent, NDA-free scholarly futures carry mutually exclusive human prices because Konrad's October 2028 Bern censure is real and cannot be commuted cleanly.",
            "pressure_and_dilemma": "Konrad refuses to steer Miriam's career by a single millimeter, yet Miriam refuses to let him hide behind noble European stoicism either.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Off-screen Nora and Prof. Gert comb Basel's open 2021-2024 hashes ahead of Baumann's Wednesday arrival."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Off-screen Claire and Rachel prep uncropped NEUP & May 1 proof for Harold Bellamy Wednesday."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Basel/Geneva requires 9 months European residence starting Sept 1, 2027", "Deschamps serves as external examiner at Miriam's May 14 defense", "Miriam has until Tuesday May 18 noon to choose between Burlington and Basel/Geneva"],
                    "falsely_believes": ["Keeping total stoic neutrality is the cleanest way to avoid pressuring Miriam"],
                    "hides": ["A real private ache at the thought of thirteen months separated by an ocean"],
                    "must_not_know": ["Which city Miriam will ultimately choose on May 18"],
                    "nested_tom": ["Konrad knows Miriam immediately spots rehearsed martyrdom and demands honest vulnerability without manipulation"],
                },
                "npc_miriam": {
                    "knows": ["Both offers are 100% NDA-free and independent of Bern", "Choosing Basel/Geneva means 13 months apart while Konrad honors October 2028 in Vermont", "Deschamps set a May 18 noon deadline"],
                    "falsely_believes": ["She still has plenty of emotional breathing room before May 18 feels urgent"],
                    "hides": ["How deeply she wants both the European charter rooms AND waking up beside Konrad on Route 12"],
                    "must_not_know": ["What Baumann will argue about Zurich's eighteen junior PhDs on Wednesday morning"],
                    "nested_tom": ["Miriam knows Konrad will stay faithful to October 2028 without taking a single shortcut even if she crosses the Atlantic"],
                },
            },
            "cause_and_effect": "Beat 257 Season 5 launch -> Because Prof. Deschamps confirms Basel/Geneva's 9-month residency and May 18 noon deadline -> Miriam's autonomous crossroads sharpens into a concrete 13-month Atlantic test with zero triggers on her.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_deschamps",
                    "obvious_cliche_reaction": "Promises to find a quiet loophole to bring Konrad into Basel early.",
                    "original_chosen_reaction": "Names the 13-month Swiss exile map bluntly like an honest senior scholar and gives Miriam until four days after her defense to decide.",
                    "new_light_reframe": "Honors Konrad's intact Oct 2028 Bern censure as a permanent real-world boundary with genuine romantic and geographic cost.",
                    "voice_fingerprint_check": "Crisp French-Swiss academic realism ('nine months in residence', 'choose purely where your craft belongs').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Instantly declares love conquers all and picks Burlington on the spot.",
                    "original_chosen_reaction": "Keeps both offers squarely on oak, warns Konrad not to hide behind martyr's stoicism, and postpones her verdict cleanly until May 18.",
                    "new_light_reframe": "Protects Miriam's genuine adult agency so neither city feels trivial.",
                    "voice_fingerprint_check": "Warm, unsentimental parity ('tell me the human truth, not a martyr's speech').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined refusal to put any subtle cadence or emotional guilt onto Miriam's postdoctoral scale.",
                    "whole_life_pressure": "Preparing to face Zurich's new chair Dr. Christoph Baumann in Cambridge Wednesday morning without asking for early commutation.",
                    "sensory_perceptions": {"sight": "Two cream fellowship folders resting beside Beat 16's card and the face-up Briggs receipt", "hearing": "Simone Deschamps's clear Geneva cadence over the cafe speaker", "touch_and_kinesthetics": "Warm pine booth table under both flat palms", "smell": "Fresh roasted dark Sumatran drifting across from Briggs", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 18 turning down Helene Keller's glass-box Basel chair together", "Beat 255 promising never to place half a gram on Miriam's scale"],
                    "emotions": {"surface_emotion": "calm unguarded steadiness", "hidden_underlying_emotion": "quiet ache knowing thirteen months across the Atlantic would be painfully real"},
                    "needs": ["Keep Miriam's fellowship choice wholly unsteered while remaining emotionally honest when she asks"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; fiercely protective of choosing cleanly without letting either ambition or guilt disguise itself.",
                    "whole_life_pressure": "Eighteen days to defend Stowe before Beatrice O'Connor, Arthur Gert, Margaret Hollis, and Simone Deschamps.",
                    "sensory_perceptions": {"sight": "Konrad's steady open hands resting beside Beat 16's creased card", "hearing": "Warm Montpelier street traffic past the propped transom", "touch_and_kinesthetics": "Cool smooth stock of Burlington's green tab beneath her palm", "smell": "Coffee and wet spring pavement", "taste": "Warm dark Sumatran"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' on the windy granite overlook"],
                    "emotions": {"surface_emotion": "lucid warm amusement", "hidden_underlying_emotion": "genuine weight realizing May 18 will require saying no to something she truly loves"},
                    "needs": ["Hear Konrad's real human truth before May 18 without letting him steer her"],
                    "intentions": "Pack cleanly for Wednesday's Cambridge and Boston trip while keeping her Stowe defense slides sharp.",
                    "internal_monologue": "Nine months in Basel and Geneva while he serves out thirteen honest months in Vermont. I love that he will not pull a single thread, and I still want to hear him admit out loud that he would miss me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule fueling deep archival cross-checking.",
                    "whole_life_pressure": "Balancing Six-University lecture prep with Basel's 2021-2024 export hash ledger.",
                    "sensory_perceptions": {"sight": "Columns of European corporate procurement filings on Montpelier's terminal", "hearing": "Prof. Gert humming dryly beside box four", "touch_and_kinesthetics": "Chalk and keyboard keys", "smell": "Library dust", "taste": "Lukewarm tea"},
                    "triggered_memories": ["Beat 146 cracking Rotterdam's three staggered rollout waves"],
                    "emotions": {"surface_emotion": "sharp investigative grit", "hidden_underlying_emotion": "determination to walk into Cambridge Wednesday armed with more than theory"},
                    "needs": ["Trace which unindicted 2024 Zurich commercial clients still operate live in 2027"],
                    "intentions": "Cross-check Basel's Beat 120 open archive hashes against 2026-2027 European consumer finance portals.",
                    "internal_monologue": "Baumann says seven unindicted commercial clients deserve Article Forty-Seven dark. Let us see whether all seven actually turned Lindqvist's code off.",
                    "offscreen_activity": "Works beside Prof. Gert at Montpelier's public reading room cross-indexing Basel's open 2021-2024 export hashes against public European consumer-credit filings.",
                },
            ],
        },
        "screenplay_beat": {"script": s258},
        "player_handoff": {
            "active_dilemma": "Wednesday morning arrives in Cambridge where restructured Zurich Chair Dr. Christoph Baumann waits at Cambridge Public Library carrying both NEUP's hardcover and his Swiss Article 47 closure brief.",
            "prompt": "How do you meet Dr. Christoph Baumann in Cambridge on Wednesday morning while keeping your October 2028 rail spotless?",
        },
    }))

    # =========================================================================
    # BEAT 259: Wed Apr 28, 2027 - 10:30 AM | Cambridge Public Library | "Eighteen Junior Chairs"
    # =========================================================================
    p259 = (
        "Advancing forty-four hours and ten minutes south to rain-bright Cambridge at 10:30 AM Wednesday, April "
        "twenty-eighth inside the public reading room of Cambridge Public Library strictly on municipal ground, I "
        "place my intact October 2028 Bern censure slip (seventeen and a half honest months remaining, zero early "
        "commutation sought) beside NEUP's bound hardcover and sit quietly with Dr. Nora Lindholm and wholly "
        "trigger-free Miriam across from restructured Zurich Behavioral Economics Chair Dr. Christoph Baumann. "
        "Listening calmly without baiting him or offering a single trade-off as Baumann lays out the genuine human "
        "and financial ruin facing his department if Zurich's remaining 2024 commercial client rosters open, I watch "
        "hard institutional friction ignite straight across the oak table."
    )
    s259 = "\n".join([
        "INT. CAMBRIDGE PUBLIC LIBRARY READING ROOM - MORNING",
        "",
        "April rain beads tall municipal glass. Dr. Christoph Baumann, fifty-four, quiet wool coat folded neat beside his own tabbed copy of NEUP's hardcover, spreads a Swiss departmental ledger across oak opposite Konrad, Nora, and Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_public_library",
            magnitude=25,
            changes={
                "lighting": "silver_april_rainlight_across_cambridge_oak",
                "atmosphere": "raw_non_cartoonish_transatlantic_clash_over_zurich_2024_rosters",
            },
            cause="Baumann confronts Konrad and Nora face-to-face on neutral municipal ground over Swiss Article 47",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_christoph_baumann",
            magnitude=50,
            changes={
                "location": "cambridge_public_library",
                "age": 54,
                "role": "restructured_zurich_behavioral_economics_chair",
                "emotional": "grave_academic_restraint -> sharp_stung_fiduciary_anger",
            },
            cause="Baumann lays out the 18 junior Swiss doctoral stipends threatened by opening unindicted 2024 commercial client rosters",
        ),
        "",
        "DR. CHRISTOPH BAUMANN",
        "First, Mr. Lindner, printing Julian Ferrara's signed dissent beside Chapter Four took real intellectual spine. Second, do NOT confuse me with Martin Lindqvist! I voted to strip Martin's chair the day Bern unsealed Page Seventeen, and I hope Lukas Meier keeps him behind bars.",
        "Now read this payroll ledger before waving moral banners at Zurich, Dr. Lindholm! Beyond Martin's indicted Boston and New Haven contracts, seven unindicted European institutions, two regional transit boards, three mutual pension funds, and two consumer credit cooperatives, funded Zurich in 2024 under Swiss Commercial Secrecy Article Forty-Seven BEFORE anyone knew Martin altered Page Seventeen! Unseal those seven rosters publicly, and breach clawbacks bankrupt my restructured chair overnight, terminating EIGHTEEN INNOCENT JUNIOR PHD RESEARCHERS' STIPENDS!",
        "",
        "Baumann leans in, voice low and cutting straight into Nora and Konrad without velvet.",
        "",
        "DR. CHRISTOPH BAUMANN",
        "It looks wonderfully noble from a Vermont cabin refusing eighteen months of early commutation, Mr. Lindner, when eighteen twenty-five-year-olds in Zurich pay your invoice! And Dr. Lindholm, stop treating Swiss doctoral payroll like cheap collateral damage for your open-econometrics brand! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "razor_econometric_alertness -> stung_fierce_defiance",
                "knowledge_gained": "opening_zurich_7_unindicted_2024_clients_threatens_18_junior_zurich_phd_stipends_via_article_47_clawbacks",
            },
            cause="Baumann confronts Nora directly with the real human cost to 18 innocent Zurich doctoral fellows",
        ),
        "",
        "NORA",
        "Do NOT wave eighteen innocent students like human shields, Dr. Baumann! Amherst watched Adaptive Civic Systems try that exact move in February, and two fellows still deferred to autumn rather than sell their denominator! Under my Six-University provenance rule, if all seven 2024 clients scrubbed Lindqvist's opt-out friction in 2025, prove it in daylight! Why petition Bern for a permanent seal BEFORE verifying whether any of those seven firms still harvest European workers today?! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora holds her cross-border provenance rule squarely against Baumann's Article 47 defense",
        ),
        "",
        "DR. CHRISTOPH BAUMANN",
        "Because Swiss Article Forty-Seven does NOT let a chair rifle private client servers after contracts expire! Tomorrow at eleven-fifteen inside the Swiss Consulate video room, Bern Chair Dr. Claudia Steiner hears my Article Forty-Seven petition live. Unless you place verifiable proof of ACTIVE 2027 downstream harm onto Dr. Steiner's desk by eleven-fifteen tomorrow, those rosters lock shut and my eighteen students keep eating! Good morning.",
        "",
        "Baumann lifts his coat and exits into the rain. Miriam exhales slowly beside Nora.",
        "",
        "MIRIAM",
        "He is NOT Martin Lindqvist, Nora; those eighteen stipends are real, and swinging blindly at all seven clients gets us thrown out of the Consulate tomorrow. Look at the legal hinge he just handed us: 'active 2027 downstream harm.' Finish NAIC at two-forty-five, then tonight you and Arthur audit all seven lineages to the decimal!",
    ])
    beats.append((p259, {
        "turn_metadata": {
            "beat_id": 259,
            "scene_title": "Eighteen Junior Chairs",
            "location_id": "loc_cambridge_public_library",
            "in_world_timestamp": "2027-04-28T10:30:00Z",
            "in_world_day_label": "Wednesday, Apr 28, 2027 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 20 hours 10 minutes",
            "calendar_check": "Advances monotonically +44h 10m from Beat 258 (Mon Apr 26 2:20 PM) to Wed Apr 28 10:30 AM.",
            "why_cut_here": "Introduces Dr. Christoph Baumann as a razor-sharp, morally real European adversary protecting 18 innocent Zurich PhDs under Swiss Article 47, triggering genuine friction and locking tomorrow's 11:15 AM Swiss Consulate video session before Dr. Claudia Steiner.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Baumann wants Nora and Konrad to drop their opposition to sealing Zurich's 7 unindicted 2024 commercial rosters to save 18 junior Zurich PhD stipends",
                    "what_if_they_fail": "Either 18 innocent Zurich students lose funding to Article 47 breach suits OR an active 2024 export module keeps harming European workers behind a permanent Swiss seal",
                    "why_now": "Wednesday April 28 morning - twenty-four hours and forty-five minutes before Bern Chair Dr. Claudia Steiner convenes tomorrow's 11:15 AM Swiss Consulate session",
                },
                "value_charge_flip": "zurich_archive_clash: clean_moral_crusade -> painful_18_student_fiduciary_dilemma",
                "active_opposition_and_clock": "Thu Apr 29 11:15 AM Bern Commission Chair Dr. Claudia Steiner video hearing (24h 45m) + Wed Apr 28 2:45 PM NAIC BPL session (4h 15m).",
                "someone_behaves_badly": "Dr. Christoph Baumann cuts sharply at Konrad's Vermont moralism and accuses Nora of treating eighteen Swiss graduate students as collateral damage for her Six-University brand; Nora snaps back invoking Amherst's two deferred fellows.",
            },
            "core_problem": "Swiss Commercial Secrecy Article 47 protects innocent third-party institutions and eighteen Zurich graduate students at the exact same moment it risks concealing live 2027 commercial harm.",
            "pressure_and_dilemma": "Nora cannot smash all seven 2024 client contracts without hurting innocent scholars, yet she cannot let Zurich close the whole archive blind without proving whether any 2024 export still runs live.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Fires sharply against Baumann's Article 47 defense, sharpening into a targeted hunt for active 2027 downstream harm rather than blanket disclosure."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel finalize Boston Public Library's 2:45 PM NAIC Six-State Working Group table across the river."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["Konrad printed Ferrara's dissent in NEUP's hardcover", "Opening all 7 unindicted 2024 corporate contracts triggers Article 47 clawbacks killing 18 junior Zurich PhD stipends", "Dr. Claudia Steiner hears his closure petition at 11:15 AM Thursday"],
                    "falsely_believes": ["All seven unindicted 2024 Zurich clients retired behavioral opt-out modules cleanly back in 2025"],
                    "hides": ["Genuine terror that one of those seven commercial clients might still be running a renamed Zurich opt-out curve"],
                    "must_not_know": ["That Nora and Prof. Gert are already close to matching Basel's Beat 120 hashes to Helvetia-Rhein Consumer Credit"],
                    "nested_tom": ["Baumann believes Nora thinks he is another Martin Lindqvist hiding fraud rather than a chair trying to keep eighteen students employed"],
                },
                "npc_nora": {
                    "knows": ["Seven unindicted 2024 European clients back Zurich's department under Article 47", "Dr. Claudia Steiner demands proof of active 2027 downstream harm by 11:15 AM Thursday"],
                    "falsely_believes": ["She may not have enough hours before Thursday 11:15 AM to match a live 2027 European client without inside server logs"],
                    "hides": ["Genuine discomfort hearing that eighteen innocent junior economists' payroll sits on the line"],
                    "must_not_know": ["Yet which exact European consumer-credit firm matches Basel's open Beat 120 hash"],
                    "nested_tom": ["Nora realizes Baumann genuinely despises Lindqvist and will only fold if confronted with undeniable 2027 harm"],
                },
            },
            "cause_and_effect": "Beat 257 Baumann arrival -> Because Baumann confronts Nora with 18 real Zurich PhD stipends and Swiss Article 47 -> Nora and Miriam pivot from blanket archive disclosure to hunting concrete active 2027 downstream harm before Thursday 11:15 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Sneers smoothly like Lindqvist and threatens to revoke Konrad's passport.",
                    "original_chosen_reaction": "Praises Konrad's NEUP hardcover honestly, condemns Lindqvist without reserve, and hits Nora with the painfully real 18-student payroll ledger under Swiss Article 47.",
                    "new_light_reframe": "Transforms Zurich from cartoon conspiracy into a tragic institutional dilemma worthy of Season 5.",
                    "voice_fingerprint_check": "Dry, bruised Swiss academic realism ('when eighteen twenty-five-year-olds in Zurich are the ones paying your invoice').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Honoring every day of his intact October 2028 Bern censure while recognizing Baumann's fear as painfully authentic.",
                    "whole_life_pressure": "Two major hearings colliding within twenty-four hours across Cambridge and Boston.",
                    "sensory_perceptions": {"sight": "Baumann's tabbed copy of NEUP's clothbound book beside Swiss payroll printouts", "hearing": "Rain tapping Cambridge Public Library glass behind Baumann's low Swiss-German cadence", "touch_and_kinesthetics": "Intact Bern slip resting flat beneath his palm", "smell": "Wet wool and library paper", "taste": "Plain black coffee"},
                    "triggered_memories": ["Beat 147 President Halstead laying Amherst's real deficit on oak", "Beat 254 rejecting Zurich's early-commutation offer cleanly"],
                    "emotions": {"surface_emotion": "grave attentive stillness", "hidden_underlying_emotion": "sober respect for a chair trying to protect innocent students from Lindqvist's wreckage"},
                    "needs": ["Cross the Charles River cleanly to BPL's 2:45 PM NAIC session without stepping past his six-foot compliance rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward eighteen junior doctoral scholars colliding with lingering institutional shame over Lindqvist's 2024 export scandal.",
                    "whole_life_pressure": "Zurich's rectorate gave him until late May to secure Article 47 closure or freeze autumn doctoral admissions.",
                    "sensory_perceptions": {"sight": "Nora's sharp refusal to back down beside Miriam's calm ethnographic scrutiny", "hearing": "Amherst's two deferred fellows cited right back at him", "touch_and_kinesthetics": "Damp raincoat sleeve over his forearm", "smell": "Rain and oak varnish", "taste": "Dry espresso"},
                    "triggered_memories": ["Signing emergency bridge letters in December when Bern froze Lindqvist's office"],
                    "emotions": {"surface_emotion": "stung austere resolve", "hidden_underlying_emotion": "deep dread that one of the seven corporate clients never actually scrubbed the code"},
                    "needs": ["Secure Dr. Claudia Steiner's Article 47 seal at Thursday 11:15 AM before Zurich's corporate sponsors pull grants"],
                    "intentions": "Prepare his Article 47 statutory memorandum for Thursday morning's Consulate video session.",
                    "internal_monologue": "Dr. Lindholm is relentless, and Ms. Hale just heard the exact weak joint in my defense: active 2027 harm. God help Zurich if any of those seven firms kept running Martin's curve.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule driving surgical focus once Miriam names the exact Article 47 seam.",
                    "whole_life_pressure": "Stung by Baumann's accusation yet refusing to abandon open provenance.",
                    "sensory_perceptions": {"sight": "Payroll list of eighteen graduate lines fading in her mind beside Basel's hash directory", "hearing": "Miriam distinguishing blanket destruction from targeted 2027 harm proof", "touch_and_kinesthetics": "Warm laptop shell under her wrists", "smell": "Library rain", "taste": "Bitter tea"},
                    "triggered_memories": ["Beat 182 learning from Claire Hargrove that Amherst's two fellows carry real scars cleanly"],
                    "emotions": {"surface_emotion": "sharp controlled focus", "hidden_underlying_emotion": "real relief that targeting only active 2027 harm spares innocent clients and students"},
                    "needs": ["Sit cleanly through BPL's 2:45 PM NAIC session and finish her overnight Basel hash sweep with Prof. Gert"],
                    "intentions": "Pair her Six-University scripts with Gert's public European filings tonight to isolate any live 2027 Zurich export.",
                    "internal_monologue": "Miriam is right. I do not want to bankrupt eighteen innocent students in Zurich; I want to know which of those seven clients never turned the friction off.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free moral precision; sees Baumann as a real human carrying a real burden.",
                    "whole_life_pressure": "Balancing Wednesday's dual Boston/Cambridge hearings while keeping Stowe defense notes sharp.",
                    "sensory_perceptions": {"sight": "Baumann's tired eyes behind wire glasses as he buttons his coat", "hearing": "Nora exhaling and shifting cleanly into targeted audit mode", "touch_and_kinesthetics": "Dry wool sleeve resting lightly near Konrad's notebook", "smell": "Rain-damp book stacks", "taste": "Plain water"},
                    "triggered_memories": ["Beat 215 reading Bernard Kowalczyk's real institutional fear without mocking it"],
                    "emotions": {"surface_emotion": "calm empathetic lucidity", "hidden_underlying_emotion": "quiet pride watching Nora absorb criticism without losing her math"},
                    "needs": ["Cross to Boston Public Library by 2:45 PM for Harold Bellamy and Meredith O'Sullivan"],
                    "intentions": "Walk with Konrad and Nora to the Red Line ahead of NAIC's afternoon session.",
                    "internal_monologue": "No cartoon villains left in Season Five. Baumann wants to feed eighteen students, and tomorrow Claudia Steiner only opens the lock if real 2027 harm is proven.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact running sharp ahead of 2:45 PM.",
                    "whole_life_pressure": "Setting up BPL Civic Annex tables beside Martha Delgado and Commissioner Harold Bellamy.",
                    "sensory_perceptions": {"sight": "Meredith O'Sullivan entering Copley Square early carrying pink-tabbed NEUP hardcovers", "hearing": "Bellamy muttering dryly about Congressional preemption", "touch_and_kinesthetics": "Heavy Chapter 176J docket binder", "smell": "Wet Copley granite", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 186 winning Brussels 8-7 inside this exact BPL Civic Annex"],
                    "emotions": {"surface_emotion": "cool former-AG command", "hidden_underlying_emotion": "taut concern that Bellamy looks rattled by NHAA's four-state bill"},
                    "needs": ["Hold Harold Bellamy steady against O'Sullivan's cropped dissent pitch at 2:45 PM"],
                    "intentions": "Greet Bellamy and Delgado cleanly inside BPL Civic Annex before O'Sullivan takes the floor.",
                    "internal_monologue": "Harold Bellamy respects Massachusetts, yet he is terrified Congress wipes out all fifty state insurance commissioners if we push too hard.",
                    "offscreen_activity": "Arranges Massachusetts's zero-PII Health Connector baseline binders beside Martha Delgado and Rachel Solis inside BPL Civic Annex ahead of 2:45 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s259},
        "player_handoff": {
            "active_dilemma": "Four hours later across the Charles River at Boston Public Library's Civic Annex, NAIC Working Group Chair Commissioner Harold Bellamy convenes Day One right as Meredith O'Sullivan arrives carrying pink-tabbed copies of Konrad's own newly published hardcover.",
            "prompt": "How do you hold your six-foot public windowsill rail at 2:45 PM as Meredith O'Sullivan weaponizes Julian Ferrara's printed dissent against Massachusetts?",
        },
    }))

    # =========================================================================
    # BEAT 260: Wed Apr 28, 2027 - 2:45 PM | Boston Public Library Civic Annex | "Both Sides Weaponized"
    # =========================================================================
    p260 = (
        "Advancing four hours and fifteen minutes across the rain-slick Charles River to 2:45 PM Wednesday inside "
        "Boston Public Library's green-lamped Civic Annex, I honor my intact October 2028 Bern censure strictly by "
        "taking my familiar silent seat six full feet back along the cold stone windowsill beside my self-paid T "
        "receipt, my Bern slip, and NEUP's clothbound hardcover while Pennsylvania Insurance Commissioner Harold "
        "Bellamy convenes Day One of the NAIC Six-State Open Actuarial Standard Working Group opposite Chief Examiner "
        "Martha Delgado, Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and wholly trigger-free Miriam. "
        "Sitting wholly motionless behind my unpaid author rail with zero legal or insurance consulting spoken aloud, "
        "I watch National Healthcare Actuarial Alliance General Counsel Meredith O'Sullivan walk straight to the oak "
        "table holding pink-tabbed copies of my own book and turn Julian Ferrara's printed six-page dissent squarely "
        "against Massachusetts's open-denominator standard."
    )
    s260 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Green banker's lamps warm rainy Copley arches. Konrad sits silent six feet back on the stone sill beside his Bern slip as Commissioner Harold Bellamy, fifty-seven, dry-eyed in a tailored gray suit, presides opposite Delgado, Claire, Rachel, Nora, Miriam, and NHAA General Counsel Meredith O'Sullivan, forty-nine. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=25,
            changes={
                "lighting": "green_bankers_lamps_against_rainy_april_copley_glass",
                "atmosphere": "sharp_national_insurance_collision_over_cropped_neup_dissent",
            },
            cause="NAIC Six-State Open Actuarial Standard Working Group opens Day One under immediate preemption pressure",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_meredith_osullivan",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "age": 49,
                "role": "nhaa_general_counsel_preemption_strategist",
                "emotional": "polished_chicago_litigator_control -> razor_tactical_confidence",
            },
            cause="O'Sullivan deploys pink-tabbed copies of Konrad's printed NEUP hardcover opened to Ferrara's 74.6% dissent",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Thank you for an open table, Commissioner Bellamy, Chief Examiner Delgado, and Ms. Hargrove, and do not worry, nobody here is defending Northstar's falsified Equation Four! That ship sank cleanly in Moakley Courtroom Twelve last month. Open page two-sixty-four of Mr. Lindner's OWN brand-new New England University Press hardcover instead, tabbed in pink right beside his MIT certification!",
        "Read Mr. Julian Ferrara's independently MIT-validated multi-comorbidity table straight off Mr. Lindner's own printed page: consenting working adults managing simultaneous hypertension and adult-onset diabetes drop straight from eighty-one-point-two percent down to SEVENTY-FOUR-POINT-SIX PERCENT under plain voluntary reminders! Our four-state actuarial coalition across New York, Illinois, Pennsylvania, and Texas ran that exact verified drop through national small-group risk pools: scatter fifty conflicting state Chapter One-Seventy-Six-J denominator mandates nationwide, and small-group premiums jump NINE TO TWELVE PERCENT by winter! That is why Congress just calendared our Federal and Four-State Algorithmic Trade-Secret Preemption Act!",
        "",
        "O'Sullivan slides a crisp Congressional hearing notice directly in front of Harold Bellamy, who sets his brass pen down with weathered, unvarnished worry. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_harold_bellamy",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "age": 57,
                "role": "pennsylvania_insurance_commissioner_naic_working_group_chair",
                "emotional": "pragmatic_respect -> guarded_regulatory_alarm",
            },
            cause="Bellamy weighs NHAA's 9-12% premium brief and Congressional preemption threat against Massachusetts's Section 6(b) push",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Hold your applause, Ms. O'Sullivan, and hold your fire, Ms. Hargrove, because twenty-five years as an actuary and Pennsylvania's commissioner taught me to smell a trap from both ends! Claire, I cheered your Moakley Rutledge victory from Harrisburg, yet read Ms. O'Sullivan's legislative whip count honestly: if Massachusetts pushes an aggressive six-state open-denominator compact into Congress's face without answering that nine-to-twelve-percent small-group pool projection, Congress passes federal preemption by June and strips ALL FIFTY state insurance commissioners of rate-review authority!",
        "",
        "CLAIRE HARGROVE",
        "Under my multi-state empirical verification standard, Harold, bowing to a cropped trade-association threat does NOT save state rate authority; it surrenders it in advance! Ms. O'Sullivan just quoted ONE table from page two-sixty-four of Mr. Ferrara's six-page NEUP dissent while hiding page two-sixty-one right above it where Mr. Ferrara himself confirmed punitive sixty-five-dollar copays drove a THIRTEEN-POINT-EIGHT-PERCENT shift-worker ER surge! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire challenges O'Sullivan's cropped citation of Ferrara's NEUP dissent directly in front of Bellamy",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Cute debating point, Ms. Hargrove, yet we did NOT copy Northstar's sixty-five-dollar shift-worker surcharge into our federal bill! We protect proprietary multi-comorbidity clinical scoring models from fifty-state patchwork tampering. Show Commissioner Bellamy verified six-state small-group numbers proving Section Six-B does not hike premiums nine percent by tomorrow afternoon at three-thirty, or Pennsylvania's own Senate Commerce Chair calls our preemption bill to the floor! Good afternoon, everyone.",
        "",
        "RACHEL SOLIS",
        "Twenty-four hours until three-thirty tomorrow, Claire, Martha, and notice how smart she is: zero HIPAA bait, zero Equation Four, strictly cropping Ferrara's own published dissent to scare Harold Bellamy! Let us pull Julian Ferrara's full six printed pages AND Massachusetts's zero-PII small-group filings before sunrise!",
    ])
    beats.append((p260, {
        "turn_metadata": {
            "beat_id": 260,
            "scene_title": "Both Sides Weaponized",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-04-28T14:45:00Z",
            "in_world_day_label": "Wednesday, Apr 28, 2027 - 2:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Beat 259 (Wed Apr 28 10:30 AM) to Wed Apr 28 2:45 PM.",
            "why_cut_here": "Delivers Season 5's sharpest Season 4 callback twist: Meredith O'Sullivan abandons Northstar's falsified Equation 4 completely and weaponizes Julian Ferrara's MIT-validated 74.6% multi-comorbidity dissent straight out of Konrad's own published NEUP book, putting Commissioner Harold Bellamy on a 24-hour razor edge.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "O'Sullivan wants Bellamy to abandon Section 6(b) nationwide out of fear of Congressional preemption, while Claire demands Bellamy refuse to surrender state sunlight to cropped citations",
                    "what_if_they_fail": "Bellamy pulls PA out of the NAIC open standard and clears Congress/four states to erase Chapter 176J and Rutledge nationwide",
                    "why_now": "Wednesday April 28 afternoon - twenty-four hours before NAIC Day Two at 3:30 PM Thursday",
                },
                "value_charge_flip": "neup_printed_dissent: scholarly_triumph -> national_preemption_weapon",
                "active_opposition_and_clock": "Thu Apr 29 3:30 PM NAIC Day Two + Thu Apr 29 11:15 AM Swiss Consulate Bern session + PA Senate preemption bill.",
                "someone_behaves_badly": "Meredith O'Sullivan dismisses Claire's counter-citation smoothly as a 'cute debating point' while brandishing Konrad's own book in neon pink tabs to intimidate Bellamy with Pennsylvania's state senate.",
            },
            "core_problem": "Honest peer review printed Julian Ferrara's genuine 74.6% multi-comorbidity finding in full daylight, and a skilled national preemption litigator immediately cropped it to scare state insurance commissioners.",
            "pressure_and_dilemma": "Claire and Rachel have 24 hours to answer NHAA's 9-12% small-group premium claim using strictly zero-PII public filings without breaching Konrad's October 2028 Bern rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares her overnight Basel hash comparison to locate active 2027 harm ahead of Thursday 11:15 AM."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires head-on against O'Sullivan's cropped dissent pitch and Bellamy's regulatory hesitation."},
            ],
            "who_knows_what": {
                "npc_meredith_osullivan": {
                    "knows": ["Ferrara's 74.6% multi-comorbidity table was validated by MIT Prof. Samuel Osei and printed in NEUP's book", "PA's Senate Commerce Chair is poised to advance NHAA's four-state bill if Bellamy pushes Section 6(b)"],
                    "falsely_believes": ["Julian Ferrara will stay quietly out of the fight since NHAA avoided defending his falsified Equation 4"],
                    "hides": ["Quiet relief that Northstar's $65 shift-worker scandal did not kill commercial preemption nationwide"],
                    "must_not_know": ["That Ferrara himself is about to file a sharp public DOI note objecting to her cropping his 6-page dissent"],
                    "nested_tom": ["O'Sullivan knows Bellamy fears losing all 50 states' rate authority far more than he dislikes commercial secrecy"],
                },
                "npc_harold_bellamy": {
                    "knows": ["O'Sullivan holds real legislative clout in PA, NY, IL, TX, and Congress", "Claire caught O'Sullivan omitting page 261's 13.8% shift-worker ER surge"],
                    "falsely_believes": ["Konrad behind the rail may try to push an idealistic academic standard that gets 50 state commissioners preempted"],
                    "hides": ["Genuine respect for Massachusetts's Rutledge win and anger at being threatened with his own state senate"],
                    "must_not_know": ["That NHAA's 9-12% small-group brief relies on cherry-picked out-of-network billing noise"],
                    "nested_tom": ["Bellamy wants Claire to understand he cannot lead six states into a Congressional ambush without hard small-group numbers"],
                },
            },
            "cause_and_effect": "Beat 257 O'Sullivan preemption filing -> Because O'Sullivan crops Ferrara's printed NEUP dissent to threaten 9-12% small-group hikes and Congressional preemption -> Bellamy wavers and sets a 24-hour empirical test for Thursday at 3:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_meredith_osullivan",
                    "obvious_cliche_reaction": "Defends Northstar's disgraced $65 shift-worker surcharge aggressively.",
                    "original_chosen_reaction": "Abandons Northstar's falsified Equation 4 effortlessly and turns Konrad's own honest NEUP hardcover (Ferrara's MIT-validated 74.6% dissent) into her sharpest weapon.",
                    "new_light_reframe": "Elevates Season 5's national stakes by proving every honest choice carries real strategic aftershocks.",
                    "voice_fingerprint_check": "Razor Chicago regulatory litigator cadence ('that ship sank cleanly', 'fifty-state patchwork tampering').",
                },
                {
                    "character_id": "npc_harold_bellamy",
                    "obvious_cliche_reaction": "Immediately caves to lobbyists or immediately rallies to Claire's banner.",
                    "original_chosen_reaction": "Rebukes both sides dryly like a 25-year Pennsylvania actuary terrified of losing 50-state insurance sovereignty to Congress.",
                    "new_light_reframe": "Creates an earned human fulcrum for Beat 264's NAIC trigger planting.",
                    "voice_fingerprint_check": "Dry Philadelphia-Harrisburg actuarial pragmatism ('smell a trap from both ends', 'strips all fifty state insurance commissioners').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined compliance behind Beat 107's six-foot stone windowsill while absorbing the sharp irony of his own published hardcover turned into a preemption prop.",
                    "whole_life_pressure": "Twin Thursday showdowns at 11:15 AM (Swiss Consulate) and 3:30 PM (BPL NAIC) converging eighteen hours away.",
                    "sensory_perceptions": {"sight": "Neon pink sticky tabs protruding from fifty copies of his own dark cloth hardcover", "hearing": "O'Sullivan's crisp Chicago cadence echoing under green Copley lamps", "touch_and_kinesthetics": "Cold granite sill beneath his folded wool coat", "smell": "Wet marble and old library bindings", "taste": "Faint rain air"},
                    "triggered_memories": ["Beat 245 inviting Ferrara's signed dissent into the appendix knowing real peer review never buries its rival"],
                    "emotions": {"surface_emotion": "composed dark irony", "hidden_underlying_emotion": "zero regret for printing Ferrara honestly paired with keen focus on O'Sullivan's cropped half-truth"},
                    "needs": ["Keep his Bern rail spotless and step back to Cambridge with Miriam tonight while Nora and Rachel audit"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harold_bellamy",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-five years of defending state insurance solvency against both corporate opacity and federal overreach.",
                    "whole_life_pressure": "Harrisburg's Senate Commerce Chair already texted him twice since noon asking why Pennsylvania is chairing Massachusetts's working group.",
                    "sensory_perceptions": {"sight": "Neon pink tabs on NEUP's hardcover beside Claire's stark blue Chapter 176J docket", "hearing": "O'Sullivan citing PA's state senate directly across his oak table", "touch_and_kinesthetics": "Brass pen resting heavy against his knuckle", "smell": "Rainwater and polished oak", "taste": "Black coffee"},
                    "triggered_memories": ["Watching federal preemptions gut state consumer protections during 2010s insurance markups"],
                    "emotions": {"surface_emotion": "weathered skepticism", "hidden_underlying_emotion": "quiet irritation at O'Sullivan threatening him with his own state legislature"},
                    "needs": ["Hard empirical proof tomorrow at 3:30 PM showing Section 6(b) does not destabilize small-group premiums"],
                    "intentions": "Demand full uncropped numbers from both sides at Thursday's 3:30 PM NAIC Day Two session.",
                    "internal_monologue": "Claire Hargrove has spine, and O'Sullivan just cut half of Ferrara's dissent off the page. Still, if Massachusetts cannot answer that nine-percent small-group projection tomorrow, Congress buries all fifty of us.",
                },
                {
                    "character_id": "npc_meredith_osullivan",
                    "entity_type": "human",
                    "unconscious_effects": "Cold delight turning an opponent's proudest ethical gesture into a legislative cudgel.",
                    "whole_life_pressure": "Coordinating May 19 Congressional House Energy & Commerce witness lists across NY, IL, PA, and TX.",
                    "sensory_perceptions": {"sight": "Konrad sitting silently six feet back behind his Bern wall", "hearing": "Bellamy voicing genuine fear of federal preemption", "touch_and_kinesthetics": "Smooth cloth cover of NEUP's book tucked cleanly under her arm", "smell": "Library oak", "taste": "Mint"},
                    "triggered_memories": ["Reading page 264 of NEUP's book on the Chicago flight and realizing Osei validated the 74.6% drop"],
                    "emotions": {"surface_emotion": "effortless courtroom composure", "hidden_underlying_emotion": "calculated confidence that Bellamy will flinch before Thursday closes"},
                    "needs": ["Keep PA and TX aligned behind the Four-State Preemption Act ahead of May 19"],
                    "intentions": "Brief Harrisburg's Senate Commerce staff tonight and return at 3:30 PM Thursday with her four-state brief.",
                    "internal_monologue": "Printing both sides of the page is charming in Cambridge. In Congress, a validated six-point chronic-care drop is a nine-figure preemption engine... Wait, keep that prose clean, it is a nine-figure legislative hammer.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact burning bright against NHAA's cropped citations.",
                    "whole_life_pressure": "Three days until May 1 Health Connector rates go live across 380,000 working adults.",
                    "sensory_perceptions": {"sight": "Bellamy's hand pausing over his brass pen", "hearing": "Rachel already planning tonight's small-group audit", "touch_and_kinesthetics": "Tight grip on her Chapter 176J docket edge", "smell": "Wet Boston air", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 171 winning Senator Pritchard by appealing to his institutional gavel rather than preaching"],
                    "emotions": {"surface_emotion": "fierce legal clarity", "hidden_underlying_emotion": "sharp realization that Harold Bellamy is winnable if they hand him uncropped arithmetic"},
                    "needs": ["Dissect NHAA's 9-12% small-group brief and lay Ferrara's uncropped 6-page dissent before Bellamy tomorrow at 3:30 PM"],
                    "intentions": "Work overnight with Rachel Solis and Martha Delgado on State Street.",
                    "internal_monologue": "Bellamy hates being pushed around by Harrisburg lobbyists. Give him uncropped Ferrara and real small-group proof tomorrow at three-thirty, and he will fight for all fifty states.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free observational clarity.",
                    "whole_life_pressure": "Sixteen days until May 14 Stowe defense.",
                    "sensory_perceptions": {"sight": "Konrad wholly calm six feet back watching his own book get waved in pink tabs", "hearing": "Claire and Rachel snapping into overnight focus", "touch_and_kinesthetics": "Dry leather strap of her satchel over her shoulder", "smell": "Old books and April rain", "taste": "Plain water"},
                    "triggered_memories": ["Beat 245 watching Konrad choose honest peer review without flinching"],
                    "emotions": {"surface_emotion": "quiet steady solidarity", "hidden_underlying_emotion": "warm pride that Konrad still does not regret printing both sides of the page"},
                    "needs": ["Take Konrad back across the river to Cambridge tonight for genuine rest before Thursday's double header"],
                    "intentions": "Walk back to the Red Line with Konrad while Nora heads to the library terminal to join Prof. Gert's Basel hash sweep.",
                    "internal_monologue": "Baumann at ten-thirty, O'Sullivan at two-forty-five, and not once did Konrad wish he had silenced Julian Ferrara. Tonight we close the door on Boston for ten hours.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Unpaid senior-fellow tenacity hunting active 2027 European consumer harm.",
                    "whole_life_pressure": "Working late at Montpelier's public terminal while Ruth saves supper.",
                    "sensory_perceptions": {"sight": "Basel's Beat 120 open export hashes lining up against a 2027 German-Swiss consumer credit filing", "hearing": "Rain drumming Montpelier's tall windows", "touch_and_kinesthetics": "Worn fountain pen circling k = 0.138", "smell": "Warm wool and library oak", "taste": "Cooled tea"},
                    "triggered_memories": ["Beat 77 finding Massachusetts's unsealed 2025 Appendix D"],
                    "emotions": {"surface_emotion": "quiet archival triumph", "hidden_underlying_emotion": "careful verification making sure the decimal holds before calling Nora"},
                    "needs": ["Verify Helvetia-Rhein Consumer Credit's active 2027 opt-out curve before dialing Cambridge at dawn"],
                    "intentions": "Cross-verify Helvetia-Rhein's public installment-plan dispute bulletins with Nora overnight.",
                    "internal_monologue": "Six of Zurich's seven 2024 commercial clients scrubbed clean in 2025. Client number seven, Helvetia-Rhein Consumer Credit, never turned the curve off.",
                    "offscreen_activity": "Identifies Helvetia-Rhein Consumer Credit in public European filings matching Basel's Beat 120 export hash and emails Nora the verification packet for overnight review.",
                },
            ],
        },
        "screenplay_beat": {"script": s260},
        "player_handoff": {
            "active_dilemma": "Wednesday night settles over Cambridge as Nora and Rachel run overnight audits across two continents while NEUP's hardcover rests beside Beat 16's card under your dormer lamp.",
            "prompt": "How do you meet Miriam back inside your quiet Cambridge guesthouse room tonight after watching both continents sharpen against your own printed pages?",
        },
    }))

    return beats


def build_beats_261_to_264() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 261-264 (Wed Apr 28 night -> Thu Apr 29 afternoon)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 261: Wed Apr 28, 2027 - 10:10 PM | Cambridge Guesthouse Room | "The Weight of an Honest Page"
    # =========================================================================
    p261 = (
        "Advancing seven hours and twenty-five minutes into rain-softened Wednesday night at 10:10 PM inside our "
        "top-floor Cambridge guesthouse room while Nora runs Basel's open hashes with Prof. Gert and Rachel audits "
        "small-group filings downtown cleanly on their side of my October 2028 Bern wall, I set NEUP's clothbound "
        "hardcover squarely beside Beat Sixteen's creased white index card and my intact Bern censure slip under the "
        "amber bedside lamp. Telling wholly trigger-free Miriam quietly that watching Meredith O'Sullivan wave pink "
        "tabs on Julian Ferrara's dissent stung for five seconds until I realized I would still print both sides of "
        "the page tomorrow, I click the reading desk dark and draw her warmly into my reach as she crosses the rug."
    )
    s261 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "April rain taps narrow dormer glass. Amber lamplight warms NEUP's clothbound book, Beat Sixteen's white card, and Konrad's intact Bern slip as Miriam sets her Stowe defense folder aside and steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_against_april_rain_on_dormer_glass",
                "atmosphere": "unhurried_equal_adult_closeness_before_twin_thursday_hearings",
            },
            cause="Konrad and Miriam close the door on Zurich and Washington for the night before Thursday's double header",
        ),
        "",
        "MIRIAM",
        "Look at you setting that navy hardcover right beside Beat Sixteen's creased card without one ounce of regret after watching Meredith O'Sullivan wave fifty pink-tabbed copies across Boston Public Library! Six months ago you walked into a rainy Vermont seminar wondering if smart rooms only obey gravity. Tonight you still refuse to silence a rival's honest math even when lobbyists weaponize it, AND you still looked at Christoph Baumann's eighteen Swiss students like real human beings instead of chess pieces.",
        "Now stop auditing both continents until sunrise and look straight at me instead. Come close beside the quilt and let me undo this dark cotton collar myself so my palms can rest warm right against your chest. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "quiet_steady_solidarity -> deeply_present_chosen_sensual_warmth",
                "physiological": "warm_even_breath_and_unhurried_pulse_against_konrad_in_lamplight",
            },
            cause="Wholly trigger-free Miriam initiates unhurried, deeply present adult closeness after Wednesday's twin pressures",
        ),
        "",
        "Her warm fingertips slide inside his open collar as she lifts her mouth slowly and deeply to his.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your lips stay warm across mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Feel how cleanly my breath steadies right beneath your fingertips when not one Swiss article, preemption bill, or fellowship deadline gets a key to this room? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me flush against your chest.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the light sweater cleanly off my shoulder and pull me down beside you onto the warm quilt.",
        "",
        "Folded knit rests over the painted chair as warm amber light holds their closeness beside rain-streaked glass. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "composed_dark_irony -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets aside both Thursday's hearings completely to meet Miriam in equal, unhurried intimacy",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this April night. Six and a half months from two secret coffees on a rainy ridge, and every single touch inside this room stays wholly chosen, wide awake, and unbought. Tomorrow morning we pour dark Sumatran coffee, face Claudia Steiner at eleven-fifteen, and answer Meredith O'Sullivan at three-thirty together. Tonight hold me close against you, kiss me slowly, and let Cambridge rain wait until dawn.",
    ])
    beats.append((p261, {
        "turn_metadata": {
            "beat_id": 261,
            "scene_title": "The Weight of an Honest Page",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-04-28T22:10:00Z",
            "in_world_day_label": "Wednesday, Apr 28, 2027 - 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 25 minutes",
            "calendar_check": "Advances monotonically +7h 25m from Beat 260 (Wed Apr 28 2:45 PM) to Wed Apr 28 10:10 PM.",
            "why_cut_here": "Delivers Chunk 19's first earned consenting-adult intimacy beat (50% non-graphic soft-erotic adult prose paired with Beat 262's crisp HBO fade-to-black), grounding Season 5's transatlantic pressure in genuine unrigged intimacy.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad wholly present beside her without rehearsing Thursday's twin hearings or wearing stoic armor",
                    "what_if_they_fail": "Letting two continents crowd out their unhurried bond ahead of May 14 and May 18 would surrender the exact freedom they fought six months to earn",
                    "why_now": "Wednesday April 28 night - ten hours before Thursday's dawn findings and twin 11:15 AM / 3:30 PM showdowns",
                },
                "value_charge_flip": "evening_tension: sharp_irony -> deeply_present_chosen_warmth",
                "active_opposition_and_clock": "Thu Apr 29 11:15 AM Bern Chair Claudia Steiner Consulate session + Thu Apr 29 3:30 PM NAIC Day Two.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Staying genuinely alive and unhurried together even while adversaries twist your honest book on one flank and eighteen Swiss students' stipends hang on the other.",
            "pressure_and_dilemma": "Claim ten honest hours of adult closeness without pretending Thursday's real costs have vanished.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Off-screen Nora finishes matching Basel's open 2021-2024 export hashes to Helvetia-Rhein Consumer Credit."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Off-screen Claire and Rachel audit Massachusetts small-group filings ahead of Thursday 3:30 PM."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Both Thursday hearings hinge on hard arithmetic rather than speeches", "Miriam remains 100% trigger-free and wholly autonomous ahead of May 14"],
                    "falsely_believes": ["Julian Ferrara will stay completely silent while NHAA crops his published dissent"],
                    "hides": ["Quiet tenderness knowing how much May 18's fellowship map weighs beneath Miriam's calm"],
                    "must_not_know": ["That Nora and Gert just confirmed Helvetia-Rhein Consumer Credit runs k = 0.138 live in April 2027"],
                    "nested_tom": ["Konrad knows Miriam values his total presence right now more than any defensive strategy"],
                },
                "npc_miriam": {
                    "knows": ["Konrad does not regret printing Ferrara's dissent honestly", "She has sixteen days until her Stowe defense"],
                    "falsely_believes": ["Tomorrow's Swiss Consulate hearing will be purely defensive against Baumann's Article 47 seal"],
                    "hides": ["How keenly she feels every quiet night together knowing May 18 could put an ocean between them"],
                    "must_not_know": ["What exact live 2027 Zurich client Nora will bring into the parlor at 8:15 AM"],
                    "nested_tom": ["Miriam knows Konrad truly honors Beat 16's card with zero scores kept"],
                },
            },
            "cause_and_effect": "Beat 260 O'Sullivan weaponizing Ferrara's printed dissent -> Because Konrad refuses both regret and defensive armor beside wholly trigger-free Miriam -> They share unhurried adult closeness renewing clarity ahead of Thursday's double header.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Spends the night anxiously debating Baumann and O'Sullivan or reassuring Konrad melodramatically.",
                    "original_chosen_reaction": "Affirms his refusal to silence Ferrara AND his humanity toward Baumann's eighteen Swiss students in two crisp sentences, then locks both continents out of the bedroom completely.",
                    "new_light_reframe": "Anchors Season 5's thematic core: honest craft and unbought adult love reinforce each other without theatrics.",
                    "voice_fingerprint_check": "Warm, direct, unsentimental adult sensuality ('every single touch inside this room stays wholly chosen, wide awake, and unbought').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total release of Zurich/Boston tension in unarmored mutual presence with Miriam.",
                    "whole_life_pressure": "Twin Thursday hearings at 11:15 AM and 3:30 PM waiting past dawn.",
                    "sensory_perceptions": {"sight": "Warm amber lamplight over Miriam's dark hair and Beat 16's creased card", "hearing": "Soft April rain on brick dormer glass and Miriam's even breath", "touch_and_kinesthetics": "Warmth of her palms at his chest and soft cotton beneath his hands", "smell": "Rain air and warm skin", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 249 celebrating NEUP's print lock in this exact Cambridge room"],
                    "emotions": {"surface_emotion": "deep unhurried tenderness", "hidden_underlying_emotion": "fierce quiet gratitude for a room that requires zero armor"},
                    "needs": ["Rest deeply beside Miriam before Thursday's 8:15 AM morning briefing"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free adult passion and grounded joy.",
                    "whole_life_pressure": "Stowe defense sixteen days away; May 18 choice quietly waiting.",
                    "sensory_perceptions": {"sight": "Konrad's calm unguarded gaze in amber bedside light", "hearing": "April drizzle on Cambridge slate", "touch_and_kinesthetics": "Warmth of his hands resting steady along her waist and spine", "smell": "Clean wool and rain", "taste": "Warmth of his kiss"},
                    "triggered_memories": ["Beat 16 retiring parlor tricks cleanly on the ridge"],
                    "emotions": {"surface_emotion": "warm unhurried passion", "hidden_underlying_emotion": "deep peace knowing neither of them will bend their craft or their honesty"},
                    "needs": ["Hold Konrad close through the quiet night until morning"],
                    "intentions": "Share unhurried intimacy and wake rested for Thursday morning coffee.",
                    "internal_monologue": "Not one string, not one regret, and not one secret left under this lamp. Let Zurich and Washington wait outside in the rain until eight-fifteen.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule culminating in an overnight breakthrough.",
                    "whole_life_pressure": "Third espresso beside Montpelier's remote archive terminal.",
                    "sensory_perceptions": {"sight": "Helvetia-Rhein Consumer Credit's public 2027 installment opt-out curve matching k = 0.138", "hearing": "Keyboard keys clicking crisp in her quiet room", "touch_and_kinesthetics": "Chilled fingers warming around her mug", "smell": "Espresso", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 146 proving Rotterdam's three staggered waves overnight"],
                    "emotions": {"surface_emotion": "sharp quiet triumph", "hidden_underlying_emotion": "relief that six of Zurich's seven clients truly scrubbed clean, sparing innocent labs"},
                    "needs": ["Bring the verified Helvetia-Rhein packet to Konrad and Miriam at 8:15 AM before Claudia Steiner's 11:15 AM Consulate session"],
                    "intentions": "Print three clean copies of the Helvetia-Rhein match and walk over to Cambridge parlor at dawn.",
                    "internal_monologue": "Six clean clients stay protected under Article Forty-Seven, and client number seven, Helvetia-Rhein Consumer Credit, is still running zero-point-one-three-eight live in April 2027.",
                    "offscreen_activity": "Completes cross-verification with Prof. Gert isolating Helvetia-Rhein Consumer Credit as the lone live 2027 user of Zurich's 2024 behavioral opt-out curve.",
                },
            ],
        },
        "screenplay_beat": {"script": s261},
        "player_handoff": {
            "active_dilemma": "Ten hours later, crisp Thursday morning sun breaks over Cambridge three hours before Dr. Claudia Steiner convenes the Swiss Consulate video session and seven hours before NAIC Day Two.",
            "prompt": "How do you cut cleanly to 8:15 AM Thursday morning over Briggs dark Sumatran coffee as Nora arrives with Prof. Gert on speaker and Claire calls from State Street?",
        },
    }))

    # =========================================================================
    # BEAT 262: Thu Apr 29, 2027 - 8:15 AM | Cambridge Guesthouse Parlor | "The Seventh Client"
    # =========================================================================
    p262 = (
        "Cutting cleanly across a ten-hour-and-five-minute overnight fade-to-black into rain-washed Thursday morning "
        "at 8:15 AM, April twenty-ninth inside our sunlit Cambridge guesthouse parlor, I pour fresh Briggs dark "
        "Sumatran coffee beside the face-up store receipt, Beat Sixteen's creased white index card, NEUP's clothbound "
        "hardcover, and my intact October 2028 Bern censure slip as Miriam joins me in her warm cream cardigan. "
        "Opening the door for Dr. Nora Lindholm carrying two freshly printed European hash charts while Prof. Gert "
        "connects live from Montpelier's public archive and Claire Hargrove and Dr. Rachel Solis dial in from State "
        "Street, I step cleanly two paces back behind my unpaid author rail and listen as two overnight breakthroughs "
        "reshape both Thursday showdowns."
    )
    s262 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Thursday sun gleams off wet Cambridge brick. Wearing her cream wool cardigan, Miriam sets steaming dark Sumatran mugs beside NEUP's hardcover as Nora spreads two European hash charts while Gert, Claire, and Rachel connect live on speaker and Konrad steps two paces back. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_helvetia_rhein_provenance_audit",
            magnitude=50,
            changes={
                "ownership_possession": "npc_nora_and_prof_gert_verified_six_university_open_packet",
                "spatial_location": "cambridge_guesthouse_parlor_oak_table",
                "functional_or_digital_state": "isolates_six_clean_2024_zurich_clients_while_identifying_client_seven_helvetia_rhein_consumer_credit_running_k_0_138_live_in_april_2027",
            },
            cause="Nora and Prof. Gert match Basel's open Beat 120 export hashes to Helvetia-Rhein Consumer Credit's active 2027 European installment portals",
        ),
        "",
        "NORA",
        "Eight-fifteen, hot Sumatran pouring clean, and Christoph Baumann is about to owe us a very quiet thank-you alongside a very hard morning! Arthur and I ran Basel's open December fourth restitution hashes against every public European registry touching Zurich's seven unindicted 2024 commercial clients! Good news for Baumann's eighteen innocent Zurich doctoral fellows: SIX of those seven clients, both transit boards, all three pension funds, and one credit co-op, scrubbed Zurich's behavioral friction cleanly out of production back in 2025!",
        "Now turn to tab two for client number SEVEN: Helvetia-Rhein Consumer Credit, operating working-adult installment plans across Germany, Austria, and Switzerland! Their public 2027 portal still triggers a three-click payment-deferral opt-out cliff at k equals ZERO-POINT-ONE-THREE-EIGHT, matching Martin Lindqvist's 2024 export signature to three decimal places! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora's cross-border provenance audit pinpoints live 2027 consumer harm at Helvetia-Rhein while sparing the six scrubbed clients",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Morning, Cambridge! Pension still permanently gone, Tobias still cleanly off-case up in Burlington, and notice the sheer surgical mercy of what Nora just proved: Dr. Claudia Steiner does NOT have to burn six scrubbed European contracts or bankrupt eighteen innocent Zurich students! She only has to lift Article Forty-Seven on client number seven, Helvetia-Rhein Consumer Credit!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And wait until you hear what landed on Massachusetts Division of Insurance's public comment portal at seven-twenty this morning, Claire and Miriam! Zero backroom calls, zero deals: JULIAN FERRARA HIMSELF filed a crisp two-paragraph public letter! Read his exact sentence aloud: 'The National Healthcare Actuarial Alliance cropped my published six-page New England University Press dissent to omit my explicit confirmation of a thirteen-point-eight-percent shift-worker ER surge under punitive copay walls and my endorsement of open voluntary multi-comorbidity outreach.'",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Julian Ferrara just undercut Meredith O'Sullivan in plain public daylight without us even dialing his number! Better still, Rachel audited Massachusetts's public small-group rate filings overnight: our May first zero-surcharge Health Connector rates carry ZERO nine-to-twelve-percent premium shock! Meet us at Boston Public Library at three-thirty sharp after Claudia Steiner's eleven-fifteen Consulate session; Konrad stays behind his six-foot rail, and we hand Harold Bellamy uncropped truth! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire pairs Ferrara's public DOI objection with Rachel's verified small-group rate audit ahead of 3:30 PM NAIC Day Two",
        ),
        "",
        "MIRIAM",
        "Six scrubbed Zurich clients spared, Helvetia-Rhein caught live at zero-point-one-three-eight, AND Julian Ferrara defending both sides of his own printed page before breakfast! Finish your Sumatran warm, Konrad; eleven-fifteen at Kendall Square Consulate, we show Bern Chair Claudia Steiner surgical daylight!",
    ])
    beats.append((p262, {
        "turn_metadata": {
            "beat_id": 262,
            "scene_title": "The Seventh Client",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-04-29T08:15:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "Advances monotonically +10h 05m via crisp HBO fade-to-black from Beat 261 (Wed Apr 28 10:10 PM) to Thu Apr 29 8:15 AM.",
            "why_cut_here": "Delivers two earned, non-cartoonish morning breakthroughs: Nora and Gert isolate Helvetia-Rhein Consumer Credit (sparing 6 scrubbed Zurich clients!) AND Julian Ferrara publicly objects to NHAA cropping his published NEUP 6-page dissent, paying off Beat 245's honest publication.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora and Claire need surgical proof that protects innocent Zurich students AND stops O'Sullivan's preemption bill before Thursday's 11:15 AM and 3:30 PM clocks",
                    "what_if_they_fail": "Claudia Steiner seals Helvetia-Rhein inside Article 47 AND Harold Bellamy bows to NHAA's 9-12% small-group scare",
                    "why_now": "Thursday April 29 morning - three hours before Bern Chair Claudia Steiner's Consulate video session and seven hours before NAIC Day Two",
                },
                "value_charge_flip": "dual_defense: back_footed -> surgical_empirical_leverage",
                "active_opposition_and_clock": "Thu Apr 29 11:15 AM Swiss Consulate (3h) + Thu Apr 29 3:30 PM NAIC Day Two (7h 15m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Translating overnight empirical discoveries into binding institutional standards before two skeptical veterans (Claudia Steiner and Harold Bellamy) without breaching Swiss Article 47 or Konrad's Oct 2028 Bern rail.",
            "pressure_and_dilemma": "Even with Helvetia-Rhein caught at k = 0.138 and Ferrara objecting publicly, neither Claudia Steiner nor Harold Bellamy will act on preliminary notes unless bound to verifiable public-harm thresholds.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Fires cleanly, narrowing Zurich's archive fight onto active 2027 client Helvetia-Rhein while protecting the six scrubbed clients."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires as Ferrara's public DOI letter and Rachel's small-group audit arm Claire for 3:30 PM."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Six of Zurich's seven unindicted 2024 clients scrubbed clean in 2025", "Client seven, Helvetia-Rhein Consumer Credit, still runs k = 0.138 in April 2027", "Julian Ferrara publicly objected on Massachusetts DOI's portal to NHAA cropping his NEUP dissent"],
                    "falsely_believes": ["Baumann will welcome sparing six of his seven commercial sponsors once he sees Helvetia-Rhein's active curve"],
                    "hides": ["Quiet vindication that printing Julian Ferrara's honest dissent paid off in authentic scholarly honor"],
                    "must_not_know": ["That Helvetia-Rhein is one of Zurich's two largest departmental grant donors"],
                    "nested_tom": ["Konrad knows Claudia Steiner will respect surgical statutory targeting far more than blanket indignation"],
                },
                "npc_nora": {
                    "knows": ["Helvetia-Rhein runs k = 0.138 live across Germany, Austria, and Switzerland", "Six other 2024 Zurich clients scrubbed clean in 2025"],
                    "falsely_believes": ["Showing Helvetia-Rhein's public curve at 11:15 AM will settle Article 47 quickly"],
                    "hides": ["Genuine relief she will not hurt eighteen innocent Zurich students over clean contracts"],
                    "must_not_know": ["That Baumann will threaten a Swiss academic-defamation preservation notice if she publishes before banking-secrecy verification"],
                    "nested_tom": ["Nora believes Dr. Claudia Steiner will lift Article 47 strictly on Helvetia-Rhein once confronted with active 2027 harm"],
                },
            },
            "cause_and_effect": "Beat 261 overnight rest while Nora, Gert, and Rachel audit -> Because Nora isolates Helvetia-Rhein (sparing 6 clean clients) and Ferrara publicly rebukes NHAA for cropping his NEUP dissent -> Both 11:15 AM and 3:30 PM hearings flip onto sharp empirical grounds.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Gloats that all seven Swiss companies are secretly corrupt.",
                    "original_chosen_reaction": "Explicitly clears six of the seven unindicted Zurich clients first, protecting innocent Zurich students while locking surgically onto client seven, Helvetia-Rhein Consumer Credit.",
                    "new_light_reframe": "Demonstrates Nora's Season 5 maturity: real open econometrics clears honest actors just as rigorously as it exposes hidden friction.",
                    "voice_fingerprint_check": "Crisp, gleefully precise econometric candor ('Christoph Baumann is about to owe us a very quiet thank-you alongside a very hard morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested focus honoring his intact October 2028 Bern censure and watching honest Season 4 choices bear real fruit.",
                    "whole_life_pressure": "Heading back into Kendall Square's Swiss Consulate birch hearing room at 11:15 AM for the first time since Beat 120.",
                    "sensory_perceptions": {"sight": "Steaming Briggs coffee beside NEUP's hardcover and Nora's clean green-and-red client table", "hearing": "Rachel reading Julian Ferrara's sharp two-paragraph DOI objection aloud", "touch_and_kinesthetics": "Warm ceramic mug and cool wood rail two paces back", "smell": "Dark Sumatran roast and wet spring air", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel's noon ruling inside this exact Kendall Square Consulate", "Beat 245 printing Julian Ferrara's dissent cleanly"],
                    "emotions": {"surface_emotion": "quiet lucid readiness", "hidden_underlying_emotion": "deep satisfaction seeing Julian Ferrara act like a true scholar rather than a corporate prop"},
                    "needs": ["Put Dr. Annika Vogel's primary-provenance standard cleanly onto Dr. Claudia Steiner's docket at 11:15 AM without asking a single day off October 2028"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free rested clarity; amused admiration for Julian Ferrara refusing to be cropped.",
                    "whole_life_pressure": "Fifteen days to May 14 defense.",
                    "sensory_perceptions": {"sight": "Konrad resting calm beside Beat 16's white card", "hearing": "Prof. Gert chuckling over speaker about surgical mercy", "touch_and_kinesthetics": "Warm cream wool cuff over her wrist", "smell": "Fresh dark Sumatran", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 250 Ferrara walking onto their Cambridge doorstep carrying his six-page dissent"],
                    "emotions": {"surface_emotion": "bright morning warmth", "hidden_underlying_emotion": "quiet joy seeing how honestly printing both sides of the page just protected them"},
                    "needs": ["Accompany Konrad and Nora to Kendall Square Consulate at 11:15 AM and BPL at 3:30 PM"],
                    "intentions": "Pack her coat and defense notes cleanly ahead of the 11:15 AM Consulate session.",
                    "internal_monologue": "Julian Ferrara called out Meredith O'Sullivan on Massachusetts's own docket before breakfast. Turns out treating a rival like a real scholar pays dividends no trick ever could.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule running with razor surgical precision.",
                    "whole_life_pressure": "Running on four hours of sleep and two double espressos.",
                    "sensory_perceptions": {"sight": "Six green checks and one bold red k = 0.138 line on her printed sheet", "hearing": "Gert confirming Tobias stayed spotless up in Burlington", "touch_and_kinesthetics": "Warm coffee mug steady in her grip", "smell": "Dark roast Sumatran", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 259 Baumann throwing eighteen Swiss PhD stipends onto oak"],
                    "emotions": {"surface_emotion": "crisp electric focus", "hidden_underlying_emotion": "proud certainty that she solved Baumann's dilemma without swinging a blunt club"},
                    "needs": ["Present the Helvetia-Rhein proof cleanly before Dr. Claudia Steiner at 11:15 AM"],
                    "intentions": "Walk to Kendall Square Consulate with Konrad and Miriam and put tab two straight onto Bern's video table.",
                    "internal_monologue": "Six scrubbed clients stay sealed and safe. Client seven, Helvetia-Rhein, is still squeezing European workers in April 2027. Beat that, Article Forty-Seven.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claudia_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Austere Swiss federal statutory discipline; allergic to political bargains and fiercely respectful of Annika Vogel's primary-provenance record.",
                    "whole_life_pressure": "Reviewing Baumann's Article 47 closure brief at 17:15 CET in Bern before opening the Cambridge video bridge.",
                    "sensory_perceptions": {"sight": "Konrad's intact October 2028 censure file lying beside Baumann's early-commutation petition", "hearing": "Bern federal palace bells chiming across the Aare", "touch_and_kinesthetics": "Heavy steel pen over statutory Article 47 margins", "smell": "Crisp Bern office paper", "taste": "Plain mineral water"},
                    "triggered_memories": ["Reading Dr. Annika Vogel's December 4 written ruling upholding October 2028 without compromise"],
                    "emotions": {"surface_emotion": "glacial statutory impartiality", "hidden_underlying_emotion": "cold disdain for Zurich trying to trade Konrad's censure months for archive silence"},
                    "needs": ["Enforce both Konrad's intact October 2028 censure AND Article 47's exact statutory boundary without bending to either side"],
                    "intentions": "Convene the 11:15 AM Eastern / 17:15 CET video session strictly on Swiss federal law.",
                    "internal_monologue": "First I reject Zurich's improper early-commutation trade outright. Then Dr. Lindholm shows me whether active 2027 public harm actually pierces Article Forty-Seven, or this archive closes cleanly.",
                    "offscreen_activity": "Prepares Bern's 2028 Censure-Review Commission docket ahead of the 11:15 AM Eastern transatlantic video session.",
                },
            ],
        },
        "screenplay_beat": {"script": s262},
        "player_handoff": {
            "active_dilemma": "Three hours later inside the stark birch hearing room of Kendall Square's Swiss Consulate General, Bern Commission Chair Dr. Claudia Steiner opens the live video session with Dr. Christoph Baumann seated opposite you.",
            "prompt": "How do you present your intact October 2028 censure order without asking a single day off while Nora places Helvetia-Rhein's active 2027 harm proof before Dr. Claudia Steiner?",
        },
    }))

    # =========================================================================
    # BEAT 263: Thu Apr 29, 2027 - 11:15 AM | Swiss Consulate Hearing Room | "The Third-Party Harm Threshold"
    # =========================================================================
    p263 = (
        "Advancing three hours to 11:15 AM Thursday inside the stark pale-birch hearing room of the Swiss Consulate "
        "General in Kendall Square, I place my intact October 2028 Bern censure slip (seventeen and a half honest "
        "months still untouched, zero early commutation sought) squarely face-up beside Dr. Annika Vogel's December "
        "fourth written provenance ruling as Bern 2028 Censure-Review Commission Chair Dr. Claudia Steiner opens the "
        "live video bridge from Bern opposite Dr. Christoph Baumann, Dr. Nora Lindholm, and wholly trigger-free "
        "Miriam. After Steiner formally rejects Zurich's early-commutation trade yet cites Swiss Commercial Secrecy "
        "Article Forty-Seven to protect unindicted 2024 clients, I speak strictly as an unpaid censured scholar once "
        "Nora lays Helvetia-Rhein Consumer Credit's active 2027 curve onto the table: challenging Steiner's federal "
        "commission pride under Annika Vogel's provenance rule to spare the six scrubbed clients cleanly while lifting "
        "Article Forty-Seven for any 2024 export lineage verified to be inflicting live 2027 consumer harm."
    )
    s263 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - LATE MORNING",
        "",
        "Bright April light crosses pale Swiss birch. On the crisp wall screen from Bern sits Commission Chair Dr. Claudia Steiner, fifty-nine, silver hair pinned severe above a slate blazer, facing Baumann, Konrad, Nora, and Miriam. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claudia_steiner",
            magnitude=50,
            changes={
                "location": "bern_2028_censure_commission_chamber_video_bridge",
                "age": 59,
                "role": "bern_2028_censure_review_commission_chair",
                "emotional": "glacial_statutory_impartiality -> sharp_federal_accountability",
            },
            cause="Steiner rejects early commutation cleanly yet enforces Swiss Article 47 until confronted with Helvetia-Rhein's active 2027 curve",
        ),
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Record open at eleven-fifteen Eastern, seventeen-fifteen Bern time, Censure-Review Commission Docket 2028-09. Ruling One is immediate and final: Zurich's proposal to commute Mr. Konrad Lindner's remaining seventeen and a half months early in exchange for sealed archive closure is REJECTED as improper statutory bargaining! Mr. Lindner's October 2028 censure stays one hundred percent intact without a single day removed, and I note Mr. Lindner himself refused that bargain on sight.",
        "Ruling Two addresses Dr. Christoph Baumann's Article Forty-Seven petition. Under Swiss federal commercial secrecy, this Commission will NOT unseal seven unindicted 2024 corporate client rosters merely to satisfy American academic curiosity!",
        "",
        "DR. CHRISTOPH BAUMANN",
        "Thank you, Madam Chair! Eighteen innocent junior Zurich fellows depend on Article Forty-Seven protecting those seven unindicted sponsors! Dr. Lindholm's Six-University crusade has no standing to bankrupt a restructured Swiss department!",
        "",
        "Nora slides her printed Six-University provenance chart directly under the consular document camera, calm and razor-dry.",
        "",
        "NORA",
        "Check tab one before you shout, Dr. Baumann: my cross-border audit CLEARS SIX of your seven 2024 clients cleanly! Both transit boards, all three pension funds, and one credit co-op scrubbed Lindqvist's friction in 2025. Keep all six sealed under Article Forty-Seven and keep your eighteen students funded!",
        "Now zoom onto tab two, Madam Chair: client number SEVEN, Helvetia-Rhein Consumer Credit! Using wholly public 2027 European installment portals matched against Basel's open Beat One-Twenty export hash, Helvetia-Rhein is STILL running a three-click payment-deferral opt-out cliff at k equals ZERO-POINT-ONE-THREE-EIGHT across working adults in Germany, Austria, and Switzerland RIGHT NOW!",
        "",
        "All color leaves Baumann's cheekbones as Steiner leans forward over her Bern screen, weighing Konrad's quiet unpaid appeal to Dr. Annika Vogel's primary-provenance standard. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_third_party_harm_threshold",
            trigger_id="trg_bern_third_party_harm_threshold",
            targets=["npc_claudia_steiner"],
            magnitude=75,
            changes={
                "name": "The Third-Party Harm Threshold",
                "activation_status": "active",
                "condition": "Whenever an independent Six-University or public European audit verifies live 2027 downstream consumer harm traceable to any 2024 Zurich behavioral-export client outside Martin Lindqvist's indicted Boston/New Haven pair, Dr. Claudia Steiner's federal statutory duty compels her to lift Swiss Article 47 client-roster secrecy for that specific export lineage rather than signing Zurich's Sealed 2024 Archive Closure.",
                "exceptions": [
                    "Strictly protects unharmed 2024 commercial clients that demonstrably retired Zurich behavioral-friction modules prior to 2026, preserving innocent departmental funding",
                    "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure by a single day or granting him any Swiss fee or institutional favor"
                ],
                "hard_invariants": [
                    "Dr. Claudia Steiner acts strictly on verifiable Swiss federal statutory provenance without political bargaining or early commutation",
                    "Cannot be dissolved until Bern's 2028 Commission resolves Helvetia-Rhein's 2024 export lineage in open public proceedings"
                ],
                "intensity_driver": "helvetia_rhein_live_2027_k_0_138_vs_zurich_18_student_grant_clawback",
                "cooldown_or_timer_hours": 528.0,
            },
            cause="Konrad invokes Annika Vogel's Beat 120 provenance rule beside Nora's surgical 6-clean-vs-1-live Helvetia-Rhein audit, binding Steiner to a 22-day public-harm threshold",
        ),
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Six scrubbed clients spared cleanly, and ONE active client potentially inflicting live 2027 harm across three European countries... Mr. Lindner, citing Annika Vogel's December fourth provenance ruling while asking zero days off October 2028 hits straight at this Commission's statutory mandate! Hear my formal twenty-two-day Verification Order, closing THURSDAY, MAY TWENTY-FIRST: Article Forty-Seven remains intact for all six scrubbed clients! Yet if Dr. Lindholm produces verifiable European regulatory proof of live 2027 consumer harm at Helvetia-Rhein Consumer Credit by May twenty-first, I LIFT Article Forty-Seven on that 2024 export lineage in full daylight! Session recessed!",
        "",
        "Baumann shuts his leather folio sharply, his voice dropping tight and grim strictly for Nora and Konrad as the Bern screen dims.",
        "",
        "DR. CHRISTOPH BAUMANN",
        "You think sparing six clients saved my department, Dr. Lindholm? Helvetia-Rhein Consumer Credit and its parent syndicate underwrite TWO-POINT-FOUR MILLION SWISS FRANCS of Zurich's restructured graduate payroll! Publish unverified portal estimates naming them before May twenty-first, and Zurich's counsel files a Swiss preservation notice against your Six-University server by Saturday!",
    ])
    beats.append((p263, {
        "turn_metadata": {
            "beat_id": 263,
            "scene_title": "The Third-Party Harm Threshold",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-04-29T11:15:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours",
            "calendar_check": "Advances monotonically +3h 00m from Beat 262 (Thu Apr 29 8:15 AM) to Thu Apr 29 11:15 AM.",
            "why_cut_here": "Plants Season 5 Act I Trigger #1 (`trg_bern_third_party_harm_threshold` on Bern Chair Dr. Claudia Steiner) with a surgical 22-day May 21 clock sparing six scrubbed clients, right as Baumann reveals the brutal twist: Helvetia-Rhein underwrites 2.4M CHF of Zurich's graduate payroll!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora and Konrad want Steiner to carve active 2027 harm out of Article 47 while Baumann wants to stop Helvetia-Rhein from pulling 2.4M CHF of Zurich graduate stipends",
                    "what_if_they_fail": "Helvetia-Rhein seals its 2024 export lineage forever OR Zurich's 18 junior doctoral fellows lose 2.4M CHF in payroll",
                    "why_now": "Thursday April 29 11:15 AM - Steiner's ruling locks a 22-day Bern verification clock to Thursday May 21",
                },
                "value_charge_flip": "zurich_dilemma: blanket_clash -> surgical_2_4m_chf_payroll_razor",
                "active_opposition_and_clock": "Thu May 21 Bern Commission Open Verification Cutoff (22 days) + Baumann's Saturday Swiss defamation notice + Thu Apr 29 3:30 PM NAIC Day Two (4h 15m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Even sparing six clean clients does not save Baumann's eighteen junior PhD stipends because the lone live-harm offender, Helvetia-Rhein, funds 2.4 million Swiss francs of Zurich's restructured payroll.",
            "pressure_and_dilemma": "Nora has 22 days to verify Helvetia-Rhein's active 2027 harm via formal European regulatory records without triggering a Swiss defamation freeze or abandoning honest daylight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Collides directly with Steiner's Article 47 shield and locks onto Helvetia-Rhein's May 21 Bern clock."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel wait across the river at BPL for 3:30 PM NAIC Day Two."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "firing", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Newly planted via Beat 120 Vogel provenance callback; locks 22-day May 21 Bern docket sparing 6 clean clients while keeping Oct 2028 strictly intact."},
            ],
            "who_knows_what": {
                "npc_claudia_steiner": {
                    "knows": ["Konrad refused early commutation and asks zero days off October 2028", "Six Zurich clients scrubbed clean in 2025", "Nora's preliminary cross-border match flags Helvetia-Rhein running k = 0.138 in April 2027"],
                    "falsely_believes": ["Sparing six clean clients removes Baumann's core departmental payroll risk"],
                    "hides": ["Quiet respect for Konrad honoring Annika Vogel's December 4 order to the letter"],
                    "must_not_know": ["That Helvetia-Rhein alone underwrites 2.4M CHF of Zurich's restructured graduate payroll"],
                    "nested_tom": ["Steiner knows Nora will now have to produce formal European regulatory proof, not just scraped portal estimates, to pierce Article 47 by May 21"],
                },
                "npc_christoph_baumann": {
                    "knows": ["Steiner locked a May 21 verification clock specifically targeting Helvetia-Rhein", "Helvetia-Rhein's syndicate underwrites 2.4M CHF of Zurich's graduate payroll"],
                    "falsely_believes": ["Threatening a Swiss preservation notice will slow Nora past May 21 while Helvetia-Rhein invokes banking secrecy"],
                    "hides": ["Bitter disgust realizing his largest departmental donor actually kept Lindqvist's opt-out friction running"],
                    "must_not_know": ["That public German BaFin aggregate bulletins sit completely outside Swiss banking secrecy"],
                    "nested_tom": ["Baumann realizes Konrad and Nora genuinely tried to spare his innocent students and hit the single donor that still hurts Zurich worst"],
                },
            },
            "cause_and_effect": "Beat 262 Helvetia-Rhein match -> Because Nora clears 6 clients and Konrad invokes Annika Vogel's Beat 120 provenance rule -> Steiner plants trg_bern_third_party_harm_threshold (May 21 cutoff) while Baumann exposes Helvetia-Rhein's 2.4M CHF stranglehold on Zurich's payroll.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claudia_steiner",
                    "obvious_cliche_reaction": "Immediately unseals all of Zurich's records in dramatic outrage.",
                    "original_chosen_reaction": "Rejects early commutation coldly, upholds Article 47 for the six scrubbed clients, and sets a strict 22-day May 21 regulatory-proof bar specifically for Helvetia-Rhein.",
                    "new_light_reframe": "Maintains Swiss judicial realism matching Dr. Annika Vogel's Beat 120 discipline.",
                    "voice_fingerprint_check": "Severe Swiss administrative precision ('improper statutory bargaining', 'merely to satisfy American academic curiosity').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere calm inside Kendall Square's birch room where Vogel dismissed Article 12 five months ago; zero desire to cut a single day off October 2028.",
                    "whole_life_pressure": "Four hours and fifteen minutes until NAIC Day Two across the river at Boston Public Library.",
                    "sensory_perceptions": {"sight": "Claudia Steiner's severe Bern profile beside his intact October 2028 slip on pale birch", "hearing": "Baumann's low, desperate revelation about 2.4 million Swiss francs", "touch_and_kinesthetics": "Cool smooth birch tabletop beneath his open fingers", "smell": "Clean Swiss floor wax and rain air", "taste": "Faint coffee"},
                    "triggered_memories": ["Beat 120 sitting at this exact birch table hearing Vogel affirm October 2028"],
                    "emotions": {"surface_emotion": "grave unblinking poise", "hidden_underlying_emotion": "sober pity watching Baumann trapped by the one donor that never cleaned its code"},
                    "needs": ["Cross to BPL Civic Annex by 3:30 PM to back Claire and Rachel strictly from behind his six-foot rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claudia_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "trg_bern_third_party_harm_threshold newly anchored straight onto her Swiss federal statutory pride.",
                    "whole_life_pressure": "Coordinating parallel Bern federal audit dockets ahead of late May.",
                    "sensory_perceptions": {"sight": "Nora's clean six-green-one-red provenance chart under the camera", "hearing": "Konrad calmly refusing early commutation without theatrics", "touch_and_kinesthetics": "Heavy stamp pressing onto Docket 2028-09", "smell": "Crisp archival folders", "taste": "Plain water"},
                    "triggered_memories": ["Dr. Annika Vogel's December 4 note praising Konrad's refusal to beg for a weather recess"],
                    "emotions": {"surface_emotion": "unyielding statutory rigor", "hidden_underlying_emotion": "quiet determination not to let Article 47 hide active 2027 European harm"},
                    "needs": ["Hold both parties strictly to verifiable European regulatory proof by May 21"],
                    "intentions": "Log the 22-day Verification Order onto Bern's official docket.",
                    "internal_monologue": "Mr. Lindner did not ask for a single day off October 2028, and Dr. Lindholm spared six clean Swiss contracts. Bring me formal European regulatory proof by May twenty-first, and Helvetia-Rhein opens.",
                },
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered dread realizing the lone guilty client is his department's 2.4M CHF financial anchor.",
                    "whole_life_pressure": "Flying back to Zurich tonight to face his rectorate and Helvetia-Rhein's syndicate lawyers.",
                    "sensory_perceptions": {"sight": "Steiner's screen blinking dark after locking May 21", "hearing": "His own strained voice warning Nora about Swiss preservation notices", "touch_and_kinesthetics": "Tight leather handle of his folio", "smell": "Cold rain outside Kendall glass", "taste": "Bitter bile"},
                    "triggered_memories": ["Signing Helvetia-Rhein's 2026 renewal thinking Martin's old code was long dead"],
                    "emotions": {"surface_emotion": "tense defensive chill", "hidden_underlying_emotion": "sick fury at Helvetia-Rhein for lying to Zurich about retiring Page 17's curve"},
                    "needs": ["Buy time until May 21 and keep Zurich's preservation notice ready if Nora publishes raw estimates"],
                    "intentions": "Notify Zurich legal counsel immediately before boarding his evening Swiss flight.",
                    "internal_monologue": "Of all seven clients, it had to be Helvetia-Rhein, two point four million francs of graduate stipends. If Dr. Lindholm proves active harm with official European data, my students pay for a syndicate's lie.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule locked tight onto May 21.",
                    "whole_life_pressure": "Now facing a threatened Saturday Swiss preservation notice on her Six-University server.",
                    "sensory_perceptions": {"sight": "Baumann's pale cheeks confirming Helvetia-Rhein is a direct hit", "hearing": "Steiner setting Thursday May 21 on official Bern record", "touch_and_kinesthetics": "Printed chart folded crisp inside her binder", "smell": "Birch wood", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 145 finding Rotterdam's open public court dockets outside EU Article 14"],
                    "emotions": {"surface_emotion": "cold razor focus", "hidden_underlying_emotion": "sober realization that she needs public European agency data, not scraped guesses"},
                    "needs": ["Cross to BPL at 3:30 PM first, then locate official European regulatory records on Helvetia-Rhein"],
                    "intentions": "Stand beside Claire and Rachel at 3:30 PM while planning her German-Austrian regulatory query.",
                    "internal_monologue": "Two point four million francs explains everything. Now I know why Baumann flew across an ocean, and why Claudia Steiner needs official European regulatory proof instead of my portal trace.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sees the exact human trap Baumann just stepped into.",
                    "whole_life_pressure": "Fifteen days to her May 14 Stowe defense.",
                    "sensory_perceptions": {"sight": "Konrad's intact Bern slip resting flat beside Annika Vogel's ruling", "hearing": "Baumann's voice cracking half an inch over 2.4 million francs", "touch_and_kinesthetics": "Warm wool scarf around her neck", "smell": "Rain air through the Consulate foyer", "taste": "Plain water"},
                    "triggered_memories": ["Beat 120 watching Konrad walk out of this exact room cleared of Article 12 with his 2028 censure honored"],
                    "emotions": {"surface_emotion": "steady unruffled resolve", "hidden_underlying_emotion": "quiet sorrow for Baumann paired with total pride in Konrad"},
                    "needs": ["Walk across to Copley Square for NAIC Day Two at 3:30 PM"],
                    "intentions": "Keep everyone grounded over lunch before facing Meredith O'Sullivan and Harold Bellamy.",
                    "internal_monologue": "Steiner kept October 2028 untouched and gave us May twenty-first. Now let us cross the river and show Harold Bellamy both sides of Julian Ferrara's printed page.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harold_bellamy",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-five years of Pennsylvania state-regulatory pride bristling under Harrisburg Senate phone calls.",
                    "whole_life_pressure": "Reading Julian Ferrara's 7:20 AM Massachusetts DOI objection right beside Meredith O'Sullivan's four-state preemption bill.",
                    "sensory_perceptions": {"sight": "Two stark paragraphs from Julian Ferrara printed on his Copley hotel blotter", "hearing": "Harrisburg lobbyists leaving a third voicemail", "touch_and_kinesthetics": "Brass pen tapping steady rhythm against oak", "smell": "Hotel coffee", "taste": "Black roast"},
                    "triggered_memories": ["Twenty-five years auditing life and health pools without letting trade groups write Pennsylvania law"],
                    "emotions": {"surface_emotion": "dry weathered skepticism", "hidden_underlying_emotion": "growing anger that O'Sullivan handed him a cropped citation yesterday"},
                    "needs": ["Hear Massachusetts's uncropped proof at 3:30 PM and test whether a Six-State Model Floor can beat preemption"],
                    "intentions": "Convene NAIC Day Two at 3:30 PM sharp inside BPL Civic Annex.",
                    "internal_monologue": "Meredith O'Sullivan handed me fifty pink-tabbed hardcovers yesterday and forgot to tell me Julian Ferrara himself objects to her cropping his dissent. Let us hear what she says at three-thirty.",
                    "offscreen_activity": "Prints Julian Ferrara's 7:20 AM Massachusetts DOI public objection ahead of chairing NAIC Day Two at 3:30 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s263},
        "player_handoff": {
            "active_dilemma": "Four hours later inside Boston Public Library's Civic Annex, NAIC Day Two convenes as Meredith O'Sullivan unveils a May 19 Congressional House Energy & Commerce hearing date while Commissioner Harold Bellamy weighs whether to fold or fight.",
            "prompt": "How do you hold your six-foot stone windowsill rail at 3:30 PM when Harold Bellamy looks straight back at you as the unpaid author of NEUP's book?",
        },
    }))

    # =========================================================================
    # BEAT 264: Thu Apr 29, 2027 - 3:30 PM | Boston Public Library Civic Annex | "The Cropped Dissent"
    # =========================================================================
    p264 = (
        "Advancing four hours and fifteen minutes across Boston to 3:30 PM Thursday inside Boston Public Library's "
        "green-lamped Civic Annex for Day Two of the NAIC Six-State Open Actuarial Standard Working Group, I keep my "
        "coat buttoned and sit cleanly six full feet back along the cold stone windowsill beside my intact October "
        "2028 Bern censure slip and NEUP's published hardcover (zero insurance consulting or fee, zero HIPAA data). "
        "Watching Claire Hargrove, Chief Examiner Martha Delgado, and Dr. Rachel Solis lay Massachusetts's zero-"
        "surcharge May first rate lock, Rachel's small-group stability table, and Julian Ferrara's seven-twenty AM "
        "public DOI objection straight across Meredith O'Sullivan's May nineteenth Congressional preemption notice, "
        "I remain completely silent until Commissioner Harold Bellamy looks six feet back directly at me asking why "
        "state commissioners should risk a federal fight instead of cutting a quiet Washington compromise: answering "
        "strictly as the unpaid book author that a commissioner who surrenders zero-PII aggregate daylight because a "
        "lobbyist cropped one table out of a six-page dissent has already handed Congress his state's rate gavel."
    )
    s264 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Green lamps glow against bright post-rain Copley glass. Konrad sits six clear feet back on the stone sill beside his Bern slip and NEUP hardcover as Claire, Delgado, and Rachel lay three crisp folders before Commissioner Harold Bellamy and Meredith O'Sullivan. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_doi_objection_letter",
            magnitude=50,
            changes={
                "ownership_possession": "entered_onto_naic_six_state_working_group_public_docket",
                "spatial_location": "bpl_civic_annex_oak_table",
                "functional_or_digital_state": "ferrara_public_objection_refuting_nhaa_cropped_citation_of_his_neup_6_page_dissent",
            },
            cause="Claire and Martha Delgado place Julian Ferrara's uncropped NEUP dissent and 7:20 AM DOI objection directly before Harold Bellamy",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Save the suspense, Commissioner Bellamy: House Energy and Commerce formally calendared our Federal and Four-State Algorithmic Trade-Secret Preemption Act for WEDNESDAY, MAY NINETEENTH, paired with fast-track floor bills in New York, Illinois, Pennsylvania, and Texas! Cut a practical federal safe-harbor compromise today, Harold, or Harrisburg and Washington settle state disclosure rules without NAIC!",
        "",
        "CLAIRE HARGROVE",
        "Hold that May nineteenth notice right beside TWO public documents entered this morning, Harold! First, Massachusetts's certified May first Health Connector zero-surcharge rate lock covering three hundred eighty thousand adults with ZERO nine-to-twelve-percent small-group shock! Second, read the seven-twenty AM Massachusetts DOI public letter signed by JULIAN FERRARA HIMSELF objecting that Ms. O'Sullivan cropped his published NEUP dissent to hide his confirmation of Northstar's thirteen-point-eight-percent shift-worker ER surge! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire pairs Massachusetts's May 1 zero-surcharge lock with Ferrara's own public objection to O'Sullivan's cropped citation",
        ),
        "",
        "RACHEL SOLIS",
        "Zero individual patient HIPAA records anywhere across six states, Commissioner Bellamy! When you run Massachusetts's verified small-group pool alongside Worcester and Lowell's eighty-one-point-two-percent voluntary standard, eliminating hidden copay cliffs LOWERED fourth-quarter emergency-room claims rather than hiking premiums!",
        "",
        "Bellamy flips slowly from Ferrara's blunt two-paragraph DOI letter across six feet of granite floor straight to Konrad's quiet unpaid sentence behind the windowsill rail. Twenty-five years of Pennsylvania state-insurance pride snaps cleanly into granite focus. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=75,
            changes={
                "name": "The NAIC Model Transparency Floor",
                "activation_status": "active",
                "condition": "Whenever national commercial preemption advocates invoke selective excerpts of published actuarial or multi-comorbidity research to strip state insurance commissioners of zero-PII aggregate denominator review, Commissioner Harold Bellamy's twenty-five-year state-regulatory pride compels him to anchor a bipartisan NAIC Model Zero-PII Aggregate Transparency Floor across the Six-State Working Group (PA, MA, CT, MN, VT, CO) proving state sunlight lowers ER costs rather than spiking small-group premiums.",
                "exceptions": [
                    "Strictly barred from exposing individual patient HIPAA medical records; audits zero-PII aggregate denominators only",
                    "Suspended if the Six-State empirical pool fails to disprove NHAA's claimed 9-12% small-group premium shock in daylight before May 19",
                    "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028"
                ],
                "hard_invariants": [
                    "Commissioner Harold Bellamy acts strictly to preserve sovereign state insurance rate-review authority under Rutledge v. PCMA",
                    "Cannot be dissolved until the Federal and Four-State Algorithmic Trade-Secret Preemption push is answered on empirical six-state record"
                ],
                "intensity_driver": "nhaa_may_19_congressional_hearing_and_pa_senate_preemption_bill",
                "cooldown_or_timer_hours": 480.0,
            },
            cause="Konrad's unpaid gallery-rail observation about surrendering a state commissioner's rate gavel to cropped excerpts hooks Bellamy's 25-year regulatory pride",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Well... that quiet European author six feet back on the windowsill just hit the exact nerve twenty-five years in Harrisburg taught me never to trade away! Look at my blotter, Meredith: you handed me fifty pink-tabbed hardcovers yesterday and left out the author of that dissent objecting to your crop! If I fold state zero-PII aggregate review because trade lobbyists wave a May nineteenth date, I have already handed Congress every state commissioner's rate gavel!",
        "Enter this formally onto NAIC's minutes, Martha and Claire: I am NOT endorsing federal preemption! Our Six-State Working Group, Pennsylvania, Massachusetts, Connecticut, Minnesota, Vermont, and Colorado, hereby commits to draft a bipartisan NAIC Model Zero-PII Aggregate Transparency Floor before May nineteenth! Hear my hard condition, though: prove empirically across all six states that open denominators do NOT trigger a small-group deficit, or my own Pennsylvania senate buries us before June!",
        "",
        "O'Sullivan snaps her leather portfolio shut cleanly with an icy, wholly unruffled Chicago smile. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_meredith_osullivan",
            magnitude=25,
            changes={
                "emotional": "razor_tactical_confidence -> cold_calculating_escalation",
                "knowledge_gained": "ferrara_filed_public_doi_objection_and_bellamy_committed_six_states_to_naic_model_floor",
            },
            cause="O'Sullivan absorbs Bellamy's refusal calmly and pivots straight toward statehouse and outside-actuary counter-strikes",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Bold speech for Boston, Harold. Let us see how brave Pennsylvania's Senate Commerce Chair feels once our outside New York actuarial audit hits Beacon Hill and Harrisburg Saturday morning, right as Massachusetts's precious May first rates take effect. Good afternoon, everyone.",
    ])
    beats.append((p264, {
        "turn_metadata": {
            "beat_id": 264,
            "scene_title": "The Cropped Dissent",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-04-29T15:30:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 - 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Beat 263 (Thu Apr 29 11:15 AM) to Thu Apr 29 3:30 PM.",
            "why_cut_here": "Plants Season 5 Act I Trigger #2 (`trg_naic_model_transparency_floor` on Commissioner Harold Bellamy) locking six states (PA, MA, CT, MN, VT, CO) toward a May 19 Congressional deadline while O'Sullivan foreshadows Saturday's outside New York actuarial counter-strike.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Bellamy need an empirical six-state model transparency floor before May 19 while O'Sullivan wants Harrisburg and Washington to pass preemption before six states unite",
                    "what_if_they_fail": "PA's Senate Commerce Chair passes NHAA's bill and Congress preempts Chapter 176J and Rutledge nationwide",
                    "why_now": "Thursday April 29 3:30 PM - O'Sullivan just revealed the May 19 Congressional hearing date and 48 hours remain before Massachusetts's May 1 rates launch",
                },
                "value_charge_flip": "naic_working_group: wavering_defensive -> six_state_transparency_floor_launched",
                "active_opposition_and_clock": "Sat May 1 MA rate launch & NHAA NY actuarial brief + Wed May 19 Congressional House Energy & Commerce hearing + Thu May 21 Bern Commission cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Harold Bellamy onto the Six-State Model Transparency Floor triggers an immediate four-state legislative and actuarial counter-offensive targeting both Beacon Hill and Harrisburg.",
            "pressure_and_dilemma": "Prove zero-PII aggregate sunlight lowers ER costs without triggering small-group deficits across six states before May 19 while keeping Konrad strictly behind his Oct 2028 Bern rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora begins searching official German-Austrian regulatory bulletins for Helvetia-Rhein ahead of May 21."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Collides constructively with Bellamy's newly anchored trigger to unite PA, MA, CT, MN, VT, and CO."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's 22-day May 21 verification clock ticks cleanly in Bern."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Newly planted via Konrad's unpaid windowsill remark; binds Bellamy to lead PA, MA, CT, MN, VT, and CO onto a zero-PII empirical transparency floor ahead of May 19."},
            ],
            "who_knows_what": {
                "npc_harold_bellamy": {
                    "knows": ["Julian Ferrara publicly objected to O'Sullivan cropping his NEUP dissent", "House Energy & Commerce meets May 19", "Six states (PA, MA, CT, MN, VT, CO) just committed to a zero-PII Model Floor if empirical numbers hold"],
                    "falsely_believes": ["His home-state Pennsylvania senate will wait until mid-May before moving NHAA's floor bill"],
                    "hides": ["Genuine exhilaration feeling like a real regulator again instead of a lobbyist's clerk"],
                    "must_not_know": ["What specific 6.4% reserve-deficit attack NHAA's New York actuary will publish on May 1"],
                    "nested_tom": ["Bellamy knows O'Sullivan is going straight after his own Pennsylvania legislative flank next"],
                },
                "npc_meredith_osullivan": {
                    "knows": ["Ferrara undercut her cropped citation in daylight", "Bellamy just aligned six states behind a zero-PII Model Floor"],
                    "falsely_believes": ["Triggering a Saturday NY actuarial attack and fast-tracking PA's state senate will break Bellamy before May 19"],
                    "hides": ["Sharp annoyance at Julian Ferrara's stubborn MIT independence"],
                    "must_not_know": ["That Rachel Solis will trace NHAA's 6.4% small-group deficit straight to a single private-equity hospital group's billing spike"],
                    "nested_tom": ["O'Sullivan expects Massachusetts's May 1 launch headline to get drowned out by her Saturday reserve-deficit press blast"],
                },
            },
            "cause_and_effect": "Beat 262 Ferrara public objection -> Because Claire presents uncropped Ferrara and Konrad asks Bellamy whether he wants to surrender his state rate gavel -> Bellamy plants trg_naic_model_transparency_floor across six states, provoking O'Sullivan's Saturday NY actuarial strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harold_bellamy",
                    "obvious_cliche_reaction": "Gives a rousing civic sermon declaring total war on all insurance companies.",
                    "original_chosen_reaction": "Rebukes O'Sullivan dryly for hiding Ferrara's objection, commits six states to a bipartisan zero-PII Model Floor, AND immediately puts a hard empirical sunset condition onto Claire and Rachel.",
                    "new_light_reframe": "Keeps Bellamy 100% credible as a pragmatic Pennsylvania actuary whose support must be earned with real multi-state data.",
                    "voice_fingerprint_check": "Dry Harrisburg-Philadelphia directness ('left out the author of that dissent objecting to your crop', 'or my own Pennsylvania senate buries us before June').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction watching both Season 5 institutional pivots lock cleanly on open arithmetic without crossing a single millimeter of Bern's October 2028 rail.",
                    "whole_life_pressure": "Staying strictly unpaid behind the six-foot windowsill while Saturday May 1 approaches.",
                    "sensory_perceptions": {"sight": "O'Sullivan's smooth smile hardening as she snaps her portfolio shut", "hearing": "Bellamy naming all six states cleanly into NAIC's minutes", "touch_and_kinesthetics": "Cloth spine of his published book resting beside his intact Bern slip", "smell": "Old library oak and damp granite", "taste": "Clean afternoon air"},
                    "triggered_memories": ["Beat 171 Senator Pritchard choosing his sworn gavel over Appropriations comity"],
                    "emotions": {"surface_emotion": "composed observant calm", "hidden_underlying_emotion": "sharp respect watching two principled veterans refuse cropped truth in one single day"},
                    "needs": ["Watch Massachusetts's May 1 Health Connector rollout cleanly Saturday while supporting Miriam's defense countdown"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harold_bellamy",
                    "entity_type": "human",
                    "unconscious_effects": "trg_naic_model_transparency_floor locked squarely onto his twenty-five-year state regulatory pride.",
                    "whole_life_pressure": "Bracing for furious phone calls from Pennsylvania's Senate Commerce Chair tonight.",
                    "sensory_perceptions": {"sight": "Ferrara's blunt two-paragraph DOI note beside Massachusetts's clean May 1 certification", "hearing": "O'Sullivan promising a Saturday morning New York actuarial brief", "touch_and_kinesthetics": "Brass pen resting steady over NAIC's roster", "smell": "Library varnish", "taste": "Cooled coffee"},
                    "triggered_memories": ["Swearing his Pennsylvania commissioner's oath to protect state policyholders against both fraud and federal overreach"],
                    "emotions": {"surface_emotion": "granite pragmatic resolve", "hidden_underlying_emotion": "braced awareness that Harrisburg just became a battlefield"},
                    "needs": ["Keep PA, MA, CT, MN, VT, and CO aligned empirically ahead of May 19"],
                    "intentions": "Call Connecticut, Minnesota, Vermont, and Colorado commissioners tonight to lock data sharing.",
                    "internal_monologue": "O'Sullivan tried to play me with a cropped textbook page. Fine. Now Claire and Rachel better hand me six-state small-group arithmetic that survives Harrisburg.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact energized and aligned with Bellamy's six-state compact.",
                    "whole_life_pressure": "Forty-eight hours until May 1 Health Connector rates launch across Massachusetts.",
                    "sensory_perceptions": {"sight": "Bellamy signing NAIC's Six-State Model Floor directive", "hearing": "O'Sullivan's parting warning about Saturday morning", "touch_and_kinesthetics": "Clean folder tucked beneath her forearm", "smell": "Copley rain", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 170 securing all six New England governors in Providence"],
                    "emotions": {"surface_emotion": "razor strategic command", "hidden_underlying_emotion": "alert readiness for whatever NY actuarial attack lands Saturday morning"},
                    "needs": ["Verify May 1 launch cleanly at State Street Saturday and prepare to rebut NHAA's NY brief immediately"],
                    "intentions": "Coordinate with Martha Delgado and Rachel Solis for Saturday 10:00 AM at State Street.",
                    "internal_monologue": "Six states united before May first, and O'Sullivan just promised a Saturday morning ambush. We will be waiting at State Street with every decimal open.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quietly planning her return to Vermont after May 1 to focus completely on her May 14 defense.",
                    "whole_life_pressure": "Fifteen days to Friday May 14.",
                    "sensory_perceptions": {"sight": "Konrad wholly calm six feet back beside his book and Bern order", "hearing": "Nora muttering already about BaFin and German consumer bulletins", "touch_and_kinesthetics": "Leather satchel strap resting easy on her shoulder", "smell": "Old Copley library paper", "taste": "Plain water"},
                    "triggered_memories": ["Beat 186 sitting beside Konrad along this exact stone sill as Brussels broke 8-7"],
                    "emotions": {"surface_emotion": "warm dry steadiness", "hidden_underlying_emotion": "keen eagerness to get back to Vermont next week for her own dissertation defense"},
                    "needs": ["Support Saturday's May 1 milestone cleanly, then head north to Montpelier and Route 12 for defense week"],
                    "intentions": "Walk back into Copley sunlight beside Konrad and Nora.",
                    "internal_monologue": "Claudia Steiner at eleven-fifteen, Harold Bellamy at three-thirty, and both rooms chose daylight over cropped excuses. Saturday May first hits Boston, then Vermont belongs to Stowe.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Unpaid archival sharpness monitoring European public consumer registries.",
                    "whole_life_pressure": "Helping Prof. Beatrice O'Connor finalize Alder Ridge's May 14 public webcast link so Konrad can watch Miriam's defense lawfully from Route 12.",
                    "sensory_perceptions": {"sight": "Alder Ridge public open-defense webcast confirmation sitting beside Montpelier's terminal", "hearing": "Ruth calling him to supper", "touch_and_kinesthetics": "Warm teacup", "smell": "Roast root vegetables", "taste": "Herbal tea"},
                    "triggered_memories": ["Beat 59 watching Miriam stand unscripted on Alder Ridge's chamber floor"],
                    "emotions": {"surface_emotion": "warm dry satisfaction", "hidden_underlying_emotion": "quiet pride making sure Konrad can witness Miriam's defense lawfully without crossing a foot onto campus"},
                    "needs": ["Confirm the public webcast URL for Route 12 and check German BaFin consumer bulletins with Nora"],
                    "intentions": "Email Nora the BaFin consumer-dispute bulletin archive index before midnight.",
                    "internal_monologue": "Open doctoral defenses have had a public university webcast link for five years. Konrad stays cleanly down Route Twelve honoring his ban to the inch, and still hears every word Dr. Miriam Hale speaks.",
                    "offscreen_activity": "Confirms Alder Ridge's open public doctoral-defense webcast feed for May 14 and locates Germany's public BaFin 2026-2027 consumer installment-dispute index for Nora.",
                },
            ],
        },
        "screenplay_beat": {"script": s264},
        "player_handoff": {
            "active_dilemma": "Forty-two hours later on Saturday, May first, Massachusetts's zero-surcharge Health Connector rates go live across 380,000 adults right as both Meredith O'Sullivan's New York actuarial brief and Christoph Baumann's Swiss preservation notice hit simultaneously.",
            "prompt": "How do you hold your two-foot hallway line outside State Street's frosted glass on Saturday morning May first as friction erupts between Nora and Claire?",
        },
    }))

    return beats


def build_beats_265_to_268() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 265-268 (Sat May 1 -> Thu May 13, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 265: Sat May 1, 2027 - 10:00 AM | Massachusetts Open Audit Board Corridor | "May First in Daylight"
    # =========================================================================
    p265 = (
        "Advancing forty-two hours and thirty minutes to bright May Day morning at 10:00 AM Saturday, May first in "
        "the fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State Street, "
        "I keep my light wool jacket buttoned and take my familiar plain wooden hallway chair cleanly two feet "
        "outside the open frosted-glass threshold beside my self-paid T receipt and intact October 2028 Bern censure "
        "slip (zero Massachusetts insurance or utility consulting spoken). Listening silently as Claire Hargrove, "
        "Dr. Rachel Solis, Chief Examiner Martha Delgado, and Commissioner Harold Bellamy (on speaker from "
        "Harrisburg) mark Massachusetts's zero-surcharge May first rate rollout right as Meredith O'Sullivan's "
        "outside New York actuarial brief and Dr. Christoph Baumann's Swiss preservation notice land within twenty "
        "minutes of each other, I stay wholly behind my rail as sharp friction flashes straight between Nora and "
        "Claire before Miriam resets the room."
    )
    s265 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - MORNING",
        "",
        "May first sunlight cuts across State Street steel desks and four utility charts holding 79.6%. Konrad sits cleanly outside the open frosted doorway beside his intact Bern slip as Claire, Rachel, Martha Delgado, Nora, and Miriam gather around Harold Bellamy on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board_office",
            magnitude=25,
            changes={
                "lighting": "bright_may_first_sun_across_state_street_linoleum",
                "atmosphere": "may_1_certification_milestone_colliding_with_dual_counterstrikes",
            },
            cause="Massachusetts Health Connector zero-surcharge rates launch cleanly across 380,000 working adults while NHAA and Zurich counter-strike simultaneously",
        ),
        "",
        "MARTHA DELGADO",
        "Ten-zero-two AM on May first, everyone: three hundred eighty thousand Massachusetts working adults just rolled onto certified zero-surcharge Health Connector rates cleanly! Baystate's thirty-four million and Merrimack Valley's twenty-eight million sit safe, Commonwealth Metro lawfully keeps its nine-million-dollar Northstar track under open reporting, and zero hidden sixty-five-dollar shift-worker traps remain!",
        "Now drop the coffee mugs because Meredith O'Sullivan kept her Thursday threat! At eight-thirty AM, NHAA's hired New York actuary dropped a report claiming Massachusetts's 2027 small-group filings hide a SIX-POINT-FOUR-PERCENT reserve deficit, AND Texas and Illinois trade councils filed a challenge questioning Harold's NAIC Working Group charter!",
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Right on cue in Harrisburg, Martha! My Senate Commerce Chair already printed O'Sullivan's six-point-four-percent press release on his desk! Claire and Rachel, crack that New York report fast, because my six-state floor cannot carry a phantom deficit into May nineteenth! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="NHAA's 6.4% New York reserve-deficit brief and TX/IL NAIC charter challenge test Bellamy's six-state floor immediately",
        ),
        "",
        "Nora slaps a stamped Zurich PDF onto metal beside Rachel's monitor, voice clipped. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "cold_razor_focus -> bristling_territorial_anger",
                "knowledge_gained": "zurich_counsel_served_swiss_academic_defamation_preservation_notice_against_six_university_server",
            },
            cause="Baumann's Zurich counsel serves a Swiss preservation notice targeting Nora's Six-University server over Helvetia-Rhein",
        ),
        "",
        "NORA",
        "Add Zurich to your mail! Christoph Baumann kept his promise too: Zurich's outside counsel just emailed my Six-University Provost a Swiss academic-defamation preservation notice warning me off posting Helvetia-Rhein portal traces before May twenty-first! Good thing Prof. Gert already flagged Germany's public BaFin aggregate bulletins!",
        "",
        "CLAIRE HARGROVE",
        "Hold on, Nora! Do NOT upload a European credit-bank blast onto Six-University servers this weekend while O'Sullivan is hunting headlines to paint Massachusetts as an activist foreign crusade! Wait seventy-two hours until Rachel and I dissect that six-point-four-percent New York deficit first! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire tries to keep Boston's May 1 empirical defense free of cross-border defamation headlines",
        ),
        "",
        "NORA",
        "Excuse me, Claire?! Last month you yelled at me over a six AM preprint, and now you want me stalling Claudia Steiner's May twenty-first clock so Harrisburg lobbyists stay polite?! My Six-University lectureship is NOT Massachusetts's press office! I am auditing Helvetia-Rhein strictly off official German BaFin records, zero defamation risk, and I am NOT waiting on Texas!",
        "",
        "Miriam steps calmly between both steel desks, resting one hand on her packed Vermont satchel.",
        "",
        "MIRIAM",
        "Stop right there, both of you! Claire, Nora is using official German federal regulatory records and cannot freeze May twenty-first. Nora, Claire is carrying three hundred eighty thousand health plans under four-state fire, so stop swinging at an ally when your real fight sits in Zurich! Konrad and I drive north to Montpelier tonight for ten clean days ahead of May fourteenth. Call each other BEFORE hitting publish, and stop handing O'Sullivan a split room!",
    ])
    beats.append((p265, {
        "turn_metadata": {
            "beat_id": 265,
            "scene_title": "May First in Daylight",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-05-01T10:00:00Z",
            "in_world_day_label": "Saturday, May 1, 2027 - 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 18 hours 30 minutes",
            "calendar_check": "Advances monotonically +42h 30m from Beat 264 (Thu Apr 29 3:30 PM) to Sat May 1 10:00 AM; Saturday May 1 verified.",
            "why_cut_here": "Celebrates Massachusetts's May 1 zero-surcharge rollout cleanly before hitting both fronts simultaneously (O'Sullivan's 6.4% NY deficit brief + TX/IL NAIC challenge + Baumann's Swiss preservation notice), triggering real non-polite friction between Nora and Claire that trigger-free Miriam cuts cleanly through before heading north for her May 14 defense.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire wants Nora to delay European uploads while Boston neutralizes O'Sullivan's 6.4% NY brief, while Nora refuses to stall Claudia Steiner's May 21 Bern clock",
                    "what_if_they_fail": "Internal ally friction splits the transatlantic coalition right as PA, TX, IL, and Zurich coordinate counter-strikes",
                    "why_now": "Saturday May 1 morning - zero-surcharge MA rates just went live AND both NY and Zurich counter-strikes hit inside twenty minutes",
                },
                "value_charge_flip": "may_1_victory: earned_milestone -> strained_two_front_alliance_friction",
                "active_opposition_and_clock": "NHAA 6.4% NY reserve-deficit brief + TX/IL NAIC challenge + Baumann's Swiss preservation notice + Fri May 14 Miriam Stowe Defense.",
                "someone_behaves_badly": "Claire bluntly orders Nora to hold her European upload for 72 hours; Nora fires back sharply refusing to treat her Six-University lectureship as Massachusetts's press office.",
            },
            "core_problem": "Two independent sovereign mandates (Claire's Multi-State Actuarial Compact and Nora's Six-University Zurich Provenance Rule) pull on conflicting publicity timelines under synchronized counter-pressure.",
            "pressure_and_dilemma": "Coordinate two separate continents cleanly without one ally silencing the other, while protecting Miriam's ten clean days in Vermont before May 14.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Collides with Claire's media caution as Baumann serves a Swiss preservation notice on Nora's Six-University server."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires against NHAA's 6.4% New York reserve-deficit brief and TX/IL NAIC challenge."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "May 21 Bern Commission clock requires official European regulatory proof (BaFin) rather than scraped portal estimates."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy presses Claire and Rachel from Harrisburg to expose the flaw inside NHAA's 6.4% NY brief before his Senate Commerce Chair moves."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["May 1 zero-surcharge Health Connector rates launched cleanly across 380,000 adults", "O'Sullivan's NY consultancy claimed a 6.4% MA small-group reserve deficit", "TX and IL trade councils challenged Bellamy's NAIC Working Group charter"],
                    "falsely_believes": ["Nora's Helvetia-Rhein upload might look like reckless activist spillover before Boston rebuts the 6.4% report"],
                    "hides": ["Bone-deep exhaustion carrying both utility expansion and a national preemption fight on a state salary"],
                    "must_not_know": ["Yet that the 6.4% deficit comes solely from one private-equity hospital group's out-of-network billing spike"],
                    "nested_tom": ["Claire realizes Miriam's rebuke was fair: Nora is using official German BaFin records, not reckless blog posts"],
                },
                "npc_nora": {
                    "knows": ["Zurich's outside counsel served a Swiss preservation notice on her Six-University Provost", "Prof. Gert found Germany's public BaFin aggregate installment-dispute bulletins"],
                    "falsely_believes": ["Claire wants to subordinate European open econometrics to Boston PR"],
                    "hides": ["Real stress seeing a formal Swiss legal notice hit her brand-new Six-University Provost's desk"],
                    "must_not_know": ["That Helvetia-Rhein is about to invoke German-Swiss Banking Secrecy in Frankfurt and Zurich"],
                    "nested_tom": ["Nora knows Miriam cut cleanly through both egos without taking sides"],
                },
            },
            "cause_and_effect": "Beat 264 O'Sullivan's Saturday threat and Beat 263 Baumann's preservation threat -> Because both counter-strikes land simultaneously on May 1 morning -> Friction explodes between Claire and Nora until Miriam restores clear sovereign lanes and prepares to return north to Vermont for her May 14 defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Apologizes meekly to Claire and promises to wait quietly.",
                    "original_chosen_reaction": "Pushes back sharply defending her Six-University independence against Massachusetts PR pressure while still sticking strictly to official German BaFin data.",
                    "new_light_reframe": "Prevents polite-ethics theatre; allies with real stakes clash when clocks tighten.",
                    "voice_fingerprint_check": "Acid academic boundary ('My Six-University lectureship is NOT Massachusetts's press office!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined silence outside State Street's frosted glass honoring his October 2028 Bern rail without stepping in to mediate or steer Nora and Claire.",
                    "whole_life_pressure": "Driving north to Vermont tonight so Miriam gets ten wholly protected days ahead of Friday May 14.",
                    "sensory_perceptions": {"sight": "Four bright Massachusetts utility boards holding 79.6% behind frosted glass", "hearing": "Nora and Claire clashing sharply before Miriam's calm voice levels the room", "touch_and_kinesthetics": "Cool wooden hallway chair and his intact Bern slip flat in his jacket", "smell": "State office coffee and warm May air", "taste": "Plain water"},
                    "triggered_memories": ["Beat 200 watching Claire and Nora clash inside this exact State Street suite before Rachel laid clean data on metal"],
                    "emotions": {"surface_emotion": "still quiet composure", "hidden_underlying_emotion": "warm pride watching wholly free Miriam steady the entire room without a single manipulative cue"},
                    "needs": ["Return cleanly to Route 12 tonight so Miriam focuses wholly on Stowe's defense"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact running white-hot under four-state fire.",
                    "whole_life_pressure": "Auditing NHAA's 6.4% New York actuarial brief with Rachel before Monday.",
                    "sensory_perceptions": {"sight": "Miriam's calm hand resting on her Vermont satchel", "hearing": "Bellamy's worried Harrisburg baritone off the speaker", "touch_and_kinesthetics": "Printed NY actuarial brief creased in her grip", "smell": "Office toner and coffee", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 168 snapping at Nora over Gordon Bates before apologizing cleanly"],
                    "emotions": {"surface_emotion": "taut sharp edge", "hidden_underlying_emotion": "immediate recognition that she overstepped onto Nora's independent lectureship"},
                    "needs": ["Tear apart NHAA's 6.4% reserve-deficit brief with Rachel Solis before Harrisburg moves"],
                    "intentions": "Apologize briefly to Nora once tempers cool and pull Massachusetts's raw small-group hospital billing tables with Rachel.",
                    "internal_monologue": "Miriam called both of us cleanly. Let Nora run BaFin on her own rail while Rachel and I find out where O'Sullivan fabricated six point four percent.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule bristling under Baumann's preservation notice.",
                    "whole_life_pressure": "Must brief her Six-University Provost cleanly Monday morning so Zurich's legal letter goes straight into the trash.",
                    "sensory_perceptions": {"sight": "Zurich counsel's red letterhead sitting on State Street steel", "hearing": "Miriam reminding her who the real adversary is", "touch_and_kinesthetics": "Chalk-dry fingers smoothing her blazer cuff", "smell": "Fluorescent office heat", "taste": "Bitter tea"},
                    "triggered_memories": ["Beat 199 standing up to NEUP Press Counsel with zero confidential quotes breached"],
                    "emotions": {"surface_emotion": "sharp fiery independence", "hidden_underlying_emotion": "real tension seeing a Swiss law firm mail her brand-new Provost"},
                    "needs": ["Verify Helvetia-Rhein's active 2027 curve strictly off official German BaFin consumer-dispute bulletins"],
                    "intentions": "Pull Germany's public BaFin archives cleanly and coordinate with Sabine Hofstetter before joining Miriam in Montpelier next week.",
                    "internal_monologue": "Fine, Miriam, fair hit. I call Claire before hitting publish, and I pull official German BaFin tables Baumann's lawyers cannot call defamation.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free grounded parity; protects both her friends' alliance and her own approaching May 14 defense.",
                    "whole_life_pressure": "Thirteen days to Friday May 14 Alder Ridge Stowe Defense.",
                    "sensory_perceptions": {"sight": "Claire's shoulders dropping an inch as Nora cools", "hearing": "Martha Delgado confirming 380,000 working adults rolled cleanly onto May 1 rates", "touch_and_kinesthetics": "Warm leather strap of her packed Vermont bag", "smell": "Spring sunlight through State Street glass", "taste": "Clean water"},
                    "triggered_memories": ["Beat 215 steadying Nora and Evelyn Park before Bernard Kowalczyk"],
                    "emotions": {"surface_emotion": "crisp affectionate authority", "hidden_underlying_emotion": "deep eagerness to drive north to Vermont green hills tonight"},
                    "needs": ["Get north to Montpelier and Route 12 tonight for ten focused days ahead of May 14"],
                    "intentions": "Drive back to Route 12 with Konrad once State Street settles.",
                    "internal_monologue": "Three hundred eighty thousand people woke up free of sixty-five-dollar copay traps today. Now Boston and Zurich can breathe while I go home to Vermont and finish Stowe.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Clean off-clock camaraderie under Judge Morales's written clearance.",
                    "whole_life_pressure": "Organizing his May 14 calendar to drive Miriam up Alder Ridge hill personally.",
                    "sensory_perceptions": {"sight": "Green Lake Champlain water past his Burlington apartment window", "hearing": "Prof. Gert checking in about Ruth's May 14 celebration cake", "touch_and_kinesthetics": "Packing tape across law books", "smell": "May lilacs", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 253 sitting back at Montpelier's oak table cleanly"],
                    "emotions": {"surface_emotion": "warm unhurried cheer", "hidden_underlying_emotion": "proud affection watching Miriam head into her doctoral defense completely free"},
                    "needs": ["Keep zero legal shop talk and show up for his friends in Vermont"],
                    "intentions": "Meet Prof. Gert, Miriam, Nora, and Konrad at Montpelier's reading room next week.",
                    "internal_monologue": "Ten days until Dr. Miriam Hale claims that hill cleanly. Zero legal briefs from me, just a clean Subaru ride and Ruth's cake.",
                    "offscreen_activity": "Coordinates non-legal May 14 defense logistics with Prof. Gert in Vermont while maintaining spotless First Circuit neutrality.",
                },
            ],
        },
        "screenplay_beat": {"script": s265},
        "player_handoff": {
            "active_dilemma": "Ten days later in lush green Vermont spring, seventy-two hours before Miriam's Friday May 14 Alder Ridge Stowe Defense, both Geneva and Boston dial Montpelier's reading room with synchronized escalations.",
            "prompt": "How do you honor Miriam's wholly independent defense preparation in Montpelier on Tuesday May 11 while Geneva and Harrisburg tighten both Season 5 clocks?",
        },
    }))

    # =========================================================================
    # BEAT 266: Tue May 11, 2027 - 4:30 PM | Montpelier Public Reading Room | "Seventy-Two Hours to the Hill"
    # =========================================================================
    p266 = (
        "Advancing ten days and six hours across green Vermont spring to 4:30 PM Tuesday, May eleventh inside "
        "Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus grounds, seventy-two hours "
        "before Miriam's Friday, May fourteenth Stowe Dissertation Defense, I set openly bought Briggs dark Sumatran "
        "coffee beside NEUP's clothbound hardcover and my intact October 2028 Bern censure slip (seventeen honest "
        "months still untouched) while explicitly keeping my hands off Miriam's bound Stowe defense slides so zero "
        "edits or coaching cues ever cross my lips. Sitting beside Prof. Gert, lawfully cleared off-clock Tobias "
        "Marsh, and freshly arrived Dr. Nora Lindholm as Dr. Sabine Hofstetter dials in from Geneva on line one and "
        "Claire Hargrove and Dr. Rachel Solis dial in from Boston on line two, I listen steadily as both Season 5 "
        "fronts compress squarely onto next week right behind Friday's defense."
    )
    s266 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - LATE AFTERNOON",
        "",
        "Lush May green frames tall municipal windows. Miriam's bound Stowe defense deck sits cleanly on her side of oak beside Konrad's untouched hands, NEUP's hardcover, and Briggs coffee as Gert, Tobias, and Nora gather around dual speakers from Geneva and Boston. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "warm_mid_may_afternoon_sun_through_green_maples",
                "atmosphere": "seventy_two_hours_before_stowe_defense_amid_transatlantic_compression",
            },
            cause="Ten days of Vermont spring bring Miriam within 72 hours of her May 14 defense as Geneva and Harrisburg escalate simultaneously",
        ),
        "",
        "PROF. GERT",
        "Seventy-two hours until Friday morning, Miriam, and thank you for refusing to touch one comma of her defense slides, Konrad! Also, strictly public university link confirmed: Alder Ridge streams open doctoral defenses live on its public civic webcast, so you stay lawfully down Route Twelve honoring your permanent campus ban to the inch and still hear every word!",
        "",
        "TOBIAS",
        "Zero legal commentary from me, everyone, strictly an off-duty driver confirming I pick Miriam up at Route Twelve Friday at nine-fifteen sharp! Now let Geneva and Boston tell us what caught fire while Vermont stayed green.",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Good evening from Geneva, Montpelier, and brace for Helvetia-Rhein's counter-move ten days before Dr. Claudia Steiner's May twenty-first Bern cutoff! Forty-eight hours ago, Helvetia-Rhein Consumer Credit retained Zurich commercial banking counsel and invoked GERMAN-SWISS BANKING SECRECY to block direct access to their 2027 installment ledger! Worse, Dr. Christoph Baumann flew into Bern this morning arguing Dr. Lindholm's portal trace is an unverified artifact threatening eighteen junior Swiss researchers!",
        "",
        "NORA",
        "Of course Helvetia-Rhein hid behind banking secrecy, Sabine, and zero surprise Baumann ran straight to Bern! Good news: Prof. Gert and I spent six hours pulling Germany's wholly PUBLIC Federal Financial Supervisory Authority, BaFin, 2026-through-2027 aggregate consumer installment-dispute bulletins! Zero private bank accounts, zero banking-secrecy reach! Give me thirty-six hours to finish matching BaFin's regional credit-tier tables against Helvetia-Rhein's footprint before Thursday noon! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora pivots around German-Swiss banking secrecy using wholly public German BaFin aggregate dispute bulletins",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And here is Boston's ten-day breakthrough right beside yours, Nora, with Claire apologizing cleanly for snapping on May first! We cracked NHAA's claimed six-point-four-percent Massachusetts small-group reserve deficit wide open! Zero connection to Section Six-B or open denominators: O'Sullivan's hired New York actuary lumped in ONE out-of-network billing dispute from a private-equity hospital group that already walked off Massachusetts's Health Connector in February!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Clean apology offered without footnotes, Nora, and now hear why Harold Bellamy is sweating blood in Harrisburg! Twenty minutes ago, Pennsylvania's Senate Commerce Chair fast-tracked Meredith O'Sullivan's Four-State Algorithmic Trade-Secret Preemption Bill straight onto MONDAY, MAY SEVENTEENTH floor calendar, forty-eight hours BEFORE Congress's May nineteenth House hearing! If Harrisburg passes preemption Monday, Bellamy's six-state compact takes a direct torpedo in his own home state! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="PA Senate fast-tracks NHAA's preemption bill onto Monday May 17 right ahead of Congress's May 19 hearing",
        ),
        "",
        "MIRIAM",
        "Monday May seventeenth in Harrisburg, Wednesday May nineteenth in Congress, Thursday May twenty-first in Bern, AND right in front of all three sits my Friday May fourteenth Stowe defense plus my Tuesday May eighteenth fellowship deadline! Keep working your BaFin tables cleanly, Nora; tomorrow at three-ten across from Briggs, Konrad and I take one quiet hour to put Burlington and Basel square on pine with zero armor.",
    ])
    beats.append((p266, {
        "turn_metadata": {
            "beat_id": 266,
            "scene_title": "Seventy-Two Hours to the Hill",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-11T16:30:00Z",
            "in_world_day_label": "Tuesday, May 11, 2027 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 days 6 hours 30 minutes",
            "calendar_check": "Advances monotonically +10d 06h 30m from Beat 265 (Sat May 1 10:00 AM) to Tue May 11 4:30 PM; Tuesday May 11 verified.",
            "why_cut_here": "Brings the story cleanly to 72 hours before Miriam's May 14 defense, confirms Alder Ridge's lawful public open-defense webcast so Konrad honors his permanent campus ban completely, and compresses both Season 5 fronts onto May 17 (Harrisburg), May 19 (Congress), and May 21 (Bern).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora needs public German BaFin proof to bypass banking secrecy before May 21 while Claire and Bellamy need to stop PA's fast-tracked May 17 Senate preemption vote ahead of May 19 Congress",
                    "what_if_they_fail": "Helvetia-Rhein locks behind Article 47 AND Pennsylvania breaks Bellamy's six-state compact two days before Congress",
                    "why_now": "Tuesday May 11 - 72 hours to Miriam's Stowe defense, 6 days to Harrisburg, 8 days to Congress, 10 days to Bern",
                },
                "value_charge_flip": "ten_day_calm: focused_prep -> four_date_may_gauntlet_locked",
                "active_opposition_and_clock": "Fri May 14 Stowe Defense + Mon May 17 PA Senate Preemption + Tue May 18 Miriam Fellowship Reply + Wed May 19 Congress + Thu May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Four converging institutional and personal dates compress into one decisive eight-day May window across Vermont, Harrisburg, Washington, and Bern.",
            "pressure_and_dilemma": "Keep Miriam's May 14 defense and May 18 choice completely uncrowded while Nora cracks banking secrecy via BaFin and Claire arms Bellamy for Harrisburg.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Fires pivoting cleanly around Helvetia-Rhein's banking secrecy onto public German BaFin aggregate bulletins."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires exposing NHAA's 6.4% reserve-deficit fabrication as Harrisburg fast-tracks preemption to May 17."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Baumann lobbies Steiner in Bern arguing Nora lacks official European regulatory proof before May 21."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy faces acute home-state pressure as PA Senate Commerce fast-tracks NHAA's bill onto May 17."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Alder Ridge streams open doctoral defenses on a lawful public webcast so he honors his campus ban from Route 12", "Helvetia-Rhein invoked German-Swiss banking secrecy while Nora audits public German BaFin data", "PA Senate fast-tracked NHAA's preemption bill to Monday May 17"],
                    "falsely_believes": ["Miriam may already be leaning quietly toward one of the two postdoctoral offers ahead of tomorrow's cafe talk"],
                    "hides": ["Quiet awe watching Miriam step toward Friday's defense entirely on her own scholarly legs"],
                    "must_not_know": ["That O'Sullivan is about to put Commonwealth Metro Health's CFO onto Congress's May 19 witness list"],
                    "nested_tom": ["Konrad knows Miriam expects raw human honesty tomorrow across from Briggs, not rehearsed European detachment"],
                },
                "npc_miriam": {
                    "knows": ["Her May 14 defense streams publicly so Konrad can watch lawfully from Route 12 without breaching his ban", "Tobias drives her up the hill Friday at 9:15 AM", "May 17-21 will erupt across Harrisburg, Congress, and Bern right after her defense"],
                    "falsely_believes": ["She can hold off deciding between Burlington and Basel/Geneva until after Friday's defense settles"],
                    "hides": ["Genuine nervous energy for Prof. Simone Deschamps's rigorous European comparative questioning on Friday"],
                    "must_not_know": ["What exact comparative question Deschamps will press during Friday's defense"],
                    "nested_tom": ["Miriam knows Konrad will honor his campus ban without once hinting he wishes he could sit in the room"],
                },
            },
            "cause_and_effect": "Beat 265 May 1 counter-strikes -> Because Rachel exposes NHAA's 6.4% deficit fabrication while PA fast-tracks preemption to May 17 and Helvetia-Rhein invokes banking secrecy -> Nora pivots to public German BaFin data while Miriam protects her May 14 defense and May 12 honest talk with Konrad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Still nurses resentment from May 1 or ignores the earlier clash.",
                    "original_chosen_reaction": "Offers Nora a clean, unvarnished apology without footnotes before laying out Harrisburg's May 17 Senate floor ambush.",
                    "new_light_reframe": "Shows earned adult alliance durability after real friction.",
                    "voice_fingerprint_check": "Crisp former-AG candor ('Clean apology offered without footnotes, Nora').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep respect for Miriam's sovereign scholarship; zero itch to edit a single defense slide or breach his campus ban.",
                    "whole_life_pressure": "Knowing tomorrow at 3:10 PM across from Briggs Miriam will ask him directly what thirteen months across the Atlantic actually costs him.",
                    "sensory_perceptions": {"sight": "Green Vermont maples swaying outside tall glass beside Miriam's clean Stowe deck", "hearing": "Sabine Hofstetter's crisp Geneva warning and Claire's rapid Boston update", "touch_and_kinesthetics": "Warm Briggs coffee mug and cool cloth spine of NEUP's book", "smell": "Fresh cut spring grass and dark roast", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 51 signing his irrevocable Alder Ridge appeal waiver cleanly on Route 12 pine"],
                    "emotions": {"surface_emotion": "steady quiet warmth", "hidden_underlying_emotion": "fierce pride in Miriam paired with honest vulnerability ahead of tomorrow's coffee talk"},
                    "needs": ["Keep Miriam's defense week clean and answer her honestly without steering her tomorrow afternoon"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; energized for Friday's defense and determined to face Burlington vs. Basel/Geneva with total honesty tomorrow.",
                    "whole_life_pressure": "Seventy-two hours until she faces Beatrice O'Connor, Arthur Gert, Margaret Hollis, and Simone Deschamps.",
                    "sensory_perceptions": {"sight": "Konrad's hands folded peacefully well away from her defense folder", "hearing": "Tobias offering a 9:15 AM ride up the hill with zero awkwardness", "touch_and_kinesthetics": "Bound linen cover of her Stowe dissertation", "smell": "Warm oak and spring breeze", "taste": "Dark Sumatran"},
                    "triggered_memories": ["Beat 58 standing under the overhead projector reclaiming Stowe's June 2026 consent dates"],
                    "emotions": {"surface_emotion": "bright poised focus", "hidden_underlying_emotion": "honest flutter of nerves before Friday and deep curiosity about tomorrow's cafe conversation"},
                    "needs": ["Keep Stowe razor-sharp and hear Konrad's real unguarded truth tomorrow at 3:10 PM"],
                    "intentions": "Run one final silent read-through of Stowe tonight and meet Konrad across from Briggs tomorrow.",
                    "internal_monologue": "Public webcast so he honors his ban cleanly down Route Twelve and still hears every word. Tomorrow at three-ten we stop circling May eighteenth and look straight at the map.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule running sharp on public German BaFin data.",
                    "whole_life_pressure": "Thirty-six hours to nail BaFin's regional credit-tier match before Claudia Steiner's Bern desk closes pre-hearing submissions.",
                    "sensory_perceptions": {"sight": "BaFin statistical tables glowing clean beside Prof. Gert's handwritten notes", "hearing": "Claire's crisp apology over speaker", "touch_and_kinesthetics": "Warm laptop keys", "smell": "Dark coffee", "taste": "Sharp roast"},
                    "triggered_memories": ["Beat 145 piercing EU Article 14 via open municipal court dockets"],
                    "emotions": {"surface_emotion": "focused amused determination", "hidden_underlying_emotion": "warm relief that Claire owned May 1 cleanly"},
                    "needs": ["Finish BaFin's regional aggregate match with Prof. Gert by Thursday morning"],
                    "intentions": "Work late at Montpelier's terminal so Claudia Steiner receives indisputable European regulatory proof Thursday at 11:30 AM.",
                    "internal_monologue": "German BaFin consumer dispute bulletins sit completely outside Swiss banking secrecy. Thirty-six hours, Dr. Baumann, and your syndicate's curve hits Bern in broad daylight.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet paternal pride as Miriam approaches Friday's defense on her own two feet.",
                    "whole_life_pressure": "Coordinating Friday's committee room with Beatrice O'Connor and Margaret Hollis while Ruth bakes celebratory maple cake.",
                    "sensory_perceptions": {"sight": "Tobias, Nora, Miriam, and Konrad seated together in green May sun", "hearing": "Nora diving straight into German regulatory tables", "touch_and_kinesthetics": "Worn fountain pen tapping neat BaFin indices", "smell": "Spring lilacs through the open transom", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 1 watching Miriam challenge Konrad's coffee stunt seven months ago"],
                    "emotions": {"surface_emotion": "dry warm delight", "hidden_underlying_emotion": "deep quiet fulfillment seeing the Alder Ridge Seminar heal cleanly"},
                    "needs": ["Help Nora finish BaFin's tables cleanly and keep Friday's defense room spotless"],
                    "intentions": "Stay at the municipal terminal with Nora through Wednesday.",
                    "internal_monologue": "Seven months from a rainy library to Dr. Miriam Hale defending on that exact ridge while Konrad honors every inch of his waiver down Route Twelve. Worth every cent of that pension.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Easy, grounded friendship wholly clear of legal entanglements.",
                    "whole_life_pressure": "Wrapping his final weeks with Judge Morales cleanly.",
                    "sensory_perceptions": {"sight": "Miriam's quiet smile over her bound defense copy", "hearing": "Gert confirming the lawful public webcast link", "touch_and_kinesthetics": "Car keys jingling lightly in his palm", "smell": "Dark Sumatran", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 59 collecting Miriam's AARC reinstatement decree and driving hot cider down Route 12"],
                    "emotions": {"surface_emotion": "relaxed loyal warmth", "hidden_underlying_emotion": "quiet joy knowing he gets to drive Miriam up the hill Friday morning"},
                    "needs": ["Keep zero legal advice on the table and show up at 9:15 AM Friday"],
                    "intentions": "Drive back to Burlington tonight and return Friday morning for Miriam's defense.",
                    "internal_monologue": "Friday at nine-fifteen sharp. No motions, no courtrooms, just watching our brightest ethnographer own that seminar room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact driving urgent six-state coordination ahead of Harrisburg's May 17 floor.",
                    "whole_life_pressure": "Drafting Massachusetts's rebuttal to NHAA's 6.4% NY report with Rachel Solis.",
                    "sensory_perceptions": {"sight": "Private-equity hospital group's out-of-network billing spike circled in red ink", "hearing": "Bellamy's Harrisburg line ringing on State Street", "touch_and_kinesthetics": "Warm paper cup", "smell": "Boston spring air", "taste": "Black tea"},
                    "triggered_memories": ["Beat 179 exposing Section 914-B on the Senate floor"],
                    "emotions": {"surface_emotion": "razor tactical focus", "hidden_underlying_emotion": "genuine worry over what surprise witness O'Sullivan is lining up for May 19 Congress"},
                    "needs": ["Send Rachel's 6.4% rebuttal straight to Bellamy before Harrisburg's Monday May 17 floor"],
                    "intentions": "Transmit Massachusetts's zero-PII small-group rebuttal to all six NAIC states tonight.",
                    "internal_monologue": "Cracking O'Sullivan's six-point-four-percent deficit gives Bellamy real steel for Monday in Harrisburg. Now let us see who she puts on Congress's Wednesday witness list.",
                    "offscreen_activity": "Finalizes Rachel Solis's zero-PII rebuttal exposing NHAA's fabricated 6.4% small-group reserve deficit for all six NAIC working-group states.",
                },
            ],
        },
        "screenplay_beat": {"script": s266},
        "player_handoff": {
            "active_dilemma": "Twenty-two hours later at Montpelier's corner cafe opposite Briggs Coffee Roasters, two days before her defense, Miriam places both May 18 postdoctoral contracts on oak and asks you directly for your unguarded human truth.",
            "prompt": "How do you answer Miriam honestly across from Briggs without tipping her Burlington vs. Basel/Geneva scale by even a millimeter?",
        },
    }))

    # =========================================================================
    # BEAT 267: Wed May 12, 2027 - 3:10 PM | Montpelier Corner Cafe | "The Unweighted Scale"
    # =========================================================================
    p267 = (
        "Advancing twenty-two hours and forty minutes into warm Wednesday afternoon sunlight at 3:10 PM, May twelfth "
        "inside the wooden back booth of Montpelier's corner cafe directly across from Briggs Coffee Roasters, I set "
        "two steaming mugs of openly bought dark Sumatran coffee with the store receipt face-up beside Beat Sixteen's "
        "creased white index card as wholly trigger-free Miriam lays both NDA-free Tuesday May eighteenth contracts, "
        "Burlington's Rural Civic Ethnography Fellowship and Basel-Geneva's European Civic-Anthropology chair, side "
        "by side across the pine boards. When Miriam presses straight past stoic polish and asks bluntly what "
        "thirteen months across an ocean while I serve out my remaining seventeen months of Bern censure would "
        "actually cost me, I drop every trace of European armor without angling for either city: telling her plainly "
        "that missing her across an ocean for thirteen months would ache every quiet night down Route Twelve, AND "
        "watching her shrink her own scholarship to keep me company would ache worse, so the pen stays one hundred "
        "percent in her hand."
    )
    s267 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "May sunlight slants warm across Briggs Coffee Roasters opposite the window. Both NDA-free fellowship contracts rest beside two dark Sumatran mugs, the face-up receipt, and Beat Sixteen's creased white index card as Miriam studies Konrad's unguarded face across pine. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_mid_may_afternoon_gold_opposite_briggs",
                "atmosphere": "unarmored_adult_honesty_over_two_cities_with_zero_steering",
            },
            cause="Konrad drops stoic armor cleanly and tells Miriam his raw human truth without tipping her May 18 choice",
        ),
        "",
        "MIRIAM",
        "There it is. Thank you for finally stopping the noble European marble routine and saying out loud that thirteen months across the Atlantic would genuinely hurt every quiet night down Route Twelve! Do you have any idea how much harder this choice would have been if you had sat across this coffee cup pretending you were a cool stoic monk who never noticed an empty chair?",
        "And notice what else you just did without a single parlor string anywhere near this table: you told me the real cost to your chest AND still told me shrinking my own work to cushion your Bern calendar would hurt worse! Seven months ago you brought this exact dark Sumatran roast behind my back to test whether ninety percent of a room bends before anyone notices. Today you are holding the hardest human ache we have ever faced wide open in plain daylight and still refusing to put half a gram on my scale! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "candid_unsteered_adult_reckoning -> deeply_moved_sovereign_clarity",
                "cognitive_beliefs": "verifies_konrad_loves_her_deeply_without_steering_or_hiding_behind_martyr_stoicism",
            },
            cause="Konrad answers with raw vulnerability while keeping her Burlington vs. Basel/Geneva scale completely unweighted",
        ),
        "",
        "She slides her fingertips gently across the pine until her knuckles touch the back of his open hand beside Beat Sixteen's card.",
        "",
        "MIRIAM",
        "Now let me hand you my real truth right back before Friday morning climbs that hill, because neither of us hides behind polite abstractions here. Part of me looks at Burlington's Rural Civic Ethnography Fellowship and feels my whole chest exhale: Vermont, Maine, and New Hampshire rural co-ops, building straight off Stowe's minus-eighteen proof, thirty-five minutes from our cedar stove while you finish your final seventeen honest months on Bern cleanly.",
        "And another real part of me looks at Simone Deschamps's Basel and Geneva chair and feels electric awake: fifteen European ministries actually writing post-charter citizen consent law starting September first, putting Stowe's seventy-nine-point-three percent straight into continental practice! Yes, thirteen months apart until October 2028 would sting like hell, even with summer visits and honest letters! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "steady_quiet_warmth -> unarmored_present_vulnerability_and_trust",
            },
            cause="Miriam meets Konrad's honesty with equally unvarnished candor about both cities",
        ),
        "",
        "Miriam draws both cream contracts cleanly back into her leather satchel without checking a single watch, smiling warmly across the steaming dark roast.",
        "",
        "MIRIAM",
        "I am NOT signing either sheet before Friday's committee hears every syllable of my Stowe dissertation, Konrad. Friday belongs strictly to earning Dr. Miriam Hale on that exact hill without one shadow left from October. Then once the smoke clears, I read both cities again with completely clear eyes and put my pen down by Tuesday, May eighteenth at noon. Walk me down to the reading room tomorrow morning at eleven-thirty to see what Nora pulled out of BaFin; tonight we just cook supper down Route Twelve like two ordinary people in May.",
    ])
    beats.append((p267, {
        "turn_metadata": {
            "beat_id": 267,
            "scene_title": "The Unweighted Scale",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-05-12T15:10:00Z",
            "in_world_day_label": "Wednesday, May 12, 2027 - 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 40 minutes",
            "calendar_check": "Advances monotonically +22h 40m from Beat 266 (Tue May 11 4:30 PM) to Wed May 12 3:10 PM.",
            "why_cut_here": "Delivers the emotional heart of Miriam's wholly trigger-free Season 5 crossroads: Konrad drops martyr stoicism to admit the real human ache of 13 months apart while still refusing to steer her choice, and Miriam names the genuine pull of both Burlington and Basel/Geneva cleanly ahead of Friday's defense.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad's unarmored human truth without either guilt-steering or stoic numbness",
                    "what_if_they_fail": "Fake detachment would feel dishonest while leaning toward either city would break Beat 16's unrigged compact",
                    "why_now": "Wednesday May 12 - forty-three hours before Miriam's Stowe defense and six days before Tuesday May 18 noon",
                },
                "value_charge_flip": "fellowship_tension: unspoken_stoic_weight -> luminous_unarmored_mutual_clarity",
                "active_opposition_and_clock": "Fri May 14 Stowe Defense (43h) + Tue May 18 noon reply cutoff + Thu May 13 11:30 AM BaFin & Harrisburg convergence.",
                "someone_behaves_badly": None,
            },
            "core_problem": "How two deeply loving adults confront a potential thirteen-month Atlantic separation created by an honest, un-commuted Bern censure without manipulating each other or pretending it does not hurt.",
            "pressure_and_dilemma": "Name the real emotional pain openly while keeping every ounce of career agency strictly in Miriam's own hands.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Off-screen Nora and Prof. Gert finish matching BaFin's regional credit-tier tables to Helvetia-Rhein's exact footprint."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Off-screen Claire and Bellamy distribute Massachusetts's 6.4% rebuttal ahead of Monday May 17 Harrisburg."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner awaits formal European regulatory evidence before May 21."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy preps his Harrisburg Senate defense ahead of Monday May 17."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Miriam genuinely feels drawn to BOTH Burlington's New England rural craft AND Basel/Geneva's 15-country European charter rooms", "She will not sign either contract before completing her May 14 defense", "She appreciates his raw human candor far more than cool stoicism"],
                    "falsely_believes": ["Thursday morning's reading-room briefing will stay quiet ahead of Friday's defense"],
                    "hides": ["Nothing left at all regarding her postdoctoral choice"],
                    "must_not_know": ["That Commonwealth Metro Health's CFO is about to appear on Meredith O'Sullivan's May 19 Congressional witness list"],
                    "nested_tom": ["Konrad knows Miriam feels wholly seen and wholly free entering Friday's defense"],
                },
                "npc_miriam": {
                    "knows": ["Konrad honestly admitted thirteen months apart would ache AND still refuses to put a gram on her scale", "Her May 18 noon deadline waits four days after Friday's defense"],
                    "falsely_believes": ["Both continents will stay steady through Friday morning's defense"],
                    "hides": ["Quiet realization that whichever city she picks on May 18, she and Konrad are built to outlast geography"],
                    "must_not_know": ["That Baumann's two largest Zurich donors are about to freeze 2.4M CHF tomorrow morning"],
                    "nested_tom": ["Miriam knows Konrad truly retired Beat 1's control games permanently"],
                },
            },
            "cause_and_effect": "Beat 258 Deschamps's May 18 deadline -> Because Konrad answers Miriam's challenge with raw unguarded candor while keeping her scale unweighted -> Miriam enters Friday's defense wholly free and grounded in mutual truth.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Cries dramatically or announces her decision immediately out of romantic impulse.",
                    "original_chosen_reaction": "Names the genuine scholarly and emotional pull of both Burlington and Basel/Geneva with total adult lucidity, puts both contracts cleanly back in her satchel, and keeps Friday focused strictly on earning her doctorate.",
                    "new_light_reframe": "Honors Beat 16's compact at the highest adult level: real love does not collapse real intellectual trade-offs.",
                    "voice_fingerprint_check": "Warm, incisive ethnographic honesty ('pretending you were a cool stoic monk who never noticed an empty chair').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep emotional relief dropping stoic armor completely without using vulnerability as covert leverage.",
                    "whole_life_pressure": "Seventeen honest months remaining on Bern; permanent Alder Ridge campus ban honored cleanly two days ahead of May 14.",
                    "sensory_perceptions": {"sight": "Miriam's warm knuckles brushing his hand beside Beat 16's creased card and the face-up Briggs receipt", "hearing": "Warm afternoon street sounds outside Montpelier's open window", "touch_and_kinesthetics": "Warmth of her skin against his fingers across pine", "smell": "Fresh dark Sumatran coffee from Briggs across the street", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' on the windy ridge overlook", "Beat 255 promising never to place half a gram on her scale"],
                    "emotions": {"surface_emotion": "unarmored quiet tenderness", "hidden_underlying_emotion": "deep peace knowing his honesty neither steered her nor hid behind marble"},
                    "needs": ["Share a quiet supper down Route 12 tonight and back Nora and Claire cleanly tomorrow morning"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free luminous clarity; feels wholly loved and wholly sovereign.",
                    "whole_life_pressure": "Forty-three hours until Friday's 10:30 AM Alder Ridge Stowe Defense.",
                    "sensory_perceptions": {"sight": "Konrad's steady, unguarded eyes across two plain mugs", "hearing": "Cafe door chiming softly behind afternoon regulars", "touch_and_kinesthetics": "Warm back of Konrad's hand beneath her knuckles", "smell": "Dark Sumatran and fresh spring air", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 64 seeing the Briggs Coffee Roasters receipt laid face-up in November frost"],
                    "emotions": {"surface_emotion": "warm radiant poise", "hidden_underlying_emotion": "profound gratitude for an equal partner who tells the truth without pulling a single string"},
                    "needs": ["Cook a quiet supper at Route 12 tonight and stay razor-sharp for Friday morning"],
                    "intentions": "Walk back down the sunny Montpelier sidewalk beside Konrad and tuck both offers away until after Friday.",
                    "internal_monologue": "He told me thirteen months apart would hurt every quiet night, and he still left the pen one hundred percent in my hand. Friday I earn Dr. Miriam Hale; Tuesday I choose cleanly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule locking onto indisputable public German BaFin proof.",
                    "whole_life_pressure": "Finalizing regional German BaFin cross-tabulations beside Prof. Gert.",
                    "sensory_perceptions": {"sight": "Public BaFin 2026-2027 installment dispute rate printing 13.8% exactly across Helvetia-Rhein's districts", "hearing": "Prof. Gert chuckling over a fresh mug of tea", "touch_and_kinesthetics": "Warm printer sheet curling onto oak", "smell": "Library toner", "taste": "Cooled espresso"},
                    "triggered_memories": ["Beat 146 Rotterdam's three staggered waves printing clean at p < 0.001"],
                    "emotions": {"surface_emotion": "razor econometric triumph", "hidden_underlying_emotion": "sober awareness that proving this tomorrow puts Baumann's 2.4M CHF on the block"},
                    "needs": ["Present BaFin's verified public bulletin straight to Dr. Claudia Steiner at Thursday 11:30 AM"],
                    "intentions": "Transmit the BaFin open packet to Bern's docket desk before 11:30 AM Thursday.",
                    "internal_monologue": "Public German federal regulator data: thirteen-point-eight percent opt-out abandonment strictly on Helvetia-Rhein's installment footprint. Zero banking secrecy, zero defamation.",
                    "offscreen_activity": "Completes her cross-tabulation of public German BaFin 2026-2027 consumer installment-dispute bulletins proving Helvetia-Rhein's live k = 0.138 cliff outside Swiss banking secrecy.",
                },
            ],
        },
        "screenplay_beat": {"script": s267},
        "player_handoff": {
            "active_dilemma": "Twenty hours later on Thursday morning, the day before Miriam's defense, Nora transmits her public German BaFin proof to Dr. Claudia Steiner while Claire and Harold Bellamy dial in with Meredith O'Sullivan's surprise Congressional witness.",
            "prompt": "How do you hold your quiet unpaid seat in Montpelier's reading room on Thursday morning May 13 as both Bern and Washington collide simultaneously?",
        },
    }))

    # =========================================================================
    # BEAT 268: Thu May 13, 2027 - 11:30 AM | Montpelier Public Reading Room | "The Day Before Defense"
    # =========================================================================
    p268 = (
        "Advancing twenty hours and twenty minutes into crisp Thursday morning light at 11:30 AM, May thirteenth "
        "inside Montpelier's sunlit municipal public reading room twenty-three hours before Miriam's Friday Stowe "
        "Defense, I sit quietly two chairs back beside my intact October 2028 Bern censure slip (seventeen honest "
        "months still untouched, zero early commutation sought) and NEUP's clothbound hardcover while Prof. Gert and "
        "Dr. Nora Lindholm open the recorded municipal conference bridge to Bern Chair Dr. Claudia Steiner and Dr. "
        "Christoph Baumann on line one, followed immediately by Claire Hargrove, Dr. Rachel Solis, and Pennsylvania "
        "Commissioner Harold Bellamy on line two. Watching all four Season Five conditional triggers fire in live "
        "daylight as German BaFin proof cracks Helvetia-Rhein's banking-secrecy wall AND Meredith O'Sullivan springs "
        "her sharpest Season Four callback onto Congress's May nineteenth witness list, I stay steady behind my rail."
    )
    s268 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - LATE MORNING",
        "",
        "Bright May sun warms tall municipal shelves. Konrad sits cleanly two chairs back beside his intact Bern slip as Nora lays Germany's public BaFin bulletin beside the humming speakerphone linking Bern Chair Dr. Claudia Steiner, Dr. Christoph Baumann, Claire Hargrove, Rachel Solis, and Commissioner Harold Bellamy. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bafin_public_dispute_audit",
            magnitude=50,
            changes={
                "ownership_possession": "entered_onto_bern_commission_docket_2028_09",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "wholly_public_german_bafin_2026_2027_aggregate_installment_dispute_tables_confirming_helvetia_rhein_13_8pct_cliff_outside_swiss_banking_secrecy",
            },
            cause="Nora and Prof. Gert bypass Helvetia-Rhein's banking-secrecy wall cleanly using public German federal BaFin bulletins",
        ),
        "",
        "NORA",
        "Zero private bank accounts touched, Madam Chair, zero Swiss banking secrecy breached, and zero defamation! Filed onto Bern Docket 2028-09 ten minutes ago: Germany's wholly PUBLIC Federal Financial Supervisory Authority, BaFin, 2026-through-2027 aggregate consumer installment-dispute bulletins! Cross-matched across Helvetia-Rhein Consumer Credit's exact regional footprint, working adults abandoning three-click payment-deferral opt-outs hit THIRTEEN-POINT-EIGHT PERCENT, k equals zero-point-one-three-eight, p below zero-point-zero-zero-one! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora enters public German BaFin proof defeating Helvetia-Rhein's banking-secrecy shield",
        ),
        "",
        "DR. CLAUDIA STEINER (OVER SPEAKER)",
        "Verified on Bern's federal registry right now, Dr. Lindholm! Public German BaFin consumer-dispute bulletins sit one hundred percent OUTSIDE Swiss Banking Secrecy! Under my Third-Party Harm Threshold, Article Forty-Seven stays intact for Zurich's six scrubbed clients, AND I hereby summon Dr. Christoph Baumann and Helvetia-Rhein's compliance director to a formal BERN OPEN ARCHIVE PROVENANCE HEARING next THURSDAY, MAY TWENTY-FIRST at fourteen-hundred CET to show cause why Helvetia-Rhein's 2024 export dossier should not unseal in full! Mr. Lindner's October 2028 censure stays completely untouched! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_third_party_harm_threshold",
            trigger_id="trg_bern_third_party_harm_threshold",
            targets=["npc_claudia_steiner"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Steiner fires her Third-Party Harm Threshold summoning Baumann and Helvetia-Rhein to Bern's May 21 open provenance hearing",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Then hear the exact cost hitting Zurich's rectorate right this minute, Madam Chair and Dr. Lindholm! Ten minutes after BaFin's citation posted onto your docket, Helvetia-Rhein's syndicate froze TWO-POINT-FOUR MILLION SWISS FRANCS in departmental graduate payroll pending May twenty-first! My eighteen doctoral fellows just learned their autumn stipends hang on Thursday's gavel! Good day!",
        "",
        "Line one clicks sharp. Line two chimes immediately with Claire Hargrove and Harold Bellamy's taut voices.",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Bravo on BaFin, Nora, and brace for Washington's counter-strike right on top of Harrisburg! Rachel's rebuttal just exposed O'Sullivan's six-point-four-percent New York deficit as one private-equity hospital billing outlier, yet Harrisburg's Senate Commerce Chair STILL locked NHAA's Four-State Preemption floor vote for MONDAY, MAY SEVENTEENTH! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire arms all six NAIC states with Rachel's 6.4% rebuttal ahead of Monday May 17 Harrisburg",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Worse still, Claire and Miriam, read the surprise lead witness Meredith O'Sullivan just entered for WEDNESDAY, MAY NINETEENTH before House Energy and Commerce! She did NOT call Julian Ferrara! She called the Chief Financial Officer of COMMONWEALTH METRO HEALTH, the exact Boston hospital network that lawfully kept its nine-million-dollar Northstar contract in March, to swear before Congress that Massachusetts's Chapter One-Seventy-Six-J rules cripple commercial flexibility! I am holding all six NAIC states steady for Monday's Harrisburg floor fight, yet Wednesday in Washington just turned into a street fight! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Bellamy commits to fight PA's May 17 floor and Washington's May 19 hearing even as O'Sullivan weaponizes Commonwealth Metro Health's CFO",
        ),
        "",
        "MIRIAM",
        "Commonwealth Metro lawfully kept its nine-million-dollar commercial contract under Judge Takahashi's vendor-neutral rule, Harold, which means their CFO can testify freely AND cannot claim Massachusetts forced them out! Lock Monday and Thursday cleanly, everyone; right now I have twenty-three hours until Alder Ridge, and tonight belongs strictly to Stowe!",
    ])
    beats.append((p268, {
        "turn_metadata": {
            "beat_id": 268,
            "scene_title": "The Day Before Defense",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-13T11:30:00Z",
            "in_world_day_label": "Thursday, May 13, 2027 - 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 20 minutes",
            "calendar_check": "Advances monotonically +20h 20m from Beat 267 (Wed May 12 3:10 PM) to Thu May 13 11:30 AM.",
            "why_cut_here": "Fires all four Season 5 triggers simultaneously twenty-three hours before Miriam's defense: BaFin breaks Helvetia-Rhein's banking secrecy -> Steiner summons Baumann for May 21 while Helvetia-Rhein freezes 2.4M CHF in Zurich graduate payroll; AND O'Sullivan puts Commonwealth Metro Health's CFO (Season 4's honest non-swept third hospital!) onto Congress's May 19 witness list!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Steiner demands Helvetia-Rhein answer BaFin in Bern May 21 while Bellamy fights Harrisburg May 17 and Congress May 19 against Commonwealth Metro Health's CFO",
                    "what_if_they_fail": "Eighteen Zurich students lose 2.4M CHF in a syndicate retaliation squeeze AND Congress uses Massachusetts's own third hospital to preempt Section 6(b) nationwide",
                    "why_now": "Thursday May 13 - twenty-three hours before Miriam's May 14 defense and four days before Harrisburg's Monday May 17 vote",
                },
                "value_charge_flip": "transatlantic_clocks: separated -> four_trigger_may_convergence_at_real_cost",
                "active_opposition_and_clock": "Fri May 14 Stowe Defense (23h) + Mon May 17 PA Senate Preemption + Tue May 18 Miriam Choice + Wed May 19 Congress (Commonwealth Metro CFO) + Thu May 21 Bern (2.4M CHF Zurich payroll freeze).",
                "someone_behaves_badly": "Dr. Christoph Baumann snaps coldly off the Bern bridge throwing Helvetia-Rhein's immediate 2.4M CHF payroll freeze straight onto Nora's conscience.",
            },
            "core_problem": "Every earned lawful choice from Seasons 1-4 comes back with real-world weight: sparing Commonwealth Metro's lawful $9M contract hands O'Sullivan a credible Massachusetts Congressional witness, and exposing Helvetia-Rhein triggers an immediate 2.4M CHF freeze on Zurich's innocent doctoral students.",
            "pressure_and_dilemma": "Protect Miriam's final evening before Friday's May 14 defense completely while all four Season 5 triggers lock onto next week's May 17-21 gauntlet.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Fires cleanly via public German BaFin proof (13.8% cliff, k = 0.138) bypassing Swiss banking secrecy."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Fires pairing Rachel's 6.4% deficit debunking with Bellamy's Harrisburg defense."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "firing", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Fires summoning Baumann and Helvetia-Rhein to Bern's May 21 open provenance hearing while keeping Oct 2028 untouched."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Fires holding all six NAIC states steady into Harrisburg May 17 and Congress May 19 despite O'Sullivan calling Commonwealth Metro Health's CFO."},
            ],
            "who_knows_what": {
                "npc_claudia_steiner": {
                    "knows": ["Public German BaFin bulletins confirm Helvetia-Rhein's 13.8% opt-out abandonment outside Swiss banking secrecy", "Helvetia-Rhein just froze 2.4M CHF of Zurich graduate payroll in retaliation"],
                    "falsely_believes": ["Baumann will still stand defensively beside Helvetia-Rhein on May 21"],
                    "hides": ["Cold prosecutorial fury that a commercial credit syndicate just used eighteen Swiss graduate students as financial hostages to intimidate a federal commission"],
                    "must_not_know": ["Whether Baumann himself will break with Helvetia-Rhein once he realizes who actually held his students hostage"],
                    "nested_tom": ["Steiner knows Helvetia-Rhein's 2.4M CHF freeze just made May 21's hearing far more explosive inside Swiss academic politics"],
                },
                "npc_harold_bellamy": {
                    "knows": ["Rachel Solis debunked NHAA's 6.4% NY deficit", "PA Senate Commerce locked May 17 floor vote", "O'Sullivan put Commonwealth Metro Health's CFO onto Congress's May 19 witness list"],
                    "falsely_believes": ["Commonwealth Metro's CFO might sway moderate Congressional Democrats against Massachusetts's Section 6(b)"],
                    "hides": ["Sharp gratitude for Miriam instantly spotting the exact Rutledge vendor-neutrality counter"],
                    "must_not_know": ["What exact zero-PII numbers Baystate and Merrimack Valley are ready to put beside Commonwealth Metro on May 19"],
                    "nested_tom": ["Bellamy knows beating O'Sullivan in Harrisburg Monday is essential to holding all six states into Wednesday's House hearing"],
                },
            },
            "cause_and_effect": "Beat 266 BaFin search and Harrisburg fast-track -> Because Nora enters public BaFin proof and O'Sullivan lists Commonwealth Metro's CFO -> Steiner summons May 21 Bern amid a 2.4M CHF Zurich payroll freeze while Bellamy locks into May 17 Harrisburg and May 19 Congress.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gets distracted by Washington and Bern and forgets her defense tomorrow.",
                    "original_chosen_reaction": "Slices straight through O'Sullivan's Commonwealth Metro trick in one sentence (citing Judge Takahashi's vendor-neutral rule!), then cleanly claims the next twenty-three hours strictly for Stowe.",
                    "new_light_reframe": "Demonstrates Miriam's commanding intellectual mastery right before her doctoral defense.",
                    "voice_fingerprint_check": "Crisp, sovereign focus ('right now I have twenty-three hours until Alder Ridge, and tonight belongs strictly to Stowe!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere pride seeing Season 4's honest refusal to crush Commonwealth Metro become a live Season 5 Congressional test, while protecting Miriam's final evening before May 14.",
                    "whole_life_pressure": "Twenty-three hours until Miriam climbs Alder Ridge while he stays lawfully down Route 12.",
                    "sensory_perceptions": {"sight": "BaFin's printed tables resting beside NEUP's clothbound book and his intact Bern slip", "hearing": "Baumann's bitter click off the Bern bridge followed by Bellamy's Harrisburg warning", "touch_and_kinesthetics": "Warm oak rail under his folded hands", "smell": "Spring breeze and dark coffee", "taste": "Clean water"},
                    "triggered_memories": ["Beat 246 Judge Takahashi confirming Commonwealth Metro stays wholly free to keep its $9M commercial contract"],
                    "emotions": {"surface_emotion": "composed alert stillness", "hidden_underlying_emotion": "quiet certainty that tonight belongs solely to Miriam before she climbs the ridge"},
                    "needs": ["Take Miriam home to Route 12 tonight with every outside phone switched dark"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule triumphant on BaFin yet sobered by Helvetia-Rhein's 2.4M CHF payroll squeeze.",
                    "whole_life_pressure": "Preparing her formal May 21 Bern presentation while reserving Friday morning purely to sit in row one of Miriam's Alder Ridge defense.",
                    "sensory_perceptions": {"sight": "BaFin's 13.8% row highlighted neatly in blue", "hearing": "Baumann's voice taut over 2.4 million francs frozen", "touch_and_kinesthetics": "Cool fountain pen cap snapping shut", "smell": "Montpelier oak", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 151 watching Adaptive pull $900k out of Amherst at Sunday noon"],
                    "emotions": {"surface_emotion": "steely econometric resolve", "hidden_underlying_emotion": "fierce disgust at Helvetia-Rhein punishing eighteen innocent Swiss students to hide its own opt-out curve"},
                    "needs": ["Celebrate Miriam cleanly tomorrow at Alder Ridge, then assemble an unbreakable May 21 Bern dossier"],
                    "intentions": "Close her laptop for the evening and attend Miriam's 10:30 AM defense on Alder Ridge tomorrow.",
                    "internal_monologue": "Helvetia-Rhein just proved who the real predator is by freezing eighteen students' payroll in ten minutes. Tomorrow belongs to Dr. Miriam Hale; Monday we finish both continents.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free readiness; crisp, grounded, and wholly centered on Stowe.",
                    "whole_life_pressure": "Twenty-three hours to Friday May 14 Alder Ridge Stowe Defense.",
                    "sensory_perceptions": {"sight": "Green maples nodding bright outside Montpelier's tall windows", "hearing": "Prof. Gert humming dryly as he stacks BaFin binders away", "touch_and_kinesthetics": "Smooth linen binding of her Stowe dissertation in her satchel", "smell": "Warm May air", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 58 standing completely unscripted in that exact second-floor Alder Ridge seminar room"],
                    "emotions": {"surface_emotion": "luminous calm command", "hidden_underlying_emotion": "deep joyful anticipation for tomorrow morning"},
                    "needs": ["Go back down Route 12 with Konrad tonight, turn off both phones, and wake clear-headed for Friday"],
                    "intentions": "Head home to Route 12 with Konrad for a quiet evening ahead of tomorrow's defense.",
                    "internal_monologue": "Bern on May twenty-first, Harrisburg May seventeenth, Congress May nineteenth. Tomorrow morning is mine, completely clean on my own two feet.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry emeritus satisfaction seeing German public records defeat Swiss banking secrecy without a single dirty trick.",
                    "whole_life_pressure": "Helping Ruth pack tomorrow's celebration maple cake and testing Alder Ridge's public webcast stream.",
                    "sensory_perceptions": {"sight": "Miriam packing her bound dissertation without a flicker of anxiety", "hearing": "Claudia Steiner summoning Baumann on official Bern record", "touch_and_kinesthetics": "Warm brass latch on Montpelier's archive drawer", "smell": "Old books and May sunlight", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 256 dropping sourdough onto Route 12's sunny porch"],
                    "emotions": {"surface_emotion": "warm weathered pride", "hidden_underlying_emotion": "deep affection watching Miriam ready to become Dr. Miriam Hale tomorrow"},
                    "needs": ["Check Alder Ridge's webcast link one final time before 10:30 AM Friday"],
                    "intentions": "Walk out to the municipal porch with Ruth's greeting and see everyone cleanly tomorrow.",
                    "internal_monologue": "Tomorrow at ten-thirty Beatrice O'Connor, Margaret Hollis, Simone Deschamps, and I sit down to test our finest scholar in twenty years. Go rest down Route Twelve, you two.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "Shocked, furious awakening realizing Helvetia-Rhein itself just weaponized his eighteen students' payroll.",
                    "whole_life_pressure": "Staring at Helvetia-Rhein's 2.4M CHF freeze notice inside Zurich's rectorate.",
                    "sensory_perceptions": {"sight": "Two-line syndicate freeze email glowing cold on his Zurich desk", "hearing": "Eighteen junior PhD offices murmuring down the hall", "touch_and_kinesthetics": "Fingers gripping the walnut desk edge", "smell": "Swiss rain", "taste": "Bitter espresso"},
                    "triggered_memories": ["Swearing after Martin Lindqvist fell that Zurich would never again let a commercial donor buy its silence"],
                    "emotions": {"surface_emotion": "icy bruised composure", "hidden_underlying_emotion": "rising fury realizing Helvetia-Rhein lied to him and just turned his students into hostages"},
                    "needs": ["Decide before May 21 whether he defends Helvetia-Rhein's silence or protects Zurich's integrity"],
                    "intentions": "Call Zurich's university rectorate immediately to demand an emergency bridge reserve before May 21.",
                    "internal_monologue": "They swore in writing they scrubbed Martin's code in 2025, BaFin caught them at thirteen point eight percent, and their first move was freezing my students' stipends. Maybe Dr. Lindholm was not the one holding the knife.",
                    "offscreen_activity": "Confronts Zurich's rectorate over Helvetia-Rhein's retaliatory 2.4M CHF graduate payroll freeze ahead of Bern's May 21 hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s268},
        "player_handoff": {
            "active_dilemma": "Thursday night settles quiet over Route 12 twelve hours before Miriam climbs Alder Ridge for her May 14 Stowe Dissertation Defense while you honor your permanent campus ban off-campus.",
            "prompt": "How do you spend this quiet Thursday evening inside the Route 12 cabin with wholly trigger-free Miriam before she climbs the ridge tomorrow morning?",
        },
    }))

    return beats


def build_beats_269_to_272() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 269-272 (Thu May 13 night -> Fri May 14 afternoon)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 269: Thu May 13, 2027 - 9:40 PM | Route 12 Cedar Cabin | "Eve of the Ridge"
    # =========================================================================
    p269 = (
        "Advancing ten hours and ten minutes into a clear, lilac-scented Thursday night at 9:40 PM inside our Route "
        "12 cedar cabin twelve hours before Miriam climbs Alder Ridge for her Friday, May fourteenth Stowe "
        "Dissertation Defense, I power both phones completely dark and lay NEUP's clothbound hardcover beside Beat "
        "Sixteen's creased white index card, my intact October 2028 Bern censure slip (seventeen honest months still "
        "untouched), and Miriam's bound Stowe dissertation on the far pine table. Offering zero defense advice, zero "
        "hints on Burlington versus Basel, and zero regret over honoring my permanent Alder Ridge campus ban from "
        "this porch tomorrow morning, I step unhurried to the hearth bench where wholly trigger-free Miriam watches "
        "May starlight over the Green Mountains and bring my warm palms gently to her cheeks as she smiles up."
    )
    s269 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Clear May starlight silvers pine boughs outside open casements. Low lamp glow warms Miriam's bound Stowe dissertation, Beat Sixteen's creased white card, NEUP's hardcover, and Konrad's intact Bern slip as Miriam slips smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "soft_amber_lamp_and_may_starlight_through_open_casements",
                "atmosphere": "luminous_unhurried_eve_of_stowe_dissertation_defense",
            },
            cause="Konrad and wholly trigger-free Miriam shut off both phones twelve hours before May 14",
        ),
        "",
        "MIRIAM",
        "Seven full months from a rainy library table to tomorrow morning on that exact ridge, Konrad, and look how quiet this cabin sits tonight: zero coaching notes, zero hints about Burlington or Basel, zero bitter words about staying down Route Twelve while Tobias drives me up the hill. You have no idea how much peace it gives me knowing every single sentence I speak tomorrow morning belongs one hundred percent to my own voice, and knowing you will be sitting right here on our porch listening over the public webcast without bending a single rule.",
        "Now stop guarding tomorrow's clock completely and come close to me in this warm spring air. Let me slide this dark cotton shirt smoothly off your shoulders so my palms can rest warm right against your chest. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_calm_command -> deeply_present_chosen_sensual_warmth",
                "physiological": "warm_even_breath_and_unhurried_pulse_against_konrad_in_may_night_air",
            },
            cause="Wholly trigger-free Miriam initiates deeply present adult warmth on the eve of her Stowe defense",
        ),
        "",
        "She lifts gently to kiss his lips slow and deep as his warm hands settle along her waist.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before tracing gently along the line of my jaw and down the quiet curve of my neck. Feel how light and steady my breath stays right beneath your fingertips when not one committee, Senate bill, or Bern docket sits inside these pine walls? Slide both warm hands smoothly beneath the soft linen along my waist and ribs and draw me flush against you.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft linen cleanly off my shoulder and pull me down beside you onto the warm quilt.",
        "",
        "Folded linen rests across the cedar bench as soft lamp light settles over skin and May night air. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "composed_alert_stillness -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad meets Miriam completely unarmored and wholly present on the night before her doctoral defense",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this May night. Not one parlor trick left anywhere in our lives, not one score kept, and nothing inside this cabin except two free adults choosing the exact same room. Tomorrow morning we pour Briggs dark Sumatran in bright sunlight and I climb that hill cleanly. Tonight hold me close against you, kiss me slowly, and let the Green Mountains keep watch until dawn.",
    ])
    beats.append((p269, {
        "turn_metadata": {
            "beat_id": 269,
            "scene_title": "Eve of the Ridge",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-13T21:40:00Z",
            "in_world_day_label": "Thursday, May 13, 2027 - 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m from Beat 268 (Thu May 13 11:30 AM) to Thu May 13 9:40 PM.",
            "why_cut_here": "Delivers Chunk 19's second earned consenting-adult intimacy beat (50% non-graphic soft-erotic adult prose paired with Beat 270's crisp HBO fade-to-black), honoring Miriam's total autonomy twelve hours before her May 14 Stowe defense.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad claim one wholly unguarded, unhurried spring night together before Miriam earns her doctorate on the hill where Konrad remains permanently barred",
                    "what_if_they_fail": "Letting Harrisburg, Bern, or May 18 intrude tonight would rob Miriam of her earned eve-of-defense peace",
                    "why_now": "Thursday May 13 night - twelve hours before Friday May 14's Stowe Dissertation Defense",
                },
                "value_charge_flip": "pre_defense_eve: four_trigger_tension -> serene_luminous_adult_closeness",
                "active_opposition_and_clock": "Fri May 14 10:30 AM Stowe Defense + Mon May 17 PA Senate + Tue May 18 Miriam Choice + Wed May 19 Congress + Thu May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Honoring an irreversible campus exile gracefully so the night before Miriam's triumph carries zero unspoken resentment and total mutual joy.",
            "pressure_and_dilemma": "Hold space completely without hovering, coaching, or clinging as morning approaches.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora rests in Montpelier ahead of sitting in row one for Miriam's defense tomorrow."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel pause Boston prep cleanly for Friday morning while monitoring Harrisburg."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern's May 21 Open Archive Provenance Hearing stands calendared on Docket 2028-09."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy preps Harrisburg's Monday May 17 floor defense."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Miriam defends Stowe completely on her own scholarly legs tomorrow at 10:30 AM", "He will watch lawfully from Route 12 via Alder Ridge's open public webcast honoring his permanent campus ban"],
                    "falsely_believes": ["Miriam's defense committee will focus primarily on Stowe's June 2026 rural Vermont methods"],
                    "hides": ["Quiet awe at how completely unrigged their life has become since October 15"],
                    "must_not_know": ["What exact sharp European-scalability challenge Prof. Simone Deschamps will pose tomorrow"],
                    "nested_tom": ["Konrad knows Miriam feels zero lingering shadow from Beat 1 entering tomorrow morning"],
                },
                "npc_miriam": {
                    "knows": ["Konrad stayed completely off her slides and completely off her May 18 fellowship scale", "Tobias arrives at 9:15 AM tomorrow to drive her up the ridge"],
                    "falsely_believes": ["She is fully ready for every methodological angle tomorrow"],
                    "hides": ["Deep, glowing happiness realizing she gets to bring her doctorate home to this exact porch tomorrow afternoon"],
                    "must_not_know": ["That Deschamps will test her directly on Julian Ferrara's 74.6% multi-comorbidity variance"],
                    "nested_tom": ["Miriam knows Konrad is genuinely proud to stay down Route 12 so her moment stays wholly hers"],
                },
            },
            "cause_and_effect": "Beat 268 May 17-21 convergence -> Because Miriam and Konrad shut off both phones and protect the eve of her defense cleanly -> They wake clear-eyed and unhurried on Friday, May 14.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Asks Konrad to practice Q&A questions or sighs wistfully that he cannot attend in person.",
                    "original_chosen_reaction": "Celebrates that his honoring the campus ban cleanly keeps every word of her defense 100% hers, then turns completely into warm, unhurried adult closeness.",
                    "new_light_reframe": "Turns a permanent Season 1 scar into a quiet proof of mature respect.",
                    "voice_fingerprint_check": "Grounded, luminous adult warmth ('knowing every single sentence I speak tomorrow morning belongs one hundred percent to my own voice').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded serenity wholly free of old control reflexes or wounded pride over Alder Ridge.",
                    "whole_life_pressure": "Waking early to brew openly bought Briggs dark Sumatran coffee before Tobias arrives at 9:15 AM.",
                    "sensory_perceptions": {"sight": "May starlight across green ridge pines and warm lamp light on Miriam's face", "hearing": "Night peepers in the Vermont hollow and Miriam's slow steady breath", "touch_and_kinesthetics": "Warmth of her skin and soft linen beneath his palms", "smell": "May lilac breeze and cedar", "taste": "Warm kiss"},
                    "triggered_memories": ["Beat 11 the first quiet night after ten in North Hall's rain-swept attic"],
                    "emotions": {"surface_emotion": "deep serene tenderness", "hidden_underlying_emotion": "fierce quiet joy knowing tomorrow belongs entirely to Dr. Miriam Hale"},
                    "needs": ["Hold Miriam close through the clear May night until morning"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free adult passion and grounded calm before her doctoral defense.",
                    "whole_life_pressure": "Waking rested for Tobias's 9:15 AM drive up Alder Ridge.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded dark eyes in soft lamp glow", "hearing": "Spring night breeze brushing cedar eaves", "touch_and_kinesthetics": "Warmth of Konrad's hands steady along her waist and spine", "smell": "Pine, lilac, and warm skin", "taste": "Warmth of his mouth"},
                    "triggered_memories": ["Beat 255 birch firelight in April when Konrad refused to put half a gram on her scale"],
                    "emotions": {"surface_emotion": "warm unhurried passion", "hidden_underlying_emotion": "complete readiness to step onto Alder Ridge completely free"},
                    "needs": ["Rest deeply beside Konrad until bright May morning"],
                    "intentions": "Share unhurried intimacy and wake radiant for Friday morning.",
                    "internal_monologue": "Tomorrow at ten-thirty I walk into that exact second-floor room on my own two feet. Tonight there is nowhere on earth I would rather be than right here beside him.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_deschamps",
                    "entity_type": "human",
                    "unconscious_effects": "Rigorous European anthropological standards; refuses to hand Miriam an easy pass just because she offered her the Basel/Geneva chair.",
                    "whole_life_pressure": "Reviewing Miriam's Stowe footnotes in her Montpelier inn room after flying in from Geneva.",
                    "sensory_perceptions": {"sight": "Miriam's Stowe manuscript beside NEUP's published hardcover containing Ferrara's 74.6% dissent", "hearing": "Montpelier night traffic fading quiet", "touch_and_kinesthetics": "Pencil jotting one sharp comparative question on page 192", "smell": "Inn cedar and tea", "taste": "Chamomile"},
                    "triggered_memories": ["Reading Stowe's June 2026 consent ledger alongside Europe's 2027 Open Interface Charter"],
                    "emotions": {"surface_emotion": "crisp scholarly rigor", "hidden_underlying_emotion": "genuine excitement to test whether Miriam truly meets the highest European bar"},
                    "needs": ["Test Miriam rigorously on European urban scalability and Ferrara's 74.6% variance tomorrow morning"],
                    "intentions": "Join Beatrice O'Connor, Arthur Gert, and Margaret Hollis at Alder Ridge at 10:00 AM sharp.",
                    "internal_monologue": "Offering someone a Geneva-Basel chair is all the more reason to test her harder tomorrow morning, not softer. Let us see how Stowe answers multi-comorbidity complexity.",
                    "offscreen_activity": "Prepares her rigorous external-examiner defense questions at the Montpelier Inn after arriving from Geneva.",
                },
            ],
        },
        "screenplay_beat": {"script": s269},
        "player_handoff": {
            "active_dilemma": "Friday, May 14 dawns blazing bright over the Green Mountains as Tobias Marsh pulls up the Route 12 gravel lane to drive Miriam up Alder Ridge for her 10:30 AM Stowe Dissertation Defense.",
            "prompt": "How do you cut cleanly to 9:15 AM Friday morning over openly bought Briggs dark Sumatran coffee and walk Miriam strictly to the Route 12 gravel edge honoring your permanent campus ban?",
        },
    }))

    # =========================================================================
    # BEAT 270: Fri May 14, 2027 - 9:15 AM | Route 12 Cedar Cabin & Gravel Lane | "Honoring the Boundary"
    # =========================================================================
    p270 = (
        "Cutting cleanly across an eleven-hour-and-thirty-five-minute overnight fade-to-black into blindingly clear "
        "Friday morning sunlight at 9:15 AM, May fourteenth inside our Route 12 cedar cabin, I pour two steaming mugs "
        "of openly bought coarse-grind dark Sumatran coffee from Briggs Coffee Roasters and lay the plain paper store "
        "receipt face-up beside Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip "
        "(seventeen honest months still untouched) as Miriam slides her bound Stowe dissertation and June 2026 dairy-"
        "coop ledger cleanly into her leather satchel. Walking outside with her onto the sunlit pine gravel when "
        "Tobias Marsh's car crunches up the lane strictly off-clock to drive her up Alder Ridge, I stop squarely at "
        "the edge of the Route 12 gravel without asking for a one-day campus pass, kiss her cleanly in bright May "
        "sunlight, and confirm I will be right here on this porch tuning into Alder Ridge's lawful public webcast at "
        "ten-thirty sharp."
    )
    s270 = "\n".join([
        "FADE TO BLACK.",
        "",
        "EXT. ROUTE 12 CEDAR CABIN PORCH AND GRAVEL LANE - MORNING",
        "",
        "Blazing May sun warms green pines. Steam lifts from two Briggs dark Sumatran mugs beside the face-up receipt as Miriam buckles her satchel and Tobias Marsh steps out of his sedan on the gravel drive. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "dazzling_friday_may_14_morning_sun_over_green_pines",
                "atmosphere": "crisp_joyful_sendoff_honoring_permanent_campus_ban_cleanly",
            },
            cause="Miriam departs with Tobias for her 10:30 AM Alder Ridge Stowe Defense while Konrad faithfully stays off-campus",
        ),
        "",
        "TOBIAS",
        "Nine-fifteen sharp, zero legal briefs inside my trunk, and Ruth just threatened Prof. Gert with a wooden spoon if he touches the celebration maple cake before four o'clock! Chairwoman Margaret Hollis, Prof. Beatrice O'Connor, Arthur, and visiting examiner Simone Deschamps are already setting up the second-floor seminar room, and Dr. Nora Lindholm saved two front seats by the north window!",
        "Also checked the open public webcast link from Montpelier five minutes ago, Konrad: crystal-clear camera on the oak podium, zero campus trespass, wholly public civic stream starting at ten-thirty sharp!",
        "",
        "Miriam pauses beside the open passenger door, setting her hand lightly on Konrad's shoulder in the bright mountain air, her dark eyes clear and wholly unafraid. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "deeply_present_chosen_sensual_warmth -> radiant_clear_eyed_defense_readiness",
                "clothing_appearance": "tailored_navy_linen_blazer_over_cream_blouse_carrying_stowe_satchel",
            },
            cause="Miriam heads up Alder Ridge completely free, carrying Stowe's June 2026 ledger on her own scholarly legs",
        ),
        "",
        "MIRIAM",
        "Look at you stopping dead clean at the edge of the Route Twelve gravel without once asking Arthur or Margaret Hollis for a sneaky one-day visitor badge! Seven months ago you surrendered your keycard at noon so Stowe would stay spotless, and today you are still honoring every foot of that line so nobody on Alder Ridge can ever whisper a shadow over my degree.",
        "Keep the Briggs pot warm and sit right on those sunlit cedar steps at ten-thirty with your coffee, Konrad! Simone Deschamps is NOT going to throw me softballs from Geneva, and I would not respect her if she did! When Tobias brings me back down this pine lane at four-fifteen carrying Ruth's maple cake, we pour two more cups and look straight at Monday's three clocks together!",
        "",
        "TOBIAS",
        "Climb aboard, soon-to-be Dr. Hale! Do not leave the porch until noon, Konrad, because you are about to hear the finest thesis defense Vermont has seen in twenty years!",
        "",
        "Tobias's sedan eases smoothly back down the sunlit pines toward Route 100. On the quiet cedar table inside, Konrad's laptop screen glows open onto Alder Ridge's public doctoral-defense webcast portal counting down to 10:30 AM. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deeply_present_unarmored_tenderness -> austere_radiant_off_campus_pride",
            },
            cause="Konrad honors his permanent campus ban to the inch while preparing to watch Miriam's defense lawfully over the open public webcast",
        ),
    ])
    beats.append((p270, {
        "turn_metadata": {
            "beat_id": 270,
            "scene_title": "Honoring the Boundary",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-14T09:15:00Z",
            "in_world_day_label": "Friday, May 14, 2027 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 35 minutes",
            "calendar_check": "Advances monotonically +11h 35m via crisp HBO fade-to-black from Beat 269 (Thu May 13 9:40 PM) to Fri May 14 9:15 AM; Friday May 14 verified.",
            "why_cut_here": "Executes the defining permanent-cost moment of Season 5 Act I: Konrad walks Miriam strictly to the Route 12 gravel edge without requesting a visitor waiver, honoring his permanent Alder Ridge campus ban faithfully as Tobias drives her up the hill and the lawful public webcast opens.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam climbs Alder Ridge to earn her doctorate wholly on her own scholarly legs while Konrad enforces his own permanent campus ban so zero shadow touches her degree",
                    "what_if_they_fail": "Asking for an exception or hovering near the gate would undercut seven months of earned institutional integrity",
                    "why_now": "Friday May 14 9:15 AM - seventy-five minutes before Alder Ridge's 10:30 AM Stowe Dissertation Defense opens",
                },
                "value_charge_flip": "permanent_ban_scar: painful_exile -> honored_proof_of_respect",
                "active_opposition_and_clock": "Fri May 14 10:30 AM Stowe Dissertation Defense (Simone Deschamps external examination).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving that permanent scars remain real even on the brightest morning of the series.",
            "pressure_and_dilemma": "Stay faithfully off-campus on Route 12 while the woman you love faces rigorous examination in the very room where your story began.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora waits in row one inside Alder Ridge's seminar room holding her seat purely as Miriam's friend and colleague."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel work in Boston ahead of Monday May 17 Harrisburg while waiting to call Miriam at 4:15 PM."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 awaits May 21."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy preps Harrisburg's Monday May 17 Senate vote."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Alder Ridge's open public webcast goes live at 10:30 AM", "Tobias is driving Miriam up the hill cleanly off-clock", "Prof. Beatrice O'Connor, Margaret Hollis, Arthur Gert, and Simone Deschamps sit on the defense committee"],
                    "falsely_believes": ["The defense will wrap peacefully without any sharp curveball"],
                    "hides": ["A brief quiet wish he could sit in the back row beside Nora, set aside cleanly without complaint"],
                    "must_not_know": ["What specific comparative critique Simone Deschamps is about to press on Ferrara's 74.6% multi-comorbidity table"],
                    "nested_tom": ["Konrad knows Miriam deeply respects his strict adherence to his Beat 51 permanent campus ban"],
                },
                "npc_miriam": {
                    "knows": ["Simone Deschamps will test her rigorously rather than tossing softballs", "Konrad is watching lawfully from Route 12's sunny porch"],
                    "falsely_believes": ["Her hardest question will center purely on rural dairy-coop sampling"],
                    "hides": ["Electric pride stepping into that exact room wholly trigger-free and wholly ready"],
                    "must_not_know": ["That Deschamps will cite Julian Ferrara's published 74.6% NEUP table directly during Q&A"],
                    "nested_tom": ["Miriam knows Tobias and Nora will cheer louder than anyone when the committee votes"],
                },
            },
            "cause_and_effect": "Beat 269 peaceful eve -> Because Konrad honors his Beat 51 permanent campus ban at the Route 12 gravel edge -> Miriam climbs Alder Ridge completely on her own two feet with zero shadow over her defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Wishes aloud that the trustees had lifted Konrad's ban just for today.",
                    "original_chosen_reaction": "Explicitly celebrates that Konrad refused to ask for a sneaky one-day visitor badge, affirming that honoring the real boundary protects her degree cleanly.",
                    "new_light_reframe": "Reinforces the series' core anti-reset ethos in bright daylight.",
                    "voice_fingerprint_check": "Direct, affectionate, sharp-minded pride ('without once asking Arthur or Margaret Hollis for a sneaky one-day visitor badge!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere, luminous pride honoring every millimeter of his permanent Alder Ridge campus ban.",
                    "whole_life_pressure": "Waiting peacefully on the Route 12 porch with Briggs dark Sumatran coffee as 10:30 AM approaches.",
                    "sensory_perceptions": {"sight": "Tobias's sedan disappearing down sunlit green pines while the open webcast countdown glows on pine", "hearing": "Gravel crunching away followed by spring birdsong in the hollow", "touch_and_kinesthetics": "Warm ceramic mug and Beat 16's white card beside his wrist", "smell": "Dark Sumatran roast and warm pine needles", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 42 setting his plastic campus keycard cleanly onto the oak return tray at 11:55 AM"],
                    "emotions": {"surface_emotion": "calm luminous pride", "hidden_underlying_emotion": "profound quiet happiness watching Miriam step wholly free into her own triumph"},
                    "needs": ["Watch Miriam's defense cleanly on the open public webcast without crossing a single boundary"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free scholarly command and joy.",
                    "whole_life_pressure": "Seventy-five minutes until 10:30 AM defense call.",
                    "sensory_perceptions": {"sight": "Konrad standing tall in bright May sun at the edge of the Route 12 gravel", "hearing": "Tobias grinning warmly behind the wheel", "touch_and_kinesthetics": "Smooth linen lapel and heavy bound Stowe satchel across her knees", "smell": "Fresh May air and Briggs coffee", "taste": "Rich dark Sumatran"},
                    "triggered_memories": ["Beat 58 reclaiming Stowe's June 2026 timestamps completely unscripted"],
                    "emotions": {"surface_emotion": "radiant poised confidence", "hidden_underlying_emotion": "sharp healthy adrenaline for Simone Deschamps's examination"},
                    "needs": ["Defend Stowe fearlessly and completely on her own two feet"],
                    "intentions": "Ride up Route 100 with Tobias and meet Beatrice O'Connor, Arthur Gert, Margaret Hollis, and Simone Deschamps.",
                    "internal_monologue": "He stayed clean at the gravel line so not one speck of campus politics touches this morning. Let us go climb that ridge and earn Dr. Miriam Hale.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, unburdened friendship wholly cleared by Judge Morales.",
                    "whole_life_pressure": "Parking cleanly at North Hall before 9:55 AM.",
                    "sensory_perceptions": {"sight": "Bright May sun across pine needles and two happy faces", "hearing": "Miriam teasing about Simone Deschamps not throwing softballs", "touch_and_kinesthetics": "Steering wheel warm in his palms", "smell": "Pine air", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 119 sprinting Kendall Square snow to deliver Brunner's seal"],
                    "emotions": {"surface_emotion": "bright loyal humor", "hidden_underlying_emotion": "deep quiet gratitude for surviving seven wild months with every friend intact"},
                    "needs": ["Drive Miriam safely up the ridge and applaud loudest when the committee votes"],
                    "intentions": "Drive Miriam straight up to Alder Ridge North Hall ahead of 10:30 AM.",
                    "internal_monologue": "Not a single brief, motion, or subpoena in my trunk today. Just a great drive up a green mountain.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_oconnor",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast anthropological rigor chairing Alder Ridge's highest-profile defense in a decade.",
                    "whole_life_pressure": "Double-checking the public webcast camera angle beside Margaret Hollis and Arthur Gert.",
                    "sensory_perceptions": {"sight": "Sunlit oak table inside the second-floor seminar room", "hearing": "Simone Deschamps reviewing page 192 calmly", "touch_and_kinesthetics": "Heavy linen defense sign-off folio", "smell": "Spring breeze through tall leaded windows", "taste": "Plain black tea"},
                    "triggered_memories": ["Reading Miriam's AARC open-methodology commendation last autumn"],
                    "emotions": {"surface_emotion": "crisply formal warmth", "hidden_underlying_emotion": "high expectation for a landmark defense"},
                    "needs": ["Run a spotless, unsparing, wholly independent doctoral defense at 10:30 AM"],
                    "intentions": "Convene the Stowe Dissertation Defense Committee cleanly at 10:30 AM sharp.",
                    "internal_monologue": "Every seat is filled, the public stream is clean, and Simone Deschamps brought real European teeth. Let us see how Miriam Hale holds the floor.",
                    "offscreen_activity": "Convenes Miriam's Stowe Dissertation Defense Committee inside Alder Ridge's sunlit second-floor seminar room alongside Margaret Hollis, Prof. Gert, and Prof. Simone Deschamps.",
                },
            ],
        },
        "screenplay_beat": {"script": s270},
        "player_handoff": {
            "active_dilemma": "Two hours and thirty-five minutes later at 11:50 AM, watching lawfully on Alder Ridge's open public webcast from your sunlit Route 12 porch, the defense reaches its climactic final question as Prof. Simone Deschamps puts her toughest European scalability challenge directly to Miriam.",
            "prompt": "How do you watch silently off-campus from your Route 12 porch as Miriam answers Simone Deschamps's sharpest challenge and the Alder Ridge committee calls the final doctoral vote?",
        },
    }))

    # =========================================================================
    # BEAT 271: Fri May 14, 2027 - 11:50 AM | Alder Ridge Second-Floor Seminar Room (Public Webcast) | "Doctor Miriam Hale"
    # =========================================================================
    p271 = (
        "Advancing two hours and thirty-five minutes to 11:50 AM Friday, May fourteenth while sitting completely silent "
        "on my sunlit Route 12 cedar porch beside a cooling mug of Briggs dark Sumatran coffee and Beat Sixteen's "
        "creased white index card, honoring my permanent Alder Ridge campus ban to the inch with zero microphone and "
        "zero campus presence, I watch Alder Ridge's open public doctoral-defense webcast reach its closing round "
        "inside the exact sunlit second-floor seminar room where our story began seven months ago. Watching with "
        "unmoving pride as visiting Geneva-Basel external examiner Prof. Simone Deschamps presses Miriam hard on "
        "whether rural Stowe truly scales across fragmented European welfare states and complex multi-comorbidity "
        "households, I listen as wholly trigger-free Miriam answers entirely on her own scholarly legs and "
        "Anthropology Chair Prof. Beatrice O'Connor calls the final roll."
    )
    s271 = "\n".join([
        "INT. ALDER RIDGE SECOND-FLOOR SEMINAR ROOM - LATE MORNING",
        "",
        "Dazzling May sun floods the oak chamber. Miriam stands squared at the lectern opposite Chair Prof. Beatrice O'Connor, fifty-eight, Margaret Hollis, Prof. Gert, and Geneva examiner Prof. Simone Deschamps as Nora and Tobias watch from the packed gallery while Konrad watches silently off-campus over the public webcast. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "dazzling_may_14_sunlight_pouring_across_oak_and_open_casements",
                "atmosphere": "rigorous_triumphant_stowe_dissertation_defense_wholly_on_miriams_own_legs",
            },
            cause="Seven months after Beat 15 and Beat 58, Miriam defends her Stowe doctorate cleanly in the exact same chamber",
        ),
        "",
        "PROF. SIMONE DESCHAMPS",
        "One final hard question before the committee deliberates, Ms. Hale, because I do not hand out easy passes to scholars I admire! Stowe's seventy-nine-point-three-percent voluntary retention at minus eighteen degrees is magnificent rural ethnography, yet rural Vermont dairy co-ops share tight neighborhood trust. Cross an ocean into fragmented multi-lingual European welfare cities, OR turn to page two-sixty-four of New England University Press's brand-new monograph showing voluntary adherence dropping to seventy-four-point-six percent among working adults juggling complex multi-comorbidity regimens! Where does plain-paper autonomy hit its real empirical ceiling?!",
        "",
        "Miriam rests both open hands flat on her bound Stowe manuscript, smiling dryly across the sunlit oak with utter, unscripted scholarly command. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "role": "doctor_of_anthropology_civic_ethnographer",
                "emotional": "radiant_clear_eyed_defense_readiness -> luminous_sovereign_scholarly_triumph",
                "knowledge_gained": "earned_doctorate_in_anthropology_with_highest_distinction_unanimously_on_may_14_2027",
            },
            cause="Miriam synthesizes Stowe, Dorchester, Worcester/Lowell, and Ferrara's 74.6% multi-comorbidity variance cleanly to earn unanimous highest distinction",
        ),
        "",
        "MIRIAM",
        "Thank you for refusing softballs, Professor Deschamps, because that exact ceiling is the whole point of Chapter Five! First, plain-paper transparent exits did NOT stop at rural Stowe's seventy-nine-point-three percent: when sixty thousand urban, multi-lingual Boston renters in Dorchester saw a one-click bilingual door with zero hidden friction, voluntary retention hit SEVENTY-NINE-POINT-SIX PERCENT, and Worcester and Lowell adult refill pools hit EIGHTY-ONE-POINT-TWO PERCENT!",
        "Second, I concede Mr. Julian Ferrara's seventy-four-point-six-percent multi-comorbidity finding completely without flinching! Complex dual-condition patients DO need active human outreach, bilingual clinic navigation, and paid shift-work support rather than passive mailers. What my dissertation proves is that ninety percent of every system still runs on gravity and fatigue, AND hiding punitive friction behind opaque denominators NEVER cures complexity; it drives shift workers into emergency rooms at thirteen-point-eight percent while hiding the bill! Real civic design meets the hard seventy-four-point-six-percent margin with daylight support, NEVER with covert traps!",
        "",
        "Silence hangs bright for two seconds before Prof. Simone Deschamps lowers her pencil with an unmistakable, beaming European nod beside Prof. Gert and Margaret Hollis.",
        "",
        "PROF. BEATRICE O'CONNOR",
        "Zero further questions from this chair, and zero need for a closed hallway recess when four examiners already hold matching pens! Margaret Hollis, Arthur Gert, Simone Deschamps, record your ballots aloud onto Alder Ridge's permanent roll! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_beatrice_oconnor",
            magnitude=50,
            changes={
                "location": "alder_ridge_second_floor_seminar_room",
                "age": 58,
                "role": "alder_ridge_anthropology_defense_chair",
                "emotional": "crisply_formal_warmth -> profound_academic_pride",
            },
            cause="O'Connor calls the unanimous highest-distinction roll on Miriam's Stowe dissertation",
        ),
        "",
        "PROF. SIMONE DESCHAMPS",
        "Pass with highest distinction, unreservedly! That answer on multi-comorbidity daylight belongs in every ministry in Europe!",
        "",
        "PROF. GERT",
        "Pass with highest distinction! Seven months ago an anthropologist told this hilltop what the remaining ten percent was for, and today she just proved it in stone!",
        "",
        "PROF. BEATRICE O'CONNOR",
        "Unanimous across all four chairs, with Chairwoman Margaret Hollis concurring! By authority of the Alder Ridge Seminar faculty, congratulations, DOCTOR MIRIAM HALE! Applause breaks warm across the packed room as Nora and Tobias leap to their feet while down Route Twelve on a sunlit cedar porch, the open public webcast carries every cheer cleanly across the hollow.",
    ])
    beats.append((p271, {
        "turn_metadata": {
            "beat_id": 271,
            "scene_title": "Doctor Miriam Hale",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2027-05-14T11:50:00Z",
            "in_world_day_label": "Friday, May 14, 2027 - 11:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from Beat 270 (Fri May 14 9:15 AM) to Fri May 14 11:50 AM.",
            "why_cut_here": "Delivers Season 5 Act I's emotional peak: wholly trigger-free Miriam conquers the exact Alder Ridge chamber of Beats 15 and 58 completely on her own scholarly legs (answering Deschamps's rigorous test on Ferrara's 74.6% multi-comorbidity ceiling!) to earn Dr. Miriam Hale with unanimous highest distinction while Konrad watches faithfully off-campus via public webcast.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Deschamps demands Miriam prove plain-paper autonomy survives European urban scale and multi-comorbidity complexity before conferring her doctorate",
                    "what_if_they_fail": "Passing merely on rural nostalgia would leave Stowe vulnerable to paternalistic policy counter-arguments",
                    "why_now": "Friday May 14 11:50 AM - the closing question of Miriam's formal Alder Ridge Stowe Dissertation Defense",
                },
                "value_charge_flip": "miriam_scholarly_arc: graduate_fellow_testing_gravity -> doctor_miriam_hale_highest_distinction",
                "active_opposition_and_clock": "Simone Deschamps's rigorous final examination question bridging rural Stowe, urban Dorchester, and Ferrara's 74.6% complexity variance.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving that Miriam's Beat 1 ninety-ten thesis is neither naive rural romanticism nor blind anti-interventionism, but a durable civic framework honest about complexity.",
            "pressure_and_dilemma": "Answer Deschamps's sharpest European critique completely unscripted while Konrad honors his permanent campus ban faithfully off-campus.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora applauds fiercely from row one before returning to her May 21 Bern BaFin dossier."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel track Harrisburg ahead of calling Route 12 at 4:15 PM to congratulate Dr. Miriam Hale."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's May 21 Bern Provenance Hearing sits seven days ahead."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy braces for Harrisburg's Monday May 17 Senate preemption vote."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She just earned Dr. Miriam Hale unanimously with highest distinction on her own scholarly legs", "Konrad watched every word lawfully over Alder Ridge's open webcast down Route 12"],
                    "falsely_believes": ["She can hold off facing Burlington vs. Basel/Geneva until after Friday afternoon's cake"],
                    "hides": ["An overwhelming urge to get straight down Route 12 into Konrad's arms"],
                    "must_not_know": ["What exact Monday morning whip count Bellamy is about to report at 4:15 PM"],
                    "nested_tom": ["Miriam knows Simone Deschamps's beaming endorsement just made Basel/Geneva even more vividly real"],
                },
                "pc_konrad": {
                    "knows": ["Miriam just earned Dr. Miriam Hale unanimously with highest distinction", "Her synthesis of Stowe 79.3%, Dorchester 79.6%, Worcester/Lowell 81.2%, and Ferrara's 74.6% was wholly her own"],
                    "falsely_believes": ["He has a full quiet weekend before Harrisburg and Bern start moving"],
                    "hides": ["Fierce, unshielded pride sitting alone on his sunny porch listening to the chamber applaud"],
                    "must_not_know": ["That Harrisburg's Monday May 17 whip count just shifted razor-close while he watched the webcast"],
                    "nested_tom": ["Konrad knows honoring his campus ban made Miriam's victory completely untouchable"],
                },
            },
            "cause_and_effect": "Beat 270 Konrad honoring his campus ban at Route 12 -> Because wholly trigger-free Miriam answers Deschamps's sharpest urban and multi-comorbidity test on her own legs -> Alder Ridge confers Dr. Miriam Hale unanimously with highest distinction.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_deschamps",
                    "obvious_cliche_reaction": "Offers gentle praise and waves Miriam through without real intellectual pressure.",
                    "original_chosen_reaction": "Tests Miriam sharply on both European urban fragmentation AND Julian Ferrara's published 74.6% multi-comorbidity variance before enthusiastically awarding highest distinction.",
                    "new_light_reframe": "Makes Dr. Miriam Hale's doctorate genuinely earned and weaves all four prior seasons' empirical findings into one unified intellectual climax.",
                    "voice_fingerprint_check": "Crisp French-Swiss rigor ('Where does plain-paper autonomy hit its real empirical ceiling?!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free luminous sovereignty; every ounce of Beat 1's promise fulfilled in bright Vermont sun.",
                    "whole_life_pressure": "Receiving hugs from Nora, Tobias, Gert, and Margaret before driving down Route 12 at four with Ruth's maple cake.",
                    "sensory_perceptions": {"sight": "Blazing May sun across the exact oak table where she once stood under AARC's projector", "hearing": "Warm applause echoing off tall paneled walls", "touch_and_kinesthetics": "Bound Stowe manuscript steady under her open palms", "smell": "Spring wind through tall leaded windows", "taste": "Dry throat turning bright with relief"},
                    "triggered_memories": ["Beat 1 defining the remaining ten percent in the rainy seminar library", "Beat 58 reclaiming June Stowe consent sheets before Martin Lindqvist"],
                    "emotions": {"surface_emotion": "radiant grounded triumph", "hidden_underlying_emotion": "fierce joy rushing toward Route 12's cedar porch"},
                    "needs": ["Thank her committee cleanly, share lunch with her friends, and drive straight down Route 12 to Konrad"],
                    "intentions": "Collect her signed doctoral certificate and ride down Route 12 with Tobias, Gert, and Nora by 4:15 PM.",
                    "internal_monologue": "Doctor Miriam Hale. Unanimous with highest distinction, zero strings, zero shadows, and Konrad heard every word honestly from our sunny porch.",
                },
                {
                    "character_id": "npc_simone_deschamps",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine scholarly exhilaration hearing an ethnographer integrate empirical medical variance cleanly without dogma.",
                    "whole_life_pressure": "Catching Saturday's return flight to Geneva while hoping Miriam signs Basel/Geneva by Tuesday noon.",
                    "sensory_perceptions": {"sight": "Miriam answering completely unscripted with glowing precision", "hearing": "Prof. Gert's dry laugh as all four votes hit highest distinction", "touch_and_kinesthetics": "Pen signing the formal dissertation attestation sheet", "smell": "Green mountain spring air", "taste": "Clean tea"},
                    "triggered_memories": ["Hearing Europe's 2027 Open Interface Charter ratified eight to seven in Brussels"],
                    "emotions": {"surface_emotion": "warm intellectual delight", "hidden_underlying_emotion": "intense hope that Dr. Miriam Hale chooses Basel and Geneva on Tuesday"},
                    "needs": ["Sign the committee sheet cleanly and respect Miriam's May 18 noon deadline without pressuring her"],
                    "intentions": "Congratulate Dr. Miriam Hale warmly and wish her well ahead of Tuesday's choice.",
                    "internal_monologue": "She conceded Ferrara's seventy-four-point-six percent without blinking and turned it straight into an argument for daylight support. Geneva needs a mind like hers.",
                },
                {
                    "character_id": "npc_beatrice_oconnor",
                    "entity_type": "human",
                    "unconscious_effects": "Deep departmental pride watching Alder Ridge's finest doctoral defense close cleanly.",
                    "whole_life_pressure": "Signing final registrar forms before the afternoon faculty reception.",
                    "sensory_perceptions": {"sight": "Full gallery smiling and clapping across sunlit oak", "hearing": "All four examiners concurring without recess", "touch_and_kinesthetics": "Heavy fountain pen signing the parchment certificate", "smell": "Polished oak and spring air", "taste": "Plain water"},
                    "triggered_memories": ["Twenty years of graduate defenses on Alder Ridge"],
                    "emotions": {"surface_emotion": "proud formal warmth", "hidden_underlying_emotion": "quiet relief seeing the Seminar thriving cleanly past Walter Penn's shadow"},
                    "needs": ["Enter the unanimous highest-distinction certificate onto Alder Ridge's permanent registrar roll"],
                    "intentions": "Hand Dr. Miriam Hale her signed doctoral attestation.",
                    "internal_monologue": "Not a single recess needed. That is how an honest academic hill heals.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment watching Miriam conquer the very room where he sacrificed his Emeritus pension seven months earlier.",
                    "whole_life_pressure": "Loading Ruth's maple cake cleanly into Tobias's car for 4:15 PM at Route 12.",
                    "sensory_perceptions": {"sight": "Nora and Tobias standing cheering beside the north window", "hearing": "O'Connor speaking 'Doctor Miriam Hale' aloud", "touch_and_kinesthetics": "Warm spectacles fogging slightly in May sun", "smell": "Spring breeze", "taste": "Dry relief"},
                    "triggered_memories": ["Beat 55 forfeiting his Emeritus pension supplement to save this exact seminar"],
                    "emotions": {"surface_emotion": "dry beaming pride", "hidden_underlying_emotion": "immense gratitude that every permanent scar bought something real"},
                    "needs": ["Bring Dr. Miriam Hale and Ruth's maple cake down Route 12 by 4:15 PM"],
                    "intentions": "Sign the certificate cleanly and ride down to Konrad's cedar porch.",
                    "internal_monologue": "Doctor Miriam Hale. Every dollar of that pension bought a morning worth ten times its weight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unguarded joy for her closest intellectual equal.",
                    "whole_life_pressure": "Switching back to Bern's May 21 BaFin hearing once Friday's celebration wraps.",
                    "sensory_perceptions": {"sight": "Miriam's luminous smile across the sunlit podium", "hearing": "Simone Deschamps praising Miriam's multi-comorbidity answer", "touch_and_kinesthetics": "Hands clapping briskly beside Tobias", "smell": "Warm seminar wood", "taste": "Sweet relief"},
                    "triggered_memories": ["Beat 131 Miriam cheering in the back row when Nora earned Dr. Lindholm"],
                    "emotions": {"surface_emotion": "bright unrestrained pride", "hidden_underlying_emotion": "warm affection remembering how far both of them came since Beat 1's stolen sip"},
                    "needs": ["Celebrate Dr. Miriam Hale down Route 12 with Ruth's maple cake at 4:15 PM"],
                    "intentions": "Hug Miriam cleanly and head down Route 12 with Tobias and Arthur.",
                    "internal_monologue": "Two doctors from the same rainy library table, zero NDAs, zero rigged rooms. Now let us eat Ruth's cake before Monday burns down Harrisburg and Bern.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming quiet pride watching lawfully off-campus on Route 12's sunlit porch honoring every foot of his permanent campus ban.",
                    "whole_life_pressure": "Brewing a fresh celebratory pot of openly bought Briggs dark Sumatran coffee for 4:15 PM.",
                    "sensory_perceptions": {"sight": "Miriam beaming on the public webcast screen beside his sunlit cedar rail", "hearing": "Applause echoing off his laptop speakers into quiet green Vermont pines", "touch_and_kinesthetics": "Beat 16's creased white index card resting flat under his thumb", "smell": "Warm cedar and pine resin", "taste": "Dark Sumatran"},
                    "triggered_memories": ["Beat 1 meeting Miriam's fierce challenge across two black coffees seven months ago"],
                    "emotions": {"surface_emotion": "still radiant joy", "hidden_underlying_emotion": "profound gratitude seeing her completely free and wholly triumphant"},
                    "needs": ["Welcome Dr. Miriam Hale home to the Route 12 porch at 4:15 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                    "offscreen_activity": "Watches the entire Alder Ridge open public doctoral-defense webcast silently from his off-campus Route 12 cedar porch, honoring his permanent campus ban to the inch.",
                },
            ],
        },
        "screenplay_beat": {"script": s271},
        "player_handoff": {
            "active_dilemma": "Four hours later on your sunlit Route 12 cedar porch, newly minted Dr. Miriam Hale arrives with Tobias, Prof. Gert, Ruth's maple cake, and Dr. Nora Lindholm right as Boston and Bern lock Season 5 Act II's three converging May clocks.",
            "prompt": "How do you welcome Dr. Miriam Hale home to your Route 12 porch at 4:15 PM and face the three grounded May clocks launching Season 5 Act II?",
        },
    }))

    # =========================================================================
    # BEAT 272: Fri May 14, 2027 - 4:15 PM | Route 12 Cedar Cabin Porch | "Three Clocks in May"
    # =========================================================================
    p272 = (
        "Advancing four hours and twenty-five minutes into golden Friday afternoon sunlight at 4:15 PM, May fourteenth "
        "on my Route 12 cedar cabin porch, I set five steaming mugs of openly bought Briggs dark Sumatran coffee with "
        "the plain store receipt face-up beside NEUP's clothbound hardcover, Beat Sixteen's creased white index card, "
        "and my intact October 2028 Bern censure slip (seventeen honest months still untouched, zero early "
        "commutation sought, permanent Alder Ridge campus ban honored to the foot). Meeting newly minted Dr. Miriam "
        "Hale straight at the cedar steps as Tobias Marsh, Prof. Gert carrying Ruth's warm maple cake, and Dr. Nora "
        "Lindholm pile out into the sunlit pines, I wrap my arms cleanly around Miriam in unhurried pride before we "
        "slice the cake and tap the porch speakerphone for Claire Hargrove, Dr. Rachel Solis, and Commissioner Harold "
        "Bellamy as Season Five's three May clocks lock down ahead of Chunk Twenty."
    )
    s272 = "\n".join([
        "EXT. ROUTE 12 CEDAR CABIN PORCH - LATE AFTERNOON",
        "",
        "Golden May sun floods pine planks. Newly minted Dr. Miriam Hale steps straight into Konrad's arms beside five Briggs dark Sumatran mugs, the face-up receipt, NEUP's hardcover, Beat Sixteen's card, and his intact Bern slip while Gert slices Ruth's maple cake beside Tobias and Nora as Claire, Rachel, and Harold Bellamy ring warm on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "golden_friday_may_14_afternoon_sun_over_green_ridge",
                "atmosphere": "radiant_doctorate_celebration_launching_season_5_act_2_three_clocks",
            },
            cause="Dr. Miriam Hale returns home to Route 12 wholly sovereign as May 17 Harrisburg, May 18 postdoc choice, May 19 Congress, and May 21 Bern lock cleanly",
        ),
        "",
        "PROF. GERT",
        "Slice thick, everyone! Ruth's maple cake for DOCTOR MIRIAM HALE, unanimous with highest distinction, and not one fairy-tale shortcut anywhere on our ledger: my Emeritus pension stays permanently gone, Konrad's Bern censure stays untouched at seventeen honest months, his Alder Ridge ban stayed spotless to the inch today, Amherst's two fellows remain honestly bridged to autumn, AND Tobias stayed one hundred percent off legal cases while playing finest chauffeur in Vermont!",
        "",
        "TOBIAS",
        "Wait until you hear the applause on that webcast replay, Konrad: Simone Deschamps looked ready to carry Miriam straight onto a Swissair flight! Now let Boston say congratulations before Monday steals the whole calendar!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Massive congratulations, Doctor Miriam Hale, from all four Massachusetts Open Utility cities and three hundred eighty thousand zero-surcharge Health Connector adults! Now forgive me for putting Clock One straight beside your maple cake: Commissioner Harold Bellamy just got Harrisburg's Friday whip count, and Monday May seventeenth's Pennsylvania Senate preemption floor vote sits RAZOR-TIGHT, two votes from passing! Meanwhile Meredith O'Sullivan just locked Commonwealth Metro Health's CFO into slot one for Wednesday May nineteenth before House Energy and Commerce! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire locks Clock One onto Monday May 17 Harrisburg and Wednesday May 19 Congress with Commonwealth Metro's CFO testifying",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Congratulations, Doctor Hale, truly earned! Monday morning in Harrisburg I defend our Six-State Model Transparency Floor against my own Senate Commerce Chair, and Wednesday in Washington Claire, Martha Delgado, Rachel, and I put Baystate and Merrimack Valley's real numbers beside Commonwealth Metro's CFO! Hold the line cleanly from Vermont, Mr. Lindner; zero consulting across October 2028! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Bellamy locks six states into Monday Harrisburg and Wednesday Congress under zero-PII sunlight rules",
        ),
        "",
        "NORA",
        "And Clock Two hits right behind Washington on THURSDAY, MAY TWENTY-FIRST in Bern! Dr. Claudia Steiner's clerk just reconfirmed our open-archive provenance docket on Helvetia-Rhein's BaFin thirteen-point-eight-percent curve, AND Christoph Baumann's Zurich rectorate called an emergency Monday trustee meeting over Helvetia-Rhein's frozen two-point-four million Swiss francs! One way or another, Zurich decides next week whether donors own its archive! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora locks Clock Two onto Thursday May 21 Bern Provenance Hearing amid Zurich's 2.4M CHF donor freeze",
        ),
        "",
        "The speaker clicks warm and quiet. Dr. Miriam Hale pulls both NDA-free fellowship folders, Burlington and Basel-Geneva, cleanly onto the sunlit pine beside Beat Sixteen's creased white card, lifting her dark Sumatran mug gently to Konrad's. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_sovereign_scholarly_triumph -> radiant_grounded_season_5_act_1_curtain_poise",
            },
            cause="Dr. Miriam Hale locks Clock Three wholly trigger-free for Tuesday May 18 noon beside Beat 16's card",
        ),
        "",
        "MIRIAM",
        "Monday Harrisburg, Wednesday Congress, Thursday Bern, and sitting squarely in the middle on TUESDAY, MAY EIGHTEENTH AT NOON sits Clock Three: my own unsteered pen choosing between Burlington and Basel-Geneva! Seven months from two secret coffees in a rainy library to Doctor Miriam Hale sitting in bright May sun with zero strings anywhere on this porch. Eat Ruth's maple cake while it is warm, everyone. Next week, two continents settle the final ledger!",
    ])
    beats.append((p272, {
        "turn_metadata": {
            "beat_id": 272,
            "scene_title": "Three Clocks in May",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-14T16:15:00Z",
            "in_world_day_label": "Friday, May 14, 2027 - 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h 25m from Beat 271 (Fri May 14 11:50 AM) to Fri May 14 4:15 PM.",
            "why_cut_here": "Closes Season 5 Act I on a radiant, deeply earned emotional high (Dr. Miriam Hale celebrating on Route 12's sunny porch with every permanent scar honestly honored) while locking Season 5 Act II's exact three-clock gauntlet: Mon May 17 Harrisburg & Wed May 19 Congress, Tue May 18 noon Miriam's autonomous choice, and Thu May 21 Bern.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bellamy and Claire race to hold Harrisburg May 17 and Congress May 19; Nora and Steiner face Helvetia-Rhein and Baumann's 2.4M CHF freeze in Bern May 21; wholly free Dr. Miriam Hale chooses Burlington vs. Basel/Geneva Tuesday May 18 noon",
                    "what_if_they_fail": "Federal/four-state preemption wipes out Chapter 176J & Rutledge nationwide, Helvetia-Rhein buries its 2024 export archive behind a 2.4M CHF student squeeze, and Miriam's crossroads tests everything they built",
                    "why_now": "Friday May 14 afternoon - three days before Monday Harrisburg, four days before Tuesday May 18 noon, five days before Wednesday Congress, and seven days before Thursday Bern",
                },
                "value_charge_flip": "season_5_act_1_curtain: earned_doctorate_joy -> three_clock_may_gauntlet_locked",
                "active_opposition_and_clock": "Mon May 17 PA Senate Preemption (2 votes margin) + Tue May 18 noon Miriam Postdoc Reply + Wed May 19 House Energy & Commerce (Commonwealth Metro CFO) + Thu May 21 Bern Open Archive Hearing (2.4M CHF Zurich payroll freeze).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing the series' penultimate stretch where personal autonomy, American state-regulatory sunlight, and European academic provenance all hit final verdicts inside four consecutive days.",
            "pressure_and_dilemma": "Celebrate Dr. Miriam Hale's spotless victory today while preparing for Season 5 Act II's May 17-21 convergence without breaking a single rule or steering Miriam's pen.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Locked onto Thursday May 21 Bern Provenance Hearing armed with German BaFin 13.8% proof."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Locked onto Monday May 17 Harrisburg and Wednesday May 19 Congress opposite Meredith O'Sullivan and Commonwealth Metro's CFO."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Bern Docket 2028-09 convenes Thursday May 21 amid Zurich's emergency Monday rectorate meeting over 2.4M CHF."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy defends the Six-State Model Floor on Harrisburg's razor-tight Monday floor before heading to Congress Wednesday."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Dr. Miriam Hale passed unanimously with highest distinction wholly on her own legs", "PA Senate sits 2 votes from preemption Monday May 17", "Commonwealth Metro's CFO leads O'Sullivan's Wednesday May 19 House panel", "Zurich holds an emergency rectorate meeting Monday ahead of Bern's May 21 hearing", "Miriam decides Burlington vs. Basel/Geneva Tuesday May 18 noon"],
                    "falsely_believes": ["He has already seen O'Sullivan's strongest Congressional card"],
                    "hides": ["Quiet, full-hearted happiness holding Dr. Miriam Hale on his sunny porch"],
                    "must_not_know": ["Which city Dr. Miriam Hale will sign on Tuesday May 18 noon"],
                    "nested_tom": ["Konrad knows every single friend on this porch earned their standing without a single shortcut"],
                },
                "npc_miriam": {
                    "knows": ["Her doctorate is signed and sealed with unanimous highest distinction", "Her Tuesday May 18 noon fellowship choice sits dead center between Harrisburg Monday and Congress/Bern Wednesday-Thursday", "Konrad puts zero weight on her pen"],
                    "falsely_believes": ["She will know cleanly by Monday evening which city feels truest"],
                    "hides": ["Bright exhilaration knowing whichever door she chooses Tuesday, she walks through it wholly free"],
                    "must_not_know": ["What exact offer or concession Dr. Christoph Baumann's Zurich rectorate will bring to Bern May 21"],
                    "nested_tom": ["Miriam knows Konrad is ready to honor whichever city she signs without a trace of resentment"],
                },
            },
            "cause_and_effect": "Beat 271 unanimous highest-distinction defense -> Because Dr. Miriam Hale celebrates home on Route 12 as Boston and Bern lock May 17, 18, 19, and 21 -> Season 5 Act I closes on triumphant human footing launching Chunk 20's decisive three-clock convergence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Announces her fellowship choice on the spot for an instant tidy bow.",
                    "original_chosen_reaction": "Places both NDA-free contracts face-up beside Beat 16's card as Clock Three (Tuesday May 18 noon), refusing to rush her autonomous crossroads while toasting Ruth's maple cake.",
                    "new_light_reframe": "Sustains genuine emotional suspense straight into Season 5 Act II without ever putting a trigger on Miriam.",
                    "voice_fingerprint_check": "Luminous, crisp parity ('my own unsteered pen choosing between Burlington and Basel-Geneva!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded, luminous completeness watching Dr. Miriam Hale celebrate on Route 12 while honoring every single permanent scar cleanly.",
                    "whole_life_pressure": "Seventeen honest months still untouched on Bern; next week brings Harrisburg, Miriam's Tuesday choice, Congress, and Bern.",
                    "sensory_perceptions": {"sight": "Golden May sun across NEUP's hardcover, Beat 16's white card, Ruth's maple cake, and both cream fellowship folders", "hearing": "Warm laughter around the pine table alongside Claire and Harold Bellamy's brisk voices", "touch_and_kinesthetics": "Warmth of Miriam's shoulder leaning lightly against his arm", "smell": "Warm maple cake, pine needles, and dark Sumatran roast", "taste": "Sweet maple frosting and black coffee"},
                    "triggered_memories": ["Beat 1 pouring dark Sumatran in a rainy library", "Beat 256 clinking mugs over both sides of the page"],
                    "emotions": {"surface_emotion": "austere luminous joy", "hidden_underlying_emotion": "ready stillness stepping into the final transatlantic stretch of Season 5"},
                    "needs": ["Enjoy Dr. Miriam Hale's celebration cleanly and step into Chunk 20's May 17-21 gauntlet with zero shortcuts"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free luminous sovereignty; newly minted Dr. Miriam Hale holding her own pen.",
                    "whole_life_pressure": "Four days to Tuesday May 18 noon to choose Burlington vs. Basel/Geneva.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded proud smile beside Beat 16's creased card", "hearing": "Gert, Tobias, and Nora raising coffee mugs in bright May sun", "touch_and_kinesthetics": "Warm stoneware mug clinking softly against Konrad's", "smell": "Maple cake and dark roast Sumatran", "taste": "Rich coffee and sweet maple"},
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept. Still choosing the room.'"],
                    "emotions": {"surface_emotion": "radiant unhurried joy", "hidden_underlying_emotion": "clear-eyed excitement stepping into May 18's autonomous decision"},
                    "needs": ["Savor Friday's cake and sun with the people she loves before next week's final convergence"],
                    "intentions": "Celebrate cleanly tonight and weigh Burlington vs. Basel/Geneva with total honesty ahead of Tuesday noon.",
                    "internal_monologue": "Doctor Miriam Hale, zero strings, every scar honored honestly, and Tuesday noon belongs strictly to my own pen. Let Monday bring whatever it wants.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep contented pride slicing Ruth's cake cleanly for his whole circle.",
                    "whole_life_pressure": "Walking back to tell Ruth every detail of Simone Deschamps's praise.",
                    "sensory_perceptions": {"sight": "Five friends gathered in golden May light around honest work", "hearing": "Harold Bellamy saluting Dr. Miriam Hale from Harrisburg", "touch_and_kinesthetics": "Warm cake knife slicing thick maple layers", "smell": "Maple glaze and Briggs Sumatran", "taste": "Warm maple cake"},
                    "triggered_memories": ["Beat 60 bringing Montpelier cider down Route 12 after AARC cleared Stowe"],
                    "emotions": {"surface_emotion": "dry beaming warmth", "hidden_underlying_emotion": "deep peace watching the next generation stand wholly free"},
                    "needs": ["Enjoy cake and coffee before driving home to Ruth"],
                    "intentions": "Toast Dr. Miriam Hale and keep Montpelier's public terminal ready for Monday.",
                    "internal_monologue": "Pension gone, ban honored, Amherst bridged honestly, and look at the table we built anyway. Worth every gray hair.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure loyal joy celebrating cleanly off-clock under Judge Morales's clearance.",
                    "whole_life_pressure": "Driving back to Burlington tonight ahead of his final state-court transition.",
                    "sensory_perceptions": {"sight": "Miriam's signed doctoral folder resting beside NEUP's hardcover", "hearing": "Nora plotting Monday's Bern check-in between bites of cake", "touch_and_kinesthetics": "Warm ceramic mug in his hand", "smell": "Maple cake and pine", "taste": "Sweet maple"},
                    "triggered_memories": ["Beat 253 sitting back at Montpelier's table with Judge Morales's dry clearance"],
                    "emotions": {"surface_emotion": "warm playful pride", "hidden_underlying_emotion": "deep gratitude for an unbroken circle of friends"},
                    "needs": ["Keep zero legal commentary and enjoy Friday afternoon cake"],
                    "intentions": "Toast Dr. Miriam Hale and head north before dusk.",
                    "internal_monologue": "Best Friday afternoon of the entire year. Zero briefs, great cake, and Dr. Miriam Hale.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule simmering quietly beneath genuine joy for Miriam.",
                    "whole_life_pressure": "Monitoring Zurich's emergency Monday rectorate meeting ahead of Bern's May 21 hearing.",
                    "sensory_perceptions": {"sight": "BaFin's clean ledger resting safely folded inside her satchel", "hearing": "Claire locking Monday's Harrisburg whip count on speaker", "touch_and_kinesthetics": "Warm coffee mug beside maple cake", "smell": "Dark Sumatran", "taste": "Maple frosting"},
                    "triggered_memories": ["Beat 238 admitting the room no longer feels empty after the hand closes"],
                    "emotions": {"surface_emotion": "bright affectionate wit", "hidden_underlying_emotion": "steel focus ready for Bern's May 21 reckoning"},
                    "needs": ["Celebrate Miriam completely today and prepare for Zurich's Monday rectorate fallout"],
                    "intentions": "Toast Dr. Miriam Hale and catch Sunday's train back toward Cambridge/Geneva bridge prep.",
                    "internal_monologue": "Dr. Hale and Dr. Lindholm sharing maple cake on Route Twelve. Monday Harrisburg, Tuesday Miriam's pen, Wednesday Congress, Thursday Bern. Let us finish Season Five cleanly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact locked tight onto Monday May 17 Harrisburg and Wednesday May 19 Congress.",
                    "whole_life_pressure": "Coordinating Baystate and Merrimack Valley's zero-PII testimony alongside Harold Bellamy.",
                    "sensory_perceptions": {"sight": "Four Massachusetts utility boards holding 79.6% beside six-state NAIC charts", "hearing": "Warm laughter from Route 12 before the speaker clicks off", "touch_and_kinesthetics": "Blue Harrisburg briefing folder in hand", "smell": "State Street spring air", "taste": "Black tea"},
                    "triggered_memories": ["Beat 180 winning 60-40 on the Senate floor"],
                    "emotions": {"surface_emotion": "warm gladness -> focused Monday urgency", "hidden_underlying_emotion": "iron determination to beat Meredith O'Sullivan in both Harrisburg and Washington"},
                    "needs": ["Hold Harold Bellamy's two-vote margin in Harrisburg Monday and dismantle O'Sullivan's Commonwealth Metro play Wednesday"],
                    "intentions": "Ride down to Harrisburg Sunday evening with Rachel Solis to back Bellamy's Six-State Model Floor.",
                    "internal_monologue": "Celebrate cleanly tonight, Dr. Hale. Monday morning Rachel and I stand beside Harold Bellamy in Harrisburg to hold two votes and save fifty states.",
                    "offscreen_activity": "Finalizes Massachusetts's six-state zero-PII empirical pack with Rachel Solis and Martha Delgado ahead of Monday May 17's Harrisburg Senate preemption vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s272},
        "player_handoff": {
            "active_dilemma": "Season 5 Act I closes with Dr. Miriam Hale unanimously earning highest distinction while three May clocks lock down for Season 5 Act II: Mon May 17 Harrisburg & Wed May 19 Congress (Commonwealth Metro CFO), Tue May 18 noon (Miriam's unsteered Burlington vs. Basel/Geneva choice), and Thu May 21 Bern (Helvetia-Rhein BaFin proof amid Zurich's 2.4M CHF donor payroll freeze).",
            "prompt": "Entering Chunk 20 (Season 5 Act II), how do you step into the decisive May 17-21 gauntlet across Harrisburg, Vermont, Washington, and Bern?",
        },
    }))

    return beats


def append_curated_season5_act1_qa(qa_path: Path) -> int:
    """Append curated Beat 1->272 cross-season multi-hop QA items covering Season 5 Act I."""
    existing = [json.loads(ln) for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_idx = len(existing) + 1

    curated = [
        {
            "category": "season5_act1_permanent_costs_and_campus_ban",
            "target_entity": "multi_character_permanence_beats_1_to_272",
            "evidence_beats": [42, 51, 55, 120, 247, 251, 253, 254, 257, 263, 270, 271, 272],
            "question": "Verify how Chunk 19 (Season 5 Act I, Beats 257-272) upholds EVERY permanent Season 1-4 cost, including during Miriam Hale's May 14, 2027 Alder Ridge Stowe Dissertation Defense.",
            "ground_truth": {
                "konrad_oct_2028_censure_and_early_commutation_rejected": "Bern Commission Chair Dr. Claudia Steiner formally rejects Zurich's early-commutation archive-sealing offer in Beat 263 as improper statutory bargaining, affirming Konrad's intact October 2028 censure (~17 honest months left by May 14, zero days removed, 100% pre-Oct-2028 NEUP royalties escrowed, strictly unpaid author rail behind the six-foot BPL stone sill in Beats 260 & 264 and two feet outside State Street's frosted glass in Beat 265).",
                "konrad_permanent_alder_ridge_campus_ban": "On Friday, May 14, 2027 (Beats 270-271), Konrad walks Miriam strictly to the Route 12 gravel edge without requesting a one-day visitor waiver, watching her Alder Ridge Stowe defense lawfully off-campus via Alder Ridge's open public doctoral-defense webcast while Tobias Marsh drives her up the hill.",
                "miriam_zero_triggers_and_doctorate": "Miriam Hale (age 25) remains 100% trigger-free (`active_miriam_triggers: []`), defends Stowe autonomously before Prof. Beatrice O'Connor, Margaret Hollis, Prof. Gert, and Prof. Simone Deschamps to earn Dr. Miriam Hale unanimously with highest distinction (Beat 271), and keeps her Tuesday May 18 noon Burlington vs. Basel/Geneva choice wholly unsteered (Beats 258, 267, 272).",
                "all_other_permanent_scars": "Prof. Gert's Emeritus pension stays permanently forfeited (Beats 257, 262, 272); Amherst's two deferred fellows stay honestly bridged to Autumn 2027 (Beats 257, 272); Commonwealth Metro Health lawfully kept its $9M Northstar contract under open reporting (Beats 257, 265, 268, 272); and Tobias Marsh honors Judge Morales's post-dismissal clearance strictly as an off-clock friend with zero legal advice (Beats 257, 266, 270, 272).",
            },
        },
        {
            "category": "season5_act1_zurich_article47_and_bafin_chain",
            "target_entity": "trg_bern_third_party_harm_threshold",
            "trigger_id": "trg_bern_third_party_harm_threshold",
            "evidence_beats": [120, 254, 257, 259, 262, 263, 265, 266, 268, 272],
            "question": "Trace how Season 5 Act I transforms Zurich's Sealed 2024 Archive Closure from a simple cover-up into a painful 18-student institutional dilemma, and how Nora and Konrad pierce Swiss Article 47 and Banking Secrecy lawfully.",
            "ground_truth": {
                "baumann_non_cartoon_dilemma": "Restructured Zurich Chair Dr. Christoph Baumann (age 54, Beat 259) despised Martin Lindqvist and praises NEUP's hardcover, yet opposes opening Zurich's seven unindicted 2024 commercial client rosters because Swiss Commercial Secrecy Article 47 clawbacks threaten 18 innocent junior Zurich PhD researchers' stipends.",
                "surgical_separation_and_trigger_planting": "Nora and Prof. Gert match Basel's open Beat 120 export hashes (Beat 262), clearing 6 of the 7 unindicted clients cleanly (scrubbed in 2025) while isolating client #7, Helvetia-Rhein Consumer Credit, still running k = 0.138 live in April 2027. At the Kendall Square Swiss Consulate video session (Beat 263), Konrad invokes Dr. Annika Vogel's Beat 120 provenance ruling without asking a day off October 2028, planting trg_bern_third_party_harm_threshold on Bern Chair Dr. Claudia Steiner (sparing the 6 clean clients, setting a May 21 regulatory-proof clock for Helvetia-Rhein) just as Baumann reveals Helvetia-Rhein alone funds 2.4M CHF of Zurich's graduate payroll.",
                "bafin_breakthrough_and_retaliation": "After Zurich serves a Swiss preservation notice on Nora's Six-University server (Beat 265) and Helvetia-Rhein invokes German-Swiss Banking Secrecy (Beat 266), Nora and Gert enter wholly public German BaFin 2026-2027 aggregate consumer installment-dispute bulletins confirming 13.8% opt-out abandonment (k = 0.138, p < 0.001, Beat 268). Steiner confirms BaFin sits outside Swiss Banking Secrecy and summons Baumann and Helvetia-Rhein to Bern's May 21 Open Archive Provenance Hearing as Helvetia-Rhein immediately freezes 2.4M CHF of Zurich graduate payroll.",
            },
        },
        {
            "category": "season5_act1_naic_preemption_and_cropped_dissent",
            "target_entity": "trg_naic_model_transparency_floor",
            "trigger_id": "trg_naic_model_transparency_floor",
            "evidence_beats": [245, 247, 250, 251, 254, 257, 260, 262, 264, 265, 266, 268, 272],
            "question": "Explain how Season 4's honest publication of Julian Ferrara's 6-page dissent AND Commonwealth Metro Health's lawful $9M contract both return as sharp Season 5 Act I weapons for NHAA General Counsel Meredith O'Sullivan.",
            "ground_truth": {
                "cropped_neup_dissent_backfire": "In Beat 260, Meredith O'Sullivan abandons Northstar's falsified Equation 4 completely and waves fifty pink-tabbed copies of Konrad's own NEUP hardcover opened to Ferrara's MIT-validated 74.6% multi-comorbidity table to warn NAIC Chair Commissioner Harold Bellamy (PA) of 9-12% small-group premium hikes unless Congress and four states (NY, IL, PA, TX) pass Algorithmic Trade-Secret Preemption.",
                "ferrara_public_objection_and_bellamy_trigger": "In Beat 262, Julian Ferrara himself posts a sharp two-paragraph Massachusetts DOI public objection accusing NHAA of cropping his 6-page NEUP dissent to omit his confirmation of Northstar's 13.8% shift-worker ER surge. Pairing Ferrara's letter with Massachusetts's zero-surcharge May 1 lock (380,000 adults) and Konrad's unpaid six-foot windowsill observation (Beat 264) plants trg_naic_model_transparency_floor on Bellamy, committing PA, MA, CT, MN, VT, and CO to a bipartisan zero-PII Model Floor ahead of Congress's May 19 hearing.",
                "harrisburg_and_commonwealth_metro_escalation": "On May 1 (Beat 265), NHAA drops a NY actuarial brief claiming a 6.4% MA small-group deficit (which Rachel Solis traces to one private-equity hospital billing outlier in Beat 266); PA's Senate Commerce Chair fast-tracks NHAA's bill onto Monday May 17 (2 votes from passing), AND O'Sullivan puts Commonwealth Metro Health's CFO (the Boston hospital that lawfully kept its $9M Northstar contract under Judge Takahashi's vendor-neutral rule!) into slot one for Congress's May 19 hearing (Beats 268, 272).",
            },
        },
        {
            "category": "season5_act1_miriam_defense_and_crossroads",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 58, 108, 174, 245, 253, 258, 267, 270, 271, 272],
            "question": "Trace Miriam Hale's wholly trigger-free Season 5 Act I arc across her May 14 Stowe Dissertation Defense and her autonomous Burlington vs. Basel/Geneva crossroads.",
            "ground_truth": {
                "zero_triggers_and_unweighted_scale": "Miriam stays 100% trigger-free (`active_miriam_triggers: []`). Prof. Simone Deschamps confirms the NDA-free Basel/Geneva chair requires 9 months European residence starting Sept 1, 2027 (meaning 13 months apart while Konrad honors October 2028 off-campus in Vermont) with a Tuesday May 18 noon reply cutoff opposite Burlington's Rural Civic Ethnography Fellowship (Beat 258). Across from Briggs (Beat 267), Konrad drops stoic armor to admit thirteen months apart would genuinely ache while still refusing to put half a gram on her scale.",
                "may_14_defense_synthesis": "On Friday May 14 (Beat 271), defending wholly on her own legs while Konrad watches lawfully from Route 12 via public webcast, Miriam answers Simone Deschamps's toughest scalability test by pairing Stowe (79.3% at -18F), urban Dorchester (79.6% across 60,000 multi-lingual renters), and Worcester/Lowell (81.2%) while honestly conceding Ferrara's 74.6% multi-comorbidity variance as proof that complex patients need daylight clinic support rather than covert 13.8%-ER traps. O'Connor, Hollis, Gert, and Deschamps confer Dr. Miriam Hale unanimously with highest distinction, leaving Clock Three (Tuesday May 18 noon) squarely in her own hands (Beat 272).",
            },
        },
        {
            "category": "season5_act1_active_trigger_registry_beat_272",
            "target_entity": "world_triggers_beat_272",
            "evidence_beats": [254, 263, 264, 268, 272],
            "question": "List the exact four active Season 5 conditional triggers entering Chunk 20 (Beat 273), their targets, and confirm Miriam's trigger count.",
            "ground_truth": {
                "active_triggers_at_beat_272": [
                    "trg_zurich_2028_archive_daylight_rule (active, target: npc_nora - armed with German BaFin 13.8% proof for May 21 Bern)",
                    "trg_national_open_actuarial_compact (active, target: npc_claire_hargrove - defending MA's zero-PII standard into May 17 Harrisburg & May 19 Congress)",
                    "trg_bern_third_party_harm_threshold (active, target: npc_claudia_steiner, planted Beat 263 - summons Baumann & Helvetia-Rhein to May 21 Bern while sparing 6 scrubbed clients and keeping Oct 2028 untouched)",
                    "trg_naic_model_transparency_floor (active, target: npc_harold_bellamy, planted Beat 264 - leads PA, MA, CT, MN, VT, CO onto a zero-PII Model Floor into May 17 Harrisburg & May 19 Congress)"
                ],
                "active_miriam_triggers": [],
            },
        },
        {
            "category": "season5_act1_adult_intimacy_and_friction_audit",
            "target_entity": "dramaturgy_and_pacing_beats_257_to_272",
            "evidence_beats": [259, 260, 261, 262, 265, 268, 269, 270],
            "question": "Verify Chunk 19's two consensual adult intimacy + crisp HBO fade-to-black sequences and its grounded non-polite friction beats.",
            "ground_truth": {
                "intimacy_and_fade_to_black_pairs": [
                    "Beats 261 -> 262 (Wed Apr 28 10:10 PM Cambridge Guesthouse -> +10h 05m FADE TO BLACK to Thu Apr 29 8:15 AM Briggs coffee & Helvetia-Rhein/Ferrara reveals)",
                    "Beats 269 -> 270 (Thu May 13 9:40 PM Route 12 Cabin Eve of Defense -> +11h 35m FADE TO BLACK to Fri May 14 9:15 AM gravel-line sendoff honoring Konrad's permanent campus ban)"
                ],
                "non_polite_friction_beats": [
                    "Beat 259: Dr. Christoph Baumann cuts sharply at Konrad's Vermont moralism and Nora's Six-University brand over 18 Swiss graduate stipends.",
                    "Beat 260: Meredith O'Sullivan dismisses Claire's counter-citation smoothly while waving pink-tabbed NEUP hardcovers and threatening Bellamy with PA's Senate.",
                    "Beat 265: Claire bluntly orders Nora to delay European uploads for 72 hours; Nora snaps back refusing to treat her Six-University lectureship as Massachusetts's press office until Miriam resets both lanes.",
                    "Beat 268: Baumann cuts coldly off Bern's bridge dropping Helvetia-Rhein's 2.4M CHF payroll freeze straight onto Nora's conscience."
                ],
            },
        },
        {
            "category": "season5_act1_three_clocks_launchpad_chunk_20",
            "target_entity": "season5_act2_launchpad_beat_272",
            "evidence_beats": [266, 268, 272],
            "question": "Summarize the exact three grounded May 17-21 clocks converging at Beat 272 to launch Season 5 Act II (Chunk 20, Beats 273-288).",
            "ground_truth": {
                "clock_1_harrisburg_and_congress": "Monday May 17 PA Senate preemption floor vote (2 votes from passing against Harold Bellamy's Six-State Floor) followed by Wednesday May 19 House Energy & Commerce hearing where Meredith O'Sullivan puts Commonwealth Metro Health's CFO in slot one against Massachusetts's Section 6(b) and Rutledge.",
                "clock_2_bern_open_archive_hearing": "Thursday May 21 Bern 2028 Commission Open Archive Provenance Hearing before Dr. Claudia Steiner on Helvetia-Rhein's public German BaFin 13.8% proof, preceded by Zurich's emergency Monday rectorate meeting over Helvetia-Rhein's retaliatory 2.4M CHF graduate payroll freeze.",
                "clock_3_miriam_tuesday_choice": "Tuesday May 18 noon autonomous postdoctoral decision for newly minted, 100%-trigger-free Dr. Miriam Hale between Burlington's Rural Civic Ethnography Fellowship (35 min from Route 12) and Prof. Simone Deschamps's Basel/Geneva European Civic-Anthropology Seminar chair (13 months across the Atlantic before Konrad's intact Oct 2028 Bern censure ends).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as fh:
        for offset, item in enumerate(curated):
            row = {"qa_id": f"rpg_qa_{next_idx + offset:04d}", **item}
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    return len(existing) + len(curated)


def _true_dialogue_ratio(clean_script: str) -> float:
    """Compute true spoken dialogue word ratio (excluding ALL-CAPS cues, sluglines, and action paragraphs)."""
    lines = [ln.strip() for ln in (clean_script or "").splitlines() if ln.strip()]
    dial_words = 0
    action_words = 0
    in_dial = False
    for ln in lines:
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,38}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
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
    needs_chunk_18 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 256:
            needs_chunk_18 = False
    if needs_chunk_18:
        print("=== Rebuilding Chunk 18 checkpoint idempotently (beat_count != 256) ===")
        import build_chunk_18
        build_chunk_18.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 256, f"Expected Chunk 18 checkpoint beat_count == 256, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_257_to_260()
        + build_beats_261_to_264()
        + build_beats_265_to_268()
        + build_beats_269_to_272()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 19, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 19 - Season 5 (Final Season) Act I: "
        f"The Archive, the Compact, and the Ridge (Beats 257-272): {engine.title} ==="
    )
    chunk19_visible_words = 0
    chunk19_dialogue_ratios: list[float] = []
    chunk19_true_dial_ratios: list[float] = []
    chunk19_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=257):
        raw_json_str = json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_json_str, f"Beat {offset} JSON contains em-dash"
        assert "\u2013" not in raw_json_str, f"Beat {offset} JSON contains en-dash"
        assert "\u2014" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert "\u2013" not in player_input, f"Beat {offset} player_input contains en-dash"

        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:36s} | "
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
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk19_visible_words += clean_words
        chunk19_dialogue_ratios.append(d_ratio)
        chunk19_true_dial_ratios.append(true_d)
        chunk19_sc_total += sc_count

    assert engine.beat_count == 272, f"Expected 272 cumulative beats, got {engine.beat_count}"

    # Verify exact 4 active Season 5 triggers and ZERO on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expected_s5_triggers = {
        "trg_zurich_2028_archive_daylight_rule",
        "trg_national_open_actuarial_compact",
        "trg_bern_third_party_harm_threshold",
        "trg_naic_model_transparency_floor",
    }
    assert {t.trigger_id for t in active_tr} == expected_s5_triggers, (
        f"Unexpected active/suppressed triggers at Beat 272: {[t.trigger_id for t in active_tr]}"
    )
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 5 Act I chronicle summary for Chunk 19 (Beats 257-272)
    engine.arc_summaries.append({
        "chunk_index": 19,
        "beat_range": "257-272",
        "time_span": (
            "2027-04-04T08:45:00Z -> 2027-05-14T16:15:00Z (40d 7h 30m across Montpelier, Cambridge, Boston Public "
            "Library, Swiss Consulate Kendall Square, State Street, Route 12 Vermont, and Alder Ridge public webcast, "
            "including two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 5 (Final Season) Act I (The Archive, the Compact, and the Ridge): Twenty-two days after Beat 256, "
            "NEUP ships first clothbound copies of On Social Gravity and Unrigged Choice printing both Konrad's errata "
            "and Julian Ferrara's signed 6-page dissent (100% pre-Oct-2028 royalties escrowed, ~17 honest months left "
            "on Bern). Two non-cartoonish Season 5 adversaries strike simultaneously: Zurich restructured Chair Dr. "
            "Christoph Baumann (54) invokes Swiss Commercial Secrecy Article 47 before Bern Chair Dr. Claudia Steiner "
            "(59) to seal 7 unindicted 2024 commercial client rosters and protect 18 innocent Zurich PhD researchers' "
            "stipends, while NHAA General Counsel Meredith O'Sullivan (49) files the Federal and Four-State Algorithmic "
            "Trade-Secret Preemption Act (Congress + NY, IL, PA, TX) waving pink-tabbed copies of Konrad's own hardcover "
            "cropped to Ferrara's MIT-validated 74.6% multi-comorbidity table before NAIC Chair Commissioner Harold "
            "Bellamy (PA). Nora and Prof. Gert match Basel's open Beat 120 hashes to clear 6 scrubbed Zurich clients "
            "while exposing client #7, Helvetia-Rhein Consumer Credit (running k = 0.138 live in April 2027), and "
            "Konrad invokes Annika Vogel's Beat 120 provenance rule to plant trg_bern_third_party_harm_threshold on "
            "Steiner (May 21 cutoff, keeping Oct 2028 intact) as Baumann reveals Helvetia-Rhein funds 2.4M CHF of Zurich "
            "payroll. Simultaneously, Julian Ferrara files a blunt Massachusetts DOI public objection blasting NHAA for "
            "cropping his 13.8%-ER confirmation; paired with Massachusetts's clean May 1 zero-surcharge rate launch "
            "(380,000 adults) and Konrad's unpaid six-foot windowsill observation, this plants "
            "trg_naic_model_transparency_floor on Bellamy uniting six states (PA, MA, CT, MN, VT, CO) ahead of May 19 "
            "Congress. When Helvetia-Rhein invokes banking secrecy and NHAA drops a fabricated 6.4% NY reserve-deficit "
            "brief (debunked by Rachel Solis), Nora and Gert pierce banking secrecy via wholly public German BaFin "
            "2026-2027 aggregate bulletins (13.8% cliff), prompting Steiner to summon Bern's May 21 Open Archive "
            "Provenance Hearing as Helvetia-Rhein freezes 2.4M CHF of Zurich payroll; meanwhile PA fast-tracks "
            "preemption to Mon May 17 (2 votes margin) and O'Sullivan puts Commonwealth Metro Health's CFO (lawful $9M "
            "Northstar partner) into slot one for Wed May 19 Congress. Throughout, wholly trigger-free Miriam weighs "
            "Burlington vs. Prof. Simone Deschamps's NDA-free Basel/Geneva chair (May 18 noon deadline, 13-month "
            "Atlantic distance) with Konrad refusing to steer her while owning the real human ache. On Friday, May 14, "
            "Konrad honors his permanent Alder Ridge campus ban cleanly from Route 12 via public webcast as Tobias "
            "drives Miriam up the hill; synthesizing Stowe (79.3%), Dorchester (79.6%), Worcester/Lowell (81.2%), and "
            "Ferrara's 74.6% complexity variance before O'Connor, Hollis, Gert, and Deschamps, she earns Doctor Miriam "
            "Hale unanimously with highest distinction, closing Act I over Ruth's maple cake as May 17, 18, 19, and 21 "
            "converge."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_text or "\u2013" in fountain_text:
        fountain_text = fountain_text.replace("\u2014", " - ").replace("\u2013", "-")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert fountain_path.read_text(encoding="utf-8").count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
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
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    build_chunk_13.append_curated_season3_act3_qa(qa_path)
    build_chunk_14.append_curated_season3_finale_qa(qa_path)
    build_chunk_15.append_curated_season4_act1_qa(qa_path)
    build_chunk_16.append_curated_season4_act2_qa(qa_path)
    build_chunk_17.append_curated_season4_act3_qa(qa_path)
    build_chunk_18.append_curated_season4_finale_qa(qa_path)
    total_qa = append_curated_season5_act1_qa(qa_path)
    assert total_qa >= 1000, f"Expected >= 1000 total QA items, got {total_qa}"

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert "\u2014" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains em-dashes"
    assert "\u2013" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains en-dashes"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=20,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_20_handoff.md",
    )
    season5_act2_launchpad = """
---

## 3. Season 5 (FINAL SEASON) Act I Complete Ledger & Act II Launchpad (Entering Beat 273)

- **Cumulative Status:** **272 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-05-14T16:15:00Z`, 211 days across Seasons 1-4 + Season 5 Act I complete!).
- **Season 5 Act I Milestones (Beats 257-272):**
  1. **Dr. Miriam Hale (Age 25, 100% Trigger-Free: `active_miriam_triggers: []`):** On **Friday, May 14, 2027** (Beat 271), defended her Stowe dissertation completely on her own scholarly legs before Chair **Prof. Beatrice O'Connor**, **Margaret Hollis**, **Prof. Gert**, and visiting Geneva/Basel examiner **Prof. Simone Deschamps** (answering Deschamps's sharpest scalability & multi-comorbidity test by synthesizing Stowe `79.3%`, Dorchester `79.6%`, Worcester/Lowell `81.2%`, and Ferrara's `74.6%` complexity caveat!) to earn **Doctor Miriam Hale unanimously with highest distinction** while Konrad faithfully honored his permanent Alder Ridge campus ban off-campus via public webcast (Beats 270-271). Holds both NDA-free postdoctoral contracts (**Burlington Rural Civic Ethnography Fellowship** vs. **Basel/Geneva European Civic-Anthropology Seminar chair**, 9-month European residency / 13 months across the Atlantic before Oct 2028) for her autonomous **Tuesday, May 18 noon** choice!
  2. **Zurich 2024 Archive & Bern Docket 2028-09 (`trg_zurich_2028_archive_daylight_rule` + `trg_bern_third_party_harm_threshold`):** Bern Chair **Dr. Claudia Steiner** formally rejected Zurich's early-commutation trade (keeping Konrad's Oct 2028 censure 100% intact with ~17 honest months left!). Nora and Prof. Gert cleared 6 of Zurich's 7 unindicted 2024 commercial clients cleanly (sparing innocent contracts) while exposing client #7, **Helvetia-Rhein Consumer Credit**, still running `k = 0.138` live in April 2027. After Helvetia-Rhein invoked German-Swiss Banking Secrecy, Nora and Gert pierced it lawfully via wholly public **German BaFin 2026-2027 aggregate installment-dispute bulletins** (`13.8%` cliff, `p < 0.001`). Steiner summoned **Dr. Christoph Baumann** and Helvetia-Rhein to an emergency **Thursday, May 21 Bern Open Archive Provenance Hearing** right as Helvetia-Rhein retaliated by freezing **2.4M CHF** of Zurich's restructured graduate payroll (threatening 18 innocent Zurich PhDs; emergency Zurich rectorate session Monday May 17!).
  3. **NAIC Six-State Compact & Preemption Fight (`trg_national_open_actuarial_compact` + `trg_naic_model_transparency_floor`):** Massachusetts's May 1 zero-surcharge Health Connector rates launched cleanly across `380,000` working adults (Baystate `$34M` & Merrimack `$28M` safe, Commonwealth Metro lawfully keeping `$9M` Northstar track under open reporting, four-city Utility Board holding `79.6%`). When NHAA General Counsel **Meredith O'Sullivan** cropped Julian Ferrara's printed NEUP 6-page dissent (`74.6%`) to threaten `9-12%` small-group hikes, **Julian Ferrara** himself filed a blunt public DOI objection blasting NHAA for hiding his `13.8%`-ER confirmation! Konrad's unpaid six-foot windowsill observation planted `trg_naic_model_transparency_floor` on PA Insurance Commissioner **Harold Bellamy**, uniting six states (`PA, MA, CT, MN, VT, CO`). Rachel Solis debunked NHAA's fabricated `6.4%` NY reserve-deficit report, yet PA's Senate Commerce Chair fast-tracked preemption onto **Monday, May 17** (2 votes from passing!) and O'Sullivan placed **Commonwealth Metro Health's CFO** into slot one for **Wednesday, May 19 House Energy & Commerce**!
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon in Chunks 20-22):**
  - **Konrad Lindner (`pc_konrad`):** Oct 2028 Bern censure 100% intact (~17 honest months left), permanent Alder Ridge campus ban honored to the foot, 100% pre-Oct-2028 NEUP royalties escrowed, strictly unpaid author rail.
  - **Dr. Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** ALWAYS!
  - **Prof. Gert (`npc_prof_gert`):** Emeritus pension permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly bridged to Autumn 2027.
  - **Tobias Marsh (`npc_tobias`):** Cleanly cleared by Judge Morales for ordinary non-legal friendship (zero legal advice!).
  - **Commonwealth Metro Health:** Lawfully kept its `$9M` Northstar commercial contract under open reporting.
  - **Zero HIPAA PII, consenting adults only (25+), zero em-dashes/en-dashes, zero rolling lexicon tics.**
- **Active Triggers Entering Chunk 20 (4 Tightly Plotted Season 5 Triggers, ZERO on Miriam!):**
  1. `trg_zurich_2028_archive_daylight_rule` (`active`, target: `npc_nora`)
  2. `trg_national_open_actuarial_compact` (`active`, target: `npc_claire_hargrove`)
  3. `trg_bern_third_party_harm_threshold` (`active`, target: `npc_claudia_steiner`)
  4. `trg_naic_model_transparency_floor` (`active`, target: `npc_harold_bellamy`)
"""
    handoff_text = handoff_path.read_text(encoding="utf-8") + season5_act2_launchpad
    if "\u2014" in handoff_text or "\u2013" in handoff_text:
        handoff_text = handoff_text.replace("\u2014", " - ").replace("\u2013", "-")
    handoff_path.write_text(handoff_text, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_19_beats": 16,
        "chunk_19_visible_words": chunk19_visible_words,
        "chunk_19_avg_dialogue_ratio": round(sum(chunk19_dialogue_ratios) / len(chunk19_dialogue_ratios), 3),
        "chunk_19_avg_true_dialogue_ratio": round(sum(chunk19_true_dial_ratios) / len(chunk19_true_dial_ratios), 3),
        "chunk_19_inline_state_changes": chunk19_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk19_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_19.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_20_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 19 (SEASON 5 ACT I) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
