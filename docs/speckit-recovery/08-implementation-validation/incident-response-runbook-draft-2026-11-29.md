# Break-Glass Incident Response Runbook

| Field | Value |
|---|---|
| Record ID | `INCIDENT-RUNBOOK-2026-11-29` |
| Status | **approved_as_proposed_not_implemented** |
| Approver / authority | `drelope / project owner` |
| Decision date | 2026-11-29T08:38:24Z |
| Scope | Append-only manifest ledger incident handling |
| Candidate log | `08-implementation-validation/sql-candidates/V0113_rm04_ledger_governance_events.sql` |
| Promotion claim | **No** |

This runbook approves the proposed response path for the V0110/V0111 append-only manifest ledger. It is a decision record only: no incident table, database role, trigger bypass, export job, legal hold, purge, or production write is implemented by this document.

## Roles And Separation

- `dba_admin` is the only approved break-glass executor.
- `manifest_writer` and `manifest_reader` are never break-glass roles.
- Every break-glass action requires a named executor and a separate named approver; the approver must not be the executor.
- Routine `UPDATE` and `DELETE` remain forbidden. Break-glass is limited to the minimum scoped operation needed to restore correctness.

## Trigger Conditions

Open an incident when an append-only ledger row is demonstrably incorrect, a legal hold or export obligation is at risk, or an approved correction cannot be represented by appending a compensating record. Use appended correction/incident records first; deletion or trigger disable is a last resort.

## Approved Response Path

1. Open an incident ticket with incident ID, run ID, affected table/row, reason, executor, approver, and proposed operation.
2. Export the current row set, trigger definitions, relevant hashes, and ticket reference before any mutation. Record the export reference and retain evidence for at least 2555 days.
3. Append an `incident_opened` governance event through the V0113 candidate when it is applied. Do not mutate history as the first response.
4. If trigger disable or deletion is unavoidable, require dual control: named `dba_admin` executor, separate named approver, `dual_control=true`, and approver distinct from actor.
5. Disable only the minimum required trigger, perform only the ticketed operation, then re-enable and verify the trigger in the same controlled session.
6. Append `break_glass_used`, `export_completed`, and `incident_closed` events with incident ticket, export reference, executor, approver, and post-review reference.
7. Complete post-incident review before closure; record whether appended correction was sufficient and whether any control needs change.

## Explicit Boundaries

- V0113 remains `approved_as_proposed_not_applied`; no table, trigger, or grant was created by this approval.
- No candidate was copied to `sql/migrations/`, and no migration was applied.
- No incident, legal hold, purge, export job, or production database write is authorized by this record.
- G2 policy authorization completed 2026-12-03; `manifest-ledger-governance-policy-template.json` is approved. Incident-response implementation remains not applied.
- `check_manifest_ledger_policy.py --require-approved` passes; `check_evidence_closeout.py --require-promotion-grade` must still fail closed.
