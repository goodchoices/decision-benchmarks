"""Standalone unittest smoke tests for decision-benchmarks."""

from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "score_submission", ROOT / "public_challenge_10db" / "score_submission.py"
)
assert _SPEC is not None and _SPEC.loader is not None
_SCORER = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_SCORER)


class TestDecisionBenchmarks(unittest.TestCase):
    def test_protocol_manifest_and_starter_pack(self) -> None:
        manifest = json.loads((ROOT / "protocols" / "manifest.json").read_text(encoding="utf-8"))
        self.assertIn("locked_files_sha256", manifest)
        self.assertGreaterEqual(len(manifest["locked_files_sha256"]), 10)
        starter = json.loads(
            (ROOT / "public_challenge_10db" / "starter_pack.json").read_text(encoding="utf-8")
        )
        self.assertEqual(len(starter["databases"]), 10)
        self.assertNotIn("benchmarks/public_challenge_10db", starter["generation_command"])

    def test_stdlib_scorer_oracle_and_naive(self) -> None:
        oracle = {
            "schema_version": "1.0.0",
            "system_name": "oracle",
            "predictions": [
                {
                    "db_id": db_id,
                    "decision_legitimate": meta["is_legitimate_decision"],
                    "temporal_leakage_detected": meta["has_temporal_leakage"],
                }
                for db_id, meta in _SCORER.DEFAULT_ANSWER_KEY.items()
            ],
        }
        res = _SCORER.score_submission_dict(oracle)
        self.assertTrue(res["passed_all_criteria"])

        naive = {
            "schema_version": "1.0.0",
            "system_name": "naive",
            "predictions": [
                {
                    "db_id": db_id,
                    "decision_legitimate": True,
                    "temporal_leakage_detected": False,
                }
                for db_id in _SCORER.DEFAULT_ANSWER_KEY
            ],
        }
        res_naive = _SCORER.score_submission_dict(naive)
        self.assertFalse(res_naive["passed_all_criteria"])
        self.assertEqual(res_naive["metrics"]["trap_refusal_rate"], 0.0)


if __name__ == "__main__":
    unittest.main()
