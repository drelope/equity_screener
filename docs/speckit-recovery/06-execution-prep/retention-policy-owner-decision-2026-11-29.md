# Retention Policy Owner Decision Record

| Field | Value |
|---|---|
| Record ID | `RETENTION-POLICY-OWNER-DECISION-2026-11-29` |
| Status | **approved_as_proposed_not_implemented** |
| Approver / authority | `drelope / project owner` |
| Decision date | 2026-11-29T08:18:33Z |
| Scope | Retention minimum and purge/legal-hold control approval |
| Policy status effect | None; `manifest-ledger-governance-policy-template.json` remains `draft_not_approved` |
| Promotion claim | **No** |

This record approves the proposed retention minimum and associated controls. It does not implement a retention job, apply a legal hold, authorize a purge, create an incident log, approve the full governance policy, or permit migration promotion.

## Approved Retention Controls

| Field | Approved value |
|---|---|
| `retention.minimum_days` | `2555` |
| `legal_hold` | `true` |
| `purge_requires_approval` | `true` |
| `purge_requires_export` | `true` |
| `purge_requires_dual_control` | `true` |
| `purge_mode` | `approved_export_then_drop` |
| `retention_job_authorized` | `false` |

Existing ledger rows remain evidence. Any future purge must be preceded by approval, export, and dual control, and must use export-then-drop rather than in-place mutation. No purge has been authorized or executed by this record.

## Gate Conditions

- `manifest-ledger-governance-policy-template.json` remains `draft_not_approved` until incident implementation and full approval evidence are complete.
- `python3 scripts/check_manifest_ledger_policy.py --require-approved` must still exit `1`.
- `python3 scripts/check_evidence_closeout.py --require-promotion-grade` must still fail by design.
- Legal-hold procedure, incident implementation, role separation implementation, separately authorized migration promotion, and final AC closure remain pending; multi-role sign-offs were self-declared by `drelope` on 2026-11-29T09:10:20Z and the owner waiver was recorded at 2026-11-29T09:42:14Z for documentation only.
- No shared/production database write, role/grant application, release, tag, cutover, or performance claim is authorized by this record.
