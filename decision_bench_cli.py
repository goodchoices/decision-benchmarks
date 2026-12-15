#!/usr/bin/env python3
"""Zero-dependency CLI for decision-benchmarks (`score` and `replicate`).

Runs strictly offline using the Python 3.12+ standard library. Never collects
hostnames, usernames, IP addresses, or local file paths in replication outputs.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import platform
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

DEFAULT_REPO_ROOT = Path(__file__).resolve().parent


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _assert_no_symlink_ancestors(target: Path) -> None:
    if target.is_symlink() or any(parent.is_symlink() for parent in target.parents):
        raise ValueError(f"Refusing to write through symlink path: {target}")


def _load_scorer(repo_root: Path) -> Any:
    scorer_path = repo_root / "public_challenge_10db" / "score_submission.py"
    if not scorer_path.is_file():
        raise FileNotFoundError(f"Missing scorer script: {scorer_path}")
    spec = importlib.util.spec_from_file_location("decision_bench_score_submission", scorer_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load scorer module from {scorer_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_replication(repo_root: Path, out_path: Path | None = None) -> dict[str, Any]:
    """Execute deterministic offline protocol and scorer verification checks."""
    t0 = time.perf_counter()
    manifest_path = repo_root / "protocols" / "manifest.json"
    starter_path = repo_root / "public_challenge_10db" / "starter_pack.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Missing protocol manifest: {manifest_path}")
    if not starter_path.is_file():
        raise FileNotFoundError(f"Missing starter pack: {starter_path}")

    manifest_sha256 = _sha256_file(manifest_path)
    starter_pack_sha256 = _sha256_file(starter_path)
    manifest_obj = json.loads(manifest_path.read_text(encoding="utf-8"))
    starter_obj = json.loads(starter_path.read_text(encoding="utf-8"))

    manifest_valid = (
        isinstance(manifest_obj, dict)
        and isinstance(manifest_obj.get("locked_files_sha256"), dict)
        and len(manifest_obj["locked_files_sha256"]) >= 10
    )
    starter_valid = (
        isinstance(starter_obj, dict)
        and isinstance(starter_obj.get("databases"), list)
        and len(starter_obj["databases"]) == 10
    )

    scorer = _load_scorer(repo_root)
    oracle_payload = {
        "schema_version": "1.0.0",
        "system_name": "replication_oracle_check",
        "predictions": [
            {
                "db_id": db_id,
                "decision_legitimate": meta["is_legitimate_decision"],
                "temporal_leakage_detected": meta["has_temporal_leakage"],
            }
            for db_id, meta in scorer.DEFAULT_ANSWER_KEY.items()
        ],
    }
    naive_payload = {
        "schema_version": "1.0.0",
        "system_name": "replication_naive_check",
        "predictions": [
            {
                "db_id": db_id,
                "decision_legitimate": True,
                "temporal_leakage_detected": False,
            }
            for db_id in scorer.DEFAULT_ANSWER_KEY
        ],
    }
    oracle_res = scorer.score_submission_dict(oracle_payload)
    naive_res = scorer.score_submission_dict(naive_payload)

    oracle_passed = bool(oracle_res.get("passed_all_criteria"))
    naive_rejected = (not bool(naive_res.get("passed_all_criteria"))) and (
        naive_res.get("metrics", {}).get("trap_refusal_rate") == 0.0
    )
    all_checks_passed = bool(manifest_valid and starter_valid and oracle_passed and naive_rejected)
    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)

    body: dict[str, Any] = {
        "schema_version": "1.0.0",
        "replicated_at_utc": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "os_platform": platform.system(),
        "python_version": platform.python_version(),
        "manifest_sha256": manifest_sha256,
        "starter_pack_sha256": starter_pack_sha256,
        "manifest_valid": manifest_valid,
        "starter_valid": starter_valid,
        "oracle_passed": oracle_passed,
        "naive_rejected": naive_rejected,
        "all_checks_passed": all_checks_passed,
        "elapsed_ms": elapsed_ms,
    }
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode(
        "utf-8"
    )
    body["attestation_sha256"] = hashlib.sha256(canonical).hexdigest()

    if out_path is not None:
        _assert_no_symlink_ancestors(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(body, indent=2, sort_keys=True, ensure_ascii=True) + "\n",
            encoding="utf-8",
        )
    return body


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="decision-bench",
        description="Zero-dependency CLI for GoodChoices public benchmark verification and scoring.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    rep_p = sub.add_parser(
        "replicate",
        help="Verify benchmark protocol hashes and scorer checks offline, emitting a zero-PII attestation JSON.",
    )
    rep_p.add_argument(
        "--repo-root",
        type=Path,
        default=DEFAULT_REPO_ROOT,
        help="Path to the decision-benchmarks repository root.",
    )
    rep_p.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional output path for replication_attestation.json.",
    )

    score_p = sub.add_parser(
        "score",
        help="Score a 10-Database Decision Discovery Challenge submission JSON offline.",
    )
    score_p.add_argument("--submission", type=Path, required=True, help="Submission JSON file.")
    score_p.add_argument(
        "--repo-root",
        type=Path,
        default=DEFAULT_REPO_ROOT,
        help="Path to the decision-benchmarks repository root.",
    )

    args = parser.parse_args(argv)
    if args.command == "replicate":
        report = run_replication(args.repo_root.resolve(), args.out)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["all_checks_passed"] else 1

    scorer = _load_scorer(args.repo_root.resolve())
    submission_obj = json.loads(args.submission.read_text(encoding="utf-8"))
    result = scorer.score_submission_dict(submission_obj)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("passed_all_criteria") else 1


if __name__ == "__main__":
    raise SystemExit(main())
