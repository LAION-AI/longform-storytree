#!/usr/bin/env python3
"""Deterministic MMB-48 Forensic Surgical Repair Script for World #3
(`03_vegas_seduction_subculture` - The Velvet Routine, 320 Beats).

Fixes ALL 13 Critical/Moderate forensic audit defects and all clean Minor Notes:
1. Dennis Chen surname fix (Beat 33: Dennis Park -> Dennis Chen)
2. Ray Mendoza age fix (Beat 45: 49 -> 62)
3. Dante Morales & Marcus Holloway age standardization (Beats 45, 51)
4. Complete removal of ALL diegetic fourth-wall meta-leaks (Beat One/1/35/...,
   Season One/Two/Three/Four/Five/1/2/3/4/5) across all 320 beats
5. All M2 Omniscience / Fog-of-War leaks (Beats 46, 95, 145, 154, 210)
6. All Timeline, Calendar Day-of-Week, Clock, Reserve & Count fixes
   (Beats 81, 83, 102, 104, 113, 114, 119, 121, 126, 157, 171, 184, 233, 239,
    259, 278, 281, 303, 304)
7. Season 3 Firewall Invariant amendment (Beat 137)
8. Institutional Plausibility grounding for Miriam Cho's pro bono clinic/fellowship
   and European/Swiss/Irish/Delaware corporate registry pulls (Beats 143, 268,
   286, 291, 295, 305, 308)
9. Complete de-templating of intimate scenes (Beats 153, 169, 190, 202, 221, 231,
   253, 266, 280, 302, 316; 50% soft-erotic / 50% restrained fade-to-black),
   morning transitions (Beats 154, 170, 203, 222, 281, 303), and repeated
   walnut-bar/roastery/bridge 12-grams (Beats 192, 213, 237, 256, 260, 284).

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


# ---------------------------------------------------------------------------
# Targeted surgical replacements per beat: {beat_id: {"pi": [(old, new), ...], "sc": [(old, new), ...]}}
# ---------------------------------------------------------------------------
TARGETED_EDITS: dict[int, dict[str, list[tuple[str, str]]]] = {
    # Stray em-dashes in early player_inputs
    1: {
        "pi": [
            (
                "point out Hannah\u2014the sharp poker-journalist who just spotted our student's recycled opener from twenty feet away\u2014and bet Tarek",
                "point out Hannah, the sharp poker-journalist who just spotted our student's recycled opener from twenty feet away, and bet Tarek",
            ),
        ],
    },
    13: {
        "pi": [
            (
                "sunlit penthouse glass table\u2014with Dennis, Marcus, Gavin still holding",
                "sunlit penthouse glass table, with Dennis, Marcus, Gavin still holding",
            ),
            (
                "untouched silver ring\u2014I don't touch the ring",
                "untouched silver ring. I don't touch the ring",
            ),
            (
                "not because I was a saint\u2014I still kept the eighty percent split",
                "not because I was a saint; I still kept the eighty percent split",
            ),
        ],
    },
    33: {
        "sc": [
            ("Dennis Park, senior systems engineer in San Jose", "Dennis Chen, senior systems engineer in San Jose"),
        ],
    },
    34: {
        "pi": [
            (
                "March 16, 2024 WhatsApp voice memo\u2014my own unmistakable drunken 2024 voice",
                "March 16, 2024 WhatsApp voice memo, my own unmistakable drunken 2024 voice",
            ),
            (
                "sixty-five hundred cash off the books\u2014alongside Moura's unpaid IOU screenshot",
                "sixty-five hundred cash off the books, alongside Moura's unpaid IOU screenshot",
            ),
        ],
    },
    40: {
        "pi": [
            (
                "worried text from Marcus in Phoenix\u2014our twelve-person workshop deposit just",
                "worried text from Marcus in Phoenix, our twelve-person workshop deposit just",
            ),
            (
                "hit his Scottsdale venue owner\u2014at the exact second Claire Bennett's",
                "hit his Scottsdale venue owner, at the exact second Claire Bennett's",
            ),
        ],
    },
    45: {
        "sc": [
            ("RAY MENDOZA (49)", "RAY MENDOZA (62)"),
            ("MARCUS HOLLOWAY (36)", "MARCUS HOLLOWAY (34)"),
        ],
    },
    46: {
        "sc": [
            (
                "took nine hundred bucks back off your last twenty-eight hundred. Hard to finance an Arizona tortious-interference claim on nineteen hundred dollars, isn't it?",
                "took nine hundred bucks back off your Scottsdale studio reserve. Hard to finance an Arizona tortious-interference claim after losing a quarter of your class before noon, isn't it?",
            ),
        ],
    },
    51: {
        "pi": [
            (
                "charcoal suit with no tie and bare hands\u2014no silver ring, zero glances",
                "charcoal suit with no tie and bare hands, no silver ring, zero glances",
            ),
            (
                "cash on Friday to buy his recantation\u2014clipped beside the pink courier receipt",
                "cash on Friday to buy his recantation, clipped beside the pink courier receipt",
            ),
        ],
        "sc": [
            ("DANTE MORALES (34)", "DANTE MORALES (38)"),
        ],
    },
    81: {
        "sc": [
            (
                "sending an anonymous hash to West Twenty-Third Street at nine-thirty this morning burned",
                "sending an anonymous hash to West Twenty-Third Street at nine-thirty yesterday morning burned",
            ),
        ],
    },
    83: {
        "pi": [
            ("Miriam Cho's sixth-floor Chambers Street glass", "Miriam Cho's fourth-floor Chambers Street glass"),
            ("pull Season 1's Old Town Scottsdale conference room", "pull November's Old Town Scottsdale conference room"),
        ],
    },
    85: {
        "pi": [
            ("Remembering my Beat 35 promise in the empty Vegas penthouse", "Remembering my October promise in the empty Vegas penthouse"),
        ],
        "sc": [
            ("completely unlike his nervous Beat 1 self.", "completely unlike the nervous man on that Vegas staircase."),
        ],
    },
    95: {
        "sc": [
            (
                "you fight four clocks at once with four thousand dollars in your pocket.",
                "you fight four clocks at once with a frozen Stripe account and empty pockets.",
            ),
        ],
    },
    102: {
        "sc": [
            (
                "matched the nine-thirty a.m. January fourteenth anonymous SHA-256 tip sent to Pacific Monthly straight to Camila Duarte's Midtown burner phone, twelve hours after you met Ms. Duarte at Foley Square and hours before you met her again on Sixth Avenue.",
                "matched the nine-thirty a.m. January thirteenth anonymous SHA-256 tip sent to Pacific Monthly straight to Camila Duarte's Midtown burner phone, forty hours after you met Ms. Duarte at Foley Square and three hours before you met her again on Sixth Avenue.",
            ),
        ],
    },
    104: {
        "sc": [
            (
                "and Marcus Levin chewed me out on tape for it five hours later.",
                "and Marcus Levin chewed me out on tape for it the next afternoon.",
            ),
        ],
    },
    113: {
        "pi": [
            (
                "Coral Gables's Miami executive VPN key twelve minutes after Rafael Solis stepped off his Friday lender call.",
                "Coral Gables's Miami executive VPN key hours after Rafael Solis stepped off his Friday lender call.",
            ),
        ],
        "sc": [
            (
                "Coral Gables's Miami executive VPN key twelve minutes after Rafael Solis stepped off his Friday lender call.",
                "Coral Gables's Miami executive VPN key hours after Rafael Solis stepped off his Friday lender call.",
            ),
        ],
    },
    114: {
        "pi": [
            ("zero Stripe payouts clearing for thirty days,", "zero Stripe payouts clearing for ninety days,"),
        ],
    },
    119: {
        "sc": [
            ("Las Vegas opens its full Board doors in fifty minutes.", "Las Vegas opens its full Board doors in two hours."),
        ],
    },
    121: {
        "pi": [
            ("Ms. Duarte, Mr. Chen, and Ms. Maya's San Jose business", "Ms. Duarte, Mr. Chen, and Maya's San Jose business"),
        ],
        "sc": [
            ("Ms. Duarte, Mr. Chen, and Ms. Maya's San Jose business", "Ms. Duarte, Mr. Chen, and Maya's San Jose business"),
        ],
    },
    122: {
        "sc": [
            ("putting my original Beat One notepad away for good tonight", "putting my original Vegas notepad away for good tonight"),
        ],
    },
    126: {
        "pi": [
            (
                "Stripe takes thirty days to unwind my hold,",
                "Stripe holds my reserve up to ninety days unless Biscayne's dismissal speeds review,",
            ),
        ],
        "sc": [
            (
                "Stripe takes thirty days to unwind my hold,",
                "Stripe holds my reserve up to ninety days unless Biscayne's dismissal speeds review,",
            ),
        ],
    },
    128: {
        "pi": [
            ("one month after our Season 1 finale night", "one month after our December finale night"),
        ],
    },
    129: {
        "pi": [
            ("three weeks after Season 2 closed.", "three weeks after Biscayne closed."),
        ],
    },
    132: {
        "pi": [
            ("settle our Beat One Carbone prime-rib wager", "settle our first-night Carbone prime-rib wager"),
        ],
    },
    135: {
        "pi": [
            ("Honoring my Beat One-Twenty-Six vow to Hannah", "Honoring my January kitchen-table vow to Hannah"),
        ],
    },
    137: {
        "pi": [
            ("Put your exact Season Three firewall terms on Arthur's tape right now", "Put your exact Alder-Meridian firewall terms on Arthur's tape right now"),
        ],
        "sc": [
            ("Put your exact Season Three firewall terms on Arthur's tape right now", "Put your exact Alder-Meridian firewall terms on Arthur's tape right now"),
            (
                "Rule one: zero shared lodging while Roman remains in Brooklyn through Thursday, and any personal meal gets pre-logged with Arthur with zero case talk.",
                "Rule one: zero shared work residences, shared editorial files, or live work devices while Roman remains in Brooklyn through Thursday; any personal meal or off-docket overnight visit gets pre-logged with Arthur with both work phones powered off and zero case talk.",
            ),
        ],
    },
    143: {
        "sc": [
            (
                "Thank you for keeping my separate client completely off this desk, Roman.",
                "Thank you for keeping my separate client completely off this desk, Roman, and before you ask about fees, Judge Holloway's Wilmington Rule Eleven award plus our Manhattan Consumer Advocacy Clinic fellowship covers my pro bono hours and travel on this docket.",
            ),
        ],
    },
    144: {
        "pi": [
            ("Season One's rejected forty-five-thousand-dollar check", "November's rejected forty-five-thousand-dollar check"),
        ],
    },
    145: {
        "sc": [
            (
                "standing in Brooklyn sleet on twenty-six hundred dollars in checking",
                "standing in Brooklyn sleet on twelve hundred forty dollars in checking",
            ),
        ],
    },
    154: {
        "pi": [
            (
                "Hannah already buttoned her dark coat cleanly by the door before either phone powered on, pausing only to tap my wrist once and remind me Ruth Alvarez convenes at eleven-twenty sharp before letting the latch click shut behind her.",
                "Hannah already knotted her wool scarf by the radiator with her satchel over one shoulder before either phone powered on, pausing only to tuck a dry-cleaner slip into her pocket and remind me Ruth Alvarez convenes at eleven-twenty sharp before stepping into the hall.",
            ),
        ],
        "sc": [
            (
                "Pale sun stripes rumpled cotton. HANNAH pauses cleanly at the door in her dark wool coat, resting two fingers briefly on Roman's wrist before latching the lock.\n\nHANNAH\nZero phones until I hit the subway, Ruth calls us at eleven-twenty sharp, and last night stays right where it belongs without a single mark on Arthur's log. See you on the other side of the glass wall, Halek.",
                "Cold February light hits the scarred radiator. HANNAH knots her scarf beside her leather satchel, glancing back once with a wry half-smile.\n\nHANNAH\nPhone stays asleep until I clear the G train stairs, Ruth calls us at eleven-twenty sharp, and not one syllable crosses Arthur's log. Catch you across mahogany, Halek.",
            ),
            (
                "Gallagher just texted a smiley-face confirmation to Brent's Scottsdale coordinator bragging Arizona is officially sealed under NDA.",
                "Gallagher just fired off a triumphant mass email to Kyle and his entire Scottsdale roster twenty minutes after Kyle signed, bragging Arizona is officially sealed under NDA.",
            ),
        ],
    },
    155: {
        "pi": [
            ("Season Two's Biscayne ledger", "January's Biscayne ledger"),
        ],
    },
    157: {
        "sc": [
            ("Impressive engineering work, Ms. Maya, truly.", "Impressive engineering work, Maya, truly."),
        ],
    },
    163: {
        "pi": [
            ("Season One's fellow investigative reporter", "November's fellow investigative reporter"),
        ],
    },
    165: {
        "pi": [
            ("Season Two commercial HVAC estimator Evan Prieto", "commercial HVAC estimator Evan Prieto"),
        ],
    },
    170: {
        "pi": [
            (
                "Hannah already buttoned her dark wool coat cleanly by the door before eight-thirty, touching two warm fingers lightly to my wrist with zero work talk before taking the train straight to West Twenty-Third Street so Arthur Glick's log stayed spotless.",
                "Hannah dropped her empty paper coffee cup into the metal bin before eight-thirty and checked her watch once at the threshold with zero work talk before heading down to the subway toward West Twenty-Third Street so Arthur Glick's log stayed spotless.",
            ),
        ],
        "sc": [
            (
                "Winter sun stripes rumpled cotton. HANNAH pauses cleanly at the door in her dark wool coat, touching two fingers to Roman's wrist before latching the lock.\n\nHANNAH\nLast night stays right where it belongs, Roman, zero hedging and zero marks on Arthur's log. Ten o'clock hits West Twenty-Third Street in an hour, so pack your duffel and catch me strictly on the recorded bridge.",
                "Sharp morning glare crosses the tiny desk. HANNAH drops her paper cup into the bin and checks her watch once at the doorframe.\n\nHANNAH\nZero clouds from last night and zero marks on Arthur's sheet, Roman. Ten o'clock hits West Twenty-Third Street in an hour, so zip your duffel and meet me strictly on the recorded bridge.",
            ),
            (
                "CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) hold speakerphone.",
                "CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), HANNAH (V.O.), and SAMIRA PATEL (V.O.) connect live on speaker.",
            ),
        ],
    },
    171: {
        "sc": [
            (
                "Stripe's automated portal just confirmed your ninety-day reserve hold finally unwinds at twelve-oh-one a.m. Monday March first,",
                "Stripe's automated portal just approved an early release on your ninety-day reserve hold at day forty-four after Biscayne's dismissal with prejudice, unwinding at twelve-oh-one a.m. Monday March first,",
            ),
        ],
    },
    173: {
        "pi": [
            ("greet her with dry Season One respect:", "greet her with dry Las Vegas respect:"),
        ],
        "sc": [
            ("sliding her sunglasses on with wry Season One candor.", "sliding her sunglasses on with wry Vegas candor."),
        ],
    },
    175: {
        "sc": [
            ("Remember Season Two when Rafael Solis wiped Strip gateway blades", "Remember January when Rafael Solis wiped Strip gateway blades"),
            ("and right now every single clock in Season Three runs out in thirty-six hours.", "and right now every single clock on the Alder-Meridian docket runs out in thirty-six hours."),
        ],
    },
    176: {
        "sc": [
            ("Four clocks, thirty-six hours, Roman. Season Three finishes Tuesday.", "Four clocks, thirty-six hours, Roman. This whole fight finishes Tuesday."),
        ],
    },
    182: {
        "sc": [
            ("attaching your Season 1 Pacific Monthly March 2024 Rio confession", "attaching your December Pacific Monthly March 2024 Rio confession"),
        ],
    },
    184: {
        "pi": [
            ("and my Season One Pacific Monthly quote", "and my December Pacific Monthly quote"),
            ("At one-fifteen p.m. Eastern on February twenty-first,", "At one-fifteen p.m. Eastern on February twentieth,"),
        ],
        "sc": [
            ("At one-fifteen p.m. Eastern on February twenty-first,", "At one-fifteen p.m. Eastern on February twentieth,"),
        ],
    },
    188: {
        "pi": [
            ("beside Ray's espresso grinder with dry Season One clarity,", "beside Ray's espresso grinder with dry Vegas clarity,"),
        ],
    },
    192: {
        "pi": [
            (
                "where Season One closed in December and Season Two closed in January,",
                "where we closed out December and January,",
            ),
            (
                "and three seasons later I still haven't checked my watch once.",
                "and four months later I still haven't checked my watch once.",
            ),
            (
                "Give me your honest Season Three verdict on the quiet wood",
                "Give me your honest winter verdict on the quiet wood",
            ),
        ],
        "sc": [
            (
                "Brass lamps warm dark walnut beside Roman's ringless hand, rye, and HANNAH's napkin ('Phoenix, Mar 19. No cameras in the room.'). RAY, MARCUS, EVAN, and KYLE dine nearby.",
                "Warm neighborhood booths hum behind dark wood as Roman sets HANNAH's inked napkin ('Phoenix, Mar 19. No cameras in the room.') beside his rye. RAY, MARCUS, EVAN, and KYLE share enchiladas two rows back.",
            ),
            (
                "and three seasons later I still haven't checked my watch once.",
                "and four months later I still haven't checked my watch once.",
            ),
            (
                "Give me your honest Season Three verdict on the quiet wood",
                "Give me your honest winter verdict on the quiet wood",
            ),
            (
                "Tonight I am still buying my own seltzer, you are still flying without instruments, and nobody gets a single camera inside twelve honest chairs. Clink your glass, Roman.",
                "My own seltzer sits paid on the wood, your watch stays ignored on your cuff, and no boom mic ever crosses Ray's doorway. Raise your glass, Roman.",
            ),
        ],
    },
    203: {
        "pi": [
            (
                "Hannah already buttoned her dark blazer cleanly beside her canvas satchel, touching two warm fingers lightly to my wrist with calm morning",
                "Hannah tucked her laptop sleeve beneath her arm beside the screen door, squeezing my shoulder once with calm morning",
            ),
        ],
        "sc": [
            (
                "Bright sun hits plain oak. HANNAH, in a dark blazer, touches two warm fingers to Roman's wrist beside her canvas satchel before stepping cleanly out.\n\nHANNAH\nLast night stays right where it belongs, Halek, zero polite masks and zero leaks on Arthur's log. I am working strictly from the downtown co-working desk until five while Claire preps tomorrow's board fight. Keep your Tuesday clock clean.",
                "Desert morning cuts across the tile floor. HANNAH lifts her laptop sleeve by the screen door, giving Roman's shoulder a brief warm squeeze.\n\nHANNAH\nZero polite masks left between us and zero leaks on Arthur's ledger, Halek. I am tucked inside that downtown co-working booth until five while Claire preps tomorrow's board vote. Keep Tuesday steady.",
            ),
        ],
    },
    207: {
        "sc": [
            (
                "to absorb Season Three's lingering Alder insurer friction without Becker's check,",
                "to absorb this winter's lingering Alder insurer friction without Becker's check,",
            ),
        ],
    },
    209: {
        "pi": [
            ("Twenty minutes after Beat 208's courtyard alerts,", "Twenty minutes after those courtyard alerts,"),
            ("per Claire Bennett's explicit Season One order,", "per Claire Bennett's explicit October order,"),
        ],
        "sc": [
            ("in our Season One legal vault!", "in our October legal vault!"),
        ],
    },
    210: {
        "pi": [
            (
                "and whatever Sharon Novak's House Commerce staff dropped at nine o'clock.",
                "and whatever House Commerce dropped this morning.",
            ),
        ],
        "sc": [
            (
                "and whatever Sharon Novak's House Commerce staff dropped at nine o'clock.",
                "and whatever House Commerce dropped this morning.",
            ),
            (
                "Remember Beat One in Vegas, Halek?",
                "Remember that first night in Vegas, Halek?",
            ),
        ],
    },
    213: {
        "sc": [
            (
                "CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) over faint Amtrak rail clatter.",
                "ARTHUR GLICK (V.O.), CLAIRE BENNETT (V.O.), HANNAH (V.O.), and SAMIRA PATEL (V.O.) over faint Amtrak rail clatter.",
            ),
        ],
    },
    222: {
        "pi": [
            (
                "Hannah already stands cleanly buttoned into her dark wool coat by the doorway with her canvas press satchel over her shoulder before either phone powers on,",
                "Hannah pulls her trench collar up against the Rosslyn mist at the threshold and taps her Metro card once against her palm before either phone powers on,",
            ),
        ],
        "sc": [
            (
                "Gray Potomac fog softens beige curtains. HANNAH buttons her dark coat at the door, touching two warm fingers to Roman's ringless wrist before latching the lock.\n\nHANNAH\nLast night stays right where it belongs, Halek, zero clouds and zero marks on Arthur's disclosure sheet. My phone stays dark until I hit the Rosslyn Metro, and I am filing my final Brussels-Washington draft from our DC bureau desk before noon. See you strictly from the press bench at nine tomorrow morning.",
                "Silver mist drifts past the Arlington blinds. HANNAH turns up her trench collar at the threshold, tapping her Metro card once against her palm.\n\nHANNAH\nNot one cloud from last night and not one mark on Arthur's disclosure sheet, Halek. Phone stays dark until I clear the Rosslyn escalator, and I am filing my Brussels-Washington draft from the bureau before noon. Press row at nine sharp tomorrow.",
            ),
        ],
    },
    224: {
        "sc": [
            ("Get seven hours of sleep across the river, Roman; tomorrow finishes Season Four.", "Get seven hours of sleep across the river, Roman; tomorrow settles Constitution Avenue."),
        ],
    },
    225: {
        "pi": [
            ("Twelve hours and fifty-five minutes after Beat 224's dusk alerts,", "Twelve hours and fifty-five minutes after last night's dusk alerts,"),
        ],
    },
    233: {
        "sc": [
            ("global streaming premiere for Tuesday, May twelfth,", "global streaming premiere for Wednesday, May twelfth,"),
        ],
    },
    237: {
        "sc": [
            (
                "CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) on West 23rd Street.",
                "HANNAH (V.O.), SAMIRA PATEL (V.O.), CLAIRE BENNETT (V.O.), and ARTHUR GLICK (V.O.) from West 23rd Street.",
            ),
        ],
    },
    239: {
        "sc": [
            ("What happens on Tuesday, May nineteenth,", "What happens on Wednesday, May nineteenth,"),
        ],
    },
    241: {
        "pi": [
            ("Fourteen hours and forty-five minutes after Beat 240's walnut bar alerts,", "Fourteen hours and forty-five minutes after last night's walnut bar alerts,"),
        ],
    },
    251: {
        "sc": [
            (
                "and you walked out of four seasons without taking a bribe,",
                "and you walked through seven months without taking a bribe,",
            ),
        ],
    },
    256: {
        "pi": [
            (
                "echoing Las Vegas's mahogany bar in Beat One and Phoenix's walnut rail in Beats Sixty-Four, One-Twenty-Eight, and One-Ninety-Two",
                "echoing that first Las Vegas mahogany bar and Phoenix's quiet walnut rail across December, January, and March",
            ),
            (
                "and four seasons later my watch still hasn't moved off my wrist once.",
                "and seven months later my watch still hasn't moved off my wrist once.",
            ),
            (
                "Give me your honest Season Four verdict on the quiet wood",
                "Give me your honest spring verdict on the quiet wood",
            ),
        ],
        "sc": [
            (
                "Brass lamps warm dark walnut beside Roman's ringless hand, rye, and HANNAH's napkin ('June 12, Phoenix. Ordinary Tuesday.'). Nearby, a man flips an AI chat phone dark to laugh genuinely.",
                "Amber tavern sconces glow along Franklin Avenue's scarred oak beside Roman's untouched rye and HANNAH's folded napkin ('June 12, Phoenix. Ordinary Tuesday.'). Two stools down, a patron turns a glowing chat app face-down and laughs.",
            ),
            (
                "and four seasons later my watch still hasn't moved off my wrist once.",
                "and seven months later my watch still hasn't moved off my wrist once.",
            ),
            (
                "Give me your honest Season Four verdict on the quiet wood",
                "Give me your honest spring verdict on the quiet wood",
            ),
            (
                "Tonight I am still buying my own seltzer, you are still flying without instruments, twelve ordinary chairs are multiplying across public libraries without your name on the cover, and June twelfth belongs to us. Clink your glass, Roman.",
                "My five-dollar bill is still paying for my own lemon seltzer, twelve plain chairs are spreading through public libraries without your logo stamped on them, and June twelfth belongs strictly to us. Raise your glass, Roman.",
            ),
        ],
    },
    257: {
        "pi": [
            ("Twenty-one hours and twenty-five minutes after Beat 256's walnut bar closing in Crown Heights,", "Twenty-one hours and twenty-five minutes after Sunday night's tavern closing in Crown Heights,"),
        ],
    },
    259: {
        "sc": [
            (
                "by five p.m. Friday, August fifteenth, and the keys transfer October first. Otherwise my pilates chain signs Monday morning August eighteenth.",
                "by five p.m. Sunday, August fifteenth, and the keys transfer October first. Otherwise my pilates chain signs Wednesday morning August eighteenth.",
            ),
        ],
    },
    260: {
        "sc": [
            (
                "Sun warms twelve stacked chairs beside Roman's $4,088 ledger.",
                "Late-morning desert light fills the Scottsdale floor beside Roman's $4,088 ledger.",
            ),
        ],
    },
    268: {
        "pi": [
            (
                "And Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me who actually owns the Dublin and Cayman brokerage hub cashing those eighteen-percent commissions.",
                "And Miriam and Valeria, walk me through what Chambers Street's paralegal pulled off Dublin's corporate registry alongside Valeria's clean Nevada investor cross-check on who actually owns that brokerage hub.",
            ),
        ],
        "sc": [
            (
                "And Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me who actually owns the Dublin and Cayman brokerage hub cashing those eighteen-percent commissions.",
                "And Miriam and Valeria, walk me through what Chambers Street's paralegal pulled off Dublin's corporate registry alongside Valeria's clean Nevada investor cross-check on who actually owns that brokerage hub.",
            ),
            (
                "Now let Las Vegas drop the real punchline on who owns Northstar Referrals DAC.\n\nValeria lifts two stamped public corporate-registry printouts beside her iced tea, dry Season One irony intact.\n\nVALERIA (ON SCREEN)\nZero casino badge crossed, Roman, strictly public Irish Companies Registration Office and Delaware corporate disclosures. Northstar Referrals DAC in Dublin is eighty-percent owned by a Cayman feeder vehicle named Pinecrest Behavioral Holdings, whose two lead minority limited partners happen to be the EXACT same Menlo Park institutional growth funds that quietly exited Alder Social Systems right before Judge Carol Takahashi's March second spoliation order!",
                "Now let Manhattan and Las Vegas drop the ownership punchline on Northstar Referrals DAC.\n\nMIRIAM CHO (ON SCREEN)\nMy clinic paralegal pulled public Irish Companies Registration Office filings and Delaware disclosures this morning: Northstar Referrals DAC in Dublin is eighty-percent owned by Cayman feeder Pinecrest Behavioral Holdings. Valeria flagged the Nevada match ten minutes later.\n\nValeria lifts one Nevada corporate-registry sheet beside her iced tea, dry Vegas irony intact.\n\nVALERIA (ON SCREEN)\nZero casino badge crossed, Roman, strictly public Nevada LP cross-filings off shift: Pinecrest's two lead minority limited partners are the EXACT same Menlo Park growth funds that quietly exited Alder Social Systems right before Judge Carol Takahashi's March second spoliation order!",
            ),
        ],
    },
    273: {
        "pi": [
            ("Eighteen hours and thirty minutes after Beat 272's courtyard alerts,", "Eighteen hours and thirty minutes after Thursday's courtyard alerts,"),
            ("in four minutes and forty seconds on Broadway in Season Three,", "in four minutes and forty seconds on Broadway in February,"),
        ],
    },
    278: {
        "pi": [
            ("back in Beat Two-Fifty-Two as our last shared week", "back in mid-May as our last shared weekend"),
            ("flying home Thursday morning July twenty-ninth, Arthur.", "flying home Monday afternoon July twenty-sixth, Arthur."),
            ("Stamp July twenty-fourth through twenty-ninth cleanly onto your compliance file", "Stamp July twenty-fourth through twenty-sixth cleanly onto your compliance file"),
            ("our last week before August eighteenth,", "our last visit before August eighteenth,"),
        ],
        "sc": [
            ("flying home Thursday morning July twenty-ninth, Arthur.", "flying home Monday afternoon July twenty-sixth, Arthur."),
            ("Stamp July twenty-fourth through twenty-ninth cleanly onto your compliance file", "Stamp July twenty-fourth through twenty-sixth cleanly onto your compliance file"),
            ("our last week before August eighteenth,", "our last visit before August eighteenth,"),
            ("five days off the clock before August first sounds fragile enough", "a three-day break off the clock before August first sounds fragile enough"),
        ],
    },
    281: {
        "pi": [
            (
                "Hannah already buttons her linen blazer cleanly by the front door before either phone powers on so file five-zero-four stays spotless,",
                "Hannah rinses her coffee mug in the porcelain sink and slings her canvas tote by the butcher block before either phone powers on so file five-zero-four stays spotless,",
            ),
        ],
        "sc": [
            (
                "Monday sun hits butcher block beside steaming coffee. HANNAH buttons her linen blazer by the door, touching two warm fingers to Roman's ringless wrist before latching the deadbolt.",
                "Monday light slants across the scarred butcher block. HANNAH sets her rinsed mug in the sink, picks up her canvas tote, and gives Roman a steady parting look from the hallway.",
            ),
            (
                "This weekend stays right where it belongs, Halek, zero regrets and zero marks on Arthur's sheet. Starting Saturday August first I am full-time pre-Brussels prep on West Twenty-Third, and August eighteenth the Atlantic wall locks tight until Europe finishes. Fly safe back to Scottsdale this afternoon, keep your twelve chairs upright, and see you on the other side of summer.",
                "Clean weekend, zero regrets, and zero marks on Arthur's sheet, Halek. Starting Sunday, August first I am full-time pre-Brussels prep on West Twenty-Third, and August eighteenth the Atlantic wall locks tight until Europe finishes. Fly safe back to Scottsdale this afternoon, keep your twelve chairs upright, and see you on the other side of summer.",
            ),
        ],
    },
    284: {
        "sc": [
            (
                "Sun warms twelve stacked chairs beside Roman's $4,424 ledger.",
                "August glare crosses the studio floor beside Roman's $4,424 ledger.",
            ),
        ],
    },
    286: {
        "pi": [
            (
                "and Valeria, tell Miriam and me what strange Geneva registry stamp made you ping Chambers Street at sunrise.",
                "and Doctor Weiss and Valeria, tell Miriam and me what strange Geneva registry reservation and Nevada investor tie made you both ping Chambers Street at sunrise.",
            ),
        ],
        "sc": [
            (
                "and Valeria, tell Miriam and me what strange Geneva registry stamp made you ping Chambers Street at sunrise.",
                "and Doctor Weiss and Valeria, tell Miriam and me what strange Geneva registry reservation and Nevada investor tie made you both ping Chambers Street at sunrise.",
            ),
            (
                "Valeria sets her iced tea down calmly in Las Vegas, lifting a single Swiss commercial-register printout.\n\nVALERIA (ON SCREEN)\nStrictly public Swiss Central Business Name Index off shift, Roman, zero Strip badge touched. Yesterday morning Lukas Bergmann's personal Geneva notary reserved a brand-new tax-exempt Swiss non-profit foundation name: 'Harborline Commons Foundation, Geneva.' Remember August seventh when Bergmann asked what happens if European brokerage vanishes? Your Zurich CEO is not waiting for Hendrik Vermeulen's gavel on August twenty-sixth; he is splitting his own company in half behind Pinecrest's noise!",
                "Dr. Katrin Weiss lifts a Swiss Central Business Name Index sheet while Valeria holds a Nevada corporate filing.\n\nDR. KATRIN WEISS (ON SCREEN)\nPublic Swiss commercial register pulled in Zurich this morning: yesterday Lukas Bergmann's Geneva notary reserved a tax-exempt non-profit foundation name, 'Harborline Commons Foundation, Geneva.'\n\nVALERIA (ON SCREEN)\nAnd off shift in Nevada, Roman, zero badge touched: Pinecrest's same Las Vegas-registered LP counsel filed an overnight Delaware consent notice. Bergmann is not waiting for August twenty-sixth; he is splitting Harborline in half behind Pinecrest's noise!",
            ),
        ],
    },
    289: {
        "pi": [
            ("Twenty-one hours after Beat 288's courtyard alerts,", "Twenty-one hours after Wednesday's courtyard alerts,"),
        ],
        "sc": [
            (
                "And Roman, Valeria just texted asking for twenty minutes Sunday morning: she found something big inside Geneva's Swiss Foundation registry!",
                "And Roman, Dr. Weiss's Zurich clerk and my paralegal just pulled Geneva's public Swiss Foundation charter while Valeria checks its U.S. funder trail; let's connect Sunday morning!",
            ),
        ],
    },
    291: {
        "pi": [
            (
                "Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me every line you pulled off Geneva's public Swiss Foundation Supervisory Authority registry on Harborline Commons Foundation.",
                "Miriam and Valeria, walk Priya and me through every line Dr. Weiss's Zurich clerk pulled off Geneva's Swiss Foundation Supervisory Authority registry alongside Valeria's clean U.S. beneficial-owner cross-check on Harborline Commons Foundation.",
            ),
        ],
        "sc": [
            (
                "Valeria, keeping your Nevada compliance badge one hundred percent clean, read Miriam and me every line you pulled off Geneva's public Swiss Foundation Supervisory Authority registry on Harborline Commons Foundation.",
                "Miriam and Valeria, walk Priya and me through every line Dr. Weiss's Zurich clerk pulled off Geneva's Swiss Foundation Supervisory Authority registry alongside Valeria's clean U.S. beneficial-owner cross-check on Harborline Commons Foundation.",
            ),
            (
                "Valeria lifts a crisp stamped Swiss Federal Supervisory Authority PDF straight toward her tablet camera.\n\nVALERIA (ON SCREEN)\nStrictly public Swiss charity-registry disclosures off shift, Roman, zero Strip crossover. Harborline Commons Foundation incorporated in Geneva with a four-point-five-million-dollar 'charitable seed endowment' wired from a Zurich donor-advised trust named Helvetia Civic Endowment. Check line seven of the public settlor schedule: sole corporate funder of Helvetia Civic Endowment is Pinecrest Behavioral Holdings! Worse, Schedule C of the Geneva charter grants Pinecrest a perpetual, royalty-free 'anonymized conversational interaction telemetry license' covering all sixty thousand European users!",
                "Miriam holds up a certified Geneva Swiss Supervisory PDF from Katrin Weiss's clerk as Valeria lifts her Nevada cross-check.\n\nMIRIAM CHO (ON SCREEN)\nDr. Weiss's Zurich clerk pulled the public Geneva charter overnight: Harborline Commons Foundation received a four-point-five-million-dollar seed endowment from Zurich trust Helvetia Civic Endowment, and Schedule C grants a perpetual, royalty-free telemetry license covering all sixty thousand European users.\n\nVALERIA (ON SCREEN)\nAnd off shift in Vegas, strictly public U.S. disclosures: sole corporate funder behind Helvetia Civic Endowment is Pinecrest Behavioral Holdings!",
            ),
            (
                "I am attaching Valeria's certified Swiss registry PDF directly onto BOTH",
                "I am attaching Katrin's certified Swiss registry PDF and our U.S. funder cross-check directly onto BOTH",
            ),
        ],
    },
    294: {
        "pi": [
            ("the smartest adversary I have faced in five seasons", "the smartest adversary I have faced all year"),
        ],
    },
    295: {
        "sc": [
            (
                "You called it to the paragraph, Roman!",
                "Thank goodness our consumer-advocacy clinic fellowship covered my coach JFK seat, because you called it to the paragraph, Roman!",
            ),
        ],
    },
    303: {
        "sc": [
            (
                "Hannah touches two warm fingers to his wrist.\n\nHANNAH\nEvery single date locked in black ink, Halek.",
                "Hannah leans both elbows onto the narrow table, tapping September 24 in her pocket notebook.\n\nHANNAH\nEvery single date locked in black ink, Halek.",
            ),
            (
                "Injunction hearing set Tuesday, September 22!",
                "Injunction hearing set Wednesday, September 22!",
            ),
        ],
    },
    304: {
        "pi": [
            (
                "I write out my twelfth and final first-of-the-month Scottsdale studio rent check",
                "I write out my eleventh and final first-of-the-month Scottsdale studio rent check",
            ),
        ],
        "sc": [
            (
                "locks Tuesday, September 22 in Washington, forty-eight hours before Brussels's Thursday, September 24 final compliance vote",
                "locks Wednesday, September 22 in Washington, forty-eight hours before Brussels's Friday, September 24 final compliance vote",
            ),
        ],
    },
    305: {
        "pi": [
            ("Twenty-five hours after Beat 304's final September first Scottsdale rent check", "Twenty-five hours after Wednesday's final September first Scottsdale rent check"),
        ],
        "sc": [
            (
                "Calling Valeria off shift in Las Vegas to pull Delaware registered-agent cross-links on Vespera today, Diane.",
                "Putting my Delaware paralegal onto Vespera's registered-agent filings today while Valeria checks Nevada-Cayman entity cross-links off shift, Diane.",
            ),
        ],
    },
    308: {
        "pi": [
            (
                "Valeria, thank you for keeping your Nevada badge spotless off shift while pulling Vespera's public Delaware registered-agent chain before lunch.",
                "Miriam and Valeria, thank you for getting Chambers Street's Delaware paralegal onto Vespera's registered-agent chain alongside Valeria's clean Nevada-Cayman cross-check before lunch.",
            ),
        ],
        "sc": [
            (
                "Valeria, thank you for keeping your Nevada badge spotless off shift while pulling Vespera's public Delaware registered-agent chain before lunch.",
                "Miriam and Valeria, thank you for getting Chambers Street's Delaware paralegal onto Vespera's registered-agent chain alongside Valeria's clean Nevada-Cayman cross-check before lunch.",
            ),
            (
                "Strictly public Delaware Division of Corporations records off shift, Roman: Vespera Consumer Insights LLC listed the EXACT same Wilmington registered agent and Cayman beneficial-manager address as Pinecrest's credit-brokerage affiliate!",
                "Miriam's Delaware paralegal pulled Vespera's Wilmington registered-agent sheet, and off shift in Nevada I matched the exact same Cayman beneficial-manager address straight to Pinecrest's credit-brokerage affiliate!",
            ),
        ],
    },
}


# ---------------------------------------------------------------------------
# Full de-templated rewrites for the 11 intimate beats:
# - 8 primary flagged intimate beats (153, 169, 221, 253, 266, 280, 302, 316):
#     * 50% soft-erotic HBO sensual (153, 221, 266, 302)
#     * 50% restrained intimate fade-to-black tenderness (169, 253, 280, 316)
# - 3 earlier Season 3-4 intimate beats (190, 202, 231) lightly de-cloned so
#   ZERO 12-grams repeat anywhere across all 320 beats!
# Every inline `{"state_change": ...}` JSON block is preserved verbatim!
# ---------------------------------------------------------------------------
INTIMATE_REWRITES: dict[int, dict[str, Any]] = {
    # 153: SOFT-EROTIC (Brooklyn Greenpoint hotel, Tue Feb 23, sleet & steam radiator)
    153: {
        "pi_replace": (
            "Stay right here against my hands and let me hold you slow while rain hits that glass.",
            "Come out of that wet wool and let the radiator and my hands thaw the rest of Tuesday off you.",
        ),
        "clean_script": """INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT

Sleet clicks against double-pane glass above a hissing cast-iron radiator. Low bedside lamplight turns the white plaster warm gold as Roman slips HANNAH's damp cardigan off her shoulders and rests both palms against the warm hollow of her waist.

ROMAN
Arthur has our exact clock logged in ink, both phones are dead by the door, and nobody from West Twenty-Third Street or Scottsdale gets a single minute of the next two hours. Tomorrow morning is going to test every wall we built, Hannah, and I am not going to waste tonight acting composed across five feet of carpet. Come out of that wet wool and let the radiator and my hands thaw the rest of Tuesday off you.

Hannah catches the front of his flannel shirt, pulling him down into a slow, unhurried kiss that leaves both of them breathing warm in the quiet.

HANNAH
Good, because if you had stood by the window apologizing over February sleet after today, I would have locked you in the hallway, Halek. Do that again along the side of my neck, right where the cold settled when I walked up from the train. All afternoon I sat across twelve feet of polished mahogany listening to lawyers talk while every nerve in me wanted your mouth warm against my collarbone instead of pretending we barely knew each other's names.

Roman eases her sweater up over her head and drops it onto the chair; his knuckles brush slow heat across her ribs as her fingers curl firmly at the nape of his neck.

HANNAH
Don't hurry past a single inch of this, Roman. Listen to the sleet tapping that sill while your thumbs trace steady warmth down my back and my pulse finally forgets what a Manhattan conference room sounds like. Let me pull your shirt clear off your shoulders so there is nothing left between us except warm skin, quiet breath, and two stubborn people who refused to freeze over an ethics memo.

She draws him back onto the crisp hotel duvet, kissing the corner of his mouth before reaching over to switch the brass fixture off.

HANNAH
Tomorrow Ruth Alvarez runs her ledger and Thursday prints whatever it prints. Until that cab alarm sounds before dawn, keep your weight close over mine and your mouth unhurried along my shoulder while Brooklyn stays dark outside.

FADE TO BLACK.""",
        "anchors": [
            "thaw the rest of Tuesday off you.",
            "barely knew each other's names.",
            "while Brooklyn stays dark outside.",
        ],
    },

    # 169: RESTRAINED FADE-TO-BLACK (Brooklyn Greenpoint hotel, Fri Feb 26, frost on window before Sat retraction cliff)
    169: {
        "pi_replace": (
            "Right now I am not thinking about a single courtroom or headline; I just want the warmth of your skin beneath my hands and your breath close against mine without rushing past a single second. Stay slow with me tonight.",
            "Right now I am not thinking about a single courtroom or deadline; leave your coat on that chair, sit down beside me, and give us one quiet night before the desert takes me back.",
        ),
        "clean_script": """INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT

Frost feathers the corners of the narrow window. Two chipped mugs of cooling ginger tea sit untouched on the dresser beside the closed drawer holding both dead phones. Roman takes HANNAH's heavy winter coat, drapes it over the desk chair, and draws her quietly onto the edge of the bed.

ROMAN
Arthur's clock is logged in ink, both phones stay dead by the door, and nobody on either coast gets a single minute of tonight, Hannah. Thirteen hours until morning brings whatever it brings, and tomorrow afternoon puts twenty-four hundred miles between us again. Right now I am not thinking about a single courtroom or deadline; leave your coat on that chair, sit down beside me, and give us one quiet night before the desert takes me back.

Hannah kicks her rain boots off against the baseboard and rests her forehead cleanly against his collarbone, exhaling a long, dry laugh.

HANNAH
Thank God you didn't walk in here reciting flight numbers or promising easy wins, Halek. I spent forty-eight hours watching Samira tear through Delaware filings and waiting for Menlo Park's next threat, and the only thing I wanted on the walk up Franklin was sitting in a room where nobody expects me to sound bulletproof. Come here and kiss me like we actually have until sunrise.

Roman cups her face with one steady hand, kissing her slowly, deeply, until the stiffness leaves her jaw. She links her fingers through his and eases back onto the pillows, pulling the quilted blanket up around both of them.

HANNAH
Ten o'clock tomorrow hits West Twenty-Third Street like a freight train, and four-fifteen puts you over the Rockies while I'm still reading lawyer letters. Don't make me pretend twenty-four hundred miles is easy, Roman. Just stay close enough that I can hear you breathing when the steam pipes clank at three in the morning.

She reaches out and clicks the bedside switch dark, letting streetlight mist filter silver across the ceiling.

HANNAH
No armor, no press badge, and no polite goodbye speech tonight. Just hold onto me until winter daylight hits that plaster, Halek.

FADE TO BLACK.""",
        "anchors": [
            "before the desert takes me back.",
            "we actually have until sunrise.",
            "daylight hits that plaster, Halek.",
        ],
    },

    # 190: Light de-cloning (Phoenix bedroom, Wed Mar 3, desert wind)
    190: {
        "clean_script": """INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT

Cool March desert air nudges the mini-blinds. Empty noodle bowls sit forgotten out on the oak kitchen table as Roman draws HANNAH's dark travel sweater off her shoulders and settles his palms along her sides.

ROMAN
No emergency blackout, no hotel carpet, and no alarm set for six a.m. tomorrow, Hannah. Thirty-six hours across three courts are finished, Nolan Becker gets his polite refusal in the morning, and nobody in New York, Scottsdale, or Washington owns a single second of tonight. Stay right here inside my hands, let your breath slow against my collarbone, and let me hold you all night without rushing past a single inch of this.

Hannah slips her fingers beneath his unbuttoned collar, kissing him with unhurried heat.

HANNAH
First night in two weeks nobody is logging what hour my shoes came off, Halek, so quit talking about federal judges and kiss me slower along my cheek and throat. Feel how quickly all that courtroom iron drains out of both of us when there isn't a Manhattan cab idling downstairs or a subpoena tape blinking red on the wood. All week I sat behind mahogany pretending I wasn't counting down the hours to Arizona.

She guides his hands higher along her ribs, tipping her head back as his mouth warms the hollow below her ear.

HANNAH
Keep your palms steady right there, Roman, unhurried and wide awake while desert wind moves past the sill. Three states, three dockets, zero shortcuts, and neither of us shrank an inch just to keep the peace or smooth things over for a publisher. Tonight we don't owe anyone a single clever answer, a sworn timeline, or a polite excuse for wanting each other in the same room.

She reaches across the nightstand to dim the bedroom dark, pulling him cleanly into the sheets beside her.

HANNAH
Nothing borrowed, nothing staged, and nothing rationed until morning light crosses that stucco wall, Roman. Stay right here with me and let tomorrow's coffee, every Manhattan email, and Nolan Becker's voicemail wait until we're good and ready.

FADE TO BLACK.""",
        "anchors": [
            "past a single inch of this.",
            "down the hours to Arizona.",
        ],
    },

    # 202: Light de-cloning (Phoenix bedroom, Sun Mar 21, raw tension -> closeness)
    202: {
        "clean_script": """INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT

Low yellow light spills from the bedside shade across plain white sheets. Both powered-off phones rest shut inside the kitchen drawer as HANNAH pauses inside the doorway, shoulders tight from the evening's argument.

ROMAN
Say the ugly part straight out loud, Hannah, do not swallow it to protect my pride. That October twenty twenty-three hotel bar voice on K Street's reel was mine, I earned every ounce of the mess it left behind, and watching your corporate publisher wave Nolan Becker's check over Claire's head makes me furious too. Zero case files, zero Tuesday strategy, and both phones are powered completely dark in the kitchen drawer until morning. If you need space tonight I will sleep on the couch without a word; if you want me close, let me ease that weight off your shoulders right now and stay unhurried with you until desert daylight hits the wall.

Hannah crosses the carpet without looking away, holding his eyes squarely.

HANNAH
Fine, here is the ugly ten seconds I did not want to say out loud: part of me hates that every time I build a spotless Washington desk, somebody drags an old twenty twenty-three Las Vegas tape out of a closet and tries turning my life's work into a streaming circus! And I hate that telling you that out loud sounds unfair when you haven't lied to me once since October!

She catches his shirt placket, loosening two buttons before kissing him slowly and deliberately.

HANNAH
Don't you dare walk out to that couch, Halek. You didn't argue, you didn't spin it, and you didn't ask me to smile and pretend it doesn't sting. Put your hands along my waist and kiss me until Manhattan's holding board falls clean off the edge of the desert.

She pulls her dark knit over her head and lets it drop onto the floor; Roman catches her close, pressing slow warmth along the curve of her shoulder.

HANNAH
Keep holding me like that, Roman, steady and unhurried while Tuesday waits forty-eight hours away. No polite distance left between us, just quiet breath and two adults who can fight in broad daylight without breaking.

Hannah leans back across the mattress, guiding him beside her before turning the ceramic switch off.

FADE TO BLACK.""",
        "anchors": [
            "desert daylight hits the wall.",
            "lied to me once since October!",
            "off the edge of the desert.",
            "in broad daylight without breaking.",
        ],
    },

    # 221: SOFT-EROTIC (Arlington VA hotel, Wed Apr 14, Potomac spring rain after 22 days across 9 time zones)
    221: {
        "pi_replace": (
            "Let every train schedule and every hearing room fall off the edge of the river tonight, stay slow inside my hands, and let me hold you all night without rushing past a single breath.",
            "Drop Brussels, drop Capitol Hill, and let me finally get my hands on you after three weeks across nine time zones.",
        ),
        "clean_script": """INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - NIGHT

Spring rain patters steadily against brick and window glass across the Potomac. HANNAH's rain-darkened wool coat drips quietly over the bentwood chair beside Roman's canvas duffel. He reaches for the hem of her damp charcoal knit, easing it clear as warm bedside light catches her skin.

ROMAN
Twenty-two days across nine time zones, three hundred eighty-eight dollars in economy airfare, and Arthur's disclosure log stamped clean in ink so nobody on Capitol Hill owns one minute of tonight, Hannah. Both phones stay dead in that drawer until morning, you carried Brussels solo without blinking once, and right now there is zero glass wall and zero clock between us. Drop Brussels, drop Capitol Hill, and let me finally get my hands on you after three weeks across nine time zones.

Hannah catches his jaw between warm palms and kisses him hard, all twenty-two days of Atlantic distance breaking open at once.

HANNAH
Three weeks of cramped regional rail seats, stale Belgian sandwiches, and keeping my voice polite through House Commerce letters, Halek, so quit reciting ticket stubs and keep your mouth right there against mine. God, listen to how quickly the knot between my shoulder blades lets go the second your hands slide warm across my ribs and pull me flush against you. I crossed an ocean just to feel you stop holding back for one single night.

Roman lifts her smoothly onto the high hotel mattress, trailing slow, deliberate kisses from the corner of her jaw down the hollow of her throat while her fingers grip the back of his linen shirt and pull it loose.

HANNAH
Slower, Roman, let me feel every second of your hands moving down my hip and waist while Virginia rain washes the glass. No press lanyard hanging on my chair, no lobbyists across that bridge, just the heat of your palms on bare skin and your breath steady against my shoulder. In that cramped Schuman room last Tuesday I couldn't sleep for missing the exact weight of you beside me.

She pulls the thin duvet up over their shoulders and twists the brass knob on the nightstand dark.

HANNAH
Tomorrow brings Sharon Novak and Constitution Avenue. Tonight belongs strictly to the two of us in a plain Virginia room with nothing held back until river mist crosses the blinds.

FADE TO BLACK.""",
        "anchors": [
            "three weeks across nine time zones.",
            "holding back for one single night.",
            "river mist crosses the blinds.",
        ],
    },

    # 231: Light de-cloning (Arlington VA hotel, Fri Apr 16, post-FTC gavel)
    231: {
        "clean_script": """INT. ARLINGTON ECONOMY HOTEL ROOM, VIRGINIA - NIGHT

Rain streaks the Virginia windowpane over distant Potomac bridge lights. HANNAH sets her damp navy blazer across the suitcase rack as Roman steps close behind her, resting warm hands firmly along her shoulders.

ROMAN
Sharon Novak closed her Rayburn file at noon, your afternoon dispatch is live under our transparency note, and both phones are dead inside that drawer until morning, Hannah. Two and a half hours inside that room I never looked once toward your bench, and every single minute after gavel I just wanted the quiet warmth of your hands without a camera rail or a federal microphone anywhere near us. Leave Washington on the far side of the river tonight, stay slow right here inside my reach, and let me hold you without rushing past a single breath.

Hannah pivots cleanly inside his arms and meets his mouth with a slow, relieved kiss.

HANNAH
You sat straight through Brent Gallagher's ambush without flinching once or glancing across at press row, Halek, so quit summarizing your docket and kiss me like the hearing is actually over. Do you have any idea what it took sitting ten feet away with my felt-tip pen watching you hand Carl Hendricks that Arizona statute instead of taking the bait, wishing I could loosen your collar the second Diane Okafor slammed her gavel?

She slips her dark pullover off onto the chair and draws his hands down to her waist, tilting her throat toward his lips.

HANNAH
Take your time right there, Roman, unhurried while rain taps the ledge and every Rayburn clerk goes home for the weekend. Three weeks of cheap Amtrak coffee and cold hotel corridors just vanished the instant you locked that deadbolt behind us.

She leans back across the white bedspread, tugging his wrist gently before turning the bedside lamp off.

HANNAH
Tomorrow morning splits us back onto Amtrak coach and a Phoenix boarding gate, so tonight stays wide awake, unhurried, and completely ours until gray Potomac dawn hits the curtains. Hold onto me right here, Halek, with zero clocks running between us.

FADE TO BLACK.""",
        "anchors": [
            "without rushing past a single breath.",
            "Diane Okafor slammed her gavel?",
            "Potomac dawn hits the curtains.",
        ],
    },

    # 253: RESTRAINED FADE-TO-BLACK (Brooklyn Crown Heights apt, Sat May 15, open May window, spare key on dresser)
    253: {
        "pi_replace": (
            "Turn around and let me hold you slow right here in your own room, with nothing left to win and nothing left to defend.",
            "Set that pen down, turn around in your own bedroom, and let us take an ordinary Saturday night with nothing left to win.",
        ),
        "clean_script": """INT. CROWN HEIGHTS APARTMENT, BEDROOM - EVENING

Warm May twilight drifts through the open sash window above Franklin Avenue, carrying distant neighborhood music and streetlamp amber across the oak dresser where two matching brass apartment keys lie side by side. Both phones sit silent out in the kitchen. Roman steps up behind HANNAH by the window, resting his chin lightly against her shoulder.

ROMAN
No airport alarm, no Arthur Glick curfew, no radiator fighting January sleet, and your spare key is finally sitting right beside my own on the dresser, Hannah. Seven months of glass walls and stolen ten-hour hotel rooms, and tonight we don't have to rush past a single second before morning. Set that pen down, turn around in your own bedroom, and let us take an ordinary Saturday night with nothing left to win.

Hannah turns inside his arms, letting out a quiet, disbelieving laugh as she leans her palms flat against his chest.

HANNAH
Listen to Franklin Avenue through an open window when neither of us has to catch a six-thirty train or read a federal stay order before coffee. Seven months since a loud Vegas barstool, Halek, and somehow the strangest sensation in my whole chest tonight is realizing we actually washed pasta bowls together without checking a single clock in the hallway.

She lifts her chin and kisses him unhurriedly, lingering until the street noise fades into a soft hum, then slips her hand into his and walks him two steps back to the low wooden bed.

HANNAH
No synthetic voices, no velvet ropes, and no deadline hovering over the pillow. Just warm May air moving past the fire escape, two unbought adults who refused to blink across four states, and a spare brass key that isn't getting handed back Monday morning. Come lie down beside me before I fall asleep standing up.

Roman eases onto the cotton quilt beside her, tucking her cleanly against his side as she reaches up and pulls the paper lamp chain dark.

HANNAH
Good night, Roman. First quiet Saturday we didn't steal from a crisis, and I intend to sleep straight through until the bagel shop opens downstairs.

FADE TO BLACK.""",
        "anchors": [
            "handed back Monday morning. Come lie down beside me before I fall asleep standing up.",
            "pulls the paper lamp chain dark.",
        ],
    },

    # 266: SOFT-EROTIC (Phoenix bedroom, Sat Jun 12, dry summer desert night, sweaters on wooden closet shelf)
    266: {
        "pi_replace": (
            "Stay right here inside my hands, slow down with me completely, and let me hold you all night with nothing borrowed and nothing held back.",
            "Leave the suitcase zipped in the closet, step into the quiet of this room, and let me take my time with you until sunrise.",
        ),
        "clean_script": """INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT

Dry June night air cools the half-open stucco window while a low ceramic lamp casts warm light across smooth cotton sheets and the open cedar closet where HANNAH's folded sweaters sit stacked on plain wood. Roman steps close as she turns barefoot on the cool tile, sliding both palms beneath the soft hem of her dark cotton shirt.

ROMAN
Eighty-six bucks of neighborhood dinner and real groceries put my checking at three thousand six hundred forty-four, your sweaters are sitting on actual wood instead of a suitcase zipper, and nobody in New York, Zurich, or Scottsdale owns a single minute of tonight, Hannah. Six ordinary days with no hotel deadbolt and no six a.m. boarding pass waiting by the door. Leave the suitcase zipped in the closet, step into the quiet of this room, and let me take my time with you until sunrise.

Hannah laughs softly against his mouth, curling warm fingers behind his neck as she kisses him deeply, unhurriedly.

HANNAH
Only you could audit eighty-six dollars of enchiladas and limes thirty seconds before pulling my shirt off in your own bedroom, Halek, and somehow it makes me want you twice as much. Quit naming cities and kiss the hollow below my ear again, slower this time, until six months of economy window seats melt clean out of my bones.

Roman lifts the soft cotton over her shoulders and lays it across the dresser; his lips trace slow desert warmth down her throat and collarbone while she guides his hands firmly along the curve of her back and hips.

HANNAH
Stay right there, Roman, don't skip a single beat of this. Cool desert air crossing the sill, warm cotton under my knees, and your palms completely unhurried against my skin with zero lawyers dialing speakerphone at seven in the morning. Do you realize this is the first summer evening we didn't have to carve out between two subpoenas?

She draws him cleanly down across the mattress, kissing his shoulder once before reaching over to turn the ceramic shade dark.

HANNAH
Six whole days in Arizona with zero glass walls between us. Keep your hands warm along my waist and your breath close against my skin until the desert sun wakes the blinds.

FADE TO BLACK.""",
        "anchors": [
            "beneath the soft hem of her dark cotton shirt.",
            "along the curve of her back and hips.",
        ],
    },

    # 280: RESTRAINED FADE-TO-BLACK (Brooklyn Crown Heights apt, Sat Jul 24, humid July breeze, half-packed Brussels trunk in hall)
    280: {
        "pi_replace": (
            "Turn inside my hands right now, slow down with me completely, and let me hold you all night before August even starts.",
            "Shut the hallway door on that trunk, come sit beside me by the breeze, and let us keep July to ourselves before August starts.",
        ),
        "clean_script": """INT. CROWN HEIGHTS APARTMENT, BEDROOM - NIGHT

Warm July air lifts the pale cotton curtain beside the fire escape. Out in the dim hallway, HANNAH's half-packed Brussels trunk sits latched beside two powered-off phones. Roman nudges the bedroom door softly shut and wraps one steady arm around her waist as she leans back against him.

ROMAN
I hate watching that Brussels trunk fill up in the hallway too, Hannah, and I am not going to sell you a smooth line pretending six weeks across an ocean feels light. September fourth stays inked on both our calendars the exact minute autumn clears, neither of us shrinks an inch, and tonight nobody in Manhattan, Brussels, or Scottsdale owns one single second of this room. Shut the hallway door on that trunk, come sit beside me by the breeze, and let us keep July to ourselves before August starts.

Hannah covers his hands over her ribs, turning slowly in the dim amber glow to rest her forehead against his.

HANNAH
Thank you for admitting you hate that trunk out loud instead of putting on your calm Arizona poker face for my sake, Halek. Three weeks from now we walk into a European hearing building pretending we don't recognize each other's footsteps across marble, and I needed to hear you say it stings before I pack one more blazer.

She lifts her face and kisses him quietly, holding onto his collar for a long, steady moment until both of them exhale together, then draws him down onto the cool linen sheet beside the open window.

HANNAH
No grand speeches about oceans or distance tonight, Roman. Just the Brooklyn summer breeze lifting that curtain, your arm steady around my shoulders, and Sunday morning at Prospect Park waiting before you catch Monday's plane west.

She reaches across the nightstand and clicks the bedside shade off, leaving only soft summer streetglow on the floorboards.

HANNAH
Stay close against me until morning light hits the brick across the avenue, Halek. Six weeks across the water goes faster when we don't waste tonight pretending we're fearless or checking every hour on a watch.

FADE TO BLACK.""",
        "anchors": [
            "as she leans back against him.",
            "onto the cool linen sheet beside the open window.",
        ],
    },

    # 302: SOFT-EROTIC (Brussels Schuman flat, Thu Aug 26, Belgian August rain, distant tram bell on Rue de la Loi)
    302: {
        "pi_replace": (
            "Turn inside my hands right here, slow down with me completely, and let me hold you all night while Belgian rain hits that window.",
            "Shut the casement on Rue de la Loi, come close inside my hands, and let nine silent days finally break open tonight.",
        ),
        "clean_script": """INT. HANNAH'S SCHUMAN FLAT, BRUSSELS - NIGHT

Steady August rain washes tall Belgian casement panes while a distant tram bell chimes softly down Rue de la Loi. Both powered-off phones lie beside brass flat keys on the narrow writing desk. Roman eases HANNAH's rain-damp wool blazer off onto the wooden chair, his palms settling warm against her waist as she leans cleanly into him.

ROMAN
Nine days six blocks apart, one glass press wall in Hearing Room Three, and zero compliance files left between us tonight, Hannah. Tomorrow at nine-forty puts an ocean between us for four more weeks until Brussels closes September twenty-fourth and you fly west. Right now nobody in Zurich, Washington, or Manhattan owns a single breath of this room. Shut the casement on Rue de la Loi, come close inside my hands, and let nine silent days finally break open tonight.

Hannah catches the back of his neck, pulling him down into a fierce, slow kiss that dissolves every rigid inch of the past nine days.

HANNAH
Nine miserable Belgian days walking past your corner hotel pretending you were just a footnote on an EU docket, Halek, so stop counting hours to Zaventem airport and keep your mouth moving right along my jaw. Do you know what it cost sitting behind that press pane this morning listening to you tell an entire room that real closeness requires the risk of hearing no, wishing I could cross that walnut floor and drag you straight out into the rain?

Roman pulls her soft knit clear and drops it beside the blazer; his lips press slow heat along the hollow of her throat and shoulder as her fingers slide beneath his unbuttoned cuffs and trace warm skin down his chest.

HANNAH
Don't rush a single breath tonight, Roman. Listen to Belgian rain on those tall shutters while your hands move steady along my spine and hips, no notebooks on the desk, nothing counterfeit and nothing scripted between two people who actually chose this wide awake.

She guides him back across the narrow European duvet and clicks the small brass reading lamp dark.

HANNAH
Four more weeks in Europe, then Ray hands over his keys and McDowell Road opens. Keep your weight warm against mine until pale Schuman daylight hits the shutters.

FADE TO BLACK.""",
        "anchors": [
            "as she leans cleanly into him.",
            "drag you straight out into the rain?",
        ],
    },

    # 316: RESTRAINED FADE-TO-BLACK (Phoenix bedroom, Wed Sep 29, crisp autumn McDowell night air, homecoming)
    316: {
        "pi_replace": (
            "Stay right here inside my hands, slow down with me completely, and let me hold you all night in plain light.",
            "Leave the suitcase unpacked in the corner, step into my arms, and let us finally take a quiet homecoming night in our own house.",
        ),
        "clean_script": """INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT

Cool late-September desert air slips through the slatted blinds. Inside the open closet, HANNAH's heavy New York winter coat hangs squarely beside Roman's plain charcoal jacket on the wooden rod. Both powered-off phones sit forgotten in the hallway basket. Roman steps beside her near the bed, wrapping both arms calmly around her waist.

ROMAN
Sixty-eight bucks in groceries and fresh limes logged clean at two thousand seven hundred fifty-two dollars, your winter coat is hanging on actual wood beside mine, and neither Manhattan nor Brussels owns a single clock in this house tonight, Hannah. Eleven months since that Las Vegas mahogany bar, zero silver ring, zero glass wall, and nobody flying out at sunrise tomorrow. Leave the suitcase unpacked in the corner, step into my arms, and let us finally take a quiet homecoming night in our own house.

Hannah lets out a warm, low laugh against his collarbone, slipping her hands under his elbows to hold him close.

HANNAH
You balanced sixty-eight dollars of limes and cold seltzer right before hugging me in our own bedroom, Halek, and somehow that dry ledger voice is the exact sound of home now. Look at that closet rod: no hotel wire hangers, no six-a.m. cab waiting downstairs, and no European boarding pass sitting under a paperweight.

She tilts her face up and kisses him slowly, unhurriedly, resting her palm warm against the side of his neck as the desert night settles quiet around the courtyard outside.

HANNAH
Eleven months ago in a neon penthouse you asked me to stay with nothing left to win. Tonight there isn't even a Strip outside the blinds, Ray closes his chapter spotless tomorrow, and twelve plain steel chairs wait on McDowell Road with zero costumes left to shed.

She steps out of her wool socks, draws him gently onto the cool cotton sheets, and turns the ceramic bedside lamp off.

HANNAH
Home at last, Roman. Hold onto me until Arizona sun wakes the kitchen, and tomorrow morning we drink Ray's last Scottsdale roast with zero alarms on the table.

FADE TO BLACK.""",
        "anchors": [
            "calmly around her waist.",
            "boarding pass sitting under a paperweight.",
        ],
    },
}


def main() -> None:
    beats_path = WORLD_DIR / "beats.jsonl"
    ws_path = WORLD_DIR / "world_state.json"

    beats = [json.loads(line) for line in beats_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(beats) == 320, f"Expected 320 beats, got {len(beats)}"
    by_id = {b["beat_id"]: b for b in beats}

    modified_beats: set[int] = set()

    # 1. Apply targeted surgical edits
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

    # 2. Apply full de-templated intimate scene rewrites (preserving inline state_change JSON verbatim!)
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

    # 3. Also scrub any remaining internal metadata mentions of "Dennis Park" or "RAY MENDOZA (49)" in beat_json
    for bid in (33, 45, 51):
        bj_str = json.dumps(by_id[bid]["beat_json"], ensure_ascii=False)
        if bid == 33 and "Dennis Park" in bj_str:
            bj_str = bj_str.replace("Dennis Park", "Dennis Chen")
            by_id[bid]["beat_json"] = json.loads(bj_str)
        if bid == 45:
            if "RAY MENDOZA (49)" in bj_str:
                bj_str = bj_str.replace("RAY MENDOZA (49)", "RAY MENDOZA (62)")
                by_id[bid]["beat_json"] = json.loads(bj_str)
            if "MARCUS HOLLOWAY (36)" in bj_str:
                bj_str = bj_str.replace("MARCUS HOLLOWAY (36)", "MARCUS HOLLOWAY (34)")
                by_id[bid]["beat_json"] = json.loads(bj_str)
        if bid == 51 and "DANTE MORALES (34)" in bj_str:
            bj_str = bj_str.replace("DANTE MORALES (34)", "DANTE MORALES (38)")
            by_id[bid]["beat_json"] = json.loads(bj_str)

    # 4. Recompute clean_script, inline_state_changes, visible_words, total_words_with_notes for every modified beat
    #    and validate strict bounds!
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
        bare_hits = len(re.findall(r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|heels?|palm|neck|back)\b", clean_script, re.I))
        assert bare_hits < 2, f"Beat {bid} bare body part tic >= 2: {bare_hits}"

        wc = len(clean_script.split())
        dr = _estimate_dialogue_ratio(clean_script)
        assert 350 <= wc <= 500, f"Beat {bid} visible_words={wc} out of [350, 500]"
        if bid in INTIMATE_REWRITES:
            assert dr >= 0.80, f"Beat {bid} intimate dialogue_ratio={dr} < 0.80"

        b["clean_script"] = clean_script
        b["inline_state_changes"] = inline_changes
        b["parse_errors"] = []
        b["visible_words"] = wc
        b["total_words_with_notes"] = len(json.dumps(b["beat_json"]).split()) + len((b.get("raw_thinking") or "").split())

    # 5. Global zero-defect check across ALL 320 beats before writing!
    seen_12: dict[str, list[int]] = collections.defaultdict(list)
    meta_forbidden = re.compile(
        r"\b(Beat\s+(?:One|Two|Three|Four|Five|\d+)|Season\s+(?:One|Two|Three|Four|Five|[1-5])|three\s+seasons|four\s+seasons|five\s+seasons)\b",
        re.I,
    )
    for b in beats:
        bid = b["beat_id"]
        for fld in ("player_input", "clean_script"):
            txt = b[fld]
            # Exclude legitimate English verb phrase "beat two sharks" / "beat two-hundred-dollar"
            for m in meta_forbidden.finditer(txt):
                span_ctx = txt[max(0, m.start() - 10) : min(len(txt), m.end() + 25)]
                if re.search(r"beat two(?:\s+sharks|-hundred)", span_ctx, re.I):
                    continue
                raise AssertionError(f"Residual meta-leak in Beat {bid} [{fld}]: {m.group(0)!r} in {span_ctx!r}")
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

    # 6. Write updated beats.jsonl
    with beats_path.open("w", encoding="utf-8") as f:
        for b in beats:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")

    # 7. Clean world_state.json (remove stray em-dashes in arc_summaries and update Valeria/Miriam notes if needed)
    ws_text = ws_path.read_text(encoding="utf-8")
    ws_text = ws_text.replace("\u2014", ", ").replace("\u2013", "-")
    ws_text = ws_text.replace("Dennis Park", "Dennis Chen")
    ws_obj = json.loads(ws_text)
    if "npc_valeria" in (ws_obj.get("entities") or {}):
        st = ws_obj["entities"]["npc_valeria"].get("state") or {}
        if st.get("knowledge_gained") == "traced_vespera_llc_publicly_to_pinecrest_cayman_manager":
            st["knowledge_gained"] = "cross_checked_vespera_cayman_manager_off_shift_alongside_miriam_delaware_paralegal"
    if "npc_miriam_cho" in (ws_obj.get("entities") or {}):
        ws_obj["entities"]["npc_miriam_cho"].setdefault("state", {})["pro_bono_funding"] = (
            "manhattan_consumer_advocacy_clinic_fellowship_and_wilmington_rule_11_fee_awards"
        )
    ws_path.write_text(json.dumps(ws_obj, indent=2, ensure_ascii=False), encoding="utf-8")

    # 8. Reload via RPGStateEngine and regenerate FULL_SCREENPLAY.fountain cleanly
    engine = RPGStateEngine.load_checkpoint(WORLD_DIR)
    fountain_path = WORLD_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert fountain_txt.count("\u2014") == 0, "Em-dash found in FULL_SCREENPLAY.fountain"
    assert fountain_txt.count("\u2013") == 0, "En-dash found in FULL_SCREENPLAY.fountain"
    assert len(re.findall(r"\bPERMA\b", fountain_txt)) == 0, "PERMA found in FULL_SCREENPLAY.fountain"

    print(f"[REPAIR COMPLETE] Updated {len(modified_beats)} beats in beats.jsonl, updated world_state.json, regenerated FULL_SCREENPLAY.fountain")
    print(f"[SCREENPLAY EXPORT] {json.dumps(sp_info)}")


if __name__ == "__main__":
    main()
