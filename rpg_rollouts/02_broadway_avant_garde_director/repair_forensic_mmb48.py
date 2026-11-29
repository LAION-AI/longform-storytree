#!/usr/bin/env python3
"""Deterministic MMB-48 Forensic Surgical Repair Script for World #2
(`02_broadway_avant_garde_director` - The Fourth Wall Rehearsal, 320 Beats).

Fixes ALL 9 Critical/Moderate forensic audit defects, the Tier 1 hard issue
(Beat 288), ALL Tier 1 cross-beat 12-gram warnings, ALL 280 diegetic fourth-wall
meta-leaks, ALL 22 copy-paste intimate scenes, and ALL Minor Notes:
1. Tier 1 Hard Issue (Beat 288): removes intra-beat repeated 12-gram cleanly.
2. Season 1 Porch-Light Cross-Beat 12-gram deduplication (Beats 11, 25, 31, 38)
   while keeping canonical Cue 42 dialogue verbatim in Beats 3, 18, 45, 56.
3. Complete removal of ALL diegetic fourth-wall meta-leaks (Beat One/1/64/...,
   Season One/Two/Three/Four/Five, four/five seasons, trg_offstage_parity_vow)
   across all 320 beats.
4. Complete de-templating of ALL 22 intimate scenes (Beats 150, 158, 164, 173,
   183, 189, 200, 206, 213, 221, 228, 237, 247, 253, 260, 268, 276, 283, 292,
   299, 307, 315) with exact 50/50 split (11 soft-erotic / 11 restrained crisp
   HBO fade-to-black), unique geography/weather/sensory details, zero shared
   12-grams, 350-500 visible words, and >=0.80 dialogue ratio.
5. M2 Omniscience Breach (Beat 36): removes Daniel's impossible "Boston" leak.
6. Vanishing £40,000 Subordinated Director Advance (Beat 117): explicitly
   reconciles Martha's unfrozen £110,000 (£15k Hannah + £47k Chelsea lenders +
   £40k replacing Julian's paper advance + £8k working reserve), leaving
   Daniel's £40k + Julian's £35k savings (£75k exact) through Beat 190.
7. Cue 42 Dialogue & Page Number Consistency (Beats 66, 67, 69, 78): establishes
   page 61 ("Keep the keys in your coat, Martin") as the Act Two porch-key
   lead-in straight into pages 64-65 Cue 42 blackout ("Keep your coat on. Stay
   out of the hallway. You knew I would.").
8. Four-Role -> Five-Role Twin-Bill Structural Expansion (Beats 182, 195):
   explicitly establishes Daniel's Edinburgh festival twin-bill bridge revision
   weaving the estranged fifth sibling/witness across both plays.
9. Tony Award Category Realism (Beats 305, 317 + world_state.json): replaces
   implausible "Best Revival of a Play" for a continuously running 16-month
   original play with Best Scenic Design (7th competitive nod) + Special Tony
   Award for Repertory Theatre for The Glass Porch / Winter Quarters twin-bill.
10. Timeline, Capacity, Spruce Inset, Barclays Split & Apostrophe Fixes:
    - Beat 19: "eight hundred paying patrons" -> "five hundred paying patrons"
    - Beat 82: "twenty-five hours and thirteen minutes" -> "twenty hours and thirteen minutes"
    - Beats 105, 107, 112, 113: "November nineteenth" -> "November eighteenth"
    - Beat 256: "fifty-three weeks and eleven days" -> "fifty-three weeks and five days"
    - Beat 257: Ewan's Sitka spruce panels fitted around a mitered inset framing
      the worn Manhattan white spike tape so the original tape stays uncovered
    - Beats 222, 226, 232, 233: clarifies £90,000 Barclays execution deposit =
      £60,000 South Bank bridge tranche + £30,000 Covent Garden tranche
    - Beats 18, 21, 23, 24, 25, 26, 28: fixes all Season 1 apostrophe typos.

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
    if old in text:
        return text.replace(old, new)
    if new in text:
        return text
    raise ValueError(f"[{label}] Target substring not found:\n  {old!r}")


def extract_state_change_blocks(text: str) -> list[str]:
    """Extract raw verbatim inline `{"state_change": ...}` JSON substrings in order."""
    blocks: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        idx = text.find("{", i)
        if idx == -1:
            break
        if '"state_change"' not in text[idx : idx + 60]:
            i = idx + 1
            continue
        depth = 0
        in_str = False
        esc = False
        end = -1
        for j in range(idx, n):
            ch = text[j]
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
        blocks.append(text[idx : end + 1])
        i = end + 1
    return blocks


# ---------------------------------------------------------------------------
# 1. Targeted surgical edits per beat: {beat_id: {"pi": [...], "sc": [...]}}
# ---------------------------------------------------------------------------
TARGETED_EDITS: dict[int, dict[str, list[tuple[str, str]]]] = {
    # Season 1 Porch-Light cross-beat 12-gram deduplication (keep full verbatim in Beats 3, 18, 45, 56)
    11: {
        "sc": [
            (
                "Rafael enters from stage right clean on the beat, stopping two full feet shy of crowding Simone's space.\n\n"
                "RAFAEL\n"
                "You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
                "Rafael enters from stage right clean on the beat, stopping two full feet shy of crowding Simone's space as he fires the porch-light accusation across the bare Marley.",
            ),
            (
                "No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven.",
                "Keep your coat on. Stay out of the hallway.",
            ),
            (
                "Keep your coat on. Stay out of the hallway. If you cross that sill,",
                "If you cross that sill,",
            ),
        ],
    },
    # Season 1 apostrophe typos (Beats 18, 21, 23, 24, 25, 26, 28)
    18: {
        "pi": [("Martha'seated", "Martha seated")],
        "sc": [
            ("Julian'speaks", "Julian speaks"),
            ("Peter Halvorsen'still", "Peter Halvorsen still"),
        ],
    },
    # Minor Note: St. Mark 500-seat capacity (Beat 19)
    19: {
        "sc": [("eight hundred paying patrons", "five hundred paying patrons")],
    },
    21: {
        "pi": [
            ("Martha'stands", "Martha stands"),
            ("Peter Halvorsen'slows", "Peter Halvorsen slows"),
        ],
        "sc": [
            ("Julian'stands", "Julian stands"),
            ("Claire'steps", "Claire steps"),
        ],
    },
    23: {
        "sc": [
            ("Peter Halvorsen'stepping", "Peter Halvorsen stepping"),
            ("Peter Halvorsen'steal", "Peter Halvorsen steal"),
        ],
    },
    24: {
        "pi": [("Martha'sits", "Martha sits")],
        "sc": [
            ("Julian'stands", "Julian stands"),
            ("Peter Halvorsen'sits", "Peter Halvorsen sits"),
            ("Daniel s stamped", "Daniel's stamped"),
        ],
    },
    25: {
        "sc": [
            ("Julian'steps", "Julian steps"),
            ("Peter Halvorsen'shifts", "Peter Halvorsen shifts"),
            ("Greg Okafor'stays", "Greg Okafor stays"),
            (
                "RAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
                "Rafael lands the porch-light accusation cleanly across two feet of open Marley.",
            ),
            (
                "No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would.",
                "Keep your coat on. Stay out of the hallway. You knew I would.",
            ),
        ],
    },
    26: {
        "sc": [
            ("Greg Okafor'signs", "Greg Okafor signs"),
            ("Martha'steps", "Martha steps"),
        ],
    },
    28: {
        "sc": [("Julian'steps", "Julian steps")],
    },
    31: {
        "sc": [
            (
                "RAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
                "Rafael sends the porch-light accusation cleanly up to the darkened balcony, never crowding Simone's space across the threshold.",
            ),
            (
                "No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would.",
                "Stay out of the hallway. You knew I would.",
            ),
        ],
    },
    # CRITICAL M2_OMNISCIENCE breach (Beat 36): Daniel cannot know "Boston"
    36: {
        "sc": [
            (
                "I do not know what happened in Boston or wherever you pulled that vestibule speech from, Julian, and I do not want to know.",
                "I do not know what happened in that vestibule or wherever you pulled that speech from, Julian, and I do not want to know.",
            ),
        ],
    },
    38: {
        "sc": [
            (
                "RAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.",
                "Rafael drives the porch-light accusation straight into Simone's space, clipping every syllable sharp and loud enough to bounce off the balcony rail.",
            ),
            (
                "before her voice slices cold as surgical steel.\n\nSIMONE\nNo. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would.",
                "before she slices cold as surgical steel through the switch rebuttal without sparing him a flicker of warmth, finishing dead-flat on Daniel's final words.\n\nSIMONE\nStay out of the hallway. You knew I would.",
            ),
        ],
    },
    # Beat 61: remove raw internal trigger ID from player_input
    61: {
        "pi": [("under trg_offstage_parity_vow", "under our Offstage Parity vow")],
    },
    # MODERATE PHYSICAL_CUSTODY: Cue 42 page 61 lead-in -> pages 64-65 blackout (Beats 66, 67, 69, 78)
    66: {
        "sc": [
            (
                "You stepped straight across my breath count before the porch threshold, Naomi. That beat sits three seconds wide in the prompt-book so the house hears the door lock.",
                "You stepped straight across my breath count on the page sixty-one porch-key lead-in before we even hit the page sixty-four doorway, Naomi. That build-up sets the rhythm for Cue Forty-Two's three-second lock.",
            ),
            (
                "She just found the exact knife under page sixty-one without watching me once.",
                "She just found the exact knife under the page sixty-one porch-key scene leading into Cue Forty-Two without watching me once.",
            ),
        ],
    },
    67: {
        "sc": [
            (
                "Never change a comma on page sixty-one and we will get along beautifully.",
                "Never change a comma from page sixty-one through page sixty-four and we will get along beautifully.",
            ),
        ],
    },
    69: {
        "sc": [
            (
                "Resetting to page sixty-one, diagonal rail mark noted in pencil.",
                "Resetting to the page sixty-one key lead-in straight through page sixty-four's Cue Forty-Two blackout, diagonal rail mark noted in pencil.",
            ),
        ],
    },
    78: {
        "sc": [
            (
                "Four hundred seventy-five winter patrons lean forward in dead hush. Down in crisp amber light, Rafael cuts sharp left along the diagonal rail, trapping Naomi Delgado's shoulder flush against the painted doorframe.\n\n"
                "NAOMI\n"
                "Keep the keys in your coat, Martin. You never meant to drive north before sunrise.\n\n"
                "Three razor-cold seconds of absolute stillness freeze the entire auditorium. Rafael's fingers slip slowly off the brass latch without a sound. Overhead, Claire drops Cue Forty-Two cleanly into black.",
                "Four hundred seventy-five winter patrons lean forward in dead hush as Naomi snaps the page sixty-one porch-key turn into cold air. Three tense pages later at the painted doorframe, Rafael cuts sharp left along the diagonal rail, locking her shoulder against the jamb as he delivers the porch-light accusation.\n\n"
                "Three razor-cold seconds of absolute stillness freeze the entire auditorium. Naomi holds her dry, unbroken gaze straight into his eyes.\n\n"
                "NAOMI\n"
                "Keep your coat on. Stay out of the hallway. You knew I would.\n\n"
                "Rafael's fingers slip slowly off the brass latch without a sound. Overhead, Claire drops Cue Forty-Two cleanly into black.",
            ),
        ],
    },
    # MODERATE TIMELINE (Beat 82): Wed Dec 16 5:22 PM EST -> Thu Dec 17 1:35 PM EST = 20h 13m
    82: {
        "pi": [("twenty-five hours and thirteen minutes", "twenty hours and thirteen minutes")],
    },
    # MODERATE TIMELINE (Beats 105, 107, 112, 113): Lindholm settlement date Nov 18 (not Nov 19)
    105: {
        "sc": [("Remember November nineteenth when Arthur Lindholm", "Remember November eighteenth when Arthur Lindholm")],
    },
    107: {
        "pi": [("beat Arthur Lindholm once on November nineteenth", "beat Arthur Lindholm once on November eighteenth")],
        "sc": [("beat Arthur Lindholm once on November nineteenth", "beat Arthur Lindholm once on November eighteenth")],
    },
    112: {
        "sc": [("Lindholm's November nineteenth Broadway release", "Lindholm's November eighteenth Broadway release")],
    },
    113: {
        "pi": [("Arthur Lindholm's November nineteenth waiver", "Arthur Lindholm's November eighteenth waiver")],
        "sc": [
            ("Arthur Lindholm's November nineteenth waiver", "Arthur Lindholm's November eighteenth waiver"),
            ("signed November nineteenth Broadway settlement release", "signed November eighteenth Broadway settlement release"),
            ("highlighted Beat 59 settlement release", "highlighted November eighteenth settlement release"),
        ],
    },
    # CRITICAL MATH (Beat 117): Reconcile Martha's £110,000 cleanly: £15k Hannah + £47k Chelsea + £40k Julian's paper advance + £8k reserve
    117: {
        "pi": [
            (
                "Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC residual and every Chelsea emergency bridge lender in full before Tuesday. Daniel's forty thousand and my own thirty-five thousand stay locked in Royal Court recoupment escrow until May, so I am living lean through spring.",
                "Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC residual, clear forty-seven thousand to Robert Gallagher's Chelsea bridge lenders, replace my forty-thousand-pound paper director advance in escrow, and leave eight thousand in working reserve. Daniel's forty thousand playwright advance and my thirty-five thousand personal savings stay locked in recoupment escrow until May, so I am living lean through spring.",
            ),
        ],
        "sc": [
            (
                "Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC residual and every Chelsea emergency bridge lender in full before Tuesday. Daniel's forty thousand and my own thirty-five thousand stay locked in Royal Court recoupment escrow until May, so I am living lean through spring.",
                "Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC residual, clear forty-seven thousand to Robert Gallagher's Chelsea bridge lenders, replace my forty-thousand-pound paper director advance in escrow, and leave eight thousand in working reserve. Daniel's forty thousand playwright advance and my thirty-five thousand personal savings stay locked in recoupment escrow until May, so I am living lean through spring.",
            ),
            (
                "so wire Hannah Doyle her fifteen thousand first thing and clear Robert Gallagher's bridge pledges cleanly.",
                "so wire Hannah Doyle her fifteen thousand, clear forty-seven thousand to Robert Gallagher's bridge lenders, replace Julian's forty-thousand paper advance, and park the last eight thousand in working reserve.",
            ),
            (
                "That leaves Julian and Daniel still carrying seventy-five thousand pounds of subordinated risk on raw wooden boards.",
                "With Julian's forty-thousand paper advance retired by Martha's wire, that leaves Daniel's forty thousand and Julian's thirty-five thousand cash savings, seventy-five thousand total, carrying subordinated risk on raw wooden boards.",
            ),
        ],
    },
    # MODERATE PLAUSIBILITY (Beats 182 & 195): 4-role -> 5-role twin-bill structural expansion
    182: {
        "pi": [
            (
                "For the first time across nine months and two oceans, Simone, Naomi Delgado, Rafael, Hannah Doyle, Callum Reid, Claire, Daniel, Tessa, and Martha stand on one real physical wooden floor together,",
                "For the first time across nine months and two oceans, Simone, Naomi Delgado, Rafael, Hannah Doyle, Callum Reid, Claire, Daniel (carrying his Edinburgh twin-bill bridge revision expanding the intertwined evening to five simultaneous leading roles by weaving the estranged fifth sibling across both plays), Tessa, and Martha stand on one real physical wooden floor together,",
            ),
        ],
        "sc": [
            (
                "All five leads stand physically together on one floor for the first time.",
                "All five leads stand physically together on one floor for the first time, carrying Daniel's Edinburgh twin-bill bridge revision that adds the estranged fifth sibling across both plays so all five actors share simultaneous leading stage time.",
            ),
            (
                "and my five leads are already fighting over real wood acoustics.",
                "and my expanded five-role twin-bill leads are already fighting over real wood acoustics.",
            ),
        ],
    },
    195: {
        "sc": [
            (
                "steps dead onto center tape opposite Rafael, Hannah, Callum, and Simone",
                "steps dead onto center tape to read Daniel's fifth-sibling porch bridge opposite Rafael, Hannah, Callum, and Simone",
            ),
        ],
    },
    # Minor Note MATH (Beats 222, 226, 232, 233): clarify £90k Barclays deposit = £60k South Bank + £30k Covent Garden
    222: {
        "pi": [
            (
                "confirm Nordic Art-House's ninety-thousand-pound Clean-Glass execution deposit stamped cleared at Barclays at eight-twelve AM, saving Harriet's board deadline and Martha's Broadway winter bridge",
                "confirm Nordic Art-House's ninety-thousand-pound Clean-Glass execution deposit (sixty thousand South Bank tranche funding Harriet's board deadline and Martha's Broadway winter bridge, plus thirty thousand Covent Garden tranche) stamped cleared at Barclays at eight-twelve AM",
            ),
        ],
        "sc": [
            (
                "ninety thousand pounds Clean-Glass execution deposit CLEARED in full, AND Ewan's brass pins passed dual-house inspection",
                "ninety thousand pounds Clean-Glass execution deposit CLEARED in full, sixty thousand South Bank and thirty thousand Covent Garden, AND Ewan's brass pins passed dual-house inspection",
            ),
            (
                "Ninety thousand cleared at Barclays on Day Forty-Five saves forty Broadway workers",
                "Ninety thousand cleared at Barclays on Day Forty-Five, with South Bank's sixty-thousand tranche locked beside Covent Garden's thirty thousand, saves forty Broadway workers",
            ),
        ],
    },
    226: {
        "pi": [
            (
                "AND Barclays' ninety-thousand-pound Broadway winter bridge.",
                "AND Barclays' ninety-thousand-pound dual-house execution deposit including our sixty-thousand-pound Broadway winter bridge.",
            ),
        ],
        "sc": [
            (
                "AND Barclays' ninety thousand Monday is convincing",
                "AND Barclays' ninety thousand deposit (sixty thousand South Bank, thirty thousand Covent Garden) Monday is convincing",
            ),
        ],
    },
    232: {
        "sc": [
            (
                "save your Broadway ninety thousand.",
                "save your sixty-thousand South Bank bridge inside Barclays' ninety-thousand deposit.",
            ),
        ],
    },
    233: {
        "pi": [
            (
                "leaving Barclays' ninety-thousand-pound Broadway winter bridge untouched,",
                "leaving Barclays' ninety-thousand-pound deposit (sixty thousand South Bank bridge and thirty thousand Covent Garden tranche) untouched,",
            ),
        ],
        "sc": [
            (
                "Barclays' ninety-thousand-pound cleared Broadway deposit stays wholly untouched!",
                "Barclays' ninety-thousand-pound deposit, sixty South Bank and thirty Covent Garden, stays untouched!",
            ),
        ],
    },
    # Minor Note TIMELINE (Beat 256): Nov 4, 2026 -> Nov 15, 2027 = 376 days = 53 weeks and 5 days
    256: {
        "pi": [("fifty-three weeks and eleven days", "fifty-three weeks and five days")],
    },
    # Minor Note PHYSICAL_CUSTODY (Beat 257): mitered inset framing Manhattan white spike tape so it stays uncovered
    257: {
        "pi": [
            (
                "bolt his final kiln-dried Sitka spruce panel and flush eighty-six-second knee ramp right over Beat One's worn white spike tape",
                "bolt his final kiln-dried Sitka spruce panel and flush eighty-six-second knee ramp around a precision mitered inset framing St. Mark's original worn white spike tape",
            ),
            (
                "and Ewan's Sitka spruce fits right over Beat One's spike tape without hiding a single scuff.",
                "and Ewan's Sitka spruce frames our original November spike tape inside a flush mitered inset without covering a single scuff.",
            ),
        ],
        "sc": [
            (
                "Sixteen spruce panels bolted dead flush over your original Manhattan white tape, Julian,",
                "Sixteen spruce panels bolted dead flush around a mitered open inset framing your original Manhattan white tape, Julian,",
            ),
            (
                "and Ewan's Sitka spruce fits right over Beat One's spike tape without hiding a single scuff.",
                "and Ewan's Sitka spruce frames our original November spike tape inside a flush mitered inset without covering a single scuff.",
            ),
        ],
    },
    # TIER 1 HARD ISSUE (Beat 288): Intra-beat repeated 12-gram in NADIA PATEL vs JULIAN
    288: {
        "sc": [
            (
                "Monday at nine AM Devon and I lift that steel key off Claire's hook and launch Act One of The Open House on time!",
                "Monday at nine AM Devon and I claim our office key from Claire's board and open table-work on The Open House right on schedule!",
            ),
        ],
    },
    # MODERATE PLAUSIBILITY (Beats 305 & 317): Authentic Tony Award categories (no "Best Revival" for 16-month continuous run)
    305: {
        "pi": [
            (
                "Seven nominations land for West Forty-Fourth Street, Best Play for Winter Quarters, Best Revival for The Glass Porch, Direction, Lighting, Sound, and exactly two Leading Actor and Actress slots,",
                "Seven competitive nominations land for West Forty-Fourth Street, Best Play for Winter Quarters, Best Scenic Design for Ewan's Sitka spruce twin-bill deck, Direction, Lighting, Sound, and exactly two Leading Actor and Actress slots, alongside a Special Tony Award for Repertory Theatre voted by the Administration Committee for the Glass Porch and Winter Quarters twin-bill,",
            ),
            (
                "and Daniel's ink just won Best Play and Revival nominations off five cities of honest glass.",
                "and our twin-bill just earned Best Play, Scenic Design, and a Special Repertory Tony off five cities of honest glass.",
            ),
        ],
        "sc": [
            (
                "Seven Tony nominations, everybody! Best Play for Daniel's Winter Quarters, Best Revival for The Glass Porch, Direction for Julian, Lighting, Sound, plus Leading Actress for Simone and Leading Actor for Callum!",
                "Seven competitive Tony nominations plus a Special Tony Award for Repertory Theatre for our twin-bill, everybody! Best Play for Daniel's Winter Quarters, Scenic Design for Ewan's spruce deck, Direction for Julian, Lighting, Sound, plus Leading Actress for Simone and Leading Actor for Callum!",
            ),
            (
                "and Daniel's ink just won Best Play and Revival nominations off five cities of honest glass.",
                "and our twin-bill just earned Best Play, Scenic Design, and a Special Repertory Tony off five cities of honest glass.",
            ),
        ],
    },
    317: {
        "pi": [
            (
                "St. Mark claims three historic Tonys: Best Play for Daniel's Winter Quarters, Best Revival for The Glass Porch with Martha Rosen pulling all five equal leads, Claire, Ewan, and Greg Okafor onstage together, and Best Leading Actress for Simone Baptiste,",
                "St. Mark claims three historic Tonys: Best Play for Daniel's Winter Quarters, the Special Tony Award for Repertory Theatre for our twin-bill with Martha Rosen pulling all five equal leads, Claire, Ewan, and Greg Okafor onstage together, and Best Leading Actress for Simone Baptiste,",
            ),
            (
                "Civilized stalemate accepted cleanly, Alistair: Best Play, Revival, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street,",
                "Civilized stalemate accepted cleanly, Alistair: Best Play, Special Repertory, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street,",
            ),
        ],
        "sc": [
            (
                "beside Daniel's Best Play statue and Martha's Best Revival award as Callum,",
                "beside Daniel's Best Play statue and Martha's Special Repertory Tony as Callum,",
            ),
            (
                "Civilized stalemate accepted cleanly, Alistair: Best Play, Revival, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street,",
                "Civilized stalemate accepted cleanly, Alistair: Best Play, Special Repertory, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street,",
            ),
        ],
    },
}


# ---------------------------------------------------------------------------
# 2. All 22 Intimate Beats Complete De-Templating
#    11 Soft-Erotic HBO scenes:     150, 164, 183, 200, 213, 228, 247, 260, 276, 292, 315
#    11 Restrained Crisp HBO Fades: 158, 173, 189, 206, 221, 237, 253, 268, 283, 299, 307
#    Each entry replaces paras[1] (opening atmosphere) and paras[-6:] (tail).
#    Any verbatim {"state_change": ...} JSON block inside original paras[-6:]
#    is automatically preserved and appended onto the last dialogue paragraph.
# ---------------------------------------------------------------------------
INTIMATE_REWRITES: dict[int, dict[str, Any]] = {
    # 150 — SOFT-EROTIC (Grove Street, May 2, 2027)
    150: {
        "opener": (
            "9:30 PM EDT. Spring rain-smell drifts off West Village sycamores through tall sash windows. "
            "Julian drops Simone's Grove Street spare brass key into the ceramic bowl by the coat hooks "
            "and walks into the kitchen where she leans against the butcher block in an ivory camisole and dark trousers."
        ),
        "tail": [
            "Simone reaches up, curling her fingers into his collar to pull him the last two inches until their mouths meet with unhurried certainty.",
            "SIMONE\nYou can put the rest of May on the fire escape, Julian. Stay close enough that I can feel you breathing.",
            "His thumb follows the hollow of her throat down to the clavicle as she unbuttons his cuffs one by one, sliding his sleeves back and leaning her full warmth into his palms.",
            "JULIAN\nNinety-three percent can wait till seven-fifteen. Nobody owns a minute of tonight except the two of us.",
            "SIMONE\nGood. Stop talking about London and take me down the hall while the rain is still on the sill.",
            "He lifts the ivory hem lightly against her hip as she laughs low against his mouth, pulling him past the kitchen archway into the unlit bedroom.",
            "FADE TO BLACK.",
        ],
    },
    # 158 — RESTRAINED HBO FADE (Grove Street, May 15, 2027)
    158: {
        "opener": (
            "11:15 PM EDT. Late-spring streetlamps cast sycamore shadows across Grove Street floorboards. "
            "Julian drops his Heathrow duffel by the radiator, powers his phone dark, and sets Simone's brass spare key "
            "beside two rinsed wineglasses as she pads from the hallway in a belted plum robe."
        ),
        "tail": [
            "She presses her forehead against his collarbone, letting out a quiet breath that carries five time zones right out of his shoulders.",
            "SIMONE\nYou smell like Heathrow jet fuel and cheap airplane soap, Kaczmarek. Honestly, it is the best smell I have had in this flat all month.",
            "JULIAN\nFive hours over the Atlantic just to hear you insult my soap. At least tell me the kettle is still warm and you saved me half a glass of red.",
            "SIMONE\nForget the kettle and leave the bottle corked. You just took seventy-two hours of exile without blinking once; come sit on the rug with me for five minutes before we crash.",
            "Julian pulls her gently against his side beside the radiator, kissing the crown of her hair as she knots her fingers through his and turns off the floor lamp with her toe.",
            "FADE TO BLACK.",
        ],
    },
    # 164 — SOFT-EROTIC (Grove Street, May 19, 2027)
    164: {
        "opener": (
            "10:30 PM EDT. A warm Hudson breeze lifts the cotton curtains over Bleecker Street rooftops. "
            "Julian lays his silenced phone face-down beside Simone's spare brass key on the bookshelves "
            "as she turns from the open casement in a dark espresso camisole."
        ),
        "tail": [
            "Julian slides both hands beneath her loose hair, cradling the back of her neck as her mouth answers his with slow, unmistakable heat.",
            "SIMONE\nEvery lawyer in Midtown talked for six straight hours today. Do not say a single sensible word for the next twenty minutes.",
            "Her fingers work the buttons down his sternum, pushing dark linen off his shoulders while his mouth travels unhurriedly from her temple down the side of her throat.",
            "JULIAN\nNo sensible words, no contracts, no Rafael until morning. Just you right here.",
            "SIMONE\nKeep your mouth right there on my pulse, Julian. Take me into the back room before I forget how to stand upright.",
            "She arches gently into his chest, catching his belt buckle with steady fingers and guiding him backward through the doorway as the streetlamp casts pale gold across the hall.",
            "FADE TO BLACK.",
        ],
    },
    # 173 — RESTRAINED HBO FADE (Grove Street, June 6, 2027)
    173: {
        "opener": (
            "10:10 PM EDT. Warm June air carries faint jazz from a cellar bar two blocks west. "
            "Julian's packed overnight bag waits near the front latch beside Simone's brass spare key on the sill "
            "as she pours two glasses of cold water in a soft linen sundress."
        ),
        "tail": [
            "She hands him a glass, waits till he sets it down, and wraps both arms cleanly around his ribs beneath his open overshirt.",
            "SIMONE\nSix-thirty cab to JFK is eight hours away, Julian. If you start reciting Edinburgh freight manifests or Lothian customs forms in my ear, I am locking you out on the landing with your duffel.",
            "JULIAN\nNot one manifest and zero customs stamps. I am just trying to memorize how quiet this room feels with your hands on my coat before I get back on British Rail.",
            "SIMONE\nMemorize it properly, then, without rushing the clock. Put your glass on the counter and come lie down with me while the June breeze is still cool.",
            "He kisses the corner of her mouth once, slow and grateful, switches the kitchen sconce off with his elbow, and follows her hand down the narrow hall.",
            "FADE TO BLACK.",
        ],
    },
    # 183 — SOFT-EROTIC (Edinburgh Old Town, Aug 3, 2027)
    183: {
        "opener": (
            "10:45 PM BST. Coal-smoke and Scottish drizzle drift off Victoria Street cobbles past deep stone casements. "
            "Julian powers his phone down inside his tweed coat and sets Simone's brass key on the pine mantelpiece "
            "as she turns from the grate in a sage-green slip."
        ),
        "tail": [
            "He catches her waist cleanly against the warm stone hearth, kissing her deep while Scottish rain ticks steady against the leaded glass.",
            "SIMONE\nFour hundred pounds a night at the Balmoral could not buy a single minute of this fire, Julian. Undo the hooks on my back.",
            "His knuckles graze the warm curve of her spine as the sage fabric loosens, her palms gliding upward beneath his wool sweater to find the steady beat under his ribs.",
            "JULIAN\nLet Princes Street keep its champagne. Every mile from Manhattan led straight to this staircase.",
            "SIMONE\nQuit making speeches and kiss my throat like you missed me in Chelsea. Bring me upstairs.",
            "She hooks two fingers into his waistband, drawing him flush against her hip for one lingering breath before pulling him toward the shadowed alcove.",
            "FADE TO BLACK.",
        ],
    },
    # 189 — RESTRAINED HBO FADE (Edinburgh Old Town, Aug 25, 2027)
    189: {
        "opener": (
            "11:55 PM BST. Late-August haar settles white over Old Town spires outside tall stone windows. "
            "Simone's Grove Street key rests beside Hannah's filled Chelsea notebook on the pine table "
            "as Simone unpins her hair by the dying coal grate in a cream flannel nightshirt."
        ),
        "tail": [
            "Julian takes the tortoise-shell pins from her palm, sets them neatly beside the kettle, and rests his chin gently on her shoulder.",
            "SIMONE\nFour weeks up seventy-four stone steps, Julian, and tonight was the first night neither of us checked ticket holds before brushing our teeth.",
            "JULIAN\nNaomi is already over Lake Michigan, our four-week sellout is in the books, and I have zero desire to go back to living out of a duffel.",
            "SIMONE\nGood. Then stop standing by the hearth like a houseguest and come warm up my feet before the haar gets through the sash.",
            "Julian laughs low against her temple, banks the last orange ember behind the iron screen, and walks hand in hand with her into the quiet bedroom.",
            "FADE TO BLACK.",
        ],
    },
    # 200 — SOFT-EROTIC (Southwark Flat, Sep 26, 2027)
    200: {
        "opener": (
            "10:40 PM BST. A low Thames barge horn echoes past Borough brick windows wet with autumn mist. "
            "Julian clicks his phone dark beside their Grove Street key and Southwark latch key on the oak sill "
            "as Simone faces him across the rug in a dove-grey linen shift."
        ),
        "tail": [
            "Simone steps flush into his chest, tilting her chin until his mouth finds hers with slow, electric focus that erases every spreadsheet in London.",
            "SIMONE\nNo Broadway columns, no Manchester trains, no Imogen callbacks tonight. Just put both hands on me and stop thinking.",
            "His fingers slide under the fine grey weave along her ribs, lifting the hem gently as she tugs his dark T-shirt free from his belt, exhaling softly against his jaw.",
            "JULIAN\nLook at you by this river window. You make every stage in London look half-lit.",
            "SIMONE\nFlattery gets you everywhere, Mr. Kaczmarek. Now follow me across the hall before I lose my patience.",
            "He kisses the hollow beneath her earlobe once more, lifting her lightly off her heels against the doorframe as she laughs softly and pulls the latch closed behind them.",
            "FADE TO BLACK.",
        ],
    },
    # 206 — RESTRAINED HBO FADE (Southwark Flat, Oct 3, 2027)
    206: {
        "opener": (
            "10:20 PM BST. Pale Thames fog blurs the golden arc of Waterloo Bridge beyond tall Southwark panes. "
            "Both phones sit switched off beside their twin house keys on the kitchen table as Simone sets two mugs "
            "of chamomile tea down in an oversized charcoal sweater."
        ),
        "tail": [
            "Julian takes the warm stoneware mug from her hands, sets both cups down on the sill, and pulls her into the quiet shelter of his chest.",
            "SIMONE\nYou were staring at Waterloo Bridge like Alistair Finch was swimming across with a stopwatch, Julian. Breathe out.",
            "JULIAN\nCaught fair and square. Tomorrow morning Clive brings back whatever Copenhagen wrote, and tonight I just want to hear rain on Borough roofs.",
            "SIMONE\nThen shut the curtains on the river and come read ten pages of anything that does not have a cast list.",
            "Julian draws the heavy wool drapes across the misty glass, kisses the bridge of her nose softly, and turns the table lamp down to darkness.",
            "FADE TO BLACK.",
        ],
    },
    # 213 — SOFT-EROTIC (Southwark Flat, Oct 6, 2027)
    213: {
        "opener": (
            "10:30 PM BST. October drizzle beads the leaded casements above Borough Market roofs. "
            "Both silenced phones rest beside their Grove Street and Southwark keys on the bookshelf "
            "as Simone leans against the timber pillar in a soft charcoal slip."
        ),
        "tail": [
            "She catches his wrist, guiding his palm flat along the warm hollow of her lower back as his mouth covers hers slow and sure.",
            "SIMONE\nYou walked all the way over Southwark Bridge rehearsing arguments nobody asked you to win. Spend that fire on me instead.",
            "Julian eases his knuckles along the curve of her waist while her lips trace the line of his jaw down to his open collar, loosening two buttons with deliberate calm.",
            "JULIAN\nConsider Waterloo Terrace completely forgotten. Stay right against my chest while the rain keeps coming down.",
            "SIMONE\nNot going an inch away, Julian. Slide that sleeve off my arm and bring me inside.",
            "Warm hands steady her hips as he kisses her deeply beneath the timber lintel, kicking the hallway door shut softly behind them.",
            "FADE TO BLACK.",
        ],
    },
    # 221 — RESTRAINED HBO FADE (Southwark Flat, Oct 12, 2027)
    221: {
        "opener": (
            "10:15 PM BST. Clear river air rattles the wooden shutters over Borough slate. "
            "Two powered-off phones lie beside both house keys on the sideboard as Simone folds a wool throw "
            "across the sofa in cream cotton pajamas."
        ),
        "tail": [
            "Julian drops onto the sofa cushions beside her, letting her tuck her cold toes neatly beneath his thigh under the wool throw.",
            "SIMONE\nFourteen Covent Garden actors get perpetual residuals because you refused to gloat in Alistair Finch's velvet stalls yesterday. I am ridiculously proud of the man sitting beside me tonight.",
            "JULIAN\nWait until Barclays stamps our wire tomorrow morning before you award any medals. Right now my knees feel twenty years older than Rafael's and my voice is half-gone.",
            "SIMONE\nGood thing we have zero morning calls until nine-thirty. Rest your head back against the cushion and let me hold you for a change while London sleeps.",
            "He leans into her shoulder, exhaling a long quiet laugh as she strokes the hair off his forehead and clicks the reading sconce dark.",
            "FADE TO BLACK.",
        ],
    },
    # 228 — SOFT-EROTIC (Southwark Flat, Oct 15, 2027)
    228: {
        "opener": (
            "10:15 PM BST. Steady Thames rain runs down dark Borough glass while river lamps shimmer far below. "
            "Two dark phones sit beside their twin house keys on the sideboard as Simone turns from the rain-streaked pane "
            "in a midnight-blue silk dress."
        ),
        "tail": [
            "Julian bridges the last step between them, catching her face gently in both hands and kissing her with the unhurried certainty of a man finally off the clock.",
            "SIMONE\nNinety-six percent on Scottish wood and zero High Court briefs allowed past our lock. Take this zipper down for me, Julian.",
            "His fingertips follow the slow metal teeth down her spine, pressing warm lips into the dip between her shoulder blades as she leans back against his chest with a quiet sigh.",
            "JULIAN\nNine seconds of silence in that auditorium, and all I wanted was to walk home across the bridge with you.",
            "SIMONE\nYou are home, Julian. Turn me around, keep your hands right where they are, and forget every barrister in London till dawn.",
            "Midnight silk pools softly around her ankles as she draws his mouth back to hers beside the shuttered window and leads him unhurriedly into the dark bedroom.",
            "FADE TO BLACK.",
        ],
    },
    # 237 — RESTRAINED HBO FADE (Southwark Flat, Oct 27, 2027)
    237: {
        "opener": (
            "10:20 PM BST. Cool autumn fog curls off the Thames past shuttered Southwark panes. "
            "Their Grove Street and London keys sit beside two dark phones on the oak table as Simone "
            "sits cross-legged on the hearth rug in a pearl-white knit cardigan."
        ),
        "tail": [
            "Julian sits down across the woven rug beside her, clasping her ankle lightly in one warm hand while the radiator clicks soft and steady.",
            "SIMONE\nFourteen thousand pounds banked for twelve state schools, Clause Four thawed on Broadway, and tomorrow Alistair puts his brass pins to the test. Tell me you can sleep tonight.",
            "JULIAN\nWith you sitting three feet from me and zero phones buzzing? Easier than any night since last November.",
            "SIMONE\nThen give me both hands, haul me off this rug, and let us beat the dawn fog to bed.",
            "He pulls her smoothly to her feet, kissing her forehead and then her mouth in one quiet, grounded beat before dimming the parlor sconce to black.",
            "FADE TO BLACK.",
        ],
    },
    # 247 — SOFT-EROTIC (Southwark Flat, Nov 10, 2027)
    247: {
        "opener": (
            "10:10 PM GMT / 5:10 PM EST. Gusting November wind rattles the iron fire-escape outside Borough panes. "
            "Both phones lie switched off beside their two keys on the oak desk as Simone steps away from the hearth "
            "in a warm bronze silk dress."
        ),
        "tail": [
            "He pulls her flush against his wool waistcoat, kissing her slow and deep until the wind outside fades to a distant hum.",
            "SIMONE\nFour hundred fifty cinema screens tomorrow, appellate judges Friday, and not a single one of them gets a key to this flat. Touch me without rushing, Julian.",
            "Her palms slide inside his unbuttoned cuffs, feeling the steady pulse in his wrists while his lips trace the warm hollow at the base of her throat.",
            "JULIAN\nNo satellites, no courtrooms, no cameras anywhere near this room. Just your breath against mine.",
            "SIMONE\nHold me tight right here, Julian. Lift that bronze hem and carry the rest of this night into the dark with me.",
            "She threads her fingers through his hair, kissing him once more beside the unlit hallway switch before drawing him cleanly into the bedroom shadows.",
            "FADE TO BLACK.",
        ],
    },
    # 253 — RESTRAINED HBO FADE (Southwark Flat, Nov 12, 2027)
    253: {
        "opener": (
            "10:30 PM GMT / 5:30 PM EST. Clearing November sky shows sharp silver stars above Borough chimneypots. "
            "Two dark phones sit beside their twin house keys on the oak counter as Simone leans against the hearth "
            "in a deep burgundy wool dress."
        ),
        "tail": [
            "Julian crosses the rug, wrapping both arms calmly around her waist from behind and resting his cheek gently against hers as they look out toward the river lights.",
            "SIMONE\nThree judges on the Strand, thirteen state schools funded, and you just admitted out loud you actually want ordinary mornings with me. That beats every standing ovation we ever had.",
            "JULIAN\nI mean every syllable, Simone. Coffee at eight, no courtrooms at ten, and a company that runs clean whether I am in the room or not.",
            "SIMONE\nThen start practicing ordinary right now. Turn off the hearth lamp and come sleep beside me without setting an alarm.",
            "He turns her gently in his arms, gives her one slow, deeply settled kiss, and clicks the lamp dark as moonlight silvers the brick.",
            "FADE TO BLACK.",
        ],
    },
    # 260 — SOFT-EROTIC (Grove Street, Feb 29, 2028)
    260: {
        "opener": (
            "10:15 PM EST / 3:15 AM GMT (Wed Mar 1). Crisp Leap-Night moonlight hits West Village brownstones "
            "while the cast-iron radiator ticks softly in the corner. Simone's brass key sits back in the stoneware dish "
            "beside two dark phones as she turns from the window in midnight-blue satin."
        ),
        "tail": [
            "Julian gathers her close against the radiator's steady warmth, kissing her slow and deep as if reclaiming every Atlantic mile between them.",
            "SIMONE\nSixteen months since I dropped that brass key into your hand, Julian, and my own apartment finally feels right with your coat on the hook. Unbutton your shirt.",
            "Her fingertips move swiftly down his dark cotton front, spreading warm palms over his ribs while his lips brush slowly along her neck and the tender curve beneath her ear.",
            "JULIAN\nBack on Grove Street, winter outside the glass, and nowhere else on earth I want to wake up.",
            "SIMONE\nGood. Stop talking about Shubert Alley and keep your hands steady on my hips till I pull you into bed.",
            "He sweeps her hair back over one shoulder, tasting the quiet laugh on her lips before guiding her out of the radiator glow into the darkened bedroom.",
            "FADE TO BLACK.",
        ],
    },
    # 268 — RESTRAINED HBO FADE (Grove Street, Mar 7, 2028)
    268: {
        "opener": (
            "10:20 PM EST / 3:20 AM GMT (Wed Mar 8). Cold March rain streams down tall West Village glass "
            "above quiet cobblestone traffic. Two dark phones sit beside Simone's brass key in the hallway stoneware bowl "
            "as she folds her damp scarf over a chair in an ivory cashmere pullover."
        ),
        "tail": [
            "Julian catches both her cool hands in his, warming her knuckles against his lips with quiet, unhurried gratitude.",
            "SIMONE\nOne year tomorrow since Sloane Square, Julian, and you finally believe I love the man, not the gavel. Look how much lighter your shoulders sit tonight.",
            "JULIAN\nWatching Devon Brooks run the floor without me terrified me for ten minutes, and then it felt like breathing fresh air.",
            "SIMONE\nKeep breathing it. Leave the rain on Grove Street and come curl up beside me while the radiator is still singing.",
            "He kisses the hollow of her palm once, switches off the hallway bulb, and walks arm in arm with her down the quiet floorboards.",
            "FADE TO BLACK.",
        ],
    },
    # 276 — SOFT-EROTIC (Grove Street, Mar 16, 2028)
    276: {
        "opener": (
            "10:20 PM EDT / 2:20 AM GMT (Fri Mar 17). Early spring mist halos the Grove Street streetlamps outside tall panes. "
            "Julian's lighter key ring rests beside Simone's lone brass key and two dark phones in the ceramic bowl "
            "as she steps toward him in a pearl-grey silk camisole."
        ),
        "tail": [
            "She slides both warm palms behind his neck, drawing his mouth down onto hers with unhurried, unmistakable hunger.",
            "SIMONE\nListen how quiet your pocket sounds without that heavy steel office key, Julian. Put your hands on me instead of a prompt-book.",
            "His fingers find the warm curve beneath the pearl-grey hem, guiding her flush against his chest while his mouth traces the steady pulse along her collarbone.",
            "JULIAN\nNo eighty-nine-point-six, no Broadway League, zero steel on my ring. Just you in this quiet room.",
            "SIMONE\nStay right there against my skin, Julian. Ease this silk off my shoulders and bring me down the hall.",
            "Warm hands lift her gently against his side as she kisses him deep beside the doorway, reaching back to click the table lamp dark.",
            "FADE TO BLACK.",
        ],
    },
    # 283 — RESTRAINED HBO FADE (Grove Street, Mar 24, 2028)
    283: {
        "opener": (
            "10:15 PM EDT / 2:15 AM GMT (Sat Mar 25). Late-March rain clears to cold stars over West Village brick. "
            "Two dark phones rest beside Simone's brass key in the ceramic bowl as she leans on the kitchen counter "
            "in a soft slate button-down shirt."
        ),
        "tail": [
            "Julian steps close, brushing a stray dark curl behind her ear before kissing her slow and deeply without a hint of hurry.",
            "SIMONE\nA blank yellow legal pad on my kitchen table, Julian Kaczmarek. Admit it: you have not looked this alive since we opened in November.",
            "JULIAN\nI am terrified page one will read like an amateur, Simone, and I still cannot wait for seven AM coffee.",
            "SIMONE\nLet page one wait for sunlight. Right now close the shutters, take my hand, and give me an honest night off.",
            "He laughs quietly against her cheek, reaches across to snap the kitchen lamp dark, and follows her barefoot toward the bedroom.",
            "FADE TO BLACK.",
        ],
    },
    # 292 — SOFT-EROTIC (Grove Street, Apr 10, 2028)
    292: {
        "opener": (
            "10:20 PM EDT / 3:20 AM BST (Tue Apr 11). April mist hangs silver over West Village cornices. "
            "Four freshly penciled yellow pages sit neatly beside two dark phones and Simone's brass key on the oak table "
            "as she turns toward Julian in a moss-green silk shift."
        ),
        "tail": [
            "Julian lifts her chin gently with two fingers, meeting her mouth in a slow, deeply felt kiss that erases every trace of Federal Plaza.",
            "SIMONE\nFour clumsy, honest pages before eight AM, Julian. Do you have any idea how much I want you when you stop pretending to be marble?",
            "Her fingers slide his linen collar wide, palms pressing warm against his chest as his mouth moves unhurriedly from her lips down the flushed curve of her throat.",
            "JULIAN\nNo marble left anywhere in this zip code, Simone. Just four penciled pages and your hands on me.",
            "SIMONE\nLeave the yellow pad for morning light. Take me past that doorway right now and show me how little hurry you are in.",
            "His hands follow the smooth green silk along her waist, pulling her close for one deep, breathless kiss before they slip together into the dark room.",
            "FADE TO BLACK.",
        ],
    },
    # 299 — RESTRAINED HBO FADE (Grove Street, Apr 18, 2028)
    299: {
        "opener": (
            "10:25 PM EDT / 3:25 AM BST (Wed Apr 19). Mild April air moves the sheer curtains past quiet Grove Street brick. "
            "A twenty-eight-page stack of penciled yellow sheets sits weighted under Simone's brass key beside two dark phones "
            "as she rests her sore feet on an ottoman in cream cotton."
        ),
        "tail": [
            "Julian kneels quietly beside the ottoman, lifting one aching calf into his lap and working steady thumbs along the tight muscle until she sighs out loud.",
            "SIMONE\nOh, bless you, Julian. Eight shows a week plus Act Two tech and you read my mind without even asking. Do not stop.",
            "JULIAN\nNo iron lead actress allowed inside this zip code, remember? Tomorrow morning I will write page twenty-nine while you sleep till ten.",
            "SIMONE\nDeal. Give me two more minutes on this ankle, then come lie down beside me so I can hold onto the man who wrote that chair line.",
            "He kisses the inside of her knee softly, switches the reading lamp down to pitch black, and gathers her effortlessly against his side.",
            "FADE TO BLACK.",
        ],
    },
    # 307 — RESTRAINED HBO FADE (Grove Street, May 3, 2028)
    307: {
        "opener": (
            "10:10 PM EDT / 3:10 AM BST (Thu May 4). Warm May air carries early blossom scent off Bleecker Street trees. "
            "Forty-six penciled yellow pages rest beside Simone's brass key and two dark phones on the oak table "
            "as she pours two small splashes of scotch in a soft charcoal wrap."
        ),
        "tail": [
            "She clinks her tumbler lightly against his, sets both glasses beside the yellow stack, and slips cleanly inside the circle of his arms.",
            "SIMONE\nForty-six honest pages by my lamp, Julian, and not a single envelope in Midtown matters half as much as the quiet inside this flat.",
            "JULIAN\nTwo more days till Friday's contract vote and Saturday's opening, and I am happier right here than I ever was behind a tech console.",
            "SIMONE\nStay right inside that feeling. Put the glasses in the sink tomorrow and come to bed with me while the May breeze is still warm.",
            "Julian kisses her mouth once, slow and utterly unguarded, clicks the table lamp off, and walks beside her into the dark hall.",
            "FADE TO BLACK.",
        ],
    },
    # 315 — SOFT-EROTIC (Grove Street, Jun 10, 2028 — Tony Eve)
    315: {
        "opener": (
            "10:15 PM EDT / 3:15 AM BST (Sun Jun 11). Warm June twilight lingers over West Village brick and rustling sycamores. "
            "Julian's twine-bound 106-page handwritten draft penciled 'THE EMPTY TABLE' rests beside Simone's lone brass key "
            "and two dark phones as she touches the kitchen twine in warm ivory silk."
        ),
        "tail": [
            "Julian gathers her cleanly into his arms beside the open summer window, his mouth claiming hers with unhurried, luminous heat earned across nineteen honest months.",
            "SIMONE\nOne hundred six pages tied with kitchen twine, and Radio City can wait twelve whole hours. Take your jacket off and come close to me, Julian.",
            "She slips dark cotton off his shoulders, gliding warm palms down his chest as his lips move slowly from the corner of her smile along her throat to the hollow above her collarbone.",
            "JULIAN\nNo seating charts, no tuxedos, no odds left anywhere between us. Just June air and you.",
            "SIMONE\nKeep your mouth right there on my skin, Julian. Let tonight belong completely to us before tomorrow wakes up.",
            "His hands cup the warm curve of her waist as ivory silk slips softly over one shoulder; she kisses him deep beside the open window and leads him gently into the dark bedroom.",
            "FADE TO BLACK.",
        ],
    },
}


# ---------------------------------------------------------------------------
# 3. Deterministic Meta-Leak Cleaner (runs on player_input & script across ALL 320 beats)
# ---------------------------------------------------------------------------
# Ordered longest/most-specific first so compound phrases map to natural diegetic phrasing.
META_REPLACEMENTS: list[tuple[str, str]] = [
    # Specific Beat-numbered events/props
    ("Beat 64 Row Four yellow sheets dated Nov 22", "the Nov 22 Row Four yellow sheets"),
    ("Beat Ninety Entry Zero-Two-B signature", "December Entry Zero-Two-B signature"),
    ("Beat Ninety's Entry Zero-Two-B", "December's Entry Zero-Two-B"),
    ("Beat Forty-Three tape confession", "November Times confession"),
    ("Beat 59 settlement release", "November eighteenth settlement release"),
    ("Beat 122 dawn promise", "Chelsea dawn promise"),
    ("Beat One-Sixty's stunned silence", "that stunned mezzanine silence"),
    ("Beat Forty-Two's parity", "our Equal-Billing Covenant's parity"),
    ("Beat Forty-Two's equal billing", "our Equal-Billing Covenant"),
    ("Beat Forty-Five silver pen", "familiar silver pen"),
    ("Beat 45 silver pen", "familiar silver pen"),
    ("Beat One-Eighteen sideways wooden chair", "sideways Chelsea wooden chair"),
    ("Beat One-Eighteen Chelsea wooden chair", "plain Chelsea wooden chair"),
    ("Beat One-Eighteen sideways chair", "sideways Chelsea chair"),
    ("Beat 118 wooden chair", "plain Chelsea wooden chair"),
    ("Beat One-Fourteen raw wooden boards", "bare January wooden boards"),
    ("Beat Sixty-Six's doorframe diagonal", "Naomi's December doorframe diagonal"),
    ("Beat Sixty-Six's white spike tape", "the December callback spike tape"),
    ("Beat Sixty-Six straight to my face", "Naomi's December callback straight to my face"),
    ("Beat Six's four-hundred-dollar checking account", "November's four-hundred-dollar checking balance"),
    ("Beat Six's four hundred bucks", "my November green-room four hundred bucks"),
    ("Beat Twelve Vermont streaming refusal", "November Vermont streaming refusal"),
    ("Beat 190 £4,800 voucher", "Edinburgh £4,800 profit-share voucher"),
    ("Beat One-Ninety's equal-pool standard", "our Edinburgh equal-pool standard"),
    ("Beat One-Ninety-Six's five-seat parity", "our five-seat parity pact"),
    ("We buried star cages in Beat Thirty-Nine.", "We buried star cages back in November."),
    ("cutting my Beat Seventeen rhythm", "cutting my original Act Two rhythm"),
    ("Beat 126's Co-Op Charter", "Sloane Square's Co-Op Charter"),
    # Beat 124 / One-Twenty-Four notebook
    ("Beat One-Twenty-Four's corner-signed notebook", "Hannah's corner-signed notebook"),
    ("Beat One-Twenty-Four's full stitched notebook", "Hannah's filled Chelsea notebook"),
    ("Beat One-Twenty-Four's closed stitched notebook", "his closed Chelsea notebook"),
    ("Beat One-Twenty-Four's closed notebook", "his closed Chelsea notebook"),
    ("Beat One-Twenty-Four's stitched notebook", "his stitched Chelsea notebook"),
    ("Beat 124 corner-signed stitched notebook", "corner-signed Chelsea notebook"),
    ("Beat 124's full stitched notebook", "Hannah's filled Chelsea notebook"),
    ("Beat 124's stitched notebook", "Hannah's stitched Chelsea notebook"),
    ("Beat 124's closed notebook", "his closed Chelsea notebook"),
    # Beat 64 / Sixty-Four Grove Street key
    ("Beat Sixty-Four's untouched Grove Street brass key", "his untouched Grove Street brass key"),
    ("Beat Sixty-Four's lone brass Grove Street key", "Grove Street's lone brass key"),
    ("Beat Sixty-Four's ordinary brass spare key", "her ordinary Grove Street brass key"),
    ("Beat Sixty-Four's brass Grove Street key", "Grove Street's spare brass key"),
    ("Beat Sixty-Four's Grove Street brass key", "Grove Street's spare brass key"),
    ("Beat Sixty-Four's Grove Street key", "Grove Street's brass key"),
    ("Beat Sixty-Four's lone brass key", "Grove Street's lone brass key"),
    ("Beat Sixty-Four's spare brass key", "Grove Street's spare brass key"),
    ("Beat Sixty-Four's spare key", "Grove Street's spare key"),
    ("Beat Sixty-Four's brass key", "Grove Street's brass key"),
    ("Beat Sixty-Four's key", "Grove Street's key"),
    ("Beat Sixty-Four spare brass key", "Grove Street spare brass key"),
    ("Beat Sixty-Four Grove Street key", "Grove Street brass key"),
    ("Beat 64's ordinary brass Grove Street key", "her ordinary Grove Street brass key"),
    ("Beat 64's Grove Street brass key", "Grove Street's brass key"),
    ("Beat 64's brass Grove Street key", "Grove Street's brass key"),
    ("Beat 64's Grove Street key", "Grove Street's key"),
    ("Beat 64's lone brass key", "Grove Street's lone brass key"),
    ("Beat 64's brass key", "Grove Street's brass key"),
    ("Beat 64 brass key", "Grove Street brass key"),
    # Beat One / Beat 1 white spike tape & nine-fifteen question
    ("Beat One's nine-fifteen question", "Simone's November nine-fifteen question"),
    ("Julian's Beat One silences", "Julian's November rehearsal silences"),
    ("my old Beat One envy", "my old opening-week envy"),
    ("Exactly one year to the second after Beat 1.", "Exactly one year to the second after November fourth."),
    ("Beat One's worn white spike tape", "our November worn white spike tape"),
    ("Beat One's scuffed white spike tape", "St. Mark's scuffed white spike tape"),
    ("Beat One's scuffed white tape", "St. Mark's scuffed white tape"),
    ("Beat One's white spike tape", "our original white spike tape"),
    ("Beat One's spike tape", "our November spike tape"),
    ("Beat One's tape", "our November spike tape"),
    ("Beat 1's worn white spike tape", "our November worn white spike tape"),
    ("Beat 1's scuffed white spike tape", "St. Mark's scuffed white spike tape"),
    ("Beat 1's white spike tape", "our original white spike tape"),
    ("Beat 1's spike tape", "our November spike tape"),
    ("Beat 1's tape", "our November spike tape"),
    # Season One..Five & multi-season meta-leaks
    ("the deepest Season One through Five armor", "the deepest sixteen-month armor"),
    ("Season One's yellow cut pages", "November's yellow cut pages"),
    ("Season One seed-development binder", "original Broadway seed-development binder"),
    ("Season One seed-development agreement", "original Broadway seed-development agreement"),
    ("Season One archive box", "original November archive box"),
    ("Season One archive binder", "original Broadway archive binder"),
    ("Season 1 archive binder", "original Broadway archive binder"),
    ("Season One binder", "original Broadway binder"),
    ("pending Season One audit review", "pending opening-run audit review"),
    ("Season Two covenant", "winter repertory covenant"),
    ("Logged cleanly for Season Two:", "Logged cleanly for our winter run:"),
    ("closing Season Two beneath twin ghost lights", "closing our winter London run beneath twin ghost lights"),
    ("completed Season Three compact", "completed Edinburgh compact"),
    ("all three Season Three operational compacts", "all three Edinburgh operational compacts"),
    ("both Season Four covenants", "both autumn London covenants"),
    ("open Season Four docket", "open South Bank docket"),
    ("our second Season Four Act Three covenant", "our new South Bank youth-access covenant"),
    ("the Season Four Finale runway", "our South Bank closing runway"),
    ("every Season Four clock", "every South Bank clock"),
    ("three remaining Season Four clocks", "three remaining South Bank clocks"),
    ("All five Season Four operational clocks", "All five South Bank operational clocks"),
    ("all five Season Four clocks", "all five South Bank clocks"),
    ("out of Season Four's exact consequences", "out of South Bank's exact consequences"),
    ("both Season Five covenants", "both spring Broadway covenants"),
    ("three converging Season Five storms", "three converging Broadway storms"),
    ("Season Five's final act", "Broadway's decisive stretch"),
    ("four seasons of siege armor", "twelve months of siege armor"),
    ("the cleanest surrender of all five seasons", "the cleanest surrender of the past sixteen months"),
    ("every face from five seasons gathers", "every face from the past nineteen months gathers"),
]


def clean_meta_leaks(text: str) -> str:
    out = text
    for old, new in META_REPLACEMENTS:
        if old in out:
            out = out.replace(old, new)
    # Clean any accidental double spaces or "her Grove Street's" -> "her Grove Street"
    out = out.replace("her Grove Street's", "her Grove Street")
    out = out.replace("Simone's Grove Street's", "Simone's Grove Street")
    out = out.replace("Julian's Grove Street's", "Julian's Grove Street")
    out = out.replace("my Grove Street's", "my Grove Street")
    out = out.replace("her her ordinary", "her ordinary")
    out = out.replace("his his closed", "his closed")
    out = out.replace("his his stitched", "his stitched")
    out = out.replace("his his untouched", "his untouched")
    return out


def rewrite_intimate_script(raw_script: str, spec: dict[str, Any], bid: int) -> str:
    """Replace paras[1] and paras[-6:] while preserving ALL inline state_change JSON blocks verbatim."""
    paras = [p.strip() for p in raw_script.strip().split("\n\n") if p.strip()]
    if len(paras) < 8:
        raise ValueError(f"Beat {bid}: unexpected paragraph count {len(paras)}")
    assert paras[-1].strip().upper().startswith("FADE"), f"Beat {bid}: last para not FADE: {paras[-1]!r}"
    # Idempotency: if already rewritten, return unchanged
    if paras[1] == spec["opener"]:
        return raw_script

    # Extract any inline state_change blocks from paras[1] and paras[-6:]
    opener_scs = extract_state_change_blocks(paras[1])
    tail_scs = extract_state_change_blocks("\n\n".join(paras[-6:]))
    if opener_scs:
        raise ValueError(f"Beat {bid}: unexpected state_change inside opener paragraph!")

    # Keep paras[0], replace paras[1], keep paras[2:-6]
    new_opener = spec["opener"]
    new_tail = list(spec["tail"])

    # Re-attach any state_change blocks that were inside paras[-6:] onto the last dialogue paragraph in new_tail
    if tail_scs:
        # Find last dialogue block (starts with SIMONE\n or JULIAN\n)
        dlg_indices = [i for i, p in enumerate(new_tail) if p.startswith(("SIMONE\n", "JULIAN\n"))]
        if not dlg_indices:
            raise ValueError(f"Beat {bid}: no dialogue paragraph in rewritten tail to attach {len(tail_scs)} state_changes")
        target_idx = dlg_indices[-1]
        new_tail[target_idx] = new_tail[target_idx] + " " + " ".join(tail_scs)

    rebuilt = [paras[0], new_opener] + paras[2:-6] + new_tail
    return "\n\n".join(rebuilt)


SCENE_TITLE_FIXES: dict[int, str] = {
    260: "Grove Street Key in the Deadbolt",
    272: "Forty-Fourth vs. Forty-Fifth",
    288: "Forty-Eight Hours to April Tenth",
    304: "Eve of the Final Curtain",
}


def main() -> None:
    beats_path = WORLD_DIR / "beats.jsonl"
    ws_path = WORLD_DIR / "world_state.json"

    beats = [json.loads(line) for line in beats_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(beats) == 320, f"Expected 320 beats, got {len(beats)}"
    by_id = {b["beat_id"]: b for b in beats}
    modified_beats: set[int] = set()

    # 1. Apply targeted surgical edits first
    for bid, edits in sorted(TARGETED_EDITS.items()):
        b = by_id[bid]
        for old, new in edits.get("pi", []):
            b["player_input"] = must_replace(b["player_input"], old, new, f"B{bid}.pi")
            modified_beats.add(bid)
        if edits.get("sc"):
            sc = b["beat_json"]["screenplay_beat"]["script"]
            for old, new in edits["sc"]:
                sc = must_replace(sc, old, new, f"B{bid}.sc")
            b["beat_json"]["screenplay_beat"]["script"] = sc
            modified_beats.add(bid)

    # 2. Rewrite all 22 intimate scenes (opener + 6-para tail) preserving every inline state_change block
    for bid, spec in sorted(INTIMATE_REWRITES.items()):
        b = by_id[bid]
        raw_sc = b["beat_json"]["screenplay_beat"]["script"]
        b["beat_json"]["screenplay_beat"]["script"] = rewrite_intimate_script(raw_sc, spec, bid)
        modified_beats.add(bid)

    # 3. Clean scene_title headers with Beat/Season meta-leaks
    for bid, new_title in SCENE_TITLE_FIXES.items():
        b = by_id[bid]
        if b.get("scene_title") != new_title:
            b["scene_title"] = new_title
            modified_beats.add(bid)
        tm = b["beat_json"].get("turn_metadata")
        if isinstance(tm, dict) and tm.get("scene_title") != new_title:
            tm["scene_title"] = new_title
            modified_beats.add(bid)

    # 4. Run deterministic meta-leak cleaner across ALL 320 beats (player_input + script)
    for b in beats:
        bid = b["beat_id"]
        old_pi = b["player_input"]
        new_pi = clean_meta_leaks(old_pi)
        if new_pi != old_pi:
            b["player_input"] = new_pi
            modified_beats.add(bid)

        old_sc = b["beat_json"]["screenplay_beat"]["script"]
        new_sc = clean_meta_leaks(old_sc)
        if new_sc != old_sc:
            b["beat_json"]["screenplay_beat"]["script"] = new_sc
            modified_beats.add(bid)

    # 4. Recompute clean_script, inline_state_changes, visible_words, total_words_with_notes & validate bounds
    for bid in sorted(modified_beats):
        b = by_id[bid]
        raw_script = b["beat_json"]["screenplay_beat"]["script"]
        clean_script, inline_changes, parse_errs = extract_inline_state_changes(raw_script)
        assert not parse_errs, f"Beat {bid} inline JSON parse errors: {parse_errs}"
        orig_sc_count = len(b.get("inline_state_changes") or [])
        assert len(inline_changes) == orig_sc_count, (
            f"Beat {bid} state_change count drift: {len(inline_changes)} vs {orig_sc_count}"
        )

        # Strict mechanical quality assertions
        assert "\u2014" not in clean_script and "\u2013" not in clean_script, f"Beat {bid} dash in clean_script"
        assert "\u2014" not in b["player_input"] and "\u2013" not in b["player_input"], f"Beat {bid} dash in player_input"
        cliches = [m.group(0) for m in STOCK_CLICHE_RE.finditer(clean_script)]
        assert not cliches, f"Beat {bid} stock cliche detected: {cliches}"
        bare_hits = len(
            re.findall(
                r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|heels?|palm|neck|back|foot|feet)\b",
                clean_script,
                re.I,
            )
        )
        assert bare_hits < 2, f"Beat {bid} bare body part tic >= 2: {bare_hits}"

        wc = len(clean_script.split())
        dr = _estimate_dialogue_ratio(clean_script)
        assert 340 <= wc <= 525, f"Beat {bid} visible_words={wc} out of bounds"
        if bid in INTIMATE_REWRITES:
            assert 350 <= wc <= 500, f"Beat {bid} intimate visible_words={wc} out of [350, 500]"
            assert dr >= 0.80, f"Beat {bid} intimate dialogue_ratio={dr:.3f} < 0.80"

        b["clean_script"] = clean_script
        b["inline_state_changes"] = inline_changes
        b["parse_errors"] = []
        b["visible_words"] = wc
        b["total_words_with_notes"] = len(json.dumps(b["beat_json"]).split()) + len((b.get("raw_thinking") or "").split())

    # 5. Global zero-defect check across ALL 320 beats BEFORE writing
    seen_12: dict[str, list[int]] = collections.defaultdict(list)
    meta_forbidden = re.compile(
        r"\b(Beat\s+(?:[A-Z][a-z-]+|\d+)|Season\s+(?:[A-Z][a-z]+|\d+)|(?:two|three|four|five)\s+seasons|trg_[a-z0-9_]+|PERMA|Best\s+Revival|eight\s+hundred\s+paying\s+patrons)\b"
    )
    for b in beats:
        bid = b["beat_id"]
        for fld in ("player_input", "clean_script"):
            txt = b[fld]
            assert "\u2014" not in txt and "\u2013" not in txt, f"Dash in B{bid} [{fld}]"
            for m in meta_forbidden.finditer(txt):
                ctx = txt[max(0, m.start() - 15) : min(len(txt), m.end() + 30)]
                # Allow legitimate English verb phrase "Beat ninety-six-point-one by Sunday" in Beat 279
                if re.search(r"Beat ninety-six-point-one", ctx):
                    continue
                raise AssertionError(f"Residual forbidden pattern in Beat {bid} [{fld}]: {m.group(0)!r} in {ctx!r}")

        nw = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in b["clean_script"].split()]
        nw = [w for w in nw if w]
        bset: set[str] = set()
        for i in range(max(0, len(nw) - 11)):
            sh = " ".join(nw[i : i + 12])
            assert sh not in bset, f"Intra-beat 12-gram repetition in Beat {bid}: {sh!r}"
            bset.add(sh)
            seen_12[sh].append(bid)

    cross_5 = [(sh, bids) for sh, bids in seen_12.items() if len(bids) >= 5]
    assert not cross_5, f"Cross-beat >=5 12-gram repetition still present ({len(cross_5)}): {cross_5[:5]}"
    cross_3 = sorted([(sh, bids) for sh, bids in seen_12.items() if len(bids) >= 3], key=lambda x: -len(x[1]))
    print(f"[PRE-WRITE CHECK] modified_beats={len(modified_beats)} | cross_5_12grams={len(cross_5)} | cross_3_12grams={len(cross_3)}")
    for sh, bids in cross_3[:8]:
        print(f"  (info) count={len(bids)} beats={bids}: {sh!r}")

    # 6. Write updated beats.jsonl
    with beats_path.open("w", encoding="utf-8") as f:
        for b in beats:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")

    # 7. Clean world_state.json (remove stray em-dashes & align Tony Revival wording)
    ws_text = ws_path.read_text(encoding="utf-8")
    ws_text = ws_text.replace("\u2014", ", ").replace("\u2013", "-")
    ws_text = ws_text.replace(
        "Best Revival The Glass Porch, Direction Julian",
        "Best Scenic Design Ewan MacAllister plus Special Tony Award for Repertory Theatre for The Glass Porch / Winter Quarters twin-bill, Direction Julian",
    )
    ws_text = ws_text.replace(
        "Best Revival The Glass Porch, Best Leading Actress Simone",
        "Special Tony Award for Repertory Theatre for the twin-bill, Best Leading Actress Simone",
    )
    ws_obj = json.loads(ws_text)
    ws_path.write_text(json.dumps(ws_obj, indent=2, ensure_ascii=False), encoding="utf-8")

    # 8. Reload via RPGStateEngine and regenerate FULL_SCREENPLAY.fountain cleanly
    engine = RPGStateEngine.load_checkpoint(WORLD_DIR)
    fountain_path = WORLD_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    assert fountain_txt.count("\u2014") == 0, "Em-dash found in FULL_SCREENPLAY.fountain"
    assert fountain_txt.count("\u2013") == 0, "En-dash found in FULL_SCREENPLAY.fountain"
    assert len(re.findall(r"\bPERMA\b", fountain_txt)) == 0, "PERMA found in FULL_SCREENPLAY.fountain"

    print(
        f"[REPAIR COMPLETE] Updated {len(modified_beats)} beats in beats.jsonl, "
        f"cleaned world_state.json, regenerated FULL_SCREENPLAY.fountain"
    )
    print(f"[SCREENPLAY EXPORT] {json.dumps(sp_info)}")


if __name__ == "__main__":
    main()
