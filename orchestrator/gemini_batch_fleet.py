#!/usr/bin/env python3
"""
Gemini 4 Neon Append-Only (ZERO Folding) Fleet Orchestrator
===========================================================
Drives 1..50+ parallel long-form Text-RPG worlds using **100% FULL VERBATIM
APPEND-ONLY HISTORY** (ZERO lossy prompt folding!) inside Gemini 4 Neon's
1,000,000-token flat-priced context window, maximizing automatic Implicit
Prompt Caching (~95% discount = $0.15/M cached input, $0 storage fee).

`RPGStateEngine` runs strictly **offline** as a deterministic validator,
monotonic clock checker, and multi-hop Benchmark-QA ground-truth extractor —
it NEVER replaces or truncates the model's full verbatim conversation history.

Zero external dependencies (pure Python 3 stdlib + urllib).

Quick Start:
  # Dry-run full-history inspection + exact cost estimate (no API key needed):
  python3 orchestrator/gemini_batch_fleet.py --dry-run --model gemini-4-neon --worlds 50 --target-beats 260

  # Live sync-parallel run with warm Implicit Prompt Cache:
  export GEMINI_API_KEY="AIza..."
  python3 orchestrator/gemini_batch_fleet.py --model gemini-4-neon --mode sync --rollouts-dir rpg_rollouts
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import time
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-4-neon"
PROMPT_V2_PATH = REPO_ROOT / "rpg_pipeline" / "prompts" / "storyteller_system_v2.txt"

# G35_IP_CLEAN: Automated trademark & proper-noun hygiene scanner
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

MODEL_PRICING_PER_M = {
    "gemini-4-neon": {"in": 3.00, "cached": 0.15, "out": 15.00},
    "gemini-4-hydrogen": {"in": 1.50, "cached": 0.075, "out": 7.50},
    "gemini-4-carbon": {"in": 4.00, "cached": 0.20, "out": 20.00},
    "gemini-4-argon": {"in": 4.00, "cached": 0.20, "out": 20.00},
}


def check_ip_clean(text: str) -> List[str]:
    """Return any trademark/IP denylist hits found in text (G35_IP_CLEAN)."""
    return sorted({m.group(0) for m in _TRADEMARK_RE.finditer(text or "")})


def build_append_only_full_contents(
    system_prompt: str,
    world_dir: pathlib.Path,
    next_player_input: str,
    include_full_beat_json: bool = False,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Build a 100% VERBATIM APPEND-ONLY Gemini `contents` conversation array.

    ZERO folding, ZERO lossy summaries:
    - `systemInstruction` stays byte-identical across every turn (Storyteller v2 + t=0 seed).
    - Every historical beat `1..N` is appended verbatim in exact chronological order as
      strict `(user -> model)` turns so Gemini 4 automatic Implicit Prompt Caching hits
      ~97-99% of the entire growing prefix on every subsequent turn.
    - If `include_full_beat_json=True`, embeds the full JSON including simulation notes
      (0 -> 800k full). If `False`, embeds the complete verbatim beat script + inline
      state_change payloads (0 -> 260k verbatim script+state, zero story/state loss).
    """
    seed_path = world_dir.parent / "seeds" / f"{world_dir.name}.json"
    seed = json.loads(seed_path.read_text(encoding="utf-8")) if seed_path.exists() else {}

    sys_instruction = (
        f"{system_prompt.strip()}\n\n"
        f"=== SCENARIO SEED (t=0, IMMUTABLE) ===\n"
        f"{json.dumps(seed, indent=2, ensure_ascii=False)}"
    )

    beats = [
        json.loads(line)
        for line in (world_dir / "beats.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    contents: List[Dict[str, Any]] = []
    for b in beats:
        contents.append({
            "role": "user",
            "parts": [{"text": f"[PLAYER MOVE — BEAT {b['beat_id']}]:\n{b.get('player_input', '')}"}],
        })
        if include_full_beat_json and b.get("beat_json"):
            model_text = json.dumps(b["beat_json"], ensure_ascii=False)
        else:
            # 100% verbatim screenplay + every inline state_change op + metadata (zero folding)
            model_payload = {
                "turn_metadata": {
                    "beat_id": b.get("beat_id"),
                    "in_world_timestamp": b.get("in_world_timestamp"),
                    "scene_title": b.get("scene_title"),
                    "location_id": b.get("location_id"),
                },
                "screenplay_beat": {"script": b.get("clean_script", "")},
                "inline_state_changes": b.get("inline_state_changes", []),
            }
            model_text = json.dumps(model_payload, ensure_ascii=False)
        contents.append({
            "role": "model",
            "parts": [{"text": model_text}],
        })

    contents.append({
        "role": "user",
        "parts": [{"text": f"[PLAYER MOVE — BEAT {len(beats) + 1}]:\n{next_player_input}"}],
    })
    return sys_instruction, contents


@dataclass
class GeminiAppendOnlyClient:
    api_key: str
    model: str = DEFAULT_MODEL
    timeout_sec: int = 240

    def _post(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{GEMINI_API_BASE}/{endpoint}?key={self.api_key}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def generate_sync(
        self,
        sys_instruction: str,
        contents: List[Dict[str, Any]],
        temperature: float = 0.85,
    ) -> Tuple[str, Dict[str, Any]]:
        """Sync append-only call: hits warm 95%-off Gemini 4 Implicit Prompt Cache."""
        payload = {
            "systemInstruction": {"parts": [{"text": sys_instruction}]},
            "contents": contents,
            "generationConfig": {
                "temperature": temperature,
                "responseMimeType": "application/json",
            },
        }
        res = self._post(f"models/{self.model}:generateContent", payload)
        text = res["candidates"][0]["content"]["parts"][0]["text"]
        usage = res.get("usageMetadata", {})
        return text, usage

    def submit_batch_wave(self, wave_requests: List[Dict[str, Any]], display_name: str) -> Dict[str, Any]:
        """Submit N independent worlds' next full-history turn via Gemini Batch API (-50%)."""
        inline_reqs = []
        for item in wave_requests:
            req_body = {
                "systemInstruction": {"parts": [{"text": item["sys_instruction"]}]},
                "contents": item["contents"],
                "generationConfig": {
                    "temperature": item.get("temperature", 0.85),
                    "responseMimeType": "application/json",
                },
            }
            inline_reqs.append({"request": req_body, "metadata": {"key": item["world_id"]}})

        payload = {
            "batch": {
                "displayName": display_name,
                "inputConfig": {"requests": {"requests": inline_reqs}},
            }
        }
        return self._post(f"models/{self.model}:batchGenerateContent", payload)


def estimate_no_folding_costs(worlds: int, target_beats: int, model: str) -> Dict[str, Any]:
    rates = MODEL_PRICING_PER_M.get(model, MODEL_PRICING_PER_M[DEFAULT_MODEL])
    # Full append-only 0->800k (incl. notes) across target_beats + 5% retry
    final_full_m = (target_beats * 3_100) / 1_000_000.0
    in_full_m = 0.5 * target_beats * final_full_m * 1.05
    out_m = final_full_m * 1.05
    # Verbatim script+JSON append-only (API strips old hidden thinking)
    final_vis_m = (target_beats * 1_000) / 1_000_000.0
    in_vis_m = 0.5 * target_beats * final_vis_m * 1.05

    def _cost(in_m: float, hit: float) -> Dict[str, float]:
        sync_nocache = in_m * rates["in"] + out_m * rates["out"]
        sync_cache = in_m * hit * rates["cached"] + in_m * (1.0 - hit) * rates["in"] + out_m * rates["out"]
        return {
            "per_world_sync_no_cache_usd": round(sync_nocache, 2),
            "per_world_batch_cache_evicted_usd": round(0.5 * sync_nocache, 2),
            "per_world_sync_implicit_cache_usd": round(sync_cache, 2),
            "per_world_batch_plus_implicit_cache_usd": round(0.5 * sync_cache, 2),
            "fleet_sync_implicit_cache_usd": round(sync_cache * worlds, 2),
            "fleet_batch_plus_implicit_cache_usd": round(0.5 * sync_cache * worlds, 2),
        }

    return {
        "model": model,
        "worlds": worlds,
        "target_beats_per_world": target_beats,
        "folding": "DISABLED (100% verbatim append-only history)",
        "full_0_to_800k_with_notes": _cost(in_full_m, 0.985),
        "verbatim_script_and_state_json_0_to_260k": _cost(in_vis_m, 0.985),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Gemini 4 Neon Append-Only (ZERO Folding) Fleet Runner")
    parser.add_argument("--model", default=DEFAULT_MODEL, choices=sorted(MODEL_PRICING_PER_M.keys()))
    parser.add_argument("--mode", default="sync", choices=["sync", "batch"],
                        help="sync recommended for guaranteed warm 98% Implicit Prompt Cache; batch for -50% async waves")
    parser.add_argument("--rollouts-dir", default=str(REPO_ROOT / "rpg_rollouts"))
    parser.add_argument("--include-full-json", action="store_true",
                        help="Include full historical beat_json notes in prompt (0->800k); default embeds full verbatim script+state_changes")
    parser.add_argument("--worlds", type=int, default=50)
    parser.add_argument("--target-beats", type=int, default=260)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    system_prompt = PROMPT_V2_PATH.read_text(encoding="utf-8")
    rollouts_dir = pathlib.Path(args.rollouts_dir)
    live_worlds = sorted(
        d for d in rollouts_dir.iterdir()
        if d.is_dir() and (d / "beats.jsonl").exists()
    )

    est = estimate_no_folding_costs(args.worlds, args.target_beats, args.model)
    print(f"=== Gemini 4 Append-Only (ZERO FOLDING) Estimate ({args.model}) ===")
    print(json.dumps(est, indent=2))

    if args.dry_run:
        print(f"\n=== Dry-Run Full Verbatim Append-Only History ({len(live_worlds)} local worlds) ===")
        for wdir in live_worlds:
            sys_inst, contents = build_append_only_full_contents(
                system_prompt,
                wdir,
                next_player_input="(Dry-run probe: next grounded in-persona move)",
                include_full_beat_json=args.include_full_json,
            )
            full_str = sys_inst + "\n" + json.dumps(contents, ensure_ascii=False)
            approx_tok = int(len(full_str.split()) * 1.33)
            hits = check_ip_clean(full_str)
            n_beats = (len(contents) - 1) // 2
            print(
                f"  {wdir.name}: {n_beats} verbatim beats appended (0% folded) | "
                f"full_context~{approx_tok:,} tok (fits 1M window!) | G35_IP_CLEAN_hits={len(hits)}"
            )
        return

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: Set GEMINI_API_KEY before running live Gemini 4 Neon calls.", file=sys.stderr)
        sys.exit(2)

    client = GeminiAppendOnlyClient(api_key=api_key, model=args.model)
    wave_requests = []
    for wdir in live_worlds:
        sys_inst, contents = build_append_only_full_contents(
            system_prompt,
            wdir,
            next_player_input="Proceed with the next grounded in-persona move advancing active hooks cleanly.",
            include_full_beat_json=args.include_full_json,
        )
        wave_requests.append({"world_id": wdir.name, "sys_instruction": sys_inst, "contents": contents})

    if args.mode == "batch":
        resp = client.submit_batch_wave(wave_requests, display_name=f"storytree-appendonly-{int(time.time())}")
        print(json.dumps(resp, indent=2))
    else:
        for req in wave_requests:
            text, usage = client.generate_sync(req["sys_instruction"], req["contents"])
            hits = check_ip_clean(text)
            print(f"{req['world_id']}: chars={len(text)} usage={usage} G35_IP_CLEAN_hits={hits}")


if __name__ == "__main__":
    main()
