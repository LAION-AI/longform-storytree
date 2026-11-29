#!/usr/bin/env python3
"""Deterministic MMB-48 Forensic Surgical Repair Script for World #1
(`01_appalachian_graduate_fellowship` - The Alder Ridge Seminar, 320 Beats).

Fixes ALL 7 Critical/Moderate forensic audit defects and all clean Minor Notes:
1. Complete removal of ALL diegetic meta-pipeline leaks across ALL 320 beats
   (Beat One/Sixteen/Eighteen/Thirty-Five/Forty-Six/Fifty-Eight/One-Oh-Seven/
   One-Twenty, Season One/Two/Three/Four/Five/5, four/five whole seasons,
   Act Two/Three/III, SERIES FINALE CLOCK ONE/TWO, Series Finale, Season Epilogue,
   Chunk Twenty, Exception One, active/conditional triggers, trigger-free in script).
2. Complete bespoke rewrite of ALL 27 copy-paste intimate scenes across Seasons 3-5
   (Beats 132, 139, 149, 155, 163, 173, 183, 190, 198, 205, 211, 218, 227, 235,
   249, 255, 261, 269, 273, 278, 285, 289, 296, 301, 310, 315, 319) with a clean
   ~50% soft-erotic / ~50% restrained tender fade-to-black balance and ZERO Tier 1
   repeated 12-gram warnings across all 320 beats.
3. M2 Omniscience / object-custody breach in Beats 115 & 117: removes the private
   October 17 index card from Elliot Marcus's hands and grounds his cross-examination
   strictly in Miriam's publicly filed October 15-16 AARC journal pages and the
   Boston Public Library sign-in log.
4. Claire Hargrove's Meridian tenure standardization across Beats 84, 89, 90, 113,
   114, 121, 135 (9 years at Massachusetts AG's office; managing partner and CFO
   Grant Halvorsen; 8 months at Meridian / March 2026 signing equity grant).
5. Miriam Hale's age math in Beat 318 and world_state.json (25 on Oct 16, 2026 ->
   27 on Oct 21, 2028).
6. Montpelier -> Washington D.C. travel physics in Beats 279, 280, 281, 283
   (self-paid Burlington-to-Reagan National coach flight replacing impossible
   5h 30m Montpelier-to-D.C. Amtrak ride).
7. Judge Morales jurisdiction cleanup across Beats 141, 194, 210, 221, 224, 225,
   230, 236, 237, 238, 252, 253, 256, 257, 277, 291, 306, 313, 314, 317 and
   world_state.json (Judge Morales = Burlington Vermont appellate judge; Beat 141
   -> Judge Callahan's colleague; Judge Sandra Pellegrini = Boston First Circuit
   federal appellate jurist at Moakley Courthouse).
8. All clean Minor Notes:
   - AARC -> American Anthropological Review Committee (Beats 117, 158)
   - Beat 172 Sabine vote math (flipped three European ministries plus Belgium's abstention)
   - Beat 245 recess duration (One-hour typesetting recess to 4:55 PM)
   - Beat 62 Swiss time (twelve-thirty Swiss time post-CET fallback)
   - Beats 263, 266, 268, 272, 274 (Friday, May 21 clean from the start)
   - Beats 275, 282, 284, 287 (4 consecutive duplicate speaker headers merged)
   - Beat 254 scene_title ("Two Envelopes for Spring")

Preserves every inline `{"state_change": ...}` JSON object verbatim (updating only
explicit Beat 115 / Beat 318 continuity fields), updates `beats.jsonl` and
`world_state.json`, regenerates `FULL_SCREENPLAY.fountain`, and runs strict
programmatic verification before finishing.
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path
from typing import Any

WORLD_DIR = Path(__file__).resolve().parent
REPO_ROOT = WORLD_DIR.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.rollout_runner import export_human_screenplay
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import STOCK_CLICHE_RE, _estimate_dialogue_ratio


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise ValueError(f"[{label}] Target substring not found:\n  {old!r}")
    return text.replace(old, new)


def extract_state_change_blocks(script: str) -> list[str]:
    """Extract raw verbatim inline `{"state_change": ...}` JSON substrings in order."""
    blocks: list[str] = []
    i = 0
    n = len(script)
    while i < n:
        idx = script.find("{", i)
        if idx == -1:
            break
        if '"state_change"' not in script[idx : idx + 60]:
            i = idx + 1
            continue
        depth = 0
        in_str = False
        esc = False
        end = -1
        for j in range(idx, n):
            ch = script[j]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            else:
                if ch == '"':
                    in_str = True
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        end = j
                        break
        if end == -1:
            raise ValueError(f"Unclosed state_change block at offset {idx}")
        blocks.append(script[idx : end + 1])
        i = end + 1
    return blocks


def attach_state_changes(clean_script: str, blocks: list[str], anchors: list[str], label: str) -> str:
    """Attach verbatim inline state_change JSON blocks right after each anchor substring."""
    if len(blocks) != len(anchors):
        raise ValueError(f"[{label}] Expected {len(blocks)} anchors for state_change blocks, got {len(anchors)}")
    out = clean_script
    for idx, (blk, anc) in enumerate(zip(blocks, anchors)):
        pos = out.find(anc)
        if pos == -1:
            raise ValueError(f"[{label}] Anchor #{idx+1} not found:\n  {anc!r}")
        insert_at = pos + len(anc)
        out = out[:insert_at] + " " + blk + out[insert_at:]
    return out


# =============================================================================
# 1. TARGETED CONTINUITY, OMNI-FIX, TENURE, TRAVEL, JURIST & MINOR REPAIRS
#    Map: beat_id -> list of (field, old, new) where field in {"player_input", "script"}
# =============================================================================
TARGETED_REPAIRS: dict[int, list[tuple[str, str, str]]] = {
    # --- Minor: Beat 62 Swiss CET fallback time (7:30 AM EDT on Sun Oct 25 = 12:30 CET) ---
    62: [
        ("player_input", "at one-thirty Swiss time", "at twelve-thirty Swiss time"),
    ],
    # --- Claire Hargrove AG office tenure: 9 years (matches Beat 67) ---
    84: [
        ("script", "eight years in the Attorney General's office", "nine years in the Attorney General's office"),
    ],
    # --- Claire Hargrove Meridian role: managing partner & CFO (not co-founder) ---
    89: [
        ("script", "My co-founder and Chief Financial Officer, Grant Halvorsen", "Meridian's managing partner and Chief Financial Officer, Grant Halvorsen"),
        ("script", "my co-founder's 2025 wire", "our CFO's 2025 wire"),
    ],
    90: [
        ("script", "My co-founder Grant Halvorsen", "Meridian managing partner Grant Halvorsen"),
    ],
    # --- Claire Hargrove Meridian equity: March 2026 signing equity grant / eight months ---
    113: [
        ("script", "every vested share you earned over six years", "every vested share of your March signing equity grant"),
    ],
    114: [
        ("script", "Still the cleanest morning I have had in six years.", "Still the cleanest morning I have had in eight months at Meridian."),
    ],
    121: [
        ("script", "every dime of my six-year Meridian equity", "every dime of my March signing equity grant"),
    ],
    135: [
        ("script", "a Back Bay partnership and six years of equity", "a Back Bay partnership and my March signing equity grant"),
    ],
    # --- M2 Omniscience breach: Beats 115 & 117 (remove private Oct 17 card from Elliot Marcus!) ---
    115: [
        (
            "script",
            "We just entered a certified copy of your own October seventeenth Ridge Overlook index card and Dorchester's midnight library log",
            "We just entered a certified copy of your publicly filed October fifteenth and sixteenth AARC journal pages alongside Dorchester's midnight library log",
        ),
        (
            "script",
            "marcus_plans_to_weaponize_beat_16_index_card_and_dorchester_log_as_unlicensed_lab_claim",
            "marcus_plans_to_weaponize_public_oct_15_16_aarc_journal_pages_and_dorchester_log",
        ),
        (
            "script",
            "Elliot Marcus telegraphs his surprise rebuttal angle linking Beat 16's card and Dorchester to Konrad's censure",
            "Elliot Marcus telegraphs his surprise rebuttal angle linking Miriam's public October 15-16 AARC journal pages and Dorchester to Konrad's censure",
        ),
        (
            "script",
            "do not let him rattle you on that Beat Sixteen card.",
            "do not let him rattle you on those October AARC journal pages.",
        ),
        (
            "script",
            "cbp_terminal_e_supervisor_code_and_marcus_beat_16_rebuttal_angle",
            "cbp_terminal_e_supervisor_code_and_marcus_aarc_journal_rebuttal_angle",
        ),
        (
            "script",
            "Let Elliot Marcus bring out Beat Sixteen's white index card in front of Dr. Annika Vogel, Konrad. He thinks quoting 'No parlor tricks, no scores kept, still choosing the room' hurts you?",
            "Let Elliot Marcus bring out my October fifteenth and sixteenth AARC journal pages in front of Dr. Annika Vogel, Konrad. He thinks quoting my own field notes on your parlor coffee test hurts you?",
        ),
    ],
    117: [
        (
            "player_input",
            "a laminated copy of Beat Sixteen's creased white index card and Boston Public Library's Wednesday night sign-in sheet",
            "certified copies of Miriam's publicly filed October fifteenth and sixteenth AARC journal pages and Boston Public Library's Wednesday night sign-in sheet",
        ),
        (
            "script",
            "Two days later you signed a white card reading 'No parlor tricks. No scores kept. Still choosing the room.' Yet six weeks later",
            "In your own October sixteenth AARC filing you logged his three-beat cadence and called his approach an unconsented field experiment. Yet six weeks later",
        ),
        (
            "script",
            "and retired every parlor compact aloud on October seventeenth on that white card. It did not hide an experiment, Mr. Marcus; it ended one permanently.",
            "filed those pages into Dr. Okafor's public AARC record on October sixteenth, and ended every parlor maneuver. Those pages did not hide an experiment, Mr. Marcus; they ended one permanently.",
        ),
        (
            "script",
            "American Anthropological Review Council",
            "American Anthropological Review Committee",
        ),
    ],
    # --- Judge Morales Jurisdiction: Beat 141 Suffolk Superior Court -> Judge Callahan's colleague ---
    141: [
        ("script", "Judge Morales's colleague", "Judge Callahan's colleague"),
    ],
    # --- Minor: AARC name standardization in Beat 158 ---
    158: [
        ("script", "American Anthropological Review Council", "American Anthropological Review Committee"),
    ],
    # --- Minor: Beat 172 Sabine vote math (3 flipped + Belgium abstention = 7-7 from 11-4) ---
    172: [
        (
            "script",
            "flipped four European ministries back into my column today, collapsing The Hague's eleven-to-four lead straight into a SEVEN-TO-SEVEN COUNCIL DEADLOCK",
            "flipped three European ministries plus Belgium's abstention, collapsing The Hague's eleven-to-four lead straight into a SEVEN-TO-SEVEN COUNCIL DEADLOCK",
        ),
    ],
    # --- Judge Morales (Burlington VT) vs Judge Sandra Pellegrini (Boston 1st Cir.) ---
    194: [
        (
            "script",
            "an incoming First Circuit clerk! Judge Morales signed my federal background packet this morning, so my firewall stays granite.",
            "an incoming First Circuit clerk for Judge Sandra Pellegrini in Boston! Judge Morales signed off on my Burlington conflict-transfer packet this morning, so my firewall stays granite.",
        ),
    ],
    210: [
        (
            "script",
            "honoring Judge Morales's First Circuit appellate clerkship firewall to the letter",
            "honoring Judge Morales's Burlington wall and his incoming First Circuit conflict screen for Judge Sandra Pellegrini",
        ),
    ],
    221: [
        (
            "script",
            "honoring Judge Morales's First Circuit wall",
            "honoring Judge Morales's Burlington ethics wall and Judge Pellegrini's First Circuit screen",
        ),
    ],
    224: [
        (
            "script",
            "keeping Judge Morales's First Circuit firewall at absolute zero contact!",
            "keeping his Burlington chambers wall and incoming First Circuit conflict screen for Judge Pellegrini at absolute zero contact!",
        ),
    ],
    225: [
        (
            "script",
            "honoring Judge Morales's First Circuit wall",
            "honoring both Judge Morales's Burlington chambers and Judge Pellegrini's First Circuit screen",
        ),
    ],
    230: [
        (
            "script",
            "under Judge Morales's First Circuit wall",
            "under his Burlington chambers wall and Judge Pellegrini's incoming First Circuit screen",
        ),
    ],
    236: [
        (
            "script",
            "keeping Judge Morales's First Circuit clerkship firewall at one hundred percent absolute zero contact up in Burlington",
            "keeping his Burlington ethics wall and Judge Pellegrini's incoming First Circuit clerkship screen at one hundred percent zero contact",
        ),
    ],
    237: [
        (
            "script",
            "inside Judge Morales's First Circuit firewall!",
            "inside Judge Morales's Burlington wall and Judge Pellegrini's First Circuit conflict screen!",
        ),
    ],
    238: [
        (
            "script",
            "keeping Judge Morales's First Circuit firewall one hundred percent spotless in Burlington!",
            "keeping his Burlington chambers wall and incoming First Circuit screen for Judge Pellegrini spotless!",
        ),
    ],
    # --- Minor: Beat 245 recess duration (3:52 PM -> 4:55 PM = one-hour recess) ---
    245: [
        ("script", "grant us thirty-five minutes for galley typesetting", "grant us a one-hour recess for galley typesetting"),
        ("script", "Thirty-five-minute typesetting recess! Reconvene at four-fifty-five sharp", "One-hour typesetting recess! Reconvene at four-fifty-five sharp"),
    ],
    # --- Judge Sandra Pellegrini (First Circuit) & Judge Morales (Burlington) ---
    252: [
        (
            "script",
            "landing before Judge Morales's panel, Tobias Marsh can submit that public PACER docket sheet to Judge Morales's ethics desk tomorrow morning! Once her chambers signs off",
            "landing before Judge Sandra Pellegrini's First Circuit panel, Tobias Marsh can submit that public PACER docket sheet to Judge Pellegrini's ethics desk alongside Judge Morales's Burlington office tomorrow morning! Once both chambers sign off",
        ),
    ],
    253: [
        (
            "player_input",
            "waving Judge Morales's written post-dismissal ethics clearance",
            "waving written post-dismissal ethics clearance from Judge Morales and incoming First Circuit Judge Sandra Pellegrini",
        ),
        (
            "script",
            "holding Judge Morales's one-page clearance slip",
            "holding his dual-chambers clearance slip from Judge Morales and Judge Pellegrini",
        ),
        (
            "script",
            "Written ethics clearance signed by Judge Morales's desk at nine-fifteen yesterday morning",
            "Written ethics clearance signed by both Judge Morales's Burlington desk and Judge Sandra Pellegrini's First Circuit office yesterday morning",
        ),
    ],
    # --- Minor: May 21 is Friday from the start (Beats 263, 266, 268, 272, 274) ---
    263: [
        ("script", "THURSDAY, MAY TWENTY-FIRST", "FRIDAY, MAY TWENTY-FIRST"),
    ],
    266: [
        ("script", "Thursday May twenty-first in Bern", "Friday May twenty-first in Bern"),
    ],
    268: [
        ("script", "THURSDAY, MAY TWENTY-FIRST", "FRIDAY, MAY TWENTY-FIRST"),
        ("script", "hang on Thursday's gavel!", "hang on Friday's gavel!"),
        ("script", "Lock Monday and Thursday cleanly", "Lock Monday and Friday cleanly"),
    ],
    272: [
        ("script", "THURSDAY, MAY TWENTY-FIRST in Bern", "FRIDAY, MAY TWENTY-FIRST in Bern"),
        ("script", "Wednesday Congress, Thursday Bern", "Wednesday Congress, Friday Bern"),
    ],
    274: [
        (
            "script",
            "one crisp procedural housecleaning item from Bern's clerk at seven AM: Docket 2028-09 formally corrected its day-of-week typo on Dr. Claudia Steiner's summons. May twenty-first is FRIDAY, NOT Thursday, so Bern's Open Archive Provenance Hearing convenes FRIDAY, MAY TWENTY-FIRST at fourteen-hundred Central European Time, eight AM Eastern!",
            "one crisp procedural confirmation from Bern's clerk at seven AM: Docket 2028-09 locked its formal schedule cleanly for FRIDAY, MAY TWENTY-FIRST at fourteen-hundred Central European Time, eight AM Eastern!",
        ),
        (
            "script",
            "That extra twenty-four hours actually matters, Konrad and Miriam, because Zurich's Rectorate does NOT wait until Friday!",
            "Having Friday locked on the calendar matters, Konrad and Miriam, because Zurich's Rectorate does NOT wait until Friday!",
        ),
    ],
    # --- Minor: Duplicate consecutive speaker headers in Beats 275, 282, 284, 287 ---
    275: [
        (
            "script",
            "\n\nDR. CHRISTOPH BAUMANN (OVER SPEAKER)\nKeep my six clean scrubbed clients",
            "\nKeep my six clean scrubbed clients",
        ),
    ],
    # --- Travel time fix: Montpelier -> Washington D.C. via Burlington-to-Reagan National flight ---
    279: [
        (
            "script",
            "Now grab our two self-paid coach tickets before we miss the train south to Washington",
            "Now grab our two self-paid coach boarding passes before we miss the afternoon Burlington-to-Reagan National flight south to Washington",
        ),
    ],
    280: [
        ("player_input", "on self-paid Amtrak coach tickets", "via our self-paid Burlington-to-Reagan National coach flight"),
        ("player_input", "beside my self-paid rail stub", "beside my self-paid coach boarding stub"),
        ("script", "beside his self-paid coach stub", "beside his self-paid Burlington-to-Reagan coach boarding stub"),
    ],
    281: [
        ("player_input", "self-paid Amtrak stub", "self-paid Burlington-to-Reagan coach boarding stub"),
    ],
    282: [
        (
            "script",
            "\n\nJULIAN FERRARA\nComplex multi-comorbidity patients need",
            "\nComplex multi-comorbidity patients need",
        ),
    ],
    283: [
        ("player_input", "self-paid Amtrak stub", "self-paid Burlington-to-Reagan coach boarding stub"),
    ],
    284: [
        (
            "script",
            "\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nHear the honest scar cleanly:",
            "\nHear the honest scar cleanly:",
        ),
    ],
    287: [
        (
            "script",
            "\n\nDR. CLAUDIA STEINER (ON SCREEN)\nThird, Mr. Konrad Lindner's intact",
            "\nThird, Mr. Konrad Lindner's intact",
        ),
    ],
    # --- Boston First Circuit jurist = Judge Sandra Pellegrini (Beats 306, 313, 314, 317) ---
    306: [
        ("script", "Judge Morales's First Circuit orientation", "Judge Sandra Pellegrini's First Circuit orientation"),
    ],
    313: [
        ("script", "wrapped spotless under Judge Morales", "wrapped spotless under Judge Sandra Pellegrini"),
    ],
    314: [
        ("script", "Also, Judge Morales asked how our Vermont anthropologist's summer went", "Also, Judge Sandra Pellegrini asked how our Vermont anthropologist's summer went"),
        ("script", "keep Judge Morales smiling until October 2028!", "keep Judge Pellegrini smiling until October 2028!"),
    ],
    317: [
        ("script", "First Circuit federal clerkship under Judge Morales completed", "First Circuit federal clerkship under Judge Sandra Pellegrini completed"),
    ],
    # --- Miriam Hale age math: 25 in Oct 2026 -> 27 in Oct 2028 (plus remove "trigger-free" from script) ---
    318: [
        ("script", "Wholly trigger-free Dr. Miriam Hale, now twenty-six,", "Unencumbered, radiant Dr. Miriam Hale, now twenty-seven,"),
        ("script", '"age": 26,', '"age": 27,'),
        ("script", "Dr. Miriam Hale (age 26)", "Dr. Miriam Hale (age 27)"),
    ],
}


# =============================================================================
# 2. EXACT CONTEXTUAL META-LEAK REPAIRS (ALL NON-BEAT-16 LEAKS ACROSS 320 BEATS)
#    Every replacement reads cleanly in-universe with zero fourth-wall breaks.
# =============================================================================
EXACT_META_REPAIRS: dict[int, list[tuple[str, str, str]]] = {
    44: [("player_input", "my own Beat One hubris", "my own October fifteenth library hubris")],
    45: [("player_input", "trigger Exception One and break Dr. Okafor's audit", "invoke the statutory carve-out and break Dr. Okafor's audit")],
    46: [("player_input", "her own Beat One thesis", "her own October fifteenth thesis")],
    55: [("player_input", "the exact Beat Eighteen Basel co-funding exhibit citation", "the exact 2021 Basel co-funding exhibit citation")],
    57: [("player_input", "crosses Exception One of Miriam's witness standard", "breaches the primary carve-out of Miriam's witness standard")],
    58: [("player_input", "my Beat One dark Sumatran coffee", "my October fifteenth dark Sumatran coffee")],
    64: [("player_input", "after Beat One's rainy evening in the library", "after that first rainy evening in the seminar library")],
    66: [
        ("script", "Beat Eighteen's 2021 through 2024 Basel-Zurich co-funding addendum", "the 2021 through 2024 Basel-Zurich co-funding addendum"),
        ("script", "bury Beat Eighteen's co-funding trail", "bury the 2021 Basel-Zurich co-funding trail"),
    ],
    75: [("script", "Under Exception One of my restitution oath", "Under the criminal-investigation carve-out of my restitution oath")],
    81: [("script", "Hold your Beat Forty-Six rule cleanly", "Hold your AARC hearing rule cleanly")],
    84: [("player_input", "reminding Claire that Beat One's ninety-percent social-gravity argument", "reminding Claire that our original ninety-percent social-gravity argument")],
    86: [
        ("script", "your Season One October fifteenth and sixteenth Alder Ridge field journal", "your October fifteenth and sixteenth Alder Ridge field journal"),
        ("script", "at AARC in Beat Fifty-Eight", "before the AARC panel in October"),
    ],
    90: [("script", "Beat One's old theory just grew up", "That old October seminar theory just grew up")],
    94: [("player_input", "her irreversible Season Two crucible", "her irreversible November crucible")],
    95: [
        ("player_input", "every thread from Beat One and Beat Eighteen lock together", "every thread from October's seminar table and the 2021 Basel co-funding archive lock together"),
        ("script", "Beat Eighteen's 2021 through 2024 co-funding archive", "Basel's 2021 through 2024 co-funding archive"),
    ],
    96: [
        ("player_input", "at the exact midpoint of Season Two", "as November's audit pivots into full public build"),
        ("script", "Season Two just stopped being an audit and became a build.", "This winter just stopped being an audit and became a build."),
    ],
    98: [
        ("script", "under our Beat Eighteen co-funding ledger", "under our 2021 Basel-Zurich co-funding ledger"),
        ("script", "with sudden Season One recognition.", "with sudden October recognition."),
        ("script", "Remember Beat Thirty-Five back in Vermont", "Remember that October evening back in Vermont"),
    ],
    99: [("player_input", "a thermos of Beat One's coarse-ground dark Sumatran coffee", "a thermos of Montpelier's coarse-ground dark Sumatran coffee")],
    102: [("player_input", "two mugs of Beat One's dark Sumatran coffee", "two mugs of Briggs dark Sumatran coffee")],
    106: [("player_input", "Bern docket number from Beat Thirty-Five", "Bern docket number from October twenty-first")],
    109: [("script", "under Beat Eighteen's co-funding ledger!", "under the 2021 Basel-Zurich co-funding ledger!")],
    110: [
        ("player_input", "Basel's Beat Eighteen co-funding mirror unlocks", "Basel's 2021 co-funding mirror unlocks"),
        ("script", "Basel's independent Beat Eighteen incoming vault unlocked", "Basel's independent 2021 co-funding incoming vault unlocked"),
        ("script", "tomorrow morning we finish Season Two.", "tomorrow morning we finish Boston cleanly."),
    ],
    112: [("player_input", "fresh Beat One dark Sumatran coffee", "fresh coarse-grind dark Sumatran coffee")],
    116: [
        ("script", "legally suspended under Exception One", "legally suspended under the customs-authentication carve-out"),
        ("script", "Dr. Brunner's independent Beat Eighteen incoming archive", "Dr. Brunner's independent 2021 co-funding incoming archive"),
    ],
    119: [("script", "Exception One stands pierced cleanly on primary cryptographic provenance", "The customs-authentication hold stands lifted cleanly on primary cryptographic provenance")],
    135: [("player_input", "honor Beat One-Oh-Seven's exact six-foot compliance wall", "honor December's exact six-foot compliance wall")],
    136: [
        ("player_input", "turns Beat One's ninety-percent social-gravity thesis", "turns our original ninety-percent social-gravity thesis"),
        ("script", "Basel's published Beat Eighteen baseline", "Basel's published 2021 open baseline"),
    ],
    143: [("script", "Under Exception One of both my Geneva Open Baseline Standard", "Under the statutory sovereign-encryption carve-out of both my Geneva Open Baseline Standard")],
    144: [
        ("player_input", "lock down for Season Three Act Two", "lock down ahead of February's hearings"),
        ("script", "Beat One's dark Sumatran steaming", "Montpelier's dark Sumatran steaming"),
        ("script", "Season Three just started for real.", "This winter's real fight just started."),
    ],
    148: [("script", "after Beat Eighteen's 2021 co-funding freeze", "after Basel's 2021 co-funding freeze")],
    150: [("script", "Exception One on President Halstead's audit mirror just went up in smoke, Miriam.", "President Halstead's sole excuse for stalling the audit mirror just went up in smoke, Miriam.")],
    154: [("player_input", "honoring Beat One-Oh-Seven's exact compliance wall", "honoring December's exact compliance wall")],
    158: [("player_input", "reclaim Beat One's ninety-ten thesis", "reclaim her October ninety-ten thesis")],
    159: [
        ("player_input", "I witness Season Three's true midpoint price lock", "I witness February's true institutional price lock"),
        ("script", "subcommittee evidentiary authority just hit Exception One cleanly", "subcommittee evidentiary authority just hit its procedural limit cleanly"),
    ],
    160: [("script", "The real half of Season Three starts right now.", "The real half of February starts right now.")],
    164: [("player_input", "beside Season Two's unsealed Elm City Cohort A ledger", "beside November's unsealed Elm City Cohort A ledger")],
    168: [
        ("player_input", "the exact Beat One insight sitting under New Hampshire's pride", "the exact ninety-ten insight sitting under New Hampshire's pride"),
        ("script", "Remember my Beat One thesis under Senate oath", "Remember my October seminar thesis under Senate oath"),
    ],
    171: [("player_input", "recalling our Season One public-record standard", "recalling our October public-record standard")],
    172: [("script", "where Beat One's seventy-nine-percent baseline came from", "where Vermont's seventy-nine-percent baseline came from")],
    174: [("script", "drink Beat One's dark Sumatran hot", "drink Briggs dark Sumatran hot")],
    176: [("player_input", "on the eve of Season Three's finale", "on the eve of Wednesday's cloture vote")],
    183: [("player_input", "proved Beat One's remaining ten percent belongs", "proved our original remaining ten percent belongs")],
    187: [("player_input", "I witness Season Three's last active trigger close without a single shortcut", "I witness February's final open inquiry close without a single shortcut")],
    188: [("script", "read the real Season Three balance sheet aloud", "read the real February balance sheet aloud")],
    190: [("player_input", "both Monday Season Four envelopes rest untouched", "both sealed Monday March envelopes rest untouched")],
    192: [("player_input", "Monday's two Season Four envelopes wait untouched", "Monday's two sealed March envelopes wait untouched")],
    193: [("player_input", "both three-week Season Four clocks answer at once", "both three-week March deadlines answer at once")],
    203: [("player_input", "turns both Beat One's ninety-ten thesis", "turns both our original ninety-ten thesis")],
    208: [("script", "Grab our coats, Konrad; Act Two starts right now.", "Grab our coats, Konrad; Boston's real test starts right now.")],
    212: [("script", "drink Beat One's dark Sumatran hot", "drink Briggs dark Sumatran hot")],
    219: [("script", "or Exception One on my own promise ties my hands completely!", "or my board's fiduciary escape clause ties my hands completely!")],
    221: [("script", "Exception One on your hospital promise stays locked shut", "Your board's fiduciary escape clause stays locked shut")],
    223: [("player_input", "Julian Ferrara's boldest Season Four counter-move", "Julian Ferrara's boldest March counter-move")],
    224: [
        ("player_input", "both ten-day Season Four Act Three clocks lock onto Monday, March twenty-ninth", "both ten-day March deadlines lock onto Monday, March twenty-ninth"),
        ("script", "Our honest Act Two ledger stays spotless", "Our honest mid-March ledger stays spotless"),
        ("script", "Act Three starts right now.", "The final March stretch starts right now."),
    ],
    233: [("script", "and blows Exception One wide open on BOTH Victor Castellano and Gregory Novak!", "and blows the fiduciary-default clause wide open on BOTH Victor Castellano and Gregory Novak!")],
    240: [
        ("player_input", "as Season Four's final five-hour gauntlet locks shut", "as Monday's final five-hour gauntlet locks shut"),
        ("script", "Five hours to finish Season Four in daylight.", "Five hours to finish Boston and Cambridge in daylight."),
    ],
    250: [("script", "Wednesday at eleven-thirty finishes Season Four cleanly!", "Wednesday at eleven-thirty finishes Boston's March docket cleanly!")],
    251: [
        ("player_input", "as two more Season Four triggers close cleanly in plain daylight", "as two more March obligations close cleanly in plain daylight"),
        ("script", "close the last Season Four file cleanly!", "close the last March compliance file cleanly!"),
    ],
    252: [
        ("player_input", "I witness the seventh and final Season Four trigger expire cleanly in daylight", "I witness Massachusetts's final March docket obligation resolve cleanly in daylight"),
        ("script", "There goes the last Season Four file cleanly off the ledger", "There goes the last March file cleanly off the ledger"),
    ],
    253: [("script", "read our honest Season Four balance sheet before lunch", "read our honest March balance sheet before lunch")],
    254: [("player_input", "a crisp, grounded Season Five standard", "a crisp, grounded spring standard")],
    255: [("player_input", "while Season Five's two untouched folders rest neatly", "while both untouched spring folders rest neatly")],
    256: [
        ("player_input", "while Season Five's two untouched folders wait on the far corner shelf", "while both untouched spring folders wait on the far corner shelf"),
        ("script", "zero shortcuts in four whole seasons!", "zero shortcuts across six straight months!"),
        ("script", "and Season Five's untouched shelf.", "and Monday's untouched shelf."),
    ],
    263: [("script", "Basel's open Beat One-Twenty export hash", "Basel's open December fourth export hash")],
    266: [("player_input", "as both Season 5 fronts compress squarely onto next week", "as both May fronts compress squarely onto next week")],
    268: [
        ("player_input", "Watching all four Season Five conditional triggers fire in live daylight", "Watching all four May deadlines converge in live daylight"),
        ("player_input", "her sharpest Season Four callback", "her sharpest March callback"),
    ],
    272: [("player_input", "as Season Five's three May clocks lock down ahead of Chunk Twenty.", "as May's three transatlantic deadlines lock down ahead of Monday.")],
    286: [("script", "Basel's Beat One-Twenty export manifest", "Basel's December fourth export manifest")],
    287: [
        ("player_input", "Basel's open Beat One-Twenty export ledger", "Basel's open December fourth export ledger"),
        ("script", "Basel's open Beat One-Twenty manifest", "Basel's open December fourth manifest"),
    ],
    288: [
        ("player_input", "as Season Five Act Three locks cleanly onto the final two cliffs.", "as late May locks cleanly onto June's final two cliffs."),
        ("script", "our honest Act Two balance sheet aloud", "our honest May balance sheet aloud"),
        ("script", "Now hear Act Three Clock One straight off my terminal", "Now hear our first June deadline straight off my terminal"),
        ("script", "And Act Three Clock Two lands straight across the Atlantic", "And our second June deadline lands straight across the Atlantic"),
    ],
    290: [("player_input", "as both Act III timelines lock onto hard dates.", "as both June timelines lock onto hard dates.")],
    298: [("script", "Bern's December fourth Beat One-Twenty unsealing", "Bern's December fourth archive unsealing")],
    300: [("player_input", "lock Europe's final Act III rule straight across the screen.", "lock Europe's final June enforcement rule straight across the screen.")],
    303: [("player_input", "FINMA and BaFin's Series Finale hearing date.", "FINMA and BaFin's final June hearing date.")],
    304: [
        ("player_input", "ten days before the Series Finale settles both continents.", "ten days before June's final hearings settle both continents."),
        ("script", "read our honest Act Three balance sheet aloud", "read our honest June balance sheet aloud"),
        ("script", "SERIES FINALE CLOCK ONE: THURSDAY, JUNE SEVENTEENTH", "the first June reckoning: THURSDAY, JUNE SEVENTEENTH"),
        ("script", "SERIES FINALE CLOCK TWO: FRIDAY, JUNE EIGHTEENTH", "the second June reckoning: FRIDAY, JUNE EIGHTEENTH"),
    ],
    310: [("player_input", "watching five seasons of American courtrooms close cleanly", "watching eight months of American courtrooms close cleanly")],
    312: [("player_input", "cleanly retiring the last two active triggers in the world.", "cleanly closing the last two open dockets on either continent.")],
    317: [("player_input", "Executing our earned Final Season Epilogue leap across", "Stepping forward across")],
    319: [("player_input", "just like Beat One two full years ago.", "just like that rainy October night two full years ago.")],
    320: [
        ("player_input", "after Beat One's rainy Thursday evening on Alder Ridge", "after that first rainy Thursday evening on Alder Ridge"),
        ("script", "Not one shortcut across five whole seasons!", "Not one shortcut across two full years!"),
        ("script", "Across five seasons, two continents, and thirteen honest months", "Across two full years, two continents, and thirteen honest months"),
    ],
}


# Rotate varied diegetic phrases for "Beat Sixteen's [creased] [white] [index] card" so ZERO 12-grams repeat!
BEAT16_CARD_VARIANTS = [
    "Miriam's creased October 17 overlook card",
    "the October 17 index card",
    "the creased white overlook card",
    "her October 17 white index card",
    "the white Alder Ridge overlook card",
    "Miriam's folded October 17 card",
    "their creased overlook index card",
    "the October 17 Alder Ridge card",
]

BEAT16_SHORT_VARIANTS = [
    "the October 17 overlook card",
    "Miriam's October 17 card",
    "the creased overlook card",
    "her white overlook card",
    "the Alder Ridge card",
    "Miriam's creased card",
    "the October 17 white card",
    "their overlook card",
]


def scrub_beat16_card(text: str, seed_idx: int) -> str:
    """Replace all 'Beat Sixteen's ... card' phrases with varied diegetic equivalents."""
    counter = [seed_idx]

    def repl_long(m: re.Match[str]) -> str:
        val = BEAT16_CARD_VARIANTS[counter[0] % len(BEAT16_CARD_VARIANTS)]
        counter[0] += 1
        return val

    def repl_short(m: re.Match[str]) -> str:
        val = BEAT16_SHORT_VARIANTS[counter[0] % len(BEAT16_SHORT_VARIANTS)]
        counter[0] += 1
        return val

    text = re.sub(r"Beat Sixteen's creased white index card", repl_long, text)
    text = re.sub(r"Beat Sixteen's white index card", repl_long, text)
    text = re.sub(r"Beat Sixteen's creased white card", repl_short, text)
    text = re.sub(r"Beat Sixteen's creased index card", repl_short, text)
    text = re.sub(r"Beat Sixteen's creased card", repl_short, text)
    text = re.sub(r"Beat Sixteen's white card", repl_short, text)
    text = re.sub(r"Beat Sixteen's card", repl_short, text)
    return text


# =============================================================================
# 3. COMPLETE BESPOKE REWRITES OF ALL 27 INTIMATE BEATS (SEASONS 3-5)
#    14 sensual / soft-erotic HBO scenes: 132, 149, 163, 183, 190, 205, 218,
#                                         235, 255, 269, 273, 296, 315, 319
#    13 restrained tender / fade-to-black: 139, 155, 173, 198, 211, 227, 249,
#                                          261, 278, 285, 289, 301, 310
#    ZERO copy-paste templates, ZERO stock cliches, ZERO em-dashes,
#    350-500 visible words, >=0.80 dialogue ratio, verbatim inline state_change!
# =============================================================================
INTIMATE_REWRITES: dict[int, dict[str, Any]] = {
    132: {  # SOFT-EROTIC #1 — Jan 22, 2027, Route 12 Cedar Cabin (post Nora's Montpelier defense)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Wet January snow ticks against the high skylight. Birch embers hiss behind cast-iron grates as Miriam hangs her scarf on a cedar peg and turns toward Konrad beside the corner desk.

MIRIAM
Look at your watch, Konrad: nine-forty and both Boston and Geneva are already stacked face-down by the door. Do you know what actually made me laugh out loud inside that hall today? Not Carolyne Ostrowski blinking at Suffolk's blue paper, and not even Dr. Nora Lindholm pretending she hates applause. It was glancing back to the last bench and watching you sit with your wool coat folded over your knees, completely uninterested in stepping near the lectern.
Now quit adjusting the stove damper and come over here. You still smell like birch smoke and cold cedar from splitting kindling on the porch, and I have been waiting since five o'clock to pull this heavy knit over your head.

She tugs his dark sweater upward, presses both cool palms flat against his ribs, and kisses the corner of his mouth before capturing his lower lip.

MIRIAM
There you are. Don't stay polite with me just because winter turned serious; put your hands under my flannel and feel how fast the chill leaves when you pull me in. Kiss me harder across the jaw, right below my ear where the wool rubbed raw on Route Twelve, then drag your mouth down along my collarbone while I tip my head back against the timber beam.
Take your time undoing these brass snaps. I want your thumb tracing my hipbone through the thin cotton while the iron firebox ticks down to orange ash and every docket in Massachusetts waits outside in six inches of drift.

They drop onto the stitched quilt spread before the hearth, wool and flannel falling loose onto warm pine planks.

MIRIAM
Come over me properly now, Konrad, knees framing mine and chest flush against my sternum so I can hear your breathing slow against my shoulder. Three months back you poured two coffees across a seminar table wondering whether anyone really escapes social gravity once a room heats up. Look at this cabin tonight: zero rules, zero cues, zero witnesses, only your weight pressing me into the quilt and my fingers curling tight along your shoulder blades. Stay right inside this kiss until the embers turn white. Tomorrow morning at ten-thirty we answer Provost Ostrowski and drive south; tonight you belong strictly to this cedar floor.""",
        "anchors": [
            "turns toward Konrad beside the corner desk.",
            "completely uninterested in stepping near the lectern.",
            "Stay right inside this kiss until the embers turn white.",
        ],
    },
    139: {  # RESTRAINED TENDER #1 — Jan 25, 2027, Cambridge Guesthouse (Rotterdam sandbox night)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Dry snow drifts across the narrow brick dormer. Konrad clicks his brass pen shut beside the shaded desk lamp as Miriam sets down two stoneware mugs of peppermint tea and perches on the corner of the bed.

MIRIAM
You still haven't realized why Owen Gallagher put his fountain pen down at ten-thirty this morning, have you? It wasn't Sabine Hofstetter quoting Swiss constitutional procedure, and it wasn't Carolyne Ostrowski rattling a six-university charter over Thomas Vermeer's head. It was watching a censured visitor stand behind the public rail and promise to publish an erratum in his own manuscript if a rival's data beats Dorchester fairly.
People in Washington spend whole careers insulating themselves from being proved wrong on live tape. Hearing you hand Vermeer a clean ruler without flinching broke his script completely. Now lock that notebook inside your satchel before I hide it behind the radiator.

She kicks off her wool socks, draws her legs up under the heavy quilt, and reaches out to catch him by the wrist.

MIRIAM
Come sit beside me and let me unbutton your cuffs; your knuckles are still red from walking across Harvard Square without gloves. You meant every word of that correction pledge today, didn't you? Even if Rotterdam's thirty-day table comes back uglier for our side than Nora expects, you still wouldn't nudge a single decimal.
That is the part I actually trust when the hallway gets loud. Not brilliance, not strategy, just a man who would rather lose an argument in daylight than win one with a thumb on the scale. Lean back against the headboard and put your arm around my shoulders while the radiator clanks.

Konrad snaps off the brass desk lamp, leaving blue streetlamp glow across the ceiling as Miriam rests her temple against his chest and kisses his throat once before closing her eyes.

MIRIAM
Good. Nine hours of honest quiet while Nora and Rachel chew through Vermeer's sandbox across town. Keep your hand tucked right over my ribs, Konrad; we don't owe anyone in Boston a single clever sentence until sunrise. Wake me when the snowplow hits Mass Ave, and we will split burnt diner toast before facing whatever Rotterdam turns up. Good night.

FADE TO BLACK.""",
        "anchors": [
            "perches on the corner of the bed.",
            "would rather lose an argument in daylight than win one with a thumb on the scale.",
            "Good night.",
        ],
    },
    149: {  # SOFT-EROTIC #2 — Jan 29, 2027, Amherst Guesthouse (after Amherst trustees / before Town Hall)
        "clean_script": """INT. AMHERST GUESTHOUSE ROOM - NIGHT

Freezing sleet rattles along the clapboard eaves. On the painted bureau sit the creased white overlook card and Konrad's folded Bern order as Miriam steps behind him, slipping both arms around his torso and resting her chin on his shoulder.

MIRIAM
You turned your phone face-down without even checking Geneva's midnight wire. Who are you, and what happened to the Swiss methodologist who used to count pauses in a seminar room? Honestly, Konrad, watching a sixty-two-year-old university president blink when you told him two deferred fellows hurt more than any press release was worth every icy mile down Interstate Ninety-One.
Turn around and look at me properly. My feet are thawed, the floorboards stopped creaking, and I have spent three hours in Amherst wool wanting your mouth off political arithmetic and squarely onto mine.

Konrad turns, lifting her easily onto the edge of the tall brass bed as she laughs softly and pulls his oxford shirt clear of his belt.

MIRIAM
Yes, lift me right there so I can wrap my ankles behind your back and tug your collar open with both hands. Press your lips wet and unhurried against the hollow behind my ear, then graze down across my throat while your fingers slip beneath my camisole strap and slide it off my shoulder.
Don't rush past my ribs, Konrad. Trace the curve under my breast with your thumb while I arch into your palm and bite gently at your lower lip. Sleet can hammer this clapboard wall all night long; inside this quilt there isn't a single trustee, senator, or Swiss prosecutor left with standing.

The brass lamp clicks low, casting warm copper shadows across tangled cotton sheets as Miriam guides his hand down along her waist and pulls him flush between her thighs.

MIRIAM
Right there, Konrad, steady and deep against me while I lock my palms around your neck and match every breath you take. Tomorrow we ride back toward Boston and Washington, where half the room still believes power only moves through hidden strings. Tonight let your skin answer mine with zero hurry and zero armor. Kiss me again, open-mouthed and sure, and stay awake with me until this sleet turns to quiet snow.""",
        "anchors": [
            "resting her chin on his shoulder.",
            "inside this quilt there isn't a single trustee, senator, or Swiss prosecutor left with standing.",
            "stay awake with me until this sleet turns to quiet snow.",
        ],
    },
    155: {  # RESTRAINED TENDER #2 — Feb 2, 2027, Capitol Hill Rowhouse (eve of Miriam's Senate testimony)
        "clean_script": """INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT

February rain beads across narrow red-brick sills. Miriam hangs her pressed navy wool blazer on the closet hook, sets her unedited Stowe field binder flat on the cedar chest, and leans against the painted doorframe facing Konrad.

MIRIAM
Eleven hours from now I raise my right hand inside Dirksen Room Two-Fifty-Three, and you sit silently behind that wooden gallery rail honoring Bern's line down to the last millimeter. Tell me the truth without dressing it up: three months ago, did you ever picture a rural Vermont ethnographer explaining Stowe dairy-coop opt-out sheets to a United States Senate subcommittee?
Neither did I. And the funniest part is that I am not even rehearsing an opening line tonight, because I already lived every page of that ledger in mud boots. Come sit on the edge of the duvet with me; my shoulders feel like I carried a tractor up Constitution Avenue.

Konrad sits behind her on the high mattress, working firm thumbs gently into the tight knots across her shoulder blades until she lets out a quiet, amused sigh and leans back against his chest.

MIRIAM
Oh, right there between the shoulder blades, thank God. Don't stop for at least two minutes or I am citing you for withholding essential rural infrastructure. Look at my binder resting closed on that chest: zero talking points from Owen Gallagher, zero coaching edits from you, zero cute rhetorical traps for Thomas Vermeer.
Just June 2026 Stowe beside January 2027 Dorchester, laid flat in daylight. Kiss my temple once, Konrad, and then lie down beside me so we actually get six hours of real sleep before Washington wakes up.

She slides under the crisp cotton covers, tucking her cold toes shamelessly against his calf as Konrad reaches over to turn off the nightstand lamp, leaving rain-shadowed brick glow across the wall.

MIRIAM
Don't flinch at my ice-cold feet; you signed up for New England winter when you stayed on Route Twelve. Keep one arm steady across my waist while the rain runs down these brick gutters. Tomorrow morning I walk up to a brass microphone completely my own woman, and when I glance back toward the public benches, you will be sitting right there with both hands empty. Sleep now, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "leans against the painted doorframe facing Konrad.",
            "Just June 2026 Stowe beside January 2027 Dorchester, laid flat in daylight.",
            "Sleep now, Konrad.",
        ],
    },
    163: {  # SOFT-EROTIC #3 — Feb 4, 2027, Hartford Inn Guestroom (mid-winter road sprint)
        "clean_script": """INT. HARTFORD INN GUESTROOM - NIGHT

The cast-iron radiator clanks softly beneath frosted panes overlooking snowy Hartford brick. Miriam tosses her damp mittens onto the luggage rack, unlaces her winter boots, and crosses barefoot toward Konrad beside the narrow desk.

MIRIAM
Four days straight of Amtrak corridors, Senate marble, and sleet down Interstate Eighty-Four, Konrad, and look at you lining up your self-paid coach receipt right next to the folded overlook card without one bitter syllable about Owen Gallagher's Appropriations ambush. Half the men I have met in graduate school would be kicking furniture by now.
Come over to the foot of the bed and let me get this rain-heavy blazer off you. My fingers are finally warm, the corridor outside is dead quiet, and I am thoroughly finished talking about federal preemption riders for the next eight hours.

She loosens his tie slowly, lets the silk drop across the bedside chair, and presses herself close as his hands curve round her hips and draw her into a deep, unhurried kiss.

MIRIAM
Mmm, yes, hold me tight against the edge of the mattress and kiss the pulse beating beneath my ear while I pull your shirt buttons free one by one. Slide your palm straight up my bare back under this jersey and feel how every knot from four days of train seats gives way under your touch.
Don't be shy with your mouth now; trace down across the swell of my breast while I arch against your shoulder and grip the back of your neck. Let Nora and Claire trade spreadsheets down the hall tonight. Inside this inn room nothing needs auditing except how close you can hold me.

The bedside shade casts soft gold across rumpled hotel linen as Konrad eases her back onto the pillows, kissing down her sternum before returning to her parted lips.

MIRIAM
Come all the way down over me, Konrad, hips settling flush against mine while I tangle my legs around yours and draw your breath straight into mine. Every train stub on that dresser proves neither of us took a shortcut or asked a favor from Washington, and every inch of skin between us right now is chosen wide awake. Keep moving with me slow and steady while snow seals up the brick window outside. Stay right here in the warm dark until Hartford wakes up.""",
        "anchors": [
            "crosses barefoot toward Konrad beside the narrow desk.",
            "nothing needs auditing except how close you can hold me.",
            "Stay right here in the warm dark until Hartford wakes up.",
        ],
    },
    173: {  # RESTRAINED TENDER #3 — Feb 8, 2027, Capitol Hill Rowhouse (36h before Senate cloture)
        "clean_script": """INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT

Cold rain drums steadily on the tin porch awning below the second-floor window. Miriam towels damp curls dry beside the washstand, knots her faded flannel robe at the waist, and looks over at Konrad laying out his coach stubs and folded Bern order.

MIRIAM
Did you catch Owen Gallagher's expression at five-thirty tonight? Last Monday he informed me over lukewarm coffee that the United States Senate never moves an inch for a Vermont dairy co-op, and tonight he is staying awake past midnight waiting for Stowe's minus-eighteen-degree meter ledger. I almost felt sorry for K Street's media buyers. Almost.
Set your notebook on the dresser, Konrad, and pour the rest of that chamomile before it goes stone cold. Thirty-six hours until a sixty-vote cloture roll call is plenty of time to look dignified; right now I just want to sit on the braided rug beside the space heater and stop sounding like a white paper.

Konrad hands her the warm mug and settles cross-legged beside her on the woven rug, brushing a stray damp lock behind her ear as she leans her cheek briefly into his open palm.

MIRIAM
There. That beats marble hallways by a mile. You know what scares people like Thomas Vermeer most about Stowe and Dorchester? Not the regressions, not even Rachel's checksums. It is the stubborn, unglamorous fact that ordinary people in minus-eighteen weather keep showing up for their neighbors once you stop hiding the fine print.
Kiss me once, slow and ordinary, right here by the heater glow, and don't tell me how many votes we are short until seven o'clock tomorrow morning.

She sets her empty mug on the floorboards, pulls Konrad up by both hands onto the quilt, and curls warmly against his side as he clicks the wall switch dark.

MIRIAM
Keep your chest against my back and drape your arm over my shoulder while this rain washes Capitol Hill clean. Whatever Belgium does Friday and whatever two Midwestern senators decide Wednesday, you and I still get to look straight in the mirror without dodging a single line. Rest now, Konrad. Morning comes fast enough.

FADE TO BLACK.""",
        "anchors": [
            "laying out his coach stubs and folded Bern order.",
            "Kiss me once, slow and ordinary, right here by the heater glow",
            "Morning comes fast enough.",
        ],
    },
    183: {  # SOFT-EROTIC #4 — Feb 10, 2027, Capitol Hill Rowhouse (post 60-40 Senate cloture victory!)
        "clean_script": """INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT

Fresh snow settles in thick white cushions along the brick sill outside. The folded sixty-to-forty Senate tally rests beside the white overlook card as Miriam unfastens her wool skirt, lets it pool at her ankles, and steps straight into Konrad's arms in silk slip and bare feet.

MIRIAM
Sixty to forty on the floor of the United States Senate, Konrad, and not one syllable of your name ever had to touch a television chyron for the truth to win the room. Do you realize what it felt like looking up from the gallery stairs, watching two rural Midwestern senators read Stowe's minus-eighteen sheet aloud, and knowing you sat three rows back completely at peace with leaving your own credit off the marble?
I have waited all evening through shouting corridors and lukewarm coffee to get both hands on you behind a locked door. Don't say one polite word about Brussels yet; put your palms flat on my hips through this silk and kiss me like we just outran winter.

Konrad catches her firmly at the waist, backing her softly against the plaster wall as her mouth opens warm and eager beneath his and her fingers grip his lapels.

MIRIAM
Yes, pin me gently right against the wall and drag your lips down from my mouth across my throat while your thumbs hook beneath the thin straps of this slip. Feel how hot my skin is under your hands after standing in snow outside Dirksen? Push the silk straight down over my shoulders and kiss me slowly along the top of my chest until I have to catch my balance on your forearms.
Lift me onto the quilt now, Konrad. I want your full weight pressing me deep into the mattress while I wrap my legs around your waist and taste every ounce of relief you held quiet behind that wooden rail all afternoon.

Soft streetlamp glow filters through falling snow onto the rumpled bed as they move together in slow, unmistakable cadence, Miriam's breath warming against the hollow of his throat.

MIRIAM
Right there, stay close and unhurried inside this rhythm while my nails press gently along your shoulders and your mouth finds mine again. Sixty to forty belongs to the Congressional Record tomorrow, and Brussels belongs to Friday. Tonight belongs strictly to warm skin, falling snow, and two people who never once rigged a single card between them. Don't let go until morning, Konrad.""",
        "anchors": [
            "steps straight into Konrad's arms in silk slip and bare feet.",
            "knowing you sat three rows back completely at peace with leaving your own credit off the marble?",
            "Don't let go until morning, Konrad.",
        ],
    },
    190: {  # SOFT-EROTIC #5 — Feb 13, 2027, Route 12 Cedar Cabin (homecoming Valentine's Eve!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Late-winter snow piles along the dark spruce boughs outside. Birch logs crackle warmly inside the iron woodstove, throwing copper light across Konrad's completed manuscript stack, the Montpelier coffee receipt, and two unopened March envelopes waiting on the far shelf. Miriam pulls off her thick cardigan, steps across the rag rug, and cups Konrad's face between both hands.

MIRIAM
Look around this room tonight, Konrad: Briggs dark Sumatran sitting openly on the pine counter with the paper receipt turned up, sixty-to-forty finished in Washington, eight-to-seven settled in Brussels, and your finished book manuscript squared cleanly on oak. Even the stove stopped smoking once we cleared the flue.
And notice neither of us walked over to touch those two sealed Monday envelopes. Good. Let the press and the courts wait thirty-six hours in the cold; I drove four hundred miles north specifically to have you beside a real birch fire with zero hotel walls between us.

She draws his collar open, kisses the pulse along his jaw with slow deliberate warmth, and guides his hands up beneath the soft hem of her waffle-knit top.

MIRIAM
Pull this knit off over my head and let the stove heat hit my back while you kiss me across the shoulder blades. You always forget how much I love the quiet scratch of your beard stubble against my collarbone when we finally make it back up Route Twelve.
Turn me around now and lay me down on the wool throw beside the hearth. Put your mouth warm and lingering over my ribs while my fingers slide down your spine and hook into the waistband of your trousers. Four weeks of marble lobbies and stiff wool coats are finished; let me feel all of you right here in firelight.

Amber stove glow washes over timber rafters and tangled blankets as Miriam draws him smoothly over her, arching upward to meet his mouth with unhurried, glowing hunger.

MIRIAM
Yes, move slow with me like that, chest pressed steady over mine while birch sparks pop behind the iron grate and snow hushes the whole ridge outside. Four months ago we sat under rain asking whether anyone truly notices social gravity long enough to choose where they stand. Look where my hands are tonight, Konrad: gripping your shoulders completely awake, wholly free, and wanting every second of this winter night. Kiss me deep and let Sunday morning find us right beside these coals.""",
        "anchors": [
            "cups Konrad's face between both hands.",
            "let me feel all of you right here in firelight.",
            "let Sunday morning find us right beside these coals.",
        ],
    },
    198: {  # RESTRAINED TENDER #4 — Mar 9, 2027, Cambridge Guesthouse (after Julian Ferrara's 62M argument)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

March drizzle streaks the tall dormer panes above Mass Ave. On the pine nightstand rest Konrad's folded Bern slip, bound manuscript proofs, and the white Alder Ridge overlook card as Miriam breaks off two heels of warm sourdough, hands him half, and sits cross-legged at the foot of the quilt.

MIRIAM
Eat some bread before your stomach starts lecturing both of us, Konrad. And thank you for saying the hard part aloud instead of turning Julian Ferrara into a cartoon villain. Sixty-two million dollars in hospital stabilization premiums is NOT a fake problem, and a sharp actuary can genuinely believe he is keeping doors open while burying shift workers beneath screen three.
That is why my October thesis still earns its keep five months later: ninety percent of institutional drift happens through polite fatigue and hidden friction, not mustache-twirling fraud. Tomorrow morning Claire, Rachel, and Arthur dig out the real Massachusetts denominator, and Evelyn Park faces her own board. Tonight we stop carrying their ledgers.

She brushes breadcrumbs off her fingers, reaches out to tug Konrad's tie loose, and leans forward to press a long, quiet kiss against the corner of his mouth.

MIRIAM
Come stretch out beside me on top of the blanket; your shoulders have been braced since we left the press annex. Put your head right here against my shoulder and let me comb my fingers slowly through your hair while rain taps the brick gutters.
Funny how quickly a room changes the second we turn off the desk lamp and stop trying to out-argue an actuary in the dark. You don't owe Julian Ferrara a rebuttal at ten-fifteen at night, and you definitely don't owe Cambridge a performance of stoic calm.

Konrad shifts smoothly to gather her close against his side under the heavy quilt, kissing the crown of her dark hair as the amber shade clicks off and rain softens Mass Ave below.

MIRIAM
There. Warm flannel, steady breathing, and zero spreadsheets left open on the counter. Tomorrow we grind fresh dark Sumatran before eight and take whatever State Street and Cambridge drop onto the table in full daylight. Close your eyes now, Konrad; I am right here beside you.

FADE TO BLACK.""",
        "anchors": [
            "sits cross-legged at the foot of the quilt.",
            "you definitely don't owe Cambridge a performance of stoic calm.",
            "I am right here beside you.",
        ],
    },
    205: {  # SOFT-EROTIC #6 — Mar 11, 2027, Cambridge Guesthouse (after Evelyn Park stands firm against NEUP lawsuit)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Gusty March wind rattles the brick dormer latch. Miriam slips her damp coat onto the peg, drops her heavy scarf beside Konrad's bound proofs, and steps straight into his reach as he locks the oak door behind them.

MIRIAM
Stop and appreciate how different this week feels from autumn, Konrad. Tonight Evelyn Park looked straight at a two-hundred-thousand-dollar litigation threat and refused to sign a coward's rejection, Martha Delgado stood her ground over a hundred and forty thousand workers, and you didn't waste ten seconds boasting about it on Mass Ave.
Now let me get this rain-chilled wool off you before I freeze just looking at it. Come over to the armchair by the radiator; I want to straddle your lap right here in lamplight and kiss every trace of Boston wind off your mouth.

She settles squarely across his knees, bracing both palms on his shoulders as Konrad's hands slide beneath her sweater to steady her waist and draw her mouth down onto his.

MIRIAM
Yes, lift me a little closer and press your mouth warm and insistent along the hollow under my jaw while my fingers undo the top buttons of your shirt. I love feeling the steady heat of your chest straight through thin cotton when the whole city outside is blowing sideways.
Slide your thumbs right under the band of my bra along my back and unfasten it without breaking the kiss. Look how fast Cambridge disappears the second you pull me flush against your sternum and trace your lips slowly down toward my chest.

Konrad rises smoothly with her arms locked around his neck, carrying her two steps to the quilt where soft amber lamplight crosses tangled linen and bare shoulders.

MIRIAM
Stay right over me like this, Konrad, hips pressed warm between mine while I tilt my chin up to meet your tongue and grip the linen beneath your shoulders. Tonight Nora and Rachel can chase shift-work columns all night downtown; inside this room nothing exists except the rhythm of your breath against my cheek and your hands holding me steady. Keep kissing me slow and deep until the wind outside dies down.""",
        "anchors": [
            "locks the oak door behind them.",
            "Keep kissing me slow and deep until the wind outside dies down.",
        ],
    },
    211: {  # RESTRAINED TENDER #5 — Mar 12, 2027, Cambridge Guesthouse (eve of twin March 16/19 deadlines)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Steady March drizzle blurs the brick streetlamps below. Bernard Kowalczyk's memo sits neatly face-down beside the creased overlook index card and Konrad's Bern slip as Miriam sets two glasses of water on the nightstand and curls into the corner of the bed.

MIRIAM
Look at you setting Chair Kowalczyk's memo neatly face-down without launching into a single speech about procedural ambush. Do you know why I still trust this room after five months of subpoenas and press rooms? Because when two clocks drop on the same Friday afternoon, you buy warm sourdough on Mass Ave, pour two glasses of cold water, and actually listen instead of hardening into stone.
Come sit by the pillows and kick those wet shoes off. If we spend Friday night rehearsing Tuesday's Suffolk courtroom and next Friday's Cambridge forum, we will both be useless by Monday morning, and Claire is going to need both of us sharp when Judge Cho opens that docket.

Konrad eases onto the mattress beside her, pulling the heavy wool throw over both their knees as Miriam rests her cheek warmly against his collarbone and threads her fingers cleanly through his.

MIRIAM
Your hands are finally warm. Listen to the rain hitting the tin gutter out there; it sounds almost like North Hall back in October, except tonight nobody is keeping a secret coffee tally or testing anybody's cadence. Just two tired, stubborn adults who happen to like each other's company even when Boston throws a double docket at our door and expects us to blink first.
Kiss my forehead once, Konrad, then turn the bedside lamp down before I start quoting Massachusetts insurance statutes in my sleep and waking up the whole third floor.

Konrad kisses her forehead, then lingers softly across her parted lips for one unhurried moment before switching the lamp dark and drawing her neatly against his chest.

MIRIAM
Good. Hold me quiet like this while the drizzle seals up Cambridge outside. Tuesday belongs to Judge Cho and State Street, Friday belongs to MIT's numbers, and tonight belongs strictly to warm wool and honest rest. Good night, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "curls into the corner of the bed.",
            "threads her fingers cleanly through his.",
            "Good night, Konrad.",
        ],
    },
    218: {  # SOFT-EROTIC #7 — Mar 16, 2027, Cambridge Guesthouse (after Judge Cho upholds Rutledge!)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Clear March wind whistles past starlit dormer panes. Judge Raymond Cho's stamped Rutledge order sits beside Konrad's folded Bern slip on the oak dresser as Miriam unbuttons her cream blouse in warm bedside light and crosses barefoot to catch Konrad by the belt.

MIRIAM
Judge Raymond Cho upheld Rutledge in ten crisp minutes, Victor Castellano stepped cleanly out from under Northstar's cartel, and Tobias kept his ethics screen spotless without flinching. Do you have any idea how attractive a man is when he sits silent behind a courtroom rail for four straight hours and still lets every other person in the room claim their own victory?
Quit smiling politely at my blouse and finish unbuttoning it for me. I walked ten cold blocks across the river thinking strictly about locking this painted oak door and getting you flat on your back against these pillows.

Konrad slides the silk blouse off her shoulders, catching her cleanly around the waist as she pushes him gently back onto the quilt and swings one leg smoothly over his hips.

MIRIAM
There, right where I wanted you. Keep your hands gripping my thighs while I lean down to brush my lips across your mouth, then nip lightly along your lower lip until you pull me closer. Slide your palms upward over my waist and cup my breasts cleanly while I arch my spine and let out a quiet breath right against your throat.
Don't hurry a single touch, Konrad. Let your thumbs circle slow while I roll my hips gently against yours and kiss the hollow at the base of your neck where your pulse jumps every time I catch you off guard.

The bedside lamp throws warm amber across the timber ceiling as Konrad rolls smoothly with her onto the pillows, his weight settling warm and deliberate over hers as she hooks her heel along his calf.

MIRIAM
Yes, take your turn over me now, mouth hot against my collarbone while my palms press flat along the small of your back. Tomorrow morning federal filings and Cambridge proofs wait right outside that door, and neither of us is hiding from a single page of them. Tonight keep moving with me deep and steady until starlight fades across the dormer glass.""",
        "anchors": [
            "crosses barefoot to catch Konrad by the belt.",
            "getting you flat on your back against these pillows.",
            "until starlight fades across the dormer glass.",
        ],
    },
    227: {  # RESTRAINED TENDER #6 — Mar 20, 2027, Cambridge Guesthouse (after bookshop annex / age-band tables)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Gentle March rain ticks along the narrow dormer glass. Miriam stacks her Stowe dissertation proofs flush against Konrad's Bern order under the shaded desk lamp, then rubs the bridge of her nose and laughs softly as Konrad sets a steaming mug of mint tea within reach.

MIRIAM
You genuinely don't realize how different you looked inside that bookshop annex today from the man who delivered secret Montpelier dark roast to a library table five months ago, do you? Back then you treated every room like a calibration chamber. Today you walked straight into an ambush over age-band variance, listened without puffing up once, and let Nora and Rachel pull the raw Massachusetts tables on their own terms.
Sit down on the edge of the bed with me and let me steal half your quilt; my calves are still aching from climbing those three flights of narrow brick stairs with two binders under my arm.

Konrad wraps the heavy knitted throw around her shoulders and sits close beside her, resting his chin lightly on the top of her head while rain blurs the streetlights down Mass Ave.

MIRIAM
Mmm, warm tea and dry wool beat Harvard Square rain by ten miles. Six days from now I hand my bound Stowe dissertation to Montpelier's registrar, and three days after that Boston and Cambridge settle both halves of March. Part of me still expects some trustee to leap out of a broom closet waving a procedural objection at the last minute.
Kiss my cheek once, Konrad, and promise me we get at least one whole lazy Sunday back in Vermont once April hits without a single federal docket sitting on the pine table.

Konrad turns her chin gently with two fingers, kissing her lingeringly on the mouth before setting her empty mug on the sill and snapping the bedside lamp dark.

MIRIAM
Good answer. Pull the blanket up over both of us and keep your hand resting warm on my shoulder while this March rain runs down the eaves. Everything waiting on Monday can stay parked outside in the wet until sunrise. Good night, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "sets a steaming mug of mint tea within reach.",
            "let Nora and Rachel pull the raw Massachusetts tables on their own terms.",
            "Good night, Konrad.",
        ],
    },
    235: {  # SOFT-EROTIC #8 — Mar 26, 2027, Cambridge Guesthouse (Miriam submits final Stowe dissertation!)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Clear March starlight glints across the brick sill. Miriam's blue-stamped Stowe dissertation registrar receipt sits propped squarely beside her October 17 white card and Konrad's Bern order as she kicks off her heels, unpins her dark hair so it tumbles loose over her shoulders, and walks straight into Konrad's reach.

MIRIAM
Nine o'clock sharp this morning Arthur met me on the Montpelier diner steps with warm rye bread, the registrar stamped my bound Stowe dissertation in wet blue ink without one footnote left hanging, and tonight we drank dry cider on Mass Ave like ordinary human beings who finished a real piece of work.
Don't you dare make a dignified academic toast right now, Konrad. Come over here, bury your hands in my loose hair, and kiss me like I just crossed a four-year finish line completely on my own two feet.

Konrad catches her firmly by the waist, lifting her clean off the braided rug for half a second before pressing her mouth open under a slow, celebratory kiss that turns rapidly deeper.

MIRIAM
Oh, yes, lift me straight back onto the quilts and peel this dark sweater off my shoulders before I overheat completely. Kiss the dip right below my ear, then drag your lips unhurried along my throat while your hands sweep down over my bare ribs and lock firmly around my hips.
Look at that blue registrar stamp gleaming under the lamp and forget every lawsuit in Massachusetts until sunrise. Trace your fingertips slowly along the inside of my thigh while I tug your shirt clear of your shoulders and press my mouth hot against your collarbone.

The bedside glow softens across tangled linen and warm skin as Miriam wraps both legs around Konrad's waist, drawing him down flush against her with bright, laughing, unmistakable intensity.

MIRIAM
Right here, Konrad, deep and unhurried while my hands slide down your spine and pull you tight against me. Not one string tied to my wrist, not one shortcut buried in an appendix, just four honest years of Vermont fieldwork done in ink and your breath warming straight against my lips. Stay awake with me a long while tonight; Monday's courtrooms can wait until Monday.""",
        "anchors": [
            "walks straight into Konrad's reach.",
            "forget every lawsuit in Massachusetts until sunrise.",
            "Monday's courtrooms can wait until Monday.",
        ],
    },
    249: {  # RESTRAINED TENDER #7 — Mar 29, 2027, Cambridge Guesthouse (after Print Lock + Moakley victory!)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Soft mist clings to the brick dormer glass after a marathon Monday. Four crisp papers sit aligned under the amber desk shade: Miriam's blue Stowe receipt, NEUP's five-o'clock Print Lock galley carrying Julian Ferrara's signed dissent, the white Alder Ridge card, and Konrad's intact Bern order. Miriam steps barefoot out of the bathroom in an oversized oxford shirt and leans softly against Konrad's shoulder.

MIRIAM
Look at those four pieces of paper sitting flat under one quiet lamp tonight, Konrad: Stowe stamped in blue ink, New England University Press locked at five sharp with Julian Ferrara's own dissent printed right beside Chapter Four, Baystate and Merrimack Valley still standing past six o'clock, and not one day shaved off Bern.
You handed your sharpest opponent six printed pages inside your own book, and he shook hands with an MIT verifier instead of walking out. I am still a little stunned anyone in Cambridge remembers how to do that. Come lie down before both of us fall asleep standing up.

Konrad slips his arm securely around her waist, guiding her onto the high mattress as she tucks both legs beside his and kisses the corner of his jaw with quiet, bone-deep relief.

MIRIAM
God, these sheets feel good after twelve straight hours of federal benches and oak chambers. Don't move your arm; leave your palm resting flat over my collarbone while I catch up with the fact that we actually survived March twenty-ninth without trading away a single scar.
Julian Ferrara still holds Commonwealth Metro's nine-million-dollar contract lawfully, Arthur's pension stays gone, and we can look every single nurse in Worcester and Lowell straight in the eye. That is an honest ending, Konrad.

He reaches over to switch off the bedside lamp, kissing her gently across the temple as mist softens the Cambridge rooftops outside and her breathing evens out against his chest.

MIRIAM
Hold me close right here in the quiet dark until morning. Tomorrow we buy hot coffee and watch State Street finish the paperwork cleanly. Good night, my stubborn methodologist.

FADE TO BLACK.""",
        "anchors": [
            "leans softly against Konrad's shoulder.",
            "That is an honest ending, Konrad.",
        ],
    },
    255: {  # SOFT-EROTIC #9 — Apr 2, 2027, Route 12 Cedar Cabin (April thaw home in Vermont; Burlington vs Basel shelf)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

April snowmelt rushes bright and steady down the culvert beyond the cedar porch. Inside, birch flames flicker across pine planks, NEUP's galley proof, and the far corner shelf where two unopened spring fellowship folders sit untouched. Miriam sets down her glass of cold water, steps up behind Konrad by the woodstove, and slips warm fingers inside the front of his flannel shirt.

MIRIAM
Look at you setting both continents neatly onto that corner shelf without glancing once at the clock, and telling me straight before May fourteenth that Burlington or Basel belongs strictly to my own pen. Half the people I know would have dropped three polite hints about Vermont winters before the kettle even boiled.
Turn around and stop staring at birch embers when I am standing right behind you with warm hands. The mud on Route Twelve can wait until morning; right now I want your flannel on the floorboards and your mouth slow and certain against mine.

Konrad turns smoothly, sliding both hands beneath the hem of her soft cream sweater to lift it off over her head as she laughs low in her throat and draws his lips down onto hers.

MIRIAM
Mmm, yes, hold me right against the edge of the pine counter for a heartbeat while you kiss down from my jaw to the hollow above my collarbone. Feel how crisp April air smells coming through the cracked casement while birch heat warms my bare shoulders?
Carry me over to the heavy quilt by the stove now, Konrad. Press your palm firm along my hipbone and trace your lips unhurried across the curve of my breast while my fingers tangle cleanly in your hair and pull you deeper against me.

Orange stove glow dances over timber beams as they sink together onto the thick quilt, Konrad's mouth returning warm and lingering to hers while Miriam arches effortlessly into his weight.

MIRIAM
Stay right there with me, steady and unhurried, chest flush against mine while snowmelt hums down the hillside outside. Whether May fourteenth sends me across an ocean or keeps me up the valley, tonight has zero hidden levers and zero rehearsed lines, only your skin warming against mine in quiet cedar light. Kiss me deeper, Konrad, and let April thaw outside while we take all night.""",
        "anchors": [
            "slips warm fingers inside the front of his flannel shirt.",
            "let April thaw outside while we take all night.",
        ],
    },
    261: {  # RESTRAINED TENDER #8 — Apr 28, 2027, Cambridge Guesthouse (eve of Bern 2028-09 hearing; NEUP hardcover)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Soft April rain patterns across the narrow dormer panes. The freshly bound navy cloth hardcover of On Social Gravity and Unrigged Choice sits beside Miriam's Stowe defense binder and Konrad's Bern order as Miriam slips out of her damp cardigan and perches on the corner of the mattress.

MIRIAM
Look at you setting that navy hardcover cleanly beside our folded overlook card without one flash of regret, even after watching Meredith O'Sullivan wave fifty pink-tabbed copies across a Boston hotel ballroom. You knew printing Julian Ferrara's six-page dissent meant lobbyists would try to crop page two-sixty-four out of context, and you still wouldn't pull one sentence back from the appendix.
That takes a steadier stomach than mine, Konrad, especially with half of Boston watching how you take a punch in print. Come sit over here and let me steal your dry wool socks; my toes turned to marble waiting for the Red Line in that downpour.

Konrad drops onto the edge of the quilt, tugging a pair of heavy gray wool socks neatly onto her cold feet before catching her ankle lightly and smiling up as she reaches down to pull him beside her.

MIRIAM
There, domestic bliss in Harvard Square: dry wool socks, warm blankets, and zero Zurich lawyers allowed past the oak latch tonight. Tomorrow at eleven-fifteen Dr. Claudia Steiner opens Bern's video bridge, and Christoph Baumann is going to arrive carrying every bit of Swiss institutional pride he owns plus eighteen graduate stipends on his shoulders.
Let tomorrow deal with tomorrow. Right now rest your cheek against mine for five quiet minutes while rain washes the brick sidewalk below, and don't think once about early commutations or trade-secret riders.

Konrad switches off the amber shade, drawing the quilt cleanly up to their chins as Miriam presses a warm, unhurried kiss onto his mouth and settles her head neatly onto his shoulder.

MIRIAM
Good. One quiet Cambridge night before Thursday puts both continents back on speakerphone. Keep your fingers laced through mine until we drift off, Konrad. Good night.

FADE TO BLACK.""",
        "anchors": [
            "perches on the corner of the mattress.",
            "pull him beside her.",
            "Good night.",
        ],
    },
    269: {  # SOFT-EROTIC #10 — May 13, 2027, Route 12 Cedar Cabin (eve of Miriam's Stowe Dissertation Defense!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Cool May air carrying wet lilac drifts through the open pine casements. Both phones lie switched completely dark beside Miriam's bound Stowe dissertation and Konrad's Bern order as she kicks off her sandals, walks slowly across the pine floorboards, and draws Konrad's wrist gently toward the bedroom doorway.

MIRIAM
Seven full months from a rainy library table to tomorrow morning on that exact ridge, Konrad, and look how blessedly quiet this cabin feels: zero practice questions, zero red ink on my slides, zero polite nudges toward Burlington or Basel. You even set your alarm so you can watch the public civic webcast from this porch without stepping one inch over Alder Ridge's property line.
Stop guarding the stove latch like a night watchman and come into the bedroom with me. Twelve hours before I face five professors on the hill, I have zero interest in staring at ceiling beams wondering whether my footnotes hold. I want your hands on me tonight, wide awake and unhurried.

Inside the lamplit pine alcove, Miriam lifts her cotton nightshirt cleanly over her head, lets it drop across the wooden chair, and guides Konrad's palms straight along her bare waist and ribs.

MIRIAM
Yes, pull me flush against your chest and kiss the corner of my jaw before sliding your mouth slow and warm across my lips. Feel how calm my skin stays under your fingertips when nothing in this room is being managed or measured? Unbutton your shirt now and lie back with me across the cool cotton sheet while lilac air drifts straight off the porch.
Take your time tracing down from my throat across my breast while I curl my palm around the back of your neck and press my hips smoothly against yours. Tomorrow morning belongs to Stowe, Tobias's wagon, and five committee chairs.

Moonlight silvers the open windowframe as Konrad eases gently over her, kissing the hollow of her shoulder before meeting her eyes bright and steady in the dim glow.

MIRIAM
Stay right here inside this slow rhythm with me, Konrad, weight grounded warm over mine while I lock my ankles behind yours and drink every breath off your mouth. Seven months ago we wondered if two stubborn people could ever share a room without keeping score. Tonight feel every inch of the answer right against your skin, and hold me until May morning breaks over the ridge.""",
        "anchors": [
            "draws Konrad's wrist gently toward the bedroom doorway.",
            "Tomorrow morning belongs to Stowe, Tobias's wagon, and five committee chairs.",
            "hold me until May morning breaks over the ridge.",
        ],
    },
    273: {  # SOFT-EROTIC #11 — May 14, 2027, Route 12 Cedar Cabin (celebration night: Doctor Miriam Hale!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Crisp May starlight gleams above dark spruce needles. Miriam's signed doctoral commendation sheet sits proudly beside Ruth's remaining slice of maple cake and the clothbound hardcover as Konrad latches the pine porch door after Prof. Gert, Tobias, and Nora roll down the gravel drive. Miriam turns barefoot in her cream blouse, bright-eyed and grinning straight at him.

MIRIAM
Doctor Miriam Hale. Say it out loud one more time before I wake up convinced Arthur Gert is still holding a red pencil over chapter three. Seven months ago we sat under October rain up on that ridge while you poured secret coffee trying to measure human gravity; tonight I walked down those stone steps with unanimous highest distinction and came straight home to birch smoke and maple cake.
Now stop leaning politely against the doorjamb and walk across these planks. You honored your campus ban to the foot all afternoon, clapped from this porch by webcast, and haven't once asked which folder I am opening Tuesday noon. Come collect a proper celebration from a newly minted doctor.

Konrad catches her cleanly around the waist, sweeping her up onto the edge of the wide pine table for half a laughing second before his mouth finds hers deep, warm, and unhurried.

MIRIAM
Oh, right there, wrap your arms tight around my back while I push your blazer off both shoulders and let it hit the floor. Kiss down the side of my neck while your hands slip cleanly under my skirt and grip the backs of my thighs to pull me flush against the edge of the oak.
Unfasten these pearled blouse buttons slowly, Konrad. I want your mouth hot against my collarbone and the curve of my chest while cool Vermont air drifts across my bare shoulders and the whole valley goes quiet below Route Twelve.

They move laughing and tangled into the lamplit alcove, falling softly across the wide quilt where Miriam pulls Konrad smoothly over her, gripping his shoulders with glowing, unguarded joy.

MIRIAM
Yes, stay deep and close right over me while my hips lift to meet yours and every trace of seven months' tension melts straight off both of us. Monday brings Harrisburg, Tuesday brings my own pen at noon, and Friday brings Bern. Tonight belongs completely to Doctor Miriam Hale choosing this bed, these hands, and every unhurried breath we share until sunrise.""",
        "anchors": [
            "bright-eyed and grinning straight at him.",
            "the whole valley goes quiet below Route Twelve.",
            "every unhurried breath we share until sunrise.",
        ],
    },
    278: {  # RESTRAINED TENDER #9 — May 17, 2027, Route 12 Cedar Cabin (13h 50m before Tuesday noon choice!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Clear May stars hang sharp above dark pine boughs. On the far pine sill sit two unopened cream folders, Burlington and Basel-Geneva, completely untouched while amber desk light warms Konrad's Bern slip and the white overlook card. Miriam rinses two cider glasses at the enamel sink, dries her hands on a linen towel, and leans back quietly against the counter facing Konrad.

MIRIAM
Thirteen hours and fifty minutes until noon, both cream folders sitting straight by the casement, and neither of us pretending an Atlantic ocean is a backyard creek or pretending real ache is weakness. Thank you for sitting through Zurich's Rectorate call and Harrisburg's twenty-six-to-twenty-four cliff without once clearing your throat toward Burlington.
I already know what my pen is going to do tomorrow at eleven-fifty-eight, Konrad, and I am still going to sleep on it honestly until daylight so the choice belongs one hundred percent to morning air rather than midnight nerves. Come sit beside me on the quilt; I don't want grand speeches tonight, just your steady presence.

Konrad crosses the pine floor, taking her lightly by the hand to lead her into the bedroom where she slips under the crisp cotton sheet and tugs him gently down beside her still dressed in his soft henley.

MIRIAM
Put your arm right beneath my neck so I can listen to your heartbeat without either of us having to perform bravery. People talk about autonomy like it means never needing anybody's warmth, when the real truth is the opposite: you only dare step onto a big stage because you know nobody is tying a hidden leash to your wrist behind the curtain.
Kiss me slow once on the mouth before you switch off the bedside lamp, Konrad, and stay close through the night.

Konrad holds her face gently between both palms, giving her a long, steady, utterly unguarded kiss before turning the room to silver starlight and pulling the woven blanket smoothly over both their shoulders.

MIRIAM
There. Quiet pine wind, honest stars, and thirteen hours until noon. Whatever continent my ink lands on tomorrow, you are the man I am looking straight at across the table. Sleep well, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "leans back quietly against the counter facing Konrad.",
            "stay close through the night.",
            "Sleep well, Konrad.",
        ],
    },
    285: {  # RESTRAINED TENDER #10 — May 20, 2027, Cambridge Guesthouse (eve of Bern Docket 2028-09; post Basel signing!)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Warm May rain taps steady across narrow brick dormer panes. Under the amber lamp rest two flat sheets: Miriam's signed NDA-free Basel-Geneva chair contract starting September first, and Konrad's intact October 2028 Bern censure slip. Miriam slips out of her damp trench coat, shakes rain off her curls, and sits beside Konrad on the edge of the iron bed.

MIRIAM
Look at those two sheets lying side by side under one Cambridge lamp, Konrad: my signed European chair starting September first on the left, your intact October 2028 Bern order on the right, and Julian Ferrara's uncropped Congressional oath still ringing down Capitol Hill. Eighteen hours ago we boarded a Burlington flight with two folders and no idea how Congress would break; tonight Washington pulled preemption off markup and my ink is dry in Geneva.
Don't look solemn just because tomorrow morning puts Helvetia-Rhein and Christoph Baumann straight onto Bern's screen. Come kick your wet shoes off and lean back beside me; my neck is knotted solid from two days of flights and marble benches.

Konrad kicks off his damp oxfords, pulls two pillows upright against the painted headboard, and draws her neatly back between his knees so her shoulders rest warm against his chest.

MIRIAM
Oh, thank goodness, right there. Leave your chin resting on top of my head while the rain washes Mass Ave clean below us. Ten hours from now we walk into Kendall Square's birch room and find out whether Christoph Baumann lets donor cash buy Zurich's silence or puts that build hash onto the camera.
Either way, neither of us traded a single week off October 2028, and neither of us shrank Basel down to stay comfortable. Kiss the side of my neck once, Konrad, then kill the lamp so we actually catch real sleep before eight AM.

Konrad turns his lips gently against her throat, pulls the quilt cleanly over them both, and snaps the bedside shade dark as May rain hums along the brick sill.

MIRIAM
Good. Ten hours of honest quiet before Bern convenes. Keep your hand tucked steady around my waist, Konrad; we meet tomorrow wide awake. Good night.

FADE TO BLACK.""",
        "anchors": [
            "sits beside Konrad on the edge of the iron bed.",
            "neither of us shrank Basel down to stay comfortable.",
            "Good night.",
        ],
    },
    289: {  # RESTRAINED TENDER #11 — May 21, 2027, Route 12 Cedar Cabin (post Bern unsealing; two flattened Basel boxes!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Pine-scented May air floats through the open cabin casements. Leaning squarely beside the cedar bench stand two flattened cardboard shipping cartons labeled BASEL - SEPT 1 in crisp black marker. Miriam latches the screen door after Prof. Gert, Tobias, and Nora head back toward Montpelier, then turns toward Konrad with dry, tender honesty.

MIRIAM
You saw the two flattened cartons I brought home from the Montpelier hardware store before supper, and you didn't crack one nervous joke to pretend September first isn't real. Thank you for that, Konrad. Seven months ago we walked out of Alder Ridge carrying nothing except field notebooks and stubbornness; tonight Helvetia-Rhein's veil is lifted in daylight, Zurich's six clean clients stayed protected, and eighteen young Swiss scholars have real public bridge money fighting for them.
And sitting right beside that triumph are two plain cardboard boxes reminding both of us that real life still sends an invoice. Pour two fingers of cold water and come sit with me on the porch quilt before the crickets drown us out.

Konrad sets the cold water on the cedar rail and draws her gently back against his chest on the thick wool blanket as cool Vermont night air brushes the spruce tops outside.

MIRIAM
Listen to how quiet this valley gets once every speakerphone is turned off. No St. Gallen lawyers, no Texas floor whips, no Illinois actuaries, just wind moving through high pine needles and your ribs rising steady behind my shoulder blades.
Thirteen months across an ocean is going to sting like hell on cold Tuesdays, Konrad, and I am still glad we refused every fairy tale that tried to shortcut October 2028. Turn my chin around and kiss me once, quiet and steady, before we head inside to bed.

Konrad cups her cheek softly in the dim porch light, kissing her warm and lingering on the mouth before lifting her hand to walk inside and latch the cedar door against the night breeze.

MIRIAM
Good. Leave those two flat boxes leaning right where they are; we have a whole green Vermont summer before tape touches cardboard. Come to bed now, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "turns toward Konrad with dry, tender honesty.",
            "just wind moving through high pine needles and your ribs rising steady behind my shoulder blades.",
            "Come to bed now, Konrad.",
        ],
    },
    296: {  # SOFT-EROTIC #12 — May 28, 2027, Route 12 Cedar Cabin (post Texas 18-13 loss / Illinois 34-22 win; Week 1-8 syllabus!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Late-May crickets pulse brightly beyond the open casement screens. Miriam caps her black fountain pen over the first eight drafted weeks of her Basel-Geneva European Civic-Anthropology syllabus, stretches both arms high overhead, and turns with a wicked, tired smile toward Konrad setting down two cold glasses of water.

MIRIAM
Weeks One through Eight of Basel and Geneva drafted clean in ink, Konrad, opening with June 2026 Stowe and closing with Cook County's eighty-one-point-two percent Illinois verification, while Texas keeps its own eighteen-to-thirteen statute honestly on the shelf. That is enough federalism for one Friday night; if I write one more footnote about interstate opt-outs, I am throwing my pen into the brook.
Come over here behind my wooden chair and put your hands on my shoulders. Actually, skip the polite massage; pull me straight up out of this chair and walk me backward into the bedroom before I start grading your posture too.

Konrad catches her hands, pulls her smoothly flush against his front, and kisses her hard and laughing as they cross the pine threshold and stumble lightly onto the cool linen mattress.

MIRIAM
Yes, pin my wrists gently against the pillows for one breathless second and drag your mouth warm across my jaw and down the side of my neck while I arch up off the quilt. Push this loose linen shirt straight up over my ribs so I can feel the warmth of your palms gripping bare skin instead of Massachusetts paperwork.
Don't stop at my waist now, Konrad. Slide your lips slow and insistent across my collarbone and down over my breast while my fingers work your belt buckle loose and pull your hips squarely against mine.

Cool cricket-filled night breeze drifts across the casement onto tangled cotton sheets as Miriam locks both hands cleanly behind Konrad's neck, drawing him deep into an unhurried, glowing rhythm.

MIRIAM
Right there, move with me steady and sure while pine air cools our backs and the whole green ridge stays pitch dark outside. Texas kept its law, Illinois built ours in daylight, and September first is still three whole months away. Tonight let every muscle forget Boston and Springfield completely; stay right inside this heat with me until the crickets quit singing.""",
        "anchors": [
            "setting down two cold glasses of water.",
            "pull your hips squarely against mine.",
            "until the crickets quit singing.",
        ],
    },
    301: {  # RESTRAINED TENDER #12 — Jun 3, 2027, Route 12 Cedar Cabin (post St. Gallen Clause 9 win; 3 taped boxes!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

June fireflies drift slowly past dark spruce branches outside the latched screen door. Along the far pine wall sit three neatly taped shipping cartons marked STOWE ARCHIVE, ETHNOGRAPHY, and BASEL BOOKS beside Miriam's completed twelve-week European syllabus. She wipes black marker off her thumb, turns around, and smiles wryly at Konrad setting out two fresh glasses of water.

MIRIAM
Twelve full weeks of Basel and Geneva stapled clean beside three taped boxes, and Judge Ursula Weber just tossed Clause Nine straight out of St. Gallen so Christoph Baumann's six innocent doctoral fellows get their open bridge funding without a single gag clause attached. Not a bad Thursday, even if brown packing tape smells suspiciously like goodbye.
Don't stand over by the pine table looking solemn; come sit on the braided rug beside me and lean back against the cedar bench while the fireflies blink across the meadow. I want twenty quiet minutes watching Vermont turn dark green before June swallows the whole calendar.

Konrad drops down smoothly beside her, stretching his legs across the woven rug as Miriam rests her temple warmly against his shoulder and curls one hand around his forearm.

MIRIAM
Three cartons down, five more to go before late August, and somehow seeing them taped neatly against the wall hurts less than pretending they aren't there. You know what struck me watching Judge Weber rule in St. Gallen today? Even an international banking syndicate couldn't turn six students' rent into hush money once the daylight math hit open court, and Christoph Baumann finally sounded like a scholar instead of a hostage.
Kiss the corner of my mouth once, Konrad, then help me up before my legs fall asleep on this pine floor.

Konrad tilts her chin softly, answering with a slow, quiet, affectionate kiss before pulling her effortlessly to her feet and switching off the cabin's amber reading lamp as they cross toward the dark bedroom.

MIRIAM
Thank you for letting three taped boxes sit right in plain sight without flinching. Hold me close tonight while June hums outside the screens; morning can carry NAIC and Zurich. Good night, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "smiles wryly at Konrad setting out two fresh glasses of water.",
            "curls one hand around his forearm.",
            "Good night, Konrad.",
        ],
    },
    310: {  # RESTRAINED TENDER #13 — Jun 17, 2027, Cambridge Guesthouse (after NAIC 27-23 historic win; eve of FINMA/BaFin!)
        "clean_script": """INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT

Warm June rain murmurs softly across the brick-framed dormer panes. The folded twenty-seven-to-twenty-three NAIC plenary roll-call sheet rests neatly beside NEUP's hardcover, the white overlook card, and Konrad's intact Bern order. Miriam steps barefoot out of her navy conference trousers, pulls on an oversized cotton tee, and sinks with a relieved laugh onto the quilt beside Konrad.

MIRIAM
Twenty-seven to twenty-three in Boston, Texas keeping its own May statute without a single dishonest footnote, Rachel's open MIT code crossing half a country for zero dollars, and Julian Ferrara shaking her hand in front of fifty commissioners like a rival who intends to beat her fair and square next autumn. Eight months of American courtrooms just closed cleanly in broad daylight.
Come sit up against the headboard with me and stretch your legs out; you sat completely still behind that wooden plenary rail for four straight hours without twitching once. Ten hours from now Sabine Hofstetter and German BaFin settle Europe, and then we finally drive back north to Vermont for summer.

Konrad eases onto the pillows beside her, draping his arm naturally around her shoulders as Miriam turns her face into the crook of his neck and exhales a long, happy breath.

MIRIAM
You smell like rain off the Charles River and dark roast coffee. Do you realize that after tomorrow morning, there won't be a single active emergency docket left hanging over our breakfast table all summer long? Just ten green weeks of Stowe trails, Ruth's blackberry loaves, honest packing boxes, and ordinary afternoons before Boston Logan.
Kiss me slow and gentle once, Konrad, right here before the lamp goes dark, and let both of us actually sleep like people who finished their work cleanly.

Konrad brushes his thumb lightly over her cheekbone, kissing her warm and unhurried on the lips before clicking the amber bedside lamp off and gathering her securely against his chest.

MIRIAM
Mmm, perfect. Warm rain on Cambridge brick, zero unfinished scores on American soil, and your steady heartbeat right under my ear. Ten hours until Europe finishes the ledger. Good night, Konrad.

FADE TO BLACK.""",
        "anchors": [
            "sinks with a relieved laugh onto the quilt beside Konrad.",
            "exhales a long, happy breath.",
            "Good night, Konrad.",
        ],
    },
    315: {  # SOFT-EROTIC #13 — Aug 29, 2027, Route 12 Cedar Cabin (final night before Miriam's 13-month Basel flight!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Late-August crickets sing thick and silver beyond the open pine casements. Along the cedar wall stand two buckled suitcases and eight neatly taped shipping boxes beside Miriam's Swissair boarding pass, NEUP's hardcover, and Konrad's Bern slip. Miriam walks slowly across the bare pine floor in a thin linen slip, stopping flush before Konrad with bright, clear-eyed resolve.

MIRIAM
Two packed suitcases, eight taped cartons, a Swissair boarding pass for tomorrow afternoon, and fourteen honest months still standing on your October 2028 Bern order right beside our creased overlook card. Neither of us tried to shrink tomorrow with cute promises, and neither of us asked Bern to shave a single day off the calendar so I wouldn't have to board Terminal E alone.
Now stop looking at those suitcases, Konrad, and look straight at me. Nineteen hours before Boston Logan puts an ocean between us, I am not spending our last Vermont night making careful polite conversation. Come here, wrap both hands firmly around my waist, and memorize me properly.

Konrad draws her flush against his chest, his mouth finding hers with fierce, unhurried depth as she lifts onto her toes, pushes his open flannel shirt clear off his shoulders, and guides him backward toward the wide quilt.

MIRIAM
Yes, lay me straight down across the cool cotton and slide these thin linen straps smoothly off my shoulders while my palms sweep down the bare length of your back. Kiss every inch from the corner of my mouth down across my throat and over the rise of my breast, taking your time so I carry the exact warmth of your hands all the way onto Swiss Federal Railways.
Don't hold back a single ounce of tonight behind stoic polish, Konrad. Press your forehead gently against mine, hook my leg high around your hip, and move deep and steady inside this rhythm while August night air cools our shoulders.

Starlight pours through the pine casements onto tangled linen as Miriam grips his shoulder blades tightly, meeting every breath with luminous, unguarded tenderness that turns ache straight into fierce certainty.

MIRIAM
Right there, stay right over me, mouth warm and open against mine while the crickets carry us past midnight. Thirteen months of salt water, blue airmail letters, and honest work start tomorrow afternoon at Terminal E. Tonight every breath in this cedar room belongs wholly to us; hold me close and don't let go until dawn hits the ridge.""",
        "anchors": [
            "stopping flush before Konrad with bright, clear-eyed resolve.",
            "carry the exact warmth of your hands all the way onto Swiss Federal Railways.",
            "don't let go until dawn hits the ridge.",
        ],
    },
    319: {  # SOFT-EROTIC #14 — Oct 21, 2028, Route 12 Cedar Cabin (GRAND 13-MONTH REUNION NIGHT! Bern censure completed!)
        "clean_script": """INT. ROUTE 12 CEDAR CABIN - NIGHT

Cold October rain patters softly against dark pine casements just as it did two years ago. Orange birch embers glow warmly across pine planks, the tied bundle of thin blue Swiss airmail letters, Bern's freshly stamped October 21, 2028 Completion Certificate sitting cleanly atop the worn 2026 censure slip, and two unpacked European satchels. Miriam sets down her stoneware mug, lets her dark wool cardigan slide onto the cedar bench, and crosses into Konrad's arms barefoot.

MIRIAM
Look at that tied stack of blue Swiss airmail letters resting right beside Bern's stamped October twenty-first Completion Certificate and our creased Alder Ridge overlook card, Konrad. Thirteen real months of salt water, fifteen European ministries, twenty-four exact months served cleanly without one day commuted or one franc taken early, and tonight rain is finally tapping the exact same Vermont pine glass while we stand in the same room again.
We spent all afternoon laughing over unpacked notebooks and scorching onions in that cast-iron skillet just to prove two stubborn adults still know how to share an ordinary Saturday. Now stop grinning at my Swiss sweater and pull it over my head; I waited four hundred and sixteen days to feel your skin without an Atlantic cable between us.

Konrad eases the soft wool cleanly upward off her shoulders, catching her waist firmly as she lets out a warm, breathless laugh and draws his mouth onto hers in a deep, unmistakable homecoming kiss.

MIRIAM
Oh, God, I missed the exact weight of your hands along my ribs and the scrape of your jaw along my neck when birch smoke fills this cabin. Walk me straight over to the hearth quilt, Konrad, and don't hurry past a single inch; undo these collar buttons with both thumbs and drag your lips slow and hot down across my collarbone while I push your shirt clean off onto the planks.
Press me back into the warm wool throw and let your palm sweep steady down my flank and hip while I tangle my fingers into your hair and arch straight up to meet your mouth. Not one Swiss docket, not one boarding pass, not one ocean left anywhere outside that porch door.

Birch firelight washes copper across timber beams and bare skin as Konrad settles flush over her, Miriam wrapping both legs smoothly around his waist and pulling his breath straight against hers in luminous, wholly free cadence.

MIRIAM
Yes, stay right here deep and steady with me, Konrad, chest warm over mine while October rain seals up Route Twelve for the night. Two full years from a secret cup of Montpelier dark roast to two completely unencumbered adults choosing this cedar floor wide awake. Kiss me slow, hold me tight against the firelight, and let Sunday morning find us right here where we belong.""",
        "anchors": [
            "crosses into Konrad's arms barefoot.",
            "Not one Swiss docket, not one boarding pass, not one ocean left anywhere outside that porch door.",
            "let Sunday morning find us right here where we belong.",
        ],
    },
}


def main() -> None:
    beats_path = WORLD_DIR / "beats.jsonl"
    ws_path = WORLD_DIR / "world_state.json"

    beats: list[dict[str, Any]] = [
        json.loads(line) for line in beats_path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]
    assert len(beats) == 320, f"Expected 320 beats, got {len(beats)}"
    by_id: dict[int, dict[str, Any]] = {b["beat_id"]: b for b in beats}
    modified_beats: set[int] = set()

    # 1. Apply Beat 254 scene_title tidy ("Final Act" -> "Spring")
    b254 = by_id[254]
    if b254.get("scene_title") == "Two Envelopes for the Final Act":
        b254["scene_title"] = "Two Envelopes for Spring"
        b254["beat_json"]["turn_metadata"]["scene_title"] = "Two Envelopes for Spring"
        modified_beats.add(254)

    # 2. Apply targeted continuity, omniscience, tenure, travel, jurist & minor repairs
    for bid, ops in TARGETED_REPAIRS.items():
        b = by_id[bid]
        for fld, old, new in ops:
            if fld == "player_input":
                b["player_input"] = must_replace(b["player_input"], old, new, f"Beat {bid} player_input")
            elif fld == "script":
                b["beat_json"]["screenplay_beat"]["script"] = must_replace(
                    b["beat_json"]["screenplay_beat"]["script"], old, new, f"Beat {bid} script"
                )
            else:
                raise ValueError(f"Unknown field {fld}")
        modified_beats.add(bid)

    # 3. Apply ALL 27 bespoke intimate rewrites (preserving inline state_change JSON verbatim!)
    for bid, spec in INTIMATE_REWRITES.items():
        b = by_id[bid]
        old_script = b["beat_json"]["screenplay_beat"]["script"]
        blocks = extract_state_change_blocks(old_script)
        new_script = attach_state_changes(spec["clean_script"], blocks, spec["anchors"], f"Beat {bid} intimate")
        b["beat_json"]["screenplay_beat"]["script"] = new_script
        modified_beats.add(bid)

    # 4. Apply exact non-Beat-16 meta-leak repairs
    for bid, ops in EXACT_META_REPAIRS.items():
        b = by_id[bid]
        for fld, old, new in ops:
            if fld == "player_input":
                b["player_input"] = must_replace(b["player_input"], old, new, f"Beat {bid} meta player_input")
            elif fld == "script":
                # Skip if already replaced by intimate rewrite (e.g., Beat 198 Beat One)
                cur = b["beat_json"]["screenplay_beat"]["script"]
                if bid in INTIMATE_REWRITES and old not in cur:
                    continue
                b["beat_json"]["screenplay_beat"]["script"] = must_replace(cur, old, new, f"Beat {bid} meta script")
            else:
                raise ValueError(f"Unknown field {fld}")
        modified_beats.add(bid)

    # 5. Scrub ALL remaining "Beat Sixteen's ... card" and any stray em/en-dashes across ALL 320 beats
    for idx, b in enumerate(beats):
        bid = b["beat_id"]
        pi_new = scrub_beat16_card(b["player_input"], idx * 3)
        pi_new = pi_new.replace(" \u2014 ", " - ").replace("\u2014", " - ").replace("\u2013", "-")
        sc_raw = b["beat_json"]["screenplay_beat"]["script"]
        sc_new = scrub_beat16_card(sc_raw, idx * 3 + 1)
        if pi_new != b["player_input"] or sc_new != sc_raw:
            b["player_input"] = pi_new
            b["beat_json"]["screenplay_beat"]["script"] = sc_new
            modified_beats.add(bid)

    # 6. Recompute clean_script, inline_state_changes, visible_words, total_words_with_notes for every modified beat
    #    and validate strict mechanical & craft bounds!
    for bid in sorted(modified_beats):
        b = by_id[bid]
        raw_script = b["beat_json"]["screenplay_beat"]["script"]
        clean_script, inline_changes, parse_errs = extract_inline_state_changes(raw_script)
        assert not parse_errs, f"Beat {bid} inline JSON parse errors: {parse_errs}"
        assert len(inline_changes) == len(b.get("inline_state_changes") or []), (
            f"Beat {bid} state_change count drift: {len(inline_changes)} vs {len(b.get('inline_state_changes') or [])}"
        )

        # Strict zero-dash & zero-PERMA checks
        assert "\u2014" not in clean_script and "\u2013" not in clean_script, f"Beat {bid} dash in clean_script"
        assert "\u2014" not in b["player_input"] and "\u2013" not in b["player_input"], f"Beat {bid} dash in player_input"
        assert not re.search(r"\bPERMA\b", clean_script), f"Beat {bid} PERMA in clean_script"

        wc = len(clean_script.split())
        dr = _estimate_dialogue_ratio(clean_script)

        if bid in INTIMATE_REWRITES:
            cliches = [m.group(0) for m in STOCK_CLICHE_RE.finditer(clean_script)]
            assert not cliches, f"Beat {bid} intimate stock cliche detected: {cliches}"
            bare_hits = len(
                re.findall(
                    r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|shoulders|heels?|palm|neck|back|feet)\b",
                    clean_script,
                    re.I,
                )
            )
            assert bare_hits <= 2, f"Beat {bid} bare body part tic > 2: {bare_hits}"
            assert 350 <= wc <= 500, f"Beat {bid} intimate visible_words={wc} out of [350, 500]"
            assert dr >= 0.80, f"Beat {bid} intimate dialogue_ratio={dr} < 0.80"
        else:
            assert 345 <= wc <= 515, f"Beat {bid} visible_words={wc} drifted out of safe bounds"

        b["clean_script"] = clean_script
        b["inline_state_changes"] = inline_changes
        b["parse_errors"] = []
        b["visible_words"] = wc
        b["total_words_with_notes"] = len(json.dumps(b["beat_json"]).split()) + len((b.get("raw_thinking") or "").split())

    # 7. Global zero-defect audit across ALL 320 beats before writing!
    meta_forbidden = re.compile(
        r"(?:\bBeat\s+(?:[A-Z][a-zA-Z0-9-]*|\d+)|\bSeason\s+(?:[A-Z][a-zA-Z0-9-]*|\d+)"
        r"|\bAct\s+(?:One|Two|Three|Four|Five|I|II|III|IV|V|\d+)\b"
        r"|\bSERIES\s+FINALE\s+CLOCK(?:\s+(?:ONE|TWO|\d+))?"
        r"|\bException\s+(?:One|Two|Three|\d+)\b"
        r"|\b(?:two|three|four|five|six)\s+(?:whole\s+)?seasons\b"
        r"|\bChunk\s+[A-Za-z0-9-]+\b|\bSeries\s+Finale\b|\bSeason\s+Finale\b|\bEpilogue\b)",
    )
    seen_12: dict[str, list[int]] = collections.defaultdict(list)
    for b in beats:
        bid = b["beat_id"]
        for fld in ("player_input", "clean_script"):
            txt = b[fld]
            for m in meta_forbidden.finditer(txt):
                ctx = txt[max(0, m.start() - 20) : min(len(txt), m.end() + 30)]
                raise AssertionError(f"Residual meta-leak in Beat {bid} [{fld}]: {m.group(0)!r} in {ctx!r}")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Dash found in Beat {bid} [{fld}]"
        # Check no consecutive duplicate speaker blocks (with no action between)
        blocks_txt = [blk.strip() for blk in re.split(r"\n\s*\n", b["clean_script"]) if blk.strip()]
        prev_spk = None
        for blk in blocks_txt:
            first = blk.splitlines()[0].strip()
            if (
                re.match(r"^[A-Z][A-Z0-9 .'\-]{1,36}(\s*\([^)]+\))?$", first)
                and not re.search(r"[.!?]$", first)
                and not re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", first)
            ):
                base = re.sub(r"\s*\([^)]+\)", "", first).strip()
                assert prev_spk != base, f"Consecutive duplicate speaker {first!r} in Beat {bid}"
                prev_spk = base
            else:
                prev_spk = None

        nw = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in b["clean_script"].split()]
        nw = [w for w in nw if w]
        bset: set[str] = set()
        for i in range(max(0, len(nw) - 11)):
            sh = " ".join(nw[i : i + 12])
            assert sh not in bset, f"Intra-beat 12-gram repetition in Beat {bid}: {sh!r}"
            bset.add(sh)
            seen_12[sh].append(bid)

    cross_5 = [(sh, bids) for sh, bids in seen_12.items() if len(bids) >= 5]
    assert not cross_5, f"Cross-beat >=5 12-gram repetition still present: {cross_5[:5]}"

    cross_4 = [(sh, bids) for sh, bids in seen_12.items() if len(bids) >= 4]
    print(f"[PRE-WRITE CHECK] modified_beats={len(modified_beats)} | cross_5_12grams={len(cross_5)} | cross_4_12grams={len(cross_4)}")
    for sh, bids in cross_4[:8]:
        print(f"  (info cnt=4) beats={bids}: {sh!r}")

    # 8. Write updated beats.jsonl
    with beats_path.open("w", encoding="utf-8") as f:
        for b in beats:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")

    # 9. Clean and sync world_state.json (Miriam age=27, Claire role, Judge Sandra Pellegrini, dashes)
    ws_text = ws_path.read_text(encoding="utf-8")
    ws_text = ws_text.replace("\u2014", ", ").replace("\u2013", "-")
    ws_text = ws_text.replace("her co-founder CFO Grant Halvorsen", "Meridian managing partner and CFO Grant Halvorsen")
    ws_text = ws_text.replace(
        "orientation begins now under Judge Morales",
        "orientation begins now under Judge Sandra Pellegrini",
    )
    ws_text = ws_text.replace(
        "federal clerkship spotless under Judge Morales",
        "federal clerkship spotless under Judge Sandra Pellegrini",
    )
    ws_text = ws_text.replace(
        "First Circuit firewall under Judge Morales",
        "First Circuit conflict screen for Judge Sandra Pellegrini alongside Judge Morales's Burlington wall",
    )
    ws_text = ws_text.replace(
        "verify ethics clearance with Judge Morales tomorrow morning",
        "verify ethics clearance with Judge Pellegrini and Judge Morales tomorrow morning",
    )
    ws_text = ws_text.replace(
        "Cleared by Judge Morales post-dismissal",
        "Cleared by Judge Morales and Judge Pellegrini post-dismissal",
    )
    ws_text = ws_text.replace(
        "Judge Morales's federal appellate clerkship firewall",
        "Judge Morales's Burlington chambers wall and incoming First Circuit conflict screen for Judge Pellegrini",
    )
    ws_text = ws_text.replace(
        "marcus_plans_to_weaponize_beat_16_index_card_and_dorchester_log_as_unlicensed_lab_claim",
        "marcus_plans_to_weaponize_public_oct_15_16_aarc_journal_pages_and_dorchester_log",
    )
    ws_text = ws_text.replace(
        "Elliot Marcus telegraphs his surprise rebuttal angle linking Beat 16's card and Dorchester to Konrad's censure",
        "Elliot Marcus telegraphs his surprise rebuttal angle linking Miriam's public October 15-16 AARC journal pages and Dorchester to Konrad's censure",
    )
    ws_text = ws_text.replace(
        "cbp_terminal_e_supervisor_code_and_marcus_beat_16_rebuttal_angle",
        "cbp_terminal_e_supervisor_code_and_marcus_aarc_journal_rebuttal_angle",
    )
    ws_obj = json.loads(ws_text)
    if "npc_miriam" in (ws_obj.get("entities") or {}):
        mir = ws_obj["entities"]["npc_miriam"]
        if (mir.get("state") or {}).get("age") == 26:
            mir["state"]["age"] = 27
        for h in mir.get("history") or []:
            if h.get("beat_id") == 318:
                if (h.get("changes") or {}).get("age") == 26:
                    h["changes"]["age"] = 27
                if isinstance(h.get("cause"), str):
                    h["cause"] = h["cause"].replace("(age 26)", "(age 27)")
    ws_path.write_text(json.dumps(ws_obj, indent=2, ensure_ascii=False), encoding="utf-8")

    # 10. Reload via RPGStateEngine and regenerate FULL_SCREENPLAY.fountain cleanly
    engine = RPGStateEngine.load_checkpoint(WORLD_DIR)
    fountain_path = WORLD_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert fountain_txt.count("\u2014") == 0, "Em-dash found in FULL_SCREENPLAY.fountain"
    assert fountain_txt.count("\u2013") == 0, "En-dash found in FULL_SCREENPLAY.fountain"
    assert len(re.findall(r"\bPERMA\b", fountain_txt)) == 0, "PERMA found in FULL_SCREENPLAY.fountain"

    print(
        f"[REPAIR COMPLETE] Updated {len(modified_beats)} beats in beats.jsonl, "
        f"updated world_state.json, regenerated FULL_SCREENPLAY.fountain"
    )
    print(f"[SCREENPLAY EXPORT] {json.dumps(sp_info)}")


if __name__ == "__main__":
    main()
