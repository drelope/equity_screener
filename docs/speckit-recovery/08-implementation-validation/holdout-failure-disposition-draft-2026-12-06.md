# Holdout Failure Disposition — 2026-12-06

schema: owner_decision_record/v1
status: recorded
date: 2026-12-06
approver: drelope
approver_role: project owner
approval_sentence: "I, drelope, project owner, authorize creation of a new frozen holdout for a future model revision on 2026-12-06. The failed HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02 remains closed and must not be reused or tuned against."
outcome: new_holdout_authorized_for_future_model_revision
failed_holdout_id: HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02
promotion_claim: false

## Context

- Holdout: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (frozen 2026-12-05T06:04:09Z, hash `sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d`).
- C1 (owner-selected, v1.1.0): `mean_rank_ic > 0` AND `net_return_spread > 0`.
- Result: **FAIL**. mean rank IC `-0.1279841166` (95% CI approx `[-0.165, -0.090]`); net return spread `+0.0049947183`.
- Evidence: `g3-holdout-outcome-2026-12-05.md`, `holdout-evaluation/acceptance-threshold-result.json`.

## Effect

- A new frozen holdout may be created for a **future model revision** only, with a new snapshot/window, new freeze record, and fresh evaluation.
- The failed holdout remains closed and must not be reused or tuned against.
- No promotion, DEC-003 closure, G3 acceptance, release, tag, or cutover is authorized.
- `rule_scoring_v1` remains the production default.
