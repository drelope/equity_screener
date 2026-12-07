# DEC-003 Spread Robustness Policy (DRAFT — not approved)

schema: decision_record_draft/v1
decision_id: DEC-003-SPREAD-ROBUSTNESS
status: draft_pending_owner_approval
date: 2026-12-07
owner: drelope (pending)
promotion_claim: false

## Context

Dev-only audit (`g3-successor-spread-outlier-anomaly-2026-12-07.md/json`) found mean quintile spread is non-robust: 77-window mean spread `-2.938471` (36.36% positive) vs median spread `-0.004670` (62.34% positive), 22/77 sign disagreements. Extreme forward-return outliers (e.g. 2023-03-31 max `23032.9`, penny/near-zero-price names) dominate means while rank-IC remains comparatively stable. `src/crispdm/g3_holdout.py:evaluate_scores()` currently computes `mean_top_minus_bottom_quintile_return` by means.

This does not change the closed 2025-10-31 C1 result.

## Policy proposal (owner decision required)

Select one before any successor freeze/evaluation:

| Option | Rule | Pros | Cons |
|---|---|---|---|
| A | Winsorize forward_return at [1%,99%] per window before mean spread | keeps mean metric, limits outliers | changes distribution; needs versioned implementation/test |
| B | Use median spread as primary C1 spread metric | robust | changes DEC-003/C1 semantics; needs owner approval |
| C | Add eligibility floor (e.g. min price / liquidity) + keep mean | economically motivated | may exclude valid names; needs data fields/policy |
| D | Report both mean and median; require median>0 as robustness guard (C1 keeps mean) | conservative | more complex acceptance rule |

## Required before unblocking successor work

1. Owner selects/approves option and versioned rule text.
2. Code/tests updated for the selected rule (new versioned metric id).
3. DEC-003/C1 amendment drafted referencing this decision.
4. Only then: freeze successor holdout and run formal evaluation.

## Explicit block

Do not freeze a successor model, start formal evaluation, or pursue promotion until this spread-robustness policy is versioned and approved.
