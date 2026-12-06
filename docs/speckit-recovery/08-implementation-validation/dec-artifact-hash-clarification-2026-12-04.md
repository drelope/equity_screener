# DEC Artifact Hash Clarification (RESOLVED — owner-directed re-point)

status: resolved_by_owner
resolution_ref: docs/speckit-recovery/08-implementation-validation/dec-artifact-hash-amendment-2026-12-04.md
approval_sentence: "I, drelope, project owner, direct re-pointing artifact_sha256 to the signed access policy and generated cost package."
date: 2026-12-04
scope: gap register A3 (`artifact_sha256` in DEC-002 and DEC-004)

## Observed contradiction

| Record | `artifact_sha256` recorded in record | SHA-256 of the file holding the record | Equal |
|---|---|---|---|
| DEC-002 | `3732dc727bf31f924f4c406d9a9bb004a047dd662ccff4d21094df732d9481af` | `2e3cff3586a70253dcbdf9cc38b0eba8a0c3230689da037fadee7f12be6e852f` | no |
| DEC-004 | `41d30253c5d02fdf80e478b1f3e0912e86643cd1d46e5a4f406e38b866814949` | `bab05095b5dc3d1be8dfb67b6dcd1c929634a6af564e8bd8eb70e887f1bc20d8` | no |

A file cannot contain its own SHA-256. The recorded values therefore cannot be
verified as self-hashes; no decision record was edited to make a check pass.

## Candidate target artifacts and current hashes

| Artifact | Current SHA-256 | State |
|---|---|---|
| `holdout-access-policy-v1.0.0.md` | `08fd3d6e94561c2c14d1da9e80947d65def0fde022060464fb14500e1d018887` | approved 2026-12-04; sign-off record `holdout-access-policy-signoff-2026-12-04.md` |
| `cost-benchmark-evidence-package-v1.0.0.md` | `6c02446f59785d57b527e8a2a92e76aff3974296f88d0e51f4c42aa84376ba0b` | complete cost/benchmark evidence summary; one period |

The DEC-002 `access_policy_ref` already points at the access policy; the
DEC-004 `evidence_path` already points at the cost package. Re-pointing the two
`artifact_sha256` fields at those referenced artifacts (after they are signed /
generated) would make the fields verifiable; dropping the fields is the other
owner option. Both require an owner-approved amendment or clarification.

## Owner disposition (signed)

- Decision: re-point `artifact_sha256` at the referenced artifacts
- Approver name and role: drelope / project owner
- Approval date: 2026-12-04
- Amended records: DEC-002 and DEC-004 `artifact_tracking`
- Note: DEC-004 hash tracks the current draft package and must be refreshed by
  the owner after real evidence generation (A2 remains blocked)

## Non-claims

This clarification is not an approval, an amendment, DEC closure, G3 execution,
promotion, or acceptance evidence.
