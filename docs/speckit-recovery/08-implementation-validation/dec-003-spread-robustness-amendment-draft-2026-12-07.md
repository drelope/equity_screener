# DEC-003 Amendment: Spread Robustness Rule

| Field | Value |
|---|---|
| Amendment | `DEC-003-SPREAD-ROBUSTNESS-AMENDMENT-2026-12-07` |
| Parent decision | `DEC-003` / AP-P0-001 (`dec-003-acceptance-policy-ap-p0-001-v1.0.0.json`) |
| Related C1 rule | `dec-003-c1-threshold-v1.1.0.json` (`IC>0 and spread>0`) |
| Status | **Approved** |
| Date | 2026-12-07 |
| Owner / approver | drelope (project owner) |
| Approval date | 2026-12-07 |
| Approval basis | Owner review of Options A-D in `dec-003-spread-robustness-policy-v0.1.0-draft.md`; no strong evidence favored B-D over A given current schema and outlier evidence. Option A approved to unblock implementation. |
| Promotion claim | false |

## Purpose

Define a versioned spread-robustness rule for successor evaluation after dev-only evidence showed mean quintile spread is outlier-fragile. This draft proposes a policy; it does not approve, freeze, evaluate, promote, close, or release anything.

## Evidence (dev-only)

- `g3-successor-spread-outlier-anomaly-2026-12-07.md` / `.json`: 77-window audit (excluded closed holdout `2025-10-31` and candidate freeze `2025-09-30`) found mean spread `-2.938471` (36.36% positive) vs median spread `-0.004670` (62.34% positive), 22/77 sign disagreements. Extreme forward-return outliers (e.g. 2023-03-31 max `23032.9`, penny/near-zero-price names) dominate means.
- `g3-successor-spread-robustness-audit-2026-12-07.md` / `.json`: diagnostic winsorized(p1/p99) mean spread `-0.021521` (55.84% positive), median `0.013740`; rank IC remains weakly positive but unstable (`0.022883`, 59.74% positive).
- Closed 2025-10-31 C1 result is unchanged by this draft.

## Versioned Spread Robustness Rule v1 (approved)

Rule ID: `SPREAD-ROBUSTNESS-WINSOR-P1P99-V1`

Before computing mean quintile spread:

1. Calculate forward returns.
2. Winsorize forward returns at p1/p99.
3. Compute quintile assignments.
4. Calculate mean quintile spread using winsorized values.
5. Preserve raw metrics for diagnostics only.

Notes (for implementation when approved):
- Quintile assignment is by composite score (existing behavior); winsorization applies to forward returns used in spread calculation.
- p1/p99 bounds are computed per evaluation window/as-of period.
- Raw (non-winsorized) mean spread and diagnostic median/winsorized fields remain recorded for transparency; they are not the approved C1 gate metric unless separately approved.
- The gated spread metric name/version must be explicit in code, tests, and evidence records.

## Implementation status

- Owner approval recorded (2026-12-07, drelope). Policy versioned/approved.
- Rule implemented as versioned gated spread metric in code/tests (`SPREAD-ROBUSTNESS-WINSOR-P1P99-V1`); raw metrics preserved for diagnostics only.
- Successor freeze, formal evaluation, and promotion remain blocked until a successor candidate passes pre-registered dev criteria and owner authorizes freeze/evaluation.
