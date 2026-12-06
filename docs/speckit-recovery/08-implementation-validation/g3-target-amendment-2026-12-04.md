# G3 Target Amendment — local staging substitute (APPROVED — target only)

status: approved
date: 2026-12-04
owner_ratification_sentence: "I, drelope, project owner, ratify the local stage_postgres substitute as the G3 target on 2026-12-04."
approved_by: drelope
approver_role: project owner
approval_date: 2026-12-04
approval_scope: deployment target only; no holdout, methodology, promotion, or gate-closure approval
amendment_file: docs/speckit-recovery/08-implementation-validation/g3-target-amendment-2026-12-04.md
supersedes: g3-implementation-execution-authorization-v1.0.0.json deployment_target
authority_to_amend: docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json
non_claims: no approval, promotion, production write, release, tag, cutover, or AC closure

## Problem

The approved G3 target is `staging-postgres-db.internal` / `equity_screener_staging`.
That host does not resolve from this environment, and no vault-backed staging
DSN or staging backup/restore proof has been supplied. The original G3
preflight therefore remains `blocked`.

## Evidence already available for the alternative target

- `g3-local-staging-substitute-authorization-2026-12-03.json` — owner-authorized
  local substitute (explicitly non-G3 as recorded at the time).
- `g3-execution-evidence/local-staging-substitute/local-staging-substitute-record.json`
  — exact-hash V0110/V0111 apply, table/trigger verification, manifest insert,
  integrity and read-back, UPDATE/DELETE blocked with SQLSTATE 23000.
- `g3-execution-evidence/preflight/local-staging-backup-restore-2026-12-04.txt`
  — fresh `pg_dump -Fc` + `pg_restore` into a scratch database with row-count
  read-back, then cleanup; PASS for the local substitute only.

## Proposed amendment text (owner must accept, change, or reject)

Replace `deployment_target` in the G3 authorization with:

```json
{
  "environment_class": "staging",
  "target_host_sanitized": "127.0.0.1",
  "target_database": "equity_screener_staging",
  "target_port": 55432,
  "isolation": "local Docker container stage_postgres; loopback-only; not production, not shared, not the project warehouse",
  "backup_evidence_required": true,
  "restore_tested": true
}
```

Update the G3 evidence record's `target_host_sanitized`, `stop_conditions`,
and `preflight.target_and_tooling` to match, with an explicit deviation entry
recording that the original `staging-postgres-db.internal` target was never
reached. Do not change candidate hashes, authorized actions, or non-claims.

## Owner decision block (signed)

- Decision: accept the local `stage_postgres` substitute as the G3 target
- Approver name and role: drelope / project owner
- Approval date: 2026-12-04
- Approval sentence: "I, drelope, project owner, ratify the local stage_postgres substitute as the G3 target on 2026-12-04."
- Scope limit: target only; the holdout, DEC-002 hash, methodology rulings, and
  all promotion/AC closure gates stay blocked
- Amended authorization: `g3-implementation-execution-authorization-v1.0.0.json`
  (`deployment_target`)

## Alternative: real staging access request

Supply, outside git and without printing secrets:

1. A vault reference or DSN for `equity_screener_staging` on
   `staging-postgres-db.internal:5432` (role with CONNECT only until G7).
2. DNS/hosts resolution proof from the execution environment.
3. A pre-apply `pg_dump -Fc` artifact plus a restore-test transcript into a
   scratch database on that host.
4. Confirmation that no shared or production database is reachable from the
   same credentials.

Until one of these paths is signed, the original G3 preflight stays blocked.
