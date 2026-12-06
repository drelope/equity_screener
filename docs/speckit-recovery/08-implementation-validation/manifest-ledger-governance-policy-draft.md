# Manifest Ledger Governance Policy (Draft)

Status: **draft, role mapping approved as proposed, not fully approved or enforced.** This policy covers the V0110
ledger tables and V0111 append-only triggers. It does not grant roles, alter a
database, approve retention, or prove operational separation of duties.

Machine-readable template: `manifest-ledger-governance-policy-template.json`
Checker: `scripts/check_manifest_ledger_policy.py`
Tests: `tests/test_check_manifest_ledger_policy.py`

## Why This Exists

V0111 blocks `UPDATE`/`DELETE` for all normal sessions, but a trigger alone is not
governance: a superuser can disable it, grants can be too broad, and retention or
incident-response actions still need an approved path. DEC-002/DEC-003/DEC-005 and
M1 must define who may read/write, how long evidence is kept, and how a controlled
exception is handled.

## Role / Grant Invariants

| Role | Allowed | Explicitly forbidden |
|---|---|---|
| `manifest_writer` | `INSERT` on both ledger tables; `USAGE` on `audit.run_outputs_output_id_seq` | `UPDATE`, `DELETE`, `TRUNCATE` |
| `manifest_reader` | `SELECT` on both ledger tables | `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` |
| `ledger_auditor` | `SELECT` on both ledger tables + `public.schema_migrations` | `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` |
| `dba_admin` | owner operations, including controlled trigger disable | routine `UPDATE`/`DELETE` grants |
| `PUBLIC` | nothing | all privileges |

The checker enforces these invariants from the JSON policy. `drelope / project owner`
and DBA approved direct deployment role mapping on 2026-11-29T07:59:33Z: each policy
role maps to the identically named deployment role. The roles must be DBA-provisioned
as `NOLOGIN NOINHERIT` group roles. No role was created and no grant was applied.

## Retention

- Legal hold and purge approval/export/dual-control are mandatory.
- `minimum_days` is approved as proposed at `2555` by `drelope / project owner` on
  2026-11-29T08:18:33Z; see `../06-execution-prep/retention-policy-owner-decision-2026-11-29.md`.
- Purge is **export-then-drop**, not in-place mutation. Existing rows are evidence.
- No retention job, legal hold, or purge is implemented or authorized.

## Incident Response

Preferred remediation is an appended correction/incident record. Break-glass
deletion requires: incident ticket, dual control, export before mutation, trigger
re-enable, post-incident review, and retained evidence. The break-glass role must be
`dba_admin`, never an application writer/reader. The runbook is approved as proposed
in `../06-execution-prep/incident-response-owner-decision-2026-11-29.md`; see
`incident-response-runbook-draft-2026-11-29.md`. V0113 is approved as a proposed
governance-event candidate but remains unapplied. None of this is implemented as a
database role model or operational incident log yet.

## Recorded M1 decisions (2026-11-18)

M1 recorded DEC-002/003/005 outcomes with evidence due 2026-12-15; `drelope / project owner` approved the proposed outcomes on 2026-11-29T07:33:46Z. The following interim controls apply until evidence closes:

- Acceptance policy must be versioned and post-hoc changes invalidate earlier evidence.
- Frozen holdout ownership and access protocol must be named before promotion-grade evaluation.
- `rule_scoring_v1` remains the production default until explicit ML promotion approval.
- Purge, break-glass, and legal-hold actions remain export-then-drop with dual control and an appended event record.
- The retention minimum is approved as proposed at 2555 days; the legal-hold procedure remains pending, and no retention job is authorized.
- V0112 is approved as a proposed role/grant candidate and V0113 is approved as a proposed governance-events candidate; both remain unapplied until all policy gates are satisfied.

This section records governance disposition only. It is not retention implementation, role enforcement, or promotion approval.

## Approval Checklist

1. Recorded: policy roles map directly to identically named deployment roles; approval by `drelope / project owner` and DBA is in `../06-execution-prep/role-grant-policy-owner-decision-2026-11-29.md`.
2. Record M1, DEC-002, DEC-003, DEC-005 decisions in
   `../06-execution-prep/m1-decision-log-template.md` and
   `decision-unknown-tracker.md`.
3. Retention minimum approved as proposed; legal-hold procedure remains pending.
4. Incident runbook approved as proposed; Security/DBA implementation review remains pending.
5. Keep V0112/V0113 as candidates until the policy is fully approved; V0112/V0113 are approved as proposed but not applied.
6. Keep V0110/V0111 outside `sql/migrations/` until all gates are satisfied.

## Run the Checker

```bash
python3 scripts/check_manifest_ledger_policy.py
python3 scripts/check_manifest_ledger_policy.py --json
python3 scripts/check_manifest_ledger_policy.py --require-approved  # expected exit 1
```

`PASS` means the draft policy is structurally complete and its safety invariants hold.
It is **not** approval, enforcement, or operational evidence.

## Explicit Gaps

- V0112/V0113 candidate SQL exists and direct role mapping is approved as proposed; no candidate was applied.
- No retention job, legal-hold mechanism, purge procedure, or incident log table.
- No shared/production database test of role boundaries; isolated rehearsals only.
- G2 policy authorization completed 2026-12-03; the governance policy template is approved. Role/grant, retention, and incident implementation remain not applied.
