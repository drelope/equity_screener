# Role/Grant Policy Owner Decision Record

| Field | Value |
|---|---|
| Record ID | `ROLE-GRANT-POLICY-OWNER-DECISION-2026-11-29` |
| Status | **approved_as_proposed_not_applied** |
| Approver / authority | `drelope / project owner` and DBA |
| Decision date | 2026-11-29T07:59:33Z |
| Scope | Logical role model, direct deployment role mapping, and candidate-readiness approval |
| Policy status effect | None; `manifest-ledger-governance-policy-template.json` remains `draft_not_approved` |
| Promotion claim | **No** |

This record approves the proposed four-role model and maps each policy role directly to the same deployment role name. It does not provision PostgreSQL roles, apply grants, promote candidates, approve retention, approve incident implementation, or mark the ledger governance policy fully approved.

## Approved Deployment Role Mapping

| Policy role | Deployment role | Required role shape | Privilege boundary |
|---|---|---|---|
| `manifest_writer` | `manifest_writer` | DBA-provisioned `NOLOGIN NOINHERIT` group role | `INSERT` on `audit.run_manifests` and `audit.run_outputs`; `USAGE` on `audit.run_outputs_output_id_seq`; no `UPDATE`, `DELETE`, or `TRUNCATE` |
| `manifest_reader` | `manifest_reader` | DBA-provisioned `NOLOGIN NOINHERIT` group role | `SELECT` on both ledger tables; no write privileges |
| `ledger_auditor` | `ledger_auditor` | DBA-provisioned `NOLOGIN NOINHERIT` group role | `SELECT` on both ledger tables and `public.schema_migrations`; no write privileges |
| `dba_admin` | `dba_admin` | DBA-controlled owner role | Owner operations including controlled trigger disable; no routine `UPDATE` or `DELETE` grants |

`PUBLIC` receives no privileges on the ledger tables or sequence.

## Approved Candidate Boundary

- `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0112_rm04_ledger_role_grants.sql` is approved as a proposed role/grant candidate, not applied.
- `docs/speckit-recovery/08-implementation-validation/sql-candidates/V0113_rm04_ledger_governance_events.sql` remains a prepared governance-events candidate, not applied.
- Candidate SHA-256 values remain `5d7ca4dfb544009580ae15cca9e1b2f8abfa6a68884ba313051bab55798b6956` for V0112 and `f9b26f525da884988efe2496d77e09fe23d7d1b19772af6da9afb888b18fd196` for V0113.
- No candidate was copied to `sql/migrations`.
- No PostgreSQL role was created and no grant or revoke statement was executed.

## Gate Conditions

- `manifest-ledger-governance-policy-template.json` remains `draft_not_approved` until incident implementation and full approval evidence are complete; the retention minimum was approved as proposed on 2026-11-29T08:18:33Z.
- `python3 scripts/check_manifest_ledger_policy.py --require-approved` must still exit `1`.
- `python3 scripts/check_evidence_closeout.py --require-promotion-grade` must still fail by design.
- Legal-hold procedure, incident implementation, role separation implementation, separately authorized migration promotion, and final AC closure remain pending; multi-role sign-offs were self-declared by `drelope` on 2026-11-29T09:10:20Z, the owner waiver was recorded at 2026-11-29T09:42:14Z for documentation only, and retention minimum is approved as proposed but not implemented.
- No shared/production database write, release, tag, cutover, or performance claim is authorized by this record.
