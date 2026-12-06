# DEC-002 Holdout Governance Record

> Superseded by approved JSON record: `../08-implementation-validation/dec-002-holdout-freeze-record-v1.0.0.json` (status approved, 2026-12-02). This markdown template is retained for field reference only and is non-normative.

| Field | Value |
|---|---|
| Record | DEC-002 Holdout Governance Record |
| Schema | dec_002_holdout_governance/v1 |
| Template status | TEMPLATE_COMPLETE_PENDING_OWNER_EVIDENCE |
| Status | draft_not_approved |
| Evidence sufficient | No |
| Authorization granted | No |
| Packet linkage | V0110-V0111-GATED-IMPLEMENTATION-PACKET-2026-11-29 (G1) |

## Required Closure Fields

| Field | Value | Required for sufficiency |
|---|---|---|
| decision_id | DEC-002 | Yes |
| decision_date_utc | PENDING_OWNER_INPUT | Yes |
| approver_name | PENDING_OWNER_INPUT | Yes |
| approver_role | PENDING_OWNER_INPUT | Yes |
| holdout.id | PENDING_OWNER_INPUT | Yes |
| holdout.snapshot_hash | PENDING_OWNER_INPUT | Yes |
| holdout.freeze_date | PENDING_OWNER_INPUT | Yes |
| holdout.owner | PENDING_OWNER_INPUT | Yes |
| holdout.storage_location | PENDING_OWNER_INPUT | Yes |
| holdout.access_policy_ref | PENDING_OWNER_INPUT | Yes |
| holdout.access_authority | PENDING_OWNER_INPUT | Yes |
| holdout.authorized_roles | PENDING_OWNER_INPUT | Yes |
| holdout.revocation_process | PENDING_OWNER_INPUT | Yes |
| freeze_protocol | PENDING_OWNER_INPUT | Yes |
| evaluation_protocol | PENDING_OWNER_INPUT | Yes |
| run_ledger_field | PENDING_OWNER_INPUT | Yes |
| manifest_field | PENDING_OWNER_INPUT | Yes |
| artifact_path | PENDING_OWNER_INPUT | Yes |
| artifact_sha256 | PENDING_OWNER_INPUT | Yes |
| residual_risk_disposition | PENDING_OWNER_INPUT | Yes |

## Validation Checklist
- [ ] Real named holdout owner, storage, and access policy evidence attached.
- [ ] `holdout.id`, `snapshot_hash`, `freeze_date`, `owner`, `access_policy_ref` populated.
- [ ] Freeze/evaluation protocol and run-ledger/manifest fields populated.
- [ ] Approver name/role/date and residual-risk disposition populated.
- [ ] Artifact path/SHA-256 recorded and verifiable.

## Prohibited Claims
- Do not mark closure complete until all required fields are populated with real evidence.
- Do not claim promotion readiness, AC closure, or execution authorization.
