# Contract: G3 Execution Evidence

**Feature**: `002-g3-staging-execution`  
**Authority**: `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json`  
**Status**: Draft; execution not performed by this contract

## 1. Authorization Preconditions

The executor MUST verify and record:

- G3 `status=approved`, `decision_date_utc=2026-12-02T00:54:09Z`.
- Named executor/approver is `drelope`; single-signer residual risk acknowledged.
- `environment_class=staging`; host `staging-postgres-db.internal`; DB `equity_screener_staging`.
- Authorized versions exactly `V0110`, `V0111`.
- No production/shared DB write, G7-G11 action, V0112/V0113 execution, or promotion claim.

Any mismatch stops execution.

## 2. Hash Contract

| Version | Expected SHA-256 |
|---|---|
| V0110 apply | `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a` |
| V0111 apply | `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51` |
| V0110 rollback | `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935` |
| V0111 rollback | `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d` |

Evidence MUST include the command and output proving each computed hash.

## 3. Preflight Contract

Required recorded artifacts:

1. `check_migration_candidates.py` output.
2. `check_manifest_ledger_policy.py` output.
3. Staging backup artifact reference.
4. Restore-test evidence reference.
5. Target isolation proof (staging only; no shared/production connection).
6. DEC-002 holdout access/integrity result, including actual snapshot hash state.
7. Hash verification output for all four files.

Fail-closed: missing/failed preflight => no apply.

## 4. Apply Contract

- Apply V0110, then V0111, using `psql` to the staging DSN.
- Capture command, timestamp, stdout/stderr, exit code for each.
- No other migration may be applied.
- On non-zero exit/SQL error: stop; evaluate rollback.

## 5. Verification Contract

Required evidence:

- `information_schema.tables` results confirming `run_manifest` and `manifest_outputs`.
- Column/index verification output.
- `information_schema.triggers` results confirming V0111 triggers.
- UPDATE probe and DELETE probe outputs on protected tables, each expected to fail with `SQLSTATE 23000`.
- `python3 scripts/check_manifest_ledger_integrity.py --dsn <STAGING_DSN>` output.
- `python3 scripts/show_run_ledger.py --run-id <RUN_ID> --dsn <STAGING_DSN> --json-out evidence/manifest-ledger-readback.json`.
- Manifest read-back hash equals stored manifest hash.

Any failed verification stops execution and invokes rollback review.

## 6. Holdout Evaluation Contract

Required references:

- Holdout: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`.
- Policy: `AP-P0-001 v1.0.0` at `docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`.
- Cost model: `COST-MODEL-EQUITY-SCREENER-V1`.
- Benchmark: `BENCHMARK-SPX-MATCHED-V1`.
- Manifest ledger correlation to DEC-002 `holdout.id`.

Required evidence artifacts:

- Holdout identity/integrity: `holdout.id`, actual `snapshot_hash`, freeze date/owner/access policy ref, integrity-check output, access log reference.
- Policy: DEC-003 policy path/hash, criteria pass/fail, all 10 blocking-check results, diagnostics, post-hoc invalidation status.
- Economics: gross and net return artifacts (`gross-return-analysis-v1.csv`, `net-return-analysis-v1.csv`), exposure-match report, no NaN/null/partial outputs.
- Provenance: evaluation `run_id`, code SHA/dirty flag, data snapshot/version, feature/model versions, config hash, dependency lock refs, manifest ledger DEC-002 correlation.
- Reproducibility: two clean/evaluation executions with equivalent results, or deterministic-equivalent evidence within approved tolerance.
- Non-claim: explicit `promotion_claim=false`.

Prohibitions: no holdout mutation, no re-training/tuning/cross-validation, no promotion/AC claim.

Known blockers to record if unresolved:

- `scripts/evaluate_rule_scoring_v1.py` absent.
- `scripts/generate_cost_benchmark_evidence.py` absent.
- DEC-002 snapshot hash/freeze fields pending.

## 7. Rollback Contract

- Order: V0111 rollback, then V0110 rollback.
- Use only the exact rollback hashes in section 2.
- Record: reason, trigger/stop condition, commands, logs, exit codes, post-rollback schema state, integrity/read-back result, and whether the staging DB was restored from backup.
- Rollback remains staging-only; no production action.

## 8. Evidence Record Contract

`g3-execution-evidence-record.json` (or equivalent) MUST include:

```json
{
  "gate_id": "G3",
  "authority_ref": "docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json",
  "executor": "drelope",
  "approver": "drelope",
  "environment_class": "staging",
  "target_database": "equity_screener_staging",
  "authorized_versions": ["V0110", "V0111"],
  "hash_verification": {"V0110": "...", "V0111": "...", "V0110_rollback": "...", "V0111_rollback": "..."},
  "preflight_status": "pass|fail|blocked",
  "apply_status": "pass|fail|blocked",
  "verification_status": "pass|fail|blocked",
  "holdout_evaluation": {"holdout_id": "...", "policy_id": "AP-P0-001", "policy_version": "1.0.0", "status": "pass|fail|blocked"},
  "rollback": {"required": false, "status": "not_needed|pass|fail"},
  "deviations": [],
  "promotion_claim": false,
  "outcome": "pass|fail|blocked",
  "created_at_utc": "..."
}
```

## 9. Non-Claims

This contract does not authorize or claim: production readiness, promotion, release/tag/cutover, AC closure, G2 closure, G6-G11 completion, roles/grants, retention/legal hold, incident controls activation, production integration, or performance superiority beyond DEC-003/DEC-004 evidence.
