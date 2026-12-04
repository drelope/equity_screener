# Tasks: G3 Staging Manifest-Ledger Execution

**Input**: Design documents from `/specs/002-g3-staging-execution/`

**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/execution-evidence-contract.md`

**Status**: Planned; execution attempt BLOCKED at preflight on `2026-12-03T06:08:44Z`. See `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/g3-execution-evidence-record.json`. No task completion implies promotion/AC closure.

## Phase 1: Setup (Authorization and Evidence Skeleton)

- [ ] T001 Create evidence directories under `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/{preflight,apply,verification,holdout-evaluation,rollback}/`.
- [ ] T002 Record G3 authority metadata (`status`, `decision_date_utc`, executor, approver, target, authorized versions) from `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json`.
- [ ] T003 Record non-claims in the evidence record template: no production, promotion, AC closure, G6-G11, G2 closure, or V0112/V0113.

## Phase 2: Foundational (Blocking Preflight)

**CRITICAL**: No apply task may start until this phase passes.

- [ ] T004 Verify target is staging-only: `environment_class=staging`, host `staging-postgres-db.internal`, DB `equity_screener_staging`; save proof.
- [ ] T005 Recompute and record SHA-256 for V0110, V0111, and both rollback files; compare to G3 values.
- [ ] T006 Run `python3 scripts/check_migration_candidates.py`; save output/exit code.
- [ ] T007 Run `python3 scripts/check_manifest_ledger_policy.py`; save output/exit code.
- [ ] T008 Record staging backup artifact and restore-test evidence.
- [ ] T009 Record DEC-002 holdout access/integrity state, including actual `snapshot_hash` (pending hash is a blocker).
- [ ] T010 Confirm no shared/production connections; record isolation proof.
- [ ] T011 Record any blocker (missing `scripts/evaluate_rule_scoring_v1.py`, missing `scripts/generate_cost_benchmark_evidence.py`, pending DEC-002 hash, G2 conflict) before apply.

**Checkpoint**: Preflight pass required. Any failure => stop, record `preflight_failed`/`blocked`.

## Phase 3: User Story 1 — Execute approved staging migrations (P1) MVP

**Goal**: Apply only V0110/V0111 on staging with exact hashes and logs.

- [ ] T012 [US1] Apply V0110 to `equity_screener_staging` via `psql`; save command, timestamp, output, exit code.
- [ ] T013 [US1] Verify `run_manifest` and `manifest_outputs` tables, columns, and indexes; save query output.
- [ ] T014 [US1] Apply V0111 via `psql`; save command, timestamp, output, exit code.
- [ ] T015 [US1] Verify V0111 triggers in `information_schema.triggers`; save output.
- [ ] T016 [US1] Run UPDATE and DELETE immutability probes on protected tables; save results and expected `SQLSTATE 23000`.
- [ ] T017 [US1] On any apply/verify failure, stop, record stop condition, and prepare rollback review; do not continue.

**Checkpoint**: V0110/V0111 verified on staging only, or execution stopped/rolled back.

## Phase 4: User Story 2 — Prove execution and immutability evidence (P1)

**Goal**: Produce a complete, non-promotion evidence bundle for the applied staging state.

- [ ] T018 [US2] Run `python3 scripts/check_manifest_ledger_integrity.py --dsn <STAGING_DSN>`; save output/exit code.
- [ ] T019 [US2] Run `python3 scripts/show_run_ledger.py --run_id <RUN_ID> --dsn <STAGING_DSN> --json-out evidence/manifest-ledger-readback.json`; save read-back.
- [ ] T020 [US2] Confirm manifest read-back hash equals stored hash; record result.
- [ ] T021 [US2] Assemble applied-schema, trigger, probe, integrity, and read-back evidence under `g3-execution-evidence/verification/`.
- [ ] T022 [US2] Create `g3-execution-evidence-record.json` from the contract with `promotion_claim=false` and explicit outcome.
- [ ] T023 [US2] Document rollback readiness (hashes/order) and any deviations/incidents.

**Checkpoint**: Evidence record exists and is internally consistent; no promotion claim.

## Phase 5: User Story 3 — Evaluate frozen holdout under approved policy (P2)

**Goal**: Record non-promotion holdout evaluation evidence tied to DEC-002/DEC-003/DEC-004.

- [ ] T024 [US3] Verify DEC-002 holdout ID `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`, actual snapshot hash, freeze state, and access compliance.
- [ ] T025 [US3] Verify DEC-003 policy artifact `dec-003-acceptance-policy-ap-p0-001-v1.0.0.json` (`AP-P0-001 v1.0.0`).
- [ ] T026 [US3] Resolve or explicitly block on missing `scripts/evaluate_rule_scoring_v1.py`.
- [ ] T027 [US3] Resolve or explicitly block on missing `scripts/generate_cost_benchmark_evidence.py`.
- [ ] T028 [US3] Run holdout evaluation with `--holdout_id`, DEC-003 policy ref, and staging DSN; save command/output/manifest.
- [ ] T029 [US3] Generate DEC-004 gross/net/benchmark evidence (`gross-return-analysis-v1.csv`, `net-return-analysis-v1.csv`, exposure-match report); reject NaN/null/partial outputs.
- [ ] T030 [US3] Record two clean/evaluation executions with equivalent results or deterministic-equivalent evidence within approved tolerance.
- [ ] T031 [US3] Confirm manifest ledger correlation `holdout_id == HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` and record provenance fields.
- [ ] T032 [US3] Mark evaluation evidence `promotion_claim=false`; do not claim DEC-003/DEC-004 closure or promotion.

**Checkpoint**: Evaluation evidence is recorded or explicitly blocked; no promotion/AC claim.

## Phase 6: Rollback Path (Conditional)

- [ ] T033 Record rollback trigger/reason from stop conditions if invoked.
- [ ] T034 Execute rollback V0111 then V0110 using exact approved hashes; save commands/logs/exit codes.
- [ ] T035 Verify post-rollback schema state and integrity/read-back; save evidence.
- [ ] T036 Update execution evidence record with rollback status and `outcome=fail|blocked`; no success claim.

## Phase 7: Closeout and Validation

- [ ] T037 Validate evidence record JSON syntax and required fields from `contracts/execution-evidence-contract.md`.
- [ ] T038 Verify all recorded hashes match G3 values and all evidence paths exist.
- [ ] T039 Run `git -c core.whitespace=cr-at-eol diff --check` on changed docs.
- [ ] T040 Confirm no production/promotion/AC/G6-G11/G2 closure claim appears in new feature files.
- [ ] T041 Record final status as `planned`, `blocked`, `pass`, or `fail` without overclaiming.

## Dependencies & Execution Order

- Phase 1 -> Phase 2 -> Phase 3 -> Phase 4 -> Phase 5.
- Phase 6 is conditional on any stop condition/failure.
- Phase 7 after evidence assembly or stop/rollback.
- T026/T027 may be resolved by separate implementation authorization; otherwise evaluation remains blocked.

## Parallel Opportunities

- T004-T010 preflight evidence collection can run in parallel if independent and read-only, but T005 hash verification must precede any apply.
- T018/T019 require applied schema; T024/T025 holdout/policy verification can run before apply but must be recorded.

## Implementation Strategy

MVP is Phase 3 execution only after Phase 2 passes. Do not expand scope to V0112/V0113, roles/grants, retention, incident controls, production integration, or promotion.
