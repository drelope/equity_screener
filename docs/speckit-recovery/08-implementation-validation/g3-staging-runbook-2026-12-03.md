# G3 Staging Execution Runbook (DRAFT)

**Status**: Draft procedure only. Executes nothing by itself. Authority is solely `g3-implementation-execution-authorization-v1.0.0.json` (staging, `V0110`/`V0111`). It authorizes no production, promotion, AC closure, G6-G11, G2 closure, or V0112/V0113 action.

**Companions**: `specs/002-g3-staging-execution/{plan,tasks}.md`, `contracts/execution-evidence-contract.md`, `g3-spec-gap-register-2026-12-03.md`.

**Evidence root**: `g3-execution-evidence/`. Stop on any failure, record it, and do not continue.

## 0. Entry gates (all must be true; otherwise stop with outcome `blocked`)

1. Staging DSN resolves and is `staging-postgres-db.internal` / `equity_screener_staging`. The local `stage_postgres` is not acceptable here.
2. `psql`, `pg_dump`, `pg_restore` available (Docker wrappers are in place).
3. Backup of the staging DB taken and a restore test passed; both recorded under `preflight/`.
4. Frozen holdout exists, is mode 0444, and DEC-002 `snapshot_hash` is a real hash (gap register A4/A5).
5. Gap-register items A1-A3 and B1-B3 have owner dispositions, or are explicitly recorded as deviations.

## 1. Preflight (`preflight/`)

```bash
export STAGING_DSN='<set from vault; never commit>'
sha256sum docs/speckit-recovery/08-implementation-validation/sql-candidates/V0110_rm04_run_manifest_ledger.sql \
          docs/speckit-recovery/08-implementation-validation/sql-candidates/V0111_rm04_manifest_immutability.sql \
          docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0110_rollback.sql \
          docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0111_rollback.sql
python3 scripts/check_migration_candidates.py --json
python3 scripts/check_manifest_ledger_policy.py --json
python3 scripts/check_evidence_closeout.py
pg_isready -d "$STAGING_DSN"
```

Compare hashes with the contract (section 2). Save each command, output, and exit code.

## 2. Apply (`apply/`) - US1

```bash
pg_dump -Fc "$STAGING_DSN" -f g3-execution-evidence/preflight/pre-apply.dump
psql "$STAGING_DSN" -v ON_ERROR_STOP=1 -f <V0110 file>
psql "$STAGING_DSN" -v ON_ERROR_STOP=1 -f <V0111 file>
```

Apply V0110, then V0111. Nothing else. Non-zero exit means stop and go to section 6.

## 3. Verify (`verification/`) - US1/US2

- Tables, columns, indexes for the ledger (`information_schema`).
- V0111 triggers in `information_schema.triggers`.
- UPDATE and DELETE probes on `audit.run_manifests` and `audit.run_outputs`; each must fail with `SQLSTATE 23000`.
- `python3 scripts/persist_run_manifest.py --manifest <manifest.json> --dsn "$STAGING_DSN"` (dry run by default; then add `--persist --i-understand-ledger-write --allow-nonlocal --allow-shared-name`), then:

Note: these CLIs refuse non-local or shared-looking targets by default. The two `--allow-*` flags are needed for the staging host and must be recorded as a deliberate deviation from the default guard. The G3 contract originally wrote `--run_id`; it is corrected to the real flag `--run-id`.

```bash
python3 scripts/check_manifest_ledger_integrity.py --dsn "$STAGING_DSN" --allow-nonlocal --allow-shared-name
python3 scripts/show_run_ledger.py --run-id <RUN_ID> --dsn "$STAGING_DSN" --allow-nonlocal --allow-shared-name --json-out g3-execution-evidence/verification/manifest-ledger-readback.json
```

Confirm read-back hash equals stored hash. Rehearsed exactly like this on disposable databases; see `g3-execution-evidence/local-staging-substitute/`.

## 4. Holdout evaluation (`holdout-evaluation/`) - US3

Run only after entry gate 4:

```bash
python3 scripts/evaluate_rule_scoring_v1.py --out g3-execution-evidence/holdout-evaluation
python3 scripts/generate_cost_benchmark_evidence.py --out g3-execution-evidence/holdout-evaluation \
  --top-n <N> --window-days <D> --fed-funds-rate <rate> --leverage <L>
```

The methodology arguments come from an owner ruling on gap items D1, D2, D5, D6; do not pick them ad hoc. Exit 2 means blocked, not failed. Exit 0 means evidence was produced, not that anything is accepted. For a genuine two-clean-run reproducibility record, repeat on a second clean environment and compare `holdout-evaluation-record.json` metrics hashes. Do not touch or copy the holdout; any write invalidates it.

## 5. Record

Fill `g3-execution-evidence-record.json` per contract section 8 with `promotion_claim=false` and an explicit outcome (`pass|fail|blocked`). Add an `execution-log.md` row and refresh the hash ledger via `check_evidence_closeout.py`.

## 6. Rollback (only on a stop condition)

Order: V0111 rollback, then V0110 rollback, using the exact approved hashes. Record reason, commands, exit codes, post-rollback schema state, and whether the DB was restored from `pre-apply.dump`. Staging only.

## 7. Prohibited throughout

Production or shared DB connections; V0112/V0113; editing DEC records to make a check pass; committing DSNs or credentials; claiming promotion, AC closure, or DEC-003/DEC-004 closure.
