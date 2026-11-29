"""Build, validate, fold, and export Chunk 13 - Season 3 Act III: Section 914 Cloture
& The Six-Governor Sprint (Beats 161-176) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 12 checkpoint (beat_count == 160), rebuilding Chunk 12 first
if world_state.json is absent or not at beat 160.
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


def build_beats_161_to_164() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 161-164 (Episode 9: The Six-State Split)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 161: Thu Feb 04, 2027 - 3:30 PM | MA Open Audit Board Office, Boston | "The Frozen Expansions"
    # =========================================================================
    p161 = (
        "Advancing seven hours and twenty minutes north off the Acela to 3:30 PM Thursday, February fourth at "
        "Massachusetts's modest State Street Open Civic Utility Audit Board suite, I leave my winter coat buttoned "
        "and take the plain hallway chair two feet outside the frosted glass door beside my self-paid Amtrak coach "
        "stub and intact October 2028 Bern censure order so zero Boston utility consulting crosses my threshold. "
        "Watching Commissioner Diane Calloway confirm the Governor's expansion freeze while Provost Carolyne Ostrowski "
        "reports Amherst's painful twelve-fellowship budget triage, I listen stone-still as Rachel Solis reads what "
        "Thomas Vermeer just pitched inside Hartford an hour ago."
    )
    s161 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - AFTERNOON",
        "",
        "Gray Boston sleet rattles State Street panes. Konrad sits outside the open frosted doorway beside his self-paid Amtrak stub as Claire Hargrove, Rachel Solis, Nora, and Miriam gather around Commissioner Diane Calloway beside the Amherst speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board_office",
            magnitude=25,
            changes={
                "lighting": "gray_february_sleet_glare_over_state_street_linoleum",
                "atmosphere": "taut_six_day_cloture_triage_under_governor_expansion_freeze",
            },
            cause="Coalition returns from Washington to face the Governor's expansion freeze and Vermeer's Hartford statehouse counter-move",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "ma_audit_board_outer_hallway",
                "emotional": "braced_midpoint_resolve -> austere_observant_vigilance",
            },
            cause="Konrad enforces his October 2028 Bern glass compliance wall strictly upon returning to Boston on self-paid rail",
        ),
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "Let me put Beacon Hill's math plainly on your desk, Claire. Dorchester's seventy-nine-point-five percent winter charter stays untouched under certified local surety. Worcester, Springfield, and Lowell stay frozen by the Governor's counsel until Washington votes on Section Nine-Fourteen Wednesday.",
        "I am not asking you to fold. Beacon Hill simply cannot gamble forty-eight million dollars in federal LIHEAP winter heat solo. Bring our Governor five fellow New England statehouses signing one joint parity certification by Sunday night, and he fights Appropriations in daylight. Stand solo, and he cuts a quiet deal Monday.",
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "And here is Amherst's real winter ledger without fairy tales, Dr. Lindholm and Claire. Richard Halstead and I spent all morning cutting dean travel budgets, freezing two administrative hires, and pulling departmental discretionary reserves to bridge six of our twelve unfunded doctoral fellows through spring. That still leaves six real twenty-four-year-old graduate researchers facing February payroll termination because Adaptive pulled nine hundred thousand dollars on Sunday. Six university presidents will co-sign open public benchmarks beside your governors, yet nobody in Amherst is pretending Sunday's vote was free. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "emotional": "sober_costed_dignity -> bruised_fiduciary_grit",
                "knowledge_gained": "painful_faculty_reserve_cuts_bridge_six_fellows_leaving_six_still_unfunded",
            },
            cause="Ostrowski and Halstead absorb real campus cuts bridging half the 12 unfunded fellows without any magic windfall",
        ),
        "",
        "RACHEL SOLIS",
        "Wait a second, everyone, stop checking Massachusetts and read what Connecticut's DPU clerk just posted forty minutes ago! Thomas Vermeer did not fly back to Brussels after yesterday's hearing. He caught the first morning shuttle straight to Hartford and met Connecticut Utility Commissioner Ellen McGrath and New Hampshire's chief energy aide Gordon Bates with a brand-new six-page compromise offer! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_vermeer_hartford_compromise",
            magnitude=75,
            changes={
                "ownership_possession": "npc_thomas_vermeer_filed_with_ct_dpu_commissioner_ellen_mcgrath",
                "spatial_location": "hartford_dpu_public_filing_portal",
                "functional_or_digital_state": "six_page_transparent_48h_pause_compromise_offering_zero_direct_consumer_late_fees_to_split_ct_and_nh_from_six_governor_bloc",
            },
            cause="Thomas Vermeer proactively moves to split Connecticut and New Hampshire away from Claire's six-governor parity coalition",
        ),
        "",
        "CLAIRE HARGROVE",
        "Read the headline aloud, Rachel. What did Thomas Vermeer offer Hartford to split our six-governor bloc before we even unpacked our bags?",
        "",
        "RACHEL SOLIS",
        "A 'Transparent Forty-Eight-Hour Stability Pilot' carrying an upfront notice banner AND a binding waiver setting direct consumer Day-Forty-Five late fees to ZERO percent in Connecticut and New Hampshire! If Ellen McGrath signs that pilot tomorrow morning, two New England governors walk straight off our parity letter, Section Nine-Fourteen survives Wednesday cloture, and Massachusetts loses forty-eight million dollars.",
        "",
        "NORA",
        "Zero percent direct consumer late fees? Thomas Vermeer did not fly to Hartford to run a charity, Claire; nobody gives up eleven-point-four percent modeled revenue without moving the decimal somewhere else in the tariff! Check the train and highway time to Hartford right now.",
        "",
        "MIRIAM",
        "Ellen McGrath is fifty-one, ran Connecticut ratepayer audits for eighteen years, and already watched Meridian hide Elm City's Cohort A columns last autumn. Call her office for six-ten tonight at Hartford's public library annex, Claire, off statehouse grounds so Konrad stays spotless on Bern. If Vermeer hid a fee inside a six-page compromise, we read every footnote before sunrise.",
    ])
    beats.append((p161, {
        "turn_metadata": {
            "beat_id": 161,
            "scene_title": "The Frozen Expansions",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-02-04T15:30:00Z",
            "in_world_day_label": "Thursday, Feb 04, 2027 - 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 20 minutes",
            "calendar_check": "Advances monotonically +7h 20m from 2027-02-04T08:10:00Z (Union Station D.C.) to 2027-02-04T15:30:00Z (Boston State Street) matching Acela transit.",
            "why_cut_here": "Enters right as Calloway confirms the real Governor freeze and Ostrowski reports real Amherst pain, cutting immediately once Rachel uncovers Vermeer's clever Hartford compromise splitting the six-governor bloc.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire wants Calloway to lift MA's freeze and build a 6-governor wall; Vermeer preempts Hartford with a zero-late-fee compromise.",
                    "what_if_they_fail": "CT and NH split off, MA loses $48M LIHEAP or surrenders its Audit Board on Wed Feb 10, and 6 Amherst fellows stay unfunded.",
                    "why_now": "Six days to Wed Feb 10 cloture and Vermeer already put a 6-page compromise on Ellen McGrath's desk an hour ago.",
                },
                "value_charge_flip": "coalition_momentum: fragile -> preempted",
                "active_opposition_and_clock": "Thomas Vermeer splitting CT/NH statehouses ahead of Wed Feb 10 Senate Cloture (6 days) and Fri Feb 12 Brussels Council (8 days).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Claire expects Vermeer's sworn 11.4% admission to rally six governors cleanly, yet Vermeer surgically stripped direct late fees in Hartford to make Connecticut and New Hampshire defect rationally.",
            "pressure_and_dilemma": "Massachusetts cannot fight $48M LIHEAP solo, Amherst has 6 fellows genuinely unfunded after painful cuts, and Hartford's compromise looks generous on page one.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Drives Claire to pursue full unredacted statehouse tariff ledgers rather than cutting a quiet Beacon Hill compromise.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter is in flight back to Geneva/Brussels awaiting six-governor open-benchmark parity before Fri Feb 12.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains lawfully suppressed by Scope Exception #1 (Omnibus Bypass) until a floor strike or 6-governor parity cracks Appropriations' wall.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Three MA Audit Board expansions stay frozen until 6 governors unite", "Vermeer filed a zero-direct-late-fee compromise in Hartford", "6 Amherst fellows remain unfunded even after painful reserve cuts"],
                    "falsely_believes": ["Ellen McGrath will reject Vermeer's compromise quickly once she hears Schedule C-four"],
                    "hides": ["Cold dread realizing how smart Vermeer's zero-late-fee headline looks to a state governor"],
                    "must_not_know": ["That Vermeer hid an 11.1% pass-through surcharge inside Connecticut Schedule B-Two"],
                    "nested_tom": ["Claire believes Calloway wants the board to survive but cannot overrule Beacon Hill's $48M math alone"],
                },
                "npc_rachel_solis": {
                    "knows": ["Vermeer met Ellen McGrath and Gordon Bates in Hartford offering 0% direct Day-45 late fees"],
                    "falsely_believes": ["Vermeer might simply be taking a loss leader in CT/NH to lock in national preemption"],
                    "hides": ["Bone-deep fatigue after back-to-back trains and audits"],
                    "must_not_know": ["The exact Schedule B-Two actuarial formula until she sees the Hartford draft"],
                    "nested_tom": ["Rachel believes Nora already smells a hidden accounting shift inside Vermeer's six pages"],
                },
            },
            "cause_and_effect": "Beat 160 Union Station midpoint reversal -> Because Vermeer anticipated Gallagher's six-governor path, he preempted Hartford with a zero-late-fee compromise -> Coalition must race straight to Hartford tonight before CT and NH break away.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_calloway",
                    "obvious_cliche_reaction": "Vows heroically to defy the Governor and expand the Audit Board anyway.",
                    "original_chosen_reaction": "Protects Dorchester's existing 79.5% charter while laying down Beacon Hill's cold six-governor political threshold without flinching.",
                    "new_light_reframe": "Grounds the $48M LIHEAP crisis in realistic statehouse governance rather than cartoon courage.",
                    "voice_fingerprint_check": "Blunt Massachusetts regulatory realism focused on certified local surety and Beacon Hill counsel.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "obvious_cliche_reaction": "Announces a sudden philanthropic angel donor saving all twelve fellowships.",
                    "original_chosen_reaction": "Details painful faculty reserve and travel cuts bridging only six of twelve fellows, leaving six genuinely at risk.",
                    "new_light_reframe": "Honors real irreversible costs from Beat 151's 5-1 vote without cheap resets.",
                    "voice_fingerprint_check": "Pragmatic provost budget ledger phrasing ('dean travel budgets', 'February payroll termination').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined adherence to October 2028 Bern censure rails while tracking Vermeer's behavioral framing.",
                    "whole_life_pressure": "Stiff shoulder from six hours in Amtrak coach; winter salt drying along boot soles.",
                    "sensory_perceptions": {"sight": "Frosted glass door and gray State Street sleet", "hearing": "Calloway's measured statehouse warning and Ostrowski's speakerphone", "touch_and_kinesthetics": "Plain wooden hallway chair beneath wool coat", "smell": "Wet wool and stale office coffee", "taste": "Faint bitter Amtrak roast"},
                    "triggered_memories": ["Beat 107 six-foot library compliance wall and Beat 141 outer hallway chair"],
                    "emotions": {"surface_emotion": "still observant composure", "hidden_underlying_emotion": "sharp grudging recognition of Vermeer's tactical agility"},
                    "needs": ["Keep Bern compliance 100% spotless while tracking Vermeer's Hartford play"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant refuses any opaque backroom settlement on statehouse tariffs.",
                    "whole_life_pressure": "Smaller South End apartment radiator clanking all week; zero corporate staff to absorb travel.",
                    "sensory_perceptions": {"sight": "Frozen Worcester, Springfield, and Lowell expansion folders stacked on steel desk", "hearing": "Rachel reading Vermeer's Hartford headline", "touch_and_kinesthetics": "Cold metal desk rim under palms", "smell": "Dusty radiator heat", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 89 Elm City Cohort A hidden columns in Connecticut"],
                    "emotions": {"surface_emotion": "razor ex-AG focus", "hidden_underlying_emotion": "tight fear that Beacon Hill cuts a deal Monday morning"},
                    "needs": ["Intercept Ellen McGrath in Hartford tonight before CT signs Vermeer's pilot"],
                    "intentions": "Book a 6:10 PM Hartford public annex session and bring Rachel and Nora's math straight to McGrath.",
                    "internal_monologue": "Zero percent direct late fees is a brilliant headline for a statehouse press release. Vermeer didn't surrender eleven percent out of kindness; we find where he hid it in Hartford tonight.",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran regulatory instinct separating what is already legally certified (Dorchester) from what requires gubernatorial cover.",
                    "whole_life_pressure": "Two deputy commissioners waiting on her 4:00 PM winter substation briefing.",
                    "sensory_perceptions": {"sight": "Three frozen municipal expansion binders", "hearing": "Sleet tapping gray State Street glass", "touch_and_kinesthetics": "Crisp wool blazer collar", "smell": "Wet pavement drifting from corridor", "taste": "Mint lozenge"},
                    "triggered_memories": ["Beat 109 certifying Dorchester at 79.4% under snowstorm stress"],
                    "emotions": {"surface_emotion": "unsentimental regulatory candor", "hidden_underlying_emotion": "deep anger at Washington using winter heat as a legislative cudgel"},
                    "needs": ["Keep Claire realistic about Beacon Hill's six-governor requirement"],
                    "intentions": "Hold Dorchester steady and give Claire's team clean cover to work Hartford and Concord.",
                    "internal_monologue": "Claire built something honest here, and Washington is trying to starve it out with forty-eight million in heating money. She needs five other governors by Sunday or Beacon Hill blinks.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Econometric disbelief that any commercial vendor voluntarily burns 11.4% modeled revenue.",
                    "whole_life_pressure": "Exhausted eyes after four days of hearings; unpaid graduate loan deferment form sitting in backpack.",
                    "sensory_perceptions": {"sight": "Rachel's laptop showing CT DPU's filing banner", "hearing": "Ostrowski's voice detailing six still-unfunded fellows", "touch_and_kinesthetics": "Chilled fingers wrapped around wool cuff", "smell": "Toner and cold sleet", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 130 reminding Ostrowski she almost lost her own doctorate in December"],
                    "emotions": {"surface_emotion": "cutting econometric skepticism", "hidden_underlying_emotion": "acute guilt for the six Amherst students still facing February cuts"},
                    "needs": ["Read Vermeer's six-page Hartford draft line by line"],
                    "intentions": "Drive to Hartford immediately and audit where Vermeer hid his margin.",
                    "internal_monologue": "Zero direct late fees in Connecticut? Nobody drops eleven-point-four percent modeled revenue unless they shifted the surcharge onto another column. Put those six pages in front of me.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; instant ethnographic recall of Connecticut's Elm City history.",
                    "whole_life_pressure": "Stowe co-op winter newsletter deadline sitting unread in her satchel.",
                    "sensory_perceptions": {"sight": "Konrad seated cleanly outside the frosted door", "hearing": "Sleet against State Street glass", "touch_and_kinesthetics": "Beat 16's creased card inside her coat pocket", "smell": "Cold wool and paper", "taste": "Warm coffee lingering from the train"},
                    "triggered_memories": ["Beat 158 reclaiming 90/10 under Senate oath"],
                    "emotions": {"surface_emotion": "calm decisive focus", "hidden_underlying_emotion": "fierce steadiness protecting both the board and Amherst's students"},
                    "needs": ["Get face-to-face with Ellen McGrath on public ground in Hartford tonight"],
                    "intentions": "Arrange the 6:10 PM Hartford public library meeting keeping Konrad strictly inside Bern compliance.",
                    "internal_monologue": "Ellen McGrath already watched Meridian burn Elm City once. If Vermeer tucked a trap inside six shiny pages, she is sharp enough to care once we prove it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Serene technocratic strategy: concede the visible late-fee optics while protecting municipal revenue stability.",
                    "whole_life_pressure": "Booking a late Saturday transatlantic flight back to Brussels for next week's Ministerial Council.",
                    "sensory_perceptions": {"sight": "Hartford State House granite corridor", "hearing": "Gordon Bates asking sharp fiscal questions about NH LIHEAP", "touch_and_kinesthetics": "Slate wool overcoat over arm", "smell": "Polished marble and winter rain", "taste": "Black espresso"},
                    "triggered_memories": ["Beat 158 conceding Schedule C-four calmly under 18 U.S.C. 1001"],
                    "emotions": {"surface_emotion": "unhurried continental poise", "hidden_underlying_emotion": "quiet calculation expecting Claire's team to chase him south by dusk"},
                    "needs": ["Lock CT and NH onto his compromise pilot before Sunday's Governors' Summit"],
                    "intentions": "Brief Gordon Bates on a bilateral NH safeguard while letting McGrath review Schedule B-Two.",
                    "internal_monologue": "Claire will rush straight down I-90 to Hartford tonight. By the time she reads page five, New Hampshire will already be listening to Washington's carve-out.",
                    "offscreen_activity": "Completes his afternoon Hartford briefing with Ellen McGrath and schedules a follow-up call with New Hampshire's Gordon Bates.",
                },
            ],
        },
        "screenplay_beat": {"script": s161},
        "player_handoff": {
            "active_dilemma": "Thomas Vermeer preempted the six-governor sprint in Hartford with a 'Transparent 48-Hour Pause' carrying 0% direct Day-45 late fees, threatening to split Connecticut and New Hampshire away while MA's Governor freezes three expansions and 6 Amherst fellows remain unfunded.",
            "prompt": "How do you travel to Hartford's 6:10 PM public annex meeting with Ellen McGrath while keeping your October 2028 Bern rail 100% spotless?",
        },
    }))

    # =========================================================================
    # BEAT 162: Thu Feb 04, 2027 - 6:10 PM | Hartford Public Library Annex | "The Compromise Tier"
    # =========================================================================
    p162 = (
        "Advancing two hours and forty minutes down Interstate Eighty-Four through sleet to 6:10 PM inside Hartford's "
        "municipal public library reading annex two blocks off the Connecticut Capitol, I take a quiet table two rows "
        "back beside the reference stacks with my wool coat across my knees and my October 2028 Bern censure slip "
        "tucked cleanly inside my printed monograph so zero Connecticut utility advocacy leaves my lips. Watching "
        "Connecticut Utility Commissioner Ellen McGrath push back sharply against Claire Hargrove while sliding "
        "Thomas Vermeer's six-page zero-late-fee pilot draft across the oak table, I wait without interrupting as "
        "Nora zeroes straight in on a quiet three-line footnote on page five."
    )
    s162 = "\n".join([
        "INT. HARTFORD PUBLIC LIBRARY CIVIC ANNEX - EARLY EVENING",
        "",
        "February sleet blurs tall library windows. Connecticut Utility Commissioner Ellen McGrath, fifty-one, brisk in a charcoal wool suit and silver reading glasses, slides a crisp six-page pilot draft across oak toward Claire Hargrove while Konrad sits silently two tables back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_hartford_library_annex",
            magnitude=25,
            changes={
                "lighting": "fluorescent_library_lamps_over_sleet_darkened_glass",
                "atmosphere": "sharp_interstate_friction_over_vermeer_hartford_compromise",
                "access_security": "open_municipal_hartford_public_library_off_statehouse_grounds",
            },
            cause="Coalition confronts Connecticut Utility Commissioner Ellen McGrath over Thomas Vermeer's compromise pilot",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_ellen_mcgrath",
            magnitude=50,
            changes={
                "location": "hartford_library_annex",
                "age": 51,
                "role": "connecticut_public_utilities_regulatory_commissioner",
                "emotional": "guarded_ratepayer_pragmatism -> bristling_interstate_defensiveness",
                "knowledge_gained": "vermeer_offered_zero_direct_late_fee_compromise_to_protect_ct_22m_liheap",
            },
            cause="Ellen McGrath enters actively defending Connecticut's $22M LIHEAP share against Boston pressure",
        ),
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Let us clear the Hartford air in sixty seconds, Ms. Hargrove, because I canceled dinner with my daughter to hear Boston out. Thank your Swiss author by the shelves for keeping clear of my table; my Governor needs zero K Street press releases about European consultants.",
        "Now stop acting like Beacon Hill speaks for all New England! You lost an Appropriations fight in Washington yesterday, and now you want my Governor risking twenty-two million dollars in Connecticut LIHEAP heating grants? Look at page two of Thomas Vermeer's Hartford draft: an upfront warning banner on his forty-eight-hour pause AND a binding zero-percent waiver on every direct Day-Forty-Five consumer late fee!",
        "",
        "CLAIRE HARGROVE",
        "Nobody walked down Interstate Eighty-Four to preach to Connecticut, Ellen. I worked alongside your office on Elm City's Cohort A unsealing in December; you saw firsthand what happens when a behavioral vendor hides an exit denominator behind proprietary glass. Why did Thomas Vermeer testify under Senate oath yesterday morning that Adaptive prices eleven-point-four percent deferred-fee revenue in America, and then magically drop it to zero in Hartford twenty-four hours later?",
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Because he wants two clean New England pilot states to settle Washington's bill before Wednesday, Claire, and unlike Massachusetts I do not have Dorchester's municipal credit-union pool sitting in my pocket! Hartford and Bridgeport face twelve-degree wind chills next week. If Adaptive Civic Systems waives direct consumer late fees in writing, my job is keeping Connecticut families heated, not fighting your philosophical war with Brussels!",
        "",
        "Nora flips swiftly past pages one through four without arguing, her pen stopping dead on three lines of eight-point print at the bottom of page five. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "hartford_library_annex",
                "emotional": "cutting_econometric_skepticism -> razor_forensic_lock",
                "knowledge_gained": "hartford_draft_page_five_embeds_schedule_b_two_system_stabilization_pass_through",
            },
            cause="Nora spots the quiet three-line Schedule B-Two municipal pass-through rider buried on page five",
        ),
        "",
        "NORA",
        "Then skip philosophy completely, Commissioner McGrath, and read the three-line footnote sitting under Section Four on page five: 'Municipal Utility System Stabilization Reconciliation Adjustment, Schedule B-Two.' Why does a zero-late-fee consumer pilot require an unpriced municipal rate-base pass-through rider attached to Connecticut's general winter heating tariff?",
        "",
        "McGrath pauses a sharp half-second, adjusting her silver reading glasses over page five as Miriam speaks quietly.",
        "",
        "MIRIAM",
        "We are not asking Connecticut to sign anything tonight, Commissioner. Give Dr. Solis and Dr. Lindholm sixteen hours to audit Schedule B-Two side by side with Elm City's unsealed 2026 ratepayer tables. Meet us back right here at eight-fifteen tomorrow morning with Mr. Vermeer invited in daylight. If Schedule B-Two truly costs Hartford homeowners zero cents, Massachusetts rides home quietly.",
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Eight-fifteen sharp tomorrow morning, Ms. Hale, and I will have Mr. Vermeer sitting right beside me with his actuarial sheet. Bring arithmetic, not Boston sermons, because if you waste my morning I sign his pilot at ten. Good night.",
    ])
    beats.append((p162, {
        "turn_metadata": {
            "beat_id": 162,
            "scene_title": "The Compromise Tier",
            "location_id": "loc_hartford_library_annex",
            "in_world_timestamp": "2027-02-04T18:10:00Z",
            "in_world_day_label": "Thursday, Feb 04, 2027 - 6:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from 2027-02-04T15:30:00Z (Boston) to 2027-02-04T18:10:00Z (Hartford Public Library Annex).",
            "why_cut_here": "Enters into genuine interstate friction with Ellen McGrath and cuts cleanly at the 14-hour audit ultimatum over page five's Schedule B-Two rider.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Miriam want Ellen McGrath to hold off signing Vermeer's Hartford pilot; McGrath wants to protect CT's $22M LIHEAP without fighting Boston's war.",
                    "what_if_they_fail": "McGrath signs Vermeer's pilot at 10:00 AM Friday, shattering the six-governor bloc permanently.",
                    "why_now": "Sixteen hours (14h to 8:15 AM) before Vermeer returns to Hartford for McGrath's signature.",
                },
                "value_charge_flip": "hartford_leverage: hostile -> conditional_14h_audit",
                "active_opposition_and_clock": "Ellen McGrath's 10:00 AM Friday signing deadline and Thomas Vermeer's Schedule B-Two hidden rate-base rider.",
                "someone_behaves_badly": "Ellen McGrath snaps sharply at Claire for treating Hartford like Beacon Hill's subordinate and risking CT's $22M LIHEAP to save Massachusetts face.",
            },
            "core_problem": "Vermeer's zero-direct-late-fee headline looks like a genuine winter gift to Connecticut until Nora catches Schedule B-Two buried on page five.",
            "pressure_and_dilemma": "McGrath genuinely wants to keep Hartford and Bridgeport warm without losing $22M in federal funds, while Claire must prove hidden ratepayer harm overnight without preaching.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Keeps Claire focused on exposing raw tariff denominators rather than matching Vermeer with political pressure.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter needs all six New England states intact to defend Geneva's binding procurement veto on Feb 12.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains suppressed in Washington under Scope Exception #1 while the statehouse front is contested.",
                },
            ],
            "who_knows_what": {
                "npc_ellen_mcgrath": {
                    "knows": ["Vermeer offered 0% direct Day-45 late fees in CT", "Section 914 puts $22M of CT LIHEAP at risk", "Nora flagged Schedule B-Two on page five"],
                    "falsely_believes": ["Schedule B-Two is merely a standard small administrative clearing adjustment"],
                    "hides": ["Genuine irritation that Vermeer glossed over page five during his afternoon pitch"],
                    "must_not_know": ["That Schedule B-Two shifts an 11.1% vendor surcharge directly onto general municipal winter base rates"],
                    "nested_tom": ["McGrath believes Claire underestimated how persuasive zero direct late fees looks in a February budget office"],
                },
                "npc_nora": {
                    "knows": ["Schedule B-Two sits unpriced on page five of Vermeer's Hartford draft"],
                    "falsely_believes": ["It may only take three hours to reconstruct the pass-through math"],
                    "hides": ["Electric hunt instinct recognizing familiar Meridian-style accounting shifts"],
                    "must_not_know": ["Exact 11.1% pass-through rate until she and Rachel pull CT's municipal tariff index overnight"],
                    "nested_tom": ["Nora believes McGrath's brief pause over page five proves her ratepayer integrity is real"],
                },
            },
            "cause_and_effect": "Beat 161 Hartford intercept launch -> Because Ellen McGrath refuses Boston sermons yet respects hard tariff footnotes, Nora's Schedule B-Two catch earns an 8:15 AM daylight showdown -> Rachel and Nora must crack Schedule B-Two overnight before McGrath's 10:00 AM signature.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ellen_mcgrath",
                    "obvious_cliche_reaction": "Immediately distrusts Vermeer as a villain and joins Claire's coalition on sight.",
                    "original_chosen_reaction": "Calls out Beacon Hill's arrogance sharply, defends CT's $22M winter heating budget, and only grants an 8:15 AM test once Nora cites page five's unpriced rate-base footnote.",
                    "new_light_reframe": "Makes Connecticut's commissioner a formidable, principled adult adversary-turned-verifier rather than a passive ally.",
                    "voice_fingerprint_check": "Sharp Hartford municipal-ratepayer diction ('Bridgeport twelve-degree wind chills', 'Boston sermons').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Lectures McGrath about democracy and behavioral manipulation.",
                    "original_chosen_reaction": "Skips ideology completely and puts a pen straight on three lines of eight-point tariff print.",
                    "new_light_reframe": "Shows Nora's Season 3 maturity as a freshly minted Rule 9 econometrician.",
                    "voice_fingerprint_check": "Clipped quantitative targeting of buried footnote clauses.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Studying McGrath's genuine ratepayer pride while holding Bern's unpaid-observer distance cleanly.",
                    "whole_life_pressure": "Cold rain dampness lingering in overcoat hem after the I-84 drive.",
                    "sensory_perceptions": {"sight": "McGrath's silver glasses tilting onto page five", "hearing": "Sleet against Hartford library panes", "touch_and_kinesthetics": "Folded wool coat over knees", "smell": "Old library bindings and wet winter wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 147 watching President Halstead put his reading glasses on over Nora's wave chart"],
                    "emotions": {"surface_emotion": "quiet detached alertness", "hidden_underlying_emotion": "respect for Ellen McGrath's refusal to be lectured"},
                    "needs": ["Keep Bern compliance spotless and identify the exact pride lever inside McGrath's ratepayer duty"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ellen_mcgrath",
                    "entity_type": "human",
                    "unconscious_effects": "Eighteen years of defending Connecticut ratepayers against hidden utility riders; deeply allergic to being talked down to by Massachusetts.",
                    "whole_life_pressure": "Missed her daughter's Thursday lasagna dinner across West Hartford.",
                    "sensory_perceptions": {"sight": "Three small lines of eight-point print on page five", "hearing": "Nora's crisp question cutting past Boston speeches", "touch_and_kinesthetics": "Crisp staple edge of Vermeer's six-page draft", "smell": "Floor wax and wet sleet", "taste": "Cold mint tea"},
                    "triggered_memories": ["Last winter's Elm City Cohort A unsealing when Meridian tried to hide opt-out lines"],
                    "emotions": {"surface_emotion": "brusque protective sharpness", "hidden_underlying_emotion": "unease that Vermeer breezed past page five this afternoon"},
                    "needs": ["Verify whether Schedule B-Two costs Connecticut homeowners a single hidden cent before 10:00 AM"],
                    "intentions": "Bring Vermeer and his actuarial sheet into daylight at 8:15 AM and judge both sides strictly on math.",
                    "internal_monologue": "Boston loves acting like they own New England, yet that young economist just pointed at the one footnote Thomas Vermeer flipped past in two seconds. Let him bring his actuarial sheet at eight-fifteen.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant pushes her to accept McGrath's blunt challenge without defensiveness.",
                    "whole_life_pressure": "Phone buzzing with two Massachusetts legislators asking whether Hartford folded.",
                    "sensory_perceptions": {"sight": "McGrath's uncompromising posture across oak", "hearing": "Miriam smoothly lowering the room temperature", "touch_and_kinesthetics": "Leather briefcase strap tight in palm", "smell": "Wet wool and library paper", "taste": "Bitter coffee"},
                    "triggered_memories": ["Beat 100 watching Raymond Donovan demand daylight ledgers in Boston"],
                    "emotions": {"surface_emotion": "disciplined restraint", "hidden_underlying_emotion": "stung pride swallowing McGrath's jab about losing in Washington"},
                    "needs": ["Support Rachel and Nora's overnight audit of Schedule B-Two"],
                    "intentions": "Pull Connecticut's municipal winter tariff codes with Rachel tonight so 8:15 AM is airtight.",
                    "internal_monologue": "She hit a raw nerve about Washington, and she isn't wrong about her twenty-two million. Good thing Nora caught Schedule B-Two before we walked out empty-handed.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; reads McGrath's dignity instead of debating policy slogans.",
                    "whole_life_pressure": "Wet leather boots chilling her ankles after stepping across sleet-covered pavement.",
                    "sensory_perceptions": {"sight": "McGrath's glasses catching fluorescent light over page five", "hearing": "Rain drumming steady on library skylights", "touch_and_kinesthetics": "Beat 16's card warm inside wool coat pocket", "smell": "Damp paper and cedar", "taste": "Clean air"},
                    "triggered_memories": ["Beat 147 setting an honest engineering deadline with President Halstead"],
                    "emotions": {"surface_emotion": "steady disarming candor", "hidden_underlying_emotion": "quiet confidence that daylight always favors honest math"},
                    "needs": ["Lock an 8:15 AM daylight verification with Vermeer in the room"],
                    "intentions": "Let Rachel and Nora work Schedule B-Two cleanly tonight and give Konrad a real hour off the clock.",
                    "internal_monologue": "Nobody wins Ellen McGrath by lecturing her. Put Vermeer in the same room at eight-fifteen and let her see page five with her own eyes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical forensic patience pulling Connecticut's open municipal rate-base schedules.",
                    "whole_life_pressure": "Skipped supper to mirror Hartford's public DPU tariff archive onto her laptop.",
                    "sensory_perceptions": {"sight": "Glowing spreadsheet columns inside the Hartford inn conference nook", "hearing": "Sleet tapping brick glass", "touch_and_kinesthetics": "Warm laptop chassis", "smell": "Takeout soup and black coffee", "taste": "Salty broth"},
                    "triggered_memories": ["Beat 140 finding Adaptive's Day-45 reconciliation tier overnight"],
                    "emotions": {"surface_emotion": "calm tireless precision", "hidden_underlying_emotion": "sharp satisfaction seeing Schedule B-Two cross-reference Connecticut's winter wholesale rate base"},
                    "needs": ["Finish the Schedule B-Two actuarial proof before 7:30 AM"],
                    "intentions": "Cross-check Vermeer's Schedule B-Two pass-through formula against Elm City Cohort A's 2026 dropout curve.",
                    "internal_monologue": "There it is in Connecticut tariff code 16-245m: 'System Stabilization Reconciliation.' He didn't waive eleven percent; he billed every Hartford homeowner for it.",
                    "offscreen_activity": "Downloads Connecticut's open public municipal winter rate-base filings and begins reconstructing Schedule B-Two's exact pass-through rate ahead of Nora's return.",
                },
            ],
        },
        "screenplay_beat": {"script": s162},
        "player_handoff": {
            "active_dilemma": "Ellen McGrath granted a narrow 8:15 AM Friday daylight audit of Schedule B-Two with Thomas Vermeer present, threatening to sign his Hartford pilot at 10:00 AM if Boston's math falls short.",
            "prompt": "While Rachel and Nora audit Schedule B-Two across the hall at the Hartford inn, how do you spend the late evening with Miriam?",
        },
    }))

    # =========================================================================
    # BEAT 163: Thu Feb 04, 2027 - 10:10 PM | Hartford Inn Guestroom | "Sixteen Hours on the Clock"
    # Consensual Adult Intimacy #1 (50% non-graphic soft-erotic literary prose -> Beat 164 FADE TO BLACK)
    # =========================================================================
    p163 = (
        "Advancing four hours to 10:10 PM Thursday inside our quiet second-floor Hartford inn room as winter sleet "
        "turns softly to snow against the brick windowpane while Rachel Solis, Dr. Nora Lindholm, and Claire Hargrove "
        "work Connecticut's open tariff tables cleanly across the hall on their own side of my October 2028 Bern wall, "
        "I lay Beat Sixteen's creased white index card beside my self-paid Amtrak coach stub and intact Swiss censure "
        "slip under the warm bedside lamp. Telling Miriam quietly that watching her disarm Ellen McGrath without "
        "raising her voice or pulling a single string felt finer than any victory in Washington, I set my notebook "
        "dark and draw her warmly against me when she crosses the braided rug into the lamplight."
    )
    s163 = "\n".join([
        "INT. HARTFORD INN GUESTROOM - NIGHT",
        "",
        "Snow brushes dark brick glass. Low amber light warms Beat Sixteen's white index card beside Konrad's self-paid coach stub and Bern censure slip as Miriam steps smoothly into his reach, unfastening the dark wool buttons at his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_hartford_inn_guestroom",
            magnitude=25,
            changes={
                "lighting": "low_amber_bedside_lamp_against_snowy_hartford_brick",
                "atmosphere": "unguarded_unhurried_sensual_closeness_before_hartford_audit",
                "access_security": "private_hartford_inn_room_off_statehouse_grounds",
            },
            cause="Konrad and Miriam step completely off the six-day political clock into private evening warmth",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "hartford_inn_guestroom",
                "emotional": "austere_observant_vigilance -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets Washington and Hartford completely aside to meet Miriam in equal chosen closeness",
        ),
        "",
        "MIRIAM",
        "Four straight days of Amtrak platforms, Senate marble, and sleet down Interstate Eighty-Four, Konrad, and look at you laying your own coach stub cleanly beside Beat Sixteen's card without one bitter word about twenty months still left on Bern. You know why Ellen McGrath paused over page five tonight? Because nobody in that room tried to corner her like a chess piece. We gave a sharp woman room to trust her own eyes.",
        "Now stop keeping watch over the hallway for eight hours and let me pull this heavy wool cleanly off your shoulders. Come right here into the warm lamp where neither Washington nor Brussels gets a seat at the table. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "hartford_inn_guestroom",
                "emotional": "calm_decisive_focus -> unhurried_sensual_presence",
                "physiological": "warm_steady_pulse_and_slow_breath_in_amber_lamplight",
            },
            cause="Miriam initiates wholly chosen, trigger-free sensual warmth with complete adult parity",
        ),
        "",
        "She rises lightly against him, kissing him slow and deep as his warm palms settle smoothly along her waist.",
        "",
        "MIRIAM",
        "Mmm... slower like that, Konrad, letting your mouth linger warm across mine before you trace down the curve of my jaw and along the quiet line of my throat. Feel how effortless my breath turns beneath your fingertips when not one clock in New England is allowed inside this door? Slide both warm hands smoothly beneath the soft cotton along my ribs and draw me flush against your chest.",
        "Yes... kiss right along the hollow of my collarbone like that, unhurried while my fingers weave softly into the hair at your nape. Ease the knit smoothly off my shoulders and pull me down beside you onto the heavy quilt.",
        "",
        "Folded wool rests over the wooden chair as amber lamplight settles across warm skin and hushed winter glass.",
        "",
        "MIRIAM",
        "Stay right here over me, palms warming smoothly down my spine and hip while your lips return soft and deep to mine. Feel how clean and alive this stillness stays when neither of us is guarding an angle or keeping score? Six days to cloture, eight days to Brussels, and tomorrow morning at eight-fifteen we meet Thomas Vermeer across oak in plain daylight. Tonight belongs strictly to the warmth between us, Konrad. Hold me close against you, kiss me slowly, and let snow seal the whole street until morning.",
    ])
    beats.append((p163, {
        "turn_metadata": {
            "beat_id": 163,
            "scene_title": "Sixteen Hours on the Clock",
            "location_id": "loc_hartford_inn_guestroom",
            "in_world_timestamp": "2027-02-04T22:10:00Z",
            "in_world_day_label": "Thursday, Feb 04, 2027 - 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours",
            "calendar_check": "Advances monotonically +4h from 2027-02-04T18:10:00Z to 2027-02-04T22:10:00Z inside the Hartford Inn.",
            "why_cut_here": "Provides an earned contrast breath of unarmored consensual adult intimacy (50% non-graphic soft-erotic literary prose) cutting cleanly into Beat 164's HBO fade-to-black morning reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad wholly off tactical watch and present in equal sensual warmth before Friday's 8:15 AM showdown.",
                    "what_if_they_fail": "Exhaustion and perpetual institutional guard erode the chosen belonging they earned across Seasons 1 and 2.",
                    "why_now": "Ten hours before Hartford's decisive 8:15 AM audit with Vermeer and McGrath.",
                },
                "value_charge_flip": "strain: taut -> grounded_chosen_intimacy",
                "active_opposition_and_clock": "Ten hours until Friday 8:15 AM Hartford verification while Rachel and Nora audit Schedule B-Two across the hall.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Living inside a six-day transatlantic crisis tempts even disciplined scholars back into guarded hyper-vigilance instead of genuine present belonging.",
            "pressure_and_dilemma": "Holding onto real adult closeness and meaning without pretending tomorrow's 8:15 AM stakes are not waiting right outside the door.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire works off-screen across the hall pulling Connecticut ratepayer codes with Rachel and Nora.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter lands in Geneva overnight preparing Brussels parliamentary outreach.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains suppressed in Washington awaiting six-governor alignment.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She is 100% trigger-free", "Rachel and Nora are auditing Schedule B-Two across the hall", "McGrath meets them and Vermeer at 8:15 AM"],
                    "falsely_believes": ["Getting eight hours of sleep will leave everyone calmer before Concord tomorrow afternoon"],
                    "hides": ["Deep unhurried gratitude watching Konrad honor Bern's 2028 line without resentment"],
                    "must_not_know": ["The exact 11.1% general ratepayer pass-through Rachel and Nora are uncovering across the hall"],
                    "nested_tom": ["Miriam believes Konrad finally trusts that real chosen closeness needs zero tactical distance"],
                },
            },
            "cause_and_effect": "Beat 162 Hartford 8:15 AM audit window -> Because Miriam and Konrad step cleanly off guard for the night while Rachel and Nora work independently within Bern's firewall -> Both enter Friday morning grounded, rested, and clear-eyed for Schedule B-Two's revelation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Delivers a melodramatic monologue about fear of losing Washington or leans on stock thriller body clichés.",
                    "original_chosen_reaction": "Names Konrad's quiet honor over his self-paid Amtrak stub and draws him into unhurried, warm, fully equal consensual intimacy.",
                    "new_light_reframe": "Anchors the implicit theme of earned belonging and flow directly against Vermeer's technocratic paternalism without naming any framework.",
                    "voice_fingerprint_check": "Warm, observant, dryly luminous anthropological voice wholly distinct from Claire or Nora.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total release of European stoic armor in Miriam's presence while Bern's rail rests calmly on the nightstand.",
                    "whole_life_pressure": "Cold winter road stiffness easing in the warm inn room.",
                    "sensory_perceptions": {"sight": "Amber bedside glow across Miriam's smile and Beat 16's white card", "hearing": "Soft snow against Hartford brick", "touch_and_kinesthetics": "Warmth of Miriam's palms sliding along his collar and shoulders", "smell": "Warm wool, cedar soap, and winter night", "taste": "Warm lips and faint dark roast"},
                    "triggered_memories": ["Beat 155 Capitol Hill rowhouse quiet before Dirksen Room 253"],
                    "emotions": {"surface_emotion": "unhurried grounded devotion", "hidden_underlying_emotion": "deep quiet awe that unrigged closeness stays richer than control"},
                    "needs": ["Be fully present with Miriam without guarding a single corner"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers, wholly autonomous adult warmth and sensory presence.",
                    "whole_life_pressure": "Early 7:30 AM wake-up looming ahead of McGrath's 8:15 AM session.",
                    "sensory_perceptions": {"sight": "Beat 16's creased card beside his Amtrak stub in soft lamp glow", "hearing": "Hushed snow outside and his slow steady breath", "touch_and_kinesthetics": "Warmth of his palms gliding smoothly along her waist, ribs, and spine", "smell": "Clean wool and warm skin", "taste": "Warm slow kiss"},
                    "triggered_memories": ["Beat 11 attic lamp and Beat 149 Amherst winter night"],
                    "emotions": {"surface_emotion": "tender unhurried warmth", "hidden_underlying_emotion": "luminous certainty in chosen adult parity"},
                    "needs": ["Hold one unhurried winter night completely outside Washington's clocks"],
                    "intentions": "Stay completely present beside Konrad until morning.",
                    "internal_monologue": "He laid his own coach stub right beside the index card without one shadow of resentment. No games, no strings, just warm hands and quiet snow until dawn.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure econometric flow cracking Schedule B-Two's hidden municipal pass-through formula.",
                    "whole_life_pressure": "Second pot of inn lobby coffee going cold beside open ratepayer schedules.",
                    "sensory_perceptions": {"sight": "11.1% pass-through coefficient snapping into exact focus on screen", "hearing": "Rachel tapping verification code beside her", "touch_and_kinesthetics": "Cramped pen fingers", "smell": "Burnt lobby coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 87 catching David Chen's indicator variable in Boston"],
                    "emotions": {"surface_emotion": "sharp exhausted focus", "hidden_underlying_emotion": "fierce vindication seeing Vermeer's hidden shift in black and white"},
                    "needs": ["Print clean side-by-side tables for McGrath by 7:30 AM"],
                    "intentions": "Pair Schedule B-Two with Elm City Cohort A's 2026 unsealed columns so McGrath sees the trap in ten seconds.",
                    "internal_monologue": "Eleven-point-one percent folded straight into Hartford's general municipal winter rate base. Zero direct late fees for the press release, and every homeowner on the street pays Adaptive's margin instead.",
                    "offscreen_activity": "Completes the Schedule B-Two ratepayer pass-through proof alongside Rachel Solis and Claire Hargrove across the hall.",
                },
            ],
        },
        "screenplay_beat": {"script": s163},
        "player_handoff": {
            "active_dilemma": "Ten hours separate this quiet Hartford night from Ellen McGrath's 8:15 AM daylight showdown with Thomas Vermeer over Schedule B-Two.",
            "prompt": "Cut cleanly across an overnight fade-to-black into Friday morning at 8:15 AM to meet Ellen McGrath and Thomas Vermeer with Rachel and Nora's overnight Schedule B-Two audit.",
        },
    }))

    # =========================================================================
    # BEAT 164: Fri Feb 05, 2027 - 8:15 AM | Hartford Public Library Annex | "The Pass-Through Ledger"
    # HBO Fade-to-Black (+10h 05m) -> Morning Reckoning + Plant Trigger #1 (trg_hartford_parity_audit_clause)
    # =========================================================================
    p164 = (
        "Cutting cleanly across a ten-hour-and-five-minute overnight fade-to-black into frost-bright Friday morning at "
        "8:15 AM, February fifth inside Hartford's public library civic annex with steaming travel mugs of openly bought "
        "Briggs dark Sumatran coffee resting beside my intact October 2028 Bern censure slip, I sit cleanly two tables "
        "back while Dr. Rachel Solis and Dr. Nora Lindholm lay their overnight Schedule B-Two pass-through audit "
        "straight beside Season Two's unsealed Elm City Cohort A ledger in front of Commissioner Ellen McGrath and "
        "newly arrived Thomas Vermeer. When McGrath glances sharply over at me after seeing Vermeer's zero-late-fee "
        "waiver shift an eleven-point-one-percent surcharge onto every Hartford homeowner's general winter rate base, "
        "I speak one plain, unpaid scholar's sentence recalling Elm City's 2026 hidden-denominator lesson: asking "
        "whether Connecticut's senior ratepayer auditor intends to sign an unpriced municipal pass-through rider "
        "without putting a binding zero-surcharge statutory tariff cap onto Hartford's open docket before Sunday's "
        "Governors' Summit."
    )
    s164 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. HARTFORD PUBLIC LIBRARY CIVIC ANNEX - MORNING",
        "",
        "Crisp Friday sun hits snowy Hartford glass. Rachel Solis and Nora spread two printed rate-base tables beside Elm City's unsealed 2026 Cohort A ledger as Commissioner Ellen McGrath and Thomas Vermeer lean across oak while Konrad sits cleanly two tables back. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_schedule_b2_audit",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_and_npc_nora_placed_before_ellen_mcgrath",
                "spatial_location": "hartford_library_annex_oak_table",
                "functional_or_digital_state": "proves_vermeer_zero_late_fee_waiver_shifts_11_1_percent_stabilization_pass_through_onto_general_hartford_municipal_winter_rate_base",
            },
            cause="Rachel and Nora prove Schedule B-Two hides an 11.1% vendor surcharge inside Connecticut's general municipal winter rate base",
        ),
        "",
        "RACHEL SOLIS",
        "Check line nine of Connecticut Municipal Tariff Code sixteen-two-forty-five-m right beside your own page five, Mr. Vermeer. Yes, your Hartford pilot headline waives direct Day-Forty-Five consumer late fees to zero percent. Yet Schedule B-Two quietly routes every non-responder rollover into a 'Utility System Stabilization Pass-Through' recovering eleven-point-one percent directly off Hartford's general municipal winter rate base!",
        "",
        "NORA",
        "Translation for every homeowner in Hartford and Bridgeport, Commissioner McGrath: Mr. Vermeer did not sacrifice eleven percent out of winter kindness. He handed you a zero-late-fee press release while billing EVERY working family on Connecticut's heating grid an unlisted surcharge to subsidize Adaptive's deferred tier, right beside the exact Elm City Cohort A streets Meridian already burned last winter!",
        "",
        "THOMAS VERMEER",
        "Keep the dramatics out of rate-making, Dr. Lindholm. Spreading winter default-smoothing overhead across a municipal rate base by pennies per therm is textbook European utility solidarity so panicked low-income renters never face punitive individual late penalties in February. You may dislike commercial infrastructure financing, Commissioner McGrath, yet my pilot keeps Hartford homes warm and protects Connecticut's twenty-two million dollars in federal LIHEAP grants without a single direct penalty bill.",
        "",
        "McGrath freezes her fountain pen cleanly above the signature line, turning her sharp ratepayer glare from Vermeer's sleek binder across to Konrad's quiet Elm City reminder two tables back. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hartford_parity_audit_clause",
            trigger_id="trg_hartford_parity_audit_clause",
            targets=["npc_ellen_mcgrath"],
            magnitude=75,
            changes={
                "name": "The Hartford Parity Ledger Rule",
                "activation_status": "active",
                "targets": ["npc_ellen_mcgrath"],
                "condition": "Whenever Thomas Vermeer or Adaptive Civic Systems pitches a 'Transparent 48-Hour Pause' statehouse compromise to Connecticut or New England utility commissioners claiming Day-45 late-fee waivers eliminate consumer harm while keeping federal Section 914 intact, Ellen McGrath's veteran public-utility ratepayer pride compels her to audit the exact ratepayer tariff rider line-by-line against Elm City Cohort A's unsealed 2026 dropout ledger and Dorchester's 79.5% zero-fee benchmark, refusing to sign or split the six-governor bloc unless Adaptive places a binding zero-surcharge statutory tariff cap on Connecticut's open docket before Sunday's summit.",
                "exceptions": [
                    "Suspended if the Connecticut Attorney General issues a formal emergency winter-rate stabilization directive preempting DPU commissioner review",
                    "Strictly barred from employing, paying, crediting, or granting Konrad Lindner any Connecticut utility advisory standing or Swiss censure relief prior to October 2028",
                ],
                "hard_invariants": [
                    "Ellen McGrath stays a pragmatic, unsentimental Connecticut ratepayer commissioner who resents both Boston lecturing and Brussels fine print",
                    "Cannot be dissolved until Connecticut either enters the Six-Governor LIHEAP Parity Certification or signs an open zero-surcharge state tariff on public record",
                ],
                "intensity_driver": "schedule_b2_hidden_11_1_percent_general_rate_base_pass_through",
                "cooldown_or_timer_hours": 72.0,
            },
            cause="Konrad's unpaid Elm City Cohort A reminder hooks Ellen McGrath's eighteen-year Connecticut ratepayer pride against Schedule B-Two",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_ellen_mcgrath",
            magnitude=50,
            changes={
                "emotional": "bristling_interstate_defensiveness -> icy_stung_ratepayer_resolve",
                "knowledge_gained": "schedule_b2_shifts_11_1_percent_surcharge_onto_general_hartford_winter_rate_base",
                "cognitive_beliefs": "refuses_to_sign_hidden_rate_hike_without_saturday_daylight_docket_verification",
            },
            cause="McGrath realizes Vermeer glossed over an 11.1% general ratepayer pass-through on page five",
        ),
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "You sat across from me yesterday afternoon calling that a zero-fee pilot, Thomas, and you flipped past Schedule B-Two in two flat seconds. Eighteen years on Connecticut's utility bench, and nobody slips an eleven-point-one-percent unlisted rate-base surcharge past my pen while my Elm City files are still warm! My ten o'clock signature is OFF the table.",
        "I am convening an open Hartford ratepayer verification docket tomorrow morning at eleven-fifteen sharp. Either Adaptive Civic Systems files a binding statutory zero-surcharge rate cap alongside raw actuarial sheets in public daylight, OR I recommend my Governor stand squarely inside Massachusetts's six-governor parity coalition on Sunday. Good morning, Mr. Vermeer.",
        "",
        "CLAIRE HARGROVE",
        "Thank you, Ellen; Dorchester's zero-pass-through ledger will sit right beside Elm City at eleven-fifteen tomorrow. Now grab our coats, Miriam and Nora: Concord, New Hampshire at one-forty before Thomas Vermeer's Washington allies lock Gordon Bates in a back room.",
    ])
    beats.append((p164, {
        "turn_metadata": {
            "beat_id": 164,
            "scene_title": "The Pass-Through Ledger",
            "location_id": "loc_hartford_library_annex",
            "in_world_timestamp": "2027-02-05T08:15:00Z",
            "in_world_day_label": "Friday, Feb 05, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "Advances monotonically +10h 05m overnight fade-to-black from 2027-02-04T22:10:00Z to 2027-02-05T08:15:00Z.",
            "why_cut_here": "Cuts from crisp HBO fade-to-black into the Schedule B-Two revelation, planting trg_hartford_parity_audit_clause cleanly as McGrath halts her 10:00 AM signature and sets Saturday's 11:15 AM open verification docket.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vermeer wants McGrath's 10:00 AM signature; Claire, Nora, Rachel, and Konrad's unpaid Elm City question want McGrath to see Schedule B-Two's hidden 11.1% general ratepayer surcharge.",
                    "what_if_they_fail": "Connecticut defects at 10:00 AM and Section 914 passes Wednesday cloture uncontested.",
                    "why_now": "105 minutes before McGrath's 10:00 AM signing cutoff.",
                },
                "value_charge_flip": "hartford_split: imminent -> blocked_into_saturday_docket",
                "active_opposition_and_clock": "Vermeer pivoting immediately toward New Hampshire's Gordon Bates while Saturday 11:15 AM Hartford docket and Wed Feb 10 cloture tick.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Vermeer reframes an unlisted 11.1% municipal rate-base surcharge as 'European utility solidarity,' betting McGrath will trade general ratepayers for $22M in federal LIHEAP peace.",
            "pressure_and_dilemma": "McGrath must risk antagonizing Washington's omnibus whips or betray her 18-year ratepayer oath by signing an unlisted rate hike.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire aligns Dorchester's zero-pass-through municipal audit directly against Hartford's Schedule B-Two.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter monitors Hartford's docket from Geneva ahead of Brussels's Feb 12 council.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Awaits six-governor parity in Washington.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "firing",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Newly planted via Elm City Cohort A callback; halts McGrath's 10:00 AM signature and schedules Saturday 11:15 AM public tariff verification.",
                },
            ],
            "who_knows_what": {
                "npc_ellen_mcgrath": {
                    "knows": ["Schedule B-Two shifts an 11.1% vendor surcharge onto Hartford's general winter rate base", "Elm City Cohort A already burned CT once", "Saturday 11:15 AM open verification docket is locked"],
                    "falsely_believes": ["Vermeer might still submit a clean zero-surcharge statutory cap tomorrow rather than lose Hartford"],
                    "hides": ["Furious pride at being pitched a hidden rate hike under a 'zero late fee' banner"],
                    "must_not_know": ["That K Street is already preparing a bilateral New Hampshire carve-out for Gordon Bates"],
                    "nested_tom": ["McGrath believes Vermeer assumed Connecticut's $22M LIHEAP anxiety would make her skip page five"],
                },
                "npc_thomas_vermeer": {
                    "knows": ["Hartford's 10:00 AM signature is dead and McGrath convened an open Saturday 11:15 AM docket"],
                    "falsely_believes": ["New Hampshire's Gordon Bates will still split the six-governor coalition cleanly on fiscal skepticism"],
                    "hides": ["Genuine irritation at how fast Nora and Rachel decoded Connecticut tariff code 16-245m overnight"],
                    "must_not_know": ["That Prof. Gert is about to uncover Section 914 Paragraph 6(c)'s hidden ISO reciprocity trap on New Hampshire"],
                    "nested_tom": ["Vermeer believes McGrath is too tough to bluff tomorrow, so splitting New Hampshire is now his highest-yield move"],
                },
            },
            "cause_and_effect": "Beat 163 overnight Schedule B-Two audit -> Because Rachel and Nora exposed the 11.1% general rate-base pass-through and Konrad's unpaid Elm City question planted trg_hartford_parity_audit_clause -> McGrath kills the 10:00 AM signing and locks Saturday's public verification, freeing the team to race north to Concord.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Stammers, gets caught lying, or lashes out in cartoon rage.",
                    "original_chosen_reaction": "Defends the municipal pass-through calmly as 'European utility solidarity' spreading costs across ratepayers to shield low-income families.",
                    "new_light_reframe": "Preserves Vermeer as a genuinely dangerous, intellectually coherent technocratic adversary rather than a fraudster.",
                    "voice_fingerprint_check": "Cool Brussels policy diction ('pennies per therm', 'European utility solidarity').",
                },
                {
                    "character_id": "npc_ellen_mcgrath",
                    "obvious_cliche_reaction": "Immediately signs Claire's six-governor letter on the spot.",
                    "original_chosen_reaction": "Halts her 10:00 AM pen and convenes an impartial Saturday 11:15 AM Hartford open docket demanding either a binding zero-surcharge cap or she backs the coalition.",
                    "new_light_reframe": "Keeps institutional process real and creates a high-stakes Saturday collision beat.",
                    "voice_fingerprint_check": "Unvarnished Connecticut commissioner authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rested clarity after an unarmored night; strictly honoring Bern's unpaid-author perimeter.",
                    "whole_life_pressure": "Briggs dark Sumatran coffee cooling in travel mug beside his October 2028 Bern slip.",
                    "sensory_perceptions": {"sight": "McGrath's pen halting cleanly above the page", "hearing": "Vermeer's cool defense of municipal pass-throughs", "touch_and_kinesthetics": "Warm ceramic mug in cold library air", "smell": "Dark Sumatran roast and snow", "taste": "Clean bitter coffee"},
                    "triggered_memories": ["Beat 65/89 Elm City Cohort A FOIA binder in Montpelier"],
                    "emotions": {"surface_emotion": "quiet lucid steadiness", "hidden_underlying_emotion": "sharp satisfaction seeing Ellen McGrath's genuine craft pride ignite"},
                    "needs": ["Keep Bern compliance spotless as the sprint shifts north to Concord"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ellen_mcgrath",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hartford_parity_audit_clause freshly engaged against hidden municipal pass-through riders.",
                    "whole_life_pressure": "Governor's deputy chief of staff texting every five minutes asking if Hartford is settled.",
                    "sensory_perceptions": {"sight": "Elm City Cohort A columns laid directly beside Schedule B-Two", "hearing": "Vermeer calling an 11.1% pass-through 'solidarity'", "touch_and_kinesthetics": "Capped fountain pen gripped cleanly", "smell": "Fresh ink and winter frost", "taste": "Dry espresso"},
                    "triggered_memories": ["Eighteen years of Connecticut utility rate cases fighting quiet add-on riders"],
                    "emotions": {"surface_emotion": "cold judicial command", "hidden_underlying_emotion": "white-hot indignation at being pitched an unlisted rate hike"},
                    "needs": ["Put Schedule B-Two under bright Saturday daylight before making her final recommendation to the Governor"],
                    "intentions": "Force Vermeer to either sign a statutory zero-surcharge cap tomorrow at 11:15 AM or lose Connecticut for good.",
                    "internal_monologue": "Pennies per therm adds up to eleven percent of every family's winter bill, Thomas. You do not hide a rate hike inside my tariff code and call it kindness.",
                },
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Calculates immediately that Hartford's docket is now hostile and Concord must be locked before Saturday.",
                    "whole_life_pressure": "K Street liaison waiting on his 9:00 AM New Hampshire carve-out check-in.",
                    "sensory_perceptions": {"sight": "Rachel's crisp printed tariff citations", "hearing": "McGrath calling off 10:00 AM", "touch_and_kinesthetics": "Leather portfolio snapping shut", "smell": "Library oak and dark coffee", "taste": "Plain mineral water"},
                    "triggered_memories": ["Beat 151 Amherst Town Hall watching Halstead flip over Antwerp's ledger"],
                    "emotions": {"surface_emotion": "imperturbable continental courtesy", "hidden_underlying_emotion": "sharp respect for how cleanly Konrad's circle reads municipal statutes"},
                    "needs": ["Keep New Hampshire off the six-governor letter and secure Brussels's Feb 12 votes"],
                    "intentions": "Attend Saturday's Hartford docket without yielding IP while accelerating K Street's bilateral New Hampshire offer.",
                    "internal_monologue": "Hartford just tightened. Fine. One statehouse holding out still breaks a six-governor certification, and New Hampshire does not answer to Boston.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant firing smoothly as open ratepayer math defeats slick compromise packaging.",
                    "whole_life_pressure": "Three-hour winter drive north to Concord ahead of 1:40 PM.",
                    "sensory_perceptions": {"sight": "Vermeer closing his leather portfolio", "hearing": "McGrath setting Saturday's 11:15 AM open docket", "touch_and_kinesthetics": "Briefcase handle warm in hand", "smell": "Briggs Sumatran coffee", "taste": "Fresh coffee"},
                    "triggered_memories": ["Beat 104 Raymond Donovan's shutoff ledgers turning Boston's hearing"],
                    "emotions": {"surface_emotion": "crisp controlled resolve", "hidden_underlying_emotion": "deep relief that Connecticut did not fold at ten o'clock"},
                    "needs": ["Hold Concord from signing K Street's bilateral deal this afternoon"],
                    "intentions": "Drive straight north to Concord with Miriam, Nora, and Rachel to meet Gordon Bates at 1:40 PM.",
                    "internal_monologue": "One statehouse saved for twenty-four hours. Now we beat Vermeer's Washington whispers to Concord before lunch settles.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless archival sharpness working Montpelier's public legislative database on zero pension.",
                    "whole_life_pressure": "Ruth reminding him to shovel the front walk before noon.",
                    "sensory_perceptions": {"sight": "Paragraph 6(c) of Omnibus Section 914 glowing on the Montpelier public terminal", "hearing": "Radiator clanking in the quiet reading room", "touch_and_kinesthetics": "Steel reading spectacles resting on bridge of nose", "smell": "Old Vermont newsprint", "taste": "Hot black tea"},
                    "triggered_memories": ["Beat 156 catching K Street's 11:48 PM Appropriations contact log"],
                    "emotions": {"surface_emotion": "dry amused triumph", "hidden_underlying_emotion": "fierce satisfaction spotting Washington's hidden ISO-New England reciprocity clause"},
                    "needs": ["Deliver Section 914 Paragraph 6(c) straight onto Claire's Concord table at 1:40 PM"],
                    "intentions": "Call into the Concord coffeehouse speakerphone the moment Gordon Bates claims New Hampshire is safe from Section 914.",
                    "internal_monologue": "Look at Paragraph Six-C buried on page nineteen of Appropriations' bill: New England ISO wholesale reciprocity drags New Hampshire straight under Washington's thumb whether Concord signs or not. Wait until Gordon Bates reads that.",
                    "offscreen_activity": "Uncovers Section 914 Paragraph 6(c)'s hidden New England ISO wholesale-grid reciprocity penalty on Montpelier's public congressional archive.",
                },
            ],
        },
        "screenplay_beat": {"script": s164},
        "player_handoff": {
            "active_dilemma": "Ellen McGrath halted her 10:00 AM signature and locked a Saturday 11:15 AM open verification docket in Hartford, yet Thomas Vermeer's K Street allies are already pitching New Hampshire's Gordon Bates to sit out the six-governor coalition.",
            "prompt": "Drive north to Concord, New Hampshire for your 1:40 PM public coffeehouse meeting with Gordon Bates while Prof. Gert dials in from Montpelier.",
        },
    }))

    return beats


def build_beats_165_to_168() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 165-168 (Episode 10: Concord & Brussels)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 165: Fri Feb 05, 2027 - 1:40 PM | Concord, NH Public Coffeehouse | "Live Free or Preempt"
    # =========================================================================
    p165 = (
        "Advancing five hours and twenty-five minutes north through falling New Hampshire snow to 1:40 PM inside a "
        "plain brick coffeehouse across from the gold-domed State House in Concord, I take a quiet window seat two "
        "tables back with my coat folded across my knees and my intact October 2028 Bern censure slip tucked visibly "
        "inside my printed monograph preprint while Claire Hargrove, Miriam, Dr. Nora Lindholm, and Dr. Rachel Solis "
        "sit across from New Hampshire Governor's Chief of Staff Gordon Bates. Saying not one word of state utility "
        "advice as Bates brushes off Massachusetts's audit board and repeats K Street's promise that New Hampshire "
        "escapes Section Nine-Fourteen untouched, I watch Claire click Prof. Gert live onto the table speakerphone "
        "from Montpelier's public archive with page nineteen of the Appropriations draft."
    )
    s165 = "\n".join([
        "INT. CONCORD MAIN STREET COFFEEHOUSE - AFTERNOON",
        "",
        "Snow falls steady across granite State House steps outside fogged glass. Gordon Bates, fifty-five, sharp granite jawline above a dark fleece vest and pressed oxford, taps a yellow legal pad opposite Claire Hargrove as Konrad sits silently two tables away. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_concord_coffeehouse",
            magnitude=25,
            changes={
                "lighting": "silver_february_snowlight_through_main_street_glass",
                "atmosphere": "crisp_new_hampshire_fiscal_skepticism_meeting_federal_omnibus_fine_print",
                "access_security": "public_concord_coffeehouse_opposite_nh_state_house",
            },
            cause="Coalition meets New Hampshire Chief of Staff Gordon Bates across from the State House",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gordon_bates",
            magnitude=50,
            changes={
                "location": "concord_coffeehouse",
                "age": 55,
                "role": "new_hampshire_governor_chief_of_staff",
                "emotional": "dry_fiscal_skepticism -> stunned_federalist_alarm",
                "knowledge_gained": "section_914_paragraph_6c_iso_reciprocity_cuts_nh_liheap_flexibility_15_percent_without_federal_buffer",
            },
            cause="Gordon Bates discovers Section 914 Paragraph 6(c) preempts New Hampshire's own PUC via ISO wholesale reciprocity",
        ),
        "",
        "GORDON BATES",
        "Twelve minutes of New Hampshire courtesy, Ms. Hargrove, then I walk back across the snow to our budget chair. Good on your quiet European friend by the window staying out of statehouse business; I checked his Swiss order before noon.",
        "Massachusetts built a new regulatory board to chase European vendors. New Hampshire runs lean, hates new boards, and K Street's counsel confirmed an hour ago that Section Nine-Fourteen ONLY docks states whose audit boards block federal buffers. We sit this out, keep every nickel of winter fuel aid, and let Beacon Hill fight its own battles.",
        "",
        "CLAIRE HARGROVE",
        "If K Street told your energy deputy New Hampshire walks away untouched, Gordon, they skipped page nineteen of Senate Appropriations' omnibus text. Arthur, you are live on speaker from Montpelier's public archive; read Paragraph Six-C verbatim onto Mr. Bates's legal pad.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good afternoon, Concord; zero-dollar Emeritus scholar speaking strictly off the public congressional database so nobody pays a dime. Paragraph Six-C, Section Nine-Fourteen, 'Interstate ISO Wholesale Grid Reciprocity': any state utility sharing ISO New England winter dispatch pools that fails to certify a Federally Approved Stability Buffer forfeits fifteen percent of its discretionary federal LIHEAP emergency transfer authority beginning November first, regardless of whether that state operates an audit board! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_914_para_6c",
            magnitude=50,
            changes={
                "ownership_possession": "npc_prof_gert_read_from_public_congressional_archive_onto_concord_table",
                "spatial_location": "concord_coffeehouse_oak_table",
                "functional_or_digital_state": "exposes_hidden_iso_new_england_reciprocity_clause_docking_non_compliant_states_15_percent_liheap_flexibility",
            },
            cause="Prof. Gert pulls Section 914 Paragraph 6(c) off Montpelier's public legislative archive",
        ),
        "",
        "Bates freezes over his yellow pad, snatching Rachel's highlighted printout and reading the six lines twice with sudden granite irritation.",
        "",
        "GORDON BATES",
        "ISO New England wholesale dispatch reciprocity?! Those Washington lobby boys sat on my phone line fifty minutes ago swearing Paragraph Four only touched Massachusetts, and right here on page nineteen they quietly handed federal energy clerks a fifteen-percent club over New Hampshire's own Public Utilities Commission!",
        "",
        "MIRIAM",
        "We are NOT asking New Hampshire to join Massachusetts's Audit Board, Mr. Bates, and we are not asking Concord to adopt Beacon Hill's rules. Under Owen Gallagher's floor path, if all six New England governors certify that transparent state-audited open baselines protect winter heat without hidden Day-Forty-Five fees or municipal pass-throughs, Washington loses the excuse to dictate grid software to any statehouse.",
        "",
        "RACHEL SOLIS",
        "And here is what we found in Hartford this morning, Mr. Bates: Thomas Vermeer's 'zero late-fee' compromise still buries an eleven-point-one-percent surcharge straight into general winter utility base rates. Not one cent of free lunch anywhere in his binder.",
        "",
        "GORDON BATES",
        "I am NOT signing a Massachusetts press release today, Ms. Hargrove, and I am calling Washington Appropriations myself in ten minutes to ask why they tried to slip Paragraph Six-C past Concord. Still, hold my seat open for Sunday's governors' table in Providence. Nobody in Washington writes New Hampshire's utility code behind my back. Good afternoon.",
    ])
    beats.append((p165, {
        "turn_metadata": {
            "beat_id": 165,
            "scene_title": "Live Free or Preempt",
            "location_id": "loc_concord_coffeehouse",
            "in_world_timestamp": "2027-02-05T13:40:00Z",
            "in_world_day_label": "Friday, Feb 05, 2027 - 1:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h 25m from 2027-02-05T08:15:00Z (Hartford) to 2027-02-05T13:40:00Z (Concord, NH).",
            "why_cut_here": "Enters into Gordon Bates's crisp fiscal-conservative dismissal and cuts the instant Prof. Gert's Paragraph 6(c) ISO reciprocity discovery cracks Concord open without handing over an easy signature.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Miriam want New Hampshire's Gordon Bates to attend Sunday's Six-Governor Parity Summit; Bates wants to stay clear of Massachusetts's regulatory fight.",
                    "what_if_they_fail": "New Hampshire sits out, breaking the six-governor unanimity Owen Gallagher needs before Wed Feb 10 cloture.",
                    "why_now": "K Street already pitched Concord fifty minutes earlier claiming NH was immune to Section 914.",
                },
                "value_charge_flip": "new_hampshire_stance: closed_out -> stung_open_to_providence",
                "active_opposition_and_clock": "K Street Appropriations whips preparing a bilateral NH carve-out once Bates calls Washington.",
                "someone_behaves_badly": None,
            },
            "core_problem": "New Hampshire genuinely distrusts Boston regulatory expansion just as much as Washington preemption, so moral appeals bounce off Bates until Paragraph 6(c) proves Washington lied to Concord.",
            "pressure_and_dilemma": "Bates hates K Street slipping ISO preemption past New Hampshire, yet calling Washington gives Appropriations lobbyists a chance to dangle a bilateral NH carve-out.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Drives Claire to share unredacted Hartford Schedule B-Two numbers openly with Concord.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter prepares her evening Geneva call while watching whether six American states can unite.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Still suppressed by Scope Exception #1 in Washington while Gallagher whips Senate floor votes.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "active_latent",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Active in Hartford ahead of tomorrow's 11:15 AM open ratepayer verification docket.",
                },
            ],
            "who_knows_what": {
                "npc_gordon_bates": {
                    "knows": ["Section 914 Paragraph 6(c) docks NH 15% of discretionary LIHEAP transfer flexibility via ISO reciprocity", "Hartford uncovered an 11.1% pass-through in Vermeer's pilot"],
                    "falsely_believes": ["Appropriations leadership will quietly back down once Concord complains directly"],
                    "hides": ["Cold anger at K Street counsel lying to his energy deputy fifty minutes ago"],
                    "must_not_know": ["That K Street is about to offer NH a sneaky bilateral exemption to peel Concord back off Sunday's summit"],
                    "nested_tom": ["Bates believes Claire Hargrove actually respects that New Hampshire will never copy Massachusetts's bureaucracy"],
                },
                "npc_prof_gert": {
                    "knows": ["Section 914 Paragraph 6(c) ties ISO New England dispatch pools straight to federal stability buffers"],
                    "falsely_believes": ["Exposing Paragraph 6(c) locks New Hampshire cleanly onto Sunday's coalition"],
                    "hides": ["Quiet dry relish that Montpelier's public terminal beat K Street twice in three days"],
                    "must_not_know": ["That The Hague just locked 11 of 15 qualified-majority votes in Brussels against Hofstetter"],
                    "nested_tom": ["Gert believes Bates's granite New Hampshire temper is worth three Boston lawyers"],
                },
            },
            "cause_and_effect": "Beat 164 Hartford audit postponement -> Because Prof. Gert uncovered Paragraph 6(c)'s ISO reciprocity trap on Montpelier's public archive -> Gordon Bates agrees to hold a seat at Sunday's Providence summit, yet his angry call to Washington triggers K Street's bilateral carve-out counter-offer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gordon_bates",
                    "obvious_cliche_reaction": "Turns out to be secretly bribed by Vermeer or converts instantly into a progressive ally.",
                    "original_chosen_reaction": "Stays an authentic New Hampshire fiscal federalist who dislikes Boston boards AND despises Washington sneaking ISO preemption past Concord.",
                    "new_light_reframe": "Makes bipartisan federalism the genuine hinge of Season 3 Act III rather than partisan caricature.",
                    "voice_fingerprint_check": "Crisp New England statehouse pragmatism ('twelve minutes of honest New Hampshire courtesy', 'budget chair').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Observing Bates's state-sovereignty pride closely while keeping his October 2028 compliance boundary absolute.",
                    "whole_life_pressure": "Snow melting off wool coat hem onto hardwood floor.",
                    "sensory_perceptions": {"sight": "Bates snatching page nineteen under Main Street snowlight", "hearing": "Prof. Gert's dry Vermont baritone over speakerphone", "touch_and_kinesthetics": "Warm ceramic mug beside closed monograph", "smell": "Fresh roasted beans and cold granite air", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 156 Gert catching K Street's 11:48 PM LDA filing from the exact same Montpelier desk"],
                    "emotions": {"surface_emotion": "composed observant stillness", "hidden_underlying_emotion": "sharp appreciation watching genuine federalism beat lobbyist spin"},
                    "needs": ["Track how Washington retaliates once Bates confronts Appropriations"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gordon_bates",
                    "entity_type": "human",
                    "unconscious_effects": "Deep New Hampshire institutional reflex against federal agencies dictating state utility regulation.",
                    "whole_life_pressure": "Governor's 2:30 PM highway snow-budget briefing across Main Street.",
                    "sensory_perceptions": {"sight": "Six highlighted statutory lines under Section 914 Paragraph 6(c)", "hearing": "Prof. Gert reading federal omnibus prose verbatim", "touch_and_kinesthetics": "Yellow legal pad creasing under his thumb", "smell": "Coffee steam and wet fleece", "taste": "Black drip coffee"},
                    "triggered_memories": ["Two prior Washington energy bills where federal clerks buried ISO conditions in footnotes"],
                    "emotions": {"surface_emotion": "curt New England bristle", "hidden_underlying_emotion": "furious pride at being misled by K Street fifty minutes ago"},
                    "needs": ["Confront Washington Appropriations immediately and protect NH's PUC independence"],
                    "intentions": "Demand answers from Washington and keep Providence Sunday open without surrendering to Boston.",
                    "internal_monologue": "Those Washington lobbyists swore page four only touched Boston, and page nineteen puts a fifteen-percent federal collar on our own PUC. Somebody on Capitol Hill is getting an earful in ten minutes.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant stays disciplined, resisting any urge to gloat over Bates.",
                    "whole_life_pressure": "Drive north to Montpelier tonight to sync with Geneva, Amherst, and Washington.",
                    "sensory_perceptions": {"sight": "Bates folding page nineteen crisp into his vest pocket", "hearing": "Snow plows scraping Main Street outside", "touch_and_kinesthetics": "Chilled fingertips around paper cup", "smell": "Cinnamon pastry and damp wool", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 159 reading Section 914 on the Dirksen marble bench"],
                    "emotions": {"surface_emotion": "level understated courtesy", "hidden_underlying_emotion": "real relief seeing Concord crack open"},
                    "needs": ["Get to Montpelier by 7:20 PM for Hofstetter, Halstead, and Gallagher's evening bridge"],
                    "intentions": "Give Bates room to confront Washington without crowding him, then prepare for Saturday's Hartford docket.",
                    "internal_monologue": "Prof. Gert just paid off his zero-dollar reading room chair ten times over. Hold Concord's seat warm for Sunday and brace for whatever Washington offers Bates on that phone call.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; reads Bates's fierce pride in owning his own wording.",
                    "whole_life_pressure": "Two unread messages from Vermont's Governor's energy counsel confirming Montpelier is locked in.",
                    "sensory_perceptions": {"sight": "Gold State House dome gleaming dull through heavy snow", "hearing": "Bates's boots striding hard toward the bell door", "touch_and_kinesthetics": "Wool scarf tucked snug at collar", "smell": "Espresso and frost", "taste": "Warm Sumatran thermos sip"},
                    "triggered_memories": ["Beat 158 testifying in Room 253 that autonomy starts with owning your own feet"],
                    "emotions": {"surface_emotion": "calm keen observation", "hidden_underlying_emotion": "quiet intuition that Concord will only sign if Concord holds the pen"},
                    "needs": ["Note Bates's exact autonomy boundary for Providence"],
                    "intentions": "Head north to Montpelier to check on Gert, Tobias, Geneva, and Amherst.",
                    "internal_monologue": "Gordon Bates is not afraid of Boston's math; he is allergic to Boston writing his Governor's signature line. Remember that on Sunday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule under maximum diplomatic siege in Geneva.",
                    "whole_life_pressure": "Jet-lagged after overnight Washington-to-Geneva flight; three European trade attachés canceling courtesy calls.",
                    "sensory_perceptions": {"sight": "Red-stamped Brussels Ministerial Council whip sheet showing 11 of 15 votes against her", "hearing": "Lake Geneva winter rain against office glass", "touch_and_kinesthetics": "Silver spectacles laid beside diplomatic binder", "smell": "Cold rain and parchment", "taste": "Plain herbal tea"},
                    "triggered_memories": ["Beat 159 learning The Hague tabled the Feb 12 veto-strip motion ten minutes after C-SPAN"],
                    "emotions": {"surface_emotion": "austere granite composure", "hidden_underlying_emotion": "stark alarm seeing Brussels weaponize Amherst's twelve unfunded fellows"},
                    "needs": ["Brief Montpelier tonight at 7:20 PM Eastern and weld six U.S. governors plus six universities onto Europe's docket"],
                    "intentions": "Lay out Brussels's 11-to-4 math plainly tonight without softening one figure.",
                    "internal_monologue": "Eleven of fifteen ministries already aligned behind The Hague's motion, citing Section Nine-Fourteen and Amherst's twelve vacant fellowships. Without six American governors and six university presidents on paper by Monday, my binding veto dies Friday.",
                    "offscreen_activity": "Tallies the Brussels Ministerial Council diplomatic whip count in Geneva (11-4 against her inquiry veto) ahead of her 7:20 PM Eastern call into Montpelier.",
                },
            ],
        },
        "screenplay_beat": {"script": s165},
        "player_handoff": {
            "active_dilemma": "Prof. Gert's Paragraph 6(c) catch stunned Concord's Gordon Bates into keeping Sunday's Providence summit open, yet Bates is dialing Washington Appropriations right now while Geneva, Amherst, and Owen Gallagher wait on tonight's 7:20 PM Montpelier bridge.",
            "prompt": "Drive north to Montpelier's public reading room off Alder Ridge campus for the 7:20 PM three-way transatlantic bridge with Geneva, Amherst, and Washington.",
        },
    }))

    # =========================================================================
    # BEAT 166: Fri Feb 05, 2027 - 7:20 PM | Montpelier Public Reading Room | "The Hague's Counter-Move"
    # =========================================================================
    p166 = (
        "Advancing five hours and forty minutes up Interstate Eighty-Nine to 7:20 PM Friday inside Montpelier's warm "
        "municipal public reading room wholly off Alder Ridge campus grounds, I sit two chairs back beside my intact "
        "October 2028 Bern censure slip and printed monograph preprint while Tobias Marsh drops off Ruth's hot soup "
        "strictly off-clock before heading back to Burlington appellate chambers without offering a single legal word. "
        "Watching Prof. Gert open the three-way evening bridge connecting Dr. Sabine Hofstetter in Geneva, Provost "
        "Carolyne Ostrowski and President Richard Halstead in Amherst, and Senate Counsel Owen Gallagher in Washington, "
        "I absorb three simultaneous blows hitting both continents at once."
    )
    s166 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - NIGHT",
        "",
        "Snow banks high against tall municipal windows. Tobias sets down a steaming soup thermos strictly off-duty and slips his Burlington wool coat back on as Prof. Gert taps the red conference lamp connecting Geneva, Amherst, and Washington while Konrad sits cleanly two chairs back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "warm_amber_reading_lamps_against_snowbound_montpelier_night",
                "atmosphere": "transatlantic_war_council_absorbing_brussels_amherst_and_senate_blows",
            },
            cause="Three-way bridge unites Montpelier, Geneva, Amherst, and Washington across converging Feb 10 and Feb 12 clocks",
        ),
        "",
        "TOBIAS",
        "Ruth's split-pea soup and hot crusty bread on the back ledge, everyone, and zero legal opinions from me before I drive north to Burlington chambers; Judge Morales's clerkship firewall stays airtight. Good luck tomorrow in Hartford, Claire, and keep your math razor-clean, Dr. Lindholm. Good night, all. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "warm_grounded_solidarity -> disciplined_off_clock_departure",
            },
            cause="Tobias honors Judge Morales's strict judicial-clerk neutrality wall completely while delivering hot food",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Good evening, Montpelier, and brace for cold European arithmetic at one-twenty AM Geneva time. The Hague and Brussels Trade Directorate spent today whipping every ministry capital while Washington's Section Nine-Fourteen sat on the wire. As of midnight Brussels time, eleven of fifteen EU council delegations stand ready to strip my 2027 Inquiry of binding procurement veto power next Friday, February twelfth! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "location": "geneva_inquiry_office",
                "emotional": "icy_transatlantic_alliance_focus -> stark_eleven_to_four_siege",
                "knowledge_gained": "hague_and_brussels_trade_hold_11_of_15_council_votes_citing_section_914_and_amherst_pullout",
            },
            cause="Brussels Trade Directorate locks an 11-to-4 preliminary count against Hofstetter's binding procurement veto",
        ),
        "Worse, hear the exact talking point Brussels circulated to every European finance minister: they cited Washington's omnibus rider AND Amherst's twelve unfunded doctoral fellowships as proof that open-benchmark mandates destabilize public research budgets.",
        "",
        "PRESIDENT RICHARD HALSTEAD (OVER SPEAKER)",
        "That Brussels memo just crossed my desk too, Dr. Hofstetter, and I am sick to death of Adaptive Civic Systems using my graduate students as human shields! Carolyne and I cut executive travel and departmental reserves to the bone yesterday to fund six of those twelve fellowships. Six real students still face February cuts unless state open-data grants step in, and I will not lie about that cost. Yet tomorrow morning all six New England university presidents are ready to sign a joint Six-University Open-Benchmark Public Charter proving we struck line twelve voluntarily on hard Antwerp data, NOT because Massachusetts forced our hand! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_richard_halstead",
            magnitude=25,
            changes={
                "emotional": "austere_bruised_integrity -> combative_fiduciary_solidarity",
                "knowledge_gained": "brussels_weaponized_amherst_unfunded_fellows_ahead_of_feb_12_council",
            },
            cause="Halstead refuses to let Brussels weaponize Amherst's 12-fellowship budget pain and mobilizes six university presidents",
        ),
        "",
        "OWEN GALLAGHER (OVER SPEAKER)",
        "Put those six presidents' signatures straight beside your six governors by Sunday night, Richard, because here is my real Washington whip count five days out from Wednesday cloture: I have fifty-one Senate votes locked for a bipartisan Floor Amendment Strike, STILL NINE VOTES SHORT OF SIXTY! And Chairman Kenneth Pritchard is refusing to stick his neck out in front of Senate Appropriations leadership unless ALL SIX New England governors certify zero-friction parity first! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=50,
            changes={
                "location": "washington_senate_office",
                "emotional": "razor_floor_fight_command -> grim_nine_votes_short_urgency",
                "knowledge_gained": "51_senate_votes_confirmed_9_short_of_60_and_pritchard_requires_all_6_governors_before_fighting_appropriations",
            },
            cause="Gallagher reports real 51-vote deficit and Pritchard's six-governor floor threshold",
        ),
        "",
        "CLAIRE HARGROVE",
        "Eleven to four against Geneva in Brussels, six Amherst fellowships still genuinely unfunded, and nine Senate votes short of sixty in Washington. No shortcuts left anywhere on either ocean. Tomorrow at eleven-fifteen AM we finish Schedule B-Two in Hartford with Ellen McGrath, lock Connecticut onto Sunday's summit, and drag New Hampshire over the line in Providence.",
        "",
        "PROF. GERT",
        "Eat Ruth's soup while it is hot, all of you, and sleep five real hours before Hartford. Zero pension, zero magic donors, and still the sharpest table in New England.",
    ])
    beats.append((p166, {
        "turn_metadata": {
            "beat_id": 166,
            "scene_title": "The Hague's Counter-Move",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-02-05T19:20:00Z",
            "in_world_day_label": "Friday, Feb 05, 2027 - 7:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 40 minutes",
            "calendar_check": "Advances monotonically +5h 40m from 2027-02-05T13:40:00Z (Concord) to 2027-02-05T19:20:00Z (Montpelier).",
            "why_cut_here": "Delivers a crisp 'no, and worse' triple escalation across Brussels (11-4 against Hofstetter), Amherst (6 fellows still unfunded even after cuts), and Washington (51 votes, 9 shy of 60, Pritchard holding back).",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter and Gallagher need six unanimous New England governors plus six university presidents to flip Brussels (11-4) and Washington (51/60).",
                    "what_if_they_fail": "Brussels strips Hofstetter's binding veto Feb 12, Section 914 passes Feb 10 costing MA $48M LIHEAP, and Amherst's remaining 6 fellows lose February payroll.",
                    "why_now": "Five days to Feb 10 Senate cloture, seven days to Feb 12 Brussels Council, and sixteen hours to Saturday's Hartford verification docket.",
                },
                "value_charge_flip": "transatlantic_odds: contested -> steep_uphill_climb",
                "active_opposition_and_clock": "Brussels 11-4 council whip, Washington 9-vote deficit, and Amherst's real 6-fellow shortfall.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Concord's curiosity and pausing Hartford is nowhere near enough when both Brussels and Washington have already weaponized Amherst's 12-fellowship price tag.",
            "pressure_and_dilemma": "Nobody gets a magical windfall: Amherst genuinely bears faculty cuts and 6 still-unfunded seats, Washington sits 9 votes shy, and Brussels sits at 11-4.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Targets tomorrow's Hartford 11:15 AM docket to expose Schedule B-Two in public daylight.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Under direct 11-to-4 siege from The Hague ahead of Feb 12; demands transatlantic open-benchmark certification to flip European capitals.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains suppressed in subcommittee; Gallagher needs all 6 governors to unlock Pritchard on the Senate floor.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "active_latent",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Primed to collide live with trg_consortium_sunlight_covenant at 11:15 AM tomorrow in Hartford.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["The Hague holds 11 of 15 council votes ahead of Feb 12", "Halstead is mobilizing a Six-University Open-Benchmark Public Charter", "Gallagher sits at 51 Senate votes needing all 6 governors"],
                    "falsely_believes": ["Securing all six governors Sunday guarantees Washington hits 60 before Wednesday"],
                    "hides": ["Exhausted iron grit working past 1:20 AM Geneva time"],
                    "must_not_know": ["That Thomas Vermeer plans to fly straight back to Brussels Sunday night to lobby Belgium's Trade Minister personally"],
                    "nested_tom": ["Hofstetter believes Richard Halstead's six-university charter neutralizes Brussels's ugliest talking point"],
                },
                "npc_owen_gallagher": {
                    "knows": ["He holds 51 confirmed Senate votes, 9 short of 60", "Senator Pritchard refuses to fight Appropriations unless all 6 New England governors sign"],
                    "falsely_believes": ["New Hampshire's Gordon Bates will fall in line smoothly once he sees Paragraph 6(c)"],
                    "hides": ["Fierce frustration that Appropriations leadership locked out committee debate"],
                    "must_not_know": ["That K Street is preparing a bilateral NH exemption carve-out to peel Gordon Bates away tomorrow"],
                    "nested_tom": ["Gallagher believes Claire Hargrove understands 51 votes is not a moral victory, it is a loss"],
                },
            },
            "cause_and_effect": "Beat 165 Concord breakthrough -> Because Brussels weaponized Section 914 and Amherst's $900k loss to build an 11-4 veto-strip lead while Washington sits 9 votes shy -> Saturday's Hartford docket and Sunday's Six-Governor Summit become mandatory survival hinges for both continents.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_richard_halstead",
                    "obvious_cliche_reaction": "Regrets Sunday's 5-1 vote or announces an anonymous billionaire donor.",
                    "original_chosen_reaction": "Owns the genuine pain of cutting reserves to cover 6 of 12 fellows while turning six university presidents' voluntary signatures into a transatlantic weapon against Brussels's propaganda.",
                    "new_light_reframe": "Turns a real permanent Season 3 cost into authentic institutional credibility without erasing the pain.",
                    "voice_fingerprint_check": "Blunt engineering-president indignation ('human shields', 'cut executive travel to the bone').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Stays to draft legal strategy for Massachusetts or Washington.",
                    "original_chosen_reaction": "Sets down Ruth's hot soup, wishes them clean math, and walks straight back to Burlington chambers honoring Judge Morales's clerkship neutrality firewall completely.",
                    "new_light_reframe": "Upholds Season 1-2 permanent institutional boundaries cleanly.",
                    "voice_fingerprint_check": "Warm, crisp young appellate clerk discipline.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Tracking all three clocks simultaneously (Hartford 16h, Senate 5d, Brussels 7d) strictly inside his October 2028 compliance rail.",
                    "whole_life_pressure": "Warm soup steam reminding him he has not eaten since Hartford.",
                    "sensory_perceptions": {"sight": "Red conference light pulsing on Montpelier oak beside Ruth's soup thermos", "hearing": "Hofstetter's clipped Swiss English and Gallagher's gritty Hill count", "touch_and_kinesthetics": "Oak chair back", "smell": "Split-pea soup, warm bread, and cold snow", "taste": "Warm broth"},
                    "triggered_memories": ["Beat 144 Montpelier reading room launching Season 3's three-clock sprint"],
                    "emotions": {"surface_emotion": "austere steady focus", "hidden_underlying_emotion": "quiet pride watching Tobias and Gert guard their walls with zero bitterness"},
                    "needs": ["Prepare mentally for Saturday's Hartford confrontation with Vermeer"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Season 1 pension sacrifice completely integrated into dry, unshakeable archival craft.",
                    "whole_life_pressure": "Ruth expecting him home before eight-thirty before snow drifts shut Route 12.",
                    "sensory_perceptions": {"sight": "Six tired, sharp allies gathered cleanly off campus", "hearing": "Halstead's voice echoing over the conference box", "touch_and_kinesthetics": "Warm soup bowl", "smell": "Fresh bread and split-pea soup", "taste": "Hot soup"},
                    "triggered_memories": ["Beat 55 forfeiting his Emeritus pension to protect open truth"],
                    "emotions": {"surface_emotion": "dry affectionate steadiness", "hidden_underlying_emotion": "deep pride seeing this cohort fight clean on two continents"},
                    "needs": ["Keep everyone fed and rested for Saturday's early drive south"],
                    "intentions": "Keep monitoring federal legislative filings from Montpelier while they drive to Hartford.",
                    "internal_monologue": "Eleven to four in Brussels, nine votes short in Washington, six students still unfunded in Amherst. Nobody gets an easy evening, and nobody here blinks.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant steeling her for tomorrow's head-on Hartford collision with Vermeer.",
                    "whole_life_pressure": "Back-to-back 250-mile New England winter drives wearing her shoulders thin.",
                    "sensory_perceptions": {"sight": "Nora and Rachel checking Schedule B-Two tables beside soup bowls", "hearing": "Gallagher saying 51 votes is 9 short of 60", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Split-pea soup and snowy wool", "taste": "Warm crusty bread"},
                    "triggered_memories": ["Beat 104 winning Dorchester's docket in full daylight"],
                    "emotions": {"surface_emotion": "unsentimental battle poise", "hidden_underlying_emotion": "sober urgency knowing Hartford tomorrow decides everything"},
                    "needs": ["Crush Schedule B-Two on Ellen McGrath's open Hartford record at 11:15 AM"],
                    "intentions": "Pair Dorchester's zero-pass-through ledger directly with Elm City Cohort A in Hartford tomorrow.",
                    "internal_monologue": "Tomorrow at eleven-fifteen we lock Connecticut into Providence, and then we find out whether Gordon Bates actually stands up to Washington.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test chafing under Scope Exception #1 while Appropriations blocks regular order.",
                    "whole_life_pressure": "Eating cold takeout at his Dirksen desk at 7:20 PM while whipping Midwest Senate chiefs.",
                    "sensory_perceptions": {"sight": "Whiteboard showing 51 solid yes, 7 leaners, 42 no", "hearing": "Dirksen hallway vacuum humming outside", "touch_and_kinesthetics": "Dry-erase marker capped tight", "smell": "Cold noodles and stale Capitol air", "taste": "Flat soda"},
                    "triggered_memories": ["Beat 158 watching Chairman Pritchard gavel Section 408 dead before Appropriations rolled him"],
                    "emotions": {"surface_emotion": "gritty Hill realism", "hidden_underlying_emotion": "white-hot determination to bring Pritchard onto the Senate floor"},
                    "needs": ["All six New England governors on paper Sunday so Pritchard has bipartisan regular-order cover"],
                    "intentions": "Draft the bipartisan Pritchard-Gallagher Floor Amendment Strike text over the weekend ready for Monday.",
                    "internal_monologue": "Fifty-one votes gets you a nice speech on C-SPAN and a dead Audit Board. Bring me six governors Sunday night, Claire, and I will hand Ken Pritchard the gavel back on the Senate floor.",
                    "offscreen_activity": "Drafts Senate Floor Amendment Strike language (S. Amdt. 412) and briefs three Midwest Senate chiefs on Antwerp and Dorchester.",
                },
            ],
        },
        "screenplay_beat": {"script": s166},
        "player_handoff": {
            "active_dilemma": "Brussels sits 11-to-4 against Sabine Hofstetter, Washington sits 9 Senate votes short of 60, and Amherst has 6 fellows genuinely unfunded after painful reserve cuts; tomorrow at 11:15 AM Ellen McGrath convenes Hartford's open ratepayer verification docket with Thomas Vermeer present.",
            "prompt": "Return to Hartford Saturday morning at 11:15 AM for the open Schedule B-Two verification docket where trg_consortium_sunlight_covenant and trg_hartford_parity_audit_clause collide live.",
        },
    }))

    # =========================================================================
    # BEAT 167: Sat Feb 06, 2027 - 11:15 AM | Hartford Public Hearing Annex | "Schedule B-Two in Daylight"
    # LIVE TRIGGER COLLISION #1: trg_consortium_sunlight_covenant x trg_hartford_parity_audit_clause
    # =========================================================================
    p167 = (
        "Advancing fifteen hours and fifty-five minutes back south through bright Saturday snow to 11:15 AM, February "
        "sixth inside Hartford's packed municipal hearing annex where local ratepayer reporters line the back benches, "
        "I sit completely silent in the public rear row beside my intact October 2028 Bern censure slip so not one "
        "word of Connecticut utility advocacy leaves my mouth. Watching Thomas Vermeer arrive calmly in his slate "
        "overcoat without a statutory zero-surcharge cap while Claire Hargrove enters Massachusetts's open Dorchester "
        "zero-pass-through ledger straight onto the Hartford docket alongside Rachel and Nora's Elm City Cohort A "
        "comparison, I watch Commissioner Ellen McGrath's eighteen-year ratepayer pride collide head-on with "
        "Brussels's municipal solidarity pitch."
    )
    s167 = "\n".join([
        "INT. HARTFORD MUNICIPAL HEARING ANNEX - LATE MORNING",
        "",
        "Bright Saturday snow glare floods packed oak benches and local press notebooks. Commissioner Ellen McGrath presides at the long wooden table opposite Thomas Vermeer, Claire Hargrove, Rachel Solis, Nora, and Miriam while Konrad sits silent in the rear public row. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_hartford_hearing_annex",
            magnitude=50,
            changes={
                "lighting": "bright_saturday_snowlight_across_packed_ratepayer_annex",
                "atmosphere": "live_double_trigger_collision_over_schedule_b2_rate_base_surcharge",
                "access_security": "open_public_connecticut_municipal_ratepayer_docket",
            },
            cause="Hartford's public verification docket puts Schedule B-Two under press daylight",
        ),
        "",
        "THOMAS VERMEER",
        "Let us keep this public docket honest, Commissioner McGrath, because I did not fly into Hartford to hide behind accountants. Adaptive Civic Systems is NOT filing a zero-pass-through cap today. Under Schedule B-Two, non-responder reconciliation costs are shared across Connecticut's general winter rate base at roughly eleven-point-one percent of deferred cohort volume so low-income renters face ZERO punitive individual late fees in February. Socializing winter default stability across an entire municipal grid is responsible European civic engineering, not a scandal.",
        "",
        "CLAIRE HARGROVE",
        "Entered onto Connecticut's open docket under my Massachusetts public-audit sunlight mandate, Commissioner: Dorchester's verified January winter ledger covering sixty thousand urban apartments at seventy-nine-point-five percent unforced retention, with ZERO direct late fees AND ZERO general municipal rate-base pass-throughs! You do not need to tax every working Hartford homeowner eleven-point-one percent on their winter gas bill to keep low-income tenants warm, Mr. Vermeer! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "colliding_with_hartford_parity_ledger_on_open_docket",
            },
            cause="Claire enters Dorchester's zero-pass-through ledger directly against Vermeer's Schedule B-Two on Connecticut's open docket",
        ),
        "",
        "RACHEL SOLIS",
        "And compare page four of Schedule B-Two directly beside Elm City's unsealed 2026 Cohort A billing file, Commissioner: under Mr. Vermeer's wording, Adaptive's pass-through adjustment triggers automatically without a public Connecticut rate case whenever deferred rollovers cross six percent. That means every Hartford and Bridgeport household eats a quiet winter base-rate increase with zero public vote.",
        "",
        "McGrath removes her silver glasses cleanly, tapping her pen once on the Elm City binder as press shutters click across the chamber. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hartford_parity_audit_clause",
            trigger_id="trg_hartford_parity_audit_clause",
            targets=["npc_ellen_mcgrath"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "rejected_schedule_b2_publicly_locking_ct_into_six_governor_summit",
            },
            cause="Ellen McGrath fires trg_hartford_parity_audit_clause colliding with Claire's Dorchester ledger to reject Schedule B-Two publicly",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_ellen_mcgrath",
            magnitude=50,
            changes={
                "emotional": "icy_stung_ratepayer_resolve -> decisive_public_ratepayer_command",
                "social_relational": "rejected_adaptive_hartford_pilot_publicly_committing_ct_governor_to_sunday_providence_summit",
            },
            cause="McGrath formally rejects Vermeer's pilot on public docket and backs Connecticut joining the Six-Governor Summit",
        ),
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Socializing an eleven-point-one-percent private vendor surcharge across every working family's heating bill without a public rate case is NOT European solidarity, Mr. Vermeer; under Connecticut law that is an unlisted rate hike! Adaptive Civic Systems' Hartford compromise pilot is formally REJECTED on this open docket, effective immediately, and I am recommending to my Governor within the hour that Connecticut sign tomorrow's Six-Governor Federal-State LIHEAP Parity Certification in Providence!",
        "",
        "Vermeer closes his sleek leather folder with cool, utterly unrepentant continental poise, meeting McGrath and Claire levelly.",
        "",
        "THOMAS VERMEER",
        "Cleanly fought, Commissioner McGrath, Ms. Hargrove, and Dr. Lindholm. You held Hartford today. Just check your phone before you celebrate on Interstate Eighty-Four, Claire, because a six-governor certification still requires SIX signatures, and Washington Appropriations already spoke with Concord this morning. Enjoy Providence; I have a Sunday evening flight to Brussels.",
    ])
    beats.append((p167, {
        "turn_metadata": {
            "beat_id": 167,
            "scene_title": "Schedule B-Two in Daylight",
            "location_id": "loc_hartford_hearing_annex",
            "in_world_timestamp": "2027-02-06T11:15:00Z",
            "in_world_day_label": "Saturday, Feb 06, 2027 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 55 minutes",
            "calendar_check": "Advances monotonically +15h 55m from 2027-02-05T19:20:00Z (Montpelier) to 2027-02-06T11:15:00Z (Hartford).",
            "why_cut_here": "Collides trg_consortium_sunlight_covenant and trg_hartford_parity_audit_clause live on Hartford's open docket to win Connecticut, then cuts immediately on Vermeer's chilling parting shot about Concord and Brussels.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel want McGrath to kill Vermeer's pilot publicly; Vermeer wants McGrath to accept socialized rate-base smoothing.",
                    "what_if_they_fail": "Connecticut signs Adaptive's pilot and kills the six-governor coalition dead.",
                    "why_now": "Twenty-four hours before Sunday's Providence Governors' Summit.",
                },
                "value_charge_flip": "connecticut_status: contested -> locked_for_coalition_but_nh_threatened",
                "active_opposition_and_clock": "Vermeer's warning that Washington Appropriations already moved on Concord plus his Sunday flight to Brussels ahead of Feb 12.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Vermeer openly defends taxing general ratepayers to subsidize his deferred tier without a rate case, forcing McGrath to choose between $22M federal pressure and public ratepayer transparency.",
            "pressure_and_dilemma": "Winning Hartford locks five of six New England states cleanly, yet Vermeer's calm smile confirms K Street already hit the sixth statehouse in Concord.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Collides live with trg_hartford_parity_audit_clause by laying Dorchester's 79.5% zero-pass-through record directly beside Schedule B-Two.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "firing",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Fires publicly rejecting Vermeer's Hartford pilot and committing CT to Sunday's Six-Governor Parity Summit (remains active until CT formally signs Sunday).",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hartford's rejection strengthens Hofstetter's European hand, yet Vermeer flies to Brussels Sunday night.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Still waiting on all six governors before Monday's Senate floor clash.",
                },
            ],
            "who_knows_what": {
                "npc_ellen_mcgrath": {
                    "knows": ["Vermeer refused a zero-surcharge cap and admitted automatic pass-throughs without a rate case", "Dorchester holds 79.5% with zero rate-base surcharge", "CT will back Sunday's Providence summit"],
                    "falsely_believes": ["New Hampshire will fall into line quickly now that Connecticut held firm"],
                    "hides": ["Quiet professional respect for Claire Hargrove and Rachel Solis"],
                    "must_not_know": ["That K Street just offered New Hampshire a bilateral carve-out amendment this morning"],
                    "nested_tom": ["McGrath believes Vermeer respected her enough not to lie about Schedule B-Two in open press"],
                },
                "npc_thomas_vermeer": {
                    "knows": ["Hartford is lost", "K Street offered Concord a bilateral Section 914 carve-out this morning", "He flies to Brussels Sunday evening to lobby Belgium's Trade Minister directly"],
                    "falsely_believes": ["Gordon Bates will take Washington's bilateral carve-out rather than join Massachusetts in Providence"],
                    "hides": ["Cold tactical focus pivoting from New England statehouses to Brussels's 7-7 swing ministry"],
                    "must_not_know": ["That Miriam is about to let Gordon Bates draft the federalism clause himself in Providence"],
                    "nested_tom": ["Vermeer believes Claire will try to pressure Concord with Boston data instead of letting Concord own the text"],
                },
            },
            "cause_and_effect": "Beat 166 Montpelier war council -> Because trg_consortium_sunlight_covenant collided live with trg_hartford_parity_audit_clause on Hartford's open docket -> Connecticut rejects Adaptive publicly and joins Sunday's summit, while Vermeer warns that Concord is already being peeled away by Appropriations.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Storms out swearing revenge or gets caught in a fake perjury trap.",
                    "original_chosen_reaction": "Concedes Hartford with cool urbanity while warning Claire cleanly that Concord already talked to Appropriations and he flies to Brussels tomorrow night.",
                    "new_light_reframe": "Elevates the stakes from a single hearing win to a two-continent chessboard.",
                    "voice_fingerprint_check": "Unruffled European managing-director poise ('cleanly fought', 'six signatures').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of Vermeer's Concord clue while keeping his silent rear-row compliance spotless.",
                    "whole_life_pressure": "Cold draft coming off the annex back doors.",
                    "sensory_perceptions": {"sight": "Press shutters flashing over McGrath's capped pen and Vermeer's calm exit", "hearing": "Vermeer's soft parting warning about Concord and Brussels", "touch_and_kinesthetics": "Bern censure slip folded flat in coat breast pocket", "smell": "Wet wool and warm wood polish", "taste": "Clean air"},
                    "triggered_memories": ["Beat 151 Amherst Town Hall watching Vermeer leave calmly to strike Washington next"],
                    "emotions": {"surface_emotion": "still quiet alertness", "hidden_underlying_emotion": "sharp respect for how cleanly Vermeer pivots when cornered"},
                    "needs": ["Discover what Appropriations just offered Concord before Sunday morning"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ellen_mcgrath",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hartford_parity_audit_clause satisfied in daylight as her ratepayer integrity holds firm.",
                    "whole_life_pressure": "Must brief Connecticut's Governor at 1:00 PM before Sunday's Providence travel.",
                    "sensory_perceptions": {"sight": "Reporters scribbling fast across the front bench", "hearing": "Vermeer's cool concession", "touch_and_kinesthetics": "Elm City binder resting square under her palm", "smell": "Printer toner and winter wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 164 catching Schedule B-Two with her pen hovering over the line"],
                    "emotions": {"surface_emotion": "crisp triumphant command", "hidden_underlying_emotion": "deep satisfaction protecting Hartford homeowners in broad daylight"},
                    "needs": ["Lock her Governor's signature for Providence tomorrow"],
                    "intentions": "Meet Claire and the coalition in Providence at 10:30 AM Sunday.",
                    "internal_monologue": "An automatic winter surcharge without a rate case in my state? Not on my watch, Thomas. See you in Providence tomorrow.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant fired cleanly, yet Vermeer's Concord jab spikes instant vigilance.",
                    "whole_life_pressure": "Phone buzzing steadily in her coat pocket with Boston and Concord alerts.",
                    "sensory_perceptions": {"sight": "Vermeer slipping smoothly into his slate coat at the aisle doors", "hearing": "Buzzing phone against wool", "touch_and_kinesthetics": "Briefcase clasp clicking shut", "smell": "Cold draft from opening corridor doors", "taste": "Dry mouth from talking"},
                    "triggered_memories": ["Beat 159 learning Appropriations had already moved while they celebrated Room 253"],
                    "emotions": {"surface_emotion": "sharp unsmiling vigilance", "hidden_underlying_emotion": "cold dread checking her buzzing phone for Concord's news"},
                    "needs": ["Get back to Boston immediately and find out what Appropriations promised Gordon Bates"],
                    "intentions": "Check her phone outside, drive straight back to State Street, and map Sunday's Providence play.",
                    "internal_monologue": "Never celebrate while Thomas Vermeer is still smiling at the door. Let us see what Washington offered Concord this morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gordon_bates",
                    "entity_type": "human",
                    "unconscious_effects": "Weighing Washington's shiny bilateral NH carve-out against deep distrust of Appropriations backroom deals.",
                    "whole_life_pressure": "New Hampshire Governor asking for his written recommendation before 6:00 PM Saturday.",
                    "sensory_perceptions": {"sight": "Two-page draft 'New Hampshire ISO Exemption Amendment' emailed from Senate Appropriations staff", "hearing": "Snow tapping State House window glass", "touch_and_kinesthetics": "Fleece zipper pulled high", "smell": "Old granite hallway and radiator warmth", "taste": "Cold diner coffee"},
                    "triggered_memories": ["Beat 165 hearing Prof. Gert expose Washington's hidden Paragraph 6(c)"],
                    "emotions": {"surface_emotion": "wary granite calculation", "hidden_underlying_emotion": "resentment at being squeezed between Washington bribes and Boston pride"},
                    "needs": ["Protect New Hampshire's PUC sovereignty without becoming either K Street's pawn or Massachusetts's deputy"],
                    "intentions": "Notify Boston's Audit Board that Concord is reconsidering Providence unless Massachusetts drops any interstate board mandate.",
                    "internal_monologue": "Appropriations just offered New Hampshire a private bilateral carve-out if we stay home tomorrow. Smells like a trap, yet I am still not letting Beacon Hill dictate Concord's wording.",
                    "offscreen_activity": "Receives a bilateral New Hampshire ISO exemption offer from Appropriations staff and emails Claire Hargrove suspending Concord's Providence commitment.",
                },
            ],
        },
        "screenplay_beat": {"script": s167},
        "player_handoff": {
            "active_dilemma": "Connecticut rejected Adaptive Civic Systems publicly and locked into Sunday's summit (making five of six states), yet Thomas Vermeer warned that Washington Appropriations already moved on Concord's Gordon Bates before flying back to Brussels.",
            "prompt": "Return to Boston's State Street Audit Suite at 4:45 PM Saturday to confront New Hampshire's sudden holdout and the friction breaking out inside your own circle.",
        },
    }))

    # =========================================================================
    # BEAT 168: Sat Feb 06, 2027 - 4:45 PM | MA Open Audit Board Office, Boston | "Five Governors and One Holdout"
    # Genuine Friction (someone_behaves_badly): Nora & Claire clash sharply; Miriam cracks Concord via Beat 1/58!
    # =========================================================================
    p168 = (
        "Advancing five hours and thirty minutes back to Boston at 4:45 PM Saturday inside the quiet, fluorescent-lit "
        "State Street hallway outside Massachusetts's Open Audit Board suite, I leave my coat on and take my plain "
        "chair cleanly outside the open frosted doorway beside my intact October 2028 Bern censure slip while Claire "
        "Hargrove, Commissioner Diane Calloway, Rachel Solis, Dr. Nora Lindholm, and Miriam stare at the email Gordon "
        "Bates just sent from Concord suspending New Hampshire's signature over a Washington bilateral carve-out. "
        "Refusing to step across my compliance line or lecture either of them when Nora's exhaustion boils over straight "
        "into Claire across the metal desk, I listen closely as Miriam finds the exact Beat One insight sitting under "
        "New Hampshire's pride."
    )
    s168 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE AFTERNOON",
        "",
        "Dusk settles gray over State Street windows. Five green state tabs sit pinned on Claire Hargrove's corkboard beside one blank New Hampshire card as Konrad sits cleanly outside the open frosted door. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_nh_carveout_email",
            magnitude=50,
            changes={
                "ownership_possession": "npc_gordon_bates_sent_to_npc_claire_hargrove",
                "spatial_location": "ma_audit_board_steel_desk_monitor",
                "functional_or_digital_state": "concord_suspends_sunday_providence_signature_citing_appropriations_bilateral_nh_iso_exemption_offer",
            },
            cause="K Street and Senate Appropriations offer Concord a bilateral NH carve-out to keep the coalition stuck at 5 of 6 governors",
        ),
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "Vermont, Maine, Rhode Island, and Connecticut are locked for Providence at ten-thirty tomorrow, Claire. Five states signed. Now read Gordon Bates's note from three-fifty: Appropriations offered New Hampshire a private bilateral carve-out stripping Paragraph Six-C off Concord IF they stay off your letter! Beacon Hill still holds all three expansion freezes until ALL SIX states sign together.",
        "",
        "Nora slaps her printed Amherst budget ledger hard onto the steel desk, her exhaustion snapping straight past courtesy into raw anger at Claire. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "ma_audit_board_office",
                "emotional": "razor_forensic_lock -> raw_exhausted_flare",
            },
            cause="Nora snaps under six days of sleep debt and guilt over Amherst's six still-unfunded fellows",
        ),
        "",
        "NORA",
        "Oh, brilliant! So we crush Schedule B-Two in Hartford, Richard Halstead guts Amherst's reserves while six doctoral students still face Monday cuts, and New Hampshire trades away six states for a backroom bribe? Why wait on polite memos instead of leaking K Street's carve-out straight to New Hampshire newspapers tonight?!",
        "",
        "CLAIRE HARGROVE",
        "Watch your voice in my office, Dr. Lindholm! You think I am not watching the exact same Wednesday cloture clock you are?! Leak Gordon Bates's private note to Concord press tonight, embarrass a proud New Hampshire chief of staff before Sunday morning, and I guarantee you he signs Appropriations' bilateral carve-out at nine AM out of pure spite! Then Massachusetts loses forty-eight million dollars AND Geneva dies Friday!",
        "",
        "RACHEL SOLIS",
        "Both of you take two breaths before the hallway radiator explodes. Nora is right that six Amherst students run out of time Monday, and Claire is right that embarrassing Gordon Bates in the press hands Thomas Vermeer his split on a silver platter. So how do we get Bates into Providence at ten-thirty without leaking or begging?",
        "",
        "Miriam steps calmly to the corkboard, taking down the blank white New Hampshire index card and setting it flat between Claire and Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "ma_audit_board_office",
                "emotional": "calm_keen_observation -> luminous_strategic_clarity",
            },
            cause="Miriam identifies that Bates refuses Boston authorship, not open math, echoing Beat 1's remaining ten percent",
        ),
        "",
        "MIRIAM",
        "Remember my Beat One thesis under Senate oath, Claire, Nora: ninety percent is gravity, and the remaining ten percent is deciding where to put your own feet. Gordon Bates does NOT trust Appropriations' backroom carve-out; he just caught them lying on page nineteen yesterday! What he hates is signing a parity certification drafted inside Massachusetts's Audit Board office.",
        "Call Concord right now, Claire. Tell Gordon Bates we deleted Massachusetts's entire federalism preamble off tomorrow's Six-Governor Certification, leaving two blank paragraphs at the top. Invite him to Providence at ten-thirty to write New Hampshire's state-sovereignty clause in his own ink, zero Boston board authority over Concord, pure state-audited open baselines.",
        "",
        "CLAIRE HARGROVE",
        "Sorry I snapped, Nora. Miriam just read the room better than either of us. Let Concord hold the pen on the federalism clause, zero Massachusetts jurisdiction over New Hampshire, and let Appropriations explain why they want to override six sovereign statehouses. Dialing Gordon Bates right now.",
    ])
    beats.append((p168, {
        "turn_metadata": {
            "beat_id": 168,
            "scene_title": "Five Governors and One Holdout",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-02-06T16:45:00Z",
            "in_world_day_label": "Saturday, Feb 06, 2027 - 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from 2027-02-06T11:15:00Z (Hartford) to 2027-02-06T16:45:00Z (Boston State Street).",
            "why_cut_here": "Delivers raw, human internal friction between Nora and Claire under 5-of-6 deadlock before Miriam's trigger-free Beat 1 insight reframes New Hampshire's holdout into letting Concord author the federalism clause.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire needs NH's 6th signature to unlock MA's Governor and Senate cloture; Bates is tempted by Appropriations' bilateral carve-out.",
                    "what_if_they_fail": "Coalition stalls at 5 of 6, MA Governor refuses to unfreeze expansions, and Section 914 passes Wednesday.",
                    "why_now": "Eighteen hours before Sunday 10:30 AM Providence Governors' Summit.",
                },
                "value_charge_flip": "coalition_unity: fracturing_5_of_6 -> reframed_around_concord_authorship",
                "active_opposition_and_clock": "Appropriations' bilateral NH carve-out offer and Monday payroll pressure on Amherst's 6 unfunded fellows.",
                "someone_behaves_badly": "Nora slams her ledger and yells at Claire to leak Bates's private note to Concord press; Claire snaps sharply back protecting her statehouse channel before both recalibrate.",
            },
            "core_problem": "Five New England states are ready to sign, yet Washington's clever bilateral carve-out threatens to peel New Hampshire away unless Massachusetts surrenders pride of authorship.",
            "pressure_and_dilemma": "Leaking destroys Bates's trust permanently, while letting Massachusetts write the letter repels New Hampshire; handing Concord the pen risks losing Massachusetts's unified board framework.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire stays true to open sunlight without demanding Boston bureaucratic control over Concord.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "active_latent",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Connecticut stays locked for tomorrow's Providence signing pending all six states.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Brussels 11-4 siege awaits tomorrow's six-governor result.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Waiting on all six signatures Sunday to break Appropriations' lock on Monday.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["5 states (MA, VT, ME, RI, CT) are aligned for Providence", "Appropriations offered NH a bilateral ISO carve-out", "MA Governor still holds the 3 expansion freezes until all 6 sign"],
                    "falsely_believes": ["Letting Bates write the federalism clause guarantees an easy morning in Providence"],
                    "hides": ["Bone-deep exhaustion after six straight days without a single clean rest"],
                    "must_not_know": ["How sharply Bates will test her in public at Providence before picking up the pen"],
                    "nested_tom": ["Claire believes Nora's outburst came from genuine guilt over Amherst's six fellows rather than personal malice"],
                },
                "npc_nora": {
                    "knows": ["Six Amherst fellows face Monday payroll cuts", "Leaking Bates's note would backfire"],
                    "falsely_believes": ["Bates might still take Appropriations' bribe anyway"],
                    "hides": ["Stinging embarrassment for losing her temper at Claire in front of Commissioner Calloway"],
                    "must_not_know": ["That three statehouses are about to offer open-data consortium grants bridging four more Amherst fellows tomorrow"],
                    "nested_tom": ["Nora believes Miriam's blank-paragraph idea is the first move Bates won't resent"],
                },
            },
            "cause_and_effect": "Beat 167 Hartford win and Vermeer's Concord warning -> Because Appropriations offered NH a bilateral carve-out, friction erupts between Nora and Claire before Miriam proposes handing Concord authorship of the federalism clause -> Claire dials Gordon Bates to bring New Hampshire into Sunday's Providence summit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Stays endlessly polite and deferential during a crisis.",
                    "original_chosen_reaction": "Boils over in genuine, tired frustration demanding Claire leak Concord's email to newspapers before catching herself once Rachel and Miriam cut through.",
                    "new_light_reframe": "Prevents polite-ethics theater and makes the exhaustion of a 6-day sprint tangible.",
                    "voice_fingerprint_check": "Sharp, impatient young economist snapping under sleep debt.",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a sentimental pep talk about friendship and unity.",
                    "original_chosen_reaction": "Applies her Beat 1 remaining-ten-percent insight practically: give Gordon Bates blank paragraphs so Concord owns its own feet.",
                    "new_light_reframe": "Demonstrates organic thematic payoff without naming any psychological theory.",
                    "voice_fingerprint_check": "Grounded anthropological clarity tying directly back to Beat 1 and Beat 158.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep admiration watching Miriam crack an interstate impasse without manipulating anyone's agency.",
                    "whole_life_pressure": "Stiff back from five hours on winter highways.",
                    "sensory_perceptions": {"sight": "Blank white NH index card lying between Claire and Nora under fluorescent glare", "hearing": "Sharp raised voices softening into practical focus", "touch_and_kinesthetics": "Plain wooden chair outside frosted glass", "smell": "Stale office coffee and damp coat", "taste": "Clean air"},
                    "triggered_memories": ["Beat 16 Ridge Overlook index card and Beat 1 library thesis"],
                    "emotions": {"surface_emotion": "quiet observant poise", "hidden_underlying_emotion": "warm unspoken pride in Miriam's unbought sharpness"},
                    "needs": ["Keep Bern compliance spotless through Sunday's Providence Governors' Summit"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Acute empathy for Amherst's six unfunded doctoral fellows echoing her own December scare.",
                    "whole_life_pressure": "Four hours of sleep across two nights.",
                    "sensory_perceptions": {"sight": "Five green cards and one glaring blank card on corkboard", "hearing": "Claire snapping back with former-AG ice", "touch_and_kinesthetics": "Stinging palm from slapping the binder", "smell": "Dusty radiator", "taste": "Bitter cold coffee"},
                    "triggered_memories": ["Beat 96 reading New Haven's committee-dissolution email"],
                    "emotions": {"surface_emotion": "flared tired anger", "hidden_underlying_emotion": "fierce fear of failing six twenty-four-year-old peers in Amherst"},
                    "needs": ["See all six governors sign tomorrow so Amherst's open-benchmark charter lands hard"],
                    "intentions": "Back Claire's Providence invitation cleanly and prep the zero-surcharge math for Bates.",
                    "internal_monologue": "Fine, Claire was right; leaking Concord's email would have been stupid. Just hand Gordon Bates the blank paragraphs and let him write New Hampshire's name on top.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant prioritizes open benchmarks over Boston ego.",
                    "whole_life_pressure": "Governor's chief of staff waiting on her 6:00 PM Providence headcount.",
                    "sensory_perceptions": {"sight": "Miriam holding the blank white NH card", "hearing": "Phone ringing cleanly toward Concord", "touch_and_kinesthetics": "Warm handset pressed to ear", "smell": "Winter dusk through cracked sill", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 103 snapping over a bounced debit card before recalibrating"],
                    "emotions": {"surface_emotion": "disciplined steel", "hidden_underlying_emotion": "genuine gratitude that Miriam kept them from fighting each other"},
                    "needs": ["Get Gordon Bates onto tomorrow's 10:30 AM Providence dais"],
                    "intentions": "Offer Concord authorship of the federalism clause with zero Massachusetts oversight.",
                    "internal_monologue": "Handing Concord the pen costs my ego nothing and saves forty-eight million dollars in winter heat. Pick up the phone, Gordon.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; reads human agency instead of fighting stubbornness head-on.",
                    "whole_life_pressure": "Packing clean wool for Providence and Washington back-to-back.",
                    "sensory_perceptions": {"sight": "Konrad's quiet appreciative glance through the open glass door", "hearing": "Claire dialing Concord smoothly", "touch_and_kinesthetics": "Blank card resting crisp under her fingertips", "smell": "Paper and winter sleet", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 1 explaining the remaining ten percent across two black coffees"],
                    "emotions": {"surface_emotion": "calm grounded steadiness", "hidden_underlying_emotion": "quiet joy seeing genuine partnership hold under pressure"},
                    "needs": ["Ensure Providence respects New Hampshire's genuine sovereignty tomorrow"],
                    "intentions": "Bring the blank two-paragraph federalism sheet to Providence at 10:30 AM Sunday.",
                    "internal_monologue": "Nobody wants to be rescued by Boston. Give Gordon Bates a clean pen and let New Hampshire choose its own ground.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gordon_bates",
                    "entity_type": "human",
                    "unconscious_effects": "Intrigued the instant Claire offers Concord clean authorship of the federalism clause.",
                    "whole_life_pressure": "Saturday evening drive down to Providence if he accepts.",
                    "sensory_perceptions": {"sight": "Appropriations' sleazy bilateral exemption lying beside his ringing phone", "hearing": "Claire's caller ID flashing from Boston", "touch_and_kinesthetics": "Heavy desk chair creaking", "smell": "Winter pine outside Concord porch", "taste": "Hot cider"},
                    "triggered_memories": ["Beat 165 catching Washington lying about Paragraph 6(c)"],
                    "emotions": {"surface_emotion": "skeptical New Hampshire caution", "hidden_underlying_emotion": "genuine interest if Massachusetts truly drops interstate board control"},
                    "needs": ["Test Claire's sincerity face-to-face in Providence tomorrow at 10:30 AM"],
                    "intentions": "Answer Claire's call and agree to attend Providence Sunday morning ONLY if he holds the pen on Section One.",
                    "internal_monologue": "She is actually calling to hand Concord two blank paragraphs at the top of the Six-Governor Certification? Let us see if Beacon Hill really means it in Providence at ten-thirty.",
                    "offscreen_activity": "Answers Claire's call and agrees to meet the coalition at Providence's 10:30 AM Governors' Summit with a blank federalism pen.",
                },
            ],
        },
        "screenplay_beat": {"script": s168},
        "player_handoff": {
            "active_dilemma": "With five states aligned and New Hampshire's Gordon Bates tempted by Washington's bilateral carve-out, Claire just offered Concord blank authorship of the Six-Governor Certification's federalism clause ahead of Sunday 10:30 AM in Providence.",
            "prompt": "Travel to Providence's Regional Governors' Summit Sunday morning at 10:30 AM where Gordon Bates puts Claire and Massachusetts's sincerity to a razor-sharp public test.",
        },
    }))

    return beats


def build_beats_169_to_172() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 169-172 (Episode 11: The Six-Governor Certification)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 169: Sun Feb 07, 2027 - 10:30 AM | Providence Regional Governors' Summit | "The Concord Clause"
    # =========================================================================
    p169 = (
        "Advancing seventeen hours and forty-five minutes south to bright Sunday morning at 10:30 AM, February seventh "
        "inside the granite municipal annex hosting the New England Regional Governors' Winter Energy Summit in "
        "Providence, I take a silent seat behind the public observation rail beside my self-paid commuter rail stub "
        "and intact October 2028 Bern censure slip so zero statehouse lobbying crosses my lips. Watching Claire "
        "Hargrove, Commissioner Diane Calloway, Commissioner Ellen McGrath, Rachel Solis, Nora, and Miriam place the "
        "unwritten two-paragraph federalism preamble straight in front of New Hampshire Chief of Staff Gordon Bates "
        "while four other statehouse deputies look on, I watch Bates test Massachusetts's sincerity straight across "
        "the oak conference table before touching a pen."
    )
    s169 = "\n".join([
        "INT. PROVIDENCE REGIONAL GOVERNORS' SUMMIT ANNEX - MORNING",
        "",
        "Sharp Sunday sun strikes tall granite arches. Six New England statehouse folders line the long oak table while Konrad sits silent behind the wooden public rail beside his commuter stub and Bern slip. Gordon Bates lifts his pen half an inch above two wholly blank paragraphs at the top of the Parity Certification. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_providence_summit_annex",
            magnitude=25,
            changes={
                "lighting": "bright_sunday_winter_sun_across_providence_granite_arches",
                "atmosphere": "taut_interstate_federalism_test_at_six_governor_summit",
                "access_security": "open_regional_public_gallery_konrad_behind_rail",
            },
            cause="All six New England statehouse deputies convene in Providence to negotiate the Joint LIHEAP Parity Certification",
        ),
        "",
        "GORDON BATES",
        "Before I put one drop of New Hampshire ink onto Section One, Ms. Hargrove, answer me straight in front of Vermont, Maine, Rhode Island, and Ellen McGrath from Hartford. Senate Appropriations staff called my Governor's chief counsel again at eight o'clock this morning promising New Hampshire a clean bilateral carve-out off Paragraph Six-C if we walk out of Providence before lunch.",
        "I told Washington I do not like backroom deals written by lobbyists who lied to me Friday. Now tell me why Concord should trust Boston any better. If New Hampshire signs this Six-Governor Parity Certification today, is Massachusetts going to come back in six months pushing a uniform New England Audit Board run out of State Street?",
        "",
        "CLAIRE HARGROVE",
        "No, Gordon, and put that prohibition directly into Section One in your own granite handwriting so every senator in Washington reads it! Massachusetts does NOT want to run New Hampshire's Public Utilities Commission, and we are NOT asking Concord to copy our audit board. We only want federal law barred from stripping forty-eight million dollars in Boston winter heat, or fifteen percent of New Hampshire's ISO emergency flexibility, whenever a sovereign state verifies honest zero-surcharge winter protection in public daylight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "providence_summit_annex",
                "emotional": "disciplined_steel -> unguarded_federalist_candor",
            },
            cause="Claire yields Massachusetts authorship completely so New Hampshire can draft Section One on sovereign federalism",
        ),
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Take her at her word, Gordon, because I fought Beacon Hill harder than you did on Thursday night. Look at what Thomas Vermeer actually tried to slip past Hartford yesterday: an automatic eleven-point-one-percent winter base-rate surcharge with zero public rate case. Write Section One so Washington can never force private pass-through riders onto ANY state's ratepayers.",
        "",
        "MIRIAM",
        "And notice what stays blank on that sheet until you pick up your pen, Mr. Bates: nobody in this room drafted New Hampshire's voice for you. Own the federalism clause cleanly, keep Concord's PUC wholly independent, and pair it beside Dorchester's seventy-nine-point-five percent and Stowe's seventy-nine percent open baselines.",
        "",
        "Bates studies Claire's steady face, then clicks his black pen cleanly and begins writing crisp, bold print straight into the two blank paragraphs. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gordon_bates",
            magnitude=50,
            changes={
                "location": "providence_summit_annex",
                "emotional": "wary_granite_calculation -> resolute_federalist_ownership",
                "social_relational": "drafted_concord_state_sovereignty_clause_uniting_six_governor_bloc",
            },
            cause="Gordon Bates rejects Appropriations' bilateral carve-out and writes Section One himself on sovereign federalism",
        ),
        "",
        "GORDON BATES",
        "'Section One: No federal energy appropriation or ISO wholesale reciprocity clause may condition state LIHEAP winter heating grants upon proprietary private-vendor stability buffers where a sovereign state verifies equal or higher zero-surcharge winter retention through open public audit.' There. Clean New Hampshire federalism, zero Boston bureaucracy, zero Washington blackmail. Take it upstairs to all six governors before two o'clock, Commissioner Calloway, and let us watch Appropriations try to explain away six sovereign statehouses.",
    ])
    beats.append((p169, {
        "turn_metadata": {
            "beat_id": 169,
            "scene_title": "The Concord Clause",
            "location_id": "loc_providence_summit_annex",
            "in_world_timestamp": "2027-02-07T10:30:00Z",
            "in_world_day_label": "Sunday, Feb 07, 2027 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 45 minutes",
            "calendar_check": "Advances monotonically +17h 45m from 2027-02-06T16:45:00Z (Boston) to 2027-02-07T10:30:00Z (Providence).",
            "why_cut_here": "Enters into Bates's public honesty test over Appropriations' 8:00 AM renewed bilateral carve-out and cuts right as he writes the sovereign Concord Clause uniting all six delegations.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Miriam want Bates to reject Appropriations' 8:00 AM NH carve-out and author Section One; Bates demands proof MA won't build an interstate bureaucracy over NH.",
                    "what_if_they_fail": "Bates walks out before lunch and six-governor unanimity dies.",
                    "why_now": "Three and a half hours before the six governors meet upstairs at 2:00 PM to sign.",
                },
                "value_charge_flip": "new_hampshire_coalition: holdout -> drafting_author_of_section_one",
                "active_opposition_and_clock": "Appropriations staff calling Concord again at 8:00 AM and Wed Feb 10 Senate Cloture (3 days away).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Bates holds an active Washington offer letting New Hampshire walk away unscathed, so only genuine surrender of Boston bureaucratic pride wins Concord's pen.",
            "pressure_and_dilemma": "Claire must explicitly renounce interstate authority over New Hampshire in permanent ink to lock six governors together.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire puts transparent open baselines above Boston institutional turf cleanly.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "active_latent",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "McGrath backs Concord's anti-pass-through language ahead of the 2:00 PM governors' signing.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Awaiting formal six-governor transmission this afternoon for Brussels.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Primed to break out of subcommittee suppression once six governors sign.",
                },
            ],
            "who_knows_what": {
                "npc_gordon_bates": {
                    "knows": ["Appropriations renewed its bilateral NH carve-out at 8:00 AM", "Claire explicitly surrendered interstate board control over NH in public", "Section One now stands in Concord's sovereign federalism ink"],
                    "falsely_believes": ["Six unanimous governors will make Senate Appropriations back down cleanly without a floor war"],
                    "hides": ["Genuine satisfaction out-drafting both Washington lobbyists and Beacon Hill bureaucrats in one paragraph"],
                    "must_not_know": ["That Appropriations leadership is already preparing to lock the Senate floor amendment tree tonight"],
                    "nested_tom": ["Bates believes Claire Hargrove proved herself an honest statehouse partner today rather than a crusader"],
                },
            },
            "cause_and_effect": "Beat 168 Miriam's blank-paragraph reframe -> Because Claire surrenders Boston bureaucratic pride and lets Bates draft Section One in Concord's voice -> New Hampshire rejects Appropriations' carve-out and locks the six-governor text for the 2:00 PM signing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gordon_bates",
                    "obvious_cliche_reaction": "Gives a tearful speech about New England brotherhood.",
                    "original_chosen_reaction": "Grills Claire bluntly in front of four other states, rejects Washington's bribe because they lied Friday, and drafts a crisp anti-mandate federalism paragraph.",
                    "new_light_reframe": "Makes bipartisanship real, earned, and ideologically coherent for a New Hampshire conservative.",
                    "voice_fingerprint_check": "Granite-plain statutory federalism ('zero Boston bureaucracy, zero Washington blackmail').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Silent satisfaction watching genuine mutual agency outperform every covert compliance play.",
                    "whole_life_pressure": "Commuter rail timetable folded inside wool coat pocket for tomorrow's early Washington train.",
                    "sensory_perceptions": {"sight": "Bates's firm black ink filling the two blank paragraphs", "hearing": "Pen scratching crisp across thick parchment", "touch_and_kinesthetics": "Hard oak gallery bench", "smell": "Granite dust and winter coffee", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1 Miriam saying real choice begins when someone sees the room and owns their feet"],
                    "emotions": {"surface_emotion": "calm silent appreciation", "hidden_underlying_emotion": "quiet wonder watching Miriam's non-coercive framing lock six sovereign states"},
                    "needs": ["Wait for the formal 2:20 PM six-governor signing and prepare for Monday's return to Washington"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gordon_bates",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pride in New Hampshire constitutional independence winning out over both Washington bribes and Boston pride.",
                    "whole_life_pressure": "His Governor waiting upstairs in Suite 302 to review Section One before 2:00 PM.",
                    "sensory_perceptions": {"sight": "Two clean blank paragraphs waiting specifically for his pen", "hearing": "McGrath backing his anti-surcharge point", "touch_and_kinesthetics": "Heavy black rollerball gliding smooth", "smell": "Paper and winter sun", "taste": "Black coffee"},
                    "triggered_memories": ["Twenty years of New Hampshire legislative drafting"],
                    "emotions": {"surface_emotion": "clipped dry satisfaction", "hidden_underlying_emotion": "genuine respect that Claire kept her word without a single footnote trick"},
                    "needs": ["Walk Section One upstairs and get all six governors' signatures dry by 2:20 PM"],
                    "intentions": "Deliver the Concord Clause straight to New Hampshire's Governor for joint signing.",
                    "internal_monologue": "Let Washington Appropriations try telling Midwestern conservatives why they want to dock six sovereign governors over an overseas vendor's pass-through fee.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant wholly aligned with Bates's open-audit language.",
                    "whole_life_pressure": "Four days left before Wed Feb 10 Senate cloture.",
                    "sensory_perceptions": {"sight": "Six statehouse deputies nodding cleanly over Bates's crisp ink", "hearing": "Calloway collecting copies for Suite 302", "touch_and_kinesthetics": "Relaxing shoulders after three sleepless nights", "smell": "Fresh ink and pine cleaner", "taste": "Mint water"},
                    "triggered_memories": ["Beat 160 Union Station hearing Gallagher say six governors was the only narrow seam"],
                    "emotions": {"surface_emotion": "steady dignified relief", "hidden_underlying_emotion": "braced awareness that Washington Appropriations will not fold peacefully"},
                    "needs": ["Transmit the signed certification to Washington and Geneva by 2:20 PM"],
                    "intentions": "Stand by for the 2:20 PM signing and dial Gallagher, Hofstetter, and Amherst immediately.",
                    "internal_monologue": "We have six states. Now watch what Senate Appropriations does when that fax lands on Capitol Hill.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce provost stewardship fighting for every remaining Amherst doctoral student without taking corporate gags.",
                    "whole_life_pressure": "Sunday afternoon Zoom with three state higher-ed chancellors finalizing open-data bridge grants.",
                    "sensory_perceptions": {"sight": "Six university presidents' digital seals locking onto the Open-Benchmark Public Charter", "hearing": "Richard Halstead confirming four state open-data bridge lines just cleared", "touch_and_kinesthetics": "Warm porcelain teacup", "smell": "Library wood and snow", "taste": "Earl Grey"},
                    "triggered_memories": ["Beat 151 watching $900k vanish at noon Sunday"],
                    "emotions": {"surface_emotion": "determined bittersweet resolve", "hidden_underlying_emotion": "real sorrow that two fellows still must defer to Autumn 2027 despite every cut"},
                    "needs": ["Publish the Six-University Charter simultaneously with the Six-Governor Certification at 2:20 PM"],
                    "intentions": "Dial Providence at 2:20 PM to report both the four newly bridged fellows and the two genuine Autumn 2027 deferrals honestly.",
                    "internal_monologue": "Six bridged from campus cuts, four bridged from state open-data grants, and two real students still deferred to autumn with stipends. No magic windfalls, and still zero signatures sold.",
                    "offscreen_activity": "Finalizes the Six-University Open-Benchmark Public Charter with Richard Halstead and secures four state open-data fellowship bridges while confronting two unavoidable Autumn 2027 deferrals.",
                },
            ],
        },
        "screenplay_beat": {"script": s169},
        "player_handoff": {
            "active_dilemma": "Gordon Bates drafted Section One in New Hampshire's own sovereign ink, sending the Six-Governor Certification upstairs for final signing at 2:00 PM.",
            "prompt": "Advance to 2:20 PM in Providence as all six signatures dry, Ellen McGrath resolves Connecticut's docket, Amherst reports its real fellowship cost, and Owen Gallagher calls with Washington's latest Appropriations barricade.",
        },
    }))

    # =========================================================================
    # BEAT 170: Sun Feb 07, 2027 - 2:20 PM | Providence Public Annex | "Six Signatures"
    # Six-Governor Signing + Expiration of trg_hartford_parity_audit_clause + Real Amherst Cost + Senate Rule XVI Wall!
    # =========================================================================
    p170 = (
        "Advancing three hours and fifty minutes to 2:20 PM Sunday inside the sunlit Providence public annex as "
        "photographers pack out of the upper chamber after all six New England governors formally execute and "
        "transmit the Joint Federal-State LIHEAP Parity Certification to the United States Senate Clerk and Geneva, "
        "I remain quietly behind the public gallery rail beside my self-paid commuter stub and intact October 2028 "
        "Bern censure order. Watching Commissioner Ellen McGrath close Connecticut's docket cleanly, Commissioner "
        "Diane Calloway confirm Beacon Hill's exact unfreeze terms, and Provost Ostrowski deliver Amherst's honest "
        "fellowship tally, I freeze the instant Owen Gallagher's urgent voice hits speaker from Capitol Hill."
    )
    s170 = "\n".join([
        "INT. PROVIDENCE REGIONAL GOVERNORS' SUMMIT ANNEX - AFTERNOON",
        "",
        "Six state seals gleam fresh on the transmitted Federal-State LIHEAP Parity Certification spread across oak. Ellen McGrath caps her silver pen cleanly as Provost Ostrowski and Owen Gallagher connect live across the speakerphone while Konrad stays behind the gallery rail. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_six_governor_parity_cert",
            magnitude=100,
            changes={
                "ownership_possession": "six_new_england_governors_transmitted_to_us_senate_clerk_and_geneva",
                "spatial_location": "providence_summit_oak_table_and_senate_electronic_docket",
                "functional_or_digital_state": "signed_unanimously_by_ma_vt_ct_nh_me_ri_with_concord_state_sovereignty_clause_and_dorchester_79_5_benchmark",
            },
            cause="All six New England governors execute and transmit the Federal-State LIHEAP Parity Certification to Washington and Geneva",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hartford_parity_audit_clause",
            trigger_id="trg_hartford_parity_audit_clause",
            targets=["npc_ellen_mcgrath"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "fulfilled_publicly_upon_connecticut_signature_on_six_governor_certification",
            },
            cause="Ellen McGrath fulfills and closes Hartford's parity ledger publicly as Connecticut enters the Six-Governor Certification",
        ),
        "",
        "COMMISSIONER ELLEN MCGRATH",
        "Six sovereign signatures dry and transmitted straight onto both the United States Senate Clerk's desk and Dr. Sabine Hofstetter's Geneva docket. My Hartford ratepayer docket stands closed cleanly on public record, Claire: Schedule B-Two stays dead in Connecticut, and our Governor stands shoulder to shoulder with Massachusetts and New Hampshire. Give Appropriations hell tomorrow.",
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "And Beacon Hill just confirmed its exact pledge, Claire: Massachusetts's Governor stands publicly behind all six signatures today, AND he lifts the freeze on all three pending Audit Board expansions the exact hour Section Nine-Fourteen is stripped off the Senate floor. Not one minute earlier, because forty-eight million dollars in winter heat is still sitting inside Appropriations' gun until Wednesday.",
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "Simultaneously from Amherst, Claire and Dr. Lindholm: all six New England university presidents just published our Six-University Open-Benchmark Public Charter straight onto Washington and Brussels wires. Better still, three statehouses just matched state open-data consortium grants bridging FOUR more of our six remaining unfunded doctoral fellows! I will not invent a fairy tale: two real doctoral students still face unavoidable deferral to Autumn 2027 on partial bridge stipends because nine hundred thousand dollars does not grow back overnight. Yet six universities stood unbroken in daylight. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_six_university_charter",
            magnitude=75,
            changes={
                "ownership_possession": "six_new_england_university_presidents_published_openly",
                "spatial_location": "amherst_consortium_and_washington_brussels_dockets",
                "functional_or_digital_state": "six_universities_certify_open_benchmarks_bridging_10_of_12_fellows_while_2_remain_genuinely_deferred_to_autumn_2027",
            },
            cause="Ostrowski and Halstead publish the Six-University Charter while honoring real budget pain (2 fellows deferred to Autumn 2027)",
        ),
        "",
        "OWEN GALLAGHER (OVER SPEAKER)",
        "Superb work, New England, truly historic, and now drop your celebration mugs because Senate Appropriations leadership just hit back hard! Six governors plus six university presidents just flipped four bipartisan senators onto our whip sheet: we jumped from fifty-one straight to FIFTY-FIVE VOTES, five short of sixty! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=50,
            changes={
                "emotional": "grim_nine_votes_short_urgency -> electric_five_votes_short_siege",
                "knowledge_gained": "six_governors_flipped_senate_count_to_55_while_appropriations_locked_floor_amendment_tree",
            },
            cause="Six-governor certification moves Senate whip count to 55 as Appropriations locks the amendment tree",
        ),
        "Here is the brick wall: twenty minutes after your six seals hit the Senate Clerk, Appropriations leadership filled the Senate floor amendment tree to BLOCK any outside Floor Amendment Strike before Wednesday cloture! There is ONLY ONE parliamentary key left on Capitol Hill to crack a filled amendment tree: Subcommittee Chair Senator Kenneth Pritchard personally invoking Senate Regular-Order Rule Sixteen on the floor tomorrow! Catch the first Monday morning train south, everyone; we intercept Kenneth Pritchard in Dirksen Atrium at ten-fifteen AM sharp!",
        "",
        "MIRIAM",
        "Six governors signed, ten of twelve Amherst fellows bridged with two real scars honored cleanly, fifty-five Senate votes locked, and forty-eight hours to put Senate Rule Sixteen into Kenneth Pritchard's hands. Buy your coach stub at the kiosk, Konrad; we go back to Washington at dawn.",
    ])
    beats.append((p170, {
        "turn_metadata": {
            "beat_id": 170,
            "scene_title": "Six Signatures",
            "location_id": "loc_providence_summit_annex",
            "in_world_timestamp": "2027-02-07T14:20:00Z",
            "in_world_day_label": "Sunday, Feb 07, 2027 - 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h 50m from 2027-02-07T10:30:00Z to 2027-02-07T14:20:00Z in Providence.",
            "why_cut_here": "Pays off the Six-Governor Certification cleanly (expiring trg_hartford_parity_audit_clause and honoring real 2-fellow Amherst cost), then slams straight into 'yes, but at a steep cost' as Appropriations fills the Senate floor amendment tree.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher needs Senator Kenneth Pritchard to invoke Senate Rule XVI to crack Appropriations' filled amendment tree before Wed Feb 10 cloture.",
                    "what_if_they_fail": "Even with 55+ senators sympathetic, S. Amdt. 412 never reaches a floor vote and Section 914 passes locked into law.",
                    "why_now": "68 hours to Wed Feb 10 Senate Cloture and Appropriations filled the floor amendment tree twenty minutes ago.",
                },
                "value_charge_flip": "momentum: six_governor_breakthrough -> blocked_by_filled_amendment_tree",
                "active_opposition_and_clock": "Senate Appropriations filling the floor amendment tree ahead of Wed Feb 10 cloture plus 2 Amherst fellows genuinely deferred to Autumn 2027.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning all six governors moved the Senate to 55 votes, yet Appropriations leadership used cold parliamentary machinery (filling the amendment tree) to prevent any floor vote unless Chairman Pritchard breaks Senate club comity.",
            "pressure_and_dilemma": "Massachusetts's 3 expansions remain frozen until Section 914 is physically stripped, 2 Amherst fellows stay deferred, and cracking the amendment tree requires pushing Pritchard into a direct public confrontation with his Appropriations peers.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire transmits the Six-Governor Parity Certification straight onto Washington and Geneva public ledgers.",
                },
                {
                    "trigger_id": "trg_hartford_parity_audit_clause",
                    "status": "expired_explicitly",
                    "targets": ["npc_ellen_mcgrath"],
                    "interaction_or_collision": "Explicitly fulfilled and expired on public record upon Connecticut's formal signature on the Six-Governor Certification.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Receives both the Six-Governor Certification and Six-University Charter directly onto Geneva's Brussels docket.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Still blocked by Appropriations' filled amendment tree until Pritchard invokes Rule XVI tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": ["All 6 New England governors signed and transmitted Parity Certification", "Senate count jumped to 55 (5 short of 60)", "Appropriations filled the amendment tree requiring Chairman Pritchard to invoke Rule XVI"],
                    "falsely_believes": ["Pritchard will agree quickly once he sees all six governors' seals"],
                    "hides": ["Sharp tension knowing Appropriations' Chair is Pritchard's twenty-year Senate friend holding Pritchard's spring broadband bill"],
                    "must_not_know": ["That K Street is already cutting rural sub-zero TV ads targeting two undecided Midwest swing senators"],
                    "nested_tom": ["Gallagher believes Appropriations' panic filling the tree proves they are terrified of losing on the floor"],
                },
                "npc_ellen_mcgrath": {
                    "knows": ["Connecticut formally signed the Six-Governor Parity Certification", "Hartford's docket is closed cleanly with Schedule B-Two rejected"],
                    "falsely_believes": ["Her direct role in this winter's fight is finished now that Washington holds six state seals"],
                    "hides": ["Genuine gruff pride standing shoulder to shoulder with Claire Hargrove and Gordon Bates"],
                    "must_not_know": ["What Appropriations leadership just did to the amendment tree in Washington (heard on speaker now)"],
                    "nested_tom": ["McGrath believes Gordon Bates's Concord Clause gives Midwest conservatives perfect cover on the Senate floor"],
                },
            },
            "cause_and_effect": "Beat 169 Concord Clause -> Because all six governors signed and six universities published their open charter -> Senate votes jump to 55 and trg_hartford_parity_audit_clause expires cleanly, forcing Appropriations to fill the floor amendment tree so Monday's showdown hinges on Senator Kenneth Pritchard invoking Rule XVI.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "obvious_cliche_reaction": "Celebrates that all twelve doctoral fellowships were magically saved 100%.",
                    "original_chosen_reaction": "Reports four more fellows bridged by state open-data grants while squarely owning that two students still face unavoidable Autumn 2027 deferral on partial bridge stipends.",
                    "new_light_reframe": "Maintains prestige-drama honesty: real institutional fights leave real scars.",
                    "voice_fingerprint_check": "Unvarnished provost fiscal candor ('nine hundred thousand dollars does not grow back overnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Already calculating the exact Senate institutional pride lever inside Chairman Kenneth Pritchard while honoring Bern's unpaid rail completely.",
                    "whole_life_pressure": "Booking another self-paid Monday dawn Amtrak coach ticket back to Washington.",
                    "sensory_perceptions": {"sight": "Six wet embossed state seals gleaming on parchment", "hearing": "Gallagher's urgent voice warning Appropriations filled the tree", "touch_and_kinesthetics": "Self-paid rail ticket tucked beside his Bern slip", "smell": "Cold granite and damp wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 158 watching Senator Pritchard gavel Section 408 dead with clear committee pride"],
                    "emotions": {"surface_emotion": "austere clear focus", "hidden_underlying_emotion": "quiet respect seeing Ostrowski own the two deferred students without spin"},
                    "needs": ["Reach Washington cleanly Monday morning for the 10:15 AM Dirksen atrium intercept with Pritchard"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant surging straight back toward Washington as Beacon Hill ties unfreezing the three expansions strictly to stripping Section 914.",
                    "whole_life_pressure": "Three Boston expansions still locked until Wednesday's roll call.",
                    "sensory_perceptions": {"sight": "Six governors' signatures resting right next to Calloway's unfreeze memo", "hearing": "Gallagher calling for Monday 10:15 AM in Dirksen Atrium", "touch_and_kinesthetics": "Heavy binder lifted smoothly into satchel", "smell": "Fresh wax seal and ink", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 159 standing in Dirksen's marble corridor hearing about the $48M LIHEAP hostage"],
                    "emotions": {"surface_emotion": "razor unsentimental command", "hidden_underlying_emotion": "fierce adrenaline realizing 55 votes puts 60 within real reach"},
                    "needs": ["Get Pritchard to invoke Senate Rule XVI tomorrow morning"],
                    "intentions": "Take the dawn Acela south with Rachel, Nora, Miriam, and Konrad (self-paid) for 10:15 AM Dirksen Atrium.",
                    "internal_monologue": "Fifty-five votes, and Appropriations panicked enough to lock the amendment tree. We put all six seals onto Ken Pritchard's desk at ten-fifteen tomorrow.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded in both the victory of six states and the real cost borne by Amherst's two deferred fellows.",
                    "whole_life_pressure": "Five straight days living out of one battered overnight canvas bag.",
                    "sensory_perceptions": {"sight": "Ellen McGrath shaking Gordon Bates's hand across oak", "hearing": "Ostrowski's sober Amherst update", "touch_and_kinesthetics": "Beat 16's creased card resting inside her coat pocket", "smell": "Winter sun on granite", "taste": "Clean air"},
                    "triggered_memories": ["Beat 58 AARC hearing and Beat 158 Senate oath"],
                    "emotions": {"surface_emotion": "steady luminous grit", "hidden_underlying_emotion": "deep pride that nobody cut a single corner to win six governors"},
                    "needs": ["Stand beside Claire and Gallagher in Washington tomorrow morning"],
                    "intentions": "Ride back to Washington at dawn ready for the final forty-eight-hour sprint.",
                    "internal_monologue": "Ten of twelve bridged, two still carrying real scars into autumn, six governors standing together, and Appropriations locking the door. Back to Capitol Hill at dawn.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Stung Senate committee-chair pride wrestling with twenty years of club loyalty to the Appropriations Chairman.",
                    "whole_life_pressure": "His flagship rural broadband modernization bill sits waiting in Appropriations' spring calendar.",
                    "sensory_perceptions": {"sight": "All six New England governors' seals printed on his Sunday Capitol Hill briefing sheet", "hearing": "Appropriations Chairman leaving a warm, pointed Sunday voicemail urging floor comity", "touch_and_kinesthetics": "Trim steel-rimmed glasses folded beside legal pad", "smell": "Wood polish and Sunday rain", "taste": "Dry scotch"},
                    "triggered_memories": ["Beat 158 tabling Section 408 cleanly after Vermeer admitted 11.4% under oath"],
                    "emotions": {"surface_emotion": "guarded senatorial reserve", "hidden_underlying_emotion": "growing irritation at Appropriations treating his subcommittee gavel like decoration"},
                    "needs": ["Decide Monday morning whether invoking Rule XVI is worth burning twenty years of Appropriations comity"],
                    "intentions": "Hear Owen Gallagher out briefly in Dirksen Atrium at 10:15 AM without promising a floor war.",
                    "internal_monologue": "All six governors including New Hampshire, and Appropriations filled the tree to bury my own Room 253 record. If I pull Rule Sixteen tomorrow, I bleed on broadband all spring.",
                    "offscreen_activity": "Reviews the Six-Governor Parity Certification alongside a cautionary voicemail from the Senate Appropriations Chairman ahead of Monday's 10:15 AM Dirksen session.",
                },
            ],
        },
        "screenplay_beat": {"script": s170},
        "player_handoff": {
            "active_dilemma": "Six New England governors signed and moved the Senate whip count to 55 (5 shy of 60), yet Appropriations filled the floor amendment tree; only Subcommittee Chair Senator Kenneth Pritchard invoking Senate Rule XVI tomorrow at 10:15 AM can force a floor vote.",
            "prompt": "Take your self-paid Monday morning train back to Washington D.C. for the 10:15 AM Dirksen Atrium intercept with Senator Kenneth Pritchard and Owen Gallagher.",
        },
    }))

    # =========================================================================
    # BEAT 171: Mon Feb 08, 2027 - 10:15 AM | Dirksen Senate Atrium, D.C. | "Rule Sixteen"
    # LIVE RE-IGNITION (trg_senate_preemption_record_test: suppressed -> active) + PLANT TRIGGER #2 (trg_senate_floor_jurisdiction_oath)
    # =========================================================================
    p171 = (
        "Advancing nineteen hours and fifty-five minutes back south to Washington D.C. at 10:15 AM Monday, February "
        "eighth inside the sunlit marble atrium of the Dirksen Senate Office Building with forty-eight hours left "
        "before Wednesday cloture, I stand six full feet back beside the public stone rail with my self-paid Amtrak "
        "coach stub and intact October 2028 Bern censure slip clearly visible so not one syllable of floor-staff "
        "consulting crosses my lips. Watching Owen Gallagher intercept Senator Kenneth Pritchard beside Claire "
        "Hargrove, Miriam, Nora, and Rachel with all six governors' seals and Hartford's rejected Schedule B-Two "
        "ledger while Pritchard hesitates over burning twenty years of Appropriations comity and his spring broadband "
        "bill, I wait until Pritchard glances six feet over recognizing me from Room Two-Fifty-Three's gallery and "
        "speak one plain, unpaid scholar's sentence recalling our Season One public-record standard: observing that "
        "if a committee chairman lets an unvetted Appropriations rider erase his own sworn Room Two-Fifty-Three "
        "record over an eleven-point-four-percent private vendor fee, no witness on Capitol Hill will ever take a "
        "Commerce gavel seriously again."
    )
    s171 = "\n".join([
        "INT. DIRKSEN SENATE OFFICE BUILDING ATRIUM - MORNING",
        "",
        "Cold February sunlight falls across pale marble columns. Senator Kenneth Pritchard halts beside the elevators gripping his leather folio as Owen Gallagher lays the Six-Governor Parity Certification directly atop Vermeer's sworn Room 253 transcript while Konrad stands six full feet back beside the public balustrade. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_dirksen_atrium",
            magnitude=25,
            changes={
                "lighting": "bright_monday_winter_sun_across_dirksen_marble_atrium",
                "atmosphere": "high_tension_senate_regular_order_showdown_48h_before_cloture",
                "access_security": "open_public_senate_atrium_konrad_six_feet_back_by_rail",
            },
            cause="Coalition intercepts Chairman Kenneth Pritchard 48 hours before Wed Feb 10 Senate Cloture",
        ),
        "",
        "SENATOR KENNETH PRITCHARD",
        "Walk fast, Owen, because Appropriations' Chairman already cornered me in the cloakroom for twenty minutes. Yes, I read all six New England governors' seals, including New Hampshire's Concord Clause, and yes, I am furious Appropriations filled the floor amendment tree without calling my desk. Now hear real Senate math: if I rise on this floor and invoke Rule Sixteen regular-order jurisdiction against my own party's Appropriations chair over a must-pass winter energy omnibus, my rural broadband bill dies in committee until 2029! Give me one reason to light twenty years of Senate comity on fire when we are still five votes short of sixty!",
        "",
        "OWEN GALLAGHER",
        "Because Section Nine-Fourteen did NOT just roll Massachusetts, Senator; it rolled YOUR sworn gavel! Read Ellen McGrath's Saturday Hartford docket right beside Schedule C-four: after Thomas Vermeer swore under eighteen U.S.C. one-thousand-one in your hearing room that Adaptive priced eleven-point-four percent deferred fees, he drove straight to Connecticut and tried to hide an eleven-point-one-percent surcharge inside general winter base rates without a rate case! Six sovereign governors just broke Appropriations' bypass shield cleanly, and my evidentiary record is live again if you open the floor! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "activation_status": "suppressed -> active",
                "intensity_level": "reignited_by_six_governor_parity_and_hartford_schedule_b2_proof",
            },
            cause="Six-Governor Parity Certification and Hartford Schedule B-Two break Appropriations' omnibus cover, re-igniting Gallagher's evidentiary trigger for the Senate floor",
        ),
        "",
        "CLAIRE HARGROVE",
        "And six New England university presidents just signed our open-benchmark charter publicly, Senator, even after carrying real fellowship cuts in Amherst. Nobody on State Street or in Concord is asking you to become an activist; we are asking you to let sixty senators see the sworn record your own subcommittee built!",
        "",
        "Pritchard freezes half a step toward the elevator, glancing six feet across the marble to Konrad's quiet unpaid warning about what happens when an unvetted rider erases a chairman's sworn gavel. Pritchard's jaw sets cleanly into flinty institutional pride. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_floor_jurisdiction_oath",
            trigger_id="trg_senate_floor_jurisdiction_oath",
            targets=["npc_kenneth_pritchard"],
            magnitude=75,
            changes={
                "name": "The Regular-Order Floor Rule",
                "activation_status": "active",
                "targets": ["npc_kenneth_pritchard"],
                "condition": "Whenever Senate Appropriations leadership or K Street whips push Section 914 through the Winter Energy Omnibus bypassing Commerce Subcommittee's sworn Room 253 record while six sovereign New England governors certify zero-friction LIHEAP parity, Senator Kenneth Pritchard's institutional Senate committee-chair pride compels him to co-sponsor Owen Gallagher's bipartisan Floor Amendment Strike with three Appropriations-skeptic Western/Midwest senators and read Thomas Vermeer's sworn 11.4% Schedule C-four admission onto the Senate floor record before cloture closes.",
                "exceptions": [
                    "Suspended if Appropriations leadership formally strips Section 914 voluntarily via a Manager's Amendment before the cloture motion ripens",
                    "Strictly barred from naming, compensating, or granting Konrad Lindner floor staff access or Swiss censure relief prior to October 2028",
                ],
                "hard_invariants": [
                    "Senator Kenneth Pritchard remains an unsentimental, fiscally conservative institutionalist who defends committee jurisdiction and state federalism, never becoming a partisan crusader",
                    "Cannot be dissolved until Section 914 is either stripped by Floor Amendment Strike or Manager's Amendment or reaches final roll-call cloture on Wednesday, February 10",
                ],
                "intensity_driver": "appropriations_filled_tree_erasing_sworn_room_253_gavel",
                "cooldown_or_timer_hours": 48.0,
            },
            cause="Konrad's unpaid gallery-rail observation hooks Pritchard's twenty-year Senate committee-chair pride into invoking Rule XVI",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_kenneth_pritchard",
            magnitude=75,
            changes={
                "location": "dirksen_atrium",
                "emotional": "sharp_displeased_scrutiny -> flinty_regular_order_command",
                "social_relational": "commits_to_invoking_senate_rule_16_and_filing_bipartisan_s_amdt_412_by_5pm",
            },
            cause="Pritchard decides his sworn Commerce gavel and six sovereign governors outweigh Appropriations cloakroom pressure",
        ),
        "",
        "SENATOR KENNETH PRITCHARD",
        "Stay cleanly behind that public rail, Mr. Lindner, and keep your Swiss order intact, because nobody on K Street is touching my floor brief over a European citation. You are dead right about one thing, though: if I sit in my office letting an unvetted Appropriations rider erase my sworn Room Two-Fifty-Three gavel over an eleven-point-four-percent vendor fee, I might as well hand my subcommittee keys back tomorrow.",
        "Owen, pull the Parliamentarian right now and get three Western federalism co-sponsors on the line. At five o'clock today I invoke Senate Rule Sixteen regular-order jurisdiction and file bipartisan Floor Amendment Strike S-Amendment Four-Twelve stripping Section Nine-Fourteen clean out of the omnibus! Now go find me FIVE more Senate votes before Wednesday, because fifty-five still loses on the floor!",
    ])
    beats.append((p171, {
        "turn_metadata": {
            "beat_id": 171,
            "scene_title": "Rule Sixteen",
            "location_id": "loc_dirksen_atrium",
            "in_world_timestamp": "2027-02-08T10:15:00Z",
            "in_world_day_label": "Monday, Feb 08, 2027 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 55 minutes",
            "calendar_check": "Advances monotonically +19h 55m from 2027-02-07T14:20:00Z (Providence) to 2027-02-08T10:15:00Z (Dirksen Atrium, D.C.).",
            "why_cut_here": "Re-ignites Gallagher's suppressed trg_senate_preemption_record_test AND plants Chunk 13's second intricate trigger (trg_senate_floor_jurisdiction_oath) on Chairman Pritchard, opening the Senate floor while leaving a brutal 5-vote shortfall.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher and Claire want Pritchard to invoke Senate Rule XVI to crack Appropriations' filled amendment tree; Pritchard weighs 20 years of comity and his broadband bill.",
                    "what_if_they_fail": "S. Amdt. 412 is never filed and Section 914 becomes federal law Wednesday.",
                    "why_now": "48 hours before Wed Feb 10 Senate Cloture and right before the Monday floor window closes.",
                },
                "value_charge_flip": "senate_floor_access: locked_tree -> cracked_open_by_rule_16",
                "active_opposition_and_clock": "Appropriations retaliation against Pritchard's broadband bill plus 5 missing Senate votes (55/60) with 48 hours to cloture.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Pritchard genuinely risks his flagship rural broadband legislation by defying his Appropriations peers, yet letting an unvetted rider erase his sworn Room 253 gavel violates his deepest Senate institutional oath.",
            "pressure_and_dilemma": "Even with Rule XVI opening the floor for S. Amdt. 412 at 5:00 PM, 55 votes still loses on Wednesday unless they flip five skeptical Midwestern/Western senators in 48 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire brings six governors' seals and Amherst's six-university charter onto Capitol Hill.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter prepares her Monday Brussels whip check once Pritchard's Rule XVI filing hits the wire.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "RE-IGNITES from suppressed to active as six governors plus Hartford Schedule B-Two break Appropriations' omnibus cover, colliding straight into Pritchard's Rule XVI commitment.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "firing",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Newly planted 48h Senate regular-order trigger; commits Pritchard to filing bipartisan S. Amdt. 412 by 5:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth_pritchard": {
                    "knows": ["All 6 New England governors signed with Concord's federalism clause", "Vermeer hid an 11.1% pass-through in Hartford after swearing 11.4% in Room 253", "Invoking Rule XVI threatens his spring broadband bill"],
                    "falsely_believes": ["Filing S. Amdt. 412 with three Western co-sponsors will pull the final five votes quickly"],
                    "hides": ["Genuine sting knowing Appropriations' Chair will punish him in committee this spring"],
                    "must_not_know": ["That K Street is launching a rural sub-zero TV blitz tonight in two undecided Midwest swing states"],
                    "nested_tom": ["Pritchard believes Gallagher handed him the cleanest regular-order defense in a decade"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Pritchard just committed to Rule XVI and S. Amdt. 412 at 5:00 PM", "His evidentiary trigger is live again on the Senate floor"],
                    "falsely_believes": ["Three Western co-sponsors plus six governors might carry them straight to 60 by evening"],
                    "hides": ["Electric vindication watching his Chairman reclaim his gavel"],
                    "must_not_know": ["That Brussels is tightening to a 7-7 tie with Vermeer landing in Belgium tonight"],
                    "nested_tom": ["Gallagher believes Konrad's single unpaid sentence from six feet back hit the exact Senate pride nerve nobody on staff dared touch"],
                },
            },
            "cause_and_effect": "Beat 170 Appropriations filling the amendment tree -> Because six governors' seals re-ignited Gallagher's trg_senate_preemption_record_test and Konrad's unpaid gallery observation planted trg_senate_floor_jurisdiction_oath on Pritchard -> Pritchard commits to invoking Rule XVI and filing bipartisan S. Amdt. 412 at 5:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "obvious_cliche_reaction": "Gives a passionate partisan speech about protecting poor renters.",
                    "original_chosen_reaction": "Names the exact cost to his rural broadband bill, checks Konrad's compliance wall coldly, and invokes Rule XVI purely out of Senate regular-order institutional pride and state federalism.",
                    "new_light_reframe": "Feels authentically like a senior U.S. Senate committee chairman in prestige drama.",
                    "voice_fingerprint_check": "Crisp Capitol Hill procedural language ('cloakroom', 'Parliamentarian', 'Rule Sixteen', 'broadband bill').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Surgical recognition of institutional honor while keeping six full feet of marble and his October 2028 Bern rail spotless.",
                    "whole_life_pressure": "Morning Amtrak coach stub tucked inside breast pocket beside Bern's slip.",
                    "sensory_perceptions": {"sight": "Pritchard's hand stopping on the elevator frame and turning back across bright marble", "hearing": "Gallagher calling out for the Senate Parliamentarian", "touch_and_kinesthetics": "Cold marble balustrade under ungloved palm", "smell": "Floor polish and wet winter wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 55/58 institutional record integrity in Vermont and Beat 154 Dirksen courtyard six-foot wall"],
                    "emotions": {"surface_emotion": "composed lucid restraint", "hidden_underlying_emotion": "respect for a conservative chairman willing to pay a real broadband price for his gavel"},
                    "needs": ["Wait for the 5:00 PM S. Amdt. 412 filing and whip count"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_floor_jurisdiction_oath locked cleanly into his twenty-year defense of Senate committee jurisdiction.",
                    "whole_life_pressure": "Appropriations Chair scheduled to pass him at the 12:30 PM caucus lunch.",
                    "sensory_perceptions": {"sight": "Six embossed statehouse seals atop Vermeer's sworn Room 253 page", "hearing": "Konrad's quiet, unvarnished sentence echoing cleanly off Dirksen marble", "touch_and_kinesthetics": "Heavy leather folio tucked tight under forearm", "smell": "Fresh newsprint and winter air", "taste": "Black coffee"},
                    "triggered_memories": ["Twenty years watching Appropriations riders gut subcommittee hearings when chairs stayed silent"],
                    "emotions": {"surface_emotion": "clipped senatorial steel", "hidden_underlying_emotion": "grim resolve accepting spring retaliation on broadband to defend his gavel"},
                    "needs": ["File S. Amdt. 412 cleanly under Rule XVI by 5:00 PM with three Western federalism co-sponsors"],
                    "intentions": "Lock the Parliamentarian ruling and brief Gallagher for the 5:30 PM whip tally.",
                    "internal_monologue": "That European sitting six feet back hit the dead center of the target. Lose broadband for two years, fine; let Appropriations turn my sworn gavel into wallpaper, never.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test re-ignited at full strength now that Appropriations' bypass cover just cracked.",
                    "whole_life_pressure": "Six hours to get S. Amdt. 412 past the Parliamentarian and whip five final votes.",
                    "sensory_perceptions": {"sight": "Pritchard pivoting crisply back toward the floor tunnel", "hearing": "His own pulse rushing into floor-fight gear", "touch_and_kinesthetics": "Thick exhibit binder gripped hard", "smell": "Capitol marble and espresso", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 154 Dirksen courtyard swearing he would put arithmetic on the Senate floor"],
                    "emotions": {"surface_emotion": "focused Hill battle energy", "hidden_underlying_emotion": "fierce gratitude that his boss refused to fold"},
                    "needs": ["File S. Amdt. 412 by 5:00 PM and report the updated whip tally at 5:30 PM"],
                    "intentions": "Run straight to the Parliamentarian's suite with Chairman Pritchard.",
                    "internal_monologue": "We are back on the Senate floor. Now let us see how many Midwest and Western offices flip when Ken Pritchard drops Rule Sixteen at five o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule driving an intense Monday diplomatic sprint inside Brussels.",
                    "whole_life_pressure": "Working out of a cramped Swiss mission suite in Brussels as Thomas Vermeer touches down at Zaventem Airport.",
                    "sensory_perceptions": {"sight": "Updated EU Council tally board flipping from 11-4 to a 7-7 knife-edge deadlock", "hearing": "Belgian Federal Trade Minister's aide requesting an urgent evening meeting with Adaptive Civic Systems", "touch_and_kinesthetics": "Diplomatic portfolio worn soft at corners", "smell": "Cold Brussels rain and black coffee", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 150 pulling Antwerp's notarized statutory heating-surcharge ledger"],
                    "emotions": {"surface_emotion": "flint European discipline", "hidden_underlying_emotion": "razor alarm seeing Belgium's Trade Minister hold the sole tie-breaking vote"},
                    "needs": ["Dial Washington at 5:30 PM Eastern to link Brussels's 7-7 tie directly to S. Amdt. 412"],
                    "intentions": "Hold her seven European ministries together while countering Vermeer's arrival in Brussels tonight.",
                    "internal_monologue": "Six American governors and six universities swung four European ministries back overnight: seven to seven, with Belgium's Trade Minister sitting dead center while Thomas Vermeer lands at Zaventem tonight.",
                    "offscreen_activity": "Swings four European delegations in Brussels using the Six-Governor Certification and Six-University Charter, narrowing the Feb 12 council vote to a razor-thin 7-7 tie.",
                },
            ],
        },
        "screenplay_beat": {"script": s171},
        "player_handoff": {
            "active_dilemma": "Owen Gallagher's evidentiary trigger re-ignited and Chairman Pritchard committed to invoking Senate Rule XVI to file bipartisan Floor Amendment Strike S. Amdt. 412 by 5:00 PM, yet they still need five more Senate votes.",
            "prompt": "Meet Owen Gallagher at 5:30 PM Monday in the Capitol Hill public coffeehouse for the post-filing Senate whip count and Dr. Sabine Hofstetter's urgent Brussels report.",
        },
    }))

    # =========================================================================
    # BEAT 172: Mon Feb 08, 2027 - 5:30 PM | Capitol Hill Public Coffeehouse | "Fifty-Eight and Brussels Bleeding"
    # =========================================================================
    p172 = (
        "Advancing seven hours and fifteen minutes into rainy Washington dusk at 5:30 PM Monday inside the Capitol Hill "
        "public coffeehouse two blocks from Dirksen, I take my familiar window table cleanly two tables away beside my "
        "intact October 2028 Bern censure slip and printed monograph preprint while Claire Hargrove, Miriam, Dr. Nora "
        "Lindholm, and Dr. Rachel Solis wait for Owen Gallagher straight off the Senate floor after Chairman Pritchard "
        "invoked Rule Sixteen and filed S-Amendment Four-Twelve. Listening steadily as Gallagher lays down his exact "
        "fifty-eight-vote tally right as Dr. Sabine Hofstetter dials in urgently from Brussels at eleven-thirty PM "
        "European time, I watch two synchronized counter-strikes tighten both continents down to a two-vote razor edge."
    )
    s172 = "\n".join([
        "INT. CAPITOL HILL PUBLIC COFFEEHOUSE - EARLY EVENING",
        "",
        "Cold rain blurs Capitol lights past steamed glass. Owen Gallagher drops a rain-spotted whip sheet onto the oak table beside Claire Hargrove as Dr. Sabine Hofstetter's crisp voice clicks live from Brussels while Konrad sits cleanly two tables back. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_s_amdt_412_filing",
            magnitude=75,
            changes={
                "ownership_possession": "npc_kenneth_pritchard_and_npc_owen_gallagher_filed_on_us_senate_floor",
                "spatial_location": "us_senate_floor_calendar_and_capitol_hill_coffeehouse",
                "functional_or_digital_state": "rule_16_bipartisan_floor_amendment_strike_s_amdt_412_holding_58_confirmed_votes_2_short_of_60",
            },
            cause="Pritchard invokes Rule XVI and files S. Amdt. 412, moving the bipartisan floor count to 58 (2 short of 60)",
        ),
        "",
        "OWEN GALLAGHER",
        "Chairman Pritchard invoked Senate Rule Sixteen at four-fifty-five sharp, cracked Appropriations' filled amendment tree wide open, and put bipartisan Floor Amendment Strike S-Amendment Four-Twelve straight onto the Wednesday calendar. Three Western fiscal conservatives co-sponsored off New Hampshire's Concord Clause! That moved us from fifty-five to FIFTY-EIGHT CONFIRMED VOTES, two votes short of sixty!",
        "Before anyone smiles, read the ugly half hitting my phone right now: thirty minutes after Pritchard filed, K Street utility alliances launched an overnight targeted media blitz across two undecided Midwestern rural states! Their exact attack line: 'Boston's seventy-nine-point-five percent urban Dorchester charter works in dense brick apartments, NOT in minus-twenty rural Midwestern winter grids where federal stability buffers save lives!' Both undecided Midwestern senators just froze their commitments cold!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Add Brussels's exact midnight count right beside Washington's fifty-eight, everyone, because both oceans just locked onto one single hinge! Your Six-Governor Parity Certification and Amherst's Six-University Charter flipped four European ministries back into my column today, collapsing The Hague's eleven-to-four lead straight into a SEVEN-TO-SEVEN COUNCIL DEADLOCK ahead of Friday, February twelfth! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "location": "brussels_swiss_mission",
                "emotional": "stark_eleven_to_four_siege -> razor_seven_to_seven_knife_edge",
                "knowledge_gained": "brussels_council_deadlocked_7_to_7_with_belgian_trade_minister_undecided_as_vermeer_arrives",
            },
            cause="Six-governor and six-university filings flip four EU ministries to a 7-7 deadlock as Vermeer lands in Brussels",
        ),
        "The sole deciding abstention on Friday is Belgium's own Federal Trade Minister, whose office sits forty minutes from Antwerp, AND Thomas Vermeer just landed at Brussels airport two hours ago to brief him in person tomorrow morning! If Washington loses S-Amendment Four-Twelve at fifty-eight votes on Wednesday, Belgium breaks the tie against me on Friday and strips Geneva's binding procurement veto permanently!",
        "",
        "NORA",
        "Fifty-eight votes in Washington with K Street claiming open zero-friction exits fail in sub-zero rural grids, and a seven-to-seven tie in Brussels waiting on Wednesday's Senate roll call?! Wait a second, Miriam! Look at what K Street just dared us to prove in two rural Midwestern states!",
        "",
        "MIRIAM",
        "Minus-twenty rural winter grids? They actually forgot where Beat One's seventy-nine-percent baseline came from, Owen! Stowe, Vermont is NOT dense brick Boston apartments; it is rural mountain roads that hit MINUS EIGHTEEN DEGREES FAHRENHEIT during January's cold snap! Call Prof. Gert in Montpelier right now, Rachel: if Vermont's public municipal utility ledger verifies Stowe's January 2027 minus-eighteen retention beside Dorchester's urban seventy-nine-point-five percent, K Street's entire Midwestern rural attack dies before breakfast!",
        "",
        "OWEN GALLAGHER",
        "Rural Vermont at minus eighteen degrees paired with urban Dorchester under one open SHA-256 checksum?! Bring me verified rural cold-snap numbers by eight o'clock tomorrow morning, Dr. Solis and Ms. Hale, and Chairman Pritchard will walk them straight onto both Midwestern senators' desks before Tuesday's afternoon whip!",
    ])
    beats.append((p172, {
        "turn_metadata": {
            "beat_id": 172,
            "scene_title": "Fifty-Eight and Brussels Bleeding",
            "location_id": "loc_capitol_hill_coffeehouse",
            "in_world_timestamp": "2027-02-08T17:30:00Z",
            "in_world_day_label": "Monday, Feb 08, 2027 - 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances monotonically +7h 15m from 2027-02-08T10:15:00Z to 2027-02-08T17:30:00Z in Washington D.C.",
            "why_cut_here": "Combines the 58-vote surge (2 short of 60) with Brussels tightening to 7-7 (Vermeer landing to lobby Belgium's swing minister) and K Street's smart Midwestern rural-grid attack, cutting right as Miriam recalls Beat 1 & Beat 58's Stowe rural baseline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher and Hofstetter need 2 more Senate votes (58 -> 60) to defeat Section 914 Wednesday and break Brussels's 7-7 tie Friday; K Street froze two rural Midwest senators.",
                    "what_if_they_fail": "S. Amdt. 412 dies at 58-42 Wednesday, MA loses $48M LIHEAP, and Belgium breaks Brussels's tie stripping Hofstetter's veto Friday.",
                    "why_now": "40 hours to Wed Feb 10 cloture and Thomas Vermeer just landed in Brussels to lobby Belgium's Trade Minister.",
                },
                "value_charge_flip": "transatlantic_margin: distant -> razor_edge_58_of_60_and_7_to_7",
                "active_opposition_and_clock": "K Street rural-grid media blitz freezing 2 Midwest senators + Thomas Vermeer lobbying Belgium's tie-breaking minister in Brussels.",
                "someone_behaves_badly": None,
            },
            "core_problem": "K Street found the single sharpest real-world critique of Dorchester's urban 79.5% pilot: arguing urban Boston cannot prove open exits survive minus-twenty rural winter grids.",
            "pressure_and_dilemma": "Everything across both continents now rests on verifying Stowe, Vermont's January 2027 minus-eighteen rural cold-snap utility data overnight in time for Tuesday's Senate whip.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire coordinates with Rachel and Prof. Gert to pair Dorchester urban data with Stowe rural data openly.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Locked at 7-7 in Brussels awaiting Washington's Wednesday outcome to swing Belgium's Trade Minister.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Active on the Senate floor at 58 confirmed votes, demanding hard rural winter numbers by 8:00 AM Tuesday.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "firing",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Fired cleanly at 4:55 PM filing S. Amdt. 412 under Rule XVI; now needs 2 final Midwestern rural votes.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": ["S. Amdt. 412 holds 58 confirmed votes (2 short of 60)", "K Street froze 2 rural Midwest senators arguing Dorchester is urban-only", "Brussels stands 7-7 hinged on Wednesday's Senate floor vote"],
                    "falsely_believes": ["Verifying Stowe's minus-eighteen rural numbers will flip both Midwest senators cleanly tomorrow afternoon"],
                    "hides": ["Bone-deep nerves knowing Appropriations leadership can still pull a Rule XXII acceleration trick"],
                    "must_not_know": ["That Appropriations plans to invoke Rule XXII Cloture Acceleration tomorrow locking the final roll call to 10:00 AM Wednesday"],
                    "nested_tom": ["Gallagher believes Miriam's Stowe recall just handed Pritchard the exact rural proof K Street never saw coming"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Brussels sits 7-7 with Belgium's Trade Minister undecided", "Thomas Vermeer just landed in Brussels", "Washington holds 58 votes on S. Amdt. 412"],
                    "falsely_believes": ["Belgium's Trade Minister will wait patiently until Thursday to announce his lean"],
                    "hides": ["Steel fatigue fighting across a six-hour time difference at 11:30 PM CET"],
                    "must_not_know": ["How fast Appropriations will accelerate Wednesday's cloture gavel"],
                    "nested_tom": ["Hofstetter believes Antwerp's own statutory court proof makes it deeply awkward for Belgium's Trade Minister to side with Vermeer if Washington stands firm"],
                },
            },
            "cause_and_effect": "Beat 171 Pritchard invoking Rule XVI -> Because S. Amdt. 412 pushed votes to 58 and flipped Brussels to 7-7, K Street launched a rural sub-zero media blitz freezing 2 Midwest senators -> Miriam recalls Beat 1/58's Stowe rural Vermont ledger, triggering Prof. Gert and Rachel's overnight minus-eighteen rural cold-snap verification.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Celebrates 58 votes as an inevitable victory.",
                    "original_chosen_reaction": "Treats 58 votes coldly as a loss until 60 is locked, immediately dissecting K Street's urban-vs-rural Midwest ad campaign.",
                    "new_light_reframe": "Shows realistic Senate vote-whipping discipline.",
                    "voice_fingerprint_check": "Fast, unsentimental Hill floor-count precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Full-circle Season 1 resonance hearing Miriam's June Stowe fieldwork become the decisive Senate rural-grid hinge.",
                    "whole_life_pressure": "Rain dampening coat sleeve against the coffeehouse sill.",
                    "sensory_perceptions": {"sight": "Gallagher's rain-spotted whip tally showing 58 beside the humming speakerphone", "hearing": "Miriam naming Stowe's minus-eighteen January cold snap cleanly", "touch_and_kinesthetics": "Closed monograph resting over Bern's censure slip", "smell": "Wet wool and dark espresso", "taste": "Warm black coffee"},
                    "triggered_memories": ["Beat 1 Miriam defending her rural reciprocity fieldwork and Beat 58 AARC testimony"],
                    "emotions": {"surface_emotion": "quiet luminous stillness", "hidden_underlying_emotion": "deep admiration seeing Miriam's uncorrupted Vermont fieldwork decide two continents"},
                    "needs": ["Let Rachel and Gert pull Stowe's public rural ledger cleanly overnight inside Bern's compliance wall"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; instant grounded recall of the rural Vermont towns she actually lived in and listened to.",
                    "whole_life_pressure": "Two Midwest senators' schedules closing Tuesday afternoon.",
                    "sensory_perceptions": {"sight": "Nora's eyes lighting up at the word Stowe", "hearing": "Rain drumming hard on Capitol Hill glass", "touch_and_kinesthetics": "Warm fingers gripping her Stowe binder edge", "smell": "Roasted beans and damp winter air", "taste": "Warm tea"},
                    "triggered_memories": ["Walking snowy Stowe farmhouse porches in January watching neighbors trust plain-language cards"],
                    "emotions": {"surface_emotion": "fierce quiet certainty", "hidden_underlying_emotion": "deep joy that real rural fieldwork still answers Washington lobbyists"},
                    "needs": ["Verify Stowe's January 2027 minus-eighteen utility numbers with Prof. Gert and Rachel by 7:50 AM"],
                    "intentions": "Dial Montpelier immediately and pull Stowe's open January cold-snap municipal return.",
                    "internal_monologue": "K Street thinks rural winters need hidden vendor traps? Wait until those two Midwestern senators see what Stowe held at minus eighteen degrees with plain paper and honesty.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test pushing him past exhaustion straight into the final 40-hour sprint.",
                    "whole_life_pressure": "Has not seen his apartment since 6:00 AM; two Midwest chiefs demanding answers by noon tomorrow.",
                    "sensory_perceptions": {"sight": "Two circled Midwest names on his wet whip sheet", "hearing": "Hofstetter's razor 7-7 Brussels count", "touch_and_kinesthetics": "Crumpled paper coffee cup", "smell": "Rain and burnt roast", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 153 warning Miriam that Washington wouldn't care about a rural dairy co-op — now realizing rural winter math is the exact lockpick"],
                    "emotions": {"surface_emotion": "wired Hill intensity", "hidden_underlying_emotion": "rueful amusement admitting Miriam's rural Vermont data just saved his whole whip sheet"},
                    "needs": ["Certified Stowe rural cold-snap data paired with Dorchester urban data by 8:00 AM Tuesday"],
                    "intentions": "Lock Tuesday morning meetings with both undecided Midwest offices for Chairman Pritchard.",
                    "internal_monologue": "I told Miriam Hale last Monday Washington wouldn't move off a rural Vermont co-op. Turns out a minus-eighteen rural Vermont co-op is the exact key to sixty votes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate archival mobilization pulling Stowe's public January 2027 municipal electric/heating co-op filing.",
                    "whole_life_pressure": "Snowplows roaring past Montpelier's dark municipal reading room after closing hours; clerk letting him stay an extra hour.",
                    "sensory_perceptions": {"sight": "Stowe Electric & Rural Heating Co-op January 2027 cold-snap audit popping up at 79.3% retention at -18F", "hearing": "Miriam and Rachel explaining the Midwest rural blitz over speaker", "touch_and_kinesthetics": "Warm wool cardigan cuffs", "smell": "Old municipal paper", "taste": "Hot peppermint tea"},
                    "triggered_memories": ["Beat 58 watching Miriam's Stowe co-op consent sheets crush Lindqvist before AARC"],
                    "emotions": {"surface_emotion": "dry delighted composure", "hidden_underlying_emotion": "immense pride watching Stowe return at the climax of Season 3"},
                    "needs": ["Transmit Stowe's certified municipal utility PDF to Rachel Solis tonight for SHA-256 parity indexing"],
                    "intentions": "Send the complete unredacted January 2027 Stowe cold-snap dataset to Rachel and dial Washington at 7:50 AM.",
                    "internal_monologue": "Seventy-nine-point-three percent unforced retention at minus eighteen degrees Fahrenheit, zero grid failures, zero deferred surcharges. Eat your heart out, K Street.",
                    "offscreen_activity": "Pulls Stowe, Vermont's certified January 2027 minus-eighteen-degree municipal heating co-op ledger off Vermont's public utility portal and transmits it to Rachel Solis for overnight SHA-256 verification.",
                },
            ],
        },
        "screenplay_beat": {"script": s172},
        "player_handoff": {
            "active_dilemma": "Pritchard's Rule XVI filing of S. Amdt. 412 reached 58 Senate votes (2 short of 60) and narrowed Brussels to a 7-7 deadlock, yet K Street's rural-grid blitz froze two Midwestern senators while Prof. Gert and Rachel pull Stowe's minus-eighteen rural ledger overnight.",
            "prompt": "Step back to your quiet Capitol Hill rowhouse guestroom at 10:15 PM Monday night with Miriam for one unarmored evening before Tuesday's final cloture count begins.",
        },
    }))

    return beats


def build_beats_173_to_176() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 173-176 (Episode 12: Eve of Cloture)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 173: Mon Feb 08, 2027 - 10:15 PM | Capitol Hill Rowhouse Guestroom | "Two Votes Short"
    # Consensual Adult Intimacy #2 (50% non-graphic soft-erotic literary prose -> Beat 174 FADE TO BLACK)
    # =========================================================================
    p173 = (
        "Advancing four hours and forty-five minutes into late rainy Monday night at 10:15 PM inside our warm "
        "second-floor Capitol Hill rowhouse guestroom with thirty-six hours left before Wednesday cloture while "
        "Rachel Solis and Prof. Gert verify Stowe's January cold-snap municipal files cleanly on their side of my "
        "October 2028 Bern rail, I lay Beat Sixteen's creased white index card beside my self-paid Amtrak coach stubs "
        "and intact Swiss censure slip under the amber bedside lamp. Telling Miriam softly that watching Owen "
        "Gallagher admit her rural Vermont fieldwork was the exact key to sixty Senate votes felt like watching four "
        "months of honest craft come home at once, I turn off the hall lamp and draw her warmly into my reach as she "
        "sets her closed binder down and steps close."
    )
    s173 = "\n".join([
        "INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT",
        "",
        "Rain brushes brick eaves. Amber light warms Beat Sixteen's card beside Konrad's coach stubs and Bern slip as Miriam draws him close by his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_rowhouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_against_rainy_monday_brick",
                "atmosphere": "deep_unhurried_sensual_parity_36h_before_senate_cloture",
            },
            cause="Konrad and Miriam step wholly off the Washington clock into quiet Monday night closeness",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "quiet_luminous_stillness -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad drops every last ounce of legislative tension to meet Miriam in unhurried adult warmth",
        ),
        "",
        "MIRIAM",
        "Did you see Owen Gallagher's face at five-thirty tonight, Konrad? Last Monday he told me Washington would never budge off a rural Vermont dairy co-op, and tonight he is waiting up until dawn for Stowe's minus-eighteen winter ledger to break a fifty-eight-vote Senate wall and a seven-to-seven European council. Four months ago we began across two cups of Montpelier dark roast wondering whether honest choice survives a hard winter.",
        "Now leave Capitol Hill outside in the rain for nine hours and come straight into the warm lamp with me. Let me slip this dark wool sweater smoothly off your shoulders so my palms can rest warm along your chest. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "fierce_quiet_certainty -> warm_unhurried_sensual_closeness",
                "physiological": "steady_warm_pulse_and_soft_even_breath_beside_konrad",
            },
            cause="Miriam initiates unhurried, wholly trigger-free consensual sensual intimacy with complete parity",
        ),
        "",
        "She kisses him slowly as his warm hands slide beneath cotton along her waist.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before tracing smoothly along my jaw and down the quiet curve of my neck. Feel how unhurried my breathing runs beneath your fingertips when not one lobbyist, senator, or European docket has a key to this room? Slide your warm palms slowly along my waist and hip and draw me flush against you.",
        "Yes... trace your lips right below my collarbone again, slow and steady while my fingers tangle softly into the hair at your nape. Ease the soft cotton cleanly off my shoulder and pull me down beside you onto the warm wool quilt.",
        "",
        "Wool folds over the chair in amber lamplight beside rainy Capitol glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine while your lips return soft and deep to mine without hurrying one breath of the dark. Feel how effortless it is to belong completely to a room where neither of us is keeping score or hiding an exit? Tomorrow morning Arthur sends Stowe's minus-eighteen ledger and we walk back into Dirksen for the final cloture count. Tonight belongs strictly to the warmth between us, Konrad. Hold me close against you, kiss me slowly, and let Tuesday find us right here.",
    ])
    beats.append((p173, {
        "turn_metadata": {
            "beat_id": 173,
            "scene_title": "Two Votes Short",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-08T22:15:00Z",
            "in_world_day_label": "Monday, Feb 08, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from 2027-02-08T17:30:00Z to 2027-02-08T22:15:00Z in Washington D.C.",
            "why_cut_here": "Delivers Chunk 13's second earned consensual adult sensual beat (50% non-graphic soft-erotic literary prose) right before Beat 174's crisp HBO fade-to-black into Stowe's rural breakthrough.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad wholly unarmored and present in equal sensual warmth ahead of Tuesday's decisive final cloture sprint.",
                    "what_if_they_fail": "Thirty-six hours of Washington tunnel vision turns earned human belonging back into brittle tactical exhaustion.",
                    "why_now": "Nine hours before Prof. Gert and Rachel deliver Stowe's January minus-eighteen cold-snap ledger at dawn.",
                },
                "value_charge_flip": "pressure: razor_senate_fatigue -> grounded_chosen_closeness",
                "active_opposition_and_clock": "36 hours to Wed Feb 10 Senate Cloture and K Street's overnight Midwest TV blitz.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Standing two votes short of sixty and tied 7-7 in Brussels tempts both lovers into pacing until dawn rather than trusting the honest work already in motion.",
            "pressure_and_dilemma": "Holding unhurried human intimacy and parity alive right inside the eye of a transatlantic storm.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire prepares Tuesday's rural-urban parity brief downstairs with Rachel and Nora.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter prepares in Brussels for Vermeer's morning meeting with Belgium's Trade Minister.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher awaits Rachel's 8:00 AM rural-urban SHA-256 packet.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "active_latent",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Pritchard's Rule XVI S. Amdt. 412 sits live on the Senate calendar awaiting two final Midwest votes.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She is 100% trigger-free", "S. Amdt. 412 sits at 58 votes (2 shy of 60)", "Prof. Gert and Rachel are auditing Stowe's January minus-eighteen municipal ledger tonight"],
                    "falsely_believes": ["Tuesday's floor whip will still leave Wednesday afternoon open for final speeches"],
                    "hides": ["Quiet luminous awe realizing her Beat 1 Vermont rural fieldwork now anchors two continents"],
                    "must_not_know": ["That Appropriations leadership plans to invoke Rule XXII Cloture Acceleration tomorrow locking Wednesday's gavel at 10:00 AM sharp"],
                    "nested_tom": ["Miriam believes Konrad finally knows chosen closeness needs zero armor and zero leverage"],
                },
            },
            "cause_and_effect": "Beat 172 fifty-eight-vote standstill and Stowe launch -> Because Konrad and Miriam trust Rachel and Prof. Gert cleanly on their own side of Bern's wall and choose unarmored rest -> Both wake clear-eyed for Tuesday's Stowe rural breakthrough and Dirksen's quadruple collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses melodramatic speeches or banned stock body clichés.",
                    "original_chosen_reaction": "Smiles warmly at Owen Gallagher's reluctant conversion to rural Vermont data, then draws Konrad into tender, unhurried, wholly equal sensual closeness.",
                    "new_light_reframe": "Deepens the thematic contrast between genuine chosen belonging and hollow technocratic control without naming any framework.",
                    "voice_fingerprint_check": "Warm, lucid, quietly witty anthropological voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm letting four months of unrigged craft and mutual adult belonging speak without a single parlor trick.",
                    "whole_life_pressure": "Rain cooling the rowhouse bedroom sill.",
                    "sensory_perceptions": {"sight": "Amber bedside glow across Miriam's smile and Beat 16's card", "hearing": "Steady Capitol rain and Miriam's unhurried breath", "touch_and_kinesthetics": "Warmth of her palms along his collar and chest as his hands trace her waist and spine", "smell": "Clean wool, cedar soap, and winter rain", "taste": "Warm slow kiss"},
                    "triggered_memories": ["Beat 1 two cups of dark Sumatran coffee beside an unclasped field journal"],
                    "emotions": {"surface_emotion": "deeply present tenderness", "hidden_underlying_emotion": "quiet gratitude that the man who entered Alder Ridge in October never imagined peace like this"},
                    "needs": ["Hold Miriam unhurriedly through the night before Tuesday's final cloture push"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; pure sovereign adult warmth and quiet wonder at Beat 1's full circle.",
                    "whole_life_pressure": "7:50 AM breakfast call with Montpelier and Dirksen afternoon sprint.",
                    "sensory_perceptions": {"sight": "Beat 16's creased card resting face-up beside his coach stubs", "hearing": "Rain hushed against brick eaves", "touch_and_kinesthetics": "Warm skin flush against warm skin beneath the heavy quilt", "smell": "Warm wool and rainy night air", "taste": "Slow unhurried kiss"},
                    "triggered_memories": ["Beat 163 Hartford quiet and Beat 11 North Hall attic lamp"],
                    "emotions": {"surface_emotion": "warm unguarded tenderness", "hidden_underlying_emotion": "deep steady joy in fully chosen parity"},
                    "needs": ["Rest wholly present beside Konrad before Tuesday's climax"],
                    "intentions": "Meet Tuesday morning's Stowe readout rested and razor-clear.",
                    "internal_monologue": "Fifty-eight votes, seven to seven in Brussels, and Stowe's minus-eighteen winter roads answering both. Tonight none of them come past this door.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp statistical flow indexing Stowe's January 2027 cold-snap utility returns beside Dorchester.",
                    "whole_life_pressure": "Two AM mugs of black tea downstairs in the rowhouse parlor while Nora checks variance intervals.",
                    "sensory_perceptions": {"sight": "79.3% Stowe retention at -18F matching 79.5% Dorchester urban retention to within 0.2%", "hearing": "Rain tapping rowhouse windowpanes", "touch_and_kinesthetics": "Warm keyboard keys", "smell": "Black tea and printer paper", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 109 Dorchester surviving live load under December snow"],
                    "emotions": {"surface_emotion": "exhausted radiant precision", "hidden_underlying_emotion": "pure statistical joy watching rural and urban open curves overlap within two-tenths of a point"},
                    "needs": ["Publish the open SHA-256 Rural-Urban Parity Sheet before 8:00 AM"],
                    "intentions": "Hand Claire and Miriam a bullet-proof two-page chart by 7:50 AM breakfast.",
                    "internal_monologue": "Seventy-nine-point-five urban Dorchester, seventy-nine-point-three rural Stowe at minus eighteen degrees, zero deferred fees in either grid. Let K Street explain THAT on Midwestern radio.",
                    "offscreen_activity": "Completes the SHA-256 open Rural-Urban Winter Parity Audit uniting Stowe (-18F, 79.3%) and Dorchester (79.5%) alongside Nora ahead of 7:50 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s173},
        "player_handoff": {
            "active_dilemma": "With 36 hours left before Wednesday Senate cloture, Rachel Solis and Prof. Gert are finalizing Stowe's minus-eighteen rural cold-snap parity audit overnight.",
            "prompt": "Cut cleanly across an overnight fade-to-black into Tuesday morning at 7:50 AM in the rowhouse kitchen for Briggs dark Sumatran coffee, Prof. Gert's call from Montpelier, and Rachel's open rural-urban parity sheet.",
        },
    }))

    # =========================================================================
    # BEAT 174: Tue Feb 09, 2027 - 7:50 AM | Capitol Hill Rowhouse Kitchen | "The Rural Cold-Snap Ledger"
    # HBO Fade-to-Black (+9h 35m) -> Stowe -18F Rural Cold-Snap Breakthrough (Beat 1 & 58 Callback!)
    # =========================================================================
    p174 = (
        "Cutting cleanly across a nine-hour-and-thirty-five-minute overnight fade-to-black into frost-sharp Tuesday "
        "morning at 7:50 AM, February ninth inside our sunlit Capitol Hill rowhouse kitchen, I press hot Briggs dark "
        "Sumatran coffee from our Montpelier bag and lay Beat Sixteen's creased white index card beside my intact "
        "October 2028 Bern censure slip while Miriam steps down in her warm wool cardigan and Claire Hargrove, Dr. "
        "Rachel Solis, and Dr. Nora Lindholm spread two freshly verified parity sheets across the kitchen oak. "
        "Keeping my hands strictly off their Massachusetts Audit Board printouts to honor Bern's compliance wall, "
        "I tap speakerphone as Prof. Gert calls live from Montpelier's public archive with Stowe's certified January "
        "2027 cold-snap municipal return."
    )
    s174 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAPITOL HILL ROWHOUSE KITCHEN - MORNING",
        "",
        "Icy February sun hits red brick yards. Steam rises from dark Sumatran mugs beside Beat Sixteen's white index card and two freshly stamped rural-urban parity charts as Prof. Gert's dry Vermont voice rings out live over speakerphone. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_stowe_coldsnap_parity_audit",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_and_npc_prof_gert_published_open_access_with_sha256",
                "spatial_location": "capitol_hill_kitchen_oak_and_ma_audit_portal",
                "functional_or_digital_state": "certified_stowe_january_2027_minus_18f_rural_79_3_percent_retention_paired_with_dorchester_urban_79_5_percent_zero_deferred_fees",
            },
            cause="Prof. Gert and Rachel Solis publish Stowe's certified -18F rural ledger (79.3%) alongside Dorchester urban (79.5%) under one open SHA-256 hash",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good morning, Washington, and drink Beat One's dark Sumatran hot because Montpelier's public clerk just notarized the cleanest rural utility filing in New England! During January's minus-eighteen-degree Fahrenheit cold snap across Stowe's rural electric and heating co-op, Miriam Hale's plain-language zero-friction bilingual exit protocol held SEVENTY-NINE-POINT-THREE PERCENT unforced winter retention! Zero frozen rural lines, zero surprise February surcharges, zero hidden pass-throughs, and zero deferred fee buckets!",
        "",
        "RACHEL SOLIS",
        "Look at those two curves printed side by side under one single open SHA-256 verification hash, Claire, live on our Massachusetts public portal five minutes ago: dense urban Dorchester at seventy-nine-point-five percent, and minus-eighteen rural Stowe, Vermont at seventy-nine-point-three percent! Two-tenths of a percentage point across completely different winter geographies, zero proprietary friction, zero eleven-point-four-percent vendor rake!",
        "",
        "NORA",
        "Wait until K Street's two rural Midwestern senators read page two right beneath the hash: not only did Stowe hold seventy-nine-point-three percent at minus eighteen degrees without a single federal stability buffer, rural billing arrears dropped four full points BELOW the three-year private-vendor average because families trusted plain paper instead of dodging surprise bills! Your June fieldwork just killed K Street's entire overnight ad buy before eight o'clock, Miriam.",
        "",
        "CLAIRE HARGROVE",
        "Owen Gallagher just texted from Dirksen: Chairman Kenneth Pritchard already printed twenty copies of Rachel's rural-urban parity sheet and walked straight into back-to-back closed sessions with BOTH undecided Midwestern senators ahead of today's three-forty PM floor whip! One warning from Owen before we grab our coats: Appropriations leadership is furious that Pritchard broke their amendment tree yesterday, and rumors are flying around the cloakroom about a Rule Twenty-Two procedural squeeze this afternoon.",
        "",
        "MIRIAM",
        "Thank you, Arthur, and tell Ruth our Stowe winter co-op neighbors just answered Washington's lobbyists at minus eighteen degrees without selling one sentence of their consent. Keep your October 2028 Bern slip right in your coat pocket beside your coach stubs, Konrad; three-forty PM in Dirksen's marble corridor, we see whether rural Vermont just flipped sixty Senate votes.",
    ])
    beats.append((p174, {
        "turn_metadata": {
            "beat_id": 174,
            "scene_title": "The Rural Cold-Snap Ledger",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-09T07:50:00Z",
            "in_world_day_label": "Tuesday, Feb 09, 2027 - 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 35 minutes",
            "calendar_check": "Advances monotonically +9h 35m overnight fade-to-black from 2027-02-08T22:15:00Z to 2027-02-09T07:50:00Z.",
            "why_cut_here": "Cuts from crisp HBO fade-to-black into Stowe's minus-eighteen rural breakthrough (tying Beat 1 & Beat 58 straight to Washington's Midwest swing votes) while foreshadowing Appropriations' afternoon Rule XXII squeeze.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, Miriam, and Pritchard want Stowe's -18F rural ledger (79.3%) to shatter K Street's urban-only attack and flip 2 Midwest senators (58 -> 60).",
                    "what_if_they_fail": "S. Amdt. 412 dies short of 60 tomorrow and Brussels strips Hofstetter's veto Friday.",
                    "why_now": "Twenty-six hours before Wednesday cloture as Pritchard walks into both Midwest offices.",
                },
                "value_charge_flip": "midwest_rural_attack: lethal -> empirically_refuted_by_stowe",
                "active_opposition_and_clock": "Appropriations preparing a Rule XXII Cloture Acceleration squeeze this afternoon ahead of Wednesday.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Stowe's minus-eighteen rural data completely demolishes K Street's empirical argument, forcing Appropriations leadership to pivot from persuasion to raw parliamentary compression.",
            "pressure_and_dilemma": "Even bulletproof rural-urban parity still has to outrun a Rule XXII procedural squeeze inside 26 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire publishes the unified Dorchester-Stowe SHA-256 rural-urban parity sheet live on Massachusetts's public portal.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter mirrors Stowe's rural cold-snap proof onto Brussels's diplomatic wire for Belgium's Trade Minister.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher delivers Rachel's rural-urban parity sheet directly into Pritchard's back-to-back Midwest meetings.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "firing",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Pritchard personally lobbies both undecided rural Midwest senators ahead of the 3:40 PM whip count.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Stowe held 79.3% at -18F matching Dorchester 79.5% under one open SHA-256 hash", "Pritchard is meeting both Midwest senators now", "Rumors of an Appropriations Rule XXII squeeze are circulating"],
                    "falsely_believes": ["Both Midwest senators might flip by 3:40 PM giving them a clean 60-vote cushion"],
                    "hides": ["Razor nerves watching the final twenty-six hours narrow"],
                    "must_not_know": ["That only Senator #59 will flip at 3:40 PM while Senator #60 demands an 8:00 AM open caucus tomorrow"],
                    "nested_tom": ["Claire believes Owen Gallagher is bracing for an Appropriations procedural ambush this afternoon"],
                },
            },
            "cause_and_effect": "Beat 173 overnight Stowe archive pull -> Because Prof. Gert and Rachel certified Stowe's -18F 79.3% rural cold-snap parity beside Dorchester's 79.5% -> Chairman Pritchard carries bulletproof rural math into both Midwest offices, setting up Dirksen's 3:40 PM quadruple trigger convergence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a tearful speech praising Miriam as a hero.",
                    "original_chosen_reaction": "Delivers Stowe's certified -18F 79.3% figure with crisp Montpelier archival zest over Beat 1's dark Sumatran coffee.",
                    "new_light_reframe": "Weaves Season 1's opening prop (Briggs dark Sumatran) and Beat 58's rural Stowe fieldwork organically into Season 3's national climax.",
                    "voice_fingerprint_check": "Dry, affectionate Vermont senior-fellow briskness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rested quiet awe watching Season 1's rural Stowe fieldwork and Beat 1's dark Sumatran meet at the doorstep of the U.S. Senate floor.",
                    "whole_life_pressure": "Pressing dark Sumatran coffee cleanly while staying off Massachusetts Audit Board sheets.",
                    "sensory_perceptions": {"sight": "Dorchester 79.5% and Stowe 79.3% aligned within 0.2% in crisp morning sunlight", "hearing": "Prof. Gert's dry baritone ringing warm across the kitchen", "touch_and_kinesthetics": "Warm ceramic mug handle", "smell": "Rich Briggs dark Sumatran roast", "taste": "Clean bold coffee"},
                    "triggered_memories": ["Beat 1 two black coffees on Alder Ridge seminar oak"],
                    "emotions": {"surface_emotion": "lucid quiet steadiness", "hidden_underlying_emotion": "profound pride in Miriam's unbought craft"},
                    "needs": ["Stand cleanly behind Dirksen's six-foot compliance rail at 3:40 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded warmth flowing naturally from last night into today's sprint.",
                    "whole_life_pressure": "Preparing to answer hard Midwestern Senate questions cleanly if called.",
                    "sensory_perceptions": {"sight": "Stowe's 79.3% minus-eighteen curve printed sharp beneath Rachel's SHA-256 hash", "hearing": "Nora's delighted laugh seeing arrears drop 4 points below private vendors", "touch_and_kinesthetics": "Warm wool cardigan cuffs", "smell": "Briggs dark Sumatran steam", "taste": "Hot dark coffee"},
                    "triggered_memories": ["Beat 58 laying Stowe co-op consent sheets on the AARC oak table"],
                    "emotions": {"surface_emotion": "bright grounded focus", "hidden_underlying_emotion": "fierce gratitude that rural Vermont families never got reduced to abstractions"},
                    "needs": ["Get to Dirksen by 3:40 PM for Pritchard and Gallagher's floor whip report"],
                    "intentions": "Walk into Dirksen with Claire, Rachel, and Nora ready for Appropriations' counter-move.",
                    "internal_monologue": "Seventy-nine-point-three percent at minus eighteen degrees. Let us see what K Street tells the Midwest now.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted pure craft triumph seeing rural and urban open curves converge cleanly.",
                    "whole_life_pressure": "Three hours of sleep; eyes stinging slightly in bright kitchen sunlight.",
                    "sensory_perceptions": {"sight": "Two parallel horizontal curves at 79.5% and 79.3%", "hearing": "Claire reading Gallagher's Rule XXII warning", "touch_and_kinesthetics": "Warm mug pressed to palms", "smell": "Dark coffee and printer ink", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 73 seeing k=0.142 inside Beacon Grid for the first time"],
                    "emotions": {"surface_emotion": "tired incandescent satisfaction", "hidden_underlying_emotion": "real worry over what Appropriations can still do with Senate procedure"},
                    "needs": ["Ensure every SHA-256 verification link stays live for Senate staffers all afternoon"],
                    "intentions": "Bring printed verification packets straight to Dirksen at 3:40 PM.",
                    "internal_monologue": "Two-tenths of a percentage point across Boston triple-deckers and rural Vermont mountains at minus eighteen. That is real science.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_floor_jurisdiction_oath driving hard face-to-face Senate persuasion with both Midwest holdouts.",
                    "whole_life_pressure": "Appropriations Chairman freezing him out on the Senate floor while preparing a Rule XXII Cloture Acceleration filing.",
                    "sensory_perceptions": {"sight": "Midwestern Senator #59 nodding firmly over Stowe's minus-eighteen curve while Senator #60 stays stone-faced", "hearing": "Floor bells chiming for procedural roll call", "touch_and_kinesthetics": "Twenty printed parity sheets tucked under arm", "smell": "Capitol stone and coffee", "taste": "Plain water"},
                    "triggered_memories": ["Beat 171 committing his gavel to Rule XVI regardless of broadband retaliation"],
                    "emotions": {"surface_emotion": "flint senatorial focus", "hidden_underlying_emotion": "sharp tension knowing Senator #60 wants to grill Miriam and Claire live at 8:00 AM tomorrow"},
                    "needs": ["Brief Claire and Gallagher at 3:40 PM in Dirksen corridor the moment Appropriations drops Rule XXII"],
                    "intentions": "Lock Senator #59 publicly and set tomorrow's 8:00 AM bipartisan caucus for Senator #60.",
                    "internal_monologue": "Fifty-nine locked off Stowe's minus-eighteen chart, one single vote left, and Appropriations just pulled Rule Twenty-Two to crush our clock down to ten AM tomorrow.",
                    "offscreen_activity": "Flips Midwestern Senator #59 using Stowe's -18F parity sheet and negotiates an 8:00 AM Wednesday open caucus with undecided Senator #60 as Appropriations files Rule XXII Cloture Acceleration.",
                },
            ],
        },
        "screenplay_beat": {"script": s174},
        "player_handoff": {
            "active_dilemma": "Stowe's certified -18F rural ledger (79.3%) paired with Dorchester (79.5%) under one open SHA-256 hash just went straight into Chairman Pritchard's meetings with both undecided Midwest senators while Appropriations prepares a Rule XXII procedural squeeze.",
            "prompt": "Meet Senator Kenneth Pritchard and Owen Gallagher in Dirksen's marble corridor at 3:40 PM Tuesday for the live quadruple trigger convergence and the final cloture count.",
        },
    }))

    # =========================================================================
    # BEAT 175: Tue Feb 09, 2027 - 3:40 PM | Dirksen Senate Marble Corridor | "The Cloture Count"
    # LIVE QUADRUPLE TRIGGER COLLISION: Pritchard x Gallagher x Claire x Hofstetter!
    # 59-41 (1 VOTE SHORT!) + Rule XXII Cloture Acceleration locking Wed Feb 10 at 10:00 AM sharp!
    # =========================================================================
    p175 = (
        "Advancing seven hours and fifty minutes to 3:40 PM Tuesday inside the echoing white marble corridor outside "
        "Dirksen Senate Room 253 as bells chime for late afternoon floor business, I stand six full feet back beside "
        "the marble pillar with my intact October 2028 Bern censure slip and self-paid Amtrak stubs visibly tucked "
        "inside my coat so zero Senate floor consulting crosses my rail. Watching Senator Kenneth Pritchard stride "
        "straight off the Capitol subway beside Owen Gallagher toward Claire Hargrove, Miriam, Dr. Nora Lindholm, "
        "and Dr. Rachel Solis while Dr. Sabine Hofstetter holds live on Claire's speakerphone from Brussels, I watch "
        "all four transatlantic rules collide onto a fifty-nine-vote knife edge."
    )
    s175 = "\n".join([
        "INT. DIRKSEN SENATE MARBLE CORRIDOR - AFTERNOON",
        "",
        "Floor quorum bells echo across white marble. Senator Kenneth Pritchard strides off the subway corridor beside Owen Gallagher holding a crisp red-stamped Senate Rule XXII floor order as Claire Hargrove holds Dr. Sabine Hofstetter live on speaker while Konrad stands six full feet back beside the marble column. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_rule_22_cloture_order",
            magnitude=100,
            changes={
                "ownership_possession": "senate_appropriations_leadership_filed_on_floor_calendar",
                "spatial_location": "dirksen_marble_corridor_pritchard_hand",
                "functional_or_digital_state": "rule_22_cloture_acceleration_locking_final_s_amdt_412_roll_call_for_wednesday_feb_10_1000am_sharp_with_zero_second_window",
            },
            cause="Appropriations invokes Rule XXII Cloture Acceleration compressing the final 60-vote roll call onto Wed Feb 10 10:00 AM sharp",
        ),
        "",
        "SENATOR KENNETH PRITCHARD",
        "Here is the exact Senate floor count at three-forty PM, Claire, Dr. Solis, and Ms. Hale. Your minus-eighteen rural Stowe ledger just broke K Street's Midwestern ad buy cleanly in half: Iowa's senior senator flipped live off my sheet twenty minutes ago! S-Amendment Four-Twelve now holds FIFTY-NINE LOCKED BIPARTISAN VOTES, ONE SINGLE VOTE SHORT OF SIXTY! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_floor_jurisdiction_oath",
            trigger_id="trg_senate_floor_jurisdiction_oath",
            targets=["npc_kenneth_pritchard"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "locked_59_bipartisan_votes_facing_wed_10am_rule_22_cloture_gavel",
            },
            cause="Pritchard flips Senator #59 with Stowe's rural cold-snap sheet while committing to read Vermeer's 11.4% sworn admission on the floor",
        ),
        "And here is how hard Appropriations just hit back: ten minutes ago leadership invoked Senate Rule Twenty-Two Cloture Acceleration, compressing our entire floor amendment vote onto TOMORROW MORNING, WEDNESDAY, FEBRUARY TENTH AT TEN-ZERO-ZERO AM SHARP! Fifty-nine votes loses cleanly at ten-oh-five, locks Section Nine-Fourteen into federal law with zero second chance, and triggers Massachusetts's forty-eight-million-dollar LIHEAP freeze by lunch!",
        "",
        "OWEN GALLAGHER",
        "Every single sworn Room Two-Fifty-Three exhibit, Antwerp's court docket, Hartford's rejected Schedule B-Two, and Stowe's minus-eighteen parity sheet goes straight onto the Senate floor record at nine-thirty AM tomorrow! Now hear who holds Vote Number Sixty: a senior Midwestern Appropriations member who refused to commit behind closed doors! She just agreed to ONE open bipartisan caucus briefing at EIGHT-ZERO-ZERO AM sharp tomorrow morning, two hours before cloture, demanding to question Ms. Hale on rural Stowe AND Ms. Hargrove on Dorchester's seventy-nine-point-five percent open audit face-to-face! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "colliding_with_rule_22_acceleration_onto_8am_caucus_and_10am_cloture",
            },
            cause="Gallagher's evidentiary standard locks onto the 8:00 AM open caucus for Vote #60 and 10:00 AM cloture",
        ),
        "",
        "CLAIRE HARGROVE",
        "Eight o'clock sharp tomorrow morning, Owen, with every unredacted Dorchester and Hartford ledger laid open on oak and zero hidden footnotes. And tell Beacon Hill Massachusetts's Audit Board is NOT blinking at fifty-nine votes! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "final_18h_open_audit_stand_for_vote_60_and_48m_liheap",
            },
            cause="Claire commits to presenting full unredacted Dorchester and Hartford ledgers at the 8:00 AM bipartisan caucus",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Then hear Brussels's final word at nine-forty PM European time right onto that exact clock, everyone! Thomas Vermeer just spent three hours inside Belgium's Federal Trade Ministry pitching Brussels to strip my 2027 Inquiry's binding procurement veto on Friday, February twelfth. Twenty minutes ago Belgium's Trade Minister told my diplomatic aide straight across the desk: our EU Council stays deadlocked SEVEN TO SEVEN! If Washington strips Section Nine-Fourteen at ten AM tomorrow, Belgium breaks the tie in favor of open governance on Friday. If Washington loses at fifty-nine votes, Belgium strips my binding veto permanently! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "brussels_7_to_7_belgian_tiebreaker_hinged_explicitly_on_wed_10am_senate_cloture",
            },
            cause="Belgium's Trade Minister explicitly ties Friday Feb 12's 7-7 Brussels tiebreaker to Wednesday 10:00 AM Senate Cloture",
        ),
        "",
        "MIRIAM",
        "Fifty-nine locked bipartisan votes, one undecided Midwestern senator waiting at eight AM sharp tomorrow, a ten AM cloture gavel deciding forty-eight million dollars in Massachusetts heat, and a seven-to-seven Brussels council hanging on that single vote. Eighteen hours left, everyone. Let us go back to the rowhouse and get every single page ready in plain daylight.",
    ])
    beats.append((p175, {
        "turn_metadata": {
            "beat_id": 175,
            "scene_title": "The Cloture Count",
            "location_id": "loc_dirksen_marble_corridor",
            "in_world_timestamp": "2027-02-09T15:40:00Z",
            "in_world_day_label": "Tuesday, Feb 09, 2027 - 3:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 50 minutes",
            "calendar_check": "Advances monotonically +7h 50m from 2027-02-09T07:50:00Z to 2027-02-09T15:40:00Z in Washington D.C.",
            "why_cut_here": "Collides all four active transatlantic triggers live at 59-41 as Appropriations drops Rule XXII Cloture Acceleration (locking Wed 10:00 AM sharp), Senator #60 demands an 8:00 AM open caucus with Miriam and Claire, and Belgium ties Brussels's 7-7 vote directly to Washington's roll call.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pritchard, Gallagher, Claire, and Miriam must win Vote #60 at 8:00 AM Wednesday before 10:00 AM Rule XXII cloture; Appropriations tries to lock Section 914 in at 59-41.",
                    "what_if_they_fail": "Section 914 passes locked into law at 10:05 AM, MA loses $48M LIHEAP / freezes the Audit Board, and Belgium breaks Brussels's 7-7 tie stripping Hofstetter's veto Friday.",
                    "why_now": "18 hours to Wed Feb 10 10:00 AM Rule XXII cloture gavel.",
                },
                "value_charge_flip": "transatlantic_climax: 58_stalled -> 59_knife_edge_with_rule_22_countdown",
                "active_opposition_and_clock": "Rule XXII Cloture Acceleration locking Wed Feb 10 10:00 AM sharp + Vermeer lobbying Belgium's Trade Minister on Brussels's 7-7 tie.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Stowe's minus-eighteen ledger flipped Senator #59 cleanly, yet Appropriations accelerated the clock to 10:00 AM tomorrow leaving zero margin on Vote #60 across both continents.",
            "pressure_and_dilemma": "Every stake from Seasons 1, 2, and 3 now converges on one 8:00 AM bipartisan caucus and one 10:00 AM Senate roll call where 59 votes means total transatlantic defeat.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "firing",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Collides live with trg_senate_preemption_record_test, trg_consortium_sunlight_covenant, and trg_geneva_open_benchmark_rule at 59 locked votes facing Rule XXII.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Locks all sworn Room 253, Antwerp, Hartford, and Stowe records directly onto tomorrow's 8:00 AM caucus and 10:00 AM floor roll call.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Commits Claire to putting unredacted Dorchester and Hartford ledgers before Vote #60 at 8:00 AM sharp.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Belgium's Trade Minister explicitly binds Friday Feb 12's 7-7 Brussels tiebreaker to tomorrow morning's 10:00 AM Senate vote.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth_pritchard": {
                    "knows": ["S. Amdt. 412 holds 59 locked votes (1 short of 60)", "Appropriations invoked Rule XXII locking final roll call at 10:00 AM tomorrow", "Senator #60 demanded an 8:00 AM open caucus with Miriam and Claire"],
                    "falsely_believes": ["Appropriations leadership has no further floor tricks once 10:00 AM starts"],
                    "hides": ["Fierce adrenaline knowing tomorrow morning defines his Senate legacy"],
                    "must_not_know": ["What last-minute K Street procedural amendment Appropriations whips may try to dangle at Senator #60 tonight"],
                    "nested_tom": ["Pritchard believes Miriam Hale's plain rural honesty is far stronger than any staffer talking point at 8:00 AM"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Belgium's Trade Minister explicitly tied Friday's 7-7 Brussels tiebreaker to tomorrow's 10:00 AM Senate cloture", "Washington sits at 59 votes"],
                    "falsely_believes": ["Vermeer has already played his final card in Brussels"],
                    "hides": ["Quiet granite tension waiting across an ocean on one single American senator"],
                    "must_not_know": ["What counter-offer Thomas Vermeer is preparing for Belgian industry groups ahead of Friday"],
                    "nested_tom": ["Hofstetter believes Claire and Miriam understand Europe's 2027 governance charter now rides on their 8:00 AM room"],
                },
            },
            "cause_and_effect": "Beat 174 Stowe minus-eighteen rural parity sheet -> Because Pritchard flipped Senator #59 live, Appropriations invoked Rule XXII locking 10:00 AM Wednesday while Belgium tied Brussels's 7-7 council vote straight to Washington -> All four active triggers converge onto the eve of Season 3 Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "obvious_cliche_reaction": "Promises confidently that Vote #60 is already in the bag.",
                    "original_chosen_reaction": "States bluntly that 59 loses at 10:05 AM sharp under Rule XXII and lays the entire 8:00 AM caucus weight directly onto Miriam and Claire's unvarnished math.",
                    "new_light_reframe": "Locks genuine, razor-sharp prestige-TV suspense onto Season 3's Finale.",
                    "voice_fingerprint_check": "Unsentimental Senate veteran precision ('Rule Twenty-Two Cloture Acceleration', 'loses cleanly at ten-oh-five').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still awe watching four separate institutional rules align across two continents while his October 2028 compliance rail remains wholly spotless.",
                    "whole_life_pressure": "Standing six feet back in cold Dirksen marble drafts.",
                    "sensory_perceptions": {"sight": "Red-stamped Rule XXII order gripped crisp in Pritchard's hand", "hearing": "Quorum bells ringing through marble and Hofstetter's calm Swiss urgency on speaker", "touch_and_kinesthetics": "Bern censure slip flat over his heart inside wool coat", "smell": "Polished limestone and rain", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 52 eve of Alder Ridge's twin Saturday hearings and Beat 112 eve of Boston's triple-clock Friday"],
                    "emotions": {"surface_emotion": "austere unblinking stillness", "hidden_underlying_emotion": "deep pride watching trigger-free Miriam step calmly toward tomorrow's 8:00 AM caucus"},
                    "needs": ["Stand quietly beside Miriam through tonight's final eve-of-cloture check-in"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant burning steady and clear with zero trace of panic.",
                    "whole_life_pressure": "Three Massachusetts expansions and $48M in winter heat riding on 8:00 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Pritchard's flint gaze and Gallagher's thick floor binder", "hearing": "Hofstetter's 7-7 Brussels tiebreaker warning", "touch_and_kinesthetics": "Leather satchel strap firm in palm", "smell": "Marble corridor and rain", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 113 walking into Suffolk Superior Court against Halvorsen"],
                    "emotions": {"surface_emotion": "calm steely command", "hidden_underlying_emotion": "fierce gratitude that fifty-nine senators already stood up for open math"},
                    "needs": ["Prepare every Dorchester, Hartford, and Amherst sheet cleanly for 8:00 AM"],
                    "intentions": "Return to the rowhouse for tonight's final eve-of-cloture check-in with Washington, Brussels, and Vermont.",
                    "internal_monologue": "Fifty-nine votes locked, one senator left at eight AM tomorrow, and Brussels hanging on our gavel. We came too far to blink now.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; completely grounded facing an 8:00 AM Senate caucus that holds two continents.",
                    "whole_life_pressure": "Walking straight back into Capitol security before dawn tomorrow.",
                    "sensory_perceptions": {"sight": "Konrad standing completely still six feet back beside the marble pillar", "hearing": "Floor bells echoing high above Dirksen", "touch_and_kinesthetics": "Stowe minus-eighteen parity sheet crisp in her fingers", "smell": "Cold stone and wet winter wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 158 testifying under federal oath in Dirksen Room 253 right down this hall"],
                    "emotions": {"surface_emotion": "serene unshakeable poise", "hidden_underlying_emotion": "clear quiet readiness to look Vote #60 in the eye and tell the plain truth"},
                    "needs": ["Review Stowe's exact numbers tonight and check in with Vermont and Brussels"],
                    "intentions": "Walk out of Dirksen beside Konrad for one quiet eve-of-finale briefing at the rowhouse.",
                    "internal_monologue": "One undecided Midwestern senator at eight AM, ten AM cloture, and seventy-nine-point-three percent at minus eighteen degrees. No tricks left on earth, just daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental high-altitude poise watching both Brussels's 7-7 tie and Washington's 59-41 cloture clock.",
                    "whole_life_pressure": "Dining quietly near Schuman Square in Brussels with two senior European grid trade directors.",
                    "sensory_perceptions": {"sight": "Encrypted Capitol Hill whip text showing 59 locked and Rule XXII accelerated to 10:00 AM EST", "hearing": "Brussels rain tapping tall cafe glass", "touch_and_kinesthetics": "Warm linen napkin", "smell": "Espresso and wet pavement", "taste": "Dry red wine"},
                    "triggered_memories": ["Beat 167 conceding Hartford cleanly while pivoting to Concord and Brussels"],
                    "emotions": {"surface_emotion": "serene continental realism", "hidden_underlying_emotion": "sharp vigilance knowing one single American vote tomorrow decides his entire European quarter"},
                    "needs": ["Keep K Street's overnight whip pressure square on Vote #60 before 8:00 AM EST"],
                    "intentions": "Coordinate Brussels's Friday morning trade brief while watching Washington's 10:00 AM roll call live.",
                    "internal_monologue": "Fifty-nine to forty-one, accelerated to ten AM Washington time. Hold one single Midwestern senator through two morning hours, and both Washington and Brussels belong to stability.",
                    "offscreen_activity": "Monitors Washington's 59-41 Rule XXII countdown from Brussels while briefing European trade allies ahead of Friday's Ministerial Council.",
                },
            ],
        },
        "screenplay_beat": {"script": s175},
        "player_handoff": {
            "active_dilemma": "With 18 hours to Wed Feb 10 10:00 AM Rule XXII Senate Cloture, S. Amdt. 412 sits at 59-41 (1 vote short of 60!), undecided Senator #60 demanded an 8:00 AM open caucus with Miriam and Claire, and Belgium's Trade Minister tied Brussels's 7-7 Fri Feb 12 council vote straight to tomorrow's gavel.",
            "prompt": "Close Season 3 Act III at 10:15 PM Tuesday night in the Capitol Hill rowhouse parlor with all irreversible stakes locked on the eve of the Season 3 Finale.",
        },
    }))

    # =========================================================================
    # BEAT 176: Tue Feb 09, 2027 - 10:15 PM | Capitol Hill Rowhouse Parlor | "Fifty-Nine Votes and Forty-Eight Hours"
    # SEASON 3 ACT III CLIFFHANGER — Eve of Wed Feb 10 Senate Cloture (11h 45m) & Fri Feb 12 Brussels Council (60h)!
    # =========================================================================
    p176 = (
        "Advancing six hours and thirty-five minutes into icy Tuesday night at 10:15 PM inside our lamp-lit Capitol Hill "
        "rowhouse parlor eleven hours and forty-five minutes before Wednesday's ten-zero-zero AM Senate Rule Twenty-Two "
        "cloture gavel, I lay Beat Sixteen's creased white index card squarely beside my intact October 2028 Bern "
        "censure slip, my stack of self-paid Amtrak coach stubs, the Six-Governor Parity Certification, Amherst's "
        "Six-University Open-Benchmark Charter, and Stowe's minus-eighteen rural cold-snap sheet while Claire Hargrove, "
        "Dr. Rachel Solis, Dr. Nora Lindholm, and wholly unconditioned Miriam gather around the parlor speakerphone. "
        "Keeping my hands completely clean behind Bern's compliance wall as Owen Gallagher checks in from Capitol Hill, "
        "Dr. Sabine Hofstetter dials from pre-dawn Brussels, and Prof. Gert checks in beside off-duty Burlington clerk "
        "Tobias from Vermont snow, I meet Miriam's steady gaze across the oak table on the eve of Season Three's finale."
    )
    s176 = "\n".join([
        "INT. CAPITOL HILL ROWHOUSE PARLOR - NIGHT",
        "",
        "Frost rims tall brick-framed windows. On parlor oak rest Beat Sixteen's creased white index card, Konrad's intact October 2028 Bern censure slip, self-paid Amtrak coach stubs, the Six-Governor Parity Certification, Amherst's Six-University Charter, and Stowe's minus-eighteen ledger beside the glowing conference speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_rowhouse",
            magnitude=50,
            changes={
                "lighting": "warm_parlor_lamplight_against_frost_rimmed_capitol_brick",
                "atmosphere": "irreversible_eve_of_season_3_finale_cliffhanger_11h45m_to_cloture",
            },
            cause="All Washington, New England, and Brussels stakes lock onto Wednesday 10:00 AM Senate Cloture and Friday Feb 12 Brussels Ministerial Council",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "austere_unblinking_stillness -> braced_eve_of_finale_clarity",
                "knowledge_gained": "59_locked_votes_8am_caucus_for_vote_60_10am_rule_22_cloture_and_brussels_7_7_tiebreaker",
            },
            cause="Konrad stands cleanly on the eve of Season 3 Finale with every permanent cost honored",
        ),
        "",
        "OWEN GALLAGHER (OVER SPEAKER)",
        "Ten-fifteen PM final Hill check, everyone: fifty-nine bipartisan votes remain rock-solid after K Street's evening blitz, Chairman Pritchard's floor speech entering Schedule C-four and Antwerp's ledger is locked for nine-thirty sharp, and Senator Number Sixty confirmed our eight-zero-zero AM open caucus room in Dirksen! Ten hours until caucus, eleven hours and forty-five minutes until the ten AM Rule Twenty-Two cloture gavel drops with zero second window. Sleep four clean hours, Ms. Hale and Ms. Hargrove; tomorrow morning is the whole winter.",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Four-fifteen AM in Brussels, Washington, and my lights stay on beside Antwerp's wax-stamped original. Belgium's Federal Trade Minister just reconfirmed our seven-to-seven council deadlock: sixty hours from right now, Friday morning in Brussels, Belgium votes to preserve Geneva's binding 2027 procurement veto IF S-Amendment Four-Twelve clears sixty votes at ten AM tomorrow. Lose by one single vote, and The Hague strips my charter permanently. Win your single morning room cleanly.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Montpelier checking in beside Tobias off the Burlington clock before midnight: Ruth left fresh Stowe maple bread on your Vermont porch for whenever you ride north, Carolyne Ostrowski says Amherst's ten bridged fellows and two deferred Autumn 2027 students stand proud behind your charter, and Tobias kept Judge Morales's clerk firewall spotless all week. Not one borrowed cent, not one pension begged back, not one Bern rail crossed.",
        "",
        "CLAIRE HARGROVE",
        "Fifty-nine locked votes, forty-eight million dollars in Massachusetts winter heat, three frozen Audit Board expansions waiting on one gavel, and Europe's 2027 governance standard tied seven to seven across an ocean. Rachel and Nora verified every decimal down to zero-point-zero-zero-one. Eight o'clock sharp tomorrow morning, everyone.",
        "",
        "The speaker clicks dark. Rain freezes quiet along the sill. Miriam rests her warm fingers cleanly beside Beat Sixteen's creased white index card and Konrad's intact October 2028 Bern slip, meeting his eyes levelly in the warm lamp glow. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "serene_unshakeable_poise -> luminous_eve_of_finale_resolve",
            },
            cause="Trigger-free Miriam locks eyes with Konrad on the eve of the 8:00 AM caucus and 10:00 AM Senate cloture",
        ),
        "",
        "MIRIAM",
        "Look at every real scar sitting face-up on this oak table, Konrad: twenty honest months still left on Bern, self-paid coach stubs, Arthur's forfeited pension, two real Amherst fellows deferred to autumn, fifty-nine votes locked, one undecided senator at eight AM, and sixty hours to Brussels. Not one shortcut anywhere on the board, and not one string ever tied to my wrist. Let us get four honest hours of sleep. Tomorrow morning at ten o'clock, both continents count to sixty.",
    ])
    beats.append((p176, {
        "turn_metadata": {
            "beat_id": 176,
            "scene_title": "Fifty-Nine Votes and Forty-Eight Hours",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-09T22:15:00Z",
            "in_world_day_label": "Tuesday, Feb 09, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 35 minutes",
            "calendar_check": "Advances monotonically +6h 35m from 2027-02-09T15:40:00Z to 2027-02-09T22:15:00Z on the eve of Wed Feb 10 Senate Cloture.",
            "why_cut_here": "Locks every irreversible Act III stake onto a razor Season 3 Act III Cliffhanger: 11h 45m to Wed Feb 10 10:00 AM Rule XXII Senate Cloture (59 votes, 8:00 AM Vote #60 caucus) and 60h to Fri Feb 12 Brussels Ministerial Council (7-7 Belgian tiebreaker).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam, Claire, Pritchard, Gallagher, and Hofstetter need Vote #60 at 8:00 AM Wednesday to hit 60 at 10:00 AM cloture and flip Belgium on Friday.",
                    "what_if_they_fail": "59-41 kills S. Amdt. 412 permanently, locks Section 914 holding $48M MA LIHEAP hostage, keeps 3 Audit Board expansions frozen, and strips Hofstetter's binding Brussels veto Feb 12.",
                    "why_now": "10 hours to 8:00 AM Vote #60 caucus, 11 hours 45 minutes to 10:00 AM Rule XXII Senate Cloture, and 60 hours to Fri Feb 12 Brussels Council.",
                },
                "value_charge_flip": "season3_act3_arc: six_day_sprint_complete -> razor_single_vote_finale_eve",
                "active_opposition_and_clock": "Wed Feb 10 10:00 AM Senate Rule XXII Cloture (11h 45m) + Fri Feb 12 Brussels Ministerial Council 7-7 tiebreaker (60h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "After winning six unanimous New England governors, cracking Appropriations' filled amendment tree via Rule XVI, and refuting K Street's rural attack with Stowe's -18F ledger, everything across two continents still comes down to ONE undecided senator at 8:00 AM tomorrow.",
            "pressure_and_dilemma": "Zero magic resets, every real scar intact on the oak table, and zero margin for error across the final 60 hours of Season 3 Finale (Chunk 14, Beats 177-192).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Primed for tomorrow's 8:00 AM open caucus defending Massachusetts's Open Audit Board and $48M LIHEAP.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Holding 7-7 in Brussels awaiting tomorrow's 10:00 AM Washington roll call to swing Belgium's Trade Minister Friday.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Re-ignited and primed for tomorrow's 9:30 AM Senate floor record and 10:00 AM Rule XXII cloture.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "active_latent",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Chairman Pritchard's 9:30 AM floor speech and S. Amdt. 412 roll call locked onto 10:00 AM sharp.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "59 Senate votes are locked", "She and Claire face undecided Senator #60 at 8:00 AM sharp before 10:00 AM Rule XXII cloture", "Brussels's 7-7 tie depends directly on tomorrow's vote", "2 Amherst fellows remain genuinely deferred to Autumn 2027"],
                    "falsely_believes": ["Winning Vote #60 at 8:00 AM guarantees a clean, quiet floor roll call at 10:00 AM"],
                    "hides": ["Deep luminous calm knowing she walks into tomorrow completely free and wholly prepared"],
                    "must_not_know": ["What final last-minute floor counter-amendment Appropriations whips and Thomas Vermeer will spring during Chunk 14 (Season 3 Finale)"],
                    "nested_tom": ["Miriam believes Konrad carries his intact October 2028 Bern rail with real dignity rather than bitterness"],
                },
                "npc_claire_hargrove": {
                    "knows": ["59 votes locked, 1 vote shy of 60", "8:00 AM open caucus decides $48M MA LIHEAP, three frozen Audit Board expansions, and Brussels's 7-7 tie"],
                    "falsely_believes": ["Passing S. Amdt. 412 at 10:00 AM immediately ends K Street's opposition in Massachusetts"],
                    "hides": ["Quiet awe at how far she has walked since Meridian Civic Labs"],
                    "must_not_know": ["What exact procedural counter-strike Appropriations leadership prepares for the 10:00 AM Senate floor in Chunk 14"],
                    "nested_tom": ["Claire believes Miriam's unbought rural Stowe honesty is the finest opening witness they could put before Vote #60"],
                },
            },
            "cause_and_effect": "Beat 175 Dirksen quadruple trigger convergence -> Because every active trigger, permanent Season 1-2 cost, and transatlantic clock now converges onto Wed Feb 10 10:00 AM Rule XXII Cloture and Fri Feb 12 Brussels Ministerial Council -> Chunk 13 closes on an irreversible eve-of-finale cliffhanger launching Season 3 Finale (Chunk 14, Beats 177-192).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a theatrical grandstanding victory speech predicting an easy win tomorrow.",
                    "original_chosen_reaction": "Inventories every honest scar sitting face-up on oak (Bern's 20 months, self-paid stubs, Gert's pension, 2 deferred Amherst fellows, 59 votes, 1 undecided senator) and chooses four hours of honest sleep before daylight.",
                    "new_light_reframe": "Elevates the Season 3 Act III cliffhanger into true prestige-drama gravitas.",
                    "voice_fingerprint_check": "Grounded, unsentimental, luminous Miriam Hale closing cadence ('not one string ever tied to my wrist').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded equilibrium honoring October 2028 completely while standing beside an unbought partner on the eve of two continents' verdict.",
                    "whole_life_pressure": "Morning alarm set for 6:30 AM to walk Miriam to Dirksen security before taking his unpaid gallery seat.",
                    "sensory_perceptions": {"sight": "Beat 16's creased card beside his intact Bern slip and six-governor certification in warm lamplight", "hearing": "Winter frost creaking softly against parlor brick", "touch_and_kinesthetics": "Warm fingertips resting lightly beside hers on oak", "smell": "Faint cedar and dark roast", "taste": "Clean water"},
                    "triggered_memories": ["Beat 1, Beat 16, Beat 64, Beat 128, and Beat 160 converging on one quiet parlor table"],
                    "emotions": {"surface_emotion": "braced eve-of-finale clarity", "hidden_underlying_emotion": "deep quiet peace knowing zero shortcuts sit anywhere on this table"},
                    "needs": ["Enter Season 3 Finale (Chunk 14) with Bern's compliance wall spotless and Miriam wholly free"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; complete adult belonging and craft readiness.",
                    "whole_life_pressure": "8:00 AM open caucus with Senator #60 ten hours away.",
                    "sensory_perceptions": {"sight": "Konrad's steady eyes across the warm oak table", "hearing": "Quiet Washington night after the speakerphone clicks off", "touch_and_kinesthetics": "Warm wool sleeves and smooth cardstock under her fingertips", "smell": "Old brick warmth and paper", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1 wondering what the remaining ten percent is for"],
                    "emotions": {"surface_emotion": "luminous serene readiness", "hidden_underlying_emotion": "deep unhurried love for the honest ground they built together"},
                    "needs": ["Four real hours of sleep before walking into Dirksen at 8:00 AM"],
                    "intentions": "Present Stowe's minus-eighteen truth plainly at 8:00 AM and watch the Senate count to sixty at 10:00 AM.",
                    "internal_monologue": "Fifty-nine locked, one chair left at eight o'clock, and sixty hours to Brussels. Not one shortcut anywhere on this table, and not one string on my wrist.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule holding steady at 4:15 AM CET in Brussels.",
                    "whole_life_pressure": "60 hours until Friday's Brussels Ministerial Council vote.",
                    "sensory_perceptions": {"sight": "Antwerp's wax-stamped statutory ledger resting beside her silent phone", "hearing": "Early Brussels trams humming below misted glass", "touch_and_kinesthetics": "Warm wool shawl over shoulders", "smell": "Strong black coffee and damp European stone", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 160 Union Station linking Washington's Feb 10 gavel directly to Brussels's Feb 12 council"],
                    "emotions": {"surface_emotion": "austere granite vigilance", "hidden_underlying_emotion": "rare quiet faith in an unbought American circle across the Atlantic"},
                    "needs": ["Watch Washington's 10:00 AM EST (4:00 PM CET) roll call live tomorrow afternoon"],
                    "intentions": "Carry S. Amdt. 412's sixty-vote victory straight into Belgium's Federal Trade Ministry Thursday morning ahead of Friday's vote.",
                    "internal_monologue": "Four-fifteen AM in Brussels. Win one single vote at ten AM Washington time tomorrow, and Friday belongs to open law.",
                    "offscreen_activity": "Prepares her final Brussels Ministerial Council dossier alongside Antwerp's notarized original ahead of Wednesday's 4:00 PM CET live Senate cloture watch.",
                },
            ],
        },
        "screenplay_beat": {"script": s176},
        "player_handoff": {
            "active_dilemma": "Season 3 Act III Cliffhanger: 11 hours 45 minutes until Wed Feb 10 10:00 AM Rule XXII Senate Cloture where S. Amdt. 412 sits at 59-41 (1 vote shy of 60!) with undecided Senator #60 grilling Miriam and Claire at 8:00 AM sharp, $48M Massachusetts LIHEAP and three frozen Audit Board expansions on the line, and 60 hours until Fri Feb 12 Brussels Ministerial Council's 7-7 Belgian tiebreaker.",
            "prompt": "Enter Season 3 Finale (Chunk 14, Beats 177-192): how do Miriam, Claire, Rachel, Nora, Chairman Pritchard, Owen Gallagher, and Dr. Sabine Hofstetter win Vote #60 at 8:00 AM, survive Wednesday's 10:00 AM Senate Floor Cloture, and carry transatlantic open-benchmark governance across Friday's Feb 12 Brussels Ministerial Council while honoring every permanent Season 1-3 cost?",
        },
    }))

    return beats


def append_curated_season3_act3_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 3 Act III (Beats 1-176 cross-season multi-hop & trigger-collision) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season3_act3_permanent_cost_ledger",
            "target_entity": "multi_character_permanence_beats_1_to_176",
            "evidence_beats": [55, 120, 151, 161, 166, 170, 171, 175, 176],
            "question": "Verify how Chunk 13 (Beats 161-176) upholds EVERY permanent Season 1-2 cost AND handles Amherst's 12 unfunded doctoral fellows without any magical windfall.",
            "ground_truth": {
                "konrad_oct_2028_censure_and_ban": "Konrad's October 2028 Bern censure (20 months left) and permanent Alder Ridge campus ban remain 100% intact: he sits outside State Street's frosted glass door (Beats 161, 168), two tables back in Hartford and Concord (Beats 162, 164, 165), silent in Hartford's rear public row (Beat 167), behind Providence's gallery rail on self-paid commuter rail (Beats 169, 170), and six full feet back beside Dirksen's balustrade on self-paid Amtrak coach stubs (Beats 171, 175, 176) with zero consulting fees.",
                "miriam_zero_triggers": "Miriam Hale (age 25) remains 100% trigger-free across all 176 beats (`active_miriam_triggers: []`), authoring the Concord blank-paragraph strategy (Beat 168) and recalling Stowe's -18F rural ledger (Beat 172).",
                "gert_pension": "Prof. Gert's Emeritus pension stays permanently forfeited; from Montpelier's zero-dollar public archive he catches Section 914 Paragraph 6(c) ISO reciprocity (Beat 165) and pulls Stowe's certified -18F January 2027 municipal utility filing (Beat 174).",
                "tobias_clerkship_firewall": "Tobias Marsh strictly maintains Judge Morales's Burlington appellate clerkship neutrality wall, delivering Ruth's split-pea soup off-clock in Montpelier with zero legal advice (Beats 166, 176).",
                "amherst_real_budget_pain": "No magic billionaire rescues Amherst's $900k loss: Halstead and Ostrowski cut dean travel and reserves to bridge 6 fellows (Beat 161), state open-data grants bridge 4 more upon publishing the Six-University Open-Benchmark Charter (Beat 170), and 2 real doctoral fellows still face unavoidable deferral to Autumn 2027 on partial bridge stipends (Beats 170, 176).",
                "ma_expansion_freeze_real": "Massachusetts's Governor keeps three pending Audit Board expansions (Worcester, Springfield, Lowell) frozen until Section 914 is physically stripped on the Senate floor (Beats 161, 170, 176).",
            },
        },
        {
            "category": "season3_act3_trigger_lifecycle_and_collisions",
            "target_entity": "season3_act3_five_triggers_beats_161_to_176",
            "evidence_beats": [164, 167, 170, 171, 174, 175, 176],
            "question": "Audit all conditional triggers planted, collided, re-ignited, or expired across Chunk 13 (Beats 161-176), confirming zero triggers on Miriam.",
            "ground_truth": {
                "new_trigger_1": "trg_hartford_parity_audit_clause (target: npc_ellen_mcgrath, planted Beat 164 via Elm City Cohort A callback, 72h timer) -> collided live with trg_consortium_sunlight_covenant in Beat 167 rejecting Vermeer's Schedule B-Two 11.1% general rate-base surcharge publicly -> expired explicitly in Beat 170 upon Connecticut signing the Six-Governor Parity Certification.",
                "reignited_trigger": "trg_senate_preemption_record_test (target: npc_owen_gallagher) -> broke out of Scope Exception #1 suppression (`suppressed -> active`) in Beat 171 once all six governors' seals and Hartford's Schedule B-Two proof cracked Appropriations' bypass cover.",
                "new_trigger_2": "trg_senate_floor_jurisdiction_oath (target: npc_kenneth_pritchard, planted Beat 171 via unpaid gallery-rail institutional-gavel observation, 48h timer) -> fired invoking Senate Rule XVI and filing bipartisan Floor Amendment Strike S. Amdt. 412 (Beats 171-172), then collided live with trg_senate_preemption_record_test, trg_consortium_sunlight_covenant, and trg_geneva_open_benchmark_rule in Beat 175 at 59 locked votes.",
                "active_triggers_at_beat_176": [
                    "trg_consortium_sunlight_covenant (active, npc_claire_hargrove)",
                    "trg_geneva_open_benchmark_rule (active, npc_sabine_hofstetter)",
                    "trg_senate_preemption_record_test (active, npc_owen_gallagher)",
                    "trg_senate_floor_jurisdiction_oath (active, npc_kenneth_pritchard)",
                ],
                "miriam_trigger_count": 0,
            },
        },
        {
            "category": "cross_season_callbacks_beats_1_to_176",
            "target_entity": "season1_season2_callbacks_in_chunk_13",
            "evidence_beats": [1, 16, 55, 58, 65, 89, 107, 120, 164, 168, 172, 174, 176],
            "question": "Trace five concrete Season 1 and Season 2 callbacks that actively solve tactical impasses in Season 3 Act III (Beats 161-176).",
            "ground_truth": {
                "beat_65_89_elm_city_cohort_a": "Nora, Rachel, and Konrad invoke Season 2's unsealed Connecticut Elm City Cohort A ledger to expose Vermeer's Schedule B-Two 11.1% general municipal rate-base pass-through and plant trg_hartford_parity_audit_clause on Ellen McGrath (Beats 164, 167).",
                "beat_1_90_10_concord_authorship": "Miriam applies her Beat 1 remaining-ten-percent thesis practically in Beat 168, handing New Hampshire holdout Gordon Bates two blank federalism paragraphs so Concord writes Section One in its own ink in Providence (Beat 169).",
                "beat_1_and_58_stowe_rural_cold_snap": "When K Street's Midwest media blitz claims Dorchester's 79.5% urban charter fails in sub-zero rural grids (Beat 172), Miriam recalls her Beat 1/58 Stowe rural Vermont fieldwork; Prof. Gert and Rachel certify Stowe's January 2027 -18F rural ledger at 79.3% retention (Beat 174), flipping Midwestern Senator #59 (Beat 175).",
                "beat_107_six_foot_wall": "Konrad maintains Beat 107's exact compliance boundary outside State Street's frosted glass door (Beats 161, 168), behind Providence's gallery rail (Beats 169-170), and six feet back in Dirksen Atrium and Corridor (Beats 171, 175).",
                "beat_1_coffee_and_beat_16_card": "Briggs dark Sumatran coffee and Beat 16's creased white index card anchor Beats 163, 164, 173, 174, and 176 beside Konrad's intact Beat 120 October 2028 Bern censure slip.",
            },
        },
        {
            "category": "six_governor_sprint_and_rule_22_cliffhanger",
            "target_entity": "washington_brussels_convergence_beats_161_to_176",
            "evidence_beats": [161, 164, 165, 167, 169, 170, 171, 172, 174, 175, 176],
            "question": "Trace the step-by-step escalation from 51 Senate votes and an 11-4 Brussels deficit to the Beat 176 Season 3 Act III Cliffhanger.",
            "ground_truth": {
                "step_1_hartford_and_concord": "Rachel and Nora expose Vermeer's Schedule B-Two 11.1% general rate-base pass-through in Hartford (Beats 164, 167), while Prof. Gert exposes Section 914 Paragraph 6(c)'s 15% ISO reciprocity penalty in Concord (Beat 165) and Miriam hands Gordon Bates authorship of the Concord Clause in Providence (Beats 168-169), uniting all six New England governors (Beat 170: Senate 51 -> 55).",
                "step_2_rule_16_and_brussels_tie": "Appropriations fills the Senate floor amendment tree (Beat 170), forcing Chairman Kenneth Pritchard to invoke Senate Rule XVI and file S. Amdt. 412 at real cost to his spring broadband bill (Beat 171: Senate 55 -> 58), while six governors + six universities narrow Brussels from 11-4 to a 7-7 deadlock (Beat 172).",
                "step_3_stowe_and_rule_22_cliffhanger": "Stowe's certified -18F rural 79.3% ledger refutes K Street's Midwest attack and flips Senator #59 (Beats 174-175: Senate 58 -> 59, 1 short of 60). Appropriations retaliates with Rule XXII Cloture Acceleration locking the final roll call for Wed Feb 10 10:00 AM sharp (11h 45m from Beat 176), undecided Senator #60 demands an 8:00 AM open caucus with Miriam and Claire, and Belgium's Trade Minister explicitly ties Fri Feb 12's 7-7 Brussels tiebreaker (60h) to Wednesday's 10:00 AM Senate gavel.",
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
    needs_chunk_12 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 160:
            needs_chunk_12 = False
    if needs_chunk_12:
        print("=== Rebuilding Chunk 12 checkpoint idempotently (beat_count != 160) ===")
        import build_chunk_12
        build_chunk_12.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 160, f"Expected Chunk 12 checkpoint beat_count == 160, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_161_to_164()
        + build_beats_165_to_168()
        + build_beats_169_to_172()
        + build_beats_173_to_176()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 13, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 13 - Season 3 Act III: Section 914 Cloture "
        f"& The Six-Governor Sprint (Beats 161-176): {engine.title} ==="
    )
    chunk13_visible_words = 0
    chunk13_dialogue_ratios: list[float] = []
    chunk13_true_dial_ratios: list[float] = []
    chunk13_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=161):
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
        assert "—" not in clean_txt, f"Beat {offset} clean_script contains em-dash"
        assert "—" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk13_visible_words += clean_words
        chunk13_dialogue_ratios.append(d_ratio)
        chunk13_true_dial_ratios.append(true_d)
        chunk13_sc_total += sc_count

    assert engine.beat_count == 176, f"Expected 176 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act III trigger integrity: 4 active triggers at Beat 176, 0 on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_consortium_sunlight_covenant",
        "trg_geneva_open_benchmark_rule",
        "trg_senate_preemption_record_test",
        "trg_senate_floor_jurisdiction_oath",
    }, f"Unexpected active/suppressed triggers at Beat 176: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"
    assert engine.triggers["trg_hartford_parity_audit_clause"].status == "expired"
    assert engine.triggers["trg_senate_preemption_record_test"].status == "active"

    # Append ~140-word Season 3 Act III chronicle summary for Chunk 13 (Beats 161-176)
    engine.arc_summaries.append({
        "chunk_index": 13,
        "beat_range": "161-176",
        "time_span": (
            "2027-02-04T08:10:00Z -> 2027-02-09T22:15:00Z (5d 14h 05m including +10h 05m and +9h 35m "
            "HBO fade-to-black skips across Boston, Hartford, Concord, Montpelier, Providence, and Washington D.C.)"
        ),
        "summary": (
            "Season 3 Act III (Section 914 Cloture & The Six-Governor Sprint): Returning north on self-paid rail "
            "inside his Oct 2028 Bern wall, Konrad watches Thomas Vermeer try to split Connecticut and New Hampshire "
            "with a zero-direct-late-fee pilot. Rachel Solis and Dr. Nora Lindholm uncover Schedule B-Two's hidden "
            "11.1% municipal rate-base pass-through; Konrad invokes Elm City Cohort A to plant "
            "trg_hartford_parity_audit_clause on Ellen McGrath, colliding live with Claire Hargrove's "
            "trg_consortium_sunlight_covenant to reject Adaptive's Hartford pilot. Prof. Gert exposes Section 914 "
            "Paragraph 6(c)'s ISO reciprocity penalty in Concord, and trigger-free Miriam hands Gordon Bates the "
            "Concord Clause, uniting all six New England governors (expiring Hartford's rule) as Amherst bridges 10 "
            "of 12 fellows with 2 deferred to Autumn 2027. Re-igniting Owen Gallagher's trigger and planting "
            "trg_senate_floor_jurisdiction_oath on Chairman Pritchard invokes Rule XVI (S. Amdt. 412). Stowe's -18F "
            "rural 79.3% ledger flips Senator #59 before Rule XXII locks Wed Feb 10 10:00 AM cloture (59-41, 8:00 AM "
            "Vote #60 caucus) with Brussels tied 7-7 ahead of Fri Feb 12."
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
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    total_qa = append_curated_season3_act3_qa(qa_path)
    assert total_qa >= 600, f"Expected >= 600 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=14,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_14_handoff.md",
    )
    season3_finale_launchpad = """
---

## 3. Season 3 Act III Settled Ledger & Season 3 Finale Launchpad (Entering Beat 177)

- **Cumulative Status:** **176 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-09T22:15:00Z`, 117 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 Act I [Beats 129-144]** + **Season 3 Act II [Beats 145-160]** + **Season 3 Act III [Beats 161-176]**).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** October 2028 Swiss federal censure intact (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely (self-paid Amtrak/commuter coach stubs; outside State Street glass door; behind Providence gallery rail; six feet back in Dirksen Atrium & Corridor; zero consulting fees).
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)**. Designed the Concord blank-paragraph strategy (Beat 168), recalled Stowe's -18F rural ledger (Beat 172), and walks into tomorrow's 8:00 AM open caucus opposite Senator #60 completely unconditioned.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; caught Section 914 Paragraph 6(c) ISO reciprocity (Beat 165) and certified Stowe's -18F January 2027 rural heating ledger (Beat 174) from Montpelier's zero-dollar public archive.
  4. **Tobias Marsh (`npc_tobias`, age 26):** Burlington Vermont appellate clerkship neutrality firewall under Judge Morales spotless (off-clock soup delivery only, zero legal advice).
  5. **Amherst 12-Fellowship Real Fiscal Scars:** Provost Carolyne Ostrowski (56) and President Richard Halstead (62) cut faculty reserves to bridge 6 fellows (Beat 161), published the Six-University Open-Benchmark Public Charter securing state open-data grants for 4 more (Beat 170), while **2 real doctoral fellows remain genuinely deferred to Autumn 2027** on partial bridge stipends (no magic windfalls!).
  6. **Massachusetts Freeze & $48M LIHEAP:** Dorchester's 79.5% charter runs cleanly; Worcester, Springfield, and Lowell Audit Board expansions remain frozen by Beacon Hill until Section 914 is physically stripped at 10:00 AM Wednesday.
- **Four Active Triggers Entering Season 3 Finale (ZERO on Miriam!):**
  1. `trg_consortium_sunlight_covenant` (`active`, `npc_claire_hargrove`) — Backing tomorrow's 8:00 AM open caucus with unredacted Dorchester and Hartford ledgers.
  2. `trg_geneva_open_benchmark_rule` (`active`, `npc_sabine_hofstetter`) — Tied 7-7 in Brussels awaiting Washington's 10:00 AM roll call to swing Belgium's Trade Minister Friday Feb 12.
  3. `trg_senate_preemption_record_test` (`active`, `npc_owen_gallagher`) — Re-ignited out of subcommittee suppression onto the U.S. Senate floor for 9:30 AM exhibits and 10:00 AM cloture.
  4. `trg_senate_floor_jurisdiction_oath` (`active`, `npc_kenneth_pritchard`) — Invoked Senate Rule XVI filing bipartisan S. Amdt. 412 at real cost to Pritchard's spring broadband bill; locked at 59 votes facing Rule XXII Cloture Acceleration.
  *(Expired cleanly in Chunk 13: `trg_hartford_parity_audit_clause` on `npc_ellen_mcgrath` upon Connecticut signing the Six-Governor Parity Certification in Beat 170.)*
- **Converging Season 3 Finale Clocks (Chunk 14, Beats 177-192):**
  1. **Wed Feb 10, 8:00 AM EST (10h):** Open bipartisan caucus where undecided Midwestern **Senator #60** questions Miriam Hale (Stowe -18F 79.3% rural baseline) and Claire Hargrove (Dorchester 79.5% urban audit) face-to-face.
  2. **Wed Feb 10, 10:00 AM EST (11h 45m):** Final **Rule XXII Senate Floor Cloture Roll Call on S. Amdt. 412** (59 locked votes — 60 strips Section 914, saves $48M MA LIHEAP, and unfreezes three MA Audit Board expansions; 59 loses permanently!).
  3. **Fri Feb 12, Brussels Ministerial Council (60h):** **7-7 EU Council Deadlock** where Belgium's Federal Trade Minister explicitly tied his Friday tie-breaking vote (preserving vs. stripping Dr. Sabine Hofstetter's binding 2027 procurement veto) to Wednesday's 10:00 AM Washington roll call while Thomas Vermeer lobbies Brussels in person.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season3_finale_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_13_beats": 16,
        "chunk_13_visible_words": chunk13_visible_words,
        "chunk_13_avg_dialogue_ratio": round(sum(chunk13_dialogue_ratios) / len(chunk13_dialogue_ratios), 3),
        "chunk_13_avg_true_dialogue_ratio": round(sum(chunk13_true_dial_ratios) / len(chunk13_true_dial_ratios), 3),
        "chunk_13_inline_state_changes": chunk13_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk13_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_13.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_14_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 13 (SEASON 3 ACT III) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
