# G3 Fresh Window Availability — 2026-12-08

status: blocked
promotion_claim: false
rule: `FORWARD-RETURN-ELIGIBILITY-V1` (approved 2026-12-08)
evidence: `g3-execution-evidence/preflight/fresh-window-availability-2026-12-08.json`

## Check

Read-only audit over `model.scores` ⋈ `model.features` ⋈ `model.forward_returns`
(`window_days=252`), applying the approved eligibility rule:

- `current_price >= 1.00`
- `forward_return <= 10.0` and `> -0.99`
- non-null composite score and forward return
- at least 2,000 eligible rows per as-of window
- as-of strictly after the closed holdout `2025-10-31`

## Result

| Item | Value |
|---|---|
| Market data max observation date | `2026-11-09` |
| Forward-returns max as-of | `2025-11-06` |
| Scores max as-of | `2026-11-06` |
| Eligible fresh windows after `2025-10-31` | **0** |
| Next scored dates missing forward returns | `2025-11-28` (3,067 scored, 0 forward), `2025-12-31` (3,079, 0), `2026-01-30` (3,089, 0), `2026-02-27` (3,110, 0), `2026-03-31` (3,120, 0), `2026-04-30` (3,121, 0) |

**Verdict: blocked.** There is no fresh post-closed-holdout window with complete
252-day forward returns. The earliest candidate month, `2025-11-28`, needs market
data through roughly `2026-11-30`; stored market data ends `2026-11-09`.

## Ingestion check

A single-symbol OpenBB historical-price probe failed before any write:

```text
AttributeError: 'App' object has no attribute 'equity'
Failed to import extensions. Are any installed?
```

Live market-data refresh is therefore unavailable in the current environment
until the OpenBB provider extensions are restored. No database write was
attempted.

## Governance blockers

- Gate 0 (`ai-ios-gate0-planning-authorization-2026-12-08.md`) prohibits model
  development, holdout evaluation, and successor-model work. Gate 1 requires a
  separate explicit owner authorization before any model revision, freeze, or
  evaluation activity.
- The eligibility rule is approved, but it only sets input eligibility. It does
  not authorize a freeze or evaluation.
- The closed holdout `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` remains closed and
  must not be reused or reprocessed.
- `2025-09-30` remains the non-frozen candidate-freeze as-of and is excluded.

## Next steps

1. Restore OpenBB provider extensions (or an approved alternate price source).
2. Refresh `raw.market_data` through at least `2026-11-30`.
3. Rebuild `model.forward_returns` for the new tail and re-run
   `scripts/check_fresh_window_availability.py`.
4. If at least one fresh `>=2000` window appears, pre-register the revision
   hypothesis and window before any model change.
5. Obtain explicit owner authorization for successor-model work, successor
   holdout freeze, and evaluation; then run under
   `SPREAD-ROBUSTNESS-WINSOR-P1P99-V1` and C1.
