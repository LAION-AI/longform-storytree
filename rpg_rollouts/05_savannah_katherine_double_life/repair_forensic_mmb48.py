#!/usr/bin/env python3
"""Deterministic MMB-48 Forensic Surgical Repair Script for World #5
(`05_savannah_katherine_double_life` - Magnolia Vault: The Velvet Alibi, 320 Beats).

Fixes ALL 10 Critical/Moderate forensic audit defects and all clean Minor Notes:
1. Complete removal of ALL diegetic fourth-wall meta-leaks (`Beat X`, `Season Y`,
   `two hundred ... beats`, `Exception One/Two`, `trg_...`) across all 320 beats
   in both `clean_script` / `screenplay_beat.script` and `player_input`.
2. Gabriel's age consistency (`Beat 31`: 140 -> 280 years; `world_state.json`:
   `npc_gabriel.state.age = 280`).
3. Clarisse Bouchard I (1790 founder) vs. Clarisse Bouchard II & Adeline Bouchard
   (1919 co-signers) generational math + earlier Bouchard matriarch 1842 studio
   hinges (`Beats 85, 90, 91, 98, 143, 159, 161, 171, 175, 181, 186`).
4. Harriet Hollis & Commissioner Eleanor Rutledge immortality continuity
   (`Beats 261, 271, 274, 277, 278, 293, 297, 298, 307`): Charleston municipal
   paperwork uses "Lifetime-Advocate Sunset Clause" / "Zero Non-Voting Founder
   Presence in Deliberative Executive Session", Charleston stays off the 1712
   eyewitness oath segments, and Kral & Barta's March 20 ambush targets leaking
   1919/1986/2027 photographs straight to the American press to trigger a
   municipal exposure scandal.
5. Season 1 mortal compulsion honesty (`Beats 51, 128, 148, 176, 187, 192, 239,
   242, 251, 256, 269, 272, 279, 280, 288, 306, 312, 320`): accurately honors
   every citizen freed in November and zero innocent mortals compelled since.
6. Beat-number-to-calendar-days math (`Beats 306, 312, 320`): exact real elapsed
   calendar span (Nov 6, 2026 to Apr 3, 2027 = 148 days, ~4.5 to 5 months).
7. Full rewrite of ALL 23 copy-paste intimate beats (`132, 138, 151, 158, 164,
   172, 179, 191, 197, 205, 213, 222, 226, 237, 245, 255, 263, 270, 276, 284,
   292, 303, 319`) — 12 soft-erotic / 11 restrained HBO fade-to-black, unique
   location-specific imagery, zero cloned phrases, zero repeated 12-grams — plus
   sub-slugline variation on `Beats 308, 310`.
8. M2 omniscience antagonist callouts (`Beats 170, 220, 234, 250, 268`) replaced
   with plausible real-time courtroom deductions.
9. Camille studio escrow math (`Beats 171, 186, 189`): `$168,200` parish registry
   escrow + `$76,800` unlawfully collected tax-lien refund = `$245,000` exact,
   and `$175,000` clarified as the contested balance above the `$245,000` tender.
10. Timezone, elapsed-time & minor fixes (`Beats 42, 51, 76, 78, 85, 90, 99, 100,
    105, 109, 123, 186, 270, 274`): CET-EST 6-hour offset, Beat 123 (22h45m),
    Beat 270 (12h01m), Frau Ingrid Steiner kinship, backward date slips, and
    re-mating the sapphire brooch and bronze counter-seal onto the silver key.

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
    if new in text:
        return text
    if old in text:
        return text.replace(old, new)
    raise ValueError(f"[{label}] Expected target substring not found:\n  {old!r}")


def split_preserving_state_changes(script: str) -> list[tuple[bool, str]]:
    """Split script into alternating (is_json_block, chunk) pairs so scrubbing
    NEVER mutates a single byte inside inline `{"state_change": ...}` JSON."""
    parts: list[tuple[bool, str]] = []
    i = 0
    n = len(script)
    last = 0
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
        if idx > last:
            parts.append((False, script[last:idx]))
        parts.append((True, script[idx : end + 1]))
        last = end + 1
        i = end + 1
    if last < n:
        parts.append((False, script[last:]))
    return parts


def extract_state_change_blocks(script: str) -> list[str]:
    return [chunk for is_json, chunk in split_preserving_state_changes(script) if is_json]


def attach_state_changes(clean_lines_script: str, blocks: list[str], anchors: list[str], label: str) -> str:
    if len(blocks) != len(anchors):
        raise ValueError(f"[{label}] Expected {len(blocks)} anchors for state_change blocks, got {len(anchors)}")
    out = clean_lines_script
    for block, anchor in zip(blocks, anchors):
        if anchor not in out:
            raise ValueError(f"[{label}] Anchor not found in rewritten script: {anchor!r}")
        out = out.replace(anchor, f"{anchor} {block}", 1)
    return out


# ---------------------------------------------------------------------------
# Global diegetic meta-leak scrubber (applied to prose outside JSON blocks)
# ---------------------------------------------------------------------------
def scrub_prose_meta_leaks(text: str, is_player_input: bool = False) -> str:
    s = text

    # 1. Beat X / Beat Word references (ordered longest/most-specific first)
    replacements: list[tuple[str, str]] = [
        # Combined Season + Beat
        ("Season One Beat Twenty-Three Austrian customs bar", "Tybee Island Austrian customs bar"),
        ("Beat One-Sixty-Three oath stays iron even in Season Five", "Garden District open-cards oath stays iron through winter"),
        # Possessives and specific prop/scar phrases
        ("Beat 1's closed silver pocket watch", "Gabriel's closed silver pocket watch"),
        ("Beat 1's silver pocket watch", "Gabriel's silver pocket watch"),
        ("Beat 1's silver watch", "Gabriel's silver pocket watch"),
        ("Beat 1's gleaming sapphire brooch", "Helena's gleaming sapphire brooch"),
        ("Beat 1's sapphire brooch", "Helena's heirloom sapphire brooch"),
        ("Beat One's sapphire brooch", "Helena's heirloom sapphire brooch"),
        ("Beat One's sapphire clasp", "the heirloom sapphire brooch clasp"),
        ("Beat 1 closed silver pocket watch", "familiar closed silver pocket watch"),
        ("Beat 1 silver pocket watch", "familiar silver pocket watch"),
        ("Beat 1 silver watch", "familiar silver pocket watch"),
        ("Beat 1 pocket watch", "familiar pocket watch"),
        ("Beat 1 watch", "silver pocket watch"),
        ("Beat 1 sapphire brooch", "heirloom family sapphire brooch"),
        ("Beat One sapphire brooch", "heirloom family sapphire brooch"),
        ("where Beat One began", "where our November reckoning began"),
        ("Friday night in Beat One began", "that first November Friday began"),
        ("in Beat One", "that first November night"),
        ("where Beat 3 began", "where our November truce began"),
        ("Beat 7 unburned 1919 New Orleans letter", "unburned October 1919 New Orleans letter"),
        ("Beat twelve's notary line", "that 1790 notary line"),
        ("wax seal from Beat twelve", "wax seal from the Bull Street deed"),
        ("Beat Twenty-Three Austrian customs bar", "Tybee Austrian customs bar"),
        ("Beat Twenty-Three Austrian bar", "Tybee Austrian customs bar"),
        ("Beat 23 Austrian customs bar", "Tybee Austrian customs bar"),
        ("Beat 23 vacated Austrian customs decree", "vacated Tybee Austrian customs decree"),
        ("Beat Fifty-Nine scarred left palm", "Tybee-scarred left palm"),
        ("Beat 59 scarred left palm", "Tybee-scarred left palm"),
        ("Beat 59 scarred left hand", "Tybee-scarred left hand"),
        ("Beat 59 scarred hand", "Tybee-scarred hand"),
        ("Beat 59 scarred palm", "Tybee-scarred palm"),
        ("Beat 59 silver palm", "Tybee silver-scarred palm"),
        ("Beat 59 scarred collar line", "Tybee silver collar line"),
        ("Beat 59 silver rib line", "Tybee silver rib line"),
        ("Beat 59 silver rib scar", "Tybee silver rib scar"),
        ("Beat 59 left-palm scar", "Tybee left-palm scar"),
        ("Beat 59 left-palm", "Tybee left-palm"),
        ("matching Beat 59, Beat 119, and pale-pink Beat 182 scars", "matching Tybee, Vienna, and pale-pink Bayou scars"),
        ("matching Beat 59 and Beat 119 silver scars", "matching Tybee and Vienna silver scars"),
        ("Beat 59 and Beat 119 silver scars", "Tybee and Vienna silver scars"),
        ("Beat 59, Beat 119, and newly healed Bayou St. John scars", "Tybee, Vienna, and newly healed Bayou St. John scars"),
        ("our Beat 61 promise", "our November Tybee promise"),
        ("Beat 64's permanently bolted brass threshold sill", "the permanently bolted brass threshold sill"),
        ("Beat 64's permanently bolted brass threshold", "the permanently bolted brass threshold"),
        ("Beat 64's bolted brass threshold sill", "the bolted brass threshold sill"),
        ("Beat 64's bolted brass threshold screws", "the bolted brass threshold screws"),
        ("Beat 64's bolted brass sill", "the bolted brass sill"),
        ("Beat 64's bolted brass screws", "the bolted brass threshold screws"),
        ("Beat Sixty-Four's bolted brass sill", "our bolted brass threshold sill"),
        ("Beat Sixty-Four's brass sill", "our bolted brass threshold sill"),
        ("Beat Ninety-Six German-silver dividers", "polished German-silver dividers"),
        ("Beat 96 German-silver pocket dividers", "polished German-silver pocket dividers"),
        ("Beat 96 German-silver dividers", "polished German-silver dividers"),
        ("Beat 105's notarized 419-HB", "Sunday's notarized 419-HB"),
        ("Savannah's Beat 115 reciprocal parity clause", "Savannah's Vienna reciprocal parity clause"),
        ("Beat One-Nineteen left ribs", "Vienna-knitted left ribs"),
        ("Beat One-Nineteen rib scar", "Vienna rib scar"),
        ("Beat 119 left-rib scar", "Vienna left-rib scar"),
        ("Beat 119 left-rib", "Vienna left-rib"),
        ("Beat 119 silver-pin scar", "Vienna silver-pin scar"),
        ("Beat 119 silver ridge", "Vienna silver ridge"),
        ("Beat One-Twenty Two-Year Geneva Enforcement Censure", "Vienna Two-Year Geneva Enforcement Censure"),
        ("Beat One-Twenty Two-Year Enforcement Censure", "Vienna Two-Year Enforcement Censure"),
        ("Beat One-Twenty Two-Year Censure", "Vienna Two-Year Censure"),
        ("Beat One-Twenty two-year censure", "Vienna two-year censure"),
        ("Beat One-Twenty Geneva censure", "Geneva two-year censure"),
        ("Beat One-Twenty Vienna censure", "Vienna two-year censure"),
        ("Beat One-Twenty Enforcement Censure", "Vienna Enforcement Censure"),
        ("Beat One-Twenty censure", "Vienna two-year censure"),
        ("Beat One-Twenty lapel", "un-signeted charcoal lapel"),
        ("Beat One-Twenty wrist", "un-signeted wrist"),
        ("Beat One-Twenty ink", "Vienna censure ink"),
        ("Beat 120 Vienna censure", "Vienna two-year censure"),
        ("Beat 120 censure decree", "Vienna censure decree"),
        ("Beat 120 manuscript", "Vienna censure manuscript"),
        ("Beat 120 censure", "Vienna two-year censure"),
        ("Beat 120 lapel", "plain charcoal lapel"),
        ("Beat 120 sleeve", "plain charcoal sleeve"),
        ("Beat One-Twenty-One gray Viennese notebook", "hand-stitched gray Viennese notebook"),
        ("Beat 121 hand-stitched gray Viennese notebook", "hand-stitched gray Viennese notebook"),
        ("Beat 121 gray Viennese notebook", "hand-stitched gray Viennese notebook"),
        ("free since Savannah Beat 155", "free since Savannah's December hearing"),
        ("Beat One-Sixty-Three oath", "Garden District open-cards oath"),
        ("Beat One-Sixty-Three", "our Garden District open-cards oath"),
        ("Beat 163's open-cards oath", "our Garden District open-cards oath"),
        ("Beat 163 open-cards oath", "Garden District open-cards oath"),
        ("pale-pink Beat 182 right-forearm scars", "pale-pink Bayou right-forearm scars"),
        ("pale-pink Beat 182 right-forearm scar", "pale-pink Bayou right-forearm scar"),
        ("pale-pink Beat 182 forearm scar", "pale-pink Bayou forearm scar"),
        ("Beat 182 forearm scar", "Bayou forearm scar"),
        ("Geneva's Beat 187 censure", "Geneva's December censure"),
        # Season references
        ("Season One's Austrian customs bar", "the Tybee Austrian customs bar"),
        ("Season One's Arthur Pendelton and Owen Gallagher's", "Savannah attorneys Arthur Pendelton and Owen Gallagher's"),
        ("Season One's 1986 Charleston maritime fire dossier", "the 1986 Charleston maritime fire dossier"),
        ("Season One's Hradcany remand custody treaty", "the Hradcany remand custody treaty"),
        ("Season One attorney Arthur Pendelton", "Savannah attorney Arthur Pendelton"),
        ("Season One Tybee blood-surety", "November Tybee blood-surety"),
        ("Season One Tybee impeachment scroll", "November Tybee impeachment scroll"),
        ("Season One Tybee judgment", "November Tybee judgment"),
        ("Season One 1790 Sanctuary Patent", "ratified 1790 Sanctuary Patent"),
        ("Season Three's Midpoint locks into place", "December's full stakes lock irrevocably into place"),
        ("stakes of Season Three lock irrevocably", "stakes of December's Gulf struggle lock irrevocably"),
        ("Season Three just dropped its full anvil", "December just dropped its full anvil"),
        ("Season Four's first headache", "January's first headache"),
        ("both Season Four folders", "both sealed January folders"),
        ("Season 4 Finale gavel", "Geneva High Seat final gavel"),
        ("all six Season 4 compacts", "all six North Sea and Atlantic compacts"),
        ("Season Five tests the permanence of everything you built across four seasons", "this final winter tests the permanence of everything you built since November"),
        ("Both Season Five folders", "Both sealed Prague and Succession folders"),
        ("two sealed Season Five Prague and Succession folios", "two sealed Prague and Succession folios"),
        ("two sealed Season Five folios", "two sealed Prague and Succession folios"),
        ("two Season Five folios", "two sealed Prague and Succession folios"),
        ("three active Season Five seals", "three active Prague and Bi-River seals"),
        ("Season Five just found its true road home", "Savannah just found its true road home"),
        ("Three seasons ago, Katarina", "Seven weeks ago, Katarina"),
        ("Four seasons ago I would not", "Two months ago I would not"),
        ("across four seasons instead", "since November instead"),
        ("across four seasons", "since our November vow"),
        ("across five seasons", "across these five months"),
        # Exception One / Exception Two (specific idioms first, then general fallback)
        ("1790 Article Twelve Exception Two", "1790 Article Twelve Sanctuary Clause"),
        ("Exception Two Breach-of-Sanctuary Probation", "Breach-of-Sanctuary Probation"),
        ("Exception Two Breach-of-Sanctuary scrutiny", "Breach-of-Sanctuary scrutiny"),
        ("Exception Two of Clarisse Bouchard's 1790 Bond", "the Breach Clause of Clarisse Bouchard's 1790 Bond"),
        ("Exception Two of Savannah's Reciprocity Veto", "the Enforcement Clause of Savannah's Reciprocity Veto"),
        ("Exception Two's parliamentary floor standing", "Savannah's reciprocal parliamentary floor standing"),
        ("Vladislav Compact Exception One", "Vladislav Compact Integrity Clause"),
        ("Sternberg's Exception One", "Sternberg's Sanctuary Seal"),
        ("Sternberg's precious Exception One", "Sternberg's precious Sanctuary Seal"),
        ("Alois Gruber's Exception One", "Alois Gruber's default forfeiture clause"),
        ("Under Exception Two of our Ten-Day Compact", "Under the Default Clause of our Ten-Day Compact"),
        ("regency under Exception Two", "regency under the Default Sunset Clause"),
        ("entered as Exception One", "entered as the Default Safeguard Clause"),
        ("tripping Exception One dead on the beat", "tripping the statutory override dead on the stroke"),
        ("tripping Exception One", "tripping the statutory override"),
        ("trip Exception One", "trip the statutory override"),
        ("spring Exception One together", "spring the charter override together"),
        ("loaded Exception One", "loaded the charter override seals"),
        ("Exception One fails on open record", "Gruber's forfeiture clause fails on open record"),
        ("both Exception One seals", "both charter override seals"),
        ("Exception One seals", "charter override seals"),
        ("Exception One", "the charter override"),
        ("right now! Exception Two!", "right now! Release the echo!"),
        ("Exception Two!", "Release the echo!"),
        ("cream Exception Two card", "cream release-phrase card"),
        ("our Exception Two release phrase", "our statutory release phrase"),
        ("the Exception Two release phrase", "the statutory release phrase"),
        ("speak Exception Two aloud", "speak the release phrase aloud"),
        ("gave Helena Exception Two on paper", "gave Helena the written release phrase on paper"),
        ("Every syllable of Exception Two", "Every syllable of the release phrase"),
        ("Exception Two sits dry in my glove", "the written release phrase sits dry in my glove"),
        ("Exception Two is sitting right here dry", "the written release phrase is sitting right here dry"),
        ("under Exception Two the instant", "under our off-switch clause the instant"),
        ("under Exception Two", "under the charter release clause"),
        ("Exception Two binds Savannah", "the reciprocal clause binds Savannah"),
        ("Exception Two", "the release clause"),
        # Charleston municipal paperwork wording consistency
        ("Immortal Advisory Sunset Clause", "Lifetime-Advocate Sunset Clause"),
    ]
    for old, new in replacements:
        if old in s:
            s = s.replace(old, new)

    # Clean up raw internal trigger IDs (`trg_...`) in player_input only
    if is_player_input and "trg_" in s:
        s = re.sub(r"\bplant\s+trg_[a-z0-9_]+\b", "plant a strict conditional compulsion", s)
        s = re.sub(r"\bco-enter(?:ing)?\s+(?:our\s+fifteen-day\s+)?trg_[a-z0-9_]+\b", lambda m: ("co-entering" if "ing" in m.group(0) else "co-enter") + " our binding charter compact", s)
        s = re.sub(r"\bco-sign\s+trg_[a-z0-9_]+\b", "co-sign the Vienna Eighth-Peer Proxy Bond", s)
        s = re.sub(r"\bretires\s+trg_[a-z0-9_]+\s+cleanly\s+to\s+expired\b", "retires the binding compact cleanly as satisfied", s)
        s = re.sub(r"\bretire\s+trg_[a-z0-9_]+\s+cleanly\s+to\s+expired\b", "retire the binding compact cleanly as satisfied", s)
        s = re.sub(r"\bdissolving\s+trg_[a-z0-9_]+\s+to\s+zero\b", "dissolving the compulsion cleanly to zero", s)
        s = re.sub(r"\bunder\s+trg_[a-z0-9_]+\b", "under the reciprocal discovery compact", s)
        s = re.sub(r"\bAs\s+trg_[a-z0-9_]+\s+fires\s+live\b", "As the conditional compulsion fires live", s)
        s = re.sub(r"\bletting\s+trg_[a-z0-9_]+\s+fire\s+live\b", "letting the conditional compulsion fire live", s)
        s = re.sub(r"\btrg_[a-z0-9_]+\b", "the active charter compact", s)

    # Fix any accidental double articles/adjectives introduced by scrubbing
    s = s.replace("our our ", "our ")
    s = s.replace("the the ", "the ")
    s = s.replace("my our ", "our ")
    s = s.replace("polished polished ", "polished ")
    s = s.replace("ratified ratified ", "ratified ")
    s = s.replace("Vienna Vienna ", "Vienna ")
    s = s.replace("Tybee Tybee ", "Tybee ")
    s = s.replace("pale-pink pale-pink ", "pale-pink ")
    s = s.replace("hand-stitched hand-stitched ", "hand-stitched ")
    s = s.replace("her Helena's ", "Helena's ")
    s = s.replace("his Gabriel's ", "Gabriel's ")
    return s


def scrub_script_preserving_json(raw_script: str) -> str:
    parts = split_preserving_state_changes(raw_script)
    out: list[str] = []
    for is_json, chunk in parts:
        if is_json:
            out.append(chunk)
        else:
            out.append(scrub_prose_meta_leaks(chunk, is_player_input=False))
    return "".join(out)


# ---------------------------------------------------------------------------
# Targeted surgical replacements (applied BEFORE global meta-scrubber so exact
# verbatim anchors match cleanly; then global meta-scrubber finishes the sweep)
# ---------------------------------------------------------------------------
TARGETED_EDITS: dict[int, dict[str, list[tuple[str, str]]]] = {
    # Defect 2: Gabriel age 140 -> 280
    31: {
        "sc": [
            (
                "A modest reminder of the difference between one hundred forty years and four hundred fifty, Gabriel.",
                "A modest reminder of the difference between two hundred eighty years and four hundred fifty, Gabriel.",
            ),
        ],
    },
    # Minor Note: Emmett Hollis 1986 age wording
    42: {
        "sc": [
            (
                "I still remember what your 1986 Charleston fire cost my uncle's dockside brokerage,",
                "I grew up paying for what your 1986 Charleston fire cost my uncle's dockside brokerage,",
            ),
        ],
    },
    # Minor Note: Nadia Kowalski honesty in Beat 51
    51: {
        "sc": [
            (
                "You burned your last escape kit, freed every mortal in Savannah, and stood motionless behind chalk",
                "You burned your last escape kit, freed every Savannah neighbor in Marcel's circle while Novak's fall broke Nadia's barge lock, and stood motionless behind chalk",
            ),
        ],
    },
    # Defect 10: Beat 76 twelve days ago -> nearly three weeks ago
    76: {
        "sc": [
            (
                "Celeste did not come to Savannah twelve days ago merely to hunt you;",
                "Celeste did not come to Savannah nearly three weeks ago merely to hunt you;",
            ),
        ],
    },
    # Defect 10: Beat 78 twelve nights ago -> nearly three weeks ago
    78: {
        "sc": [
            (
                "So twelve nights ago, when you slid that crimson card under my Bull Street door",
                "So nearly three weeks ago, when you slid that crimson card under my Bull Street door",
            ),
        ],
    },
    # Defect 3 + 10: Beat 85 Clarisse ancestor/descendant + date slips
    85: {
        "sc": [
            (
                "Twelve days ago on Forsyth balcony you wore my pin to hide behind my face",
                "Nearly three weeks ago on Forsyth balcony you wore my pin to hide behind my face",
            ),
            (
                "Do not try putting on my grandmother's Eighth-Peer chair now",
                "Do not try putting on my ancestor's Eighth-Peer chair now",
            ),
            (
                "Clarisse Bouchard did not sign equal sovereign standing beside Vienna's Seven Houses so her granddaughter could hide behind shutters",
                "Clarisse Bouchard did not sign equal sovereign standing beside Vienna's Seven Houses so her descendant could hide behind shutters",
            ),
            (
                "Twelve nights ago over morning coffee we agreed to fight straight across the table",
                "Two weeks ago over morning coffee we agreed to fight straight across the table",
            ),
        ],
    },
    # Defect 3 + 10: Beat 90 fifteen nights ago + descendant
    90: {
        "sc": [
            (
                "I promised twelve nights ago I would never slam a door and walk out on you again, Katarina,",
                "I promised fifteen nights ago I would never slam a door and walk out on you again, Katarina,",
            ),
            (
                "Clarisse Bouchard left her seat to a living granddaughter with backbone,",
                "Clarisse Bouchard left her seat to a living descendant with backbone,",
            ),
        ],
    },
    # Defect 3: Beat 91 granddaughter -> descendant
    91: {
        "sc": [
            (
                "Clarisse Bouchard did not carve an Eighth Sovereign Seat out of Haus Bruckner so her granddaughter could sit wrapped in tissue paper",
                "Clarisse Bouchard did not carve an Eighth Sovereign Seat out of Haus Bruckner so her descendant could sit wrapped in tissue paper",
            ),
        ],
    },
    # Defect 3: Beat 98 grandmother -> ancestor
    98: {
        "sc": [
            (
                "Fair enough, Fraulein Bouchard; your grandmother spoke just as bluntly in 1790.",
                "Fair enough, Fraulein Bouchard; your ancestor Clarisse spoke just as bluntly in 1790.",
            ),
        ],
    },
    # Defect 10: Beat 99 CET-EST 6-hour offset (1:30 PM Vienna = 7:30 AM Savannah)
    99: {
        "pi": [
            ("Savannah's 8:30 AM Saturday chambers", "Savannah's 7:30 AM Saturday chambers"),
        ],
    },
    # Defect 10: Beat 100 last month -> earlier this month
    100: {
        "sc": [
            (
                "even without the forged Vienna passport you so dramatically burned on Savannah oak last month.",
                "even without the forged Vienna passport you so dramatically burned on Savannah oak earlier this month.",
            ),
        ],
    },
    # Defect 10: Beat 105 CET-EST 6-hour offset (5:45 PM Vienna = 11:45 AM Savannah)
    105: {
        "pi": [
            ("5:45 PM Vienna time (12:45 PM Savannah time)", "5:45 PM Vienna time (11:45 AM Savannah time)"),
        ],
        "sc": [
            ("Effective twelve-forty-five Savannah time,", "Effective eleven-forty-five Savannah time,"),
        ],
    },
    # Defect 10: Beat 109 CET-EST 6-hour offset (10:30 PM Vienna = 4:30 PM Savannah)
    109: {
        "pi": [
            ("(5:30 PM Savannah dusk)", "(4:30 PM Savannah dusk)"),
        ],
    },
    # Defect 10: Beat 123 true elapsed time (Dec 3 16:45 CET to Dec 4 09:30 EST = 22h45m)
    123: {
        "pi": [
            (
                "Advancing twenty-one hours and forty-five minutes across our overnight transatlantic flight",
                "Advancing twenty-two hours and forty-five minutes across our overnight transatlantic flight",
            ),
        ],
    },
    # Defect 5: Beat 128 Season 1 compulsion honesty
    128: {
        "sc": [
            (
                "and not a single neighbor inside that parlor had their mind bent to keep us safe.",
                "every neighbor you freed back in November sits inside that parlor wholly by choice, and not one citizen has had their mind bent since.",
            ),
        ],
    },
    # Defect 3: Beat 143 Clarisse Bouchard II & Adeline Bouchard clarification
    143: {
        "sc": [
            (
                "signed jointly by Clarisse Bouchard's younger sister's line, Adeline Bouchard of Orleans Parish:",
                "signed jointly by Clarisse Bouchard the Second of Savannah and her younger sister Adeline Bouchard of Orleans Parish, great-granddaughters of the 1790 founder:",
            ),
        ],
    },
    # Defect 5: Beat 148 honesty
    148: {
        "sc": [
            (
                "you take my Sworn Proxy and our Beat 61 promise: zero innocent mortals touched, zero velvet masks.",
                "you take my Sworn Proxy and our November vow: zero innocent mortals touched from that day forward, zero velvet masks.",
            ),
        ],
    },
    # Defect 3: Beat 159 Clarisse Bouchard II + family 1842 threshold
    159: {
        "sc": [
            (
                "Welcome inside Adeline's 1842 threshold, Katarina Petrova and Monsieur Gabriel;",
                "Welcome inside our family's 1842 threshold, Katarina Petrova and Monsieur Gabriel;",
            ),
            (
                "Read Adeline's October 1919 diary entry beside that gold clasp: 'Clarisse foresaw the Austrian woman",
                "Read Adeline's October 1919 diary entry beside that gold clasp: 'My elder sister Clarisse the Second, namesake of our 1790 founder, foresaw the Austrian woman",
            ),
            (
                "Clarisse did NOT curse you in 1919;",
                "Clarisse the Second did NOT curse you in 1919;",
            ),
        ],
    },
    # Defect 3: Beat 161 1842 hinges forged by earlier Bouchard matriarch, not Adeline
    161: {
        "sc": [
            (
                "My great-grandmother forged these iron hinges in eighteen forty-two, my father kept our parish records dry",
                "My Bouchard ancestors forged these iron hinges in eighteen forty-two, my father kept our parish records dry",
            ),
            (
                "Clarisse's temper certainly survived in Louisiana.",
                "the Bouchard temper certainly survived in Louisiana.",
            ),
        ],
    },
    # Defect 8: Beat 170 Delacroix M2 omniscience fix
    170: {
        "sc": [
            (
                "Surgical little bayou visit you paid my syndic last night, Katarina Petrova!",
                "I know a compulsion echo the second my own syndic recites his motto against his bond, Katarina Petrova!",
            ),
        ],
    },
    # Defect 3 & 9: Beat 171 workshop ancestor + $175,000 balance above $245,000 tender
    171: {
        "sc": [
            (
                "my great-grandmother's workshop stays in Bouchard hands!",
                "my family's 1842 workshop stays in Bouchard hands!",
            ),
            (
                "over our contested one-hundred-seventy-five-thousand-dollar Antwerp penalty balance:",
                "over our contested one-hundred-seventy-five-thousand-dollar Antwerp penalty balance above your two-hundred-forty-five-thousand tender:",
            ),
        ],
    },
    # Defect 3: Beat 175 Clarisse Bouchard II
    175: {
        "sc": [
            (
                "co-signed in wet ink by Clarisse Bouchard of Savannah, Adeline Bouchard of New Orleans, AND Madame Celeste de Montclair of Paris!'",
                "co-signed in wet ink by Clarisse Bouchard the Second of Savannah, her younger sister Adeline Bouchard of New Orleans, AND Madame Celeste de Montclair of Paris!'",
            ),
            (
                "Clarisse and Adeline kept my 1919 Paris counter-signature dry",
                "Clarisse the Second and Adeline kept my 1919 Paris counter-signature dry",
            ),
        ],
    },
    # Defect 3: Beat 181 Clarisse II
    181: {
        "sc": [
            (
                "signed in wet ink by Clarisse, Adeline, Celeste, AND Henri Delacroix's own 1919 notary ancestor!",
                "signed in wet ink by Clarisse the Second, Adeline, Celeste, AND Henri Delacroix's own 1919 notary ancestor!",
            ),
        ],
    },
    # Defect 3, 9, 10: Beat 186 Clarisse II + $76,800 refund + $168,200 escrow = $245,000 + re-mating brooch & bronze seal
    186: {
        "pi": [
            (
                "Watching them lay the fused silver Gulf Sanctuary Key, mated with Beat One's sapphire brooch and Adeline's bronze counter-seal, cleanly beside the dry lead cylinder,",
                "Watching them snap Helena's sapphire brooch and Adeline's bronze counter-seal cleanly back onto the silver Gulf Sanctuary Key sleeve and lay the fused key beside the dry lead cylinder,",
            ),
        ],
        "sc": [
            (
                "Sovereign Eighth Peer Helena and Dr. Camille Bouchard-Dupre place the fused silver Gulf Sanctuary Key flush beside the dry lead tube",
                "Sovereign Eighth Peer Helena unpins her sapphire brooch and snaps it briskly beside Camille's bronze counter-seal onto the silver key sleeve, placing the fused Gulf Sanctuary Key flush beside the dry lead tube",
            ),
            (
                "bearing four genuine signatures: Clarisse Bouchard of Savannah, Adeline Bouchard of New Orleans, Madame Celeste de Montclair of Paris, AND Auguste Delacroix, Notary Ancestor of Henri Delacroix!",
                "bearing four genuine signatures: Clarisse Bouchard the Second of Savannah, her younger sister Adeline Bouchard of New Orleans, Madame Celeste de Montclair of Paris, AND Auguste Delacroix, Notary Ancestor of Henri Delacroix!",
            ),
            (
                "Orleans Parish releases Camille Bouchard-Dupre's one hundred sixty-eight thousand two hundred dollar contested registry escrow in full today, returning every cent of Savannah's solidarity cash cleanly, and charters her unencumbered 1842 Garden District studio in perpetuity as the Gulf Sanctuary Annex!",
                "Because this 1919 Mutual Wharf Release retroactively voids the underlying wharf lien, Scheldt-Gulf Antwerp is ordered to refund its unlawfully collected seventy-six thousand eight hundred dollar tax-lien payout today alongside Orleans Parish releasing Camille's one hundred sixty-eight thousand two hundred dollar registry escrow, returning the full two hundred forty-five thousand dollars intact so every cent of Savannah's solidarity cash goes home, and chartering her unencumbered 1842 studio in perpetuity as the Gulf Sanctuary Annex!",
            ),
        ],
    },
    # Defect 9: Beat 189 reinforce $76,800 refund + $168,200 escrow
    189: {
        "sc": [
            (
                "Crisp Georgia sun warms stacked shipping ledgers, spiced cider mugs, and fresh blue-ink Orleans Parish escrow receipts.",
                "Crisp Georgia sun warms stacked shipping ledgers, spiced cider mugs, and both Orleans Parish's registry release and Antwerp's court-ordered seventy-six-thousand-eight-hundred-dollar lien refund receipts.",
            ),
        ],
    },
    # Defect 5: Beat 192 Season 1 compulsion honesty
    192: {
        "sc": [
            (
                "and not one neighbor laughing inside that room had their mind touched to keep us safe.",
                "and every neighbor laughing inside that room was freed back in November and sits here wholly by choice, with not one innocent citizen touched across Savannah or New Orleans since.",
            ),
        ],
    },
    # Defect 8: Beat 220 M2 omniscience (Van Dijk)
    220: {
        "sc": [
            (
                "Surgical Friday dusk on Delfshaven quay, Katarina Petrova, just like King Street Wharf!",
                "I recognize a compulsion echo the instant a keeper turns against his own register, Katarina Petrova!",
            ),
        ],
    },
    # Defect 8: Beat 234 M2 omniscience (Gruber)
    234: {
        "sc": [
            (
                "Exquisite Flemish dusk work on Berth Seven Quay, Katarina Petrova, matching Rotterdam down to the tempo.",
                "An unmistakable compulsion echo on the vault floor, Katarina Petrova, matching Rotterdam's exact tempo.",
            ),
        ],
    },
    # Defect 5: Beat 240 & 242 Season 1 honesty
    240: {
        "sc": [
            (
                "without bending one innocent mind across four seasons,",
                "without bending a single innocent mind since our November vow,",
            ),
        ],
    },
    242: {
        "sc": [
            (
                "Zero innocent mortals touched anywhere across four seasons.",
                "Not a single innocent mortal touched across every trial since our November vow.",
            ),
        ],
    },
    # Defect 8: Beat 250 M2 omniscience (Gruber)
    250: {
        "sc": [
            (
                "Surgical dusk work on Old Mint Wharf, Katarina Petrova!",
                "I know a compulsion echo the moment an assayer turns on his own guild bench, Katarina Petrova!",
            ),
        ],
    },
    # Defect 5: Beat 256 Season 1 honesty + beat-count removal
    256: {
        "sc": [
            (
                "and across two hundred and fifty-six beats not one innocent mortal paid for our survival with their free will.",
                "every Savannah citizen freed back in November stands untouched, and across every trial since not one innocent mortal paid for our survival with their free will.",
            ),
        ],
    },
    # Defect 4: Beat 261 Charleston paperwork keeps European immortal terminology off municipal charter
    261: {
        "sc": [
            (
                "tapping Katarina's handwritten Immortal Advisory Sunset Clause with sharp Lowcountry spectacles.",
                "tapping Katarina's handwritten Lifetime-Advocate Sunset Clause with sharp Lowcountry spectacles.",
            ),
        ],
    },
    # Defect 8: Beat 268 M2 omniscience (Havlicek)
    268: {
        "sc": [
            (
                "Surgical dusk work on Factors Walk Wharf, Katarina Petrova, matching Geneva down to the cadence!",
                "I recognize a compulsion echo the instant an archivist recites an old motto against her own seal, Katarina Petrova!",
            ),
        ],
    },
    # Defect 4: Beat 271 Charleston municipal wording + Charleston feed disconnects before European 1712/5-century talk
    271: {
        "pi": [
            (
                "Binding Immortal Advisory Sunset & Zero-Veto Covenant",
                "Binding Lifetime-Advocate Sunset & Zero-Veto Covenant",
            ),
        ],
        "sc": [
            (
                "Binding Immortal Advisory Sunset & Zero-Veto Covenant",
                "Binding Lifetime-Advocate Sunset & Zero-Veto Covenant",
            ),
            (
                "HARRIET (V.O.)\nLogged from East Bay Street strictly for honest coastal bookkeeping, Assessor Lindholm! Still square on the books, Miss Petrova, not friends.\n\nOn Vienna's split panel,",
                "HARRIET (V.O.)\nLogged from East Bay Street strictly for honest coastal bookkeeping, Assessor Lindholm! Still square on the books, Miss Petrova, not friends. Signing off our municipal port link now; send the countersigned receipts to Commissioner Rutledge.\n\nCharleston's Harbor Exchange feed clicks cleanly offline before Vienna's diplomatic panel opens. On Vienna's split panel,",
            ),
        ],
    },
    # Defect 5: Beat 272 Season 1 honesty + beat count + Season Five removal
    272: {
        "sc": [
            (
                "and the freshly signed Immortal Advisory Sunset Clause.",
                "and the freshly signed Lifetime-Advocate Sunset Clause.",
            ),
            (
                "Klara Dvorakova walked out clear-headed with zero innocent mortals touched across two hundred seventy-two beats, and you just signed away permanent immortal veto power",
                "Klara Dvorakova walked out clear-headed, every citizen freed back in November stands untouched across every trial since, and you just signed away permanent advocate veto power",
            ),
        ],
    },
    # Defect 4 & 10: Beat 274 Charleston municipal wording + Frau Ingrid Steiner (not Aunt Ingrid)
    274: {
        "sc": [
            (
                "Amendment One: Zero Immortal Presence in Deliberative Executive Session.",
                "Amendment One: Zero Non-Voting Founder Presence in Deliberative Executive Session.",
            ),
            (
                "your Aunt Ingrid's seven-year rotation plus my two amendments",
                "Frau Ingrid Steiner's seven-year rotation plus my two amendments",
            ),
        ],
    },
    # Defect 4: Beat 277 keep Charleston municipal copy free of "immortal" while Harriet & Eleanor sit at the table
    277: {
        "sc": [
            (
                "No single mayor, no single city, and no single immortal can unlock all three keys alone!",
                "No single mayor, no single city, and no single non-voting founder can unlock all three keys alone!",
            ),
            (
                "zero abstentions, zero immortal hands on the ink. Harriet?",
                "zero abstentions, zero non-voting founder hands on the ink. Harriet?",
            ),
        ],
    },
    # Defect 4: Beat 278 keep Charleston municipal lines free of "immortal" and have Charleston sign off before European 1712 chamber talk
    278: {
        "sc": [
            (
                "Georgia Superior wet ink stamped on the exact bell, Assessor Lindholm, zero immortals inside the rail!",
                "Georgia Superior wet ink stamped on the exact bell, Assessor Lindholm, zero non-voting founders inside the rail!",
            ),
            (
                "HARRIET\nAudited clean at eleven-zero-two Eastern, zero favors owed, zero abstentions on either river. We stay square on the books, Miss Petrova, not friends. Keep your ledger honest in Prague, Miss Helena and Doctor Bouchard-Dupre.",
                "HARRIET\nAudited clean at eleven-zero-two Eastern, zero favors owed, zero abstentions on either river. Eleanor and I are taking Charleston's signed carbon straight back to Highway Seventeen while you finish your European docket. Still square on the books, Miss Petrova, not friends.\n\nHarriet Hollis and Commissioner Rutledge gather their municipal binder and exit cleanly through the mahogany doors before Geneva takes up Prague's charter calendar.",
            ),
        ],
    },
    # Defect 5: Beat 280 Season 1 honesty + beat-count removal
    280: {
        "sc": [
            (
                "Two Atlantic clocks retired clean, zero innocent minds bent across two hundred eighty beats, and home bolted warm behind us.",
                "Two Atlantic clocks retired clean, every Savannah neighbor freed back in November and zero innocent minds bent across every trial since, and home bolted warm behind us.",
            ),
        ],
    },
    # Defect 5: Beat 288 Season 1 honesty + beat-count removal
    288: {
        "sc": [
            (
                "and not a single innocent mortal compelled across two hundred eighty-eight beats!",
                "and every citizen freed back in November with not a single innocent mortal compelled across every trial since!",
            ),
        ],
    },
    # Defect 4: Beat 293 keep Charleston feed off the 1712 eyewitness oath segment, joining only for Charter Roll inspection
    293: {
        "sc": [
            (
                "while six glowing screens unite Lake Geneva, Savannah (Helena, Ingrid Steiner, Beatrice, Margot, Marcel), New Orleans (Camille, Broussard), and Charleston (Harriet Hollis, Eleanor Rutledge).",
                "while glowing diplomatic screens unite Lake Geneva, Savannah (Helena, Ingrid Steiner, Beatrice, Margot, Marcel), and New Orleans (Camille, Broussard), with Charleston's municipal audit feed held on standby until the open Charter Roll inspection begins.",
            ),
            (
                "Senior Bursar Jaroslav Cerny steps forward with dry, unhurried pride.",
                "With the closed European eyewitness oaths complete, Charleston's Harbor Exchange feed (Harriet Hollis and Eleanor Rutledge) clicks live onto the charter inspection bench as Senior Bursar Jaroslav Cerny steps forward with dry, unhurried pride.",
            ),
        ],
    },
    # Defect 4: Beat 297 sharpen Kral & Barta's ambush to leaking 1919/1986/2027 photographs straight to the American press
    297: {
        "sc": [
            (
                "On March twentieth, Kral and Barta intend to lay dated archival photographs from 1919 New Orleans, 1986 Charleston, and 2027 Savannah straight in front of your unbought Charleston civic auditor live on Great Vladislav Hall's lens!",
                "On March twentieth, Kral and Barta intend to display dated archival photographs of your unaging face from 1919 New Orleans, 1986 Charleston, and 2027 Savannah live before Harriet Hollis AND leak the entire dossier straight to South Carolina newspapers and the American press!",
            ),
            (
                "They want to ambush Harriet Hollis and Eleanor Rutledge in broad daylight, trigger mortal panic on camera, force Charleston to rip its audit seal off the Three-Tier Charter, and hand Hradcany fifty years of regency under Exception Two!",
                "They want to ambush Harriet Hollis and Eleanor Rutledge with a front-page American press exposure scandal, bury Charleston's port commission under mortal media hysteria, force them to rip their audit seal off the Three-Tier Charter, and hand Hradcany fifty years of regency under the Default Sunset Clause!",
            ),
        ],
    },
    # Defect 4: Beat 298 harmonize Margot & Harriet's reaction with the American press exposure ambush
    298: {
        "sc": [
            (
                "They did NOT sign up for European ghost stories, and they owe nobody in this room silence if some Prague prosecutor waves century-old portraits under live cameras!",
                "They did NOT sign up to have some Prague prosecutor leak century-old photographs to South Carolina newspapers and drag Charleston's port commission through a front-page press scandal!",
            ),
            (
                "I already clocked half a dozen uncanny things about your face and chose to audit LEDGERS instead of fairy tales! Hear my answer plain: I am NOT hiding behind a Georgia phone line while some Prague bureaucrat puts Charleston's brass stamp on trial!",
                "I already clocked half a dozen uncanny things about your face back in January and chose to audit LEDGERS instead of gossip! Hear my answer plain: I am NOT letting some Prague bureaucrat blackmail Charleston's port commission with American tabloid threats or put our brass stamp on trial!",
            ),
        ],
    },
    # Defect 5 & 6: Beat 306 Season 1 honesty + calendar span (four and a half months)
    306: {
        "sc": [
            (
                "With zero safe-conduct breaches, zero innocent mortals compelled across three hundred six days of record,",
                "With zero safe-conduct breaches, every Savannah citizen freed back in November and zero innocent mortals compelled across four and a half months of open trials since,",
            ),
        ],
    },
    # Defect 4: Beat 307 sharpen Kral & Barta's courtroom ambush to American press leak threat
    307: {
        "sc": [
            (
                "Now swear honestly to Zurich, Bern, and Prague whether Charleston's civic audit is anything more than a naive mortal curtain masking five-century immortals!",
                "Our press wire stands ready to release these verified 1919, 1986, and 2027 prints straight to Charleston's papers and the American press unless you withdraw your municipal seal! Swear honestly to Zurich, Bern, and Prague whether Charleston's civic audit is anything more than a naive curtain masking centuries-old figures!",
            ),
            (
                "Pull your brass Charleston stamp off their fraudulent charter before South Carolina learns what sort of ghosts sign Savannah's mail!",
                "Pull your brass Charleston stamp off their charter before every newspaper in South Carolina prints those three photographs on Monday morning!",
            ),
            (
                "Because Charleston does NOT audit fairy tales or birthday cakes! I audit Article Six executive sessions, municipal escrow wires, and honest craft deeds!",
                "Because Charleston does NOT run scared from tabloid blackmail or birthday cakes! Print whatever glossy souvenirs you like in the Monday papers; I audit Article Six executive sessions, municipal escrow wires, and honest craft deeds!",
            ),
            (
                "neither Katarina Petrova nor Monsieur Gabriel holds a single board vote, bank signature, or chair inside executive deliberation! Even if Miss Petrova lived since George Washington, she cannot move one dime of Bull Street or Tulane's endowment!",
                "neither Katarina Petrova nor Monsieur Gabriel holds a single board vote, bank signature, or chair inside executive deliberation! Let Prague mail those snapshots to every editor in South Carolina; Miss Petrova cannot move one dime of Bull Street or Tulane's endowment!",
            ),
        ],
    },
    # Tier 1 12-gram prevention: vary Great Vladislav Hall slugline on Beats 308 & 310
    308: {
        "sc": [
            (
                "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 10:38 AM CET / 5:38 AM EDT)",
                "INT. PRAGUE GREAT VLADISLAV HALL - HIGH CONCLAVE FLOOR - MORNING (SATURDAY, MAR 20, 2027 - 10:38 AM CET / 5:38 AM EDT)",
            ),
        ],
    },
    310: {
        "sc": [
            (
                "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 11:10 AM CET / 6:10 AM EDT)",
                "INT. PRAGUE GREAT VLADISLAV HALL - STONE LECTERN & GALLERY - MORNING (SATURDAY, MAR 20, 2027 - 11:10 AM CET / 6:10 AM EDT)",
            ),
        ],
    },
    # Defect 5 & 6: Beat 312 Season 1 honesty + calendar span (four and a half months / nearly five months)
    312: {
        "sc": [
            (
                "Zero innocent mortals compelled across three hundred twelve days of record, Camille!",
                "Every Savannah citizen freed back in November and zero innocent mortals compelled across nearly five months of open trials since, Camille!",
            ),
        ],
    },
    # Defect 5 & 6: Beat 320 Season 1 honesty + exact calendar span (five months, zero 320 days)
    320: {
        "sc": [
            (
                "Jan Prochazka's name sits carved in Prague stone, and across three hundred twenty days not one innocent mortal paid for our survival with their free will.",
                "Jan Prochazka's name sits carved in Prague stone, and across five months since every citizen was freed in November not one innocent mortal paid for our survival with their free will.",
            ),
        ],
    },
}


# ---------------------------------------------------------------------------
# Complete rewrites of ALL 23 intimate beats (12 soft-erotic / 11 fade-to-black)
# Every beat is 350-500 words, >=0.80 dialogue ratio, zero cloned phrases,
# zero stock cliches, zero em/en dashes, preserving all inline state_change JSON!
# ---------------------------------------------------------------------------
INTIMATE_REWRITES: dict[int, dict[str, Any]] = {
    # 132 [SOFT-EROTIC] - Savannah Dec 15 (post-Vienna reckoning, newly knitted rib scar)
    132: {
        "pi_new": (
            "Advancing six hours and thirty-five minutes to Tuesday night at 10:20 PM EST inside our hearthlit "
            "Forsyth Square upstairs gallery, I leave our two packed travel valises beside the door with zero "
            "false passports inside and step calmly to meet Gabriel as he returns from the river carrying cold "
            "night air on his wool coat. Meeting his candid gaze without a single clever dodge, I let him inspect "
            "the newly knitted silver-pin scar along my left ribs while my Tybee-scarred palm steadies against his "
            "chest, answering his unhurried touch in deep consenting parity before fading cleanly to black into "
            "Wednesday morning at 7:15 AM EST over chicory coffee as Helena knocks downstairs for New Orleans."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, DEC 15, 2026 - 10:20 PM EST)

Oak embers crackle beside two packed leather valises, the brass house key, and the open October 1919 letter. Gabriel shrugs off his cold wool coat, bringing December river salt into the warm room as his thumbs tilt Katarina's chin upward.

GABRIEL
Two hours walking the cobblestones along River Street in winter wind, Katarina, and here is the unvarnished account. Part of me is still furious you bought my neck behind my back in 1919 and let me stride out thinking you only cared for the fire escape. The larger part is half undone knowing you carried that silence a hundred and seven years without ever handing me a bill.
Never again, love. No secret buyouts, no solo martyrdoms. Hold still by the hearth and let me see how those Vienna stitches knitted.

His warm fingertips raise the dark linen hem with quiet reverence, brushing the pale healed ridge along her left side while her scarred palm settles flat against his collar.

GABRIEL
Look at us, matching silver proof that neither of us runs anymore. Lean into my shoulder while the cedar logs settle. I want the taste of your mouth without a single European clerk standing between us, unhurried and fierce, my fingers working open these silk buttons one by one until the chill leaves your ribs completely. Take my coat off your mind and give me your full weight against the headboard; we have until dawn before Louisiana gets a word in.

Slow, hungry kisses travel from her temple to the sensitive pulse behind her ear, hands unhurried on silk and warm skin as firelight deepens across the gallery walls.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, DEC 16, 2026 - 7:15 AM EST)

Clear Wednesday sun slants across two steaming chicory mugs beside Gabriel's silver pocket watch. Fastening his linen cuffs, Gabriel glances toward the staircase as three brisk knocks echo on the front oak below.

GABRIEL
Seven-fifteen on the nose, chicory hot, zero forged passports in either bag, and Helena already tapping her boot on our porch with her vervain thermos. Beatrice, Margot, Marcel, Raymond, and Lukas have Savannah sealed solid behind us. Ready to step back into New Orleans together in open daylight, Katarina Petrova?

HELENA (O.S.)
Driver is waiting at the curb, you two! Maître Simone Broussard booked us for one-thirty sharp on Royal Street, and I am not handing Henri Delacroix an extra hour!""",
        "anchors": [
            "matching silver proof that neither of us runs anymore.",
            "Ready to step back into New Orleans together in open daylight, Katarina Petrova?",
        ],
    },

    # 138 [FADE-TO-BLACK] - New Orleans Royal St balcony Dec 17 (rain on iron magnolias)
    138: {
        "pi_new": (
            "Advancing ten hours and fifteen minutes to Thursday night at 10:45 PM CST while Helena sleeps "
            "soundly in the adjoining suite behind bolted shutters, I step through tall French doors onto our "
            "rain-scented Royal Street iron balcony overlooking wet magnolia leaves with Gabriel. Setting his "
            "silver pocket watch beside the unburned 1919 New Orleans letter on the damp rail, I turn cleanly "
            "into his arms with zero escape boats waiting on the Mississippi and surrender the night to quiet "
            "candlelit closeness, fading cleanly to black into Friday morning at 7:40 AM CST over chicory "
            "coffee and powdered beignets as Helena brings urgent news from Maître Simone Broussard's clerk."
        ),
        "clean_script": """EXT. ROYAL STREET HOTEL IRON BALCONY - FRENCH QUARTER, NEW ORLEANS - NIGHT (THURSDAY, DEC 17, 2026 - 10:45 PM CST)

Warm Gulf rain patters across glossy magnolia leaves outside the shuttered French doors. Beside Gabriel's silver pocket watch and the unburned 1919 letter resting dry under the eaves, Gabriel folds his coat across Katarina's shoulders and pulls her flush against the balustrade.

GABRIEL
Listen to rain hitting old French Quarter iron, Katarina. One hundred and seven years overdue, damp cedar smell rising off Royal Street, zero port-authority whistles down on Bourbon, and neither of us slipping a goodbye note beneath a bolted door tonight.
Step inside from the mist before your heels soak through. Let me unpin your hair beside the brass lamp and hold you quiet against my chest where I can hear your heartbeat slow down. Nine-thirty tomorrow belongs to Henri Delacroix and Antwerp's lawyers; these next few hours belong solely to the two people who finally walked back into New Orleans side by side.

She turns inside the circle of his arms, resting her forehead briefly against his cheekbone before his mouth finds hers in a deep, unhurried kiss as the French doors pull softly shut against the rain.

GABRIEL
Not one secret ticket in my pocket, love. Just warm lamplight, steady rain on the shutters, and both of us staying right where we belong until morning.

FADE OUT.

FADE IN:

INT. ROYAL STREET HOTEL PARLOR - MORNING (FRIDAY, DEC 18, 2026 - 7:40 AM CST)

Bright Friday sunlight spills across chicory mugs and a paper sack of powdered beignets as Helena bursts through the connecting door waving a cream envelope.

HELENA
Good morning, you two! Eat those beignets standing up and grab your wool coats, because Maître Simone Broussard's clerk just jogged over from Royal Street furious! Henri Delacroix did not wait for nine-thirty: he marched onto her marble sidewalk ten minutes ago with Olivier Lemaire and a uniformed Orleans Parish civil bailiff demanding early entry into her notarial vault! Broussard kept the cedar door deadbolted, yet she wants us inside her lobby before Delacroix tries leaning on her clerk a second time.

GABRIEL
Showing up an hour early with a parish bailiff hoping to rattle Broussard before Savannah even crosses the foyer. Good thing Helena holds our written release phrase on paper and Clarisse's brass seal stayed dry. One hour and fifty minutes until nine-thirty, Katarina; let us walk straight into Royal Street Archive under our real names.""",
        "anchors": [
            "both of us staying right where we belong until morning.",
            "let us walk straight into Royal Street Archive under our real names.",
        ],
    },

    # 151 [SOFT-EROTIC] - Savannah upstairs gallery Dec 19 1:25 AM (hearth embers, post-flight)
    151: {
        "pi_new": (
            "Advancing thirty-five minutes to Saturday 1:25 AM EST inside our hearthlit Forsyth Square upstairs "
            "gallery, I set Marcel's 1919 Bay Street ledger and Helena's Sworn Proxy on the writing desk beside "
            "our brass house key and Gabriel's silver pocket watch. Turning straight into Gabriel's embrace with "
            "zero velvet walls left before tomorrow's Dual-Chair storm, I welcome his slow undressing and unhurried "
            "touch in amber firelight before fading cleanly to black straight into Saturday morning at 7:15 AM EST "
            "over steaming chicory coffee as Helena's encrypted New Orleans wire chimes sharp across the desk."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, DEC 19, 2026 - 1:25 AM EST)

Dying oak coals cast copper bands across Marcel's 1919 ledger and the solid brass house key. Gabriel peels the rain-damp travel jacket off Katarina's arms, his knuckles trailing softly along her nape as he draws her toward the high mahogany bedstead.

GABRIEL
Nearly one-thirty in the morning, eight hours before Antwerp and Vienna test every brick in Savannah, and I refuse to let either syndicate rent space in this bedroom. Stand still while I get these damp sleeves off you and warm the cold out of your wrists.
Come down onto the quilt with me, Katarina. Let me trace the arch of your shoulder blades with my palms while my mouth works slow beneath your ear, savoring the heat rising under silk without watching a single minute hand. Careful along your left side where Vienna left its stitch; I want your fingers tangled in my hair and your breath unhurried against my throat until the last ember turns gray.

Katarina slips his linen shirt open over his chest, her scarred fingers grazing his ribs as their mouths meet in unhurried, deeply consenting firelit intimacy.

GABRIEL
No midnight launches waiting on the river, no borrowed surnames on our luggage. Just your skin warm beneath my hands until Georgia dawn breaks across the shutters.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (SATURDAY, DEC 19, 2026 - 7:15 AM EST / 6:15 AM CST)

Sharp Saturday daylight stripes two steaming chicory mugs beside Marcel's 1919 ledger as Beatrice's encrypted New Orleans receiver chimes crisply on the desk.

HELENA (V.O.)
Rise and shine, Savannah! Drink your coffee standing up, Katarina, because Henri Delacroix did not wait for seven o'clock Central. Ten minutes ago Olivier Lemaire strutted onto Camille's Garden District sidewalk serving that 1924 collateral tax notice AND filing a fresh parish affidavit swearing Camille never signed Third Co-Executor consent!

CAMILLE (V.O.)
I kept my wrought-iron garden gate deadbolted, Madame Petrova, and caught Lemaire trying to photograph Adeline's bronze counter-seal through my transom glass! He wired that unsigned affidavit straight to Sebastian Rochefort five minutes ago, so guard your flank at nine-forty!

GABRIEL
That confirms word for word what Rochefort tucked inside his breast pocket, Katarina. Fifty-five minutes until Pieter De Vries walks River Street Hotel's empty mezzanine alone. Grab your coat; Antwerp's own guild seal is about to slice Alois Gruber's Zurich ribbon wide open.""",
        "anchors": [
            "until Georgia dawn breaks across the shutters.",
            "Antwerp's own guild seal is about to slice Alois Gruber's Zurich ribbon wide open.",
        ],
    },

    # 158 [FADE-TO-BLACK] - Savannah upstairs gallery Dec 19 night (apology after Margot's table)
    158: {
        "pi_new": (
            "Advancing nine hours and twenty minutes to Saturday night at 10:30 PM EST inside our hearthlit "
            "Forsyth Square upstairs gallery after briefing Helena over the evening wire and setting Arthur "
            "Pendelton's certified commercial brief beside our packed valises, I turn straight into Gabriel's "
            "arms without a trace of armor left. Accepting his quiet apology for snapping at Margot's table, "
            "I answer his unhurried tenderness in amber firelight before fading cleanly to black into Sunday "
            "morning at 7:10 AM EST as Beatrice Moreau's urgent red diplomatic receiver chimes sharply."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, DEC 19, 2026 - 10:30 PM EST)

Hearthlight glints across Arthur Pendelton's commercial brief and two buckled valises. Gabriel steps quietly behind Katarina at the window, wrapping his arms around her waist.

GABRIEL
I owe you a clean apology for snapping across Margot's cedar table this afternoon, love. Hearing Antwerp spent six months laying tax traps around Camille's studio made my blood run cold, not because I doubt your judgment flying south, only because I finally have a life inside these walls I refuse to lose.
Turn around and look at me without counting hours until Christmas noon. Six days left on the calendar, and tonight we are not drafting a single brief. Let me hold you close against the quilt, trade quiet kisses until the tension leaves your shoulders, and fall asleep knowing neither of us has to guard the stairwell alone.

Katarina turns inside his embrace, laying her palm along his jaw as she draws him down for a long kiss in dimming hearthlight.

GABRIEL
Six days to hold two rivers, Katarina Petrova, and zero ghosts left between our pillows. Rest easy against me until morning calls the airport car.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (SUNDAY, DEC 20, 2026 - 7:10 AM EST / 1:10 PM CET)

Pale Sunday light crosses two chicory mugs as Beatrice Moreau's diplomatic receiver rings on oak.

CELESTE (V.O.)
Set down your coffee and listen fast, Katarina! Two hours ago on Geneva's emergency Sunday docket, Director Alois Gruber filed a sealed constitutional petition targeting my dormant 1919 Paris Merchant Bank charter! Because my Vienna censure bars me from holding active executive trust seats, Gruber wants Geneva to transfer my 1919 Paris bank tie-breaker straight to Haus Bruckner on Wednesday December twenty-third!

BEATRICE (V.O.)
And Helena just called from New Orleans five minutes ago, Katarina: Sebastian Rochefort touched down at Lakefront last night, and uncompelled Maître Simone Broussard summoned Helena and Camille to Camille's Garden District studio at noon sharp! Your Savannah charter lifts in eighty minutes; get straight onto that runway!""",
        "anchors": [
            "Rest easy against me until morning calls the airport car.",
            "Your Savannah charter lifts in eighty minutes; get straight onto that runway!",
        ],
    },

    # 164 [SOFT-EROTIC] - New Orleans Royal St parlor Dec 20 night (humid Quarter rain, off-switch draft)
    164: {
        "pi_new": (
            "Advancing four hours and five minutes to Sunday night at 10:15 PM CST inside our candlelit Royal "
            "Street hotel parlor while Helena sleeps safe behind Camille's consecrated Garden District iron, "
            "I set Camille's Bayou St. John wharf survey and my written draft of Tuesday's off-switch beside "
            "Gabriel's silver pocket watch. Stepping into his warm reach without a single velvet mask left, "
            "I let humid rain and candlelight carry us into unhurried, deeply consenting adult closeness before "
            "fading cleanly to black into Monday morning at 6:45 AM CST as Celeste's red Geneva line chimes."
        ),
        "clean_script": """INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (SUNDAY, DEC 20, 2026 - 10:15 PM CST)

Rain rattles gently along louvered cypress blinds while two tall beeswax candles gild Gabriel's closed pocket watch and the folded Bayou St. John wharf survey. Gabriel turns down the brass desk wick, draws Katarina into the amber shadow between the shutters, and unbuttons her damp wool collar with unhurried focus.

GABRIEL
Thirty-eight hours until a Louisiana auction bell, sixty-two hours before Alois Gruber reaches for Celeste's Paris bank in Geneva, and not one of them holds a key to this parlor tonight. Give me ten minutes without counting deadlines, Katarina.
Listen to the rain slowing off Royal Street slate while I lift this dark silk past your collarbone. I want to taste the warmth along the hollow of your throat, feel your pulse quicken beneath my mouth while my hands learn every quiet curve of your back and hips. No armor, no clever exits, just your mouth opening against mine while the humid air wraps warm around both of us until midnight passes.

Her fingers slide beneath his waistcoat to trace the familiar silver ridge along his chest, pulling him closer as unhurried kisses deepen and the beeswax candles burn low against the wet shutters.

GABRIEL
Zero solo bargains left in Louisiana, love. Stay tangled in these sheets with me until Monday morning breaks over the Quarter.

FADE OUT.

FADE IN:

INT. ROYAL STREET HOTEL PARLOR - MORNING (MONDAY, DEC 21, 2026 - 6:45 AM CST / 1:45 PM CET)

Cool Monday glare stripes two steaming chicory cups beside the silver watch as Celeste's encrypted Geneva receiver chimes briskly on the mahogany table.

CELESTE (V.O.)
Wake up fast, Katarina and Gabriel! Alois Gruber did not blink all night in Vienna: two Zurich swing proxies just filed wet-ink endorsements backing his Wednesday motion to seize my dormant 1919 Paris bank using my Vienna censure!
Yet I did not sit idle either: Senior Assessor Henrik Lindholm just stepped off the morning train from Bern onto Lake Geneva demanding to inspect my 1919 charter and Vienna censure manuscript personally! Reach Camille's speaker by ten-twenty Central sharp, because Lindholm and Mathilde von Sternberg are opening a pre-session inquiry that decides whether we even reach Wednesday!

GABRIEL
Henrik Lindholm from Tybee Dock! The one Swiss assessor who watched you bleed for cold wax in daylight instead of hiding behind velvet. Drink up, love; three hours to Geneva's pre-session wire, then Bayou St. John at five-thirty sharp.""",
        "anchors": [
            "Stay tangled in these sheets with me until Monday morning breaks over the Quarter.",
            "then Bayou St. John at five-thirty sharp.",
        ],
    },

    # 172 [FADE-TO-BLACK] - New Orleans Royal St parlor Dec 22 night (studio saved, 5:30 AM wake-up)
    172: {
        "pi_new": (
            "Advancing ten hours and forty-two minutes to Tuesday night at 10:40 PM CST inside our shuttered "
            "Royal Street hotel parlor after wiring uncompelled Maître Simone Broussard's sworn Unbroken Title "
            "Certificate to Celeste and sharing a brief toast with Helena and Camille over her saved 1842 "
            "workshop, I drape my wool coat beside Gabriel's silver pocket watch. Turning straight into his "
            "arms with zero haste before our five-thirty Geneva call, I surrender the night to quiet warmth "
            "before fading cleanly to black into Wednesday pre-dawn at 5:30 AM CST as Celeste's alpine wire rings."
        ),
        "clean_script": """INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (TUESDAY, DEC 22, 2026 - 10:40 PM CST)

Warm hearth embers steady behind closed shutters while Gabriel hangs Katarina's wool coat cleanly over the mahogany chair beside his pocket watch. Turning back, he catches both of her hands in his, pressing his lips softly to the faint silver crescent across her left palm.

GABRIEL
You watched Tulane's dean stride across wet courthouse marble to shake Camille's hand today, Katarina, and not one citizen in that gallery had their will bent by a single hair. Five centuries you survived on fast departures; look what daylight built the moment you stood your ground beside people who choose you back.
Leave Lake Geneva's clocks outside that deadbolt until five-thirty. Come lie beside me under the quilt while the hearth stays bright, my arm tucked careful below your healed left ribs, letting the quiet settle deep between us until dawn calls us back to Switzerland.

Katarina leans into his chest, fingers curling lightly against his linen collar as he kisses her temple, her cheekbone, and then her parted mouth in unhurried, tranquil devotion before the lamp clicks softly dark.

GABRIEL
One roof saved in New Orleans, zero borrowed seals in our coats. Sleep warm against my shoulder, Katarina Petrova; morning comes early.

FADE OUT.

FADE IN:

INT. ROYAL STREET HOTEL PARLOR - PRE-DAWN (WEDNESDAY, DEC 23, 2026 - 5:30 AM CST / 12:30 PM CET)

Indigo pre-dawn outlines rain-wet iron magnolias outside while two hot chicory mugs steam beside Beatrice's encrypted receiver, trilling sharp from Lake Geneva.

CELESTE (V.O.)
Thirty minutes to one o'clock Central European, Katarina, and the alpine gallery is packed solid! Alois Gruber handed Rochefort's Contested Penalty Escrow stamp to every Swiss bench alongside an enlarged print of my Vienna censure! His two Zurich swing proxies are parked right beside his lectern ready to second his motion seizing my 1919 Paris bank on the bell!
Maître Broussard's Unbroken Title Certificate just printed crisp onto Henrik Lindholm's desk, though Mathilde von Sternberg looks frosty. Get over to Camille's speaker right now; at six sharp Central we fight for my four-hundred-year seat and both rivers!

GABRIEL
Car is idling beneath the iron arch, love, and Helena and Camille already steeped vervain on the drafting table. Thirty minutes until Alois Gruber tests Celeste's Vienna ink; let us go hold Geneva's wire.""",
        "anchors": [
            "Sleep warm against my shoulder, Katarina Petrova; morning comes early.",
            "let us go hold Geneva's wire.",
        ],
    },

    # 179 [SOFT-EROTIC] - New Orleans Royal St parlor Christmas Eve Dec 24 11:10 PM
    179: {
        "pi_new": (
            "Advancing four hours and fifty-five minutes to Christmas Eve night at 11:10 PM CST inside our "
            "candlelit Royal Street hotel parlor after walking back through steady French Quarter rain while "
            "Helena and Camille sleep safe behind consecrated 1842 iron, I hang my damp coat beside Gabriel's "
            "closed silver pocket watch. Stepping cleanly into his embrace with zero ghosts left from October "
            "1919, I welcome his slow, unhurried touch in golden candlelight before fading cleanly to black "
            "into Christmas morning at 7:15 AM CST as Helena and Camille rap briskly with an urgent tide bulletin."
        ),
        "clean_script": """INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - CHRISTMAS EVE NIGHT (THURSDAY, DEC 24, 2026 - 11:10 PM CST)

Distant cathedral bells rehearse softly through French Quarter rain while amber candlelight flickers over plaster cornices and Gabriel's closed watch. Gabriel lifts the heavy damp silk off Katarina's arms, his palms gliding slowly from her wrists up to frame her throat.

GABRIEL
Fifty minutes until Christmas Day in the very Quarter where October 1919 broke us apart for a century, Katarina, and tonight neither Henri Delacroix nor Alois Gruber owns one breath inside this suite. Quit calculating bayou tides for a few hours and let midnight find us right here.
Step closer against the plaster warmth while I undo the pearl buttons down your back. I want the unhurried heat of your skin against mine, my lips trailing slow along your shoulder and down the pulse at the base of your neck while my hands gather your hips tight against me. Every 1919 ghost just laid down its weapon; give me your mouth until the midnight bells finish ringing across St. Louis Cathedral.

She arches smoothly into his palm, her scarred hand sliding warm beneath his unbuttoned shirt over his silver rib line as deep, unguarded kisses take over the candlelit room.

GABRIEL
One hundred and seven years paid in full by honest candlelight, Katarina Petrova. Not one escape boat left anywhere on the Mississippi; stay right here inside my hands.

FADE OUT.

FADE IN:

INT. ROYAL STREET HOTEL PARLOR - CHRISTMAS MORNING (FRIDAY, DEC 25, 2026 - 7:15 AM CST)

Silver Christmas rain streaks the glass above steaming chicory mugs as Helena and Camille hustle inside clutching yellow oilskins and a printed levee bulletin.

CAMILLE
Merry Christmas, you two, now lace your boots fast! Lake Pontchartrain wind swung dead north at four this morning and shoved Bayou St. John's drainage window forty minutes early! Low tide crests at one-thirty sharp instead of two-ten, and parish floodgate crews are already rigging early storm boards!

HELENA
Which means Rochefort's divers will push their thermal lances ahead of schedule too. Oilskins, waders, vervain flasks, and Clarisse's fused sapphire key are stowed in the trunk downstairs. Drink up hot; we roll onto Bayou St. John ahead of noon.

GABRIEL
Five minutes for heavy wool and boots, Helena. We reach that east cypress marsh before Rochefort's torches even spark.""",
        "anchors": [
            "stay right here inside my hands.",
            "We reach that east cypress marsh before Rochefort's torches even spark.",
        ],
    },

    # 191 [FADE-TO-BLACK] - Savannah upstairs gallery Dec 27 night (post-NO homecoming, bandaged forearm)
    191: {
        "pi_new": (
            "Advancing six hours and fifty minutes to Sunday night at 10:20 PM EST inside our hearthlit Forsyth "
            "Square upstairs gallery after placing Camille's hand-forged iron magnolia beside our bolted brass "
            "threshold screws downstairs, I lay Gabriel's freshly vacated Austrian customs stamp beside his "
            "silver pocket watch, our brass house key, and the redeemed October 1919 letter on oak. Turning into "
            "his unhurried embrace careful around my stitched right forearm, I let the quiet Savannah homecoming "
            "close in a gentle fade-to-black straight into Monday morning at 8:15 AM EST over black chicory coffee."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, DEC 27, 2026 - 10:20 PM EST)

Oak firelight warms Gabriel's vacated Austrian decree, closed watch, brass key, and redeemed 1919 letter. Gabriel eases the wool sleeve past Katarina's bandaged right forearm and draws her close.

GABRIEL
Take one honest look at that writing desk before we snuff the wick, Katarina: October 1919 closed in bright daylight, my Austrian border stamp erased forever, Camille's iron magnolia guarding our bolted brass sill downstairs, and not one ticking clock anywhere in these walls.
Watch that stitched Bayou forearm while I pull the quilt high around both of us. Tonight I do not want grand speeches or war maps, love. Just your head resting easy against my shoulder, my hand warm along your waist above the sheets, and slow quiet kisses until this old Georgia house lulls us both into winter dark.

Katarina rests her scarred palm over his heartbeat, answering his gentle kiss in dimming firelight.

GABRIEL
Zero European iron left on either name, Katarina Petrova, and zero secret boats moored downriver. Feel how solid these Forsyth Square floorboards sit beneath us tonight when nobody across the Atlantic holds a lien on your sleep or your front door. Let the quiet soak straight into our bones until Monday sun hits the porch.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (MONDAY, DEC 28, 2026 - 8:15 AM EST)

Clear sun stripes two chicory mugs beside pralines as Gabriel's phone chimes once.

GABRIEL
Good morning, love. Not a single crisis cable from Vienna, Geneva, or New Orleans before eight-fifteen; I barely recognize silence anymore. Helena just wrote that Camille's Gulf Sanctuary telegram landed spotless, Marcel picked two vintage Bill Evans records for our turntable, and the whole Savannah crew climbs our brick steps at five-thirty ahead of six o'clock twilight bells.
Do not touch a briefcase, coat, or January folder until late afternoon, Katarina. Rotterdam and Charleston can sit obediently beneath Helena's paperweight where they belong; drink your chicory slow in the sunlight beside me. We earned every quiet minute of this morning.""",
        "anchors": [
            "until Monday sun hits the porch.",
            "We earned every quiet minute of this morning.",
        ],
    },

    # 197 [SOFT-EROTIC] - Savannah upstairs gallery Dec 29 night (before driving to Charleston's 1986 ghosts)
    197: {
        "pi_new": (
            "Advancing eight hours and five minutes to Tuesday night at 10:45 PM EST inside our hearthlit Forsyth "
            "Square upstairs gallery after wiring Margot's 1791 Delfshaven margin straight to Celeste in Paris "
            "and checking my Bayou St. John forearm stitches, I lay Gabriel's vacated Austrian customs decree "
            "beside his silver pocket watch and our brass house key. Stepping close into his arms before driving "
            "north toward Charleston's 1986 ghosts, I meet his unhurried touch in firelight before fading cleanly "
            "to black into Wednesday morning at 8:10 AM EST as Celeste's Paris wire chimes beside black chicory."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, DEC 29, 2026 - 10:45 PM EST)

Cedar flames lick low across the grate beside Gabriel's vacated Austrian customs stamp and our brass house key. Gabriel eases the wool cardigan delicately clear of Katarina's stitched right forearm, then slides one warm hand along the back of her neck to draw her mouth to his.

GABRIEL
You took Helena's sharp edge this morning and Marcel's blunt honesty this afternoon without ducking behind one smooth alibi, Katarina. Forty winters I walked past Charleston's charred pilings believing you turned to ash, and next Sunday we cross Cooper River side by side under our real names.
Put Highway Seventeen out of your head until sunrise, love. Lean back against the pillows while I trace every inch of warmth from your ear down to your collar, mindful of that right bandage, letting my mouth linger where your pulse beats strongest while my fingers unlace your silk waist slowly. Nobody from 1986 gets a chair by this fire; give me the whole unhurried night right here against my chest.

Katarina guides his free hand down her hip, her mouth parting warm beneath his as slow, deliberate firelit intimacy carries them past midnight.

GABRIEL
Zero Dutch syndics on our threshold, zero exit trunks beneath these floorboards. Just your breath answering mine until Georgia dawn breaks pale through the blinds.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, DEC 30, 2026 - 8:10 AM EST / 2:10 PM CET)

Crisp Wednesday sun stripes two chicory mugs beside the desk as Beatrice's encrypted receiver trills urgently from Paris.

CELESTE (V.O.)
Drink fast, Katarina, because Margot Beauchamp's 1791 margin just stopped me from stepping blind into a Dutch snare! Six hours ago Willem van Dijk lodged a formal Geneva notice tying my restored 1919 Paris Merchant Bank to De Maas's 1790 General Average chain, alleging my Paris ledger cleared the cargo in 1791! Spare me your smirk, Gabriel; I am cracking open my 1791 Paris mahogany vault boxes today and calling Bull Street Saturday morning once New Year's clears. Do not lose Charleston before I finish sorting French wax!

GABRIEL
That explains why Van Dijk flinched when Camille said Delfshaven yesterday. Three calm days to get your forearm stitches pulled clean, compile Arthur's restitution math, and hear what Celeste uncovers in Paris Saturday before we head up to Charleston.""",
        "anchors": [
            "until Georgia dawn breaks pale through the blinds.",
            "Three calm days to get your forearm stitches pulled clean",
            "before we head up to Charleston.",
        ],
    },

    # 205 [FADE-TO-BLACK] - Charleston Battery Inn Jan 4 night (harbor lamps, 1986 laid to rest)
    205: {
        "pi_new": (
            "Advancing twelve hours and thirty-eight minutes to Monday night at 10:30 PM EST inside our candlelit "
            "Charleston Battery Inn parlor overlooking dark harbor channel lamps after uncompelled Harriet Hollis "
            "signed off on Arthur Pendelton's daylight restitution schedule down on King Street Wharf with earned "
            "grit, I set Gabriel's silver pocket watch beside the window rail. Stepping into his unhurried embrace "
            "forty years after Charleston's burned pier split us apart, I surrender the night to quiet harbor peace "
            "before fading cleanly to black into Tuesday morning at 7:15 AM EST as Beatrice Moreau's Savannah line rings."
        ),
        "clean_script": """INT. CHARLESTON BATTERY INN PARLOR - NIGHT (MONDAY, JAN 4, 2027 - 10:30 PM EST)

Harbor channel beacons blink past white shutters beside Gabriel's silver watch. Gabriel brushes his thumb over the faint pale-pink line on Katarina's right forearm and draws her close.

GABRIEL
Forty years ago I stood down on King Street Wharf staring at black smoke, certain the fire had taken you out of the world forever, Katarina. This afternoon I watched Harriet Hollis put clean ink beside your true legal name without a drop of flattery or a single velvet trick anywhere in South Carolina.
Let Rotterdam's syndics keep their cold water tonight, love. Listen to the channel bell buoy ringing slow out past Fort Sumter while I hold you close in the dark. Forty years of Charleston ash just settled into honest daylight; come lie beside me and let quiet kisses carry us straight through to morning.

Katarina rests her cheek against his collar, meeting his tender kiss as the lamp dims across pine paneling.

GABRIEL
No ghost piers left on King Street, Katarina Petrova, and no stolen coats waiting in the hall. Stay quiet and warm inside my arms until dawn lifts off the Battery.

FADE OUT.

FADE IN:

INT. CHARLESTON BATTERY INN PARLOR - MORNING (TUESDAY, JAN 5, 2027 - 7:15 AM EST / 1:15 PM CET)

Tuesday sun stripes two coffee mugs as Beatrice Moreau's receiver rings right as Helena opens the corridor door.

BEATRICE (V.O.)
Set down those mugs and hit Highway Seventeen south immediately, all three of you! Willem van Dijk did NOT board his flight home after Charleston; his tender tied off at River Street before dawn! Twenty minutes ago he lodged an emergency Fourteen-Day North Sea General Average Provisional Bond on Geneva's wire freezing our Bi-River Endowment's European conservation transfers AND attaching Celeste's restored 1919 Paris Merchant Bank as surety!

HELENA
Two hours flat back to Savannah, Beatrice! Tell Celeste and Camille to hold Lake Geneva's line open for eleven-forty sharp, and tell Willem van Dijk not to melt his green wax until Clarisse Bouchard's Eighth Chair steps back through your doors!""",
        "anchors": [
            "until dawn lifts off the Battery.",
            "until Clarisse Bouchard's Eighth Chair steps back through your doors!",
        ],
    },

    # 213 [SOFT-EROTIC] - Rotterdam Veerhaven Canal Inn Jan 7 night (first European night in a century)
    213: {
        "pi_new": (
            "Advancing five hours and five minutes to Thursday night at 10:45 PM CET inside our candlelit "
            "Veerhaven Canal Inn parlor overlooking frosted Nieuwe Maas barges after leaving Celeste to lock "
            "her Paris stub in the hotel safe, I lay our two legal Rotterdam boarding passes beside Gabriel's "
            "silver pocket watch and my clean draft of tomorrow's release phrase. Turning into Gabriel's arms "
            "on our first night together on European soil in over a century with zero border bars between us, "
            "I answer his unhurried warmth before fading cleanly to black into Friday morning at 8:15 AM CET "
            "as Celeste raps sharply on our corridor door carrying an overnight Geneva cable."
        ),
        "clean_script": """INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (THURSDAY, JAN 7, 2027 - 10:45 PM CET)

Harbor fog blurs yellow gaslamps along frozen Nieuwe Maas barges outside tall Dutch panes. Beside two boarding passes bearing their true names and Gabriel's silver watch, Gabriel peels heavy winter wool off Katarina's arms, his palms warming her shoulders in the glow of the porcelain stove.

GABRIEL
Hear the barge horns echoing off that iced canal, Katarina? A full century since either of us set boots on European cobbles without a forged surname or an Austrian border chain slamming between us. Tonight both real boarding passes sit side by side on Dutch oak, and Mevrouw Verhoeven opened Delfshaven purely for honest craft.
Bolt Willem van Dijk and Konrad Weiss out in the canal mist until eight o'clock, love. Let me lift your hair off the nape of your neck and press slow, heated kisses down to the curve of your shoulder while my palms slip beneath warm silk along your waist. Every mile across the Atlantic only sharpened how much I want your mouth beneath mine tonight; stay awake with me while the porcelain stove hums against Rotterdam frost.

Katarina threads her fingers into his coat collar, drawing him onto the goose-down quilt as unhurried, deeply consenting kisses answer the winter hush outside.

GABRIEL
Zero border bars left on the Maas, Katarina Petrova. Keep me warm right here until North Sea daylight finds these panes.

FADE OUT.

FADE IN:

INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (FRIDAY, JAN 8, 2027 - 8:15 AM CET / 2:15 AM EST)

Pale Dutch morning light hits two hot coffee mugs as Celeste strides inside slapping an overnight Geneva cable onto the oak table.

CELESTE
Drink quickly, both of you! At midnight Lake Geneva time, Director Alois Gruber wired Konrad Weiss formal authority to invoke Admiralty Statutory Forfeiture Monday morning the second Weiss's 1791 Subrogation Deed blocks the inner drawer! Worse still, Helena just messaged from Bull Street: Harriet Hollis walked into Commissioner Rutledge's office at sunrise in Charleston and lodged an unexpected civil addendum! Two-thirty Savannah bridge is set, and six-fifteen tonight belongs to Hendrikus de Groot.

GABRIEL
Pour a cup and catch your breath, Celeste. Gruber only reaches for Statutory Forfeiture when he feels Rotterdam's floor shifting beneath his heels. At two-thirty we hear Harriet Hollis's exact Charleston filing straight from Arthur and Helena, read every syllable of our off-switch onto Savannah's wire, and meet Delfshaven quay cleanly at dusk.""",
        "anchors": [
            "Keep me warm right here until North Sea daylight finds these panes.",
            "Harriet Hollis walked into Commissioner Rutledge's office at sunrise",
            "and meet Delfshaven quay cleanly at dusk.",
        ],
    },

    # 222 [FADE-TO-BLACK] - Rotterdam Veerhaven Canal Inn Jan 11 night (1791 Dover memory)
    222: {
        "pi_new": (
            "Advancing twelve hours and twelve minutes to Monday night at 10:40 PM CET inside our candlelit "
            "Veerhaven Canal Inn parlor after Celeste wired her Paris bank clear before noon and Helena "
            "confirmed Whitaker Archive's European preservation shipment unfroze for Frau Ingrid Steiner, I lay "
            "Gabriel's silver pocket watch beside the photograph of Acquittance #NL-1791-09's inverted De Schelde "
            "endorsement. Stepping close into Gabriel's arms over our shared March 1791 Channel memory, I let "
            "quiet candor and tenderness close the night in a crisp fade-to-black straight into Tuesday morning "
            "at 8:30 AM CET as Celeste raps briskly holding urgent dispatches from Vienna and Savannah."
        ),
        "clean_script": """INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (MONDAY, JAN 11, 2027 - 10:40 PM CET)

Beeswax light warms frosted Dutch glass beside Gabriel's watch and De Schelde's 1791 reverse endorsement. Gabriel turns the print face-down and draws Katarina close beside the stove.

GABRIEL
March 1791 off Dover, Katarina. Salt spray freezing on black canvas, neither of us trusting a syllable the other swore, scratching a Dutch safe-conduct bond in wet ink solely to keep Clarisse's freight away from Channel privateers before bolting opposite ways by dawn. Funny how Willem van Dijk thought waving 1791 under a live lens would drive a wedge between us tonight, when all it proved is we spent two hundred thirty-six years tacking back toward the exact same deck.
Leave Antwerp and Vienna shivering out on the pier until breakfast, love. Turn around and let me hold you quiet in the lamplight, trading slow unhurried kisses without a single hidden century left between us.

She turns inside his arms, pressing her forehead to his before answering his kiss as the candle burns low.

GABRIEL
Two hundred thirty-six years from Dover spray to Rotterdam warmth, Katarina Petrova, and zero aliases left on deck. Sleep easy beside me until Tuesday breaks.

FADE OUT.

FADE IN:

INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (TUESDAY, JAN 12, 2027 - 8:30 AM CET / 2:30 AM EST)

Tuesday daylight crosses two coffee mugs as Celeste enters laying two crimson cables on oak.

CELESTE
Good news first: my Paris Merchant Bank opened completely unencumbered thirty minutes ago, and Whitaker Archive's European binding supplies cleared customs spotless for Frau Ingrid Steiner! Now read Grafin Mathilde von Sternberg's and Beatrice Moreau's dawn cables: Alois Gruber and Willem van Dijk just formally petitioned Lake Geneva for a Joint North Sea Appellate Seat citing sister ship De Schelde! Live three-continent hearing opens at two-twenty sharp inside Rotterdam's neutral Maritime Library, and Mathilde says we need a counter-lock tying Harriet Hollis's Charleston fraud petition straight onto January nineteenth!

GABRIEL
Good. Pour three mugs, Celeste; two-twenty gives us plenty of daylight to tie Charleston straight onto Geneva's calendar.""",
        "anchors": [
            "Sleep easy beside me until Tuesday breaks.",
            "Whitaker Archive's European binding supplies cleared customs spotless",
            "tying Harriet Hollis's Charleston fraud petition straight onto January nineteenth!",
        ],
    },

    # 226 [SOFT-EROTIC] - Rotterdam Veerhaven Canal Inn Jan 12 night (eve of Antwerp southbound train)
    226: {
        "pi_new": (
            "Advancing three hours and ten minutes to Tuesday night at 10:40 PM CET inside our candlelit "
            "Veerhaven Canal Inn parlor after Celeste retires down the corridor to wire her Paris trustees, "
            "I lay De Groot's brass-clipped 1791 log beside Gabriel's silver pocket watch and our two legal "
            "passports. Turning into Gabriel's arms without letting Celeste's jab about 1791 Dover or Antwerp's "
            "38-hour clock put a single wall between us, I welcome his slow, unhurried touch before fading "
            "cleanly to black into Wednesday morning at 7:15 AM CET as Celeste raps carrying Dutch coffee and "
            "three Antwerp express tickets."
        ),
        "clean_script": """INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (TUESDAY, JAN 12, 2027 - 10:40 PM CET)

Beeswax glow warms De Groot's 1791 log and two legal passports on oak. Gabriel bolts the latch behind Celeste's footsteps and draws Katarina off the desk edge into his arms.

GABRIEL
Let Celeste grumble down the hallway over old Dover souvenirs, Katarina. Back in 1791 we barely trusted each other to hold a storm lantern straight, and tonight our real names rest flush together on Dutch oak with not one European bar left to separate us.
Keep Sebastian Rochefort and Antwerp locked beyond that oak panel until seven-fifteen, love. Let me slip this dark wool past your elbows and kiss the warm dip right behind your ear while my fingers undo the satin tie at your waist. No haste, no armor between us; I want the slow, steady rhythm of your breath against my throat and your thighs wrapped warm around mine until the canal fog burns off at sunrise.

Katarina unfastens his linen collar, pulling his mouth back to hers in unhurried firelit intimacy.

GABRIEL
No escape launches moored on the Maas, no shadows left over from Dover. Stay flush against me until morning calls the southbound express.

FADE OUT.

FADE IN:

INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (WEDNESDAY, JAN 13, 2027 - 7:15 AM CET / 1:15 AM EST)

Gray dawn stripes black coffee mugs as Celeste enters setting three rail tickets beside a Geneva slip.

CELESTE
Drink hot and skip breakfast rolls, you two; train boards Track Four in sixty minutes! My Paris bank trustees cleared their nine o'clock solvency vote untouched, and Grafin Mathilde von Sternberg just wired from Vienna: Director Alois Gruber's black diplomatic coach crossed the Belgian frontier at five-thirty this morning bound straight for Antwerp's Old Scheldt Vault! Pack Camille's rubbing, De Groot's log, and your sharpest nerve; Vienna is already walking Flemish cobbles.

GABRIEL
Good. Gruber crossing Belgium before sunrise proves Berth Seven holds every single page De Groot swore. Give us five minutes for heavy wool and dry tubes, Celeste; Track Four will not depart without us.""",
        "anchors": [
            "Stay flush against me until morning calls the southbound express.",
            "My Paris bank trustees cleared their nine o'clock solvency vote untouched",
            "Track Four will not depart without us.",
        ],
    },

    # 237 [FADE-TO-BLACK] - Antwerp Old Town Inn Jan 14 night (Flemish snow, charcoal triangle)
    237: {
        "pi_new": (
            "Advancing eight hours and twenty-five minutes to Thursday night at 10:35 PM CET inside our "
            "candlelit Antwerp Old Town Inn parlor after wiring Pieter De Vries's triangular lid mortise "
            "rubbing straight to Helena, Frau Ingrid Steiner, and Camille, I set that charcoal triangle beside "
            "Gabriel's silver pocket watch and our signed Triple-Seal Custody compact. Stepping into Gabriel's "
            "warm embrace while snow drifts past Flemish gables, I let quiet gratitude close the evening in a "
            "clean fade-to-black into Friday morning at 7:30 AM CET as Celeste brings Beatrice Moreau's urgent cable."
        ),
        "clean_script": """INT. ANTWERP OLD TOWN INN PARLOR - NIGHT (THURSDAY, JAN 14, 2027 - 10:35 PM CET)

Flemish snow ticks against leaded glass beside Pieter De Vries's charcoal triangle and Gabriel's silver watch. Gabriel wraps a wool throw over both their shoulders on the hearth rug.

GABRIEL
Clarisse's foundry deeds are locked clear of Alois Gruber, Vermeulen walked out clear-headed, not one Belgian citizen had their will bent, and Pieter De Vries just handed us three brass corners Vienna forgot existed. Not a bad Thursday for two people Haus Bruckner tried exiling off this continent.
Leave Tuesday's alpine gavel outside our iron latch until sunrise, love. Lean back against my chest while the stove ticks warm against Flemish snow, let my fingers trace gentle circles over your wrists, and trade quiet kisses until every ounce of courtroom iron melts out of us both.

Katarina tilts her head back to meet his mouth as slow kisses settle into winter stillness.

GABRIEL
Not one Austrian customs chain survived this week, Katarina Petrova, and not a single shadow stands between us tonight. Rest quiet in my arms until Belgian morning finds the eaves.

FADE OUT.

FADE IN:

INT. ANTWERP OLD TOWN INN PARLOR - MORNING (FRIDAY, JAN 15, 2027 - 7:30 AM CET / 1:30 AM EST)

Pale Friday light crosses coffee mugs as Celeste enters slapping Beatrice Moreau's Savannah cable onto oak.

CELESTE
Wake up fast, both of you; Willem van Dijk did not sleep a wink in Rotterdam! One hour ago his Charleston maritime counsel lodged an Emergency North Sea-Charleston Cross-Stay before Commissioner Eleanor Rutledge AND walked onto King Street Wharf offering Harriet Hollis one hundred forty thousand cash privately to sign a full waiver dropping her Charleston Dockworkers' Marine Safety Fund! Rutledge opens a live four-city video hearing at three-twenty our time today. Let us see whether Dutch cash can purchase South Carolina grit.

GABRIEL
Willem van Dijk clearly never met Harriet Hollis standing on burned pilings, Celeste. Pour three cups while I carry Pieter De Vries's triangular rubbing over to Mevrouw Peeters before noon; we will watch Charleston answer Rotterdam in bright daylight at three-twenty.""",
        "anchors": [
            "Rest quiet in my arms until Belgian morning finds the eaves.",
            "offering Harriet Hollis one hundred forty thousand cash privately",
            "we will watch Charleston answer Rotterdam in bright daylight at three-twenty.",
        ],
    },

    # 245 [SOFT-EROTIC] - Lake Geneva Old Town Inn Jan 17 night (moonlit Alpine ice, stove warmth)
    245: {
        "pi_new": (
            "Advancing eight hours and twenty minutes to Sunday night at 11:00 PM CET inside our candlelit Lake "
            "Geneva Old Town parlor overlooking moonlit Alpine water while Helena, Camille, and Frau Ingrid "
            "Steiner cross the Atlantic overhead, I set Gabriel's silver pocket watch beside Pieter De Vries's "
            "charcoal mortise triangle and my notes on Gruber's assayer hint. Stepping straight into Gabriel's "
            "unhurried embrace, I welcome warm skin and slow intimacy against the Swiss lake frost before fading "
            "cleanly to black into Monday morning at 7:45 AM CET as Celeste raps with landing news and Gruber's motion."
        ),
        "clean_script": """INT. LAKE GENEVA OLD TOWN INN PARLOR - NIGHT (SUNDAY, JAN 17, 2027 - 11:00 PM CET)

Moonlight silvers frozen Lake Geneva beyond frosted casements beside Gabriel's silver watch and Pieter De Vries's charcoal triangle. Gabriel draws the curtains shut and slides both palms down Katarina's silk sleeves.

GABRIEL
Chest ANT-1791-07 rests behind Swiss iron without a bruise on one mortal clerk, Verena von Hallwyl just turned arctic on Willem van Dijk's double-billing, and Helena, Camille, and Frau Steiner are crossing the dark Atlantic right overhead carrying Savannah and New Orleans dry in their luggage.
Keep Alois Gruber's Tuesday assayer locked outside in the alpine wind tonight, love. Let me ease this silk dress off your shoulders beside the warm stove and kiss the pale hollow below your throat until frost feels a thousand miles away. I want your hips pulled tight against mine under the feather duvet, unhurried mouths and warm hands taking our time through the dark while Switzerland sleeps outside.

Katarina slips his shirt clear of his chest, answering his deep kisses in quiet alpine moonlight.

GABRIEL
Zero velvet alibis left anywhere on Lake Geneva, Katarina Petrova. Stay wrapped around me until Swiss dawn strikes the glass.

FADE OUT.

FADE IN:

INT. LAKE GENEVA OLD TOWN INN PARLOR - MORNING (MONDAY, JAN 18, 2027 - 7:45 AM CET / 1:45 AM EST)

Monday sun stripes Swiss coffee mugs as Celeste enters dropping a crimson Geneva clerk slip onto oak.

CELESTE
Drink hot and fast, both of you! First, Helena, Camille, and Frau Ingrid Steiner cleared Geneva Cointrin customs ten minutes ago with Savannah's 1790 brass seal and Adeline's bronze bevel completely intact! Now read why Alois Gruber smiled yesterday afternoon: twenty minutes ago he filed an Emergency Metallurgical Alloy Challenge invoking Geneva's sitting High Seat Assayer, Meister Kaspar Brenner, to certify whether Savannah's Corner One was recast after 1850 before it ever touches Chest ANT-1791-07! Twelve-thirty courtyard briefing with Mathilde; pull on warm wool!

GABRIEL
There sits the exact trap Gruber telegraphed yesterday afternoon. Five minutes for heavy coats, Celeste; we meet Helena, Camille, and Ingrid in bright alpine daylight.""",
        "anchors": [
            "Stay wrapped around me until Swiss dawn strikes the glass.",
            "we meet Helena, Camille, and Ingrid in bright alpine daylight.",
        ],
    },

    # 255 [FADE-TO-BLACK] - Savannah upstairs gallery Jan 20 night (home with Permanent Safe-Conduct Decree)
    255: {
        "pi_new": (
            "Advancing seven hours and twenty minutes to Wednesday night at 10:30 PM EST inside our hearthlit "
            "Forsyth Square upstairs gallery after crossing our bolted brass threshold screws and Camille's iron "
            "magnolia downstairs, I set our newly stamped Permanent European and Atlantic Safe-Conduct Decree "
            "beside Gabriel's silver pocket watch, our brass house key, and the redeemed 1919 letter on oak. "
            "Turning into Gabriel's embrace with zero border bars left anywhere on earth, I let quiet homecoming "
            "close in a crisp fade-to-black straight into golden Thursday morning at 8:10 AM EST over chicory coffee."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (WEDNESDAY, JAN 20, 2027 - 10:30 PM EST)

Oak hearthfire gilds the freshly stamped Permanent European and Atlantic Safe-Conduct Decree resting beside Gabriel's watch, the brass house key, and the redeemed October 1919 letter. Gabriel folds Katarina's winter scarf neatly over the desk chair, steps close, and cradles her face between both warm palms.

GABRIEL
Look across that desk before we blow out the candle, Katarina: Charleston paid square in daylight, Rotterdam and Antwerp answered before six benches, Article Six burned to ash on Lake Geneva's marble, and both of our real names stand stamped permanently free across two continents.
Leave Prague and Friday's sealed folders downstairs behind our bolted brass sill tonight, love. Come lie beside me while the cypress wind hums through Forsyth live oaks, no border bars left anywhere on the map, just quiet unhurried kisses and the solid peace of coming home under our own roof.

Katarina leans warmly into his touch, resting her palm over his heartbeat as their mouths meet softly and the candle flame dips to a gentle ember glow.

GABRIEL
Zero border stamps, zero velvet alibis, zero European iron anywhere in our world, Katarina Petrova. Rest easy against me until Georgia winter morning fills the blinds.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (THURSDAY, JAN 21, 2027 - 8:10 AM EST)

Golden Thursday sun stripes two steaming chicory mugs beside warm beignets as Helena's text chimes brightly on oak.

GABRIEL
Good morning, love. Chicory is hot, zero Swiss dispatch bells ringing before breakfast, and Helena just wired saying Marcel tuned the Bill Evans turntable, Frau Ingrid Steiner baked fresh Viennese apple strudel, and Camille climbs our brick steps at five-thirty sharp ahead of six o'clock twilight bells. No packed trunks under floorboards, no forged ink in our pockets, and every single chair in that parlor filled wholly by choice. Two months ago I would not touch the glass you poured on that rail; tonight we throw every shutter wide to winter air knowing neither continent holds a single chain against us. Drink slow in the sunlight beside me, Katarina; Prague waits calmly on Bull Street until tomorrow.""",
        "anchors": [
            "until Georgia winter morning fills the blinds.",
            "Prague waits calmly on Bull Street until tomorrow.",
        ],
    },

    # 263 [SOFT-EROTIC] - Savannah upstairs gallery Jan 26 night (ache of outliving mortal friends)
    263: {
        "pi_new": (
            "Advancing twelve hours and forty minutes to Tuesday night, January 26, 2027 at 10:20 PM EST inside "
            "our hearthlit Forsyth Square upstairs gallery, I set my unsigned draft of the Lifetime-Advocate "
            "Sunset Clause beside Gabriel's silver pocket watch and our solid brass Forsyth key. Turning into "
            "Gabriel's warmth as the quiet ache of outliving Helena, Camille, Marcel, and Ingrid sits honestly "
            "between us, I meet his unhurried tenderness in deep consenting parity before fading cleanly to black "
            "into Wednesday morning at 7:45 AM EST as Celeste's urgent Geneva wire rings beside chicory coffee."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, JAN 26, 2027 - 10:20 PM EST)

Hearth embers glow softly across the unsigned Lifetime-Advocate Sunset Clause resting beside Gabriel's pocket watch and the brass house key. Gabriel slips charcoal wool carefully off Katarina's shoulders, brushing his knuckles gently over the faint pale-pink Bayou scar along her right forearm before pulling her close against his chest.

GABRIEL
Look down at that unsigned Sunset Clause on our desk, Katarina. Five hundred years you measured survival by keeping every iron lock inside your own palm, and today you watched Harriet Hollis hold you behind a wooden porch rail while offering to hand Savannah's future permanently to mortal hands. Tell me plain in this firelight: does the thought of walking past Bull Street fifty winters from now when Helena's workbench belongs to a stranger still cut?
It cuts in me too, love, and that honest ache proves we finally built a real home rather than another gilded cage. Leave Prague's envoys outside our threshold until morning. Let me press slow, aching kisses along your temple and down into the warm dip of your collarbone while my hands gather your silk waist flush against me; hold onto me fiercely tonight while every mortal hour we share still shines bright.

Her scarred palm presses warm over his chest as their mouths meet in deep, unhurried firelit intimacy, skin warm against skin in poignant, fiercely grounded parity.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, JAN 27, 2027 - 7:45 AM EST / 1:45 PM CET)

Crisp Wednesday light stripes two hot chicory mugs as Celeste's encrypted Geneva receiver rings urgently across the oak desk.

CELESTE (V.O.)
Put your cups down and listen closely, both of you! Frau Ingrid Steiner's sharp eyes deserve a gold medal from Bern! I pried open my 1848 Paris correspondence vault at sunrise and found the exact page Tomas Havlicek scraped out of gutter four: Hradcany 1712 Annex Four, the St. Vitus Craft-Guild Succession Clause! Better yet: Magistra Klara Dvorakova is a two-hundred-eighty-five-year-old immortal who copied Annex Four in her own hand in 1848 right before Havlicek sealed it, and her old Staromestska guild motto reads 'Ink Outlives Kings, Never Erasure.' Get straight to Whitaker Archive at eleven-fifteen to compare Ingrid's 1712 rubbing!""",
        "anchors": [
            "while every mortal hour we share still shines bright.",
            "skin warm against skin in poignant, fiercely grounded parity.",
            "Get straight to Whitaker Archive at eleven-fifteen to compare Ingrid's 1712 rubbing!",
        ],
    },

    # 270 [FADE-TO-BLACK] - Savannah upstairs gallery Feb 1 night (eve of signing Sunset Clause + FIX 12h01m!)
    270: {
        "pi_new": (
            "Advancing twelve hours and one minute to Monday night, February 1, 2027 at 10:15 PM EST inside "
            "our hearthlit Forsyth Square upstairs gallery above our bolted brass screws and Camille's iron "
            "magnolia token, I lay Helena's crisp vellum copy of the Binding Lifetime-Advocate Sunset Clause "
            "beside Gabriel's closed silver pocket watch and our solid brass house key. Stepping cleanly into "
            "Gabriel's arms on the eve of surrendering lifetime authority forever in wet ink, I share quiet "
            "unmasked closeness before fading cleanly to black straight into Tuesday morning at 7:30 AM EST "
            "as Beatrice Moreau's dawn receiver chimes with an unexpected cable from Vienna."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, FEB 1, 2027 - 10:15 PM EST)

February rain taps tall glass while hearthfire warms the vellum Sunset Clause, brass key, and silver watch. Gabriel draws Katarina onto the settee facing oak embers.

GABRIEL
Tomorrow at eleven-ten we set wet ink beneath both real names surrendering every lifetime vote and veto forever, Katarina. Funny how remarkably light a room turns the instant you stop trying to own the whole century.
Let February wind rattle the shutters all it likes while the hearth stays bright inside. Lay your head against my shoulder and breathe easy with me for a while; neither Prague nor Vienna owns a chair in this room tonight. No clever plots to rehearse before morning, love, just quiet kisses in the firelight and two people stepping into daylight completely free.

Katarina curves her hand around his jaw, meeting his kiss as oak logs settle low.

GABRIEL
Not one velvet mask left anywhere in Savannah tonight, Katarina Petrova, and zero hidden keys left in our coats. Five centuries you kept a lock in every pocket just to survive the next winter; tomorrow we hand those locks cleanly to living craft without flinching once. Rest warm beside me until Tuesday dawn reaches the panes.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (TUESDAY, FEB 2, 2027 - 7:30 AM EST / 1:30 PM CET)

Tuesday sun stripes chicory mugs as Beatrice Moreau's receiver chimes on oak.

BEATRICE (V.O.)
Good morning, you two; drink that chicory hot because Vienna just wired us the strangest sunrise telegram of the winter! Director Alois Gruber cabled my chambers thirty minutes ago under formal Neutral Constitutional Observer seal: if you both sign that Sunset Clause cleanly at eleven-ten, Haus Bruckner grants an accredited Neutral Safe-Transit Escort straight into Prague's Old Town Vault!

GABRIEL
Alois Gruber offering a gilded rail bridge straight into Bohemia? Never trust a Viennese wolf bearing luggage, Beatrice, yet never waste a lawful escort either. Three hours and forty minutes to eleven-ten sharp; let us go sign our real names in open sunlight.""",
        "anchors": [
            "Rest warm beside me until Tuesday dawn reaches the panes.",
            "let us go sign our real names in open sunlight.",
        ],
    },

    # 276 [SOFT-EROTIC] - Savannah upstairs gallery Feb 14 night (Valentine's Eve before Bi-River & Prague)
    276: {
        "pi_new": (
            "Advancing two days, eleven hours, and forty-five minutes to Sunday night, February 14, 2027 at "
            "10:25 PM EST inside our hearthlit Forsyth Square upstairs gallery while two plain winter valises "
            "sit packed with zero false passports beside Gabriel's silver pocket watch and our signed Sunset "
            "Clause, I step cleanly into Gabriel's arms confronting Prague's 315-year ghost honestly without a "
            "single mask. Answering his unhurried firelit warmth in deep consenting parity, I let the night close "
            "in a crisp fade-to-black into Monday morning at 7:20 AM EST as Beatrice Moreau's urgent dawn wire rings."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, FEB 14, 2027 - 10:25 PM EST)

Oak firelight warms two strapped European valises, the brass house key, and Gabriel's closed silver pocket watch. Gabriel slides the charcoal wool sweater softly off Katarina's shoulders, pausing to brush his thumbs slowly over the faint Bayou scar along her forearm before lifting her gaze to his.

GABRIEL
Thirty-six hours until Georgia and Louisiana sign on the exact same bell, and eight days until our boots touch Prague snow for the first time in three hundred fifteen winters. Quit carrying Milada Kolarova's name clenched behind your ribs tonight, Katarina. Whatever burned around that crimson wax pan in 1712, you are not crossing back into Bohemia alone.
Come closer into the hearth glow while I unhook the silk clasp at your nape. Let me take my time kissing the heat from your mouth down across your shoulder, my hands gliding steady over your ribs and hips until three centuries of Prague frost dissolve clean out of your blood. Hold me tight against the pillows tonight, love; neither Hradcany nor Vienna gets a voice before sunrise.

Katarina guides his palm smoothly along her waist, her breath warming his collarbone as slow, unguarded kisses deepen in golden Valentine firelight.

GABRIEL
Every scar honest, zero shadows hiding in our luggage. Stay warm beneath my hands until Monday calls our porch.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (MONDAY, FEB 15, 2027 - 7:20 AM EST)

Pale Monday daylight stripes two steaming chicory mugs as Beatrice Moreau's diplomatic receiver trills briskly beside the pocket watch.

BEATRICE (V.O.)
Morning, you two; pull on your coats because unbought Harriet Hollis just spotted an eleventh-hour snag twenty-seven hours before tomorrow's simultaneous bell! A Chatham County municipal clerk turned up an obscure 1884 public trust-bonding fee of eighteen thousand five hundred dollars that must post in daylight civic cash before eleven tomorrow! Touch one penny of Clarisse's public endowment OR outside advocate money, and Prague cries breach!

GABRIEL
Eighteen thousand five hundred strictly out of living mortal guild pockets in twenty-seven hours, zero outside cash allowed. Good thing Marcel, Margot, Owen, and Tulane's Dean never liked folding at the finish line. Let us head down to Whitaker Street and watch Savannah settle its own ledger.""",
        "anchors": [
            "Stay warm beneath my hands until Monday calls our porch.",
            "watch Savannah settle its own ledger.",
        ],
    },

    # 284 [FADE-TO-BLACK] - Prague Mala Strana Inn Feb 23 night (floodlit Hradcany spires, Vltava snow)
    284: {
        "pi_new": (
            "Advancing twelve hours and forty-five minutes to Tuesday night, February 23, 2027 at 10:45 PM CET "
            "inside our timber-beamed Mala Strana inn parlor overlooking snow-dusted Vltava rooftops and floodlit "
            "Hradcany spires, I lay Frau Ingrid Steiner's calfskin Celetna Street journal beside Gabriel's silver "
            "pocket watch and our signed Ten-Day Vault Compact. Standing unmasked in the exact city where 1712 "
            "carved three centuries of flight into my bones, I step quietly into Gabriel's arms before fading "
            "cleanly to black into Wednesday morning at 7:40 AM CET as censured Celeste raps with an unsigned slip."
        ),
        "clean_script": """INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (TUESDAY, FEB 23, 2027 - 10:45 PM CET)

Green Bohemian tile heat warms Gabriel's watch and Ingrid Steiner's journal beside frosted casements facing floodlit Hradcany spires. Gabriel drapes a blanket around Katarina's shoulders from behind.

GABRIEL
Look right out past that frosted casement, Katarina: Hradcany's lit stone towers rising over Bohemian snow, and instead of slipping down an alley under a borrowed surname, you are standing square in the open owning every mile you walked to get back here.
Leave Jaroslav Cerny's iron vault keys freezing down on Old Town Square until morning, love. Turn away from the glass and come into the warm circle of the tile stove with me. No speeches needed in Prague tonight; just your hand locked quiet in mine and slow, steady kisses until the cathedral bells carry us into dawn.

Katarina turns inside the wool, pressing her scarred palm to his cheek as their mouths meet in amber hush.

GABRIEL
Three hundred fifteen winters out of Bohemia, and tonight we sleep warm under our true names without a single shadow waiting on the stairs or a false paper inside our coats. Rest easy beside me, love.

FADE OUT.

FADE IN:

INT. PRAGUE MALA STRANA INN PARLOR - MORNING (WEDNESDAY, FEB 24, 2027 - 7:40 AM CET / 1:40 AM EST)

Bohemian dawn stripes two coffee cups as Celeste steps inside holding an unsigned blue-ink archival slip.

CELESTE
Drink quickly, both of you; someone slid this crisp Bohemian cursive straight beneath my corridor threshold at six-fifteen! I recognize Klara Dvorakova's Staromestska nib stroke anywhere, wholly uncompelled and still furious over your Georgia manners, Katarina. Read her three lines: 'Last night Bursar Cerny swapped an intact 1848 three-statute copy into Old Town Vault's outer display tray to hide gutter four and trigger the default sunset.'

GABRIEL
That explains Cerny's sudden grin yesterday morning! Wait: an 1848 three-statute copy bound in Prague? Grab Frau Ingrid Steiner's calfskin journal right now, Katarina! Master Bookbinder Vaclav Novotny on Celetna Street unlocks his shutters at two o'clock, and his family bound Prague's 1848 folio!""",
        "anchors": [
            "Rest easy beside me, love.",
        ],
    },

    # 292 [SOFT-EROTIC] - Prague Mala Strana Inn Mar 3 night (12h before Old Town Vault unbolts 1712)
    292: {
        "pi_new": (
            "Advancing thirty-one hours and ten minutes to Wednesday night, March 3, 2027 at 10:40 PM CET inside "
            "our timber-beamed Mala Strana inn parlor overlooking floodlit Hradcany Castle twelve hours before "
            "Old Town Vault unbolts, I lay Gabriel's silver pocket watch beside Ingrid's 1996 St. Vitus rubbing, "
            "Vaclav Novotny's 1848-NOV colophon key, and our cream release-phrase card on oak. Stepping into "
            "Gabriel's unhurried warmth after 315 winters of silence, I meet his slow, deeply consenting closeness "
            "before fading cleanly to black into Thursday morning at 7:45 AM CET as Celeste brings a dawn docket strip."
        ),
        "clean_script": """INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (WEDNESDAY, MAR 3, 2027 - 10:40 PM CET)

Warm amber stove glow softens timber beams above Gabriel's silver watch, Novotny's 1848-NOV rubbing, and the cream release-phrase card. Outside, Vltava ice glints beneath floodlit Hradcany arches. Gabriel eases the wool coat cleanly off Katarina's arms, his thumbs tracing the line of her cheekbones with quiet reverence.

GABRIEL
Eleven hours until Staromestska Klenotnice swings its iron doors wide, Katarina, and tonight you stand inside Prague owning the exact truth you carried silent since 1712. You broke Hradcany's vault for a mortal glass-gilder's children, paid three hundred fifteen winters on the run for it, and never once asked a soul for applause.
Shut Jaroslav Cerny's beeswax candles out behind our oak latch until morning, love. Come down onto the quilt beside the warm Bohemian tiles while I unfasten the silk at your throat and kiss every quiet inch from your jaw down to the curve of your breastbone. Let my hands hold you flush and unhurried against me through the dark; tonight nobody chases you across Charles Bridge ever again.

Katarina arches smoothly against his palm, her fingers sliding across his shoulders as deep, unmasked kisses kindle warm against the winter snow outside.

GABRIEL
Three centuries of flight ended right here in my reach, Katarina Petrova. Stay warm against my skin until Prague dawn strikes the gables.

FADE OUT.

FADE IN:

INT. PRAGUE MALA STRANA INN PARLOR - MORNING (THURSDAY, MAR 4, 2027 - 7:45 AM CET / 1:45 AM EST)

Sharp Thursday daylight stripes two hot Czech coffee mugs as censured Celeste steps crisply inside waving an overnight Lake Geneva docket strip.

CELESTE
Drink fast and skip pleasantries, both of you; two hours and fifteen minutes until ten sharp! At midnight Alpine time, Jaroslav Cerny filed formal statutory notice requiring Arch-Notary Milada Kolarova to carry BOTH her steel-locked 1712 Golden Bull Seal AND your original 1712 Crimson Breakage Warrant straight into Staromestska Klenotnice! He loaded the charter override seals in broad daylight before coffee even boiled!

GABRIEL
Good. We already knew Milada guarded both pieces, and the written release phrase sits right here dry beside Novotny's 1848-NOV key and Ingrid's four-petal rubbing. Let Jaroslav light every taper in Prague if he likes; honest craft outlasts old vaults. Pull on your wool, Katarina Petrova; at ten sharp we unbolt 1712 in candlelight.""",
        "anchors": [
            "Stay warm against my skin until Prague dawn strikes the gables.",
            "He loaded the charter override seals in broad daylight before coffee even boiled!",
            "at ten sharp we unbolt 1712 in candlelight.",
        ],
    },

    # 303 [FADE-TO-BLACK] - Prague Mala Strana Inn Mar 18 night (35h before Great Vladislav Hall)
    303: {
        "pi_new": (
            "Advancing two days, twenty hours, and ten minutes to Thursday night, March 18, 2027 at 10:50 PM CET "
            "inside our warm Mala Strana inn parlor thirty-five hours before Great Vladislav Hall opens, after "
            "Zurich's Verena von Hallwyl and Bern's Jakob Moser landed cleanly and Savannah's delegation turned "
            "in behind bolted shutters, I lay Gabriel's silver pocket watch beside Marcel's Bay Street flask, "
            "our signed Sunset Clause, and the cream release-phrase card on oak. Turning into Gabriel's quiet "
            "embrace, I let tranquil closeness close the night in a clean fade-to-black into Friday morning at "
            "7:40 AM CET as Helena and censured Celeste knock carrying Henrik Lindholm's pre-conclave schedule."
        ),
        "clean_script": """INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (THURSDAY, MAR 18, 2027 - 10:50 PM CET)

Tile stove light warms Gabriel's watch, Marcel's flask, the Sunset Clause, and our release-phrase card above Charles Bridge lamps. Gabriel sets two glasses aside untasted and wraps his arms around Katarina's waist.

GABRIEL
Look down those Charles Bridge lamps, Katarina: every harbor we stood beside since November is sleeping safely beneath this same Prague roof, wholly free, and not a single soul in this inn holds a secret escape ticket anymore.
Leave Ludvik Kral's Alpine wire and Ondrej Barta's courtroom outside our latch tonight, love. Five centuries running from Bohemia ended inside a room neither of us ever wishes to leave. Come sit beside the warm stove with me, let my hand rest easy across your shoulder, and share quiet unhurried kisses until Friday light rises over the Vltava.

Katarina lays her palm over his chest, answering his unhurried kiss in serene ember hush.

GABRIEL
Every ally under one roof, every mask long gone, and thirty-five hours until Europe hears the final word from Great Vladislav Hall. Whatever Ondrej Barta and Ludvik Kral bring out of the vaults Saturday morning, we walk in beside Savannah, New Orleans, and Charleston with nothing left to hide. Sleep easy against me until morning, Katarina Petrova.

FADE OUT.

FADE IN:

INT. PRAGUE MALA STRANA INN PARLOR - MORNING (FRIDAY, MAR 19, 2027 - 7:40 AM CET / 2:40 AM EDT)

Friday sun stripes coffee mugs as Helena and Celeste step inside holding Lindholm's schedule.

HELENA
Twenty-six hours until Great Vladislav Hall, you two! Verena von Hallwyl and Jakob Moser cleared Geneva's morning roll-call beside Mathilde von Sternberg, Harriet Hollis already walked Charles Bridge at six sharp carrying her scuffed steel thermos checking her own audit margins, and Marcel wired that Savannah's whole circle is staying awake live beside Forsyth Square's speaker! Camille and Ingrid are double-checking every brass seal before noon.

CELESTE
And Bern's engineers just locked the mandatory pre-conclave technical audio check on Hradcany's Vladislav Terrace for seven-fifty sharp tonight! Every elder, every Swiss assessor, Neutral Observer Gruber, Ondrej Barta, AND Ludvik Kral's Alpine wire meet face-to-face at dusk ahead of tomorrow's final bell.""",
        "anchors": [
            "Sleep easy against me until morning, Katarina Petrova.",
            "Harriet Hollis already walked Charles Bridge at six sharp",
            "meet face-to-face at dusk ahead of tomorrow's final bell.",
        ],
    },

    # 319 [SOFT-EROTIC] - Savannah upstairs gallery Apr 2 spring night (jasmine breeze, blank journal, zero clocks)
    319: {
        "pi_new": (
            "Advancing twelve hours and ten minutes to warm Friday spring night, April 2, 2027 at 10:30 PM EDT "
            "inside our shutter-cracked Forsyth Square upstairs gallery where jasmine breeze drifts softly over "
            "Ingrid's blank linen journal, the redeemed October 1919 letter, our solid brass house key, and "
            "Gabriel's closed silver pocket watch, I step unhurriedly into Gabriel's arms with zero clocks, "
            "zero aliases, and zero European summons waiting beyond sunrise. Welcoming luminous spring intimacy "
            "in deep consenting adult parity, I let the night close in a crisp HBO fade-to-black straight into "
            "golden Saturday morning, April 3, 2027 at 8:15 AM EDT over black chicory coffee and yellow jasmine."
        ),
        "clean_script": """INT. FORSYTH SQUARE UPSTAIRS GALLERY - SPRING NIGHT (FRIDAY, APR 2, 2027 - 10:30 PM EDT)

April jasmine breeze stirs moonlight across Ingrid's blank linen journal, the 1919 letter, our brass key, and Gabriel's watch. Gabriel slips dark silk off Katarina's shoulders.

GABRIEL
Listen to Forsyth Square outside those half-open shutters, Katarina. Not one diplomatic phone humming on oak, not one dawn rail ticket tucked inside a wool coat, and two hundred blank linen pages waiting on our desk with zero ink owed to Europe.
Step into the moonlight beside the bed and let the jasmine wind cool your shoulders while my hands warm everything else. I want to unpin your hair slowly, kiss the hollow behind your ear and down the pale line of your shoulder, feeling every honest scar from Tybee, Vienna, and Bayou St. John under my palms without a single morning deadline waiting past sunrise. Move slow with me beneath these open shutters, love; we have the whole spring night and every century after it completely free.

Moonlight washes warm linen as deep, unhurried kisses answer the Georgia breeze in radiant parity.

GABRIEL
Zero velvet armor, zero fire escapes left anywhere in our world, Katarina Petrova, and not a single European seal left on our table or waiting past sunrise. Stay wrapped warm around me until April sunrise fills our window.

FADE OUT.

FADE IN:

INT. FORSYTH SQUARE UPSTAIRS GALLERY - SPRING MORNING (SATURDAY, APR 3, 2027 - 8:15 AM EDT)

April sun stripes two chicory mugs beside yellow spring jasmine atop Gabriel's closed silver watch.

GABRIEL
Good morning, love. Coffee is dark, zero dispatch bells rang before eight-fifteen, and Helena already slipped fresh yellow jasmine from Bull Street right through our unlocked front latch with one penciled note: 'Five-thirty sharp on your porch for Ingrid's send-off, Bill Evans queued, Camille live from New Orleans at six.' Listen how remarkably quiet this old gallery gets once neither of us has to watch a harbor clock ever again. Drink slow in the sunlight beside me, Katarina; tonight six twilight bells close the whole circle right where we began.""",
        "anchors": [
            "Stay wrapped warm around me until April sunrise fills our window.",
            "tonight six twilight bells close the whole circle right where we began.",
        ],
    },
}


def main() -> None:
    beats_path = WORLD_DIR / "beats.jsonl"
    ws_path = WORLD_DIR / "world_state.json"

    beats = [json.loads(ln) for ln in beats_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(beats) == 320, f"Expected 320 beats, got {len(beats)}"
    by_id = {b["beat_id"]: b for b in beats}
    modified_beats: set[int] = set()

    # 1. Apply targeted surgical edits FIRST (exact verbatim matches)
    for bid, spec in sorted(TARGETED_EDITS.items()):
        b = by_id[bid]
        for old, new in spec.get("pi") or []:
            b["player_input"] = must_replace(b["player_input"], old, new, f"Beat {bid} player_input")
        for old, new in spec.get("sc") or []:
            raw = b["beat_json"]["screenplay_beat"]["script"]
            b["beat_json"]["screenplay_beat"]["script"] = must_replace(raw, old, new, f"Beat {bid} script")
        modified_beats.add(bid)

    # 2. Apply full rewrites for all 23 intimate beats, preserving every inline state_change block verbatim
    for bid, spec in sorted(INTIMATE_REWRITES.items()):
        b = by_id[bid]
        b["player_input"] = spec["pi_new"]
        old_script = b["beat_json"]["screenplay_beat"]["script"]
        blocks = extract_state_change_blocks(old_script)
        new_script = attach_state_changes(spec["clean_script"], blocks, spec["anchors"], f"Beat {bid} intimate")
        b["beat_json"]["screenplay_beat"]["script"] = new_script
        modified_beats.add(bid)

    # 2b. Update Beat 256 scene_title to remove "Four Seasons" meta-leak
    tm256 = (by_id[256].get("beat_json") or {}).get("turn_metadata") or {}
    if tm256.get("scene_title") == "Six Bells Across Four Seasons" or by_id[256].get("scene_title") == "Six Bells Across Four Seasons":
        tm256["scene_title"] = "Six Bells Across Two Continents"
        by_id[256]["scene_title"] = "Six Bells Across Two Continents"
        modified_beats.add(256)

    # 3. Apply global diegetic meta-leak scrubber across ALL 320 beats (both player_input and script outside JSON)
    for b in beats:
        bid = b["beat_id"]
        old_pi = b["player_input"]
        new_pi = scrub_prose_meta_leaks(old_pi, is_player_input=True)
        old_sc = b["beat_json"]["screenplay_beat"]["script"]
        new_sc = scrub_script_preserving_json(old_sc)
        if new_pi != old_pi or new_sc != old_sc:
            b["player_input"] = new_pi
            b["beat_json"]["screenplay_beat"]["script"] = new_sc
            modified_beats.add(bid)

    # 4. Recompute clean_script, inline_state_changes, visible_words, total_words_with_notes
    #    and validate strict bounds on every modified beat!
    under_350: list[tuple[int, int]] = []
    for bid in sorted(modified_beats):
        b = by_id[bid]
        raw_script = b["beat_json"]["screenplay_beat"]["script"]
        clean_script, inline_changes, parse_errs = extract_inline_state_changes(raw_script)
        assert not parse_errs, f"Beat {bid} inline JSON parse errors: {parse_errs}"
        assert len(inline_changes) == len(b.get("inline_state_changes") or []), (
            f"Beat {bid} state_change count drift: {len(inline_changes)} vs {len(b.get('inline_state_changes') or [])}"
        )

        # Mechanical anti-slop & dash checks
        assert "\u2014" not in clean_script and "\u2013" not in clean_script, f"Beat {bid} dash in clean_script"
        assert "\u2014" not in b["player_input"] and "\u2013" not in b["player_input"], f"Beat {bid} dash in player_input"
        cliches = [m.group(0) for m in STOCK_CLICHE_RE.finditer(clean_script)]
        assert not cliches, f"Beat {bid} stock cliche detected: {cliches}"
        bare_hits = len(
            re.findall(
                r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|heels?|palm|neck|back)\b",
                clean_script,
                re.I,
            )
        )
        assert bare_hits < 2, f"Beat {bid} bare body part tic >= 2: {bare_hits}"

        wc = len(clean_script.split())
        dr = _estimate_dialogue_ratio(clean_script)
        if wc < 350 or wc > 500:
            under_350.append((bid, wc))
        if bid in INTIMATE_REWRITES:
            assert 350 <= wc <= 500, f"Beat {bid} intimate visible_words={wc} out of [350, 500]"
            assert dr >= 0.80, f"Beat {bid} intimate dialogue_ratio={dr} < 0.80"

        b["clean_script"] = clean_script
        b["inline_state_changes"] = inline_changes
        b["parse_errors"] = []
        b["visible_words"] = wc
        b["total_words_with_notes"] = len(json.dumps(b["beat_json"]).split()) + len((b.get("raw_thinking") or "").split())

    if under_350:
        print(f"[INFO] Non-intimate beats slightly outside [350, 500] after scrubbing: {under_350}")

    # 5. Global zero-defect check across ALL 320 beats before writing!
    seen_12: dict[str, list[int]] = collections.defaultdict(list)
    meta_forbidden = re.compile(
        r"\b(?:"
        r"Beat\s+(?:\d+|One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Twenty|Thirty|Forty|Fifty|Sixty|Seventy|Eighty|Ninety)[A-Za-z0-9'-]*|"
        r"Season\s+(?:One|Two|Three|Four|Five|[1-5])(?:'s)?|"
        r"(?:three|four|five)\s+seasons|"
        r"Exception\s+(?:One|Two)|"
        r"three\s+hundred\s+(?:six|twelve|twenty)\s+days|"
        r"two\s+hundred\s+(?:and\s+)?(?:fifty-six|seventy-two|eighty(?:-eight)?)\s+beats|"
        r"Aunt\s+Ingrid|"
        r"trg_[a-z0-9_]+"
        r")\b",
        re.I,
    )
    for b in beats:
        bid = b["beat_id"]
        for fld in ("player_input", "clean_script"):
            txt = b[fld]
            for m in meta_forbidden.finditer(txt):
                span_ctx = txt[max(0, m.start() - 15) : min(len(txt), m.end() + 25)]
                # Allow legitimate English verb phrases ("beat six thirty-six", "beat seven Austrian bankers")
                if re.search(r"\bbeat\s+(?:six\s+thirty-six|seven\s+Austrian)", span_ctx):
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

    # 7. Update world_state.json (npc_gabriel.age = 280, clean stray dashes if any)
    ws_text = ws_path.read_text(encoding="utf-8")
    ws_text = ws_text.replace("\u2014", ", ").replace("\u2013", "-")
    ws_obj = json.loads(ws_text)
    if "npc_gabriel" in (ws_obj.get("entities") or {}):
        ws_obj["entities"]["npc_gabriel"].setdefault("state", {})["age"] = 280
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
