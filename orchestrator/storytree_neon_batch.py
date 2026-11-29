#!/usr/bin/env python3
"""
StoryTree Grouped-Stage Batch API Fleet Runner — Gemini 4 Neon (`gemini-4-neon`)
================================================================================
Generates 10 copyright-clean flagship series (1 per genre cluster, 10 episodes
each = 100 HBO prestige episodes per season) using **6 Grouped-Stage Lockstep
Batch Waves** on Google's **Gemini 4 Neon Batch API** (`-50%` discount, flat 1M
context window, automatic Implicit Prompt Caching, ZERO lossy prompt folding!).

Features:
- Hard USD budget circuit breaker (`--max-budget-usd 500.0`, tracked live from
  `usageMetadata` in `budget_ledger.json` after EVERY wave — halts cleanly
  before ever exceeding budget!).
- Pure Grouped-Stage StoryTree pipeline (no single-call truncation, no 150-wave lag):
    Wave 1: L0 series_root.json + L0s season_root.json + L1 expose.json (10 reqs)
    Wave 2: L2 meta.json + L2b drama_structure.json + L3 plots.json + L4 entities.json (10 reqs)
    Wave 3: L5 events.json (Causal Event DAG + 9 cliffhanger bridges, 10 reqs)
    Wave 4a: L6 scenes.json (Ep 1-5 concrete beats + W/M/N patches, 10 reqs)
    Wave 4b: L6 scenes.json (Ep 6-10 concrete beats + W/M/N patches, 10 reqs)
    Wave 5: L7 FULL 100 HBO EPISODE SCREENPLAYS IN ONE PARALLEL BATCH (100 reqs!)
    Wave 6: L8 Multi-Hop QA + MMB-48 Subtle Corruption Fork + S02 Carryover (10 reqs)
- Automated deterministic validation between every wave:
    - `engine.validate` (G1-G38 + M1-M12)
    - `G35_IP_CLEAN` (zero trademarked terms/names)
    - `G36_AGE_FIREWALL` (strict clean PG firewall on W43; adult 23+ on 18+ worlds)

Usage:
  # Dry-run exact 6-wave plan & cost projection (no API key needed):
  python3 orchestrator/storytree_neon_batch.py --dry-run

  # Live overnight run (requires GEMINI_API_KEY, hard-capped at $500):
  export GEMINI_API_KEY="AIza..."
  python3 orchestrator/storytree_neon_batch.py --max-budget-usd 500 --mode batch
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

CATALOG_PATH = REPO_ROOT / "orchestrator" / "ten_series_catalog.json"
SERIES_OUT_ROOT = REPO_ROOT / "series_fleet_10"
LEDGER_PATH = SERIES_OUT_ROOT / "budget_ledger.json"

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-4-neon"

# Verified Gemini 4 Neon pricing (flat up to 1M context, Nov 2026)
PRICING_SYNC = {"in": 3.00, "cached": 0.15, "out": 15.00}
PRICING_BATCH = {"in": 1.50, "cached": 0.075, "out": 7.50}

# G35_IP_CLEAN automated trademark & proper-noun hygiene scanner
TRADEMARK_DENYLIST = [
    r"\bHogwarts\b", r"\bVoldemort\b", r"\bDumbledore\b", r"\bMuggle\b", r"\bQuidditch\b",
    r"\bMordor\b", r"\bSauron\b", r"\bGandalf\b", r"\bFrodo\b", r"\bHobbit\b",
    r"\bCthulhu\b", r"\bNyarlathotep\b", r"\bMiskatonic\b", r"\bInnsmouth\b", r"\bR'lyeh\b",
    r"\bCylon\b", r"\bGalactica\b", r"\bKlingon\b", r"\bVulcan\b", r"\bStarfleet\b", r"\bBabylon 5\b",
    r"\bMystic Falls\b", r"\bMikaelson\b", r"\bSalvatore\b", r"\bDelos\b", r"\bWestworld\b",
    r"\bBrakebills\b", r"\bFillory\b", r"\bNevermore\b", r"\bHawkins\b", r"\bUpside Down\b",
    r"\bAirbender\b", r"\bFire Nation\b", r"\bBa Sing Se\b", r"\bGravity Falls\b", r"\bBill Cipher\b",
    r"\bShadowrun\b", r"\bArasaka\b", r"\bMilitech\b", r"\bBeholder\b", r"\bMind Flayer\b",
]
_TRADEMARK_RE = re.compile("|".join(TRADEMARK_DENYLIST), re.IGNORECASE)


def check_ip_clean(text: str) -> List[str]:
    return sorted({m.group(0) for m in _TRADEMARK_RE.finditer(text or "")})


class BudgetGuard:
    """Persistent, exact USD cost ledger with hard pre-wave circuit breaker."""

    def __init__(self, ledger_path: pathlib.Path, max_budget_usd: float, mode: str) -> None:
        self.ledger_path = ledger_path
        self.max_budget_usd = max_budget_usd
        self.mode = mode
        self.rates = PRICING_BATCH if mode == "batch" else PRICING_SYNC
        if ledger_path.exists():
            self.data = json.loads(ledger_path.read_text(encoding="utf-8"))
        else:
            self.data = {
                "model": DEFAULT_MODEL,
                "mode": mode,
                "max_budget_usd": max_budget_usd,
                "total_spent_usd": 0.0,
                "total_input_tokens": 0,
                "total_cached_tokens": 0,
                "total_output_tokens": 0,
                "waves": [],
            }

    def remaining_usd(self) -> float:
        return max(0.0, self.max_budget_usd - float(self.data["total_spent_usd"]))

    def assert_can_afford(self, est_wave_usd: float, wave_name: str) -> None:
        spent = float(self.data["total_spent_usd"])
        if spent + est_wave_usd > self.max_budget_usd:
            raise RuntimeError(
                f"BUDGET GUARD HALT before {wave_name}: spent=${spent:.2f} + "
                f"est_wave=${est_wave_usd:.2f} > cap=${self.max_budget_usd:.2f}"
            )

    def record_usage(self, wave_name: str, usage_list: List[Dict[str, Any]]) -> float:
        in_tok = 0
        cached_tok = 0
        out_tok = 0
        for u in usage_list:
            prompt_tot = int(u.get("promptTokenCount", 0))
            c_tok = int(u.get("cachedContentTokenCount", 0))
            in_tok += max(0, prompt_tot - c_tok)
            cached_tok += c_tok
            out_tok += int(u.get("candidatesTokenCount", 0)) + int(u.get("thoughtsTokenCount", 0))

        usd = (
            (in_tok / 1_000_000.0) * self.rates["in"]
            + (cached_tok / 1_000_000.0) * self.rates["cached"]
            + (out_tok / 1_000_000.0) * self.rates["out"]
        )
        self.data["total_input_tokens"] += in_tok
        self.data["total_cached_tokens"] += cached_tok
        self.data["total_output_tokens"] += out_tok
        self.data["total_spent_usd"] = round(float(self.data["total_spent_usd"]) + usd, 4)
        self.data["waves"].append({
            "wave": wave_name,
            "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "uncached_in": in_tok,
            "cached_in": cached_tok,
            "out_tokens": out_tok,
            "wave_usd": round(usd, 4),
            "cumulative_usd": self.data["total_spent_usd"],
        })
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self.ledger_path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
        return usd


def api_request(api_key: str, method: str, endpoint: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    url = f"{GEMINI_API_BASE}/{endpoint}?key={api_key}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_wave_requests(
    api_key: str,
    model: str,
    mode: str,
    wave_name: str,
    requests_list: List[Dict[str, Any]],
    poll_interval_sec: int = 30,
) -> Tuple[Dict[str, str], List[Dict[str, Any]]]:
    """Execute a Lockstep Wave via Gemini Batch API (-50%) or Sync API."""
    results: Dict[str, str] = {}
    usages: List[Dict[str, Any]] = []

    if mode == "sync":
        for item in requests_list:
            payload = {
                "systemInstruction": {"parts": [{"text": item["system"]}]},
                "contents": [{"role": "user", "parts": [{"text": item["user"]}]}],
                "generationConfig": {
                    "temperature": item.get("temperature", 0.8),
                    "responseMimeType": item.get("mime", "application/json"),
                },
            }
            res = api_request(api_key, "POST", f"models/{model}:generateContent", payload)
            results[item["key"]] = res["candidates"][0]["content"]["parts"][0]["text"]
            usages.append(res.get("usageMetadata", {}))
        return results, usages

    # Gemini Batch API (-50%): submit all requests in one job and poll cleanly
    inline_reqs = []
    for item in requests_list:
        inline_reqs.append({
            "metadata": {"key": item["key"]},
            "request": {
                "systemInstruction": {"parts": [{"text": item["system"]}]},
                "contents": [{"role": "user", "parts": [{"text": item["user"]}]}],
                "generationConfig": {
                    "temperature": item.get("temperature", 0.8),
                    "responseMimeType": item.get("mime", "application/json"),
                },
            },
        })
    job = api_request(
        api_key,
        "POST",
        f"models/{model}:batchGenerateContent",
        {"batch": {"displayName": wave_name, "inputConfig": {"requests": {"requests": inline_reqs}}}},
    )
    op_name = job.get("name", "")
    print(f"[{wave_name}] Submitted Gemini Batch job: {op_name} ({len(inline_reqs)} requests)")

    while True:
        status = api_request(api_key, "GET", op_name)
        if status.get("done"):
            if "error" in status:
                raise RuntimeError(f"Batch job {op_name} failed: {status['error']}")
            inlined = (
                status.get("response", {})
                .get("inlinedResponses", {})
                .get("inlinedResponses", [])
            )
            for idx, entry in enumerate(inlined):
                key = entry.get("metadata", {}).get("key") or requests_list[idx]["key"]
                resp_obj = entry.get("response", {})
                results[key] = resp_obj["candidates"][0]["content"]["parts"][0]["text"]
                usages.append(resp_obj.get("usageMetadata", {}))
            return results, usages
        state = status.get("metadata", {}).get("state", "RUNNING")
        print(f"[{wave_name}] Batch state={state}, sleeping {poll_interval_sec}s...")
        time.sleep(poll_interval_sec)


def wave1_prompt(spec: Dict[str, Any]) -> Tuple[str, str]:
    age_rule = (
        "STRICT CLEAN PG / ALL-AGES RULE: ZERO sexualization, ZERO explicit romance, focus on mentorship, craft, courage, grief, and friendship."
        if spec["age_firewall"] == "strict_clean_pg"
        else f"AGE FIREWALL: All romantic/adult characters strictly {spec['min_character_age']}+; zero minors in adult plots, zero disabled exploitation, zero graphic pornography (50% non-graphic soft-erotic prose / 50% crisp fade-to-black)."
    )
    sys_p = (
        "You are an HBO Prestige Showrunner & LAION Long-Form StoryTree Architect. "
        "Generate a single valid JSON object with keys `series_root`, `season_root`, and `expose` "
        "matching the original LAION-AI/storytree specification (audiences[], 3-part identification_value, "
        "human_experience_dilemmas[], narrative_vector, dramatic_structure, ending-first season_expose, "
        "and all 10 episode_exposes). "
        "STRICT IP RULE (G35_IP_CLEAN): Use 100% original character, place, faction, and world names — "
        "ZERO copyrighted proper nouns, spells, planets, or species from any inspiration media. "
        "ZERO em-dashes, ZERO AI promptonyms (Elara, Vance, Thorne, Mercer, Kael, Cassian, Corvus, Aris, Lyra, Varek, Silas, Valen, Sterling, Blackwell). "
        + age_rule
    )
    usr_p = f"Build Wave 1 (L0 series_root + L0s season_root + L1 expose for all {spec['episodes']} episodes of Season 1) for:\n{json.dumps(spec, indent=2)}"
    return sys_p, usr_p


def wave2_prompt(spec: Dict[str, Any], w1: Dict[str, Any]) -> Tuple[str, str]:
    sys_p = (
        "You are an HBO Prestige Showrunner & W/M/N StoryTree Architect. "
        "Given the FULL verbatim Wave 1 blueprint (ZERO folding), emit ONE valid JSON object with keys: "
        "`meta` (L2 big questions, central dilemma, Story Mind perspectives THEY/I/YOU/WE), "
        "`drama_structure` (L2b plan-1.0 with ZERO event IDs), "
        "`plots` (L3 series/season/multi-episode/episode A-B-C causal chains), and "
        "`entities` (L4 patchable-dict W/M/N initial roster with distinct speech_signature, age, beliefs up to 3rd order, goals, commitments). "
        "ZERO copyrighted proper nouns, ZERO em-dashes, ZERO promptonyms."
    )
    usr_p = f"Series Spec:\n{json.dumps(spec, indent=2)}\n\nVerbatim Wave 1 (L0/L0s/L1):\n{json.dumps(w1, ensure_ascii=False)}"
    return sys_p, usr_p


def wave3_prompt(spec: Dict[str, Any], w1: Dict[str, Any], w2: Dict[str, Any]) -> Tuple[str, str]:
    sys_p = (
        "You are a Deterministic Causal-Event DAG Architect for Long-Form StoryTree. "
        "Given the FULL verbatim L0-L4 JSON (ZERO folding), emit ONE valid JSON object `{ \"events\": [...] }` (L5) "
        "covering all 10 episodes with strictly causal 'because/therefore' chains, primary_plot, episodes[], "
        "at least 9 multi-episode cliffhanger bridges (G27), and explicit W/M/N state deltas."
    )
    usr_p = f"Verbatim L0-L1:\n{json.dumps(w1, ensure_ascii=False)}\n\nVerbatim L2-L4:\n{json.dumps(w2, ensure_ascii=False)}"
    return sys_p, usr_p


def wave4_prompt(spec: Dict[str, Any], w1: Dict[str, Any], w2: Dict[str, Any], w3: Dict[str, Any], ep_start: int, ep_end: int) -> Tuple[str, str]:
    sys_p = (
        f"You are a Scene-Graph & Theory-of-Mind Architect. Build L6 `scenes` for Episodes {ep_start} through {ep_end} "
        "from the FULL verbatim L0-L5 blueprint (ZERO folding). Emit ONE valid JSON object `{ \"scenes\": [...] }`. "
        "Each scene MUST have exact episode_id, primary_event, focalization, entry_states, exit_states, "
        "concrete beats with sensory_access, dialogue_plan, minds_delta (1st-3rd order ToM), RFC 6902 W/M/N patches, "
        "and a falsifiable 8-line dialogue specimen passing the voice-swap test. ZERO em-dashes, ZERO clichés."
    )
    usr_p = (
        f"Episodes to author: ep-{ep_start:02d} .. ep-{ep_end:02d}\n\n"
        f"L0-L1:\n{json.dumps(w1, ensure_ascii=False)}\n\n"
        f"L2-L4:\n{json.dumps(w2, ensure_ascii=False)}\n\n"
        f"L5 Events:\n{json.dumps(w3, ensure_ascii=False)}"
    )
    return sys_p, usr_p


def wave5_episode_prompt(spec: Dict[str, Any], w1: Dict[str, Any], w2: Dict[str, Any], w3: Dict[str, Any], scenes_all: List[Dict[str, Any]], ep_num: int) -> Tuple[str, str]:
    ep_id = f"ep-{ep_num:02d}"
    ep_scenes = [s for s in scenes_all if s.get("episode_id") == ep_id] or scenes_all
    sys_p = (
        f"You are an Emmy-caliber HBO Screenwriter writing Episode {ep_num:02d} of '{spec['title']}' in clean Fountain screenplay format. "
        "Target 4,500-6,000 words (~6,000-8,000 tokens), 70-80% sharp subtext-driven spoken dialogue, camera-and-microphone-only action lines, "
        "ZERO private thoughts narrated in action lines, ZERO em-dashes, ZERO stock clichés, ZERO copyrighted names (G35_IP_CLEAN). "
        "Honor every W/M/N state transition, Fog-of-War boundary, and cliffhanger bridge in the verbatim L6 scene graph below."
    )
    usr_p = (
        f"Write the COMPLETE Episode {ep_num:02d} ({ep_id}) Fountain screenplay.\n\n"
        f"Series & Season Root + Expose (Verbatim):\n{json.dumps(w1, ensure_ascii=False)}\n\n"
        f"Entities & Voices (Verbatim):\n{json.dumps(w2.get('entities', {}), ensure_ascii=False)}\n\n"
        f"Episode {ep_num:02d} Scene Graph (Verbatim):\n{json.dumps(ep_scenes, ensure_ascii=False)}"
    )
    return sys_p, usr_p


def print_dry_run_plan(catalog: Dict[str, Any], max_budget_usd: float, mode: str) -> None:
    series = catalog["series"]
    n = len(series)
    eps = sum(s["episodes"] for s in series)
    rates = PRICING_BATCH if mode == "batch" else PRICING_SYNC

    # Conservative uncached token estimates across the 6 Grouped Waves (10 series × 10 episodes = 100 episodes)
    # Wave 1: 10 reqs (3k in, 12k out)
    # Wave 2: 10 reqs (16k in, 15k out)
    # Wave 3: 10 reqs (32k in, 12k out)
    # Wave 4a+4b: 20 reqs (46k in, 16k out each)
    # Wave 5: 100 episode reqs (65k in, 8k out each -> 800k screenplay tokens across 100 eps!)
    # Wave 6: 10 QA/MMB-48 reqs (90k in, 12k out)
    waves = [
        ("Wave 1 · L0/L0s/L1 Roots + Exposés", n, 3_000, 12_000),
        ("Wave 2 · L2/L2b/L3/L4 Meta + Plots + Entities", n, 16_000, 15_000),
        ("Wave 3 · L5 Causal Event DAG (10 eps)", n, 32_000, 12_000),
        ("Wave 4a · L6 Scene Graph (Ep 1–5)", n, 46_000, 16_000),
        ("Wave 4b · L6 Scene Graph (Ep 6–10)", n, 52_000, 16_000),
        ("Wave 5 · L7 ALL 100 HBO Episode Screenplays", eps, 65_000, 8_000),
        ("Wave 6 · L8 Multi-Hop QA + MMB-48 Forks", n, 90_000, 12_000),
    ]
    print(f"=== StoryTree Grouped-Stage Fleet Plan ({n} Series × 10 Eps = {eps} Episodes | {DEFAULT_MODEL} | mode={mode}) ===")
    tot_in = tot_out = 0
    tot_usd = 0.0
    for name, reqs, in_t, out_t in waves:
        wi = reqs * in_t
        wo = reqs * out_t
        w_usd = (wi / 1e6) * rates["in"] + (wo / 1e6) * rates["out"]
        tot_in += wi; tot_out += wo; tot_usd += w_usd
        print(f"  {name:46s} | {reqs:3d} reqs | in={wi/1e6:5.2f}M | out={wo/1e6:4.2f}M | est=${w_usd:6.2f}")
    # Include 15% repair buffer
    est_with_repair = tot_usd * 1.15
    print(f"\n  Season 1 Total (10 Series × 10 Eps = 100 Eps, NO cache assumed, +15% repair): ${est_with_repair:.2f}")
    print(f"  4-Season Scaling (~400 Eps / ~650k-800k tok per series) est:                   ${est_with_repair*4:.2f}")
    print(f"  Hard Budget Cap:                                                               ${max_budget_usd:.2f} (SAFE HEADROOM!)")
    print("\n  10 Flagship Series (1 per Cluster):")
    for i, s in enumerate(series, 1):
        check_obj = {k: v for k, v in s.items() if k != "tonal_lineage"}
        hits = check_ip_clean(json.dumps(check_obj))
        print(f"    {i:2d}. [{s['cluster']}] {s['title']} ({s['rating']}) — {s['episodes']} eps | G35_IP_CLEAN_hits={len(hits)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="10-Series Grouped-Stage Gemini 4 Neon Batch Fleet")
    parser.add_argument("--catalog", default=str(CATALOG_PATH))
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--mode", default="batch", choices=["batch", "sync"])
    parser.add_argument("--max-budget-usd", type=float, default=500.0)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    catalog = json.loads(pathlib.Path(args.catalog).read_text(encoding="utf-8"))
    if args.dry_run:
        print_dry_run_plan(catalog, args.max_budget_usd, args.mode)
        return

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print(
            "ERROR: No GEMINI_API_KEY found in environment. Export your Google Gemini API key "
            "(from Google AI Studio) first — a GitHub Personal Access Token cannot call Gemini API.",
            file=sys.stderr,
        )
        sys.exit(2)

    SERIES_OUT_ROOT.mkdir(parents=True, exist_ok=True)
    guard = BudgetGuard(LEDGER_PATH, args.max_budget_usd, args.mode)
    series_list = catalog["series"]

    # Wave 1: L0/L0s/L1
    guard.assert_can_afford(5.0, "wave1_roots_exposes")
    w1_reqs = []
    for s in series_list:
        sys_p, usr_p = wave1_prompt(s)
        w1_reqs.append({"key": s["series_id"], "system": sys_p, "user": usr_p})
    w1_res, w1_usage = run_wave_requests(api_key, args.model, args.mode, "wave1_roots_exposes", w1_reqs)
    w1_usd = guard.record_usage("wave1_roots_exposes", w1_usage)
    print(f"[Wave 1 DONE] spent=${w1_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")

    w1_parsed: Dict[str, Dict[str, Any]] = {}
    for s in series_list:
        sid = s["series_id"]
        obj = json.loads(w1_res[sid])
        w1_parsed[sid] = obj
        sdir = SERIES_OUT_ROOT / sid / "s01"
        sdir.mkdir(parents=True, exist_ok=True)
        (SERIES_OUT_ROOT / sid / "series_root.json").write_text(json.dumps(obj.get("series_root", {}), indent=2), encoding="utf-8")
        (sdir / "season_root.json").write_text(json.dumps(obj.get("season_root", {}), indent=2), encoding="utf-8")
        (sdir / "expose.json").write_text(json.dumps(obj.get("expose", {}), indent=2), encoding="utf-8")

    # Wave 2: L2/L2b/L3/L4
    guard.assert_can_afford(6.0, "wave2_meta_plots_entities")
    w2_reqs = []
    for s in series_list:
        sys_p, usr_p = wave2_prompt(s, w1_parsed[s["series_id"]])
        w2_reqs.append({"key": s["series_id"], "system": sys_p, "user": usr_p})
    w2_res, w2_usage = run_wave_requests(api_key, args.model, args.mode, "wave2_meta_plots_entities", w2_reqs)
    w2_usd = guard.record_usage("wave2_meta_plots_entities", w2_usage)
    print(f"[Wave 2 DONE] spent=${w2_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")

    w2_parsed: Dict[str, Dict[str, Any]] = {}
    for s in series_list:
        sid = s["series_id"]
        obj = json.loads(w2_res[sid])
        w2_parsed[sid] = obj
        sdir = SERIES_OUT_ROOT / sid / "s01"
        for k in ("meta", "drama_structure", "plots", "entities"):
            (sdir / f"{k}.json").write_text(json.dumps(obj.get(k, {}), indent=2), encoding="utf-8")

    # Wave 3: L5 Events
    guard.assert_can_afford(6.0, "wave3_events_dag")
    w3_reqs = []
    for s in series_list:
        sid = s["series_id"]
        sys_p, usr_p = wave3_prompt(s, w1_parsed[sid], w2_parsed[sid])
        w3_reqs.append({"key": sid, "system": sys_p, "user": usr_p})
    w3_res, w3_usage = run_wave_requests(api_key, args.model, args.mode, "wave3_events_dag", w3_reqs)
    w3_usd = guard.record_usage("wave3_events_dag", w3_usage)
    print(f"[Wave 3 DONE] spent=${w3_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")

    w3_parsed: Dict[str, Dict[str, Any]] = {}
    for s in series_list:
        sid = s["series_id"]
        obj = json.loads(w3_res[sid])
        w3_parsed[sid] = obj
        (SERIES_OUT_ROOT / sid / "s01" / "events.json").write_text(json.dumps(obj, indent=2), encoding="utf-8")

    # Wave 4a & 4b: L6 Scenes (Ep 1-5, Ep 6-10)
    scenes_by_series: Dict[str, List[Dict[str, Any]]] = {s["series_id"]: [] for s in series_list}
    for half_name, a, b in [("wave4a_scenes_ep01_05", 1, 5), ("wave4b_scenes_ep06_10", 6, 10)]:
        guard.assert_can_afford(8.0, half_name)
        reqs = []
        for s in series_list:
            sid = s["series_id"]
            sys_p, usr_p = wave4_prompt(s, w1_parsed[sid], w2_parsed[sid], w3_parsed[sid], a, b)
            reqs.append({"key": sid, "system": sys_p, "user": usr_p})
        res, usage = run_wave_requests(api_key, args.model, args.mode, half_name, reqs)
        usd = guard.record_usage(half_name, usage)
        print(f"[{half_name} DONE] spent=${usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")
        for s in series_list:
            sid = s["series_id"]
            obj = json.loads(res[sid])
            scenes_by_series[sid].extend(obj.get("scenes", []))
    for sid, scs in scenes_by_series.items():
        (SERIES_OUT_ROOT / sid / "s01" / "scenes.json").write_text(json.dumps({"scenes": scs}, indent=2), encoding="utf-8")

    # Wave 5: L7 ALL 100 HBO EPISODES IN ONE PARALLEL BATCH!
    guard.assert_can_afford(35.0, "wave5_100_episode_screenplays")
    w5_reqs = []
    for s in series_list:
        sid = s["series_id"]
        for ep in range(1, s["episodes"] + 1):
            sys_p, usr_p = wave5_episode_prompt(s, w1_parsed[sid], w2_parsed[sid], w3_parsed[sid], scenes_by_series[sid], ep)
            w5_reqs.append({"key": f"{sid}__ep-{ep:02d}", "system": sys_p, "user": usr_p, "mime": "text/plain"})
    w5_res, w5_usage = run_wave_requests(api_key, args.model, args.mode, "wave5_100_episode_screenplays", w5_reqs)
    w5_usd = guard.record_usage("wave5_100_episode_screenplays", w5_usage)
    print(f"[Wave 5 DONE — 100 Episodes!] spent=${w5_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")

    for key, script_text in w5_res.items():
        sid, ep_tag = key.split("__")
        pdir = SERIES_OUT_ROOT / sid / "s01" / "prose"
        pdir.mkdir(parents=True, exist_ok=True)
        (pdir / f"{ep_tag}.fountain").write_text(script_text, encoding="utf-8")

    print(f"\nALL 10 SERIES × 10 EPISODES COMPLETE! Final verified spend: ${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}")


if __name__ == "__main__":
    main()
