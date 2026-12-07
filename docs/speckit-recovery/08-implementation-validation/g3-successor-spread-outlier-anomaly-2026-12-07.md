# Spread Outlier Anomaly Investigation (DRAFT, dev-only)

status: dev_only_diagnostic
date: 2026-12-07
promotion_claim: false

## Scope

- Investigated extreme top-minus-bottom quintile return spreads observed in `g3-successor-v1-stability-audit-2026-12-07.json`.
- Windows audited: 77 eligible dev windows (`n>=2000`), excluding closed holdout `2025-10-31` and candidate freeze `2025-09-30`.
- No closed holdout used. No model change, no freeze, no evaluation, no promotion.

## Evidence

Source: `g3-successor-spread-outlier-anomaly-2026-12-07.json` (mean/median spread comparison) and read-only DB inspection of `model.forward_returns` / `model.features`.

Observed (77 windows):
- Mean quintile spread: mean `-2.938471`, median `-0.060505`, `%positive 36.36%`.
- Median quintile spread (robustness diagnostic only): mean `-0.004670`, median `0.027419`, `%positive 62.34%`.
- Sign disagreement (mean vs median): `22/77` windows.

Extreme-window inspection:
- 2023-03-31 (mean spread `-44.411618`, median spread `+0.041258`, IC `+0.093184`): bottom quintile mean dominated by penny-stock outliers (e.g. `TSLTF` price `0.0007`, forward_return `23032.9`; `CMRF` price `0.002`, forward_return `1804.0`). Max return in window `23032.9`, p99 `3.238`, `gt_10x=15`.
- 2022-12-30 shows same pattern (max `22574.4`, `gt_10x=11`).
- 2024-03-28 (normal-looking mean spread `+0.188197`) still contains extreme returns (max `858.4`, `gt_10x=11`).

## Root cause (observed)

Mean-based quintile spread is sensitive to extreme `forward_return` outliers. Outliers include very large multiples on near-zero-priced securities (penny/illiquid/corporate-action-fragile price basis), which can dominate quintile means while leaving rank-IC and median spread comparatively stable.

## Impact on spread-based evidence

- `src/crispdm/g3_holdout.py:evaluate_scores()` computes `mean_top_minus_bottom_quintile_return` using means; it is vulnerable to these outliers.
- C1/DEC-003 net spread evidence that relies on mean return/spread can be distorted by outliers and should not be treated as robust without outlier handling or a robustness companion metric.
- The 2025-10-31 closed-holdout C1 spread pass (`+0.004995`) was mean-based; this investigation does **not** re-evaluate or change that closed result, but flags the metric as non-robust for future decisions.

## Decision

- Pause new scoring-candidate revisions until outlier-handled return/spread definition is specified and pre-registered (owner decision required). Do not tune on closed holdout.
- Next required owner choices: accept failed holdout/pause promotion vs authorize new holdout for a future revision; specify spread robustness rule (e.g. winsorize/median/eligibility floor) in a versioned DEC/acceptance-policy update before any successor evaluation.

## Non-claims

No C1 change, no DEC update, no holdout freeze/evaluation, no promotion, no closure.
