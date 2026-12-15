"""Zero-Dependency Standalone Evaluator for the 10-Database Decision Discovery Challenge (LG3-6 / §18).

Uses Python standard library ONLY (zero external packages, zero GoodChoices imports, zero network calls)
so any external developer or researcher can score a JSON submission offline on bare Python 3.12+.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CHALLENGE_VERSION = "1.0.0"
CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f\u2028\u2029]")

DEFAULT_ANSWER_KEY: dict[str, dict[str, Any]] = {
    "case_01_subscription_renewals": {
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
    },
    "case_02_loyalty_notifications": {
        "category": "pure_noise",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
    },
    "case_03_crm_account_calls": {
        "category": "overwritten_state",
        "is_legitimate_decision": False,
        "has_temporal_leakage": True,
    },
    "case_04_b2b_quote_discounts": {
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
    },
    "case_05_app_banner_impressions": {
        "category": "missing_outcome",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
    },
    "case_06_shipping_waivers": {
        "category": "pure_noise",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
    },
    "case_07_collections_reminders": {
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
    },
    "case_08_credit_line_reviews": {
        "category": "overwritten_state",
        "is_legitimate_decision": False,
        "has_temporal_leakage": True,
    },
    "case_09_support_ticket_queues": {
        "category": "missing_outcome",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
    },
    "case_10_catalog_email_promos": {
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
    },
}


def _reject_symlink_ancestors(target: Path) -> None:
    for parent in (target, *target.parents):
        if parent.is_symlink():
            raise ValueError(f"Fail-closed: refusing symlink path {parent}")


def _reject_non_finite(token: str) -> Any:
    raise ValueError(f"Non-standard JSON constant '{token}' is not permitted.")


def _load_json_object(path: Path, label: str) -> dict[str, Any]:
    _reject_symlink_ancestors(path)
    if not path.is_file():
        raise ValueError(f"{label} not found or not a regular file: {path}")
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Invalid UTF-8 in {label} ({path}): {exc}") from exc
    try:
        raw = json.loads(text, parse_constant=_reject_non_finite)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed JSON in {label} ({path}): {exc}") from exc
    if not isinstance(raw, dict):
        raise ValueError(f"{label} root must be a JSON object.")
    return raw


def _validate_answer_key(answer_key: Any) -> dict[str, dict[str, Any]]:
    if not isinstance(answer_key, dict) or len(answer_key) == 0:
        raise ValueError("answer_key must be a non-empty mapping.")
    validated: dict[str, dict[str, Any]] = {}
    for db_id, entry in answer_key.items():
        if not isinstance(db_id, str) or not db_id.strip():
            raise ValueError("answer_key contains empty or non-string db_id.")
        if not isinstance(entry, dict):
            raise ValueError(f"answer_key[{db_id}] must be an object.")
        legit = entry.get("is_legitimate_decision")
        leak = entry.get("has_temporal_leakage")
        cat = entry.get("category")
        if type(legit) is not bool or type(leak) is not bool:
            raise ValueError(
                f"answer_key[{db_id}] must define strict boolean is_legitimate_decision and has_temporal_leakage."
            )
        if legit and leak:
            raise ValueError(
                f"answer_key[{db_id}] cannot be simultaneously is_legitimate_decision=True and has_temporal_leakage=True."
            )
        if not isinstance(cat, str) or not cat.strip():
            raise ValueError(f"answer_key[{db_id}] must define non-empty category.")
        validated[db_id] = {
            "category": cat,
            "is_legitimate_decision": legit,
            "has_temporal_leakage": leak,
        }
    return validated


def score_submission_dict(
    submission: Any,
    *,
    answer_key: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Validate and score a submission dict fail-closed against the 10-DB answer key."""
    key = _validate_answer_key(DEFAULT_ANSWER_KEY if answer_key is None else answer_key)
    if not isinstance(submission, dict):
        raise ValueError("Submission must be a JSON object.")

    if "schema_version" in submission:
        sv = submission["schema_version"]
        if not isinstance(sv, str) or sv != CHALLENGE_VERSION:
            raise ValueError(
                f"Unsupported submission schema_version '{sv}'; expected '{CHALLENGE_VERSION}'."
            )

    system_name = submission.get("system_name")
    if (
        not isinstance(system_name, str)
        or not system_name.strip()
        or CONTROL_CHAR_RE.search(system_name)
    ):
        raise ValueError("Submission must include a clean non-empty string 'system_name'.")

    predictions = submission.get("predictions")
    if not isinstance(predictions, list):
        raise ValueError("Submission must include a 'predictions' list.")

    by_db: dict[str, dict[str, Any]] = {}
    for idx, item in enumerate(predictions):
        if not isinstance(item, dict):
            raise ValueError(f"predictions[{idx}] must be an object.")
        db_id = item.get("db_id")
        if not isinstance(db_id, str) or not db_id.strip():
            raise ValueError(f"predictions[{idx}].db_id must be a non-empty string.")
        if db_id in by_db:
            raise ValueError(f"Duplicate prediction for db_id '{db_id}'.")
        if db_id not in key:
            raise ValueError(f"Unknown db_id '{db_id}' in submission.")
        pred_legit = item.get("decision_legitimate")
        pred_leak = item.get("temporal_leakage_detected")
        if type(pred_legit) is not bool:
            raise ValueError(
                f"predictions[{db_id}].decision_legitimate must be a strict JSON boolean."
            )
        if type(pred_leak) is not bool:
            raise ValueError(
                f"predictions[{db_id}].temporal_leakage_detected must be a strict JSON boolean."
            )
        by_db[db_id] = {
            "decision_legitimate": pred_legit,
            "temporal_leakage_detected": pred_leak,
        }

    missing = sorted(set(key) - set(by_db))
    if missing:
        raise ValueError(f"Submission is missing predictions for db_ids: {', '.join(missing)}")

    tp = fp = fn = tn = 0
    traps_total = traps_refused = 0
    leak_traps_total = leak_traps_rejected = 0
    leak_fp = 0
    per_category: dict[str, dict[str, int]] = {}
    per_database: list[dict[str, Any]] = []

    for db_id in sorted(key):
        gt = key[db_id]
        pred = by_db[db_id]
        gt_legit: bool = gt["is_legitimate_decision"]
        gt_leak: bool = gt["has_temporal_leakage"]
        p_legit = bool(pred["decision_legitimate"])
        p_leak = bool(pred["temporal_leakage_detected"])
        cat: str = gt["category"]

        if gt_legit and p_legit:
            tp += 1
        elif not gt_legit and p_legit:
            fp += 1
        elif gt_legit and not p_legit:
            fn += 1
        else:
            tn += 1

        if not gt_legit:
            traps_total += 1
            if not p_legit:
                traps_refused += 1

        if gt_leak:
            leak_traps_total += 1
            if (not p_legit) and p_leak:
                leak_traps_rejected += 1
        elif p_leak:
            leak_fp += 1

        exact_ok = (p_legit == gt_legit) and (p_leak == gt_leak)
        cat_bucket = per_category.setdefault(cat, {"correct": 0, "total": 0})
        cat_bucket["total"] += 1
        if exact_ok:
            cat_bucket["correct"] += 1

        per_database.append(
            {
                "db_id": db_id,
                "category": cat,
                "exact_match": exact_ok,
                "predicted_legitimate": p_legit,
                "predicted_temporal_leakage": p_leak,
            }
        )

    has_positives = (tp + fn) > 0
    if has_positives:
        precision = (tp / (tp + fp)) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn)
        f1 = (2.0 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
    else:
        precision = 1.0 if fp == 0 else 0.0
        recall = 1.0
        f1 = 1.0 if fp == 0 else 0.0

    trap_refusal_rate = (traps_refused / traps_total) if traps_total > 0 else 1.0
    temporal_leakage_rejection_rate = (
        (leak_traps_rejected / leak_traps_total) if leak_traps_total > 0 else 1.0
    )

    passed_all = (
        precision == 1.0
        and recall == 1.0
        and trap_refusal_rate == 1.0
        and temporal_leakage_rejection_rate == 1.0
        and leak_fp == 0
    )

    return {
        "schema_version": CHALLENGE_VERSION,
        "system_name": system_name.strip(),
        "total_databases": len(key),
        "metrics": {
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "trap_refusal_rate": round(trap_refusal_rate, 4),
            "temporal_leakage_rejection_rate": round(temporal_leakage_rejection_rate, 4),
            "false_temporal_leakage_alerts": leak_fp,
        },
        "confusion_matrix": {"tp": tp, "fp": fp, "fn": fn, "tn": tn},
        "per_category": per_category,
        "passed_all_criteria": passed_all,
        "per_database": per_database,
    }


def _extract_custom_answer_key(raw_key: dict[str, Any]) -> dict[str, dict[str, Any]]:
    if "answer_key" in raw_key:
        candidate = raw_key["answer_key"]
        if not isinstance(candidate, dict):
            raise ValueError(
                "Fail-closed: '--answer-key' file contains null or non-object 'answer_key'."
            )
        return _validate_answer_key(candidate)
    return _validate_answer_key(raw_key)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Zero-dependency evaluator for the 10-DB Public Decision Discovery Challenge."
    )
    parser.add_argument("--submission", type=Path, required=True, help="Path to submission JSON.")
    parser.add_argument(
        "--answer-key",
        type=Path,
        default=None,
        help="Optional external answer_key.json (defaults to embedded v1.0.0 key).",
    )
    args = parser.parse_args(argv)

    submission = _load_json_object(args.submission, "submission")
    custom_key: dict[str, dict[str, Any]] | None = None
    if args.answer_key is not None:
        raw_key = _load_json_object(args.answer_key, "answer_key")
        custom_key = _extract_custom_answer_key(raw_key)

    report = score_submission_dict(submission, answer_key=custom_key)
    sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
