# G3 Successor H6 Diagnostic Pre-Registration (DRAFT, dev-only)

status: preregistered_dev_only
date: 2026-12-07
promotion_claim: false

## Scope

- Baseline remains `rule_scoring_v1` (default, unchanged).
- Purpose: component/weight ablation diagnostic only (not a sign-flip guess, not a promotion gate).
- Closed holdout excluded: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (2025-10-31). No reuse/tuning.
- Candidate freeze window excluded: 2025-09-30.
- Previously used windows excluded: diagnostics `2025-08-29,2025-07-31,2025-06-30,2025-05-30,2025-04-30`; H5 prereg eval `2025-03-31,2025-01-31,2024-11-29,2024-09-30`.

## Pre-registered H6 diagnostic windows (dev-only)

- 2024-08-30 (2834 rows)
- 2024-06-28 (2811 rows)
- 2024-03-28 (2775 rows)
- 2024-01-31 (2750 rows)

Selection rule: available as-of dates with >=2000 scored+forward-return rows, outside excluded sets.

## Method (ablation, no holdout)

For each window compute rank IC vs forward return for:
- baseline composite (`rule_scoring_v1`)
- each component score alone
- leave-one-component-out composites (renormalized over remaining weights)

Output is diagnostic evidence only; any candidate derived must be a new revision id and must be evaluated on a separate pre-registered window set before freeze consideration.
