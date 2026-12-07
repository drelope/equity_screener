# G3 Successor H5 Pre-Registration (DRAFT, dev-only)

status: preregistered_dev_only
date: 2026-12-06
promotion_claim: false

## Scope

- Baseline remains `rule_scoring_v1` (default, unchanged).
- Candidate: `rule_scoring_v3_candidate` (H5) — invert `dividend_income_score` only for candidate; no other component changes.
- Closed holdout excluded: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (2025-10-31). No reuse/tuning.
- Candidate freeze window excluded: 2025-09-30.
- Diagnostic windows excluded from this evaluation (used to form H5): 2025-08-29, 2025-07-31, 2025-06-30, 2025-05-30, 2025-04-30.

## Pre-registered independent evaluation windows (dev-only)

- 2025-03-31
- 2025-01-31
- 2024-11-29
- 2024-09-30

Selection rule: month-end/available as-of dates with >=2000 scored+forward-return rows, outside excluded sets.

## Pass/fail (dev sanity only, not C1/promotion gate)

- Pass: candidate mean rank IC > baseline mean rank IC across the 4 pre-registered windows, and candidate mean rank IC > 0.
- Fail: otherwise.
- This does not authorize freeze, holdout evaluation, promotion, or closure.

## Decision rule

- If pass: package as candidate for owner scope/window/freeze authorization.
- If fail: keep candidate non-default; do not freeze/evaluate on successor holdout.
