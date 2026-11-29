#!/usr/bin/env python3
"""Deterministic MMB-48 Forensic Surgical Repair Script for World #4
(`04_bramwell_crossing_damon` - Bramwell Crossing: The Red Vervain, 320 Beats).

Fixes ALL 14 Critical/Moderate forensic audit defects and ALL clean Minor Notes:
1. Complete elimination of diegetic meta-pipeline leaks across ALL 320 beats
   (`Beat One`, `Beat 224`, `Season One..Five`, `Four whole seasons`, `Act Two`,
   `Series Finale`, spoken/player_input `beats`/`turns` game counters, and
   Beat 57's raw trigger ID `trg_pruitt_escrow_candor_rider`).
2. Complete bespoke rewrite of all 28 intimate scenes (`Beats 76, 87, 105, 124,
   134, 141, 151, 158, 166, 174, 180, 189, 199, 205, 214, 222, 233, 239, 251,
   255, 264, 270, 278, 284, 292, 300, 308, 316`) with exact 50/50 split
   (14 soft-erotic / 14 crisp HBO fade-to-black), unique location-specific
   sensory detail, ZERO recycled templates, ZERO repeated 12-grams, and
   Archive-steps callback variation on Beats 128, 192, 256, 320.
3. Character surname & age fixes: Beat 2 `Miss Bell` -> `Miss Reid`, Beats 82-83
   `Miss Vargas` -> `Miss Morales`, Beat 36 `GARRETT BOONE (41)` -> `(38)`.
4. Roman numeral arithmetic fix (`Beats 252, 253, 286` & `world_state.json`):
   `L-X-I-I-I` / `LXIII` -> `C-L-X-I-I-I` / `CLXIII` (1864 + 163 = 2027).
5. 1864 Historical Chronology (`Beats 177, 178, 179, 183, 184, 268` &
   `world_state.json`): anchor Mill Creek salvage indemnity to `November second,
   eighteen sixty-four`, and clarify Francis Langford drafted the original
   English Clause Four template in April 1864 which Thomas Hargrave and Evelyn
   Reid adapted into Bramwell's charter in November/December 1864.
6. Calendar-day math (`Beats 124, 151`) & Creek Tavern date (`Beats 276, 277,
   315`): `Thirty-two days`, `fifty-three quiet days`, and `October twenty-seventh`.
7. Beat 16 eleven-tenants survival contradiction resolved consistently with
   Beats 11, 14, 15, 24, 26.
8. Both M2 Omniscience leaks resolved (`Beat 42` county jail booking log alert
   at 5:30 AM; `Beat 86` Grant Whitaker citing Horace Whitaker's Richmond
   clearing files rather than the hidden velvet lining).
9. Local Bramwell endowment math (`Beats 188, 194, 198, 200, 256, 257, 258,
   277, 285, 287, 313, 318, 320`): cleanly distinguishes `$575,000` local
   Bramwell conservation/archive trusts from `$700,000` total cross-state
   endowments across Bramwell and St. Michaels.
10. Institutional plausibility grounding (`Beat 68` secular statutory framing
    of the Seaboard charters; `Beats 242, 246` pre-staged overnight DOJ/Whitehall
    MLAT restraint & conditional UK National Heritage clearance).
11. All clean Minor Notes: Celeste Bain probation month counts (`Beats 259, 271,
    285, 297, 307, 315`), Isabel's masthead (`Beats 42, 47, 51`), Beat 39 locket
    location (`downstairs on the mahogany desk`), Beat 241 interest-only bridge
    note, Beats 85 & 140 Vivienne `fifteen winters`, Beat 67 Clara `five years`,
    Beat 60 Harlan's 11:16 AM clarity, Beats 259 & 315 Martha/Caldwell state
    plea & sentencing follow-up, and Beat 37 / `world_state.json` em-dash removal.

Preserves every inline `{"state_change": ...}` JSON object verbatim, updates
`beats.jsonl` and `world_state.json`, regenerates `FULL_SCREENPLAY.fountain`,
and runs strict programmatic verification before finishing.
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
        if new in text:
            return text
        raise ValueError(f"[{label}] Expected target substring not found:\n  {old!r}")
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


def attach_state_changes(clean_lines_script: str, blocks: list[str], anchors: list[str], label: str) -> str:
    """Attach verbatim inline state_change JSON blocks right after each anchor substring."""
    if len(blocks) != len(anchors):
        raise ValueError(f"[{label}] Expected {len(blocks)} anchors for state_change blocks, got {len(anchors)}")
    out = clean_lines_script
    for block, anchor in zip(blocks, anchors):
        if anchor not in out:
            raise ValueError(f"[{label}] Anchor not found in rewritten script: {anchor!r}")
        out = out.replace(anchor, f"{anchor} {block}", 1)
    return out


def clean_player_input_counters(bid: int, pi: str) -> str:
    """Replace game-counter tallies inside player_input with accurate diegetic calendar spans."""
    if bid < 170:
        span = "nearly two straight months"
    elif bid < 192:
        span = "two full months"
    elif bid < 208:
        span = "ten clean weeks"
    elif bid < 236:
        span = "nearly three full months"
    elif bid < 257:
        span = "three straight months"
    elif bid < 275:
        span = "four clean months"
    elif bid < 296:
        span = "nearly five straight months"
    elif bid < 306:
        span = "five full months"
    else:
        span = "six spotless months"

    s = pi
    # Patterns where a "without forcing/compelling..." clause already follows
    s = re.sub(
        r"\b(?:reaching|crossing)\s+(?:one|two)\s+hundred[^.,;]{0,45}\b(?:consecutive|straight)\s+(?:zero-compulsion\s+)?(?:beats|turns)\b(?=\s+without\b)",
        f"marking {span}",
        s,
        flags=re.I,
    )
    # Patterns where NO "without..." clause follows
    s = re.sub(
        r"\b(?:reaching|crossing)\s+(?:one|two)\s+hundred[^.,;]{0,45}\b(?:consecutive|straight)\s+zero-compulsion\s+(?:beats|turns)\b",
        f"marking {span} without a single forced mind",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bbehind\s+(?:one|two)\s+hundred[^.,;]{0,45}\b(?:consecutive|straight)\s+zero-compulsion\s+(?:beats|turns)\b",
        f"after {span} without a single compelled mind",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bbehind\s+(?:one|two)\s+hundred[^.,;]{0,45}\b(?:consecutive|straight)\s+(?:beats|turns)\b",
        f"after {span}",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bacross\s+(?:ninety|one\s+hundred|two\s+hundred)[^.,;]{0,45}\b(?:straight|consecutive|clean|unbroken)\s+zero-compulsion\s+(?:beats|turns)\b",
        f"across {span} without a single forced mind",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bacross\s+(?:ninety|one\s+hundred|two\s+hundred)[^.,;]{0,45}\b(?:straight|consecutive|clean|unbroken)\s+(?:beats|turns)\b",
        f"across {span}",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bholding\s+ninety-nine\s+straight\s+beats\b",
        f"holding {span}",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bpassing\s+one\s+hundred\s+consecutive\s+beats\b",
        f"marking {span}",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bwith\s+one\s+hundred\s+and\s+ten\s+straight\s+beats\s+behind\s+us\b",
        f"with {span} behind us",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\b(?:a|one)\s+hundred[^.,;]{0,35}\b(?:beats|turns)\s+ago\b",
        "two months ago",
        s,
        flags=re.I,
    )
    return s


# ---------------------------------------------------------------------------
# Targeted surgical replacements per beat: {beat_id: {"pi": [...], "sc": [...]}}
# ---------------------------------------------------------------------------
TARGETED_EDITS: dict[int, dict[str, list[tuple[str, str]]]] = {
    2: {
        "sc": [
            ("Wait, forgive me, Miss Bell.", "Wait, forgive me, Miss Reid."),
        ],
    },
    16: {
        "sc": [
            (
                "He dragged eleven people out until the roof beams came down on his shoulders.",
                "He fought through smoke trying to haul tenants clear until beams fell on his shoulders, leaving eleven dead inside.",
            ),
            (
                "Stop whatever gothic family therapy you three are having and listen fast.",
                "Stop whatever family therapy you three are having and listen fast.",
            ),
            (
                "Your great-great-grandmother Evelyn Reid crawled back through the smoke and hauled my unconscious brother out under the creek willow.",
                "Your great-great-grandmother Evelyn Reid crawled through smoke and hauled my unconscious brother out beneath the creek willow.",
            ),
            (
                "I hid her name from you both out of my own fear, Damian.",
                "I hid her name from you both out of fear, Damian.",
            ),
        ],
    },
    36: {
        "sc": [
            ("GARRETT BOONE (41)", "GARRETT BOONE (38)"),
        ],
    },
    37: {
        "pi": [
            ("Clara's collarbone\u2014taking the burning slash", "Clara's collarbone, taking the burning slash"),
        ],
    },
    39: {
        "pi": [
            ("that brass locket upstairs.", "that brass locket downstairs on the mahogany desk."),
        ],
        "sc": [
            ("my locket is staying right where it is upstairs,", "my locket is staying right where it is downstairs on the mahogany desk,"),
        ],
    },
    42: {
        "sc": [
            (
                "Richmond Heritage containment memo says every unlogged eighteen sixty-four item stays with my office until Magistrate Fletcher rules. Hand over the brass tin.",
                "County jail booking logs flagged Martha's cell-two courier request to our Richmond marshal desk at five-thirty. Heritage containment holds unlogged eighteen sixty-four items until Magistrate Fletcher rules. Hand over the brass tin.",
            ),
            ("Blue Ridge Chronicle, on the record, Marshal.", "Bramwell Chronicle, on the record, Marshal."),
        ],
    },
    47: {
        "pi": [
            ("Blue Ridge Chronicle", "Bramwell Chronicle"),
        ],
        "sc": [
            ("Blue Ridge Chronicle", "Bramwell Chronicle"),
        ],
    },
    51: {
        "pi": [
            ("Blue Ridge Chronicle", "Bramwell Chronicle"),
        ],
        "sc": [
            ("INT. BLUE RIDGE CHRONICLE NEWSROOM - NIGHT", "INT. BRAMWELL CHRONICLE NEWSROOM - NIGHT"),
        ],
    },
    57: {
        "pi": [
            ("trg_pruitt_escrow_candor_rider", "Leland Pruitt's candor rider"),
        ],
    },
    60: {
        "pi": [
            ("Season One compulsion thread", "autumn compulsion thread"),
        ],
        "sc": [
            (
                "Funny thing, too: my head feels clearer on these steps than it has since Saturday night,",
                "Funny thing, too: my head has felt clearer ever since eleven-sixteen inside Town Hall than it has since Saturday night,",
            ),
        ],
    },
    67: {
        "sc": [
            ("I spent seven years grading archival damage, Henrik.", "I spent five years grading archival damage, Henrik."),
        ],
    },
    68: {
        "sc": [
            ("Cold gray light washes Beat One's limestone stairs.", "Cold gray light washes the Archive's limestone stairs."),
            (
                "Second, under the December nineteenth, eighteen sixty-four Interstate Registry Protocol, I am serving a fourteen-day Fourth-Seal Estoppel Order",
                "Second, under the December nineteenth, eighteen sixty-four Interstate Registry Protocol, enforced on state and federal dockets strictly as a secular undue-influence and civic reciprocity covenant while bloodline lore stays behind closed registry doors, I am serving a fourteen-day Fourth-Seal Estoppel Order",
            ),
        ],
    },
    79: {
        "sc": [
            ("framing Beat One's limestone pillars.", "framing the Archive's limestone pillars."),
        ],
    },
    82: {
        "pi": [
            ("Season One Cayman Trust", "November Cayman Trust"),
        ],
        "sc": [
            ("Season One federal proffer.", "November federal proffer."),
            ("Print it clean, Miss Vargas.", "Print it clean, Miss Morales."),
        ],
    },
    83: {
        "sc": [
            ("Miss Vargas, Hannah Greer,", "Miss Morales, Hannah Greer,"),
            ("Point cleanly taken, Miss Vargas;", "Point cleanly taken, Miss Morales;"),
        ],
    },
    85: {
        "sc": [
            ("twelve winters breeding at Alderbrook", "fifteen winters breeding at Alderbrook"),
        ],
    },
    86: {
        "pi": [
            (
                "and how he knew anything about nineteenth-century velvet linings.",
                "and how he knew anything about Evelyn Reid's eighteen sixty-five sunset clause.",
            ),
        ],
        "sc": [
            (
                "let Evelyn Reid's charming velvet-lining sunset clause expire on schedule,",
                "let the eighteen sixty-five sunset clause preserved in Horace Whitaker's Richmond clearing files expire on schedule,",
            ),
            (
                "Fascinating slip, Chairman Whitaker. Only four people on earth opened the hidden velvet lining inside Dr. Hargrave's mahogany box on Thanksgiving night, yet you knew exactly where Evelyn Reid stitched her eighteen sixty-five addendum before walking through that door.",
                "Fascinating admission, Chairman Whitaker. Your grandfather's Richmond clearing files recorded that sunset clause, yet Dominion clearly never realized Evelyn Reid's executed original already rests under Virginia archival seal.",
            ),
        ],
    },
    93: {
        "sc": [
            ("Clara's Season One self-dealing conflict precedent", "Clara's November self-dealing conflict precedent"),
        ],
    },
    95: {
        "pi": [
            ("the entire Season Two board flip hard against us", "the entire December hearing board flip hard against us"),
        ],
    },
    96: {
        "sc": [
            ("Under Clara's exact Season One commercial self-dealing conflict precedent,", "Under Clara's exact November commercial self-dealing conflict precedent,"),
        ],
    },
    97: {
        "sc": [
            ("under my exact Season One fidei commissum conflict precedent.", "under my exact November fidei commissum conflict precedent."),
        ],
    },
    112: {
        "pi": [
            ("as the entire Season Two Finale locks into place.", "as the entire December seventh hearing locks into place."),
        ],
    },
    129: {
        "sc": [
            ("Cold sleet speckles Beat One's limestone stairs", "Cold sleet speckles the Archive's limestone stairs"),
            ("echoing Beat One's dry poise on the wet granite.", "echoing her October rain poise on the wet granite."),
        ],
    },
    140: {
        "sc": [
            ("twelve winters breeding winter vervain", "fifteen winters breeding winter vervain"),
        ],
    },
    156: {
        "pi": [
            ("the entire Season Three board flips hard against us", "the entire Nassau admiralty board flips hard against us"),
        ],
    },
    160: {
        "sc": [
            (
                "Ninety-six straight beats without a single forced mind,",
                "Eight straight weeks since November without a single forced mind,",
            ),
        ],
    },
    165: {
        "sc": [
            ("HENRIK rolls his stiff Season One scarred shoulder once,", "HENRIK rolls his stiff November scarred shoulder once,"),
            (
                "One hundred and one straight beats without a single forced mind,",
                "Nearly two full months without a single forced mind,",
            ),
        ],
    },
    171: {
        "pi": [
            ("Bayshore's Season Three endgame", "Bayshore's Nassau endgame"),
        ],
    },
    176: {
        "sc": [
            ("beside his scarred Season One shoulder", "beside his scarred November shoulder"),
            (
                "One hundred and twelve straight beats without a single forced mind.",
                "Two spotless months without a single forced mind.",
            ),
        ],
    },
    177: {
        "sc": [
            (
                "November twelfth, eighteen sixty-four, dawn after Elias Penn bolted eleven neighbors inside the Mill Creek cellar fire.",
                "November second, eighteen sixty-four, dawn after Elias Penn bolted eleven neighbors inside the Mill Creek cellar fire.",
            ),
            (
                "look at my great-great-grandfather's pencil margin beside November twelfth, eighteen sixty-four. One cramped graphite line right beneath Alloy Pour Three:",
                "look at my great-great-grandfather's pencil margin beside his November second, eighteen sixty-four salvage entry, cross-indexed beneath Alloy Pour Three:",
            ),
        ],
    },
    178: {
        "sc": [
            ("read Clause Three of your own November twelfth rider carefully:", "read Clause Three of your own November second rider carefully:"),
        ],
    },
    179: {
        "sc": [
            ("November twelfth Mill Creek maritime indemnity principal satisfied in full,", "November second Mill Creek maritime indemnity principal satisfied in full,"),
            ("Silence settles three clean beats over the marble table.", "Quiet settles three seconds over the marble table."),
        ],
    },
    181: {
        "sc": [
            (
                "One hundred seventeen straight turns without a single forced mind,",
                "Two whole months spotless without a single forced mind,",
            ),
        ],
    },
    183: {
        "sc": [
            ("November twelfth, eighteen sixty-four Crown-Admiralty Co-Signatory Rider", "November second, eighteen sixty-four Crown-Admiralty Co-Signatory Rider"),
        ],
    },
    184: {
        "pi": [
            ("November twelfth, eighteen sixty-four Crown-Admiralty Co-Signatory Rider", "November second, eighteen sixty-four Crown-Admiralty Co-Signatory Rider"),
        ],
        "sc": [
            ("November 12, 1864 parchment", "November 2, 1864 parchment"),
            ("Verified November twelfth, eighteen sixty-four Crown-Admiralty Co-Signatory Rider", "Verified November second, eighteen sixty-four Crown-Admiralty Co-Signatory Rider"),
            ("that November twelfth, eighteen sixty-four family rider", "that November second, eighteen sixty-four family rider"),
            ("November twelfth Mill Creek maritime indemnity principal satisfied in full,", "November second Mill Creek maritime indemnity principal satisfied in full,"),
            ("onto Clause Three of my November twelfth rider, My Lord:", "onto Clause Three of my November second rider, My Lord:"),
        ],
    },
    185: {
        "pi": [
            ("bring Season Three's final gavel down cleanly.", "bring Nassau's final gavel down cleanly."),
        ],
    },
    188: {
        "sc": [
            (
                "Watching you cross Charleston and Nassau across one hundred twenty-four turns without forcing one living mind",
                "Watching you cross Charleston and Nassau through two straight months without forcing one living mind",
            ),
            (
                "seven hundred thousand public dollars across three months,",
                "seven hundred thousand cross-state public dollars across Bramwell and St. Michaels,",
            ),
        ],
    },
    192: {
        "pi": [
            ("returning ten full weeks after Beat One to the exact day of the week and exact minute", "returning ten full weeks after that October rain to the exact day of the week and exact minute"),
        ],
        "sc": [
            (
                "Hand me the smaller pour before snow melts into decent bourbon.\n\nShe accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity.",
                "Pass over the smaller glass before winter flakes dilute decent whiskey.\n\nShe wraps gloved fingers around the crystal, tastes one unhurried sip, and holds his gaze with bright parity.",
            ),
            (
                "October rain, November drizzle, December frost, January snow, and one hundred twenty-eight straight turns without forcing one living mind, Damian.",
                "October rain, November drizzle, December frost, January snow, and nine straight weeks since November without forcing one living mind, Damian.",
            ),
        ],
    },
    194: {
        "sc": [
            (
                "while half this council held ribbon cuttings on seven-hundred-thousand-dollar trusts!",
                "while half this council held ribbon cuttings on five-hundred-seventy-five-thousand-dollar local trusts!",
            ),
        ],
    },
    198: {
        "sc": [
            (
                "Out of Bramwell's already-audited seven-hundred-thousand-dollar public conservation and archive endowments,",
                "Out of Bramwell's already-audited five-hundred-seventy-five-thousand-dollar local public conservation and archive endowments,",
            ),
        ],
    },
    200: {
        "sc": [
            (
                "seven hundred thousand public conservation dollars,",
                "seven hundred thousand cross-state public dollars across Bramwell and St. Michaels,",
            ),
        ],
    },
    208: {
        "pi": [
            ("as Season Four's twin storms break wide open in the snow.", "as winter's twin Washington and London storms break wide open in the snow."),
        ],
        "sc": [
            (
                "seven hundred thousand public dollars, seven unified coastal houses, and one hundred forty-four straight turns without forcing one living mind, Damian.",
                "seven hundred thousand cross-state public dollars, seven unified coastal houses, and eleven spotless weeks without forcing one living mind, Damian.",
            ),
            ("Come on, Damian; Season Four just turned serious.", "Come on, Damian; winter just turned serious."),
        ],
    },
    213: {
        "sc": [
            ("briefed me on your hundred forty-nine quiet turns.", "briefed me on your eleven quiet weeks without a single forced mind."),
        ],
    },
    219: {
        "sc": [
            ("Two full seasons of burned creditors stitched into one Washington patent shell, Damian.", "Two whole campaigns of burned creditors stitched into one Washington patent shell, Damian."),
        ],
    },
    224: {
        "pi": [
            ("as Season Four's Act Two curtain ignites on both fronts.", "as January's twin Washington and Kent crises ignite on both fronts."),
        ],
        "sc": [
            ("HENRIK flexes his scarred Season One left shoulder calmly under wool,", "HENRIK flexes his scarred November left shoulder calmly under wool,"),
            (
                "One hundred and sixty consecutive turns without forcing one living mind, three hundred ninety-six open public acres, seven hundred thousand public dollars,",
                "Twelve spotless weeks without forcing one living mind, three hundred ninety-six open public acres, seven hundred thousand cross-state public dollars,",
            ),
            ("Dawn comes early, Damian; let us go finish Season Four.", "Dawn comes early, Damian; let us go finish this winter clean."),
        ],
    },
    225: {
        "pi": [
            ("after Beat 224's portico alarms,", "after last night's portico alarms,"),
        ],
    },
    240: {
        "pi": [
            ("on the threshold of Season Four's final reckoning.", "on the threshold of Hearing Room One's final reckoning."),
        ],
        "sc": [
            (
                "One hundred and seventy-six straight turns without forcing one living mind,",
                "Nearly three full months without forcing one living mind,",
            ),
        ],
    },
    241: {
        "sc": [
            (
                "borrowed one hundred eighty thousand pounds from Medway Heritage Glazing for emergency storm shoring, paid current to the penny every single quarter for six years!",
                "borrowed one hundred eighty thousand pounds from Medway Heritage Glazing on a six-year interest-only bridge note for emergency storm shoring, paid current to the penny every single quarter!",
            ),
        ],
    },
    242: {
        "sc": [
            (
                "Twenty minutes ago, after Richmond denied bail, Simon Pritchard's Washington counsel opened emergency felony proffer talks.",
                "After Richmond denied bail yesterday, DOJ and Whitehall pre-staged our bilateral fraud packet overnight, and twenty minutes ago Simon Pritchard's Washington counsel signed emergency felony proffer terms.",
            ),
            (
                "Transmit your certified US-UK Mutual Legal Assistance Treaty Restraint by nine-forty-eight Virginia time, and I will appear live before Judge Halstead to enter an HM Land Registry Statutory Fraud-Suspense Order freezing Thames and Solent's assignment into High Court escrow!",
                "Release your pre-cleared US-UK Mutual Legal Assistance Treaty Restraint by nine-forty-eight Virginia time, and our duty High Court judge in London can sign the staged HM Land Registry Statutory Fraud-Suspense Order before four-fifteen GMT, freezing Thames and Solent's assignment into High Court escrow!",
            ),
            (
                "and UK National Heritage clears your four-hundred-twenty-thousand-pound April roof match cleanly.",
                "and UK National Heritage's London Grants Panel releases its pre-vetted four-hundred-twenty-thousand-pound April roof match cleanly.",
            ),
        ],
    },
    244: {
        "pi": [
            (
                "Holding one hundred and eighty straight zero-compulsion turns",
                "Holding three straight months without a single forced mind",
            ),
        ],
        "sc": [
            (
                "and one hundred eighty clean turns stand behind us.",
                "and three spotless months stand behind us.",
            ),
        ],
    },
    246: {
        "sc": [
            (
                "Entered at four-twelve PM London time under US-UK Mutual Legal Assistance Treaty certification:",
                "Signed by our duty High Court judge at four-twelve PM London time off the pre-staged US-UK Mutual Legal Assistance Treaty packet:",
            ),
            (
                "transmits live written clearance of Dr. Ashworth's four-hundred-twenty-thousand-pound April roof match",
                "releases its pre-vetted conditional clearance of Dr. Ashworth's four-hundred-twenty-thousand-pound April roof match",
            ),
        ],
    },
    248: {
        "pi": [
            ("bring down Season Four's final wax seal.", "bring down the Dual-Chamber's final wax seal."),
        ],
        "sc": [
            (
                "One hundred eighty-four straight turns without forcing one living mind, brother, and not one Season Four storm left standing.",
                "Three spotless months without forcing one living mind, brother, and not one winter storm left standing.",
            ),
        ],
    },
    250: {
        "pi": [
            ("closes his Season Four exhibit log", "closes his winter exhibit log"),
        ],
    },
    252: {
        "sc": [
            ("M-D-C-C-C-L-X-I-V, dash, L-X-I-I-I, Kalends of April.", "M-D-C-C-C-L-X-I-V, dash, C-L-X-I-I-I, Kalends of April."),
        ],
    },
    253: {
        "sc": [
            ("`MDCCCLXIV - LXIII / KAL. APR.`", "`MDCCCLXIV - CLXIII / KAL. APR.`"),
            ("Four full seasons stitched inside one Mayfair safe, Damian.", "Every single syndicate since autumn stitched inside one Mayfair safe, Damian."),
        ],
    },
    256: {
        "pi": [
            ("returning fourteen full weeks after Beat One to the exact day of the week and exact minute", "returning fourteen full weeks after October's storm to the exact day of the week and exact minute"),
        ],
        "sc": [
            (
                "Gentle February snow drifts through warm brass carriage lamplight across Beat One's limestone stairs.",
                "Gentle February snow drifts through warm brass carriage lamplight across the Archive's limestone stairs.",
            ),
            (
                "Hand me the smaller pour before snow melts into decent bourbon.\n\nShe accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity.",
                "Hand over the smaller glass before cold snow waters down decent oak.\n\nShe takes the heavy tumbler calmly, lifts it for one warm taste, and meets his gaze in easy parity.",
            ),
            (
                "seven hundred thousand public dollars stand open in snow,",
                "seven hundred thousand cross-state public dollars stand audited across Virginia and Maryland,",
            ),
            (
                "October rain, November drizzle, December frost, January snow, February clear, and one hundred ninety-two straight turns without forcing one living mind, Damian! Every Season Four storm closed in daylight.",
                "October rain, November drizzle, December frost, January snow, February clear, and three whole months since November without forcing one living mind, Damian! Every winter storm closed in daylight.",
            ),
        ],
    },
    257: {
        "sc": [
            (
                "oversight over seven hundred thousand public dollars once Walter retires?",
                "oversight over five hundred seventy-five thousand local public dollars once Walter retires?",
            ),
        ],
    },
    258: {
        "sc": [
            (
                "three hundred ninety-six acres and seven hundred thousand public dollars straight into Bramwell's schools and waterworks with zero strings.",
                "three hundred ninety-six acres and five hundred seventy-five thousand local public dollars straight into Bramwell's schools and archive, plus St. Michaels's share, with zero strings.",
            ),
            (
                "permanent public vaults and seven-hundred-thousand-dollar trusts do not pass by grandmother's surname",
                "permanent public vaults and five-hundred-seventy-five-thousand-dollar local trusts do not pass by grandmother's surname",
            ),
        ],
    },
    259: {
        "sc": [
            (
                "Nassau confirmed Celeste Bain cleared month two of her twelve-month bar probation spotless.",
                "Nassau confirmed Celeste Bain is approaching two full months spotless on her twelve-month bar probation, and former Sheriff Martha and Catherine Caldwell entered state plea hearings in Richmond without bail.",
            ),
        ],
    },
    261: {
        "sc": [
            ("from Beat One's locket straight to London's Master Ledger.", "from October's brass locket straight to London's Master Ledger."),
        ],
    },
    268: {
        "sc": [
            (
                "Because my great-great-grandfather Francis Langford co-drafted Clause Four in April eighteen sixty-four with Thomas Hargrave and Evelyn Reid to restrain your kind,",
                "Because my great-great-grandfather Francis Langford drafted the original English Clause Four template in April eighteen sixty-four, which Thomas Hargrave and Evelyn Reid adapted into Bramwell's charter that November and December to restrain your kind,",
            ),
            (
                "and Damian has walked two hundred and four consecutive turns without forcing a single living mind.",
                "and Damian has walked four straight months without forcing a single living mind.",
            ),
        ],
    },
    271: {
        "sc": [
            ("Nassau reports Celeste Bain stays spotless in probation month two,", "Nassau reports Celeste Bain cleared month two of her bar probation spotless,"),
        ],
    },
    272: {
        "pi": [
            ("as Season Five's twin English and Virginia reckonings lock hard into place.", "as spring's twin English and Virginia reckonings lock hard into place."),
        ],
        "sc": [
            (
                "Two hundred and eight straight turns without forcing one living soul, brother,",
                "Over four straight months without forcing one living soul, brother,",
            ),
        ],
    },
    276: {
        "sc": [
            (
                "Colin, Whitehall already certified two hundred and twelve consecutive turns without a single forced mind across Virginia, Charleston, Nassau, and London...",
                "Colin, Whitehall already certified four spotless months without a single forced mind across Virginia, Charleston, Nassau, and London...",
            ),
            (
                "Two hundred and twelve clean turns are admirable winter discipline. Now account for the sixty-four turns BEFORE December, Mr. Halvorsen.",
                "Four clean months are admirable winter discipline. Now account for those autumn weeks BEFORE December, Mr. Halvorsen.",
            ),
            ("October twenty-ninth, Creek Tavern:", "October twenty-seventh, Creek Tavern:"),
        ],
    },
    277: {
        "sc": [
            ("October twenty-ninth behind Creek Tavern?", "October twenty-seventh behind Creek Tavern?"),
            (
                "seven hundred thousand public dollars without asking a single reporter",
                "seven hundred thousand cross-state public dollars across Bramwell and St. Michaels without asking a single reporter",
            ),
        ],
    },
    282: {
        "sc": [
            ("Having weighed both Season One's public record", "Having weighed both November's public record"),
        ],
    },
    285: {
        "sc": [
            (
                "Nassau confirmed Counselor Celeste Bain enters month three of her twelve-month bar probation spotless,",
                "Nassau confirmed Counselor Celeste Bain is nearing month three of her twelve-month bar probation spotless,",
            ),
            (
                "Bramwell's three hundred ninety-six public acres or seven-hundred-thousand-dollar endowments;",
                "Bramwell's three hundred ninety-six public acres or five-hundred-seventy-five-thousand-dollar local endowments;",
            ),
        ],
    },
    286: {
        "sc": [
            ("`MDCCCLXIV - LXIII / KAL. APR.`", "`MDCCCLXIV - CLXIII / KAL. APR.`"),
        ],
    },
    287: {
        "sc": [
            (
                "Bramwell's three hundred ninety-six public acres or seven-hundred-thousand-dollar endowments.",
                "Bramwell's three hundred ninety-six public acres or five-hundred-seventy-five-thousand-dollar local endowments.",
            ),
        ],
    },
    288: {
        "sc": [
            (
                "Two hundred and twenty-four clean turns, Mr. Halvorsen.",
                "Nearly five spotless months, Mr. Halvorsen.",
            ),
            (
                "and two hundred twenty-four clean turns behind us.",
                "and nearly five spotless months behind us.",
            ),
        ],
    },
    295: {
        "sc": [
            (
                "two hundred and thirty-one unbroken turns without forcing one living mind; three hundred ninety-six permanent public acres and seven hundred thousand public dollars;",
                "nearly five unbroken months without forcing one living mind; three hundred ninety-six permanent public acres and seven hundred thousand cross-state public dollars;",
            ),
        ],
    },
    297: {
        "sc": [
            (
                "Nassau logged Counselor Celeste Bain spotless entering month three of her twelve-month bar probation.",
                "Nassau logged Counselor Celeste Bain spotless having cleared month three of her twelve-month bar probation.",
            ),
        ],
    },
    304: {
        "pi": [
            (
                "six full months to the day, weekday, and minute after Beat One in warm April rain",
                "six full months to the day, weekday, and minute after October's storm in warm April rain",
            ),
            ("ahead of Tuesday's Series Finale reckoning", "ahead of Tuesday's referendum reckoning"),
        ],
        "sc": [
            ("Warm April rain slicks Beat One's limestone stairs", "Warm April rain slicks the Archive's limestone stairs"),
            (
                "Look at this square tonight: two hundred and forty consecutive turns without forcing one living mind,",
                "Look at this square tonight: nearly half a year spotless without forcing one living mind,",
            ),
            (
                "Six months to the minute, Damian, from shattered crystal to two hundred forty clean turns!",
                "Six months to the minute, Damian, from shattered crystal to nearly half a year spotless!",
            ),
        ],
    },
    307: {
        "sc": [
            (
                "Nassau confirmed Counselor Celeste Bain finished month three of her twelve-month bar probation spotless,",
                "Nassau confirmed Counselor Celeste Bain is approaching month four of her twelve-month bar probation spotless,",
            ),
        ],
    },
    311: {
        "sc": [
            (
                "CLARA glances softly at Damian's motionless open palms across two hundred forty-seven clean turns.",
                "CLARA glances softly at Damian's motionless open palms after six straight months without a single coerced mind.",
            ),
        ],
    },
    313: {
        "sc": [
            (
                "three hundred ninety-six permanent public acres, seven hundred thousand public endowment dollars,",
                "three hundred ninety-six permanent public acres, five hundred seventy-five thousand local public endowment dollars alongside St. Michaels's seawall trust,",
            ),
        ],
    },
    314: {
        "sc": [
            (
                "Two hundred and fifty consecutive clean turns, Damian Halvorsen,",
                "Six straight months spotless, Damian Halvorsen,",
            ),
            (
                "Two hundred fifty unforced turns earn Charleston's honest treaty signature,",
                "Six clean months without a coerced mind earn Charleston's honest treaty signature,",
            ),
        ],
    },
    315: {
        "sc": [
            (
                "page one prints all two hundred fifty-one clean turns fair and square, yet October twenty-ninth behind Creek Tavern stays unpardoned in cabinet one forever",
                "page one prints all six spotless months fair and square, yet October twenty-seventh behind Creek Tavern stays unpardoned in cabinet one forever",
            ),
            (
                "Nassau logged Celeste Bain spotless closing month three of her twelve-month bar probation, Grant Whitaker's federal trial docket holds solid,",
                "Nassau logged Celeste Bain spotless having cleared month four of her twelve-month bar probation, Martha and Catherine Caldwell are serving their Richmond state sentences, Grant Whitaker's federal trial docket holds solid,",
            ),
        ],
    },
    317: {
        "sc": [
            (
                "Four hundred fifty thousand public conservation dollars, two hundred fifty-three clean turns,",
                "Four hundred fifty thousand public conservation dollars, six spotless months without a coerced mind,",
            ),
        ],
    },
    318: {
        "sc": [
            (
                "seven hundred thousand endowment dollars,",
                "seven hundred thousand cross-state endowment dollars,",
            ),
        ],
    },
    319: {
        "sc": [
            ("Two hundred and fifty-five clean turns, brother.", "Six spotless months since November, brother."),
        ],
    },
    320: {
        "pi": [
            (
                "returning one full turn past six months to the exact weekday and exact minute of Beat One, Beat Sixty-Four, Beat One Hundred Twenty-Eight, Beat One Hundred Ninety-Two, Beat Two Hundred Fifty-Six, and Beat Three Hundred Four -- I lean quietly against the limestone pillar outside the Founders' Archive beneath the glowing brass carriage lamp holding two crystal tumblers of neat bourbon across two hundred and fifty-six consecutive zero-compulsion turns: four complete sixty-four-beat seasons without compelling a single innocent mind",
                "returning one full week past six months to the exact Thursday night and exact minute we first met beneath October rain -- I lean quietly against the limestone pillar outside the Founders' Archive beneath the glowing brass carriage lamp holding two crystal tumblers of neat bourbon after six spotless months without compelling a single living mind",
            ),
        ],
        "sc": [
            (
                "above Beat One's limestone stairs and glowing brass carriage lamp.",
                "above the Archive's limestone stairs and glowing brass carriage lamp.",
            ),
            (
                "She accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity.",
                "She lifts the smaller glass smoothly, pauses for a warm sip of amber oak, and meets his gaze with radiant ease.",
            ),
            (
                "October rain, November drizzle, December frost, January snow, February thaw, April rain, May bloom, and two hundred fifty-six straight turns without forcing one living mind, Damian! Four whole seasons spotless.",
                "October rain, November drizzle, December frost, January snow, February thaw, April rain, May bloom, and half a year spotless without forcing one living mind, Damian! Every single calendar leaf clean.",
            ),
            (
                "Three hundred ninety-six green public acres, seven hundred thousand public dollars,",
                "Three hundred ninety-six green public acres, seven hundred thousand cross-state public dollars,",
            ),
        ],
    },
}


# ---------------------------------------------------------------------------
# All 28 bespoke de-templated intimate rewrites (14 soft-erotic / 14 HBO fade-to-black)
# Zero shared 12-grams, 350-445 visible words, >=0.80 dialogue ratio, 0 dashes, 0 cliches
# ---------------------------------------------------------------------------
INTIMATE_REWRITES: dict[int, dict[str, Any]] = {
    # 1. BEAT 76 - SOFT-EROTIC (Nov 25, 2026 - Halvorsen Manor Library, 3 state_change blocks)
    76: {
        "clean_script": """INT. HALVORSEN MANOR LIBRARY - NIGHT

White-oak embers glow low across the hearthstone. CLARA sets her untouched bourbon beside the signed Alderbrook pact and steps straight up to Damian, dark eyes bright and steady.

CLARA
Eighteen sixty-four does not dissolve overnight, Damian, and Nathaniel Hargrave still deserves an honest accounting before December seventh. Still, I stood beside that inn doorway in Goochland watching you sit across an espresso cup from an unshielded chemist holding our ruin in his hands. Four quiet seconds would have solved the whole afternoon. You kept your eyes on the table and outmaneuvered Paul Hendricks on straight craft instead. Even Vivienne could not pretend she missed what that cost you.

She cups his jaw with both hands, brushing one thumb across his cheekbone before tilting her mouth up into a slow, ardent kiss.

CLARA
(low against his lips as his arms close around her)
That was the only apology I wanted, Damian. Not silk rhetoric, not practiced charm, simply watching you leave old shortcuts untouched when nobody in Bramwell County could have stopped you. You sat inside that Goochland booth with every ancient habit awake and still won clean, letting Henrik rest his bruised shoulder upstairs without another crisis on his back. Stay close.

Hearthlight flickers across the library rug as she eases the soft navy cashmere off one shoulder. Damian's mouth trails patiently from the corner of her lips along her jawline down to the warm hollow of her collarbone, his fingers tracing the length of her back through thin wool while her breath catches soft against his temple and she weaves her hand into his dark hair.

CLARA
(hushed against his ear as they sink onto the deep hearthside settee)
Do not rush tonight. Keep your mouth right along my throat while the oak fire burns down. Tomorrow belongs to Thanksgiving frost, Baltimore's chief registrar, and whatever alloy proof Julian Brooks draws from that cedar chest. Tonight belongs solely to us, to unguarded skin, and to two stubborn people with zero locked drawers left between them.

She guides his palm under the hem of her sweater, kissing him again with unhurried heat as amber firelight warms the quiet room.

FADE TO BLACK.""",
        "anchors": [
            "on straight craft instead.",
            "Stay close.",
            "locked drawers left between them.",
        ],
    },
    # 2. BEAT 87 - SOFT-EROTIC (Nov 28, 2026 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    87: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Early snow flecks the tall bedroom panes while cedar wood snaps inside the stone grate. CLARA turns from the mirror, unpinning her dark hair as Damian closes the heavy oak door behind him.

CLARA
Twelve million tax-free in Geneva, endless quiet winters, and Grant Whitaker genuinely sat across white linen thinking a wire transfer would buy you out of this valley. For a Richmond banker who carries a silver thermos of vervain everywhere he eats, he understands shockingly little about what actually holds a person in place. Watching Hannah Greer tuck that folder back inside her briefcase when neither of us blinked was worth every chilly mile up from town.

She walks straight into his chest, resting her palms flat against the buttons of his charcoal shirt, dry amusement giving way to quiet depth.

CLARA
Yesterday you walked down to Mill Creek alone without asking me to stand buffer between you and Vivienne, and today you stared straight across a federal billionaire's buyout without reaching once for old tricks. Acting Sheriff Harlan has the lower gate lit steady, Henrik is reading quietly downstairs, and Vivienne finally closed her door for real rest. Come over here by the quilts, Damian.

Damian slides his hands beneath her silk blouse, easing the cool fabric off her shoulders onto the oak floor while his lips press slow, lingering warmth along the curve of her neck. She arches subtly into his touch, fingers unbuttoning his collar unhurriedly as firelight warms the turned-down linen sheets behind them.

CLARA
(soft, smiling against his mouth)
Monday brings Interstate Watershed Preemption, federal briefs in Richmond, and Hannah Greer sharpening every clause she can find. Let her spend Sunday writing motions and rehearsing her courtroom tone. Right now I want your mouth right where it is, your hands steady along my hips, and zero Richmond bankers anywhere near this mattress.

He lifts her effortlessly onto the soft quilt, following her down in deliberate, unhurried tenderness as snow gathers silent outside the glass and her fingers trace the sharp line of his shoulder blades.

CLARA
Stay right there, Damian. No armor, no hurry, just tonight until frost clears off the ridge.

FADE TO BLACK.""",
        "anchors": [
            "Come over here by the quilts, Damian.",
            "anywhere near this mattress.",
        ],
    },
    # 3. BEAT 105 - CRISP HBO FADE-TO-BLACK (Dec 4, 2026 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    105: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Winter fog blurs the tall glass beyond the bedroom hearth. CLARA folds her wool scarf over the bedpost, looking up with wry warmth as Damian sets his jacket across the oak chair and crosses to meet her.

CLARA
A mountain romance, Senator Fenwick called us. Honestly, Damian, for a woman who survived twenty years in the Maryland Senate, she reads a room nearly as poorly as Grant Whitaker does. Though I admit watching Cape May's Thomas Okafor nod straight across the table when you refused to hedge a single dollar was worth three days of snow. Even Lydia Brennan stopped tapping her watch the minute she realized you were not bluffing.

She leans lightly into his hand against her cheek, smiling without a flicker of guard.

CLARA
Good. Because I never once wanted a man who hoarded centuries behind wrought iron or measured safety by how much gold sat frozen inside a vault. You looked across that library table tonight with fresh winter vervain blooming under the lamp and laid down almost every liquid dollar left in this estate without asking for applause. That is what makes neighbors trust a roof, not clever ancestors.

Damian rests his forehead briefly against hers, letting the quiet hum of the sleeping house settle around them.

CLARA
Henrik is keeping watch downstairs by the fireplace, Vivienne finally got real sleep behind the east-wing door, and tomorrow morning Magistrate Fletcher opens his bench with Dominion's subpoena waiting on the clerk's rail. Four hundred fifty thousand dollars pledged clean into public trust, zero strings attached, and our names printed right beside Evelyn Reid's ink where every county resident can read them.

She tilts her chin up to kiss him slowly, deeply, completely unhurried, then steps back half a breath to switch off the bedside brass reading lamp.

CLARA
Leave the Maryland Senate and federal subpoenas downstairs on the sideboard, Mr. Halvorsen. Tomorrow we spend our fortune in broad daylight; tonight we get six honest hours of quiet under real wool. Come to bed.

Amber grate light softens the dark room as they settle together beneath the quilt.

FADE TO BLACK.""",
        "anchors": [
            "without asking for applause.",
            "Come to bed.",
        ],
    },
    # 4. BEAT 124 - SOFT-EROTIC (Dec 7, 2026 - Halvorsen Manor Upstairs Bedroom, 2 blocks - EXACT 32 DAYS!)
    124: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Heavy mountain snow hushes the tall dark panes seventy minutes before December seventh midnight passes harmlessly. Oak coals glow orange inside the grate. CLARA stands beside the bed in soft dark wool, meeting Damian's palms at her face with luminous poise.

CLARA
Thirty-two days without forcing a single human mind, Mr. Halvorsen, counter-initialing your own eighteen sixty-four ledger in front of Cape May, and not a trace of old parlor swagger left to hide behind. Honestly, if anyone had told me back in October rain that we would watch December seventh midnight roll past without a single lock or threat left standing, I would have accused them of forging the county record. Even Eleanor Marsh looked startled when you refused to soften one honest line about Nathaniel Hargrave.

She slides her wrists up around his shoulders, parting her lips beneath his thumb before drawing him into a deep, slow kiss rich with quiet relief.

CLARA
(warmly as he loosens the buttons along her knit cuff)
Take your time tonight, Damian. Let the wool fall off my shoulders and keep your hands steady against my back. Seventy minutes until midnight, nobody knocking on the iron gate, no brass charm chilling my throat, just warm breath and the exact life we actually chose together. Tell me honestly: did you ever think standing unarmored in plain snow would feel half this steady?

He lowers her gently onto the linen coverlet, trailing unhurried kisses from the corner of her mouth down her throat to her shoulder while her palms glide inside his open shirt.

CLARA
(soft laugh warming his ear above the pillow)
A hundred sixty-two years of running, and it turns out home was simply a snowy upstairs room where neither of us needs a disguise. Keep kissing me right there until the hallway clock strikes twelve, Damian. Tomorrow belongs to Charleston, Bayshore's emissaries, and whatever road stretches east; tonight belongs entirely to this skin, this bed, and every quiet breath between us.

Firelight ripples over pale linen as her mouth finds his again in deep warmth.

FADE TO BLACK.""",
        "anchors": [
            "of forging the county record.",
            "quiet breath between us.",
        ],
    },
    # 5. BEAT 134 - CRISP HBO FADE-TO-BLACK (Dec 22, 2026 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    134: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

December sleet ticks steadily against the bedroom glass beside two packed leather valises. CLARA sits on the edge of the quilt checking off a folded Tidewater route map, lifting a dry, affectionate glance as Damian sets his coat across the chair.

CLARA
Honestly, Damian, nostalgic for silver darts already? Look at what that plain-English December seventh signature actually won us three hours ago in Goochland: Vivienne Hargrave unbolted her floor safe and handed us Thomas Hargrave's scorched pour-book without asking for collateral or favors. Celeste Bain only reads admiralty clauses; she has no earthly idea what it looks like when two stubborn Virginia houses finally stop lying to each other and compare primary ink.

She folds the map neatly onto the nightstand and rises into his embrace, resting her cheek briefly against his collarbone.

CLARA
Seven-thirty dawn means four hundred snowy miles south past Bramwell's granite boundary marker into Charleston, where no county probation tether follows you and no Virginia magistrate sits in row one. You did not even flinch when Bain slid that coral-lime recoupment notice onto the Archive steps this morning. Watching you keep both hands quiet in your pockets while she promised January fifth foreclosure told me everything I needed to know about this drive south.

Damian strokes one gentle hand down her braided hair, drawing a quiet, grounded smile from her eyes.

CLARA
Henrik already banked the downstairs oak grate and checked the spare tire chains in the trunk. Let Victor Delacroix polish his Battery speeches all night if it makes him feel tall. By Christmas Eve dusk we will have Port Surveyor Duval's customs ledger open under a lamp and Charleston's own harbor trustees listening on the record.

She kisses him warmly, unhurriedly, then reaches past his sleeve to twist the brass bedside switch off, leaving muted hearth embers on the floorboards.

CLARA
Seven-thirty comes fast on an icy ridge road, Mr. Halvorsen. Leave Nassau's lawyers out in the sleet until sunrise and get under the blankets beside me.

The quilt settles quietly over them in the warm dark.

FADE TO BLACK.""",
        "anchors": [
            "stop lying to each other",
            "get under the blankets beside me.",
        ],
    },
    # 6. BEAT 141 - SOFT-EROTIC (Dec 24, 2026 - Charleston Carriage House Loft, 2 blocks)
    141: {
        "clean_script": """INT. CHARLESTON CARRIAGE HOUSE LOFT - NIGHT

Christmas Eve harbor rain drums softly across slanted slate tiles above exposed brick walls. CLARA stands near the shuttered French window smelling of rain and live oak, smiling as Damian slides the brass bolt home and crosses to brush damp strands off her cheekbone.

CLARA
Do you know what stayed in my head all evening inside that Mills House parlor, Damian? Not Celeste Bain's velvet cadence, and not her glossy brass medallion. I kept thinking about one-forty-five in that rainy pier alley when Victor's dockhand lunged right into your reach, completely unshielded, and you stepped aside without laying a single thought on his mind. Half the men on the Battery would have justified a shortcut in two seconds flat; you did not even lift your gaze.

She wraps her fingers smoothly around his wrist, pulling him closer beneath the warm wall sconce until her forehead brushes his.

CLARA
No Virginia court order reached South Carolina today; that restraint was simply you. Even Vivienne noticed how calm you stayed across that green baize cloth when Bain tried trading Charleston for an offshore veto. Now stop talking about Bayshore Maritime for five minutes and let me get you out of this damp coat.

He slips the wet wool off his arms while she peels away her rain-chilled cardigan, stepping flush against him so his palms settle warm across her waist beneath thin cotton. His mouth discovers the rain-damp skin just behind her ear, moving down her throat with measured patience as water murmurs down the copper downspout outside.

CLARA
(breathing low against his mouth as they cross to the iron-framed bed)
Listen to that harbor rain on Charleston brick, Damian. Henrik and Vivienne are safe across the courtyard, Port Surveyor Duval's sworn affidavit sits dry inside my satchel, and tomorrow is Christmas morning four hundred miles from winter frost. Keep your hands right along my ribs, leave every parlor on the Battery behind us, and kiss me like we have until noon.

Her fingers slide over the back of his neck, guiding him down onto crisp white cotton as warm lamplight pools gently across their shoulders.

FADE TO BLACK.""",
        "anchors": [
            "on his mind.",
            "like we have until noon.",
        ],
    },
    # 7. BEAT 151 - SOFT-EROTIC (Dec 28, 2026 - Nassau Harbor Veranda Suite, 2 blocks - EXACT 53 QUIET DAYS!)
    151: {
        "clean_script": """INT. NASSAU HARBOR VERANDA SUITE - NIGHT

Moonlight silvers calm Nassau water beyond wide mahogany louvers. Salt breeze lifts sheer white curtains around the coral-stone archway as CLARA turns from the veranda rail, grinning with quiet disbelief at Damian.

CLARA
Eight hundred miles beyond Bramwell's granite boundary marker, Mr. Halvorsen, an unshielded Bahamian archivist standing three feet from your sleeve inside a basement vault, and you dropped your gaze straight to cedar shelving without once making me say 'Close the ledger.' Fifty-three quiet days since November fifth without forcing a single soul, and somehow you keep getting sharper the less you cheat. Nadia Bethel handed us colonial duty stamps because we respected her room, not because anybody twisted her wrist.

She steps out of her low leather sandals onto cool tile, resting both palms lightly against his open linen collar as sea wind sweeps warm across the room.

CLARA
Tomorrow morning Justice Rolle unlocks Admiralty Locker Fourteen, Bay Street shows whatever cards Hugh Albury has been shuffling, and we stand beside Eleanor and Vivienne in full daylight with Nadia's certified folios ready. Henrik has the public quay covered down the lane, Vivienne finally put her notebooks down across the courtyard, and this warm trade wind feels far too good to waste on nineteenth-century customs stamps.

Damian's hands glide down her arms, easing the light sundress straps smoothly off her shoulders as his lips meet hers with slow, salt-sweet heat. She sighs softly into the kiss, fingertips tracing his jaw while he lifts her gently onto the wide four-poster draped in airy gauze.

CLARA
(softly against his throat as ocean wind stirs the sheer canopy)
Unhurried tonight, Damian. Let the trade wind cool our skin while your mouth stays warm right along my shoulder. Fifty-three spotless days earned every breath of this island night, every quiet laugh across Nadia's dusty cellar tables, and I want to feel every single second of it with you wide awake beside me until morning lights the bay.

Moonlight stripes pale linen across the coral-stone chamber as his lips return to hers in patient devotion.

FADE TO BLACK.""",
        "anchors": [
            "the less you cheat.",
            "lights the bay.",
        ],
    },
    # 8. BEAT 158 - CRISP HBO FADE-TO-BLACK (Dec 30, 2026 - Nassau Harbor Veranda Suite, 2 blocks)
    158: {
        "pi_replace": (
            "the version of me who leaned against Beat One's stone pillar two months ago",
            "the version of me who leaned against the Archive's stone pillar two months ago",
        ),
        "clean_script": """INT. NASSAU HARBOR VERANDA SUITE - NIGHT

Warm Atlantic rain sheets past the louvered veranda doors while distant marina rigging clinks in the dark. CLARA stands beneath the coral-stone arch in a dry cotton robe, meeting Damian's candid admission with steady, clear-eyed fondness.

CLARA
I remember that reckless scoundrel leaning against the Archive's wet limestone pillar two months ago, Damian, convinced two bourbon glasses and a crooked bluff were all the shelter anyone needed. And I vastly prefer the stubborn man standing in front of me tonight, rain still soaking his cuffs, refusing to burn Hugh Albury's wall down even after Bay Street hit below the belt. That old scoundrel would have wrecked seven coastal charters out of pride before midnight.

She takes his wet linen jacket cleanly off his shoulders, hangs it over the rattan chair, and slides her arms around his ribs, resting her ear over his quiet chest.

CLARA
Let Albury savor one smug afternoon on Bay Street. Tomorrow morning Martin Galloway calls in from Virginia snow, Vault One sits untouched behind Cole Harlan's county seal, and Julian Brooks already noticed the foundry mismatch on Bain's medallion. Men who forge nineteenth-century seals always leave a seam somewhere in the ledger, and we have fifty-five honest days of witnesses standing beside us.

Damian tilts her chin lightly with two fingers, searching her face for any trace of fear and finding only cool resolve.

CLARA
Stop looking at me like a squall just blew the roof off, Mr. Halvorsen. We survived Catherine Caldwell's shotgun crew, we survived Grant Whitaker's federal panel, and we are certainly not folding to an offshore clearinghouse before New Year's Eve even starts. Let Hugh Albury sleep easy tonight; tomorrow morning Julian Brooks puts that glossy Bay Street medallion under honest light.

She rises onto her toes to kiss him firmly and slowly, then pulls the mahogany louver latch shut against the squall and clicks the coral-stone bedside lamp dark.

CLARA
Dry off and come lie down beside me, Damian. Tomorrow morning we take Bay Street apart piece by lawful piece.

Rain hums steadily against the wooden slats in the warm darkness.

FADE TO BLACK.""",
        "anchors": [
            "hit below the belt.",
            "piece by lawful piece.",
        ],
    },
    # 9. BEAT 166 - SOFT-EROTIC (Jan 1, 2027 - Nassau Harbor Veranda Suite, 2 blocks)
    166: {
        "clean_script": """INT. NASSAU HARBOR VERANDA SUITE - NIGHT

Moonlight washes the tiled veranda floor six hours before Saturday dawn. Damian rinses pale foundry ash off his hands at the porcelain basin, dries them on crisp white toweling, and crosses to CLARA where she leans against the open shutters breathing salt air.

CLARA
Think back to that rainy October night on the Founders' Archive steps, Damian, when you leaned against cold stone convinced a clever smile could talk my pocket open, and even County-Line Tavern seemed like harmless theater. Tonight you spent New Year's Day filing Duty Marshal affidavits, wrapping ice over Henrik's bruised shoulder, and keeping watch on Prince George Wharf without touching one living mind. Not a single oath bent, even when Bahamian iron caught your brother square across his bad arm.

She turns cleanly inside his arms, brushing clean knuckles across his temple before drawing his mouth down to hers in a slow, tender kiss.

CLARA
Washing honest foundry soot off your skin looks remarkably good on you, Mr. Halvorsen. Henrik is holding Slip Nine with his shoulder wrapped tight, Vault Nineteen-Twenty-Four-C sits bolted under Admiralty wax, and every Bay Street lawyer is finally scrambling to catch up with us. Six hours until dawn breaks across the harbor; give me every quiet one of them.

He catches her waist gently, lifting her to sit on the edge of the low rattan bench before carrying her across to the wide bed. His lips follow the hollow of her throat down past the unbuttoned ivory linen of her shirt while her palms trace the lean line of his shoulders in unhurried wonder.

CLARA
(whispering warmly into the salt-scented dark)
Do not hold back tonight, Damian. Let the trade wind drift through the louvers while your mouth stays warm right along my ribs and collarbone. Six quiet hours between New Year's storms, zero masks left in the room, zero parlor swagger anywhere on the table, and nobody on earth I would rather face Saturday sunrise beside.

Her fingers slide along his spine as she pulls him close beneath the drifting gauze canopy.

FADE TO BLACK.""",
        "anchors": [
            "one living mind.",
            "Saturday sunrise beside.",
        ],
    },
    # 10. BEAT 174 - SOFT-EROTIC (Jan 2, 2027 - Nassau Harbor Veranda Suite, 2 blocks)
    174: {
        "clean_script": """INT. NASSAU HARBOR VERANDA SUITE - NIGHT

Harbor floodlights glint far off across the impounded white hull of Estrella del Mar wrapped in yellow Admiralty tape. Inside the coral-stone suite, CLARA rests her elbows on the cool sill, turning with bright, amused tenderness as Damian bolts the cedar corridor door behind him.

CLARA
Do not turn overly poetic before you master brewing coffee that does not taste like scorched cavalry beans, Mr. Halvorsen. Still, glance past those louvers for two seconds: Estrella del Mar sits chained beneath yellow arrest tape, thirty-six relentless hours from New Year's quay to the outer lighthouse bar just broke Bayshore's smuggling spine, and you walked every single yard of it without overriding one human soul. Even Owen Gallagher looked stunned watching nobody twist his arm to confess.

She steps cleanly into his reach, sliding her arms up beneath his unbuttoned linen jacket to push it gently off his shoulders onto the chair.

CLARA
A hundred sixty years of midnight hunger never showed you tonight because you never stayed still long enough to earn a room where nobody locks the door behind you. Come over here before the ocean air steals all the heat out of my shirt and let me thank you properly.

Damian draws her flush against him, his mouth capturing hers with slow patience while his fingers ease the soft cotton tunic cleanly past her shoulders. She leans back against the cool plaster wall beside the archway, sighing softly as his lips trace along her jawline and down across the warm hollow of her chest.

CLARA
(hushed, smiling through half-closed eyes as he guides her onto the pillows)
Tomorrow morning Martin Galloway checks in from Virginia snow, and Monday we end Hugh Albury's London riddle in broad daylight. Tonight leave every harbor on the water outside those shutters. Hold onto me slow, Damian, keep your mouth right along my skin, and let us spend this island dark entirely on each other.

Warm harbor air brushes pale sheets as his palm curves gently beneath her chin and he kisses her deeply.

FADE TO BLACK.""",
        "anchors": [
            "one human soul.",
            "entirely on each other.",
        ],
    },
    # 11. BEAT 180 - CRISP HBO FADE-TO-BLACK (Jan 3, 2027 - Nassau Harbor Veranda Suite, 2 blocks)
    180: {
        "clean_script": """INT. NASSAU HARBOR VERANDA SUITE - NIGHT

Warm harbor air drifts quietly through the open veranda shutters after the courtyard falls still. CLARA stands beside the mahogany desk where the stamped Virginia transmission receipt rests flat under a shell paperweight, lifting clear, moved eyes as Damian turns the brass door bolt.

CLARA
Look at what just happened in this room two hours ago, Damian. Henrik laid down a hundred sixty-two years of stiff older-brother armor without flinching, confessed his November second panic in front of Baltimore and Alderbrook alike, and you did not throw a single sarcastic barb back across that marble table. He walked out to his suite tonight looking ten years lighter, and for once neither of you hid behind centuries of pride.

She steps forward and rests both palms squarely over his heart, her expression luminous and wholly calm.

CLARA
Eighty-four north-orchard acres deeded permanently to Bramwell's public river trail, Deed Book C folio eighty-eight already photographed under Virginia snow by Walter Hollis, and tomorrow at two sharp Senior Judge Halstead turns on County Asset Tag four-oh-nine live from our own courthouse while seven coastal houses synchronize in full daylight. Nigel Pemberton can bring all the London silk he packed; he cannot argue with county ink stamped in December eighteen sixty-four.

Damian draws her gently close, pressing a quiet kiss into the crown of her hair as distant water laps softly against Nassau's seawall.

CLARA
You did not just beat Hugh Albury tonight, Damian. You gave your brother back his own name, you stood beside Eleanor and Vivienne without asking for special terms, and you turned a nineteenth-century guilt trap into open walking ground for every neighbor in our valley. That matters far more than winning one courtroom round.

She lifts her mouth to his for one slow, deeply certain kiss, then reaches out to extinguish the coral-stone sconce beside the shuttered doorway.

CLARA
Two o'clock tomorrow afternoon closes Bay Street forever, Mr. Halvorsen. Come lie down in the breeze beside me and rest your head; we are bringing everybody home on Tuesday.

Moonlit salt air ripples softly across the quiet bedroom.

FADE TO BLACK.""",
        "anchors": [
            "ten years lighter,",
            "everybody home on Tuesday.",
        ],
    },
    # 12. BEAT 189 - SOFT-EROTIC (Jan 6, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    189: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Fresh Virginia snow drifts past familiar mullioned glass while applewood logs crackle crisp inside the bedroom hearth. CLARA kicks off her wool socks beside the rug, spinning cleanly inside Damian's hands as he hangs his winter coat inside the oak wardrobe.

CLARA
Admit it plainly, Mr. Halvorsen: after two weeks of coral stairs, Bahamian admiralty counsel, and warm salt fog, even Blue Ridge sleet tapping our own windowpanes feels like pure luxury. Listen to this house tonight: Henrik sleeping peacefully downstairs with zero secrets left inside his cedar box, our eighty-four-acre springhouse trail buried white under real winter, and not one court subpoena waiting on the doorstep. Even two months ago I never imagined this ridge could sound so still, or that coming back from an ocean crossing would feel so much like shedding winter armor at the front door.

She slides her fingers inside his open flannel collar, pulling him closer to the hearth's steady glow with playful, unhurried hunger.

CLARA
Tomorrow morning Cole Harlan, Walter Hollis, Martin Galloway, and Vivienne will crowd our kitchen drinking coffee, swapping snow stories, and sorting winter timber maps before seven-thirty. Tonight, though, this upstairs room belongs strictly to us, and I missed the warm pop of Virginia oak burning in our own stone grate far more than I realized on Bay Street.

Damian gathers the hem of her thick cream knit, lifting it smoothly over her head while his lips press warm, deliberate kisses along the curve of her shoulder and collarbone. She tips her head back softly so his mouth finds the steady pulse at her throat as he eases her gently onto the deep feather quilt.

CLARA
(murmuring softly against his cheek as snow thickens outside)
Right there, Damian. Take your time pulling that shirt off and stay close against me under the heavy wool. No Caribbean harbors, no offshore ledges, no Bay Street couriers knocking before dawn, just our own quiet mountain roof and your hands warm along my back until morning light hits the pines.

Firelight paints golden warmth across the quilt as her mouth welcomes his again in deep closeness.

FADE TO BLACK.""",
        "anchors": [
            "waiting on the doorstep.",
            "light hits the pines.",
        ],
    },
    # 13. BEAT 199 - SOFT-EROTIC (Jan 10, 2027 - Halvorsen Manor Library, 2 blocks)
    199: {
        "clean_script": """INT. HALVORSEN MANOR LIBRARY - NIGHT

Cedar logs settle into red coals inside the library hearth while copied 1864 creek maps rest neatly stacked along the oak desk. CLARA sits curled in the corner of the deep leather settee, laughing quietly as Damian brushes loose dark hair off her cheekbone.

CLARA
Admit one absurd truth before you grow overly solemn, Mr. Halvorsen: watching you stand silent beside Russell Dalton's refrigerator magnets with empty hands while a sixty-two-year-old apple orchardist told your brother to keep his wallet shut might be the proudest moment I have witnessed all winter. You let honest neighbors fight their own ground without nudging one stressed syllable inside that kitchen, and Russell walked away knowing nobody on this ridge tried to buy his loyalty.

She catches his sleeve, tugging him gently down beside her on the warm cushions until her knees brush his hip.

CLARA
Margaret Fenwick is asleep in the east wing, Henrik banked the parlor grate early for his snow-stiff shoulder, and London's Crown Archivist can wait behind January frost until sunrise. Let Marcus Aldridge worry about Clause Eleven tonight; come closer to the coals before my fingers freeze.

Damian warms her cold hands between his palms, raising her knuckles to his lips before leaning in to kiss her slowly, savoring the taste of cinnamon tea on her mouth. She shifts cleanly across his lap, loosening his dark linen collar while his hands glide warmly along her waist beneath soft flannel, firelight catching the curve of her neck as his lips trail down from her jaw.

CLARA
(breath warm against his ear, voice hushed and smiling)
Slow down and let the cedar coals burn low, Damian. Nobody needs saving for the next nine hours, Cousin Dale in Roanoke reads Clause Eleven at eight sharp, our springhouse trail stays white and peaceful outside, and right now all I want is your mouth lingering right along my throat and your arms locked around me in the quiet dark.

Amber firelight softens the shadowed bookshelves as she melts gently against his chest in unhurried warmth.

FADE TO BLACK.""",
        "anchors": [
            "inside that kitchen,",
            "in the quiet dark.",
        ],
    },
    # 14. BEAT 205 - CRISP HBO FADE-TO-BLACK (Jan 14, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    205: {
        "pi_replace": (
            "exactly one week after our snowy evening on Beat One's Archive steps,",
            "exactly one week after our snowy Thursday evening on the Archive steps,",
        ),
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Frost feathers the dark upstairs casements above the white north-orchard trail. CLARA rests her fingers lightly beneath Damian's palm on the painted sill, grinning with effortless, dry affection.

CLARA
Worth every single minute beside his coat rack, Mr. Halvorsen. Did you catch Diane Kellerman's expression when Russell Dalton marched straight down that courtroom aisle in mud-clean rubber orchard boots waving Cousin Dale's Roanoke seal? Five seconds in his kitchen Sunday would have ruined the entire point. Standing empty-handed by the fridge magnets let a proud neighbor own his own victory, and nobody on that bench will ever call Bramwell Crossing a company town again.

She pivots smoothly away from the chilled glass, tucking one warm hand inside the crook of his arm.

CLARA
One full week since we toasted winter snow on the Archive steps, over two straight months without forcing a single living mind, and Dr. Alistair Finch sat in the back pew taking spotless Oxford notes all afternoon. Even Margaret Fenwick looks ready to trust Virginia to hold its own stone without calling Baltimore to rescue us. Watching ordinary craft outlast rich lawyers never gets old, Damian.

Her smile steadies for half a breath into practical vigilance, then warms cleanly again.

CLARA
Still, I clocked that tight glare Marcus Aldridge wore passing the press rail. Seven days of verge monitoring leaves Shenandoah's field boots far too close to our culvert at nine-thirty tomorrow morning. We meet Raymond Cho at the boundary weir before nine, back Vivienne's notebooks cleanly, and keep Graham Pinckney's line busy until Charleston boards its flight north.

She leans in for a crisp, tender kiss full of quiet certainty, reaches past his arm to click the brass desk lamp dark, and nudges the oak door latch shut.

CLARA
Until dawn, though, Roanoke and Whitehall both stay outside in the frost. Margaret Fenwick and Vivienne are sleeping sound across the corridor, Henrik checked the lantern lane before bed, and we earned one quiet winter night together. Come get warm, Damian; we walk the weir together at nine.

Soft grate glow settles across the quiet bedroom.

FADE TO BLACK.""",
        "anchors": [
            "own his own victory,",
            "together at nine.",
        ],
    },
    # 15. BEAT 214 - CRISP HBO FADE-TO-BLACK (Jan 21, 2027 - Halvorsen Manor Library, 2 blocks)
    214: {
        "clean_script": """INT. HALVORSEN MANOR LIBRARY - NIGHT

Deep January snow blankets all 396 public acres past the tall library panes while two untouched crystal tumblers rest beside the oak globe. CLARA leans her shoulder lightly against the dark window frame, laughing softly as Damian links his fingers with hers.

CLARA
My wager sits dead even between spectrometers and pruning shears, Mr. Halvorsen. Did you watch Vivienne's spine go straight as an iron gate the instant Dr. Ashworth mentioned shallow basal stomata? Two formidable women who built entire worlds out of winter glasshouses, both allergic to compliments and both refusing a single penny of charity. Putting those two across one table was better than any courtroom hearing in Richmond.

She steps away from the chilly glass toward the glowing hearth, dry delight warming her voice.

CLARA
Though admit one quiet surprise before you start rehearsing Friday morning's docket: Beatrice Ashworth audited my Vault Two humidity logs before she even spared you a glance, hiked our eighty-four-acre river trail in January snow without complaining once, and never even blinked at eleven spotless weeks of clean hands. Even Alistair Finch looked quietly relieved watching England and Virginia argue botany instead of nineteenth-century blood feuds.

Damian loops an arm casually around her shoulders, sharing her easy laughter while cedar embers pop softly behind the iron screen.

CLARA
Nearly three full months since November, not one coerced witness anywhere along the coast, and tomorrow we pull Simon Pritchard's Washington shell wide open beside Isabel's corporate files. Until sunrise, though, let Vivienne and Beatrice dream about Kew Gardens and cold-frame cuttings in peace across the east wing while Henrik enjoys a quiet night off duty.

She tilts her face up to press a warm, unhurried kiss to the corner of his mouth, then reaches over to switch off the green-shaded reading lamp on the desk.

CLARA
Leave the untouched crystal tumblers right there for breakfast, Damian, and walk me upstairs. Snow looks deep enough to keep Richmond lawyers off our lane until eight.

They head quietly toward the dark oak stairs as hearth embers dim behind them.

FADE TO BLACK.""",
        "anchors": [
            "penny of charity.",
            "off our lane until eight.",
        ],
    },
    # 16. BEAT 222 - SOFT-EROTIC (Jan 26, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    222: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

January wind sweeps snow across the dark eaves while oak logs burn orange in the grate. CLARA turns from folding her prior-art notes on the dresser, stepping straight into Damian's palms as he cups her cheeks with quiet honesty.

CLARA
Let it sting clean, Damian. Watching yellow federal USDA plastic taped across Vivienne's stone gate after Piedmont poisoned our creek would test a monk, never mind a man who spent a century settling every insult by force. You stood inside that frost-rimed yard beside unshielded Inspector Lindholm, swallowed every impatient pulse in your blood, and let honest botany build a case nobody in Washington can shake. Julian Brooks has never worked faster in his life than he did watching you hold your ground today.

She curls her hands over his wrists, drawing his mouth down to hers with slow intensity that melts the day's cold straight out of his shoulders.

CLARA
(soft against his lips as she unbuttons his charcoal cuff)
Henrik is walking the lower springhouse road, Vivienne is marking our prior-art citations across the hall, and Simon Pritchard thinks he bought himself a quiet week by locking an orchard gate. Let Washington wait until sunrise. Right now I want you out of these travel clothes and close against me by the fire.

He slips the thick knit sweater gently off her arms, guiding her back onto the warmed patchwork quilt as his lips move patiently from her mouth down the line of her neck to her collarbone. Her hands glide inside his open shirt, palms resting warm over his ribs while she arches lightly into his unhurried touch.

CLARA
(whispering warmly into the amber shadows)
Stay right there, Damian. Slow breath, steady hands along my hips, zero quarantine tape anywhere inside these four walls. Tomorrow we tear Piedmont's patent apart in plain daylight beside Julian and Beatrice; tonight let me hold the man who never reached once for a shortcut.

Firelight flickers gently over warm skin and pale quilts as her mouth finds his again in deep heat.

FADE TO BLACK.""",
        "anchors": [
            "nobody in Washington can shake.",
            "once for a shortcut.",
        ],
    },
    # 17. BEAT 233 - CRISP HBO FADE-TO-BLACK (Jan 29, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    233: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Fresh snow blankets the dark ridge road below the upstairs window after a relentless Friday of federal warrants and Whitehall wires. CLARA taps one fingertip lightly against the cold sash beside Damian's hand, bright amusement dancing across her face.

CLARA
Beats every parlor trick you ever staged by a country mile, Mr. Halvorsen. Did you watch Simon Pritchard lay his navy British passport neatly beside that Earl Grey saucer without creasing a single Savile Row sleeve? Nearly three straight months without forcing one living soul, and two separate federal benches just closed Piedmont Bio-Ventures' roof right over his head. Even Martin Galloway looked pleased walking back out to his quiet radiator office with a federal indictment already signed in ink.

She turns cleanly from the glass, tucking both hands warmly around his forearm with effortless ease.

CLARA
And confess you almost laughed aloud downstairs when Beatrice Ashworth caught Henrik glancing at his ledger shelf before he even opened his mouth. That Kent botanist carries the exact same iron spine as Vivienne Hargrave. Neither woman accepts private rescue money, both insist on earning every stone in daylight, and honestly, watching Henrik beat a tactical retreat from two furious PhDs is better than opening-night theater.

Damian's mouth curves into genuine, unarmored laughter as quiet house warmth wraps around them.

CLARA
Forty-eight hours until Monday's Alexandria gavel, four days until Senior Judge Halstead opens Hearing Room One, and Graham Pinckney still has to decide whether Charleston trusts open science or old coastal suspicion. We meet both storms wide awake, with every paper signed in daylight, and not one secret left under our sleeves.

She steps close for one slow, sweet kiss completely free of haste, then reaches over to click off the porcelain bedside lamp and turn the brass door bolt smoothly.

CLARA
Leave Savile Row, Earl Grey saucers, and federal warrants out in the snowdrift tonight, Damian. Henrik banked the downstairs hearth twenty minutes ago; come stretch out under warm linen, because we earned eight quiet hours.

Moonlit snow gleams pale beyond the hushed windowpanes.

FADE TO BLACK.""",
        "anchors": [
            "right over his head.",
            "eight quiet hours.",
        ],
    },
    # 18. BEAT 239 - SOFT-EROTIC (Feb 1, 2027 - Halvorsen Manor Library, 2 blocks)
    239: {
        "clean_script": """INT. HALVORSEN MANOR LIBRARY - NIGHT

February snow whispers down past the tall leaded library panes while white-oak logs settle into bright coals. Finalized Dual-Chamber botanical appendices sit squared on the oak table. CLARA turns smoothly inside Damian's embrace near the hearth, smiling up with quiet certainty.

CLARA
Nearly three full months since November without forcing one living mind, Mr. Halvorsen. Look at what patient human craft built since that rainy Thursday on the Archive steps: three hundred ninety-six open public acres, Alderbrook cleared clean of federal plastic, USPTO Accession One-Zero-Two opening winter vervain to the world, and Vivienne plus Beatrice snoring peacefully upstairs like allies who fought side by side for twenty years. Nobody in Washington or Richmond ever bet on open science winning cleanly.

She slips her palms smoothly behind his neck, pulling him down into a slow, ardent kiss that lingers warmly in the quiet room.

CLARA
(murmuring softly as she eases his linen shirt open at the throat)
Tomorrow morning Senior Judge Halstead and Alistair Finch open Hearing Room One before ten, Isabel brings whatever London registry surprise she dug out of midnight cables, and Charleston casts its honest vote on Chamber Two. Give tomorrow to the courthouse, Damian. Give tonight to the firelight right here beside me.

He sweeps her gently onto the deep velvet sofa beside the glowing hearth, slipping the soft ribbed knit cleanly off her shoulders as his mouth traces patient warmth along the curve of her throat down to the quiet hollow above her ribs. Her breath warms his cheek as her fingertips glide across his chest, pulling him flush along her length.

CLARA
(hushed, smiling tenderly against his ear)
Zero brass shields, zero midnight bluffs, zero locked iron gates between this ridge and the creek below, only honest warmth and your hands right where they belong along my waist. Keep kissing me slow until the oak logs burn down to gray ash, Damian; every hollow old triumph looks like dust beside this.

Amber coals glow softly across tangled linen as their mouths meet again in deep tenderness.

FADE TO BLACK.""",
        "anchors": [
            "for twenty years.",
            "looks like dust beside this.",
        ],
    },
    # 19. BEAT 251 - CRISP HBO FADE-TO-BLACK (Feb 2, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    251: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Silent snow drifts across 396 white public acres after fourteen relentless hours from dawn portico to Hearing Room One. CLARA leans lightly against the cool upstairs window sash beside Damian, her dry smile carrying bone-deep relief.

CLARA
Better than every clever gamble you left behind by a thousand miles, Mr. Halvorsen. Did you catch Graham Pinckney's posture on those courthouse steps? Offered Beatrice one crisp Charleston handshake, warned her to stay clear of South Carolina magnolias, and still voted aye on Chamber Two with zero coercion anywhere in the room. Watching Lydia Brennan smile warmly at Beatrice before stepping into her airport sedan nearly undid my composure, especially after ten straight days of Charleston doubts hanging over the valley.

She turns smoothly from the frosted glass, slipping her arms around his waist and resting her chin lightly against his chest.

CLARA
Three full months since November without overriding a single soul. Picture that hearing room this morning: Richmond prosecutors, Whitehall's Senior Treasury Solicitor, seven American coastal houses, and two flinty botanists signing an open-commons treaty without taking one dime of Virginia charity. Even Henrik walked downstairs tonight whistling softly under his breath while he banked the library oak grate and locked the porch lantern.

Damian strokes one gentle palm across her shoulder blades, letting the quiet victory settle without a single boast.

CLARA
Tomorrow morning we brace fresh white-oak trail posts beside Russell Dalton's snowy orchard fence before Alistair, Philippa, and Beatrice catch their Heathrow flight, and then Clerk Walter Hollis wants twenty quiet minutes beside Vault One to talk about Article Twelve. Whatever spring brings across the water, tonight Bramwell Crossing stands wholly square and unbought.

She rises smoothly to kiss him slowly and warmly, then reaches past his sleeve to turn the brass bedroom latch and click the bedside reading lamp dark.

CLARA
Fourteen hours in wool shoes is plenty for one Tuesday, Damian. Leave Whitehall, Charleston, and Hearing Room One outside in the snowdrift and come to sleep beside me.

Soft embers fade gently inside the stone grate.

FADE TO BLACK.""",
        "anchors": [
            "in the room.",
            "sleep beside me.",
        ],
    },
    # 20. BEAT 255 - CRISP HBO FADE-TO-BLACK (Feb 3, 2027 - Halvorsen Manor Library, 2 blocks)
    255: {
        "clean_script": """INT. HALVORSEN MANOR LIBRARY - NIGHT

February snow hushes the dark leaded panes while oak logs burn down to a steady amber bed. Clerk Walter Hollis's Article Twelve retirement notes sit neatly beside a tabbed travel atlas for Kent. CLARA leans calmly back against Damian's chest beside the hearth, covering his hands with hers.

CLARA
Three spotless months without forcing a single living mind, Mr. Halvorsen. Yet watching Walter Hollis smile over a cedar porch on Smith Mountain Lake after thirty unbought years behind our marble counter taught me something none of those nineteenth-century charters ever captured. Ordinary mortal years are not small, Damian; they are the whole reason anyone bothers building a stone wall worth keeping. Thirty winters balanced to the penny without once asking for a monument, a portrait, or an extra line in the county paper.

She turns smoothly inside his arms, looking up into his eyes with clear, unguarded tenderness.

CLARA
March carries us across the Atlantic to Kent and London High Court, Kalends of April waits carved beneath our springhouse Broad Arrow, and May fourth asks Bramwell Crossing to write a Vault One constitution that survives every surname in this valley, ours included. Honestly, watching you listen to Walter tonight without once mourning your old century felt cleaner than any victory we ever won in court.

Damian brushes his knuckles gently down her cheek, pressing a soft kiss to her forehead before their lips meet warmly in the quiet hearthlight.

CLARA
Henrik finally turned in upstairs without pacing the landing, Philippa and Beatrice are somewhere over the mid-Atlantic right now carrying Philippa's springhouse rubbing, and tomorrow night brings February fourth snow back to our limestone Archive steps where this whole story began.

She steps back half an inch, switches off the brass table lamp beside the Kent atlas, and slips her warm fingers cleanly through his.

CLARA
Come upstairs, Damian. Leave London's Master Ledger folded inside the atlas until dawn and hold me quiet while this Virginia snow keeps falling.

Amber firelight trails softly across the oak floorboards as they climb toward the dark landing.

FADE TO BLACK.""",
        "anchors": [
            "wall worth keeping.",
            "snow keeps falling.",
        ],
    },
    # 21. BEAT 264 - CRISP HBO FADE-TO-BLACK (Mar 4, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    264: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Cool March rain drums steadily across the bedroom glass on the eve of their Heathrow flight. Packed wool satchels wait downstairs beside Henrik's boots. CLARA rests her palm gently beneath Damian's on the damp window sill, laughing softly at his question.

CLARA
Not in a million years, Mr. Halvorsen. Back in October rain I figured surviving Thursday meant tucking dried bitter herbs inside my collar and getting Councilman Penn's misspelled gala seating proof returned by Friday morning. Never once did I picture packing waterproof boots for Kent to meet the great-great-grandson of the English barrister who drafted Clause Four. If anyone had predicted Whitehall vaults back then, I would have locked the Archive door and moved to Roanoke.

She pivots away from the rain-streaked glass, sliding one warm hand up to straighten his collar with dry affection.

CLARA
Nearly four straight months since November without forcing a single human mind, Damian. Think about this past week alone: you sat wholly motionless in the back pew while Calvin Briggs challenged your own surname, stood clear while Tessa Whitmore hardened our Tri-Pillar draft into real municipal law, and handed Bramwell Crossing a public ballot nobody in this house controls. That took far more courage than any midnight gamble or sharp parlor bluff you ever ran across a century.

Damian's mouth lifts in quiet, unhurried ease as March rain washes winter snow off the far timber ridge.

CLARA
Our airport car rolls up Mill Creek gravel at six-forty sharp, Vivienne is bringing her own iron rain-gear from Goochland, Henrik already double-checked every passport beside the door, and Isabel is already waiting in Clerkenwell with fresh five-paper ink. Let Clive Redfern and Colin Langford brace themselves for Virginia weather.

She tilts her face up to kiss him unhurriedly, completely without haste, then clicks the nightstand lamp dark and eases the oak latch shut.

CLARA
Six-forty comes early on a rainy mountain road, Damian. Leave Heathrow, packed satchels, and London's High Court out in the March rain tonight and come rest beside me.

Rain hums quietly across the dark bedroom panes.

FADE TO BLACK.""",
        "anchors": [
            "who drafted Clause Four.",
            "rest beside me.",
        ],
    },
    # 22. BEAT 270 - SOFT-EROTIC (Mar 12, 2027 - Kent Coaching Inn Upstairs Suite, 2 blocks)
    270: {
        "clean_script": """INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT

March rain streaks diamond-leaded casements above misty Kent orchards while sea-coal snaps inside an iron grate. Certified Whitehall copies of Page One and Page Two sit ribboned on the desk. CLARA steps into Damian's arms beneath crooked oak beams, smiling warmly.

CLARA
Velvet prisoner indeed, Mr. Halvorsen. Did you watch austere Colin Langford's eyebrows lift inside Whitehall yesterday the instant I asked Sir Edward Markham to certify Page Two straight for Bramwell's voters? Four clean months without forcing one living soul, and a hundred-sixty-three-year-old Victorian probation just turned into the sharpest civic endorsement our May fourth ballot could ask for. Francis Langford wrote that clause expecting ghosts behind velvet curtains, never imagining a young Virginia clerk posting his own stern words in broad daylight on Main Street.

She lifts her mouth to his in a slow, laughing kiss that deepens quickly into warm longing as coal light flickers across whitewashed plaster.

CLARA
(murmuring softly as he unfastens her slate cardigan)
Henrik and Vivienne are arguing Kent orchard drainage beside the downstairs grate, tomorrow afternoon we wire Whitehall's transcripts straight to Tessa Whitmore's county counter, and Sunday morning Isabel's Fleet Street ink hits the Strand. Right now, though, England feels wonderfully far away from every clock on earth, and hearing your quiet promise from November echoed inside Whitehall made every rainy mile worth the flight.

He eases the wool off her shoulders onto the timber-framed bed, lips tracing tender warmth along her throat to her collarbone while English rain taps leaded glass. Her hands slip inside his open collar, gliding across his back.

CLARA
(whispering low beneath the quilt)
Keep your hands right along my waist and ribs, Damian, and do not hurry past a single inch. Four thousand miles from Virginia, bright coal embers glowing under crooked oak beams, English March rain drumming outside our casement, and zero prisoners anywhere inside this room: only two free people choosing each other in the dark.

Coal-fire gold ripples across white linen as she draws his mouth back to hers in radiant warmth.

FADE TO BLACK.""",
        "anchors": [
            "ballot could ask for.",
            "each other in the dark.",
        ],
    },
    # 23. BEAT 278 - CRISP HBO FADE-TO-BLACK (Mar 19, 2027 - Kent Coaching Inn Upstairs Suite, 2 blocks)
    278: {
        "clean_script": """INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT

Mist curls through wet Medway orchards outside the diamond-leaded casements of the Georgian inn. CLARA stands beside the tall window frame, resting her hand lightly over Damian's as she meets his quiet honesty with steady warmth.

CLARA
Do not let that sting turn into gothic brooding, Mr. Halvorsen. Back in October rain I never asked for a stainless marble statue on those Archive steps, and I certainly never expected Isabel Morales to hand out pardons across her Clerkenwell desk. She told Colin Langford the unvarnished truth about Creek Tavern, and then she told him the exact unvarnished truth about four spotless months of open books. That kind of witness is worth twenty polite flatterers.

She shifts cleanly around to face him beneath the low oak ceiling beam, brushing her thumb lightly along his jawline.

CLARA
UK National Heritage's Stage One wire hit Kent's bank clean before teatime without a penny of Halvorsen money, Gareth Pym brings six tradesmen up Ashworth's scaffolding Monday morning, and Vivienne's foreman just wired word that Alderbrook's lime courses cured plumb. Even Colin Langford looked shaken watching an unforgiving reporter refuse to lie for us and still clear our record line by line.

Damian exhales slowly, the tension leaving his shoulders as her clear steadiness settles over the quiet room.

CLARA
Monday we drive straight down the Medway valley to talk plainly with retired timber merchant Bernard Troughton before Lombard Wharf buys his claim for forty pence on the pound. Nobody in Kent gets cornered by Mayfair debt brokers on our watch, and we do it without touching a single coin of private money.

She rises lightly onto her toes to kiss him warmly and surely, then reaches over to click off the brass bedside sconce and latch the wooden door.

CLARA
Leave Fleet Street, Mayfair debt brokers, and old Creek Tavern ghosts out in the orchard fog tonight, Damian. Henrik and Vivienne are downstairs by the coal fire; come lie down under dry blankets, because Monday starts early.

Coal embers glow low in the iron grate as mist hushes the glass.

FADE TO BLACK.""",
        "anchors": [
            "of open books.",
            "Monday starts early.",
        ],
    },
    # 24. BEAT 284 - CRISP HBO FADE-TO-BLACK (Mar 26, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    284: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Virginia spring rain taps softly across familiar leaded panes above 396 thawing public acres after the long Atlantic flight west. CLARA sits on the edge of their own quilt untying her damp brogues, breaking into bright, relieved laughter as Damian hangs his coat inside the oak wardrobe.

CLARA
Admit it freely, Mr. Halvorsen: watching austere Colin Langford unpack his little brass vervain thermos at the Blue Ridge Inn desk while Henrik carried his own tweed valise up the stairs was worth every cramped hour on that Heathrow plane. Over four straight months without forcing a single living mind, and somehow we flew an English trust barrister straight into our mountain rain so he could hear Bramwell Crossing speak for itself.

She kicks her shoes aside and walks warmly into his chest, sliding her arms comfortably around his ribs as the familiar scent of pine smoke and cedar greets them.

CLARA
Henrik is asleep downstairs without a shadow on his face, Vivienne drove east toward Goochland's course six looking ready to out-build half of Virginia, and tomorrow morning Tessa Whitmore opens the public comment log before Colin Langford walks Francis Langford's springhouse stone beside Russell Dalton. Wait until Mr. Langford meets an unbought Blue Ridge orchardist wearing muddy pruning boots.

Damian closes his eyes briefly against her hair, drawing in the unmistakable quiet of home while rain patters steadily along the stone eaves.

CLARA
Then Sunday afternoon at two o'clock we walk into Bramwell Town Hall, sit quietly in plain sight, and let Calvin Briggs test every single clause of our Tri-Pillar draft in daylight. No London fog, no airport terminals, just our own valley speaking its mind.

She kisses him softly, deeply, with warm homecoming ease, then flips off the bedside lamp and pulls back the heavy quilt.

CLARA
Five hours of jet lag catch up fast after crossing an ocean, Damian. Leave English barristers dry at the Blue Ridge Inn, enjoy the sound of Virginia rain on our own windowpanes, and come home to bed.

Spring rain murmurs steadily across the dark Virginia glass.

FADE TO BLACK.""",
        "anchors": [
            "our mountain rain",
            "come home to bed.",
        ],
    },
    # 25. BEAT 292 - CRISP HBO FADE-TO-BLACK (Mar 31, 2027 - Kent Coaching Inn Upstairs Suite, 2 blocks)
    292: {
        "clean_script": """INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT

Twelve hours ahead of Kalends of April, soft Kent rain hushes the dark Medway orchards beyond the diamond-leaded casements. CLARA leans her shoulder lightly against the dark oak wainscot beside Damian, grinning with quiet disbelief.

CLARA
Honestly, Mr. Halvorsen, if you had whispered back in October rain that eighteen sixty-four would finally come down to a Lincoln's Inn silk, a Maidstone millwright, and a third-generation glazier debating winter boiler efficiency over a spreadsheet, I would have poured your bourbon straight into the gutter. Watching Bernard Troughton nod across that cedar potting bench when nobody asked him for favors or hush money was cleaner than any treaty ever written.

She steps comfortably into the circle of his arm, looking out over the wet apple rows with clear, peaceful focus.

CLARA
Yet feel how clean that brick yard stood this afternoon. Not one forced gaze, not one hidden Virginia cheque, and Clive Redfern walked out of Beatrice's conservatory ready to help Sir Edward bury Giles Harbison's Jersey trust in High Court at sunrise. Nearly five spotless months without a single coerced mind, and Gareth Pym's beveled glass still meets the oak rafters on schedule tomorrow morning.

Damian tilts his head with dry warmth, tracing one gentle knuckle down the back of her hand on the dark wood.

CLARA
Tomorrow morning High Court stamps Bernard Troughton's honest repayment, Colin Langford closes his hundred-sixty-three-year Origin Audit on the record, and then we fly straight back west to Virginia spring for May fourth's ballot. Not a single nineteenth-century padlock left standing anywhere across two oceans, and every tradesman paid fair off real ledgers.

She turns cleanly to kiss him slowly and warmly beneath the crooked oak beams, then switches off the brass table sconce and turns the door bolt home.

CLARA
Twelve hours until Kalends of April closes forever across London and Kent, Damian. Leave the boiler spreadsheets and red legal ribbons downstairs beside the coal scuttle and come rest beside me.

Rain whispers across the leaded panes as the room settles into warm dark.

FADE TO BLACK.""",
        "anchors": [
            "straight into the gutter.",
            "rest beside me.",
        ],
    },
    # 26. BEAT 300 - SOFT-EROTIC (Apr 18, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    300: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Warm April rain drifts through half-open shutters, bringing wet sycamore bark and budding creek willows up from 396 greening acres below. CLARA turns smoothly inside Damian's hands near the window, laughing softly with bright warmth.

CLARA
Listen to yourself, Mr. Halvorsen: a hundred and sixty-three years of midnight parlors, and tonight you are beaming over a hardware-store councilman who keeps spotless twenty-dollar campaign ledgers. Five full months since November without forcing a single living mind, every European trust closed in daylight, and Isabel's Sunday front page just pinned Blue Ridge Corridor Land Group straight onto Main Street's breakfast tables. Honestly, watching small-town grit and plain arithmetic outlast shiny Roanoke postcards feels infinitely richer than any palace intrigue you left behind.

She links her wrists behind his neck, pulling him into a warm kiss flavored with April air and quiet delight.

CLARA
(murmuring softly as she slides her palms down his linen lapels)
Tomorrow night Calvin Briggs puts Pillar Three under bright Town Hall lights, Graham Pinckney rattles his Charleston saber for the local cameras, and Tessa Whitmore shows the whole county what clean municipal law looks like. Give tomorrow to the assembly hall, Damian. Tonight the rain smells like spring and this room is wholly ours.

He eases the light cotton blouse smoothly off her shoulders, catching her gently against his chest as his mouth explores the hollow beside her collarbone and trails patient kisses up her throat. She threads her fingers into his dark hair, drawing him down onto cool spring sheets while rain rustles through the ridge pines.

CLARA
(soft laugh warming his mouth in the lamplit dark)
Take your time tonight, love. Keep your palms steady along my waist while April rain cools the shutters and scents the whole ridge with green pine. Five months of honest ground built a bedroom where neither of us watches the door, and I want every quiet breath until sunrise right here in your arms.

Bedside lamplight warms bare shoulders and tangled cotton as her lips meet his again in deep heat.

FADE TO BLACK.""",
        "anchors": [
            "Main Street's breakfast tables.",
            "right here in your arms.",
        ],
    },
    # 27. BEAT 308 - CRISP HBO FADE-TO-BLACK (May 2, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    308: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Warm May night air drifts through open shutters carrying sweet orchard blossom up from the creek trail while visiting coastal friends rest peacefully downstairs. CLARA leans her hip gently against the painted window sill beside Damian, laughing softly at his confession.

CLARA
Listen to yourself, Mr. Halvorsen: a hundred and sixty-three years of bending rooms to your will, and tonight you are smiling because a fifty-eight-year-old tractor mechanic told Calvin Briggs he might still mark No after supper. Honestly, though, standing forty yards back along a cedar fence letting Clyde Hensley read page one on his own kitchen table really is the hardest test of the whole six months, is it not? You cannot charm a grease-stained thumb into trusting fine print; you just write honest law and step back.

She turns away from the breezy sill, slipping both hands comfortably around his waist with warm, bright ease.

CLARA
In federal courtrooms you could bring an ultraviolet lamp or a verified wire suffix. Tomorrow morning at eight-fifteen Calvin Briggs sits across a live W-B-R-M radio mic from Vernon Ashby, and Tuesday Bramwell Crossing decides its own future behind paper curtains where neither Halvorsen Manor nor eight coastal harbors gets a vote.

Damian rests his cheek briefly against hers, smiling quietly into the blossom-scented May breeze.

CLARA
Nearly six spotless months without compelling a single living soul, Walter Hollis polishing his fishing tackle for Smith Mountain Lake, and Vivienne's roofers ready to bolt golden heart pine over Alderbrook Thursday morning. Win or lose Tuesday, nobody in this valley will ever look over their shoulder at our hill again.

She lifts her mouth to his for one slow, unhurried kiss, then reaches out to click off the ceramic bedside lamp and nudge the wooden door latch shut.

CLARA
Leave county radio, Roanoke bank ads, and quorum math out in the May breeze tonight, Damian. Our coastal friends are asleep downstairs; come lie beside me until dawn, because eight-fifteen comes soon enough.

Warm spring air stirs the sheer white curtains across the quiet dark.

FADE TO BLACK.""",
        "anchors": [
            "six months, is it not?",
            "soon enough.",
        ],
    },
    # 28. BEAT 316 - SOFT-EROTIC (May 5, 2027 - Halvorsen Manor Upstairs Bedroom, 2 blocks)
    316: {
        "clean_script": """INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT

Warm May night air floats through wide-open shutters over 396 blossoming green acres. Zero court deadlines, zero coastal ultimatums, and zero locked ledgers wait past sunrise. CLARA stands beside the open sill in ivory cotton, smiling with radiant joy as Damian's hands settle at her waist.

CLARA
Admit it plainly, Mr. Halvorsen: Isabel Morales locking October twenty-seventh permanently in cabinet one and Calvin Briggs swearing to audit November gravel culverts down to the penny might be the sweetest bedtime lullaby this house has ever heard. Six spotless months without forcing one living mind, County Clerk Tessa Whitmore holding Vault One's brass key by free vote, and Henrik downstairs sketching footbridges like a man who finally owns his own evenings. Not a single watchdog bought, and not one neighbor afraid of the ridge.

She turns completely inside his arms, sliding her palms up over his shoulders before meeting his mouth in a slow kiss tasting of May dusk and peace.

CLARA
(softly against his lips as he unbuttons her cotton cuff)
Tomorrow morning we drive east to watch Vivienne set golden heart pine over Alderbrook's ridge on her own unbought name, and tomorrow night brings Thursday ten-forty-five back to those Archive stairs with zero secrets anywhere across two oceans. Tonight, though, there is not a single clock ticking anywhere in this house, and I plan on enjoying every unhurried hour of it.

He lifts her onto the crisp linen bed, easing the ivory fabric off her shoulders while his mouth traces warm devotion from her lips down her throat to her collarbone. Her fingers glide through his dark hair as blooming sycamore air drifts across the sheets.

CLARA
(hushed, smiling warmly against his ear)
No locks, no shields, no centuries left to outrun, Damian. Just your hands warm along my ribs, my mouth against yours, blooming spring air drifting past our shutters, and a whole open life waiting past morning. Hold me close until Virginia sun wakes the ridge.

Bedside lamplight glows warm over tangled linen as their mouths meet again in deep devotion.

FADE TO BLACK.""",
        "anchors": [
            "his own evenings.",
            "wakes the ridge.",
        ],
    },
}


SCENE_TITLE_FIXES: dict[int, str] = {
    192: "Snow, Bourbon, and Ten Clean Weeks",
    256: "Snow, Bourbon, and Three Clean Months",
    276: "The Autumn Ledger Before December",
    278: "After Creek Tavern",
    316: "The First Night Without a Clock",
    320: "Sycamores, Bourbon, and an Open Threshold",
}


def main() -> None:
    beats_path = WORLD_DIR / "beats.jsonl"
    ws_path = WORLD_DIR / "world_state.json"

    beats = [json.loads(line) for line in beats_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(beats) == 320, f"Expected 320 beats, got {len(beats)}"
    by_id = {b["beat_id"]: b for b in beats}

    modified_beats: set[int] = set()

    # 1. Apply targeted surgical edits first
    for bid, spec in sorted(TARGETED_EDITS.items()):
        b = by_id[bid]
        for old, new in spec.get("pi", []):
            b["player_input"] = must_replace(b["player_input"], old, new, f"Beat {bid} player_input")
            modified_beats.add(bid)
        sc = b["beat_json"]["screenplay_beat"]["script"]
        for old, new in spec.get("sc", []):
            sc = must_replace(sc, old, new, f"Beat {bid} script")
            modified_beats.add(bid)
        b["beat_json"]["screenplay_beat"]["script"] = sc

    # 2. Apply full bespoke de-templated intimate scene rewrites (preserving inline state_change JSON verbatim!)
    for bid, spec in sorted(INTIMATE_REWRITES.items()):
        b = by_id[bid]
        if "pi_replace" in spec:
            old_pi, new_pi = spec["pi_replace"]
            b["player_input"] = must_replace(b["player_input"], old_pi, new_pi, f"Beat {bid} intimate player_input")
        old_script = b["beat_json"]["screenplay_beat"]["script"]
        blocks = extract_state_change_blocks(old_script)
        new_script = attach_state_changes(spec["clean_script"], blocks, spec["anchors"], f"Beat {bid} intimate")
        b["beat_json"]["screenplay_beat"]["script"] = new_script
        modified_beats.add(bid)

    # 3. Clean game-counter phrases from ALL player_inputs across Beats 1..320
    for b in beats:
        bid = b["beat_id"]
        new_pi = clean_player_input_counters(bid, b["player_input"])
        if new_pi != b["player_input"]:
            b["player_input"] = new_pi
            modified_beats.add(bid)

    # 3b. Fix meta-counter scene titles (rendered in FULL_SCREENPLAY.fountain headers)
    for bid, new_title in SCENE_TITLE_FIXES.items():
        b = by_id[bid]
        if b.get("scene_title") != new_title:
            b["scene_title"] = new_title
            b["beat_json"]["turn_metadata"]["scene_title"] = new_title
            modified_beats.add(bid)

    # 4. Scrub residual surname/age/Roman-numeral/chronology references inside beat_json metadata where applicable
    meta_scrubs = {
        2: [("Miss Bell", "Miss Reid")],
        36: [("GARRETT BOONE (41)", "GARRETT BOONE (38)")],
        82: [("Miss Vargas", "Miss Morales")],
        83: [("Miss Vargas", "Miss Morales")],
        177: [("November 12, 1864", "November 2, 1864"), ("November twelfth, eighteen sixty-four", "November second, eighteen sixty-four")],
        178: [("November twelfth", "November second"), ("November 12, 1864", "November 2, 1864")],
        179: [("November twelfth", "November second"), ("November 12, 1864", "November 2, 1864")],
        183: [("November twelfth", "November second"), ("November 12, 1864", "November 2, 1864")],
        184: [("November twelfth", "November second"), ("November 12, 1864", "November 2, 1864")],
        252: [("dash, L-X-I-I-I", "dash, C-L-X-I-I-I"), ("MDCCCLXIV - LXIII", "MDCCCLXIV - CLXIII")],
        253: [("MDCCCLXIV - LXIII", "MDCCCLXIV - CLXIII")],
        286: [("MDCCCLXIV - LXIII", "MDCCCLXIV - CLXIII")],
    }
    for bid, pairs in meta_scrubs.items():
        bj_str = json.dumps(by_id[bid]["beat_json"], ensure_ascii=False)
        changed = False
        for old, new in pairs:
            if old in bj_str:
                bj_str = bj_str.replace(old, new)
                changed = True
        if changed:
            by_id[bid]["beat_json"] = json.loads(bj_str)
            modified_beats.add(bid)

    # 5. Recompute clean_script, inline_state_changes, visible_words, total_words_with_notes for every modified beat
    #    and validate strict quality bounds!
    for bid in sorted(modified_beats):
        b = by_id[bid]
        raw_script = b["beat_json"]["screenplay_beat"]["script"]
        clean_script, inline_changes, parse_errs = extract_inline_state_changes(raw_script)
        assert not parse_errs, f"Beat {bid} inline JSON parse errors: {parse_errs}"
        assert len(inline_changes) == len(b.get("inline_state_changes") or []), (
            f"Beat {bid} state_change count drift: {len(inline_changes)} vs {len(b.get('inline_state_changes') or [])}"
        )

        # Strict mechanical quality assertions
        assert "\u2014" not in clean_script and "\u2013" not in clean_script, f"Beat {bid} dash in clean_script"
        assert "\u2014" not in b["player_input"] and "\u2013" not in b["player_input"], f"Beat {bid} dash in player_input"
        cliches = [m.group(0) for m in STOCK_CLICHE_RE.finditer(clean_script)]
        assert not cliches, f"Beat {bid} stock cliche detected: {cliches}"
        bare_hits = len(
            re.findall(
                r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|shoulders|heels?|palm|neck|back)\b",
                clean_script,
                re.I,
            )
        )
        assert bare_hits < 2, f"Beat {bid} bare body part tic >= 2: {bare_hits}"

        wc = len(clean_script.split())
        dr = _estimate_dialogue_ratio(clean_script)
        assert 350 <= wc <= 500, f"Beat {bid} visible_words={wc} out of [350, 500]"
        if bid in INTIMATE_REWRITES:
            assert dr >= 0.80, f"Beat {bid} intimate dialogue_ratio={dr} < 0.80 (wc={wc})"

        b["clean_script"] = clean_script
        b["inline_state_changes"] = inline_changes
        b["parse_errors"] = []
        b["visible_words"] = wc
        b["total_words_with_notes"] = len(json.dumps(b["beat_json"]).split()) + len((b.get("raw_thinking") or "").split())

    # 6. Global zero-defect check across ALL 320 beats before writing!
    seen_12: dict[str, list[int]] = collections.defaultdict(list)
    meta_forbidden = re.compile(
        r"\b(?:"
        r"Beat\s+(?:One|Two|Three|Four|Five|Sixty|Hundred|\d+)|"
        r"Season\s+(?:One|Two|Three|Four|Five|[1-5])|"
        r"(?:Two|Three|Four|Five)\s+(?:whole\s+|full\s+)?seasons|"
        r"(?:straight|clean|quiet|consecutive|unbroken|unforced|spotless|zero-compulsion)\s+(?:beats|turns)|"
        r"sixty-four\s+turns|"
        r"Act\s+(?:One|Two|Three)|"
        r"(?:Season\s+\w+\s+|Series\s+)Finale|"
        r"trg_[a-z0-9_]+"
        r")\b",
        re.I,
    )
    specific_forbidden = re.compile(
        r"\b(?:Miss\s+Bell|Miss\s+Vargas|Blue\s+Ridge\s+Chronicle|PERMA)\b|"
        r"GARRETT\s+BOONE\s*\(41\)|"
        r"(?<!C)(?<!C-)L-?X-?I-?I-?I|C-C-L-X-I-I-I|"
        r"[\u2014\u2013]",
    )

    for b in beats:
        bid = b["beat_id"]
        for fld in ("player_input", "clean_script"):
            txt = b[fld]
            m1 = meta_forbidden.search(txt)
            if m1:
                ctx = txt[max(0, m1.start() - 25) : min(len(txt), m1.end() + 30)]
                raise AssertionError(f"Residual meta-leak in Beat {bid} [{fld}]: {m1.group(0)!r} in {ctx!r}")
            m2 = specific_forbidden.search(txt)
            if m2:
                ctx = txt[max(0, m2.start() - 25) : min(len(txt), m2.end() + 30)]
                raise AssertionError(f"Residual defect token in Beat {bid} [{fld}]: {m2.group(0)!r} in {ctx!r}")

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
    cross_3 = [(sh, bids) for sh, bids in seen_12.items() if len(bids) >= 3]
    print(f"[PRE-WRITE CHECK] modified_beats={len(modified_beats)} | cross_5_12grams={len(cross_5)} | cross_3_12grams={len(cross_3)}")
    for sh, bids in cross_3[:10]:
        print(f"  (info) count={len(bids)} beats={bids}: {sh!r}")

    # 7. Write updated beats.jsonl
    with beats_path.open("w", encoding="utf-8") as f:
        for b in beats:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")

    # 8. Clean world_state.json (strip em/en-dashes, fix LXIII -> CLXIII and Nov 12 -> Nov 2, 1864)
    ws_text = ws_path.read_text(encoding="utf-8")
    ws_text = ws_text.replace("\u2014", ", ").replace("\u2013", "-")
    ws_text = ws_text.replace("MDCCCLXIV - LXIII", "MDCCCLXIV - CLXIII")
    ws_text = ws_text.replace("November 12, 1864", "November 2, 1864")
    ws_obj = json.loads(ws_text)
    ws_path.write_text(json.dumps(ws_obj, indent=2, ensure_ascii=False), encoding="utf-8")

    # 9. Reload via RPGStateEngine and regenerate FULL_SCREENPLAY.fountain cleanly
    engine = RPGStateEngine.load_checkpoint(WORLD_DIR)
    fountain_path = WORLD_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_txt = fountain_path.read_text(encoding="utf-8")

    assert fountain_txt.count("\u2014") == 0, "Em-dash found in FULL_SCREENPLAY.fountain"
    assert fountain_txt.count("\u2013") == 0, "En-dash found in FULL_SCREENPLAY.fountain"
    assert len(re.findall(r"\bPERMA\b", fountain_txt)) == 0, "PERMA found in FULL_SCREENPLAY.fountain"
    assert not specific_forbidden.search(fountain_txt), f"Forbidden token found in FULL_SCREENPLAY.fountain"

    print(
        f"[REPAIR COMPLETE] Updated {len(modified_beats)} beats in beats.jsonl, "
        f"updated world_state.json, regenerated FULL_SCREENPLAY.fountain"
    )
    print(f"[SCREENPLAY EXPORT] {json.dumps(sp_info)}")


if __name__ == "__main__":
    main()
