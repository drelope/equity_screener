# DEC-003 Forward Return Eligibility Rule Amendment — 2026-12-08

| Field | Value |
|---|---|
| Decision | DEC-003-FORWARD-RETURN-ELIGIBILITY |
| Rule ID | `FORWARD-RETURN-ELIGIBILITY-V1` |
| Status | approved |
| Approver | drelope / project owner |
| Approval date | 2026-12-08 |
| Approval basis | Owner instruction to proceed with Gate 1 on 2026-12-08 (recorded by agent; no cryptographic signature) |
| Machine record | `dec-003-forward-return-eligibility-rule-v1.0.0.json` |
| Promotion claim | false |

## Approved rule

Applied before scoring/evaluation eligibility for candidate windows only:

1. **Price floor:** require `current_price >= 1.00` USD at as-of.
2. **Return sanity cap:** exclude `forward_return > 10.0` unless validated as
   corporate-action-adjusted.
3. **Implausible-loss guard:** exclude `forward_return <= -0.99` unless
   validated.
4. **Data-quality guard:** keep finite/non-null/positive-price checks; require
   unique `(security_id, as_of_date)`.
5. **Preserve raw rows:** never overwrite source rows; record exclusion counts
   by reason.

## Scope and effect

- Applies only to future pre-registered candidate development and successor
  holdout windows.
- Must never be applied to the closed `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02`
  snapshot.
- Establishes input eligibility only. It does not freeze a holdout, start a
  formal evaluation, authorize successor-model work, or support promotion.

## Gate 1 implementation note

The approved rule is implemented in the read-only audit
`scripts/check_fresh_window_availability.py`. The first run found no eligible
fresh window because complete 252-day forward returns stop at the closed holdout
as-of; see `g3-fresh-window-availability-2026-12-08.md`.
