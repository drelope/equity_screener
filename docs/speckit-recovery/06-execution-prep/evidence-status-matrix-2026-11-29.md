# Evidence Status Matrix — 2026-11-29

| Field | Value |
|---|---|
| Record | Evidence Status Matrix |
| Schema | evidence_status_matrix/v1 |
| Template status | TEMPLATE_COMPLETE_PENDING_OWNER_EVIDENCE |
| Status | draft_not_sufficient |
| As of | 2026-11-29T00:00:00Z (update when evidence is reviewed) |
| Owner | drelope (PENDING_OWNER_CONFIRMATION) |
| Scope | DEC-002/003/004/005 closure and G2/G3 authorization records |

## Status Legend
- `PENDING_OWNER_EVIDENCE`: field/record not supplied with real evidence.
- `SUFFICIENT`: real evidence attached, validated, hash/path recorded.
- `INSUFFICIENT`: evidence present but missing required fields or failed validation.
- `NOT_AUTHORIZED`: record cannot grant execution/promotion/closure.

## Evidence Summary

| Record | File | Current status | Sufficient | Blocks | Owner input required |
|---|---|---:|---:|---|---|
| DEC-002 | `docs/speckit-recovery/06-execution-prep/dec-002-holdout-governance-record.md` | PENDING_OWNER_EVIDENCE | No | G1 | holdout id/hash/freeze/owner/storage/access/protocol/approver/risk |
| DEC-003 | `docs/speckit-recovery/06-execution-prep/dec-003-acceptance-policy-record.md` | PENDING_OWNER_EVIDENCE | No | G1 | policy id/version/effective/criteria/checks/change-control/hash/approver/risk |
| DEC-004 | `docs/speckit-recovery/06-execution-prep/dec-004-cost-benchmark-methodology-record.md` | PENDING_OWNER_EVIDENCE | No | G1 | cost/benchmark assumptions, gross/net definitions+evidence, approver/risk |
| DEC-005 | `docs/speckit-recovery/06-execution-prep/dec-005-promotion-decision-record.md` | SUFFICIENT | Yes | G1 (record only; G1 still blocked by DEC-002/003/004) | recorded: NO_PROMOTION, drelope, 2026-12-01T00:00:00Z, sha256=55276f6f5beb9949d0730a6515192378a0fa90c2ea6ce7858bb3c8b320191793 |
| G2 | `docs/speckit-recovery/08-implementation-validation/g2-approved-policy-authorization.json` | SUFFICIENT / approved 2026-12-01T00:00:00Z | Yes | None | policy file+SHA-256, signed approval, and `--require-approved` exit 0 recorded in `g2-policy-require-approved-check-2026-12-03.json` |
| G3 | `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json` | SUFFICIENT for narrow staging-only V0110/V0111 execution; template `g3-implementation-authorization-record.json` superseded | Yes (narrow scope) | G6-G11/production/promotion remain blocked | executor/approver/date/scope/target/hashes/stop conditions/risk recorded; G2 now approved; single-signer risk noted |

## Checklist by Record

### DEC-002
- [ ] holdout.id, snapshot_hash, freeze_date, owner, access_policy_ref
- [ ] storage_location, access authority/roles/revocation
- [ ] freeze/evaluation protocol, run_ledger_field, manifest_field
- [ ] approver name/role/date, residual_risk_disposition
- [ ] artifact path + SHA-256

### DEC-003
- [ ] acceptance_policy id/version/effective_date
- [ ] criteria, blocking_checks, diagnostics
- [ ] change_control_record, post_hoc_invalidation_rule
- [ ] approved policy file path + SHA-256
- [ ] approver name/role/date, residual_risk_disposition

### DEC-004
- [ ] cost_model id/version and all assumptions
- [ ] benchmark id/version/construction/exposure_match/comparison_metrics
- [ ] gross/net metrics definitions and evidence paths
- [ ] approver name/role/date, residual_risk_disposition

### DEC-005
- [x] explicit promotion_decision and promotion_owner
- [x] written_promotion_gate and evidence_package
- [x] production_default_confirmation
- [x] exceptions/compensating_controls (or explicit none)
- [x] approver name/role/date, residual_risk_disposition
- [x] recorded owner-confirmed 2026-12-01T00:00:00Z; no promotion authorized

### G2
- [x] approved governance policy file path + SHA-256
- [x] approving authority name/role/date
- [x] signed approval record path + SHA-256
- [x] require-approved check output artifact with exit 0
- [x] scope and residual_risk_disposition

### G3
- [x] action_id, packet_id, authorization timestamp, environment_class, sanitized target DSN
- [x] named executor, named approver, authorization date/scope
- [x] exact allowed commands and excluded actions
- [x] candidate and rollback hashes (match packet)
- [x] stop conditions, final disposition, residual-risk disposition
- [x] documentation-only waiver not used as execution authorization; single-signer risk acknowledged
- [!] Authorization is staging-only V0110/V0111; G6-G11, promotion, production integration, and AC closure are not resolved by this record

## Closure Rules
- A record is `SUFFICIENT` only when all required fields are populated with real evidence and validated.
- G1 cannot close until DEC-002/003/004/005 are sufficient.
- G2 is complete: approved policy, signed approval, and `--require-approved` exit 0 are recorded in `g2-approved-policy-authorization.json`.
- G3 narrow staging-only V0110/V0111 execution is recorded as approved in `g3-implementation-execution-authorization-v1.0.0.json`; G6-G11, promotion, production integration, and AC closure remain separate gates.
- No record here authorizes shared/production writes, promotion, release, tag, cutover, or AC closure.
