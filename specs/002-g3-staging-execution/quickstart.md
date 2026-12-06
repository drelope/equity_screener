# Quickstart: G3 Staging Manifest-Ledger Execution

## Purpose

Use this as a preflight/runbook checklist for the narrowly authorized G3 staging execution. Running these commands does not itself authorize execution, promotion, or AC closure. Do not apply SQL to any non-staging target.

## Prerequisites

- G3 authority: `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json` (`approved`).
- Staging DSN: `postgresql://<USER>@staging-postgres-db.internal:5432/equity_screener_staging`.
- Backup/restore evidence for staging.
- DEC-002 holdout access: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`.
- DEC-003 policy: `docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`.
- No production/shared connection.

## 1. Verify authority and hashes (read-only)

```bash
python3 - <<'PY'
import json
p='docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json'
o=json.load(open(p))
assert o['status']=='approved'
assert o['deployment_target']['environment_class']=='staging'
assert o['deployment_target']['target_database']=='equity_screener_staging'
assert o['authorized_implementation']['authorized_versions']==['V0110','V0111']
print('authority ok')
PY

sha256sum \
  docs/speckit-recovery/08-implementation-validation/sql-candidates/V0110_rm04_run_manifest_ledger.sql \
  docs/speckit-recovery/08-implementation-validation/sql-candidates/V0111_rm04_manifest_immutability.sql \
  docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0110_rollback.sql \
  docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0111_rollback.sql
```

Expected: `4153…b1a5a`, `9714…be9a51`, `89901…e2935`, `c7ee0…ff1d` exactly as in `spec.md`/G3.

## 2. Run preflight checks (read-only)

```bash
python3 scripts/check_migration_candidates.py
python3 scripts/check_manifest_ledger_policy.py
```

Record outputs, exit codes, staging backup reference, restore-test evidence, isolation proof, and DEC-002 holdout access/integrity state under `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/preflight/`.

Stop if any check fails or if the target cannot be proven staging.

## 3. Apply only after preflight passes

```bash
psql -h staging-postgres-db.internal -U <USER> -d equity_screener_staging \
  < docs/speckit-recovery/08-implementation-validation/sql-candidates/V0110_rm04_run_manifest_ledger.sql

psql -h staging-postgres-db.internal -U <USER> -d equity_screener_staging \
  < docs/speckit-recovery/08-implementation-validation/sql-candidates/V0111_rm04_manifest_immutability.sql
```

Capture command, timestamp, output, and exit code for each. Do not continue on error.

## 4. Verify tables, triggers, and immutability

Run read-only verification queries for `run_manifest`, `manifest_outputs`, columns/indexes, and V0111 triggers. Then run UPDATE/DELETE probes on protected tables; expected result is failure with `SQLSTATE 23000`.

```bash
python3 scripts/check_manifest_ledger_integrity.py --dsn "$STAGING_DSN"
```

## 5. Holdout evaluation and cost/benchmark evidence

After migration verification:

```bash
# G3 command shape; script currently absent in this repo.
python3 scripts/evaluate_rule_scoring_v1.py \
  --holdout_id HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02 \
  --policy_ref docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json \
  --dsn "$STAGING_DSN"

# G3 command shape; script currently absent in this repo.
python3 scripts/generate_cost_benchmark_evidence.py \
  --run-id <RUN_ID> \
  --cost_model COST-MODEL-EQUITY-SCREENER-V1 \
  --benchmark BENCHMARK-SPX-MATCHED-V1 \
  --output evidence/returns/
```

If either script is absent, or DEC-002 snapshot hash is still pending, stop and record `blocked`; do not substitute ad hoc evidence.

## 6. Record manifest read-back

```bash
python3 scripts/show_run_ledger.py \
  --run-id <RUN_ID> \
  --dsn "$STAGING_DSN" \
  --json-out evidence/manifest-ledger-readback.json
```

Verify manifest hash equals stored hash and DEC-002 `holdout_id` correlation is present.

## 7. Assemble evidence and outcome

Archive preflight/apply/verification/evaluation logs under `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/` and create `g3-execution-evidence-record.json` per `contracts/execution-evidence-contract.md`.

Set `promotion_claim=false`. Do not claim promotion, AC closure, G6-G11 completion, or production readiness.

## 8. Rollback if any stop condition triggers

```bash
psql -h staging-postgres-db.internal -U <USER> -d equity_screener_staging \
  < docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0111_rollback.sql

psql -h staging-postgres-db.internal -U <USER> -d equity_screener_staging \
  < docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0110_rollback.sql
```

Record the trigger, commands, logs, post-rollback schema/integrity state, and whether staging restore was used. Rollback remains staging-only.
