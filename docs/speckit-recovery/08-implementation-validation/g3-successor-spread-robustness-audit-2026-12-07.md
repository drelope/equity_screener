# Spread Robustness Audit (DRAFT, dev-only)

status: dev_only_diagnostic
date: 2026-12-07
model_version: rule_scoring_v1
promotion_claim: false

## Scope

- 77 dev windows (`n>=2000`, 2019-01-31..2025-09-29), excluding closed holdout `2025-10-31` and candidate freeze `2025-09-30`.
- Metrics: rank IC, mean quintile spread (current metric), median quintile spread (diagnostic), winsorized mean quintile spread p1/p99 (diagnostic).
- Source: `g3-successor-spread-robustness-audit-2026-12-07.json`. No policy approved.

## Results

| metric | mean | median | %positive | min | max |
|---|---:|---:|---:|---:|---:|
| rank_ic | 0.022883 | 0.042900 | 59.74 | -0.237243 | 0.189119 |
| mean_spread (current) | -2.938471 | -0.060505 | 36.36 | -44.411618 | 0.188197 |
| median_spread (diagnostic) | -0.004670 | 0.027419 | 62.34 | -0.554946 | 0.137106 |
| winsorized_mean_spread_p1_p99 (diagnostic) | -0.021521 | 0.013740 | 55.84 | -0.603357 | 0.186379 |

## Interpretation (evidence-bound)

- Mean spread is dominated by extreme outliers (penny/near-zero-price return explosions); it is not a robust decision metric.
- Median and winsorized(p1/p99) spreads materially reduce outlier distortion but remain near-zero/unstable (not a passing C1-grade signal by themselves).
- Rank IC is weakly positive but unstable (59.74% positive).

## Decision impact

- Supports blocking successor freeze/formal evaluation/promotion until spread-robustness policy is versioned and approved.
- Does **not** select an approved policy; owner must choose (A–D) in `dec-003-spread-robustness-policy-v0.1.0-draft.md`.
- No scoring candidate is justified by this audit alone.
