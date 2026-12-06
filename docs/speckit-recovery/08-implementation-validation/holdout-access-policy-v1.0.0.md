# Holdout Access Policy v1.0.0 (APPROVED)

status: approved
approval_sentence: "I, drelope, project owner, approve holdout-access-policy-v1.0.0.md as recorded on 2026-12-04."
approver: drelope
approver_role: project owner
approval_date: 2026-12-04
version: 1.0.0
derived_from: docs/speckit-recovery/08-implementation-validation/dec-002-holdout-freeze-record-v1.0.0.json
effective_date: 2026-12-02
holdout_id: HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02

This policy was mechanically transcribed from the approved DEC-002
access-control and freeze/evaluation protocol fields and is now approved by the
project owner as recorded above. It grants no database access by itself; role
provisioning remains a separate G7 action. Recording the signed artifact path
and SHA-256 in DEC-002 is an owner action under gap register A3.

## Authorized roles

| Role | Permissions | Max users | MFA |
|---|---|---:|---|
| data-steward | create, read, verify-integrity, freeze, audit | 2 | required |
| model-validator | read, evaluate-against-frozen-policy | 5 | required |
| audit-reviewer | read-only, evidence-review | 10 | not required |

Access authority: drelope (project owner / data governance authority).

## Revocation and incident handling

| Trigger | Action | RTO (minutes) | Responsible party |
|---|---|---:|---|
| data loss or corruption | Immediate archive + restore from backup | 120 | drelope |
| unauthorized access | Revoke role + refreeze with new SHA-256 hash | 60 | drelope |
| policy conflict | Archive and declare invalidated per DEC-003 post-hoc rule | 1440 | drelope |

## Frozen-data constraints

- Files are read-only (0444) and the directory is non-writable.
- No modifications, feature engineering, transformations, or cross-validation.
- Evaluation is restricted to DEC-003 (AP-P0-001 v1.0.0), with every run
  correlated to the DEC-002 holdout id in the manifest ledger.
- Any post-hoc change to DEC-003 invalidates the holdout evidence.

## Non-claims

This approval covers the access policy only. No holdout freeze, G3 execution,
DEC closure, role provisioning, promotion, release, tag, cutover, or AC closure
is created by it.
