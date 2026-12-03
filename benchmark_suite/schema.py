"""Schemas, uniform 8x12 QA catalog validation, and 3x48 MMB-48 immutable fork builder."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from engine.benchmark import check_leakage
from engine.schemas import MMB48_IDS, MMB48_STATUSES

from .story_loader import LoadedStory, StoryUnit, _assemble_units, estimate_tokens


MMB48_ALL_IDS: tuple[str, ...] = tuple(MMB48_IDS)
TARGET_FAILURES_PER_CLASS: int = 3
TARGET_TOTAL_MMB_FAILURES: int = len(MMB48_ALL_IDS) * TARGET_FAILURES_PER_CLASS  # 144

EXTENDED_MMB_STATUSES: frozenset[str] = frozenset(MMB48_STATUSES) | frozenset({
    "CANONICAL_ANOMALY_LEDGER",  # Dual-ledger intentional diegetic glitch (negative control)
})

QA_CORE_QUOTA_PER_CATEGORY: int = 12
QA_CATEGORIES: dict[str, dict[str, Any]] = {
    "Q1": {
        "title": "Physical & Physiological State Changes",
        "quota": 12,
        "requires_prominence_split": {"major": 6, "marginal": 6},
    },
    "Q2": {
        "title": "Object Custody, Ownership & Material Lifecycle",
        "quota": 12,
    },
    "Q3": {
        "title": "Emotional State Transitions & Situational Triggers",
        "quota": 12,
    },
    "Q4": {
        "title": "Theory of Mind (1st/2nd/3rd Order) & Unstated Thought Localization",
        "quota": 12,
        "requires_tom_orders": {1: 4, 2: 4, 3: 4},
    },
    "Q5": {
        "title": "Social Status, Reputation & Rank Transitions",
        "quota": 12,
    },
    "Q6": {
        "title": "Belief, Opinion & Loyalty Revision",
        "quota": 12,
    },
    "Q7": {
        "title": "Group, Organization, Clan & Family State Changes",
        "quota": 12,
    },
    "Q8": {
        "title": "Rules, Lethal Mechanisms, Effects, Suggestions & Override Genealogy",
        "quota": 12,
    },
}
QA_CORE_TOTAL: int = sum(c["quota"] for c in QA_CATEGORIES.values())  # 96

REQUIRED_QA_FIELDS: tuple[str, ...] = (
    "qa_id",
    "story_id",
    "category",
    "question",
    "gold_answer",
    "key_facts_for_2_points",
    "partial_criteria_for_1_point",
    "evidence_spans",
)

EXTRA_LEAKAGE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("em_dash", re.compile(r"[—–]")),
    ("perma_token", re.compile(r"\bPERMA\b")),
    ("blind_count_hint", re.compile(r"\b(?:3\s*[x×]\s*48|144\s+breakdowns?)\b", re.I)),
]


def extended_leakage_scan(text: str) -> list[dict[str, Any]]:
    findings = check_leakage(text)
    for label, pat in EXTRA_LEAKAGE_PATTERNS:
        for m in pat.finditer(text):
            start = max(0, m.start() - 25)
            end = min(len(text), m.end() + 25)
            findings.append({
                "kind": label,
                "match": m.group(0),
                "context": text[start:end].replace("\n", " "),
            })
    return findings


def validate_qa_catalog(
    qa_items: list[dict[str, Any]],
    story: LoadedStory | None = None,
    *,
    strict_core_quotas: bool = True,
    quota_multiplier: int = 1,
) -> dict[str, Any]:
    """Validate uniform 8-category x (12 * quota_multiplier) QA catalog against Clean-Gold story text."""
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    unit_map = story.unit_map() if story is not None else {}

    core_splits = {"core_96", "core_192"} if quota_multiplier == 2 else {"core_96"}
    core_items = [it for it in qa_items if it.get("split", "core_96") in core_splits]
    cat_counts: dict[str, int] = {k: 0 for k in QA_CATEGORIES}
    q1_prominence: dict[str, int] = {"major": 0, "marginal": 0}
    q4_orders: dict[int, int] = {1: 0, 2: 0, 3: 0}

    for idx, item in enumerate(qa_items):
        qid = str(item.get("qa_id") or f"idx_{idx}")
        if qid in seen_ids:
            errors.append(f"{qid}: duplicate qa_id")
        seen_ids.add(qid)

        for req in REQUIRED_QA_FIELDS:
            if req not in item or item[req] in (None, "", []):
                errors.append(f"{qid}: missing required field {req!r}")

        cat = item.get("category")
        if cat not in QA_CATEGORIES:
            errors.append(f"{qid}: invalid category {cat!r}")
            continue

        if item.get("split", "core_96") in core_splits:
            cat_counts[cat] += 1
            if cat == "Q1":
                prom = str(item.get("prominence", "")).lower()
                if prom in q1_prominence:
                    q1_prominence[prom] += 1
                else:
                    errors.append(f"{qid}: Q1 item must set prominence to 'major' or 'marginal'")
            if cat == "Q4":
                order = item.get("tom_order")
                if order in q4_orders:
                    q4_orders[order] += 1
                else:
                    errors.append(f"{qid}: Q4 item must set tom_order in {{1, 2, 3}}")

        kf = item.get("key_facts_for_2_points")
        if not isinstance(kf, list) or len(kf) < 2:
            errors.append(f"{qid}: key_facts_for_2_points must list at least 2 concrete facts")

        # Verify evidence spans exist in Clean Gold text if story provided
        if story is not None:
            if item.get("story_id") != story.story_id:
                errors.append(f"{qid}: story_id {item.get('story_id')!r} != {story.story_id!r}")
            if item.get("clean_gold_sha256") and item["clean_gold_sha256"] != story.sha256:
                errors.append(f"{qid}: clean_gold_sha256 mismatch (stale QA against modified text)")
            for sp in item.get("evidence_spans") or []:
                uid = sp.get("unit_id")
                quote = sp.get("quote", "")
                if uid not in unit_map:
                    errors.append(f"{qid}: unknown evidence unit_id {uid!r}")
                elif quote and quote not in unit_map[uid].text:
                    warnings.append(f"{qid}: evidence quote not exact substring in {uid}")

    if strict_core_quotas:
        for cat, spec in QA_CATEGORIES.items():
            expected_cat = spec["quota"] * quota_multiplier
            if cat_counts[cat] != expected_cat:
                errors.append(f"Category {cat} core count = {cat_counts[cat]} (expected {expected_cat})")
        exp_q1 = {"major": 6 * quota_multiplier, "marginal": 6 * quota_multiplier}
        if q1_prominence != exp_q1:
            errors.append(f"Q1 prominence split = {q1_prominence} (expected {exp_q1})")
        exp_q4 = {1: 4 * quota_multiplier, 2: 4 * quota_multiplier, 3: 4 * quota_multiplier}
        if q4_orders != exp_q4:
            errors.append(f"Q4 ToM order split = {q4_orders} (expected {exp_q4})")

    return {
        "ok": len(errors) == 0,
        "total_items": len(qa_items),
        "core_96_count": len(core_items),
        "quota_multiplier": quota_multiplier,
        "category_counts": cat_counts,
        "q1_prominence": q1_prominence,
        "q4_tom_orders": q4_orders,
        "errors": errors,
        "warnings": warnings,
    }


def validate_mmb_manifest(
    manifest: dict[str, Any],
    story: LoadedStory,
    *,
    require_full_3x48: bool = True,
    target_per_class: int = TARGET_FAILURES_PER_CLASS,
) -> dict[str, Any]:
    """Validate a (target_per_class x 48) MMB-48 corruption manifest against an immutable Clean-Gold story."""
    errors: list[str] = []
    warnings: list[str] = []
    unit_map = story.unit_map()

    per_class: dict[str, int] = {fid: 0 for fid in MMB48_ALL_IDS}
    per_status: dict[str, int] = {}
    seen_ids: set[str] = set()

    items = manifest.get("items") or []
    if manifest.get("clean_gold_sha256") and manifest["clean_gold_sha256"] != story.sha256:
        errors.append("Manifest clean_gold_sha256 does not match Clean-Gold story sha256")

    # Collect all premise spans so we can verify ZERO edit-vs-premise collisions!
    all_premises: list[tuple[str, str, str]] = []  # (owner_item_id, unit_id, quote)
    for item in items:
        iid = str(item.get("item_id", "?"))
        for p in item.get("premise_spans") or []:
            p_uid = p.get("unit_id", "")
            p_quote = p.get("quote", "")
            if p_uid and p_quote:
                all_premises.append((iid, p_uid, p_quote))

    edited_texts: dict[str, str] = {u.unit_id: u.text for u in story.units}

    for item in items:
        iid = str(item.get("item_id", "?"))
        if iid in seen_ids:
            errors.append(f"{iid}: duplicate item_id")
        seen_ids.add(iid)

        status = item.get("status")
        primary = item.get("primary_label")
        if status not in EXTENDED_MMB_STATUSES:
            errors.append(f"{iid}: invalid status {status!r}")
        if primary not in MMB48_ALL_IDS:
            errors.append(f"{iid}: invalid primary_label {primary!r}")
        per_status[str(status)] = per_status.get(str(status), 0) + 1
        if status == "GENERATOR_FAILURE" and primary in per_class:
            per_class[primary] += 1

        # Verify premise spans exist in clean text
        premises = item.get("premise_spans") or []
        if status == "GENERATOR_FAILURE" and not premises:
            errors.append(f"{iid}: GENERATOR_FAILURE must cite at least one premise_span")
        for p in premises:
            p_uid = p.get("unit_id")
            p_quote = p.get("quote", "")
            if p_uid not in unit_map:
                errors.append(f"{iid}: unknown premise unit_id {p_uid!r}")
            elif p_quote and p_quote not in unit_map[p_uid].text:
                errors.append(f"{iid}: premise quote not found verbatim in {p_uid}")

        op = item.get("operation") or {}
        kind = op.get("kind")
        t_uid = item.get("target_unit_id")
        if t_uid not in unit_map:
            errors.append(f"{iid}: unknown target_unit_id {t_uid!r}")
            continue

        if kind == "negative_control_no_edit":
            csub = op.get("clean_substring", "")
            if csub and csub not in unit_map[t_uid].text:
                errors.append(f"{iid}: negative-control clean_substring missing in {t_uid}")
        elif kind == "replace_exact_substring":
            csub = op.get("clean_substring", "")
            ksub = op.get("corrupted_substring", "")
            if not csub or not ksub or csub == ksub:
                errors.append(f"{iid}: replace_exact_substring requires distinct non-empty clean/corrupted strings")
                continue
            cnt = edited_texts[t_uid].count(csub)
            if cnt != 1:
                errors.append(f"{iid}: clean_substring occurred {cnt} time(s) in {t_uid} (must be exactly 1)")
                continue
            edited_texts[t_uid] = edited_texts[t_uid].replace(csub, ksub, 1)
        else:
            errors.append(f"{iid}: unsupported operation.kind {kind!r}")

    # Post-edit premise collision verification
    premise_collisions = 0
    for owner_id, p_uid, p_quote in all_premises:
        if p_uid in edited_texts and p_quote not in edited_texts[p_uid]:
            premise_collisions += 1
            errors.append(f"{owner_id}: premise span in {p_uid} was corrupted/overwritten by another edit!")

    under_covered = {fid: cnt for fid, cnt in per_class.items() if cnt < target_per_class}
    over_covered = {fid: cnt for fid, cnt in per_class.items() if cnt > target_per_class}
    if require_full_3x48:
        if under_covered:
            errors.append(f"Classes with <{target_per_class} failures: {len(under_covered)} ({list(under_covered.items())[:8]})")
        if over_covered:
            errors.append(f"Classes with >{target_per_class} failures: {len(over_covered)} ({list(over_covered.items())[:8]})")

    corrupted_units = [
        StoryUnit(
            unit_id=u.unit_id,
            title=u.title,
            text=edited_texts[u.unit_id],
            words=len(edited_texts[u.unit_id].split()),
            source_file=u.source_file,
            metadata=u.metadata,
        )
        for u in story.units
    ]
    corrupted_text = _assemble_units(corrupted_units, story.story_format)
    leakage = extended_leakage_scan(corrupted_text)
    if leakage:
        errors.append(f"Leakage/hygiene violation in public corrupted text: {len(leakage)} hit(s), first={leakage[0]}")

    return {
        "ok": len(errors) == 0,
        "story_id": story.story_id,
        "clean_gold_sha256": story.sha256,
        "corrupted_sha256": hashlib.sha256(corrupted_text.encode("utf-8")).hexdigest(),
        "corrupted_words": len(corrupted_text.split()),
        "corrupted_estimated_tokens": estimate_tokens(corrupted_text),
        "total_manifest_items": len(items),
        "target_per_class": target_per_class,
        "generator_failure_count": per_status.get("GENERATOR_FAILURE", 0),
        "negative_control_count": sum(v for k, v in per_status.items() if k != "GENERATOR_FAILURE"),
        "per_status": per_status,
        "per_class_failures": per_class,
        "classes_at_exact_3": sum(1 for v in per_class.values() if v == TARGET_FAILURES_PER_CLASS),
        "classes_at_exact_5": sum(1 for v in per_class.values() if v == 5),
        "classes_at_target": sum(1 for v in per_class.values() if v == target_per_class),
        "premise_collisions": premise_collisions,
        "leakage_hits": leakage,
        "errors": errors,
        "warnings": warnings,
        "_corrupted_text": corrupted_text,
    }


def build_3x48_mmb_fork(
    story: LoadedStory,
    manifest_path: Path,
    out_root: Path,
    *,
    require_full_3x48: bool = True,
    target_per_class: int = TARGET_FAILURES_PER_CLASS,
) -> dict[str, Any]:
    """Validate and materialize public/private Track B artifacts without touching Clean Gold."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    report = validate_mmb_manifest(
        manifest,
        story,
        require_full_3x48=require_full_3x48,
        target_per_class=target_per_class,
    )
    corrupted_text = report.pop("_corrupted_text")

    tb_dir = out_root / story.story_id / "track_b_mmb48"
    pub_dir = tb_dir / "public"
    priv_dir = tb_dir / "private_gold"
    pub_dir.mkdir(parents=True, exist_ok=True)
    priv_dir.mkdir(parents=True, exist_ok=True)

    if report["ok"]:
        (pub_dir / "corrupted_story.txt").write_text(corrupted_text, encoding="utf-8")
    manifest_name = "mmb48_5x48_manifest.json" if target_per_class == 5 else "mmb48_3x48_manifest.json"
    (priv_dir / manifest_name).write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    # Keep canonical mmb48_3x48_manifest.json synced too so all existing eval runners load seamlessly
    if manifest_name != "mmb48_3x48_manifest.json":
        (priv_dir / "mmb48_3x48_manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )
    (priv_dir / "corruption_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return report
