# DEC-002 holdout freeze recording amendment — 2026-12-04

schema: owner_decision_record/v1
status: approved
approval_sentence: "I, drelope, project owner, approve the 2025-10-31 holdout layout and 2,618-row universe for freeze and direct recording of the computed snapshot hash in DEC-002."
approver: drelope
approver_role: project owner
approval_date: 2026-12-04
scope: freeze the extracted candidate and record the computed hash in DEC-002

## Frozen values

| Field | Value |
|---|---|
| holdout id | HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02 |
| storage location | `data/holdouts/frozen/holdout-eval-v1-final-2026-12-02/` |
| as-of date | 2025-10-31 |
| record count | 2,618 |
| size bytes | 240,675 |
| periods | 1 |
| snapshot hash | `sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d` |
| freeze date (UTC) | 2026-12-05T06:04:09Z |
| source candidate report | `g3-execution-evidence/preflight/holdout-candidate-2025-10-31.json` |
| freeze report | `g3-execution-evidence/preflight/holdout-freeze-report-2026-12-04.json` |

The candidate was extracted from stored `model.scores.composite_score`,
`model.features.current_price`, and `model.forward_returns.total_return`
(252-day) for 2025-10-31, strictly after the walk-forward test end
2025-09-30. Files are read-only (0444) and the directory is 0555.

This does not create G3 execution, DEC closure, promotion, release, tag,
cutover, or AC closure.
