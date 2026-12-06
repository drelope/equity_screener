# Implementation Plan: G3 Staging Manifest-Ledger Execution

**Branch**: `002-g3-staging-execution` | **Date**: 2026-12-02 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-g3-staging-execution/spec.md`

## Summary

Execute the narrowly authorized G3 deployment of V0110/V0111 manifest-ledger migrations on the isolated staging database `equity_screener_staging`, then verify append-only behavior and evaluate `rule_scoring_v1` against the frozen DEC-002 holdout under DEC-003 acceptance policy, producing non-promotion evidence correlated in the manifest ledger.

This plan treats G3 v1.0.0 as the only authority. It does not authorize production, roles/grants, retention, incident controls, production integration, acceptance closure, promotion, or V0112/V0113.

**Execution status (2026-12-03T06:08:44Z): BLOCKED at preflight.** See `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/g3-execution-evidence-record.json`. No migration was applied; no evaluation, cost/benchmark, or ledger integrity evidence was produced.

## Technical Context

**Language/Version**: Python 3.11+; PostgreSQL via `psql`/psycopg; Bash commands

**Primary Dependencies**: Postgres staging instance, `scripts/check_migration_candidates.py`, `scripts/check_manifest_ledger_policy.py`, `scripts/check_manifest_ledger_integrity.py`, `scripts/show_run_ledger.py`

**Storage**: Staging Postgres `equity_screener_staging` at `staging-postgres-db.internal`; frozen holdout at `data/holdouts/frozen/holdout-eval-v1-final-2026-12-02/` per DEC-002 record

**Testing**: Preflight static checks; post-apply schema/trigger verification; append-only UPDATE/DELETE probes (`SQLSTATE 23000`); manifest integrity and read-back; holdout evaluation evidence

**Target Platform**: Isolated staging environment only

**Project Type**: Data-platform migration + evaluation evidence feature

**Constraints**: Staging-only; exact hashes; no production/shared DB writes; no promotion; no AC closure; fail-closed on any stop condition; no V0112/V0113 application

**Scale/Scope**: Two migrations (V0110, V0111), two rollback files, one frozen-holdout evaluation under DEC-003/DEC-004

## Constitution Check

*GATE: Must pass before execution. Re-check before any apply.*

| Rule | Plan disposition |
|---|---|
| GP-03 reproducible promotion decisions | PASS for G3 scope: exact hashes, recorded commands, manifest ledger; no promotion claim |
| CM-01/CM-02 versioned policy/holdout; post-hoc invalidation | PASS: DEC-002 holdout ID and DEC-003 policy v1.0.0 referenced; post-hoc changes invalidate evidence |
| DC-02 promotion requires frozen policy + untouched holdout | NOT CLAIMED: evaluation evidence only; G11/promotion remain blocked |
| QG-01..QG-06 / TR gates | Preflight and verification evidence required; missing checks block execution |
| ES-02/CM-03 forward-only migrations | PASS: V0110/V0111 additive candidates with rollback pairs; not moved to canonical path by this feature |
| ES-05 secrets not committed | PASS: DSNs use `<USER>` placeholder; no credentials in evidence |

**Post-design re-check**: Same disposition. Any attempt to widen target/environment, omit evidence, or claim promotion fails the constitution gate.

## Authoritative Scope (from G3 v1.0.0)

- **Authority**: `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json`
- **Status/date**: `approved`; `2026-12-02T00:54:09Z`
- **Named executor/approver**: `drelope` (single-signer residual risk acknowledged)
- **Target**: `environment_class=staging`; `staging-postgres-db.internal`; `equity_screener_staging`
- **Authorized actions**: apply V0110/V0111 on staging; deploy rule_scoring_v1 manifest-ledger tables/triggers; evaluate on DEC-002 frozen holdout; generate DEC-004 performance evidence; record results with DEC-002 correlation; isolated rehearsal/verify on staging
- **Restricted**: production/shared writes; G7 roles/grants; G8 retention/legal hold; G9 incident controls; G10 production integration; G11 acceptance closure; promotion; fail-closed bypass; V0112/V0113 execution scope

## Exact Artifact Hashes

| Version | File | SHA-256 |
|---|---|---|
| V0110 | `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0110_rm04_run_manifest_ledger.sql` | `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a` |
| V0111 | `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0111_rm04_manifest_immutability.sql` | `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51` |
| V0110 rollback | `docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0110_rollback.sql` | `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935` |
| V0111 rollback | `docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0111_rollback.sql` | `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d` |

Hashes were recomputed with `sha256sum` and match G3 v1.0.0 at plan time.

## Project Structure

### Documentation (this feature)

```text
specs/002-g3-staging-execution/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── execution-evidence-contract.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Execution Artifacts (outside specs/)

```text
docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/
├── preflight/
├── apply/
├── verification/
├── holdout-evaluation/
├── rollback/
└── g3-execution-evidence-record.json
```

**Structure Decision**: Keep this feature as an authorization/runbook and evidence specification. Do not modify candidate SQL or move it into canonical migrations. Do not implement G6-G11 artifacts.

## Phase 0 — Research Output

See [research.md](research.md). Key decisions: use G3 v1.0.0 only; keep candidates under `sql-candidates`; fail closed on staging identity/hash/backup; record actual DEC-002 hash state; treat missing evaluation/cost scripts as execution blockers.

## Phase 1 — Design Output

See [data-model.md](data-model.md) and [contracts/execution-evidence-contract.md](contracts/execution-evidence-contract.md).

### Preflight gate

1. Verify authority file status/scope and executor/approver identity.
2. Recompute the four SHA-256 hashes; compare to G3.
3. Run `python3 scripts/check_migration_candidates.py`.
4. Run `python3 scripts/check_manifest_ledger_policy.py`.
5. Prove staging backup exists and restore was tested.
6. Prove target is staging-only and isolated; no shared/production connection.
7. Prove DEC-002 holdout is accessible; record actual snapshot hash/integrity result.
8. Record all outputs under `g3-execution-evidence/preflight/`.

If any check fails, stop before apply.

### Execution steps

1. Apply V0110 using `psql` to `equity_screener_staging`; capture stdout/stderr/exit code.
2. Verify tables/indexes via `information_schema`; record query output.
3. Apply V0111; capture logs/exit code.
4. Verify triggers via `information_schema.triggers`; run UPDATE/DELETE probes expecting `SQLSTATE 23000`.
5. Run `python3 scripts/check_manifest_ledger_integrity.py --dsn <STAGING_DSN>`.
6. Run holdout evaluation and cost/benchmark evidence generation (see blockers below).
7. Run `python3 scripts/show_run_ledger.py --run-id <RUN_ID> --dsn <STAGING_DSN> --json-out evidence/manifest-ledger-readback.json`.
8. Verify manifest hash/read-back and DEC-002 correlation.
9. Assemble evidence record and mark `promotion_claim=false`.

### Known execution blockers (must be resolved before apply/eval)

- `scripts/evaluate_rule_scoring_v1.py` is not present in the repository.
- `scripts/generate_cost_benchmark_evidence.py` is not present in the repository.
- DEC-002 holdout record still has `snapshot_hash=sha256:pending_initial_freeze_computation` and freeze confirmation fields pending.
- `scripts/check_evidence_closeout.py` currently fails on the pre-existing G2 policy/authorization conflict; this does not authorize G2 or G3 widening.

These blockers mean the feature can be planned and preflighted statically, but execution/evaluation cannot be claimed complete until each is resolved or explicitly authorized.

### Stop conditions

Use the exact G3 list: hash mismatch; non-staging target; backup/restore failure; apply non-zero/SQL error; append-only probe failure; holdout inaccessible/hash mismatch; DEC-003 criteria failure; cost/benchmark missing/NaN/null; manifest read-back mismatch; P0/P1 incident (escalate within 1 hour).

### Rollback

- Order: V0111 then V0110.
- Use only approved rollback hashes above.
- Capture reason, commands, logs, post-rollback schema state, integrity/read-back.
- Do not rollback into production or change scope.
- If partial apply occurs, stop and invoke this rollback path before retry.

## Phase 2 — Tasks

See [tasks.md](tasks.md). Tasks are grouped by user story: preflight/authorization, execution verification, holdout evaluation, and evidence closeout.

## Complexity Tracking

No constitution violations. The single-signer risk and pending DEC-002/scripts are recorded as blockers/residual risks, not waived by this plan.
