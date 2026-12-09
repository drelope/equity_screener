# Forward Return Eligibility / Outlier Rule (DRAFT — not approved)

status: draft_pending_owner_approval
date: 2026-12-07
promotion_claim: false
related: `dec-003-spread-robustness-policy-v1.0.0.json` (SPREAD-ROBUSTNESS-WINSOR-P1P99-V1, approved)

## Evidence (dev-only)

- 77-window audit (`g3-successor-spread-outlier-anomaly-2026-12-07.md`, `g3-successor-spread-robustness-audit-2026-12-07.json`) showed mean spread dominated by extreme forward-return outliers.
- Example 2023-03-31: max forward return `23032.9` from near-zero-price names (e.g. `TSLTF` price `0.0007`, `CMRF` $0.002). 15 rows >10x; p99 `3.238`.
- Approved spread robustness (winsorized p1/p99) reduces distortion but does not address bad-input eligibility.

## Proposed draft rule (for future pre-registered revision only)

Apply before scoring/evaluation eligibility (candidate windows only; never closed holdout):
1. **Price floor:** require `current_price >= 1.00` USD at as-of (configurable, versioned).
2. **Return sanity cap (diagnostic/block):** flag `forward_return > 10.0` (1000%) or `< -0.99` for review; exclude from dev candidate evaluation unless validated corporate-action-adjusted.
3. **Data-quality guard:** keep existing finite/non-null/positive-price checks; require no duplicate `(security_id, as_of_date)`.
4. **Preserve raw rows:** do not overwrite source; record exclusion counts by reason.

## Block

- Draft only. No policy/DEC approval, no freeze, no formal evaluation, no promotion.
- Do not apply to closed holdout `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`.
