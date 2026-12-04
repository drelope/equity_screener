# Phase 0 Research: G3 Staging Manifest-Ledger Execution

## Context

This feature operationalizes the already-approved G3 execution authorization. It introduces no new governance authority and makes no promotion claim. Research is limited to reconciling G3 v1.0.0, the gated packet, DEC-002/DEC-003/DEC-004, and the current repository state.

## Decision 1: G3 v1.0.0 is the sole execution authority

- **Decision**: Bind all execution scope to `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json`.
- **Rationale**: It is the approved record dated `2026-12-02T00:54:09Z` naming executor/approver, target, hashes, actions, restrictions, and stop conditions.
- **Alternatives rejected**: Treating the superseded G3 template or the older packet draft as authority; both are historical/runbook context only.

## Decision 2: Keep candidate migrations in `sql-candidates`

- **Decision**: Execute files in place from `docs/speckit-recovery/08-implementation-validation/sql-candidates/`.
- **Rationale**: G3 records exact hashes for those paths; moving files would change discoverability and invalidate the authorization record.
- **Alternatives rejected**: Copying into `sql/migrations/`; that would create a canonical migration path not authorized by G3.

## Decision 3: Staging-only fail-closed boundary

- **Decision**: Require proof of `environment_class=staging`, host `staging-postgres-db.internal`, and database `equity_screener_staging` before any apply.
- **Rationale**: G3 prohibits production/shared DB writes and production integration.
- **Alternatives rejected**: Inferring staging from credentials or naming alone; explicit recorded target proof is required.

## Decision 4: Exact-hash preflight is mandatory

- **Decision**: Recompute all four hashes and compare to G3 immediately before execution.
- **Rationale**: G3 stop condition #1 is hash mismatch; stale or modified candidates must not apply.
- **Current evidence**: Recomputed hashes match G3 (`V0110=4153…b1a5a`, `V0111=9714…be9a51`, rollbacks `89901…e2935`, `c7ee0…ff1d`).

## Decision 5: Manifest ledger verification includes append-only probes

- **Decision**: Verify tables/triggers and attempt UPDATE/DELETE probes expecting `SQLSTATE 23000`.
- **Rationale**: V0111 exists to enforce immutability; existence alone does not prove behavior.
- **Alternatives rejected**: Relying only on `information_schema` presence; behavioral evidence is required.

## Decision 6: Holdout evaluation is evidence generation, not promotion

- **Decision**: Evaluate `rule_scoring_v1` on `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` under DEC-003 `AP-P0-001 v1.0.0` and DEC-004 cost/benchmark model, with results marked non-promotion.
- **Rationale**: G3 authorizes evaluation evidence, while G11/promotion remain blocked.
- **Alternatives rejected**: Treating a passing evaluation as promotion or AC closure.

## Decision 7: Record actual DEC-002 freeze state; do not assume hash closure

- **Decision**: Preflight records the actual holdout snapshot hash/status. If the DEC-002 record still says `sha256:pending_initial_freeze_computation`, that is an execution blocker/evidence gap.
- **Rationale**: A pending hash cannot demonstrate holdout integrity.
- **Alternatives rejected**: Substituting a computed local hash for the approved record without authorization.

## Decision 8: Missing evaluation/cost scripts are blockers, not implicit scope

- **Decision**: Treat absent `scripts/evaluate_rule_scoring_v1.py` and `scripts/generate_cost_benchmark_evidence.py` as blockers for steps 3-4 of G3.
- **Rationale**: G3 names those commands; the repository currently lacks them. Creating them would be implementation beyond this spec unless separately tasked.
- **Alternatives rejected**: Running ad hoc evaluation commands and labeling them as G3 evidence.

## Decision 9: Rollback is part of the feature's evidence contract

- **Decision**: Record rollback readiness and, if needed, rollback execution using exact hashes in order V0111 then V0110.
- **Rationale**: G3 requires rollback hashes and stop conditions; failed verification must not leave ambiguous state.
- **Alternatives rejected**: Ad hoc manual DDL reversal outside the approved rollback files.

## Decision 10: No G2 closure inference

- **Decision**: Keep G2's conflicting policy/authorization state explicitly out of G3 execution evidence.
- **Rationale**: G3 records G1/G2 dependency as residual risk; resolving G2 requires separate evidence.
- **Alternatives rejected**: Using G3 execution or a policy template status to claim G2 approval.
