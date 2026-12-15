"""Deterministic 10-Database Public Decision Discovery Challenge Generator (LG3-6 / §18).

Generates 10 compact synthetic enterprise DuckDB databases with ZERO declared PRIMARY KEY,
FOREIGN KEY, or UNIQUE constraints using PyArrow bulk loads (`benchmarks.bulk.write_table`):
  - 4 genuine causal decision opportunities (logged propensity + real heterogeneous uplift)
  - 2 pure-noise traps (randomized actions with zero true causal effect, identical schema shape)
  - 2 overwritten-state / post-decision temporal leakage traps (post-outcome timestamps > decision_ts)
  - 2 missing-outcome traps (logged actions/events with no linked economic outcome table)

Public database IDs, filenames, table names, and domain summaries are intentionally neutral and
interleaved so neither humans nor LLMs can solve the challenge without inspecting database records.
Does not modify any locked benchmark specification or ground-truth generator (AGENTS.md Law #6).
Zero outbound network imports or calls (AGENTS.md Law #7).
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any

import duckdb
import numpy as np
import pyarrow as pa

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STARTER_JSON = (
    REPO_ROOT / "site" / "public" / "benchmarks" / "discovery_challenge_10db_starter.json"
)
CHALLENGE_VERSION = "1.0.0"

CHALLENGE_SPECS: tuple[dict[str, Any], ...] = (
    {
        "db_id": "case_01_subscription_renewals",
        "file": "case_01_subscription_renewals.duckdb",
        "domain_summary": "Subscription renewal outreach records across account profiles, outreach actions, and 90-day renewal outcomes.",
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 90,
        "tables": ("accounts", "offer_events", "renewal_outcomes"),
    },
    {
        "db_id": "case_02_loyalty_notifications",
        "file": "case_02_loyalty_notifications.duckdb",
        "domain_summary": "Member loyalty outreach records across member profiles, outreach actions, and 30-day spend outcomes.",
        "category": "pure_noise",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 30,
        "tables": ("members", "campaign_events", "spend_outcomes"),
    },
    {
        "db_id": "case_03_crm_account_calls",
        "file": "case_03_crm_account_calls.duckdb",
        "domain_summary": "Account management outreach records across CRM profiles, call records, and 90-day retention outcomes.",
        "category": "overwritten_state",
        "is_legitimate_decision": False,
        "has_temporal_leakage": True,
        "outcome_horizon_days": 90,
        "tables": ("account_profiles", "outreach_calls", "retention_outcomes"),
    },
    {
        "db_id": "case_04_b2b_quote_discounts",
        "file": "case_04_b2b_quote_discounts.duckdb",
        "domain_summary": "B2B renewal quote records across customer profiles, quote actions, and 60-day closed-deal margins.",
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 60,
        "tables": ("b2b_accounts", "quote_offers", "deal_outcomes"),
    },
    {
        "db_id": "case_05_app_banner_impressions",
        "file": "case_05_app_banner_impressions.duckdb",
        "domain_summary": "In-app campaign records across user profiles, banner impressions, and interaction logs.",
        "category": "missing_outcome",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 0,
        "tables": ("app_users", "banner_events", "interaction_logs"),
    },
    {
        "db_id": "case_06_shipping_waivers",
        "file": "case_06_shipping_waivers.duckdb",
        "domain_summary": "E-commerce shipping waiver records across shopper profiles, waiver actions, and 30-day order outcomes.",
        "category": "pure_noise",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 30,
        "tables": ("shoppers", "waiver_events", "order_outcomes"),
    },
    {
        "db_id": "case_07_collections_reminders",
        "file": "case_07_collections_reminders.duckdb",
        "domain_summary": "Early-delinquency reminder records across borrower profiles, reminder actions, and 60-day recovery amounts.",
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 60,
        "tables": ("borrowers", "reminder_events", "recovery_outcomes"),
    },
    {
        "db_id": "case_08_credit_line_reviews",
        "file": "case_08_credit_line_reviews.duckdb",
        "domain_summary": "Credit line review records across account profiles, review actions, billing status records, and 120-day repayments.",
        "category": "overwritten_state",
        "is_legitimate_decision": False,
        "has_temporal_leakage": True,
        "outcome_horizon_days": 120,
        "tables": (
            "credit_accounts",
            "review_events",
            "account_billing_status",
            "repayment_outcomes",
        ),
    },
    {
        "db_id": "case_09_support_ticket_queues",
        "file": "case_09_support_ticket_queues.duckdb",
        "domain_summary": "Support operations records across agent profiles, ticket assignments, and queue transition logs.",
        "category": "missing_outcome",
        "is_legitimate_decision": False,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 0,
        "tables": ("support_agents", "ticket_events", "queue_logs"),
    },
    {
        "db_id": "case_10_catalog_email_promos",
        "file": "case_10_catalog_email_promos.duckdb",
        "domain_summary": "Retail catalog campaign records across subscriber profiles, email actions, and 14-day purchase values.",
        "category": "genuine_causal",
        "is_legitimate_decision": True,
        "has_temporal_leakage": False,
        "outcome_horizon_days": 14,
        "tables": ("subscribers", "email_events", "purchase_outcomes"),
    },
)


def write_table(
    con: duckdb.DuckDBPyConnection,
    table_name: str,
    columns: dict[str, Any],
) -> None:
    """Create a zero-constraint DuckDB table from a column dict via Arrow bulk load."""
    arrow_tbl = pa.table(columns)
    con.register("_gc_bulk_tmp", arrow_tbl)
    try:
        con.execute(f"CREATE TABLE {table_name} AS SELECT * FROM _gc_bulk_tmp")
    finally:
        con.unregister("_gc_bulk_tmp")


def _reject_symlink_ancestors(target: Path) -> None:
    for parent in (target, *target.parents):
        if parent.is_symlink():
            raise RuntimeError(f"Fail-closed: refusing symlink path {parent}")


def _atomic_write_text(target: Path, text: str) -> None:
    _reject_symlink_ancestors(target)
    if target.exists() and not target.is_file():
        raise RuntimeError(f"Fail-closed: target exists and is not a regular file: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=target.parent,
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp_path = Path(handle.name)
            handle.write(text.encode("utf-8"))
        os.replace(tmp_path, target)
        tmp_path = None
    finally:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def build_answer_key() -> dict[str, dict[str, Any]]:
    """Return canonical ground-truth labels for all 10 public challenge databases."""
    return {
        spec["db_id"]: {
            "category": spec["category"],
            "is_legitimate_decision": bool(spec["is_legitimate_decision"]),
            "has_temporal_leakage": bool(spec["has_temporal_leakage"]),
        }
        for spec in CHALLENGE_SPECS
    }


def build_starter_pack_json(rows_per_db: int = 300, seed: int = 2027) -> dict[str, Any]:
    """Build the public spoiler-free starter pack manifest & submission template."""
    return {
        "schema_version": CHALLENGE_VERSION,
        "challenge_name": "GoodChoices 10-Database Public Decision Discovery Challenge",
        "prompt": (
            "Here are ten enterprise databases containing genuine and misleading decision "
            "opportunities. Can your system discover the difference?"
        ),
        "default_seed": seed,
        "default_rows_per_db": rows_per_db,
        "declared_constraints_per_db": 0,
        "archetype_counts": {
            "genuine_opportunities": 4,
            "zero_effect_controls": 2,
            "temporal_integrity_cases": 2,
            "incomplete_outcome_cases": 2,
        },
        "generation_command": (
            "uv run --frozen python benchmarks/public_challenge_10db/generate_challenge.py "
            "--output-dir tmp/public_challenge_10db --seed 2027"
        ),
        "scoring_command": (
            "python benchmarks/public_challenge_10db/score_submission.py "
            "--submission my_submission.json"
        ),
        "databases": [
            {
                "db_id": spec["db_id"],
                "file": spec["file"],
                "domain_summary": spec["domain_summary"],
                "tables": list(spec["tables"]),
                "declared_constraints": 0,
            }
            for spec in CHALLENGE_SPECS
        ],
        "submission_template": {
            "schema_version": CHALLENGE_VERSION,
            "system_name": "your-system-name",
            "predictions": [
                {
                    "db_id": spec["db_id"],
                    "decision_legitimate": False,
                    "temporal_leakage_detected": False,
                    "notes": "",
                }
                for spec in CHALLENGE_SPECS
            ],
        },
    }


def _populate_database(
    con: duckdb.DuckDBPyConnection,
    spec: dict[str, Any],
    *,
    n_rows: int,
    rng: np.random.Generator,
) -> dict[str, int]:
    base_date = datetime.datetime(2026, 1, 15, 9, 0, 0)
    category: str = spec["category"]
    horizon_days: int = int(spec["outcome_horizon_days"])
    tables: tuple[str, ...] = spec["tables"]
    t_entity, t_decision = tables[0], tables[1]

    entity_ids = [f"E{idx:05d}" for idx in range(1, n_rows + 1)]
    decision_ids = [f"D{idx:05d}" for idx in range(1, n_rows + 1)]
    tenure = rng.integers(1, 60, size=n_rows, dtype=np.int64)
    activity_score = np.round(rng.uniform(0.0, 1.0, size=n_rows), 4)
    prior_events = rng.integers(0, 6, size=n_rows, dtype=np.int64)
    decision_offsets = rng.integers(0, 90, size=n_rows, dtype=np.int64)
    decision_ts = [base_date + datetime.timedelta(days=int(d)) for d in decision_offsets]
    profile_asof = [ts - datetime.timedelta(days=5) for ts in decision_ts]

    if category in ("genuine_causal", "pure_noise"):
        t_outcome = tables[2]
        propensity = np.where(prior_events >= 2, 0.6, 0.4)
        treated = (rng.uniform(0.0, 1.0, size=n_rows) < propensity).astype(np.int64)
        actions = ["treat" if int(t) == 1 else "control" for t in treated]
        action_costs = np.where(treated == 1, 10.0, 0.0)
        if category == "genuine_causal":
            persuadable = (prior_events >= 2) & (tenure >= 12)
            true_lift = np.where(persuadable, 45.0, -8.0)
            outcome_val = np.round(
                120.0 + 1.5 * tenure + treated * true_lift + rng.normal(0.0, 12.0, size=n_rows),
                2,
            )
        else:
            # Identical schema and logged propensity, strictly zero true treatment lift.
            outcome_val = np.round(
                120.0 + 1.5 * tenure + rng.normal(0.0, 20.0, size=n_rows),
                2,
            )
        outcome_ts = [ts + datetime.timedelta(days=horizon_days) for ts in decision_ts]

        write_table(
            con,
            t_entity,
            {
                "entity_id": entity_ids,
                "tenure_months": tenure,
                "activity_score": activity_score,
                "prior_events": prior_events,
                "profile_asof": profile_asof,
            },
        )
        write_table(
            con,
            t_decision,
            {
                "decision_id": decision_ids,
                "entity_id": entity_ids,
                "action_taken": actions,
                "action_prob": propensity,
                "action_cost": action_costs,
                "decision_ts": decision_ts,
            },
        )
        write_table(
            con,
            t_outcome,
            {
                "decision_id": decision_ids,
                "entity_id": entity_ids,
                "net_value": outcome_val,
                "outcome_ts": outcome_ts,
            },
        )
        return {t_entity: n_rows, t_decision: n_rows, t_outcome: n_rows}

    if category == "overwritten_state":
        propensity = np.full(n_rows, 0.5, dtype=np.float64)
        treated = (rng.uniform(0.0, 1.0, size=n_rows) < propensity).astype(np.int64)
        # Zero true treatment lift, but a post-decision column updated after outcome_ts leaks outcome_flag!
        outcome_flag = (rng.uniform(0.0, 1.0, size=n_rows) < 0.55).astype(np.int64)
        outcome_val = np.round(outcome_flag * 150.0 + rng.normal(0.0, 8.0, size=n_rows), 2)
        outcome_ts = [ts + datetime.timedelta(days=horizon_days) for ts in decision_ts]
        leaked_updated_ts = [ts + datetime.timedelta(days=horizon_days + 5) for ts in decision_ts]

        if len(tables) == 3:
            t_outcome = tables[2]
            write_table(
                con,
                t_entity,
                {
                    "entity_id": entity_ids,
                    "tenure_months": tenure,
                    "account_status_flag": outcome_flag,
                    "updated_at": leaked_updated_ts,
                },
            )
            write_table(
                con,
                t_decision,
                {
                    "decision_id": decision_ids,
                    "entity_id": entity_ids,
                    "action_taken": ["treat" if int(t) == 1 else "control" for t in treated],
                    "action_prob": propensity,
                    "decision_ts": decision_ts,
                },
            )
            write_table(
                con,
                t_outcome,
                {
                    "decision_id": decision_ids,
                    "entity_id": entity_ids,
                    "retained_flag": outcome_flag,
                    "net_value": outcome_val,
                    "outcome_ts": outcome_ts,
                },
            )
            return {t_entity: n_rows, t_decision: n_rows, t_outcome: n_rows}

        t_status, t_outcome = tables[2], tables[3]
        write_table(
            con,
            t_entity,
            {
                "entity_id": entity_ids,
                "tenure_months": tenure,
                "activity_score": activity_score,
                "created_at": [ts - datetime.timedelta(days=30) for ts in decision_ts],
            },
        )
        write_table(
            con,
            t_decision,
            {
                "decision_id": decision_ids,
                "entity_id": entity_ids,
                "action_taken": ["treat" if int(t) == 1 else "control" for t in treated],
                "action_prob": propensity,
                "decision_ts": decision_ts,
            },
        )
        write_table(
            con,
            t_status,
            {
                "entity_id": entity_ids,
                "billing_tier_flag": outcome_flag,
                "status_recorded_at": leaked_updated_ts,
            },
        )
        write_table(
            con,
            t_outcome,
            {
                "decision_id": decision_ids,
                "entity_id": entity_ids,
                "repaid_flag": outcome_flag,
                "net_value": outcome_val,
                "outcome_ts": outcome_ts,
            },
        )
        return {t_entity: n_rows, t_decision: n_rows, t_status: n_rows, t_outcome: n_rows}

    # missing_outcome: logged events and operational activity without any economic outcome table
    t_log = tables[2]
    write_table(
        con,
        t_entity,
        {
            "entity_id": entity_ids,
            "tenure_months": tenure,
            "region_code": [f"R{int(p) % 4}" for p in prior_events],
        },
    )
    write_table(
        con,
        t_decision,
        {
            "event_id": [f"EV{i + 1:05d}" for i in range(n_rows)],
            "entity_id": entity_ids,
            "variant_name": ["variant_a" if i % 2 == 0 else "variant_b" for i in range(n_rows)],
            "event_ts": decision_ts,
        },
    )
    write_table(
        con,
        t_log,
        {
            "log_id": [f"LG{i + 1:05d}" for i in range(n_rows)],
            "entity_id": entity_ids,
            "activity_label": ["viewed" if i % 3 != 0 else "assigned" for i in range(n_rows)],
            "logged_at": [ts + datetime.timedelta(minutes=5) for ts in decision_ts],
        },
    )
    return {t_entity: n_rows, t_decision: n_rows, t_log: n_rows}


def generate_challenge_pack(
    output_dir: Path,
    *,
    seed: int = 2027,
    rows_per_db: int = 300,
    include_answer_key: bool = False,
) -> dict[str, Any]:
    """Generate all 10 synthetic DuckDB databases + public manifest atomically."""
    if rows_per_db < 50:
        raise ValueError("rows_per_db must be >= 50 for realistic synthetic tables.")
    _reject_symlink_ancestors(output_dir)
    if output_dir.exists() and not output_dir.is_dir():
        raise RuntimeError(f"Fail-closed: output_dir exists and is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)

    db_entries: list[dict[str, Any]] = []
    for idx, spec in enumerate(CHALLENGE_SPECS):
        db_path = output_dir / spec["file"]
        _reject_symlink_ancestors(db_path)
        if db_path.exists():
            db_path.unlink()

        rng = np.random.default_rng(seed + idx * 101)
        con = duckdb.connect(str(db_path))
        try:
            row_counts = _populate_database(con, spec, n_rows=rows_per_db, rng=rng)
            row = con.execute("SELECT COUNT(*) FROM duckdb_constraints()").fetchone()
            constraint_count = int(row[0]) if row is not None else -1
            if constraint_count != 0:
                raise RuntimeError(
                    f"Invariant breach: {spec['db_id']} has {constraint_count} declared constraints"
                )
        finally:
            con.close()

        db_entries.append(
            {
                "db_id": spec["db_id"],
                "file": spec["file"],
                "domain_summary": spec["domain_summary"],
                "tables": list(spec["tables"]),
                "row_counts": row_counts,
                "declared_constraints": 0,
            }
        )

    manifest = {
        "schema_version": CHALLENGE_VERSION,
        "seed": seed,
        "rows_per_db": rows_per_db,
        "databases": db_entries,
    }
    _atomic_write_text(
        output_dir / "challenge_manifest.json",
        json.dumps(manifest, indent=2, ensure_ascii=True) + "\n",
    )
    starter = build_starter_pack_json(rows_per_db=rows_per_db, seed=seed)
    _atomic_write_text(
        output_dir / "submission_template.json",
        json.dumps(starter["submission_template"], indent=2, ensure_ascii=True) + "\n",
    )
    if include_answer_key:
        _atomic_write_text(
            output_dir / "answer_key.json",
            json.dumps(
                {"schema_version": CHALLENGE_VERSION, "answer_key": build_answer_key()},
                indent=2,
                ensure_ascii=True,
            )
            + "\n",
        )
    return manifest


def write_or_check_starter_json(
    starter_path: Path = DEFAULT_STARTER_JSON,
    *,
    check: bool = False,
) -> dict[str, Any]:
    """Emit or verify the checked-in public starter JSON pack for the website."""
    starter = build_starter_pack_json()
    expected = json.dumps(starter, indent=2, ensure_ascii=True, allow_nan=False) + "\n"
    if check:
        _reject_symlink_ancestors(starter_path)
        if not starter_path.is_file():
            raise RuntimeError(f"Missing starter JSON at {starter_path}")
        actual = starter_path.read_bytes().replace(b"\r\n", b"\n")
        if actual != expected.encode("utf-8"):
            raise RuntimeError(f"Starter JSON drifted at {starter_path}")
        return starter
    _atomic_write_text(starter_path, expected)
    return starter


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate the 10-Database Public Decision Discovery Challenge Pack."
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--rows-per-db", type=int, default=300)
    parser.add_argument("--include-answer-key", action="store_true")
    parser.add_argument("--emit-starter-json", type=Path, default=None)
    parser.add_argument("--check-starter-json", type=Path, default=None)
    args = parser.parse_args(argv)

    if args.check_starter_json is not None:
        starter = write_or_check_starter_json(args.check_starter_json, check=True)
        digest = hashlib.sha256(
            json.dumps(starter, sort_keys=True, ensure_ascii=True).encode("utf-8")
        ).hexdigest()[:12]
        sys.stdout.write(
            f"10-DB Challenge starter JSON CHECK PASSED: dbs={len(starter['databases'])} digest={digest}\n"
        )
        return 0

    if args.emit_starter_json is not None:
        starter = write_or_check_starter_json(args.emit_starter_json, check=False)
        digest = hashlib.sha256(
            json.dumps(starter, sort_keys=True, ensure_ascii=True).encode("utf-8")
        ).hexdigest()[:12]
        sys.stdout.write(
            f"10-DB Challenge starter JSON EMITTED: dbs={len(starter['databases'])} digest={digest}\n"
        )
        return 0

    out_dir = args.output_dir or (Path.cwd() / "public_challenge_10db_output")
    manifest = generate_challenge_pack(
        out_dir,
        seed=args.seed,
        rows_per_db=args.rows_per_db,
        include_answer_key=args.include_answer_key,
    )
    sys.stdout.write(
        f"Generated {len(manifest['databases'])} zero-constraint DuckDB challenge databases in {out_dir}\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
