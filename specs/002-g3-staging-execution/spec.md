# Feature Specification: G3 Staging Manifest-Ledger Execution

**Feature Branch**: `002-g3-staging-execution`  
**Created**: 2026-12-02  
**Status**: Draft (specification only; no execution authorized by this document). Execution attempt on 2026-12-03T06:08:44Z was blocked at preflight; see `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/g3-execution-evidence-record.json`.  
**Input**: User description: "Create a focused Spec Kit feature for G3. Include exact authorized scope, migration hashes, staging-only boundary, preflight checks, stop conditions rollback, and the evidence required to demonstrate successful execution and holdout evaluation."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Execute approved staging migrations safely (Priority: P1)

As the named executor/approver, I need an exact, fail-closed execution contract for G3 so I can apply only the authorized V0110/V0111 migrations to the approved staging target without scope drift.

**Why this priority**: G3 is the narrow execution gate; incorrect scope or hash drift can mutate the wrong environment or invalidate auditability.

**Independent Test**: Dry-run/preflight review against `g3-implementation-execution-authorization-v1.0.0.json` confirms exact hashes, staging target, authorized actions, restricted actions, and stop conditions before any SQL is applied.

**Acceptance Scenarios**:

1. **Given** G3 v1.0.0 is approved and candidate/rollback SHA-256 hashes match, **When** preflight checks pass on staging target `equity_screener_staging@staging-postgres-db.internal`, **Then** only V0110 then V0111 are eligible for execution.
2. **Given** any hash, target, backup, isolation, or policy preflight check fails, **When** execution is attempted, **Then** execution stops before mutation and the failure is recorded as evidence.

---

### User Story 2 - Prove execution and immutability evidence (Priority: P1)

As a governance reviewer, I need auditable evidence that V0110/V0111 were applied as authorized, verified, and remain append-only so G6-G11 can evaluate downstream gates without inferring success.

**Why this priority**: The manifest ledger is evidence infrastructure; unverified or mutable writes undermine promotion and acceptance decisions.

**Independent Test**: After a staging rehearsal/execution, evidence bundle includes command logs, hash verification, schema/trigger verification, update/delete probe results (`SQLSTATE 23000` expected), integrity check output, and manifest read-back.

**Acceptance Scenarios**:

1. **Given** V0110/V0111 apply completes, **When** verification runs, **Then** required tables/triggers exist and ordinary UPDATE/DELETE probes on protected ledger tables are rejected.
2. **Given** verification or read-back fails, **When** stop conditions are evaluated, **Then** rollback/remediation path is invoked and no success claim is recorded.

---

### User Story 3 - Evaluate frozen holdout under approved policy (Priority: P2)

As a model validator, I need holdout evaluation evidence tied to DEC-002 and DEC-003 so rule_scoring_v1 performance can be reviewed without contaminating the frozen holdout or claiming promotion.

**Why this priority**: G3 authorizes evaluation evidence generation, but promotion/acceptance remain separately gated.

**Independent Test**: Evaluation run references `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`, DEC-003 policy `dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`, and records outputs/manifests with DEC-002 holdout correlation.

**Acceptance Scenarios**:

1. **Given** the frozen holdout is accessible and integrity-checked, **When** evaluation runs, **Then** results are recorded with holdout/policy/cost-benchmark references and no holdout mutation occurs.
2. **Given** DEC-003 criteria fail or evidence is incomplete, **When** results are packaged, **Then** the package is marked non-promotion and downstream gates remain blocked.

### Edge Cases

- Candidate SQL file content differs from authorized SHA-256 after approval but before execution.
- Staging DSN resolves to a shared/production-like target or environment class cannot be proven staging.
- Backup exists but restore test evidence is missing/stale.
- V0110 applies but V0111 fails; partial state requires controlled rollback decision.
- Append-only trigger probe does not raise expected SQLSTATE 23000.
- DEC-002 holdout snapshot hash is still pending freeze computation; evaluation cannot claim frozen-hash closure.
- DEC-004 cost/benchmark evidence scripts/outputs are absent or produce NaN/null/partial metrics.
- Manifest read-back hash differs from stored manifest hash.
- Any P0/P1 incident occurs; execution must escalate within 1 hour and stop.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 (Authority)**: Execution MUST be governed only by `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json` (`status=approved`, `decision_date_utc=2026-12-02T00:54:09Z`, executor=`drelope`, approver=`drelope`).
- **FR-002 (Staging-only boundary)**: Execution MUST target only `environment_class=staging`, `target_host_sanitized=staging-postgres-db.internal`, `target_database=equity_screener_staging`. Production/shared DB writes, production API integration, and non-staging targets are prohibited.
- **FR-003 (Authorized scope)**: Only V0110 and V0111 are authorized. Authorized actions are limited to: apply V0110/V0111 on staging; deploy rule_scoring_v1 manifest-ledger tables/triggers; evaluate rule_scoring_v1 on frozen holdout DEC-002; generate performance evidence per DEC-004; record evaluation results with DEC-002 holdout correlation; perform isolated rehearsal and verify on staging before any production consideration.
- **FR-004 (Restricted scope)**: The following are explicitly NOT authorized by this feature/G3: production DB writes; G7 roles/grants; G8 retention/legal hold; G9 incident controls activation; G10 production integration; G11 acceptance closure; promotion claim/authorization; bypass of fail-closed gates; V0112/V0113 application as execution scope.
- **FR-005 (Exact migration hashes)**: Preflight MUST verify SHA-256 hashes before any apply:

  | Version | File | SHA-256 | Purpose |
  |---|---|---|---|
  | V0110 | `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0110_rm04_run_manifest_ledger.sql` | `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a` | Create run_manifest and manifest_outputs tables |
  | V0111 | `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0111_rm04_manifest_immutability.sql` | `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51` | Create append-only triggers for manifest ledger immutability |
  | V0110 rollback | `docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0110_rollback.sql` | `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935` | Rollback V0110 |
  | V0111 rollback | `docs/speckit-recovery/08-implementation-validation/sql-candidates/rollback/V0111_rollback.sql` | `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d` | Rollback V0111 |

- **FR-006 (Preflight checks)**: Before apply, executor MUST complete and record: `python3 scripts/check_migration_candidates.py`; `python3 scripts/check_manifest_ledger_policy.py`; verify staging backup exists; confirm restore capability tested; confirm DEC-002 holdout accessible (`HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`); confirm isolated staging environment/no shared-production connection; verify exact candidate/rollback hashes.
- **FR-007 (Execution order)**: Authorized execution order is V0110 then V0111. Post-apply verification MUST confirm tables/indexes/triggers and run append-only probe expecting SQLSTATE 23000 on UPDATE/DELETE.
- **FR-008 (Stop conditions)**: Execution MUST stop and escalate on: hash mismatch; non-staging/shared/production target; backup/restore not verified; V0110/V0111 apply non-zero/SQL error; append-only probe fails (mutation succeeds); holdout inaccessible or DEC-002 hash mismatch; DEC-003 criteria failure; cost/benchmark evidence missing/NaN/null; manifest read-back hash mismatch; any P0/P1 incident (escalate within 1 hour).
- **FR-009 (Rollback)**: Rollback order is V0111 then V0110 using exact authorized rollback hashes on staging only. Rollback evidence MUST include reason, commands/logs, post-rollback schema state, and integrity/read-back results. Rollback does not authorize production action or scope expansion.
- **FR-010 (Holdout evaluation boundary)**: Evaluation MUST use frozen holdout `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` and DEC-003 policy `AP-P0-001 v1.0.0` artifact `docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`. Holdout is read-only; no re-training/tuning/cross-validation/feature mutation. Any post-hoc policy change invalidates evaluation per DEC-003.
- **FR-011 (Evidence package)**: Successful execution evidence MUST include: preflight outputs; hash verification record; apply logs; schema/trigger verification; append-only probe output; integrity check output; holdout evaluation manifest with DEC-002 correlation; cost/benchmark evidence paths; manifest read-back JSON; rollback plan readiness; deviations/incidents. Package MUST be marked non-promotion.
- **FR-012 (Non-claims)**: This feature/spec/evidence MUST NOT claim production readiness, promotion, AC closure, G6-G11 completion, G2 resolution, or performance superiority beyond recorded DEC-003/DEC-004 evidence.

### Execution And Holdout Evidence Matrix

| Evidence group | Required artifacts |
|---|---|
| Authorization/preflight | G3 authority read-back; four SHA-256 outputs; candidate checker output; policy checker output; staging backup reference; restore-test evidence; staging isolation proof; DEC-002 holdout access/integrity result |
| Apply | V0110/V0111 commands, timestamps, stdout/stderr, exit codes; no other migrations |
| Schema/immutability | `information_schema` table/column/index output; `information_schema.triggers` output; UPDATE and DELETE probe output with expected `SQLSTATE 23000` |
| Ledger integrity | `check_manifest_ledger_integrity.py` output; `show_run_ledger.py` JSON read-back; stored-vs-readback manifest hash match |
| Holdout identity | `holdout.id=HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`; actual snapshot hash; freeze date/owner/access policy ref; integrity-check result; access log reference |
| Policy/evaluation | DEC-003 `AP-P0-001 v1.0.0` artifact path/hash; criteria pass/fail; 10 blocking-check results; diagnostics; post-hoc invalidation status; evaluation command/output; run_id |
| Economics | DEC-004 cost model/benchmark IDs; gross and net return artifacts; exposure-match report; reject NaN/null/partial outputs |
| Provenance | Code SHA/dirty flag; data snapshot/version; feature/model versions; config hash; dependency lock refs; run manifest and DEC-002 `holdout_id` correlation |
| Reproducibility | Two clean/evaluation executions with equivalent results, or recorded deterministic-equivalent evidence and approved tolerance |
| Deviations/rollback | Stop-condition record if any; rollback readiness or execution logs; post-rollback schema/integrity state; incident/escalation record |
| Non-claims | Evidence record marked `promotion_claim=false`; G6-G11/promotion/production/AC closure explicitly out of scope |

### Key Entities *(include if feature involves data)*

- **G3 Execution Authorization**: Approved decision record binding scope, hashes, target, executor/approver, risks, stop conditions.
- **Migration Candidate**: Versioned SQL artifact with exact SHA-256 and rollback counterpart.
- **Staging Target**: Isolated staging Postgres environment; only authorized mutation boundary.
- **Manifest Ledger Tables**: `run_manifest`, `manifest_outputs` created by V0110; protected by V0111 append-only triggers.
- **Execution Evidence Bundle**: Logs/artifacts proving preflight, apply, verification, evaluation, and rollback readiness.
- **Frozen Holdout Evaluation**: Read-only DEC-002 dataset evaluation under DEC-003 policy, correlated in manifest ledger.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of authorized candidate/rollback files match recorded SHA-256 before execution.
- **SC-002**: V0110/V0111 apply and verification complete on staging only with zero unauthorized targets/actions.
- **SC-003**: Append-only probes for protected tables fail with expected SQLSTATE 23000 and integrity check passes.
- **SC-004**: Evaluation evidence references DEC-002 holdout ID and DEC-003 policy ID; results are stored with manifest correlation and no promotion claim.
- **SC-005**: Evidence bundle contains all FR-011 artifacts and explicitly records G6-G11/promotion/production as out of scope.

## Assumptions

- G3 v1.0.0 remains the active approved authority; any change requires new authorization record.
- Staging backup/restore evidence is available before execution; this spec does not fabricate it.
- DEC-002 holdout freeze record exists, but snapshot hash/evidence fields may still be pending; execution evidence must record actual state, not assume closure.
- DEC-004 cost/benchmark scripts named in G3 may be implemented outside this spec; if absent, execution is blocked at evidence-generation/stop-condition.
- Single-signer executor/approver is an accepted residual risk in G3; no additional separation is claimed.

## Dependencies

- `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json`
- `docs/speckit-recovery/08-implementation-validation/dec-002-holdout-freeze-record-v1.0.0.json`
- `docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`
- `docs/speckit-recovery/08-implementation-validation/dec-004-cost-benchmark-methodology-v1.0.0.json`
- `docs/speckit-recovery/08-implementation-validation/v0110-v0111-gated-implementation-authorization-packet-draft-2026-11-29.md`
- Existing check scripts: `check_migration_candidates.py`, `check_manifest_ledger_policy.py`, `check_manifest_ledger_integrity.py`, `show_run_ledger.py`

## Out of Scope

- Production deployment, promotion, release/tag/cutover, AC closure.
- V0112/V0113 application, roles/grants, retention/legal hold, incident controls activation.
- G2/G6-G11 closure.
- Creating or modifying holdout data, acceptance policy semantics, or cost model values.
