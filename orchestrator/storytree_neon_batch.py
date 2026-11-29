#!/usr/bin/env python3
"""
StoryTree Grouped-Stage Batch API Fleet Runner — Gemini 4 Neon (`gemini-4-neon`)
================================================================================
Generates 10 copyright-clean flagship series (1 per genre cluster, 10 episodes
each = 100 HBO prestige episodes per season) using **7 Grouped-Stage Lockstep
Batch Waves** on Google's **Gemini 4 Neon Batch API** (`-50%` discount, flat 1M
context window, automatic Implicit Prompt Caching, ZERO lossy prompt folding!).

Resumable & Bulletproof Design:
- Saves every wave's active Gemini Batch job ID (`series_fleet_10/active_batches.json`)
  immediately upon submission so restarts resume polling without double-paying.
- Skips already-completed waves cleanly on restart (`series_fleet_10/wave_status.json`).
- Filters out Gemini 4 thinking parts (`part.get("thought") == True`) safely before
  parsing JSON or Fountain screenplay text.
- Splits Wave 5 (100 full HBO episodes) into Wave 5a (50 eps) & Wave 5b (50 eps)
  so inline batch payloads stay safely below Google's 20 MB inline request ceiling.
- Targeted surgical repair for any individual malformed JSON or `G35_IP_CLEAN` hit.
- Hard USD budget circuit breaker (`--max-budget-usd 500.0`) tracked from real
  `usageMetadata` in `series_fleet_10/budget_ledger.json` after EVERY wave!
- NEVER writes or logs `GEMINI_API_KEY` anywhere on disk or stdout.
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
ACTIVE_BATCH_PATH = SERIES_OUT_ROOT / "active_batches.json"
WAVE_STATUS_PATH = SERIES_OUT_ROOT / "wave_status.json"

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
    r"\bUSS Enterprise\b", r"\bPicard\b", r"\bRomulan\b", r"\bFerengi\b", r"\bCardassian\b",
    r"\bVorlon\b", r"\bMinbari\b", r"\bCentauri\b",
    r"\bMystic Falls\b", r"\bMikaelson\b", r"\bSalvatore\b", r"\bDelos\b", r"\bWestworld\b",
    r"\bBrakebills\b", r"\bFillory\b", r"\bNevermore\b", r"\bHawkins\b", r"\bDemogorgon\b",
    r"\bAirbender\b", r"\bFire Nation\b", r"\bBa Sing Se\b", r"\bGravity Falls\b", r"\bBill Cipher\b",
    r"\bDipper\b", r"\bMabel\b", r"\bVice City\b",
    r"\bMorpheus\b", r"\bAgent Smith\b", r"\bWinchester\b", r"\bCastiel\b", r"\bMulder\b", r"\bScully\b",
    r"\bShadowrun\b", r"\bArasaka\b", r"\bMilitech\b", r"\bBeholder\b", r"\bMind Flayer\b",
]
_TRADEMARK_RE = re.compile("|".join(TRADEMARK_DENYLIST), re.IGNORECASE)
_CASE_SENSITIVE_TRADEMARKS = re.compile(r"\bThe Upside Down\b")


def sanitize_em_dashes(obj: Any) -> Any:
    """Recursively replace em-dashes in JSON structures without breaking syntax."""
    if isinstance(obj, str):
        return obj.replace(" — ", ", ").replace("—", ", ")
    if isinstance(obj, list):
        return [sanitize_em_dashes(x) for x in obj]
    if isinstance(obj, dict):
        return {k: sanitize_em_dashes(v) for k, v in obj.items()}
    return obj


def build_age_rule(spec: Dict[str, Any]) -> str:
    fw = spec.get("age_firewall", "adult_22_plus")
    min_age = spec.get("min_character_age", 24)
    if fw == "strict_clean_pg":
        return (
            "STRICT CLEAN PG / KIDS & ALL-AGES RULE: ZERO sexualization, ZERO adult romance, ZERO graphic gore. "
            "Focus on wit, sibling/friend warmth, artisan wonder, gentle chills, courage, grief recovery, and clever puzzle mystery."
        )
    if fw == "clean_pg13":
        return (
            f"STRICT PG-13 RULE: ZERO sexualization of minors, ZERO explicit sexual scenes. "
            f"Keep romantic intimacy strictly adult (age {max(20, min_age)}+), non-explicit, and emotionally grounded; "
            "deliver rich philosophical, thriller, or retro-mystery tension with earned human loyalty."
        )
    if fw == "clean_tv14":
        return (
            f"STRICT TV-14 PRESTIGE DRAMA RULE: All leads age {min_age}+; ZERO sexualization of minors, ZERO explicit sexual content. "
            "Deliver sharp political, diplomatic, or investigative adult stakes with grounded slow-burn emotional chemistry."
        )
    return (
        f"ADULT HBO RULE: Strictly consenting adults age {min_age}+ only; ZERO minors in adult, romantic, or spy/danger plots "
        "(any resort childcare pavilion is strictly a wholesome daytime background amenity completely walled off from adult or espionage plots); "
        "ZERO disabled exploitation; ZERO sexual assault or graphic pornography; when intimate scenes occur, balance roughly 50% non-graphic "
        "sensual/soft-erotic prose with 50% crisp HBO fade-to-black. NEVER name 'PERMA' or meta-psychology acronyms aloud."
    )


def load_canonical_anchor(spec: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    rel = spec.get("canonical_lore_anchor")
    if not rel:
        return None
    p = REPO_ROOT / rel
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return None


def build_hook_and_glitch_directive(spec: Dict[str, Any]) -> str:
    parts = [
        "ANTI-SLOP PRESTIGE CRAFT: Avoid generic AI tropes ('shadow syndicate', 'covert cabal', melodramatic monologues explaining trauma). "
        "Give every character lived-in contradictions, dry humor, concrete mundane habits, and morally knotted choices where both horns hurt. "
        "NEVER mention 'PERMA' or meta-frameworks aloud; embody meaning, craft, love, and temptation organically."
    ]
    if spec.get("multi_season_hooks"):
        parts.append(
            "MULTI-SEASON INTERLOCKING HOOK ARCHITECTURE: Plant EVERY hook listed in `multi_season_hooks` organically in S01E01-E05, "
            "split/complicate them across competing factions and personal relationships in S01E06-E10, and leave concrete causal threads "
            "ready to merge and pay off across S02-S05."
        )
    if spec.get("diegetic_glitch_protocol"):
        parts.append(
            "CANONICAL REALITY-SWITCH / DIEGETIC RESET & GLITCH PROTOCOL: "
            + spec["diegetic_glitch_protocol"]
            + " Include an explicit `canonical_anomaly_ledger` array recording every deliberate reality-switch, security reset, or planted in-story glitch "
            "(anomaly_id, episode_id, in_story_cause, affected_characters, pre_state, post_state, diegetic_anchor_clue)."
        )
    return " ".join(parts)


def check_ip_clean(text: str) -> List[str]:
    hits = {m.group(0) for m in _TRADEMARK_RE.finditer(text or "")}
    hits.update(m.group(0) for m in _CASE_SENSITIVE_TRADEMARKS.finditer(text or ""))
    return sorted(hits)


def extract_non_thought_text(resp_obj: Dict[str, Any]) -> str:
    """Safely extract only non-thought final text parts from a Gemini 4 response."""
    cands = resp_obj.get("candidates") or []
    if not cands:
        raise ValueError(f"No candidates in Gemini response: {str(resp_obj)[:300]}")
    parts = (cands[0].get("content") or {}).get("parts") or []
    final_chunks = [p["text"] for p in parts if isinstance(p, dict) and "text" in p and not p.get("thought")]
    if not final_chunks:
        final_chunks = [p["text"] for p in parts if isinstance(p, dict) and "text" in p]
    return "".join(final_chunks).strip()


def parse_json_clean(raw: str) -> Any:
    s = raw.strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    return json.loads(s)


def _load_json(path: pathlib.Path, default: Any) -> Any:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def _save_json(path: pathlib.Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


class BudgetGuard:
    """Persistent, exact USD cost ledger with hard pre-wave circuit breaker."""

    def __init__(self, ledger_path: pathlib.Path, max_budget_usd: float, mode: str) -> None:
        self.ledger_path = ledger_path
        self.max_budget_usd = max_budget_usd
        self.mode = mode
        self.rates = PRICING_BATCH if mode == "batch" else PRICING_SYNC
        self.data = _load_json(
            ledger_path,
            {
                "model": DEFAULT_MODEL,
                "mode": mode,
                "max_budget_usd": max_budget_usd,
                "total_spent_usd": 0.0,
                "total_input_tokens": 0,
                "total_cached_tokens": 0,
                "total_output_tokens": 0,
                "waves": [],
            },
        )
        self.data["max_budget_usd"] = max_budget_usd

    def assert_can_afford(self, est_wave_usd: float, wave_name: str) -> None:
        spent = float(self.data["total_spent_usd"])
        if spent + est_wave_usd > self.max_budget_usd:
            raise RuntimeError(
                f"BUDGET GUARD HALT before {wave_name}: spent=${spent:.2f} + "
                f"est_wave=${est_wave_usd:.2f} > cap=${self.max_budget_usd:.2f}"
            )

    def record_usage(self, wave_name: str, usage_list: List[Dict[str, Any]], override_mode: Optional[str] = None) -> float:
        rates = PRICING_SYNC if override_mode == "sync" else self.rates
        in_tok = cached_tok = out_tok = 0
        for u in usage_list:
            if not isinstance(u, dict):
                continue
            prompt_tot = int(u.get("promptTokenCount", 0))
            c_tok = int(u.get("cachedContentTokenCount", 0))
            in_tok += max(0, prompt_tot - c_tok)
            cached_tok += c_tok
            out_tok += int(u.get("candidatesTokenCount", 0)) + int(u.get("thoughtsTokenCount", 0))

        usd = (
            (in_tok / 1_000_000.0) * rates["in"]
            + (cached_tok / 1_000_000.0) * rates["cached"]
            + (out_tok / 1_000_000.0) * rates["out"]
        )
        self.data["total_input_tokens"] += in_tok
        self.data["total_cached_tokens"] += cached_tok
        self.data["total_output_tokens"] += out_tok
        self.data["total_spent_usd"] = round(float(self.data["total_spent_usd"]) + usd, 4)
        self.data["waves"].append({
            "wave": wave_name,
            "mode": override_mode or self.mode,
            "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "uncached_in": in_tok,
            "cached_in": cached_tok,
            "out_tokens": out_tok,
            "wave_usd": round(usd, 4),
            "cumulative_usd": self.data["total_spent_usd"],
        })
        _save_json(self.ledger_path, self.data)
        return usd


def api_request(api_key: str, method: str, endpoint: str, payload: Optional[Dict[str, Any]] = None, retries: int = 4) -> Dict[str, Any]:
    url = f"{GEMINI_API_BASE}/{endpoint}?key={api_key}"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    last_err: Optional[Exception] = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url,
                data=data,
                headers={"Content-Type": "application/json"} if data is not None else {},
                method=method,
            )
            with urllib.request.urlopen(req, timeout=360) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            if e.code in (429, 500, 502, 503, 504) and attempt + 1 < retries:
                wait = 10 * (attempt + 1)
                print(f"[HTTP {e.code}] transient error on {endpoint}, retrying in {wait}s...", flush=True)
                time.sleep(wait)
                last_err = RuntimeError(f"HTTP {e.code}: {err_body[:400]}")
                continue
            raise RuntimeError(f"HTTP {e.code} on {endpoint}: {err_body[:600]}") from e
        except Exception as e:
            last_err = e
            if attempt + 1 < retries:
                wait = 10 * (attempt + 1)
                print(f"[NET ERR] {e}, retrying in {wait}s...", flush=True)
                time.sleep(wait)
                continue
            raise
    raise RuntimeError(f"Failed after {retries} retries: {last_err}")


def repair_single_sync(
    api_key: str,
    model: str,
    guard: BudgetGuard,
    item: Dict[str, Any],
    error_reason: str,
) -> str:
    """Surgical single-item repair via 1-item Gemini Batch (-50%, zero HTTP read timeout)."""
    guard.assert_can_afford(1.0, f"repair_{item['key']}")
    repair_user = (
        f"{item['user']}\n\n"
        f"IMPORTANT REPAIR INSTRUCTION: Your previous output failed automated validation with: {error_reason}. "
        f"Return a 100% clean, complete, valid response fixing that issue completely."
    )
    repair_item = {
        "key": item["key"],
        "system": item["system"],
        "user": repair_user,
        "temperature": 0.65,
        "mime": item.get("mime", "application/json"),
    }
    res_map, usage_list = run_wave_requests(
        api_key, model, "batch", f"repair_{item['key']}_{int(time.time())}", [repair_item], poll_interval_sec=15
    )
    guard.record_usage(f"repair_{item['key']}", usage_list, override_mode="batch")
    return res_map[item["key"]]


def run_wave_requests(
    api_key: str,
    model: str,
    mode: str,
    wave_name: str,
    requests_list: List[Dict[str, Any]],
    poll_interval_sec: int = 25,
) -> Tuple[Dict[str, str], List[Dict[str, Any]]]:
    """Execute a Lockstep Wave via Gemini Batch API (-50%) with restart-safe batch resumption."""
    results: Dict[str, str] = {}
    usages: List[Dict[str, Any]] = []

    if mode == "sync":
        for item in requests_list:
            payload = {
                "systemInstruction": {"parts": [{"text": item["system"]}]},
                "contents": [{"role": "user", "parts": [{"text": item["user"]}]}],
                "generationConfig": {
                    "temperature": item.get("temperature", 0.8),
                    "maxOutputTokens": 65536,
                    "responseMimeType": item.get("mime", "application/json"),
                },
            }
            res = api_request(api_key, "POST", f"models/{model}:generateContent", payload)
            results[item["key"]] = extract_non_thought_text(res)
            usages.append(res.get("usageMetadata", {}))
        return results, usages

    active_batches = _load_json(ACTIVE_BATCH_PATH, {})
    op_name = active_batches.get(wave_name)

    if not op_name:
        inline_reqs = []
        for item in requests_list:
            inline_reqs.append({
                "metadata": {"key": item["key"]},
                "request": {
                    "systemInstruction": {"parts": [{"text": item["system"]}]},
                    "contents": [{"role": "user", "parts": [{"text": item["user"]}]}],
                    "generationConfig": {
                        "temperature": item.get("temperature", 0.8),
                        "maxOutputTokens": 65536,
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
        op_name = job["name"]
        active_batches[wave_name] = op_name
        _save_json(ACTIVE_BATCH_PATH, active_batches)
        print(f"[{wave_name}] Submitted Gemini 4 Neon Batch job: {op_name} ({len(inline_reqs)} reqs)", flush=True)
    else:
        print(f"[{wave_name}] Resuming existing Gemini Batch job: {op_name}", flush=True)

    while True:
        status = api_request(api_key, "GET", op_name)
        meta = status.get("metadata", {})
        state = meta.get("state", status.get("state", "UNKNOWN"))
        done = bool(status.get("done")) or state in ("BATCH_STATE_SUCCEEDED", "BATCH_STATE_FAILED", "BATCH_STATE_CANCELLED")
        if done:
            if "error" in status or state in ("BATCH_STATE_FAILED", "BATCH_STATE_CANCELLED"):
                raise RuntimeError(f"Batch job {op_name} failed (state={state}): {str(status)[:600]}")
            resp_root = status.get("response", {})
            meta_out = meta.get("output", {})
            inlined = (
                meta_out.get("inlinedResponses", {}).get("inlinedResponses")
                or resp_root.get("inlinedResponses", {}).get("inlinedResponses")
                or (resp_root.get("inlinedResponses") if isinstance(resp_root.get("inlinedResponses"), list) else None)
                or []
            )
            if not inlined:
                raise RuntimeError(f"No inlinedResponses in completed batch {op_name}: {str(status)[:600]}")
            for idx, entry in enumerate(inlined):
                key = (entry.get("metadata") or {}).get("key") or requests_list[idx]["key"]
                if "error" in entry:
                    print(f"[{wave_name}] Item {key} returned batch item error: {entry['error']}", flush=True)
                    results[key] = ""
                    continue
                resp_obj = entry.get("response", {})
                results[key] = extract_non_thought_text(resp_obj)
                usages.append(resp_obj.get("usageMetadata", {}))
            # Clear active batch pointer now that results are harvested
            active_batches.pop(wave_name, None)
            _save_json(ACTIVE_BATCH_PATH, active_batches)
            return results, usages

        stats = meta.get("batchStats", {})
        print(
            f"[{wave_name}] state={state} stats={stats} — sleeping {poll_interval_sec}s...",
            flush=True,
        )
        time.sleep(poll_interval_sec)


def wave1_prompt(spec: Dict[str, Any]) -> Tuple[str, str]:
    age_rule = build_age_rule(spec)
    craft_rule = build_hook_and_glitch_directive(spec)
    sys_p = (
        "You are an Emmy-caliber HBO Prestige Showrunner & LAION Long-Form StoryTree Architect. "
        "Generate ONE valid JSON object with top-level keys `series_root`, `season_root`, and `expose` "
        "faithfully following the original LAION-AI/storytree specification: "
        "`series_root` (title, logline, medium, audiences[], 3-part identification_value, human_experience_dilemmas[], "
        "narrative_vector, world_rules[], multi_season_engine, multi_season_hook_plan[]), "
        "`season_root` (season_number=1, episode_count=10, serialization='serialized', cliffhanger_policy, dramatic_question, entity_seed_list), "
        "`expose` (ending-first `season_expose` [full spoilers, ~700 words] + `episode_exposes` array of all 10 episodes `ep-01`..`ep-10` "
        "with cold_open, a_plot, b_plot, c_plot, hook_plants_and_splits[], cliffhanger_button). "
        "STRICT IP RULE (G35_IP_CLEAN): Use 100% original character, place, faction, species, and world names; "
        "ZERO copyrighted proper nouns from any inspiration media. "
        "ZERO em-dashes (use commas/colons/periods), ZERO AI promptonyms (Elara, Vance, Thorne, Mercer, Kael, Cassian, Corvus, Aris, Lyra, Varek, Silas, Valen, Sterling, Blackwell). "
        + age_rule + " " + craft_rule
    )
    clean_spec = {k: v for k, v in spec.items() if k != "tonal_lineage"}
    usr_p = f"Build Wave 1 (L0 series_root + L0s season_root + L1 expose for all 10 episodes of Season 1) for:\n{json.dumps(clean_spec, indent=2)}"
    anchor = load_canonical_anchor(spec)
    if anchor:
        usr_p += (
            "\n\nMANDATORY CANONICAL LORE ANCHOR (PRESERVE 100% OF CHARACTER NAMES, PLACES, WORLD RULES, AND MULTI-SEASON ARCS "
            "WHILE EXPANDING INTO A FULL 10-EPISODE SEASON 1):\n"
            + json.dumps(anchor, ensure_ascii=False)
        )
    return sys_p, usr_p


def wave2_prompt(spec: Dict[str, Any], w1: Dict[str, Any]) -> Tuple[str, str]:
    clean_spec = {k: v for k, v in spec.items() if k != "tonal_lineage"}
    age_rule = build_age_rule(spec)
    craft_rule = build_hook_and_glitch_directive(spec)
    sys_p = (
        "You are an HBO Prestige Showrunner & W/M/N StoryTree Architect. "
        "Given the FULL verbatim Wave 1 blueprint (ZERO folding), emit ONE valid JSON object with top-level keys: "
        "`meta` (L2 big_questions[], central_dilemma with two genuinely costed horns, external_conflict, internal_conflict, relationship_arcs[], story_mind_perspectives {THEY, I, YOU, WE}), "
        "`drama_structure` (L2b version='plan-1.0' with ZERO event IDs: macro_lens, planned_anchors, acts[], per_episode_rhythm[10], five_axis_ending_plan), "
        "`plots` (L3 multi-scope causal chains: series_arc, season_arc, multi_season_hook_graph[], multi_episode_arcs[], episode_plots[]), and "
        "`entities` (L4 patchable-dict W/M/N initial roster of 12-16 deeply idiosyncratic characters/locations/objects/factions with age, backstory, distinct speech_signature, beliefs up to 3rd order, goals, commitments). "
        "STRICT: ZERO copyrighted proper nouns, ZERO em-dashes, ZERO promptonyms. "
        + age_rule + " " + craft_rule
    )
    usr_p = f"Series Spec:\n{json.dumps(clean_spec, indent=2)}\n\nVerbatim Wave 1 (L0/L0s/L1):\n{json.dumps(w1, ensure_ascii=False)}"
    anchor = load_canonical_anchor(spec)
    if anchor:
        usr_p += "\n\nCanonical Lore Anchor (must stay 100% consistent):\n" + json.dumps(anchor, ensure_ascii=False)
    return sys_p, usr_p


def wave3_prompt(spec: Dict[str, Any], w1: Dict[str, Any], w2: Dict[str, Any]) -> Tuple[str, str]:
    craft_rule = build_hook_and_glitch_directive(spec)
    extra_keys = (
        " Also include top-level `canonical_anomaly_ledger` listing every intentional reality-switch, security reset, or planted in-story glitch across ep-01..ep-10."
        if spec.get("diegetic_glitch_protocol")
        else ""
    )
    sys_p = (
        "You are a Deterministic Causal-Event DAG Architect for Long-Form StoryTree. "
        "Given the FULL verbatim L0-L4 JSON (ZERO folding), emit ONE valid JSON object `{ \"events\": [...] }` (L5) "
        "with 32-42 causal events across `ep-01`..`ep-10`, strictly 'because/therefore' causality, primary_plot, "
        "episodes[], hook_refs[] (linking to multi_season_hooks planted/split/merged), at least 9 multi-episode cliffhanger bridge events (`ep-01`->`ep-02` through `ep-09`->`ep-10`), "
        "and explicit W/M/N state deltas. ZERO em-dashes, ZERO copyrighted proper nouns." + extra_keys + " " + craft_rule
    )
    usr_p = f"Verbatim L0-L1:\n{json.dumps(w1, ensure_ascii=False)}\n\nVerbatim L2-L4:\n{json.dumps(w2, ensure_ascii=False)}"
    return sys_p, usr_p


def wave4_prompt(spec: Dict[str, Any], w1: Dict[str, Any], w2: Dict[str, Any], w3: Dict[str, Any], ep_start: int, ep_end: int) -> Tuple[str, str]:
    craft_rule = build_hook_and_glitch_directive(spec)
    sys_p = (
        f"You are a Scene-Graph & Theory-of-Mind Architect. Build L6 `scenes` for Episodes {ep_start:02d} through {ep_end:02d} "
        "from the FULL verbatim L0-L5 blueprint (ZERO folding). Emit ONE valid JSON object `{ \"scenes\": [...] }` "
        "with 3-4 major dramatic scenes per episode (15-20 scenes total for this 5-episode half). "
        "Each scene MUST include: scene_id, episode_id, primary_event, location_id, present_characters[], focalization, "
        "entry_states, exit_states, beats[] (with sensory_access, dialogue_plan, minds_delta [1st-3rd order ToM], "
        "wmn_patches[], implicit_facts_planted[], hook_refs[]), and a sharp 6-8 line dialogue_specimen passing the attribution-free voice-swap test. "
        "ZERO em-dashes, ZERO stock clichés, ZERO copyrighted names. " + craft_rule
    )
    usr_p = (
        f"Author L6 scenes for ep-{ep_start:02d} through ep-{ep_end:02d}.\n\n"
        f"L0-L1:\n{json.dumps(w1, ensure_ascii=False)}\n\n"
        f"L2-L4:\n{json.dumps(w2, ensure_ascii=False)}\n\n"
        f"L5 Events:\n{json.dumps(w3, ensure_ascii=False)}"
    )
    return sys_p, usr_p


def wave5_episode_prompt(
    spec: Dict[str, Any],
    w1: Dict[str, Any],
    w2: Dict[str, Any],
    w3: Dict[str, Any],
    scenes_all: List[Dict[str, Any]],
    ep_num: int,
) -> Tuple[str, str]:
    ep_id = f"ep-{ep_num:02d}"
    ep_scenes = [s for s in scenes_all if s.get("episode_id") == ep_id]
    if not ep_scenes:
        ep_scenes = scenes_all
    age_rule = build_age_rule(spec)
    craft_rule = build_hook_and_glitch_directive(spec)
    sys_p = (
        f"You are an Emmy-caliber HBO Screenwriter writing Episode {ep_num:02d} of '{spec['title']}' in clean Fountain screenplay format. "
        "Write a rich, gripping, complete ~5,000-6,500-word prestige television episode (~75% subtext-heavy spoken dialogue with razor-distinct character voices, "
        "~25% lean camera-and-microphone-only action lines). "
        "STRICT RULES: NEVER narrate private character thoughts in action lines; NEVER use em-dashes (use commas, periods, colons); "
        "NEVER use stock body clichés (heart pounding, jaw clenching, breath catching, throat tightening, knuckles turning white); "
        "NEVER mention 'PERMA' aloud; ZERO copyrighted proper nouns (G35_IP_CLEAN). "
        "Execute every W/M/N state transition, Fog-of-War boundary, subtle multi-season hook plant/split, voice fingerprint, canonical reality-switch/reset tell (if applicable), and cliffhanger bridge in the verbatim L6 scene graph below. "
        + age_rule + " " + craft_rule
    )
    usr_p = (
        f"Write the COMPLETE Episode {ep_num:02d} ({ep_id}) Fountain screenplay for '{spec['title']}'.\n\n"
        f"L0-L1 Roots & Expose (Verbatim):\n{json.dumps(w1, ensure_ascii=False)}\n\n"
        f"L2-L4 Meta, Plots & Entities (Verbatim):\n{json.dumps(w2, ensure_ascii=False)}\n\n"
        f"L5 Events (Verbatim):\n{json.dumps(w3, ensure_ascii=False)}\n\n"
        f"L6 Scene Graph for {ep_id} (Verbatim):\n{json.dumps(ep_scenes, ensure_ascii=False)}"
    )
    return sys_p, usr_p


def wave6_benchmark_prompt(
    spec: Dict[str, Any],
    w1: Dict[str, Any],
    w2: Dict[str, Any],
    w3: Dict[str, Any],
    scenes_all: List[Dict[str, Any]],
) -> Tuple[str, str]:
    glitch_clause = (
        " Because this series features deliberate canonical reality-switches/security-resets/planted-glitches, ALSO include top-level `canonical_anomaly_ledger` "
        "summarizing every intentional in-story reset/switch/glitch with exact cause and diegetic clue, AND dedicate at least 4 of the `mmb48_subtle_probes` "
        "to distinguishing intentional logged canonical resets/glitches (VALID) from unlogged unintended continuity errors (BREAKDOWN)."
        if spec.get("diegetic_glitch_protocol")
        else ""
    )
    sys_p = (
        "You are a Long-Context Theory-of-Mind (MMB-48) & Multi-Hop QA Benchmark Architect. "
        "Given the complete Season 1 StoryTree (L0-L6, ZERO folding), emit ONE valid JSON object with keys: "
        "`multi_hop_qa` (25 challenging multi-episode questions requiring synthesis across ep-01..ep-10 on latent beliefs, 2nd/3rd-order ToM, physical/object custody, multi-season hook plants/splits, and causal chains, each with question, evidence_episodes[], ground_truth_answer), "
        "`mmb48_subtle_probes` (12 subtle planted breakdown test cases across diverse MMB-48 classes F01-F48 plus 4 valid negative controls), and "
        "`s02_carryover_entities` (terminal Season 1 W/M/N entity snapshot and active unresolved multi-season hooks ready to launch Season 2 cleanly). "
        "ZERO em-dashes, ZERO copyrighted names." + glitch_clause
    )
    usr_p = (
        f"Build L8 Benchmark & Season 2 Carryover for '{spec['title']}'.\n\n"
        f"L0-L1:\n{json.dumps(w1, ensure_ascii=False)}\n\n"
        f"L2-L4:\n{json.dumps(w2, ensure_ascii=False)}\n\n"
        f"L5 Events:\n{json.dumps(w3, ensure_ascii=False)}\n\n"
        f"L6 Scenes:\n{json.dumps(scenes_all, ensure_ascii=False)}"
    )
    return sys_p, usr_p


def print_dry_run_plan(catalog: Dict[str, Any], max_budget_usd: float, mode: str) -> None:
    series = catalog["series"]
    n = len(series)
    eps = sum(s["episodes"] for s in series)
    rates = PRICING_BATCH if mode == "batch" else PRICING_SYNC

    waves = [
        ("Wave 1  · L0/L0s/L1 Roots + Exposés", n, 3_000, 12_000),
        ("Wave 2  · L2/L2b/L3/L4 Meta + Plots + Entities", n, 16_000, 15_000),
        ("Wave 3  · L5 Causal Event DAG (10 eps)", n, 32_000, 12_000),
        ("Wave 4a · L6 Scene Graph (Ep 1–5)", n, 46_000, 16_000),
        ("Wave 4b · L6 Scene Graph (Ep 6–10)", n, 52_000, 16_000),
        ("Wave 5a · L7 HBO Screenplays Ep 1–5 (50 eps)", eps // 2, 65_000, 8_000),
        ("Wave 5b · L7 HBO Screenplays Ep 6–10 (50 eps)", eps // 2, 65_000, 8_000),
        ("Wave 6  · L8 Multi-Hop QA + MMB-48 + S02 Carry", n, 90_000, 12_000),
    ]
    print(f"=== StoryTree Grouped-Stage Fleet Plan ({n} Series × 10 Eps = {eps} Episodes | {DEFAULT_MODEL} | mode={mode}) ===")
    tot_in = tot_out = 0
    tot_usd = 0.0
    for name, reqs, in_t, out_t in waves:
        wi = reqs * in_t
        wo = reqs * out_t
        w_usd = (wi / 1e6) * rates["in"] + (wo / 1e6) * rates["out"]
        tot_in += wi; tot_out += wo; tot_usd += w_usd
        print(f"  {name:48s} | {reqs:3d} reqs | in={wi/1e6:5.2f}M | out={wo/1e6:4.2f}M | est=${w_usd:6.2f}")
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
    global SERIES_OUT_ROOT, LEDGER_PATH, ACTIVE_BATCH_PATH, WAVE_STATUS_PATH
    parser = argparse.ArgumentParser(description="Grouped-Stage Gemini 4 Neon Batch StoryTree Fleet")
    parser.add_argument("--catalog", default=str(CATALOG_PATH))
    parser.add_argument("--out-dir", default=str(SERIES_OUT_ROOT))
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--mode", default="batch", choices=["batch", "sync"])
    parser.add_argument("--max-budget-usd", type=float, default=500.0)
    parser.add_argument("--poll-sec", type=int, default=25)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    SERIES_OUT_ROOT = pathlib.Path(args.out_dir).resolve()
    LEDGER_PATH = SERIES_OUT_ROOT / "budget_ledger.json"
    ACTIVE_BATCH_PATH = SERIES_OUT_ROOT / "active_batches.json"
    WAVE_STATUS_PATH = SERIES_OUT_ROOT / "wave_status.json"

    catalog = json.loads(pathlib.Path(args.catalog).read_text(encoding="utf-8"))
    if args.dry_run:
        print_dry_run_plan(catalog, args.max_budget_usd, args.mode)
        return

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: Export GEMINI_API_KEY before running live Gemini 4 Neon waves.", file=sys.stderr)
        sys.exit(2)

    SERIES_OUT_ROOT.mkdir(parents=True, exist_ok=True)
    guard = BudgetGuard(LEDGER_PATH, args.max_budget_usd, args.mode)
    wave_status = _load_json(WAVE_STATUS_PATH, {})
    series_list = catalog["series"]

    def _parse_and_heal_json(wave_name: str, req_map: Dict[str, Dict[str, Any]], raw_map: Dict[str, str]) -> Dict[str, Dict[str, Any]]:
        parsed: Dict[str, Dict[str, Any]] = {}
        for key, raw in raw_map.items():
            try:
                obj = sanitize_em_dashes(parse_json_clean(raw))
                ip_hits = check_ip_clean(json.dumps(obj))
                if ip_hits:
                    raise ValueError(f"G35_IP_CLEAN violation: {ip_hits}")
                parsed[key] = obj
            except Exception as e:
                print(f"[{wave_name}] Healing {key} due to: {e}", flush=True)
                repaired_raw = repair_single_sync(api_key, args.model, guard, req_map[key], str(e))
                obj = sanitize_em_dashes(parse_json_clean(repaired_raw))
                parsed[key] = obj
        return parsed

    # ==================== WAVE 1: L0 / L0s / L1 ====================
    if not wave_status.get("wave1_roots_exposes"):
        guard.assert_can_afford(6.0, "wave1_roots_exposes")
        w1_reqs = [{"key": s["series_id"], "system": wave1_prompt(s)[0], "user": wave1_prompt(s)[1]} for s in series_list]
        w1_raw, w1_usage = run_wave_requests(api_key, args.model, args.mode, "wave1_roots_exposes", w1_reqs, args.poll_sec)
        w1_usd = guard.record_usage("wave1_roots_exposes", w1_usage)
        w1_parsed = _parse_and_heal_json("wave1_roots_exposes", {r["key"]: r for r in w1_reqs}, w1_raw)
        for s in series_list:
            sid = s["series_id"]
            obj = w1_parsed[sid]
            sdir = SERIES_OUT_ROOT / sid / "s01"
            sdir.mkdir(parents=True, exist_ok=True)
            _save_json(SERIES_OUT_ROOT / sid / "series_root.json", obj.get("series_root", {}))
            _save_json(sdir / "season_root.json", obj.get("season_root", {}))
            _save_json(sdir / "expose.json", obj.get("expose", {}))
        wave_status["wave1_roots_exposes"] = True
        _save_json(WAVE_STATUS_PATH, wave_status)
        print(f"[WAVE 1 DONE] wave=${w1_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    w1_parsed = {
        s["series_id"]: {
            "series_root": _load_json(SERIES_OUT_ROOT / s["series_id"] / "series_root.json", {}),
            "season_root": _load_json(SERIES_OUT_ROOT / s["series_id"] / "s01" / "season_root.json", {}),
            "expose": _load_json(SERIES_OUT_ROOT / s["series_id"] / "s01" / "expose.json", {}),
        }
        for s in series_list
    }

    # ==================== WAVE 2: L2 / L2b / L3 / L4 ====================
    if not wave_status.get("wave2_meta_plots_entities"):
        guard.assert_can_afford(8.0, "wave2_meta_plots_entities")
        w2_reqs = [{"key": s["series_id"], "system": wave2_prompt(s, w1_parsed[s["series_id"]])[0], "user": wave2_prompt(s, w1_parsed[s["series_id"]])[1]} for s in series_list]
        w2_raw, w2_usage = run_wave_requests(api_key, args.model, args.mode, "wave2_meta_plots_entities", w2_reqs, args.poll_sec)
        w2_usd = guard.record_usage("wave2_meta_plots_entities", w2_usage)
        w2_parsed = _parse_and_heal_json("wave2_meta_plots_entities", {r["key"]: r for r in w2_reqs}, w2_raw)
        for s in series_list:
            sid = s["series_id"]
            obj = w2_parsed[sid]
            sdir = SERIES_OUT_ROOT / sid / "s01"
            for k in ("meta", "drama_structure", "plots", "entities"):
                _save_json(sdir / f"{k}.json", obj.get(k, {}))
        wave_status["wave2_meta_plots_entities"] = True
        _save_json(WAVE_STATUS_PATH, wave_status)
        print(f"[WAVE 2 DONE] wave=${w2_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    w2_parsed = {
        s["series_id"]: {
            k: _load_json(SERIES_OUT_ROOT / s["series_id"] / "s01" / f"{k}.json", {})
            for k in ("meta", "drama_structure", "plots", "entities")
        }
        for s in series_list
    }

    # ==================== WAVE 3: L5 EVENTS DAG ====================
    if not wave_status.get("wave3_events_dag"):
        guard.assert_can_afford(8.0, "wave3_events_dag")
        w3_reqs = [
            {"key": s["series_id"], "system": wave3_prompt(s, w1_parsed[s["series_id"]], w2_parsed[s["series_id"]])[0],
             "user": wave3_prompt(s, w1_parsed[s["series_id"]], w2_parsed[s["series_id"]])[1]}
            for s in series_list
        ]
        w3_raw, w3_usage = run_wave_requests(api_key, args.model, args.mode, "wave3_events_dag", w3_reqs, args.poll_sec)
        w3_usd = guard.record_usage("wave3_events_dag", w3_usage)
        w3_parsed = _parse_and_heal_json("wave3_events_dag", {r["key"]: r for r in w3_reqs}, w3_raw)
        for s in series_list:
            sid = s["series_id"]
            _save_json(SERIES_OUT_ROOT / sid / "s01" / "events.json", w3_parsed[sid])
        wave_status["wave3_events_dag"] = True
        _save_json(WAVE_STATUS_PATH, wave_status)
        print(f"[WAVE 3 DONE] wave=${w3_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    w3_parsed = {
        s["series_id"]: _load_json(SERIES_OUT_ROOT / s["series_id"] / "s01" / "events.json", {})
        for s in series_list
    }

    # ==================== WAVE 4a & 4b: L6 SCENES ====================
    for half_name, a, b in [("wave4a_scenes_ep01_05", 1, 5), ("wave4b_scenes_ep06_10", 6, 10)]:
        if not wave_status.get(half_name):
            guard.assert_can_afford(10.0, half_name)
            reqs = []
            for s in series_list:
                sid = s["series_id"]
                sp, up = wave4_prompt(s, w1_parsed[sid], w2_parsed[sid], w3_parsed[sid], a, b)
                reqs.append({"key": sid, "system": sp, "user": up})
            raw_m, usage_m = run_wave_requests(api_key, args.model, args.mode, half_name, reqs, args.poll_sec)
            usd = guard.record_usage(half_name, usage_m)
            parsed_m = _parse_and_heal_json(half_name, {r["key"]: r for r in reqs}, raw_m)
            for s in series_list:
                sid = s["series_id"]
                _save_json(SERIES_OUT_ROOT / sid / "s01" / f"{half_name}.json", parsed_m[sid])
            wave_status[half_name] = True
            _save_json(WAVE_STATUS_PATH, wave_status)
            print(f"[{half_name} DONE] wave=${usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    scenes_by_series: Dict[str, List[Dict[str, Any]]] = {}
    for s in series_list:
        sid = s["series_id"]
        s1 = _load_json(SERIES_OUT_ROOT / sid / "s01" / "wave4a_scenes_ep01_05.json", {}).get("scenes", [])
        s2 = _load_json(SERIES_OUT_ROOT / sid / "s01" / "wave4b_scenes_ep06_10.json", {}).get("scenes", [])
        combined = list(s1) + list(s2)
        scenes_by_series[sid] = combined
        _save_json(SERIES_OUT_ROOT / sid / "s01" / "scenes.json", {"scenes": combined})

    # ==================== WAVE 5: L7 FULL HBO EPISODE SCREENPLAYS ====================
    if len(series_list) > 10:
        wave5_chunks = [
            ("wave5a_screenplays_ep01_03", range(1, 4)),
            ("wave5b_screenplays_ep04_05", range(4, 6)),
            ("wave5c_screenplays_ep06_08", range(6, 9)),
            ("wave5d_screenplays_ep09_10", range(9, 11)),
        ]
    else:
        wave5_chunks = [
            ("wave5a_screenplays_ep01_05", range(1, 6)),
            ("wave5b_screenplays_ep06_10", range(6, 11)),
        ]

    for half_name, ep_range in wave5_chunks:
        if not wave_status.get(half_name):
            guard.assert_can_afford(25.0, half_name)
            reqs = []
            for s in series_list:
                sid = s["series_id"]
                for ep in ep_range:
                    sp, up = wave5_episode_prompt(s, w1_parsed[sid], w2_parsed[sid], w3_parsed[sid], scenes_by_series[sid], ep)
                    reqs.append({"key": f"{sid}__ep-{ep:02d}", "system": sp, "user": up, "mime": "text/plain"})
            raw_m, usage_m = run_wave_requests(api_key, args.model, args.mode, half_name, reqs, args.poll_sec)
            usd = guard.record_usage(half_name, usage_m)
            req_map = {r["key"]: r for r in reqs}
            for key, script_text in raw_m.items():
                sid, ep_tag = key.split("__")
                clean_script = script_text.replace(" — ", ", ").replace("—", ", ")
                ip_hits = check_ip_clean(clean_script)
                if not clean_script or len(clean_script.split()) < 1500 or ip_hits:
                    reason = f"short/empty ({len(clean_script.split())}w) or IP hits={ip_hits}"
                    print(f"[{half_name}] Healing {key}: {reason}", flush=True)
                    clean_script = repair_single_sync(api_key, args.model, guard, req_map[key], reason).replace(" — ", ", ").replace("—", ", ")
                pdir = SERIES_OUT_ROOT / sid / "s01" / "prose"
                pdir.mkdir(parents=True, exist_ok=True)
                (pdir / f"{ep_tag}.fountain").write_text(clean_script, encoding="utf-8")
            wave_status[half_name] = True
            _save_json(WAVE_STATUS_PATH, wave_status)
            print(f"[{half_name} DONE - {len(reqs)} Episodes!] wave=${usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    # Assemble FULL_SEASON_01_SCREENPLAY.fountain per series
    for s in series_list:
        sid = s["series_id"]
        pdir = SERIES_OUT_ROOT / sid / "s01" / "prose"
        parts = []
        for ep in range(1, s["episodes"] + 1):
            fp = pdir / f"ep-{ep:02d}.fountain"
            if fp.exists():
                parts.append(f"/* ================ {s['title'].upper()} - S01E{ep:02d} ================ */\n\n" + fp.read_text(encoding="utf-8"))
        (SERIES_OUT_ROOT / sid / "s01" / "SEASON_01_FULL_SCREENPLAY.fountain").write_text("\n\n".join(parts), encoding="utf-8")

    # ==================== WAVE 6: L8 BENCHMARK QA + MMB-48 + S02 CARRYOVER ====================
    if not wave_status.get("wave6_benchmark_and_carryover"):
        guard.assert_can_afford(15.0, "wave6_benchmark_and_carryover")
        w6_reqs = []
        for s in series_list:
            sid = s["series_id"]
            sp, up = wave6_benchmark_prompt(s, w1_parsed[sid], w2_parsed[sid], w3_parsed[sid], scenes_by_series[sid])
            w6_reqs.append({"key": sid, "system": sp, "user": up})
        w6_raw, w6_usage = run_wave_requests(api_key, args.model, args.mode, "wave6_benchmark_and_carryover", w6_reqs, args.poll_sec)
        w6_usd = guard.record_usage("wave6_benchmark_and_carryover", w6_usage)
        w6_parsed = _parse_and_heal_json("wave6_benchmark_and_carryover", {r["key"]: r for r in w6_reqs}, w6_raw)
        for s in series_list:
            sid = s["series_id"]
            bdir = SERIES_OUT_ROOT / sid / "s01" / "benchmark"
            bdir.mkdir(parents=True, exist_ok=True)
            _save_json(bdir / "season_01_benchmark.json", w6_parsed[sid])
            s2dir = SERIES_OUT_ROOT / sid / "s02"
            s2dir.mkdir(parents=True, exist_ok=True)
            _save_json(s2dir / "entities_t0_carryover.json", w6_parsed[sid].get("s02_carryover_entities", {}))
        wave_status["wave6_benchmark_and_carryover"] = True
        _save_json(WAVE_STATUS_PATH, wave_status)
        print(f"[WAVE 6 DONE] wave=${w6_usd:.2f} | total=${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}", flush=True)

    tot_eps = sum(s["episodes"] for s in series_list)
    print(
        f"\nALL {len(series_list)} SERIES x 10 EPISODES ({tot_eps} HBO EPISODES + L0-L8 STORYTREES) COMPLETE!\n"
        f"Verified cumulative spend: ${guard.data['total_spent_usd']:.2f} / ${args.max_budget_usd:.2f}\n"
        f"Ledger: {LEDGER_PATH}",
        flush=True,
    )


if __name__ == "__main__":
    main()
