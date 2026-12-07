# G3 Successor H6 Ablation Diagnostic (DRAFT, dev-only)

status: dev_only_diagnostic
date: 2026-12-07
promotion_claim: false

## Pre-registration

`g3-successor-h6-diagnostic-preregistration-2026-12-07.md` (windows 2024-08-30, 2024-06-28, 2024-03-28, 2024-01-31; excludes closed holdout 2025-10-31, candidate freeze 2025-09-30, and all previously used diagnostic/H5 windows).

## Result

Source: `g3-successor-h6-ablation-diagnostic-2026-12-07.json`.

- Baseline (`rule_scoring_v1`) mean rank IC: `0.13075` (min 0.091447, max 0.175565).
- Component mean rank ICs: dividend_income `0.064508`, sustainability `0.024595`, appreciation `0.182022`, risk `0.197828`, valuation `0.170515` (all positive).
- Best leave-one-out: `drop_valuation_score` mean rank IC `0.127861` (delta `-0.002889` vs baseline) — no leave-one-out improved baseline.

## Conclusion

No evidence-backed ablation improvement was found on this pre-registered window set; therefore no H6 candidate revision is implemented. The positive baseline IC here also indicates window/regime sensitivity relative to prior dev diagnostics (baseline mean IC -0.0106 on 2025-08-29..2025-04-30) and the closed holdout failure; this reinforces that sign-flip/weight guesses are not justified without independent pre-registered evidence.

## Next (blocked/owner-gated)

- Do not freeze/evaluate on closed holdout. Any new candidate needs a new hypothesis, new revision id, independent pre-registered eval windows, and dev-slice pass before owner freeze/authorization.
- Owner decisions still needed: approve revision scope/windows, authorize successor DEC-002 freeze (new id/hash != 2025-10-31), decide >=2 evaluation periods.
- AC-P0-08 production integration and AI-IOS-AMEND-001 ratification remain deferred until reproducible C1 pass.
