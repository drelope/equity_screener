"""Audit governance and G3 readiness without approving or executing anything.

Every check is read-only except for the optional ``--out`` report file. The
report records observed file paths, statuses, hashes, and command results; it
never edits a decision record, grants authority, or claims promotion. Exit 0 =
audit completed (gate may still be blocked), 1 = an automated check failed,
2 = usage or IO error.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import shutil
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = Path(__file__).resolve().parent
DOCS = PROJECT_ROOT / "docs" / "speckit-recovery" / "08-implementation-validation"
PREP = PROJECT_ROOT / "docs" / "speckit-recovery" / "06-execution-prep"
G3_EVIDENCE = DOCS / "g3-execution-evidence"
PREFLIGHT = G3_EVIDENCE / "preflight"

RECORDS = {
    "G1": DOCS / "g1-implementation-readiness-approval-v1.0.0.json",
    "G2": DOCS / "g2-approved-policy-authorization.json",
    "G3": DOCS / "g3-implementation-execution-authorization-v1.0.0.json",
    "DEC-002": DOCS / "dec-002-holdout-freeze-record-v1.0.0.json",
    "DEC-003": DOCS / "dec-003-acceptance-policy-ap-p0-001-v1.0.0.json",
    "DEC-004": DOCS / "dec-004-cost-benchmark-methodology-v1.0.0.json",
    "DEC-005": DOCS / "dec-005-promotion-decision.json",
}
AUTHORIZATION = RECORDS["G3"]
ACCESS_POLICY = DOCS / "holdout-access-policy-v1.0.0.md"
COST_PACKAGE = DOCS / "cost-benchmark-evidence-package-v1.0.0.md"
HASH_CLARIFICATION = DOCS / "dec-artifact-hash-clarification-2026-12-04.md"
TARGET_AMENDMENT = DOCS / "g3-target-amendment-2026-12-04.md"
HOLDOUT_CANDIDATE = PREFLIGHT / "holdout-candidate-2025-10-31.json"
METHODOLOGY_INPUTS = PREFLIGHT / "g3-methodology-inputs-2026-12-04.json"
LOCAL_BACKUP_PROOF = PREFLIGHT / "local-staging-backup-restore-2026-12-04.txt"
EVALUATION_SCRIPTS = (
    SCRIPTS_DIR / "evaluate_rule_scoring_v1.py",
    SCRIPTS_DIR / "generate_cost_benchmark_evidence.py",
    SCRIPTS_DIR / "freeze_holdout.py",
)
AUTOMATED_GATES = ("migration_candidates", "manifest_ledger_policy", "evidence_closeout")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def check_records() -> dict[str, Any]:
    result: dict[str, Any] = {}
    for name, path in RECORDS.items():
        try:
            data = load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            result[name] = {"path": str(path.relative_to(PROJECT_ROOT)), "status": f"error: {exc}"}
            continue
        result[name] = {
            "path": str(path.relative_to(PROJECT_ROOT)),
            "status": data.get("status", "missing_status"),
            "decision_date_utc": data.get("decision_date_utc")
            or data.get("authorization_date_utc")
            or data.get("approval_date_utc"),
        }
    return result


def check_hashes() -> dict[str, Any]:
    auth = load_json(AUTHORIZATION)
    entries = list(auth.get("authorized_implementation", {}).get("candidate_hashes", []))
    entries += list(auth.get("authorized_implementation", {}).get("rollback_hashes", []))
    result: dict[str, Any] = {}
    for entry in entries:
        version = str(entry.get("version", "?"))
        path = (PROJECT_ROOT / str(entry.get("file", ""))).resolve()
        try:
            path.relative_to(PROJECT_ROOT)
        except ValueError:
            result[version] = {"match": False, "reason": "path outside repository"}
            continue
        if not path.is_file():
            result[version] = {"match": False, "reason": "file missing"}
            continue
        actual = sha256_file(path)
        result[version] = {
            "file": str(entry["file"]),
            "authorized": entry.get("sha256"),
            "actual": actual,
            "match": actual == entry.get("sha256"),
        }
    return result


def load_module(name: str) -> Any:
    path = SCRIPTS_DIR / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise OSError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_gates() -> dict[str, Any]:
    candidates = load_module("check_migration_candidates")
    issues, detail = candidates.run(
        candidates.DEFAULT_CANDIDATES_DIR, candidates.DEFAULT_MIGRATIONS_DIR
    )
    policy = load_module("check_manifest_ledger_policy")
    policy_issues = policy.check_policy(load_json(policy.DEFAULT_POLICY))
    closeout = load_module("check_evidence_closeout")
    report = closeout.run(closeout.DEFAULT_INDEX, PROJECT_ROOT, False)
    return {
        "migration_candidates": {
            "status": detail.get("status", "unknown"),
            "issues": issues,
            "passed": not issues,
            "exit_code": 0 if not issues else 1,
        },
        "manifest_ledger_policy": {
            "status": "pass" if not policy_issues else "fail",
            "issues": policy_issues,
            "passed": not policy_issues,
            "exit_code": 0 if not policy_issues else 1,
        },
        "evidence_closeout": {
            "status": report.get("status", "unknown"),
            "issues": report.get("issues", []),
            "passed": report.get("status") == "pass_draft_not_promotion_grade",
            "exit_code": 0 if report.get("status") == "pass_draft_not_promotion_grade" else 1,
        },
    }


def check_gaps() -> dict[str, Any]:
    dec002 = load_json(RECORDS["DEC-002"])
    holdout = dec002.get("holdout_dataset", {})
    holdout_dir = (PROJECT_ROOT / str(holdout.get("storage_location", ""))).resolve()
    pending = str(holdout.get("snapshot_hash", "")).startswith("sha256:pending")
    stale_templates = []
    for path in (
        PREP / "dec-002-holdout-governance-record.md",
        PREP / "dec-004-cost-benchmark-methodology-record.md",
    ):
        if not path.is_file():
            stale_templates.append(str(path.relative_to(PROJECT_ROOT)))
            continue
        text = path.read_text(encoding="utf-8")
        if "draft_not_approved" in text and "Superseded by approved JSON record" not in text:
            stale_templates.append(str(path.relative_to(PROJECT_ROOT)))
    self_hash_mismatches = []
    for name in ("DEC-002", "DEC-004"):
        tracking = load_json(RECORDS[name]).get("artifact_tracking", {})
        reference = tracking.get("artifact_path") or tracking.get("evidence_path")
        recorded = tracking.get("artifact_sha256")
        target = (PROJECT_ROOT / str(reference)).resolve() if reference else None
        try:
            if target is not None:
                target.relative_to(PROJECT_ROOT)
        except ValueError:
            target = None
        if target is None or not target.is_file() or sha256_file(target) != recorded:
            self_hash_mismatches.append(name)
    policy_text = ACCESS_POLICY.read_text(encoding="utf-8") if ACCESS_POLICY.is_file() else ""
    package_text = COST_PACKAGE.read_text(encoding="utf-8") if COST_PACKAGE.is_file() else ""
    candidate = load_json(HOLDOUT_CANDIDATE) if HOLDOUT_CANDIDATE.is_file() else {}
    methodology = load_json(METHODOLOGY_INPUTS) if METHODOLOGY_INPUTS.is_file() else {}
    return {
        "A1_access_policy_exists": ACCESS_POLICY.is_file(),
        "A1_access_policy_approved": "status: approved" in policy_text,
        "A2_cost_package_exists": COST_PACKAGE.is_file(),
        "A2_cost_package_complete": "status: complete" in package_text,
        "A3_self_hash_mismatches": self_hash_mismatches,
        "A3_clarification_available": HASH_CLARIFICATION.is_file(),
        "A4_snapshot_hash_pending": pending,
        "A5_holdout_dir_exists": holdout_dir.is_dir(),
        "A5_holdout_candidate": {
            "available": bool(candidate),
            "as_of": candidate.get("as_of"),
            "record_count": candidate.get("record_count"),
            "projected_snapshot_hash": candidate.get("projected_snapshot_hash"),
        },
        "A6_stale_record_templates": stale_templates,
        "methodology_inputs": {
            "available": bool(methodology),
            "fed_funds_observed": bool(methodology.get("fed_funds", {}).get("value_percent")),
            "benchmark_price_index_observed": bool(
                methodology.get("benchmark", {}).get("value_index")
            ),
            "benchmark_is_total_return": methodology.get("benchmark", {}).get(
                "is_total_return", False
            ),
            "leverage_owner_gated": True,
        },
        "evaluation_scripts_exist": all(path.is_file() for path in EVALUATION_SCRIPTS),
        "staging_amendment_available": TARGET_AMENDMENT.is_file(),
        "local_substitute_backup_restore_proof": LOCAL_BACKUP_PROOF.is_file(),
    }


def check_staging() -> dict[str, Any]:
    auth = load_json(AUTHORIZATION)
    target = auth.get("deployment_target", {})
    host = str(target.get("target_host_sanitized", ""))
    resolved = False
    if host and not any(char in host for char in "<>"):
        try:
            socket.getaddrinfo(host, None)
            resolved = True
        except socket.gaierror:
            resolved = False
    tools = {tool: shutil.which(tool) is not None for tool in ("psql", "pg_dump", "pg_restore")}
    backup = PREFLIGHT / "backup-restore-evidence.txt"
    backup_text = backup.read_text(encoding="utf-8") if backup.is_file() else ""
    return {
        "environment_class": target.get("environment_class"),
        "host": host,
        "database": target.get("target_database"),
        "host_resolved": resolved,
        "tools": tools,
        "backup_restore_evidence_found": "no staging backup/restore evidence found"
        not in backup_text,
    }


def check_execution_record() -> dict[str, Any]:
    path = G3_EVIDENCE / "g3-execution-evidence-record.json"
    if not path.is_file():
        return {"path": str(path.relative_to(PROJECT_ROOT)), "status": "missing"}
    data = load_json(path)
    return {
        "path": str(path.relative_to(PROJECT_ROOT)),
        "preflight": data.get("preflight", {}).get("status"),
        "apply": data.get("apply", {}).get("status"),
        "verification": data.get("verification", {}).get("status"),
        "holdout_evaluation": data.get("holdout_evaluation", {}).get("status"),
        "cost_benchmark_evidence": data.get("cost_benchmark_evidence", {}).get("status"),
        "outcome": data.get("outcome"),
        "promotion_claim": data.get("promotion_claim"),
    }


def build_blockers(
    records: dict[str, Any],
    hashes: dict[str, Any],
    gates: dict[str, Any],
    gaps: dict[str, Any],
    staging: dict[str, Any],
    execution: dict[str, Any],
) -> list[str]:
    blockers: list[str] = []
    if not gaps["A1_access_policy_exists"]:
        blockers.append("A1: DEC-002 access policy artifact missing (owner artifact)")
    elif not gaps["A1_access_policy_approved"]:
        blockers.append("A1: access policy draft exists but lacks owner approval")
    if not gaps["A2_cost_package_exists"]:
        blockers.append("A2: DEC-004 cost/benchmark evidence package missing (owner artifact)")
    elif not gaps["A2_cost_package_complete"]:
        blockers.append("A2: cost package draft exists but evidence generation is pending")
    if gaps["A3_self_hash_mismatches"]:
        blockers.append("A3: decision artifact hashes do not match their referenced artifacts")
    if gaps["A4_snapshot_hash_pending"]:
        blockers.append("A4: DEC-002 snapshot_hash is pending; holdout must be frozen by owner")
    if not gaps["A5_holdout_dir_exists"]:
        blockers.append("A5: frozen holdout directory missing")
    if gaps["A6_stale_record_templates"]:
        blockers.append("A6: DEC record markdown templates still marked draft_not_approved")
    if not staging["host_resolved"]:
        blockers.append(
            "E: staging host does not resolve; local stage_postgres is not the authorized target"
        )
    if not all(staging["tools"].values()):
        blockers.append("E: psql/pg_dump/pg_restore tooling unavailable on PATH")
    if not staging["backup_restore_evidence_found"]:
        blockers.append("E: staging backup and restore-test evidence missing")
    if execution.get("preflight") != "pass":
        blockers.append("G3: recorded preflight is not pass; apply/verification must not run")
    for name, result in hashes.items():
        if not result.get("match"):
            blockers.append(f"G3: hash mismatch or missing candidate file for {name}")
    for name, result in gates.items():
        if not result["passed"]:
            blockers.append(f"{name}: automated check failed (exit {result['exit_code']})")
    for name in ("DEC-002", "DEC-003", "DEC-004", "DEC-005"):
        if records.get(name, {}).get("status") != "approved":
            blockers.append(f"{name}: decision record is not approved")
    return blockers


def run(root: Path = PROJECT_ROOT) -> dict[str, Any]:
    records = check_records()
    hashes = check_hashes()
    gates = run_gates()
    gaps = check_gaps()
    staging = check_staging()
    execution = check_execution_record()
    blockers = build_blockers(records, hashes, gates, gaps, staging, execution)
    automated_failures = [name for name, result in gates.items() if not result["passed"]] + [
        f"hash:{name}" for name, result in hashes.items() if not result.get("match")
    ]
    return {
        "schema": "governance_readiness_audit/v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "root": str(root),
        "promotion_claim": False,
        "approval_actions": [],
        "records": records,
        "g3_candidate_hashes": hashes,
        "automated_gates": gates,
        "gap_artifacts": gaps,
        "staging_target": staging,
        "g3_execution_record": execution,
        "blockers": blockers,
        "automated_failures": automated_failures,
        "gate_status": "blocked" if blockers else "ready_for_owner_execution",
        "audit_status": "completed" if not automated_failures else "failed",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write the JSON report to this path")
    parser.add_argument("--json", action="store_true", help="print the JSON report")
    args = parser.parse_args(argv)

    try:
        report = run()
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: audit could not complete: {exc}", file=sys.stderr)
        return 2
    payload = json.dumps(report, indent=2, sort_keys=True)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(payload + "\n", encoding="utf-8")
    if args.json:
        print(payload)
    else:
        print(f"audit={report['audit_status']} gate={report['gate_status']}")
        print(f"blockers={len(report['blockers'])} promotion_claim=false approval_actions=none")
        for blocker in report["blockers"]:
            print(f"BLOCKED: {blocker}")
        if args.out:
            print(f"report={args.out}")
    return 1 if report["automated_failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
