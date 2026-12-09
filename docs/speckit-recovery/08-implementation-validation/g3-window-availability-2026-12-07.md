# G3 Window Availability Check (dev-only)

status: recorded
date: 2026-12-07
promotion_claim: false

## Check

Queried `model.scores`/`model.features`/`model.forward_returns` (window_days=252, non-null, price>0) for as-of dates with `n>=2000`.

## Result

- Eligible `n>=2000` windows total: **79**
- Latest eligible window: `2025-10-31` (2618) — **closed holdout, not reusable**
- Next: `2025-09-30` (3040) — candidate freeze (not frozen), excluded from hypothesis selection by prior plan
- **Post-2025-10-31 eligible windows (excluding closed holdout): none**

## Implication (Option 1 in force)

No fresh post-closed-holdout `n>=2000` windows are currently available for a new pre-registered successor hypothesis/evaluation. Any Option 2 work remains blocked until owner re-authorizes and fresh windows/data exist (or owner explicitly accepts a documented alternative with leakage-risk controls). No freeze/evaluation/promotion.
