# Requirements Checklist: G3 Staging Manifest-Ledger Execution

**Purpose**: Validate this feature's requirements before execution. This checklist does not authorize execution or claim completion.

## Scope and Authority

- [ ] CHK001 G3 authority is explicitly `g3-implementation-execution-authorization-v1.0.0.json`, not a template or older packet draft.
- [ ] CHK002 Authorized versions are exactly V0110 and V0111.
- [ ] CHK003 Target is staging-only: `environment_class=staging`, `staging-postgres-db.internal`, `equity_screener_staging`.
- [ ] CHK004 Restricted actions are explicit: no production/shared writes, no G7-G11, no V0112/V0113 execution, no promotion/AC closure.
- [ ] CHK005 Executor/approver and single-signer residual risk are recorded.

## Hashes and Preflight

- [ ] CHK006 V0110 apply hash is `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a`.
- [ ] CHK007 V0111 apply hash is `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51`.
- [ ] CHK008 V0110 rollback hash is `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935`.
- [ ] CHK009 V0111 rollback hash is `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d`.
- [ ] CHK010 Preflight includes candidate checker, policy checker, backup, restore test, isolation proof, holdout access, and hash verification.
- [ ] CHK011 Any preflight failure stops before mutation and is recorded.

## Execution and Verification

- [ ] CHK012 Execution order is V0110 then V0111 only.
- [ ] CHK013 Tables/indexes and V0111 triggers are verified via `information_schema`.
- [ ] CHK014 UPDATE/DELETE immutability probes expect `SQLSTATE 23000`.
- [ ] CHK015 Manifest integrity check and read-back hash comparison are required.
- [ ] CHK016 Stop conditions match G3 and include escalation within 1 hour for P0/P1.

## Rollback

- [ ] CHK017 Rollback order is V0111 then V0110 using exact approved rollback hashes.
- [ ] CHK018 Rollback evidence includes trigger/reason, commands/logs, post-rollback schema/integrity state.
- [ ] CHK019 Rollback remains staging-only and does not expand scope.

## Holdout Evaluation

- [ ] CHK020 Holdout ID is `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`.
- [ ] CHK021 Policy is DEC-003 `AP-P0-001 v1.0.0` at `dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`.
- [ ] CHK022 Cost model/benchmark are `COST-MODEL-EQUITY-SCREENER-V1` and `BENCHMARK-SPX-MATCHED-V1`.
- [ ] CHK023 Holdout is read-only; no re-training/tuning/cross-validation/feature mutation.
- [ ] CHK024 Manifest ledger records DEC-002 holdout correlation.
- [ ] CHK025 Missing evaluation/cost scripts or pending DEC-002 hash are recorded blockers, not inferred success.

## Evidence and Non-Claims

- [ ] CHK026 Evidence bundle includes all preflight/apply/verification/evaluation/rollback artifacts.
- [ ] CHK027 Execution evidence record includes `promotion_claim=false`.
- [ ] CHK028 No production, promotion, AC closure, G2 closure, G6-G11 completion, or performance superiority claim is made.
- [ ] CHK029 Evidence outcome is one of `pass`, `fail`, or `blocked` and matches actual evidence.
- [ ] CHK030 Holdout evidence includes actual snapshot hash, integrity result, access log, 10 blocking-check results, gross/net artifacts, exposure-match report, provenance fields, and reproducibility evidence.
- [ ] CHK031 Invalid/missing holdout hash, NaN/null economics, or failed reproducibility marks evaluation blocked/failed rather than passed.
