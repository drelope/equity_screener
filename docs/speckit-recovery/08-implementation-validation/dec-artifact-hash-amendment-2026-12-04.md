# DEC-002 / DEC-004 artifact-hash amendment — 2026-12-04

schema: owner_decision_record/v1
status: approved
approval_sentence: "I, drelope, project owner, direct re-pointing artifact_sha256 to the signed access policy and generated cost package."
approver: drelope
approver_role: project owner
approval_date: 2026-12-04
scope: DEC-002 and DEC-004 `artifact_tracking` fields only

## Before

| Record | artifact_path | artifact_sha256 |
|---|---|---|
| DEC-002 | `dec-002-holdout-freeze-record-v1.0.0.json` (itself) | `3732dc727bf31f924f4c406d9a9bb004a047dd662ccff4d21094df732d9481af` |
| DEC-004 | `cost-benchmark-evidence-package-v1.0.0.md` | `41d30253c5d02fdf80e478b1f3e0912e86643cd1d46e5a4f406e38b866814949` |

Both recorded hashes were self-referential or unverifiable (gap register A3).

## After (owner-directed)

| Record | artifact_path | artifact_sha256 | Verified |
|---|---|---|---|
| DEC-002 | `holdout-access-policy-signoff-2026-12-04.md` | `e88fa30509deadb9b5e37a8230067087ce01404557c51e0cc1fd4e57e25d0f61` | matches file SHA-256 |
| DEC-004 | `cost-benchmark-evidence-package-v1.0.0.md` | `6c02446f59785d57b527e8a2a92e76aff3974296f88d0e51f4c42aa84376ba0b` | matches current file SHA-256 (refreshed after the cost/benchmark run) |

The DEC-004 package is still a draft (A2). Its hash tracks the current file and
must be refreshed by the owner when real cost/benchmark output replaces it.
Re-pointing these fields is not DEC closure, evidence generation, G3 execution,
promotion, release, tag, cutover, or AC closure.
