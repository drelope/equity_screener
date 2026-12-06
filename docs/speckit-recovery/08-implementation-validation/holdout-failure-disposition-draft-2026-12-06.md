# Holdout Failure Disposition (DRAFT — owner decision required)

schema: owner_decision_record/v1
status: draft_pending_owner_input
date: 2026-12-06
approver: PENDING_OWNER_INPUT
approver_role: project owner
promotion_claim: false

## Context

- Holdout: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (frozen 2026-12-05T06:04:09Z, hash `sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d`).
- C1 (owner-selected, v1.1.0): `mean_rank_ic > 0` AND `net_return_spread > 0`.
- Result: **FAIL**. mean rank IC `-0.1279841166` (95% CI approx `[-0.165, -0.090]`); net return spread `+0.0049947183`.
- Evidence: `g3-holdout-outcome-2026-12-05.md`, `holdout-evaluation/acceptance-threshold-result.json`.

## Decision required (choose one)

### Option A — Accept failed holdout, pause promotion
> I, drelope, project owner, accept the failed G3 holdout result for HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02 on <DATE> and record that no promotion, DEC-003 closure, or G3 acceptance is authorized.

Effect: model promotion paused; `rule_scoring_v1` remains default; no holdout reuse.

### Option B — Authorize a new holdout for a future model revision
> I, drelope, project owner, authorize creation of a new frozen holdout for a future model revision on <DATE>. The failed HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02 remains closed and must not be reused or tuned against.

Effect: requires new model revision id, new snapshot/window, new freeze record, and fresh evaluation; does not authorize promotion.

## Constraints
- Do not reuse or tune against the failed holdout.
- Do not claim promotion readiness.
