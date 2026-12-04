# V0110/V0111 Promotion Approval Package (Draft)

| Field | Value |
|---|---|
| Package ID | `V0110-V0111-PROMOTION-PACKAGE-2026-11-29` |
| Status | **prepared_not_approved** |
| Generated | 2026-11-29T09:42:14Z |
| Promotion claim | **No** |
| Promotion grade | **No** |
| Migration application | **not_applied** |
| Implementation authorized | **No** |
| Machine-readable package | `v0110-v0111-promotion-approval-package-draft-2026-11-29.json` |
| Gated implementation packet | `v0110-v0111-gated-implementation-authorization-packet-draft-2026-11-29.md` and `.json` (reconciled runbook; active G3: `g3-implementation-execution-authorization-v1.0.0.json`, staging-only V0110/V0111) |

This package prepares evidence and approval material for the V0110/V0111 promotion change. It does not approve, apply, copy to `sql/migrations/`, or make the candidates promotion-ready. The linked gated implementation packet defines the authorization gates, evidence envelope, stop conditions, and rollback boundaries and was reconciled on 2026-12-02T00:54:09Z to active G3 v1.0.0. G3 v1.0.0 authorizes staging-only V0110/V0111 execution only; production/shared DB writes, promotion, release, tag, cutover, AC closure, V0112/V0113, roles/grants, retention, incident controls, and production integration remain unauthorized by this package.

## Candidate Identification

| Version | Candidate | SHA-256 | Rollback | Rollback SHA-256 | Status |
|---|---|---|---|---|---|
| V0110 | `sql-candidates/V0110_rm04_run_manifest_ledger.sql` | `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a` | `sql-candidates/rollback/V0110_rollback.sql` | `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935` | candidate_not_applied |
| V0111 | `sql-candidates/V0111_rm04_manifest_immutability.sql` | `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51` | `sql-candidates/rollback/V0111_rollback.sql` | `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d` | candidate_not_applied |

V0110 creates `audit.run_manifests` and `audit.run_outputs`. V0111 depends on V0110 and creates append-only triggers that reject direct `UPDATE`/`DELETE` with SQLSTATE `23000`. V0110 rollback is destructive and requires manual `public.schema_migrations` cleanup; V0111 rollback drops only its trigger/function.

## Gate Status

| Gate | Status | Evidence or gap |
|---|---|---|
| M1 | Approved | `drelope`, 2026-11-27, SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa` |
| DEC-002 | Approved as proposed; evidence due | `drelope / project owner`, 2026-11-29T07:33:46Z; holdout/access protocol outcome approved; closure evidence due 2026-12-15 |
| DEC-003 | Approved as proposed; evidence due | `drelope / project owner`, 2026-11-29T07:33:46Z; policy versioning/post-hoc invalidation outcome approved; closure evidence due 2026-12-15 |
| DEC-004 | Approved as proposed, not implemented | `drelope` as DEC-004 Quant approver, 2026-11-29T09:10:20Z; gross/net, cost/cash, and exposure-matched benchmark outcome approved; assumptions, metrics, and closure evidence pending |
| DEC-005 | Approved as proposed; evidence due | `drelope / project owner`, 2026-11-29T07:33:46Z; `rule_scoring_v1` remains default until explicit promotion; evidence package pending |
| Role/grant policy | Approved policy; implementation not applied | `drelope / project owner` and DBA approved direct role mapping and V0112 candidate on 2026-11-29T07:59:33Z; G2 policy authorization completed 2026-12-03; no role or grant has been applied |
| Retention policy | Approved as proposed, not implemented | `drelope / project owner` approved `minimum_days=2555`, legal hold, and export-then-drop purge with approval and dual control on 2026-11-29T08:18:33Z; no retention job or purge is authorized |
| Incident response | Approved as proposed, not implemented | `drelope / project owner` approved the break-glass runbook and V0113 governance-event candidate on 2026-11-29T08:38:24Z; no incident log or operational procedure is implemented |
| Candidate isolation | Pass | `check_migration_candidates.py` reports candidates consistent and NOT approved/applied |

## Proposed Role/Grant Boundary

| Role | Proposed grants | Forbidden |
|---|---|---|
| `manifest_writer` | `INSERT` on both ledger tables; `USAGE` on `audit.run_outputs_output_id_seq` | `UPDATE`, `DELETE`, `TRUNCATE` |
| `manifest_reader` | `SELECT` on both ledger tables | `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` |
| `ledger_auditor` | `SELECT` on both ledger tables and `public.schema_migrations` | `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` |
| `dba_admin` | Owner operations, including controlled trigger disable | routine `UPDATE`/`DELETE` grants |
| `PUBLIC` | None | All privileges |

Deployment roles map directly to `manifest_writer`, `manifest_reader`, `ledger_auditor`, and `dba_admin`; approval by `drelope / project owner` and DBA is recorded in `../06-execution-prep/role-grant-policy-owner-decision-2026-11-29.md`. V0112 and V0113 are approved as proposed; neither was applied.

## Retention and Incident Controls

- Retention minimum is approved as proposed at 2555 days. Legal hold, export-before-purge, approval, and dual control are mandatory controls; none is implemented.
- Purge mode is `approved_export_then_drop`. No retention job or purge execution is authorized.
- Preferred remediation is an appended correction/incident record.
- Break-glass deletion requires incident ticket, dual control, export before mutation, trigger re-enable, post-incident review, and retained evidence.
- Break-glass role must be `dba_admin`, never an application writer or reader.
- The runbook is approved as proposed in `incident-response-runbook-draft-2026-11-29.md`; V0113 is approved as proposed but unapplied.
- No incident log table or operational response is implemented.

## Migration Checklist

1. Confirm M1 and DEC-002/003/005 decision records are named, dated, and linked; confirm DEC-002/003/005 closure evidence is complete before any promotion request.
2. Re-run `python3 scripts/check_migration_candidates.py` and verify candidate hashes match this package.
3. Re-run `python3 scripts/check_manifest_ledger_policy.py --require-approved` only after policy approval; current expected result is exit 1.
4. Rehearse V0110 then V0111 apply, verify object creation, and rollback on a disposable database with no shared/production writes.
5. Verify rollback paths and hashes before promotion; V0110 rollback is destructive and requires manual ledger cleanup.
6. Confirm the approved direct role mapping and V0112 candidate remain not applied before any promotion request.
7. Confirm the approved retention minimum, legal-hold decision, and export-then-drop purge controls remain unimplemented before any promotion request.
8. Confirm the approved incident runbook and V0113 candidate remain not implemented/applied before any promotion request.
9. Confirm recorded sign-offs and any required independent separation evidence below.
10. Only after all gates pass, copy candidates into `sql/migrations/` under a separately authorized promotion change. This package does not do so.
11. After promotion, verify migration ledger rows, trigger behavior, role boundaries, and read-only integrity checks.
12. Do not claim AC-P0-07/AC-P0-08 closure without final named AC review.
13. Before any execution, complete the gate matrix in `v0110-v0111-gated-implementation-authorization-packet-draft-2026-11-29.md`; no gate may be inferred from self-attestation, the documentation waiver, isolated rehearsal evidence, or CI success alone.

## Residual Risk Register

| Risk | Boundary |
|---|---|
| Superusers can disable V0111 triggers | Role and incident controls are not implemented |
| Direct role mapping, V0112, and V0113 approved as proposed but not applied | No role, grant, or governance-event log was created |
| Retention minimum and controls approved as proposed | No retention job, legal-hold mechanism, or purge procedure is implemented |
| Break-glass runbook and V0113 approved as proposed | No incident log or operational response implemented |
| DEC-002/003/005 decisions approved as proposed; closure evidence pending | M1 and decision outcomes alone are insufficient for promotion |
| All named sign-offs self-declared by drelope across independent-looking roles | Owner waiver records acceptance for documentation only; independent separation of duties is not evidenced |
| DEC-004 outcome approved as proposed | Numeric cost assumptions, benchmark construction, gross/net metrics, and closure evidence remain pending |
| Production integration out of scope | Real provider/MCP and production API/pipeline wiring remain separate gates |
| V0110 rollback destructive | Requires manual `schema_migrations` cleanup and evidence retention |

## Named Sign-off Requests

| Role | Name | Date | Decision | Scope |
|---|---|---|---|---|
| DBA | drelope | 2026-11-29T09:10:20Z | Signed with multi-role limitation | Object ownership, grants rehearsal, rollback safety, trigger bypass control |
| Platform/DevOps | drelope | 2026-11-29T09:10:20Z | Signed with multi-role limitation | Migration sequencing, deployment window, monitoring, backup/restore readiness |
| Security | drelope | 2026-11-29T09:10:20Z | Signed with multi-role limitation | Role separation, PUBLIC privileges, break-glass control, audit evidence |
| Governance/Quant | drelope | 2026-11-29T09:10:20Z | Signed with multi-role limitation | DEC-002/003/005 closure evidence, retention period, legal hold, promotion evidence boundary |
| Project owner / final AC | drelope | 2026-11-29T09:10:20Z | Signed with multi-role limitation | Final AC review sign-off; no AC-P0-07/AC-P0-08 closure while evidence gates remain open |
| DEC-004 Quant approver | drelope | 2026-11-29T09:10:20Z | Approved as proposed, not implemented | Gross/net, costs, cash treatment, and exposure-matched benchmark outcome |

All six capacities were explicitly self-declared by `drelope`; this is recorded as a multi-role sign-off, not as independent separation of duties. `drelope / project owner` accepted the documentation limitation through a formal waiver at `2026-11-29T09:42:14Z`; see `single-signer-separation-waiver-owner-decision-2026-11-29.md`. The waiver does not create independent review, implementation evidence, closure evidence, or promotion readiness.

## Non-Claims

- This package is prepared only; it is not approval, enforcement, or promotion readiness.
- No candidate migration was copied to `sql/migrations/` or applied to any shared/production database.
- No role, grant, retention job, legal hold, or incident log was created.
- No DEC-002/003/004/005 closure evidence was fabricated beyond recorded outcome approvals.
- Self-declared multi-role sign-off and owner waiver do not claim independent review, separation of duties, implementation, closure evidence, or promotion readiness.
- The gated implementation packet was reconciled as a staging-only V0110/V0111 runbook under G3 v1.0.0; it does not authorize promotion, a shared/production write, provider credential use, MCP transport, or AC closure.
- No AC-P0-07 or AC-P0-08 closure, release, tag, cutover, or performance claim is made.
