# rule_scoring_v1 Stability Audit (DRAFT, dev-only)

status: dev_only_diagnostic
date: 2026-12-07
model_version: rule_scoring_v1
promotion_claim: false

## Scope

- Dev-only audit across eligible scored+forward-return windows (`n>=2000`), excluding closed holdout `2025-10-31` and candidate freeze `2025-09-30`.
- Windows: 77 (`2019-01-31`..`2025-09-29`).
- Source: `g3-successor-v1-stability-audit-2026-12-07.json`.

## Composite rank-IC (rule_scoring_v1)

- mean `0.022883`, median `0.042900`, std `0.106836`, min `-0.237243`, max `0.189119`, %positive `59.74%` (n=77).

## Component rank-IC (same windows)

| component | n | mean | median | %positive | min | max |
|---|---:|---:|---:|---:|---:|---:|
| dividend_income_score | 77 | 0.009641 | 0.026716 | 61.04 | -0.200992 | 0.201830 |
| sustainability_score | 77 | 0.051517 | 0.049917 | 77.92 | -0.095157 | 0.186769 |
| appreciation_score | 77 | 0.081412 | 0.110580 | 80.52 | -0.399501 | 0.318402 |
| risk_score | 68 | 0.167122 | 0.211958 | 83.82 | -0.398718 | 0.435909 |
| valuation_score | 77 | 0.177778 | 0.190041 | 88.31 | -0.122426 | 0.407337 |

## Top-minus-bottom quintile return spread

- mean `-2.938471`, median `-0.060505`, %positive `36.36%`, min `-44.411618`, max `0.188197` (n=77).
- Observed anomaly: several windows show extreme negative spreads (e.g. 2023-03-31 `-44.41`, 2022-11-30 `-41.47`) despite non-negative composite IC in those windows; requires investigation of return units/outliers before using spread as a decision signal.

## Worst/best composite-IC windows (observed)

- Worst: 2020-03-31 `-0.237243`, 2020-02-28 `-0.216445`, 2020-04-30 `-0.213389` (COVID regime cluster).
- Best: 2024-07-31 `0.189119`, 2024-03-28 `0.175565`, 2021-06-30 `0.167557`.

## Conclusion (evidence-bound)

- `rule_scoring_v1` composite IC is weakly positive on average but unstable (40.26% non-positive windows; large regime sensitivity).
- Risk/valuation/appreciation components show stronger and more consistently positive rank-IC than income/sustainability/composite.
- The spread metric is not decision-usable until the extreme-value anomaly is explained.
- This does not support promoting `rule_scoring_v1` or any candidate. It supports pausing sign-flip/weight-guess revisions and taking an owner decision (accept failed holdout / pause promotion) or commissioning a narrowly scoped, pre-registered revision with outlier-handled dev evaluation.

## Non-claims

No holdout used (2025-10-31 excluded). No freeze, no evaluation authorization, no C1 pass, no promotion/closure.
