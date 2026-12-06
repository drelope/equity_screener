# G3 methodology inputs decision — 2026-12-04

schema: owner_decision_record/v1
status: approved
approver: drelope
approver_role: project owner
approval_date: 2026-12-04
scope: DEC-004 methodology parameters only

## Recorded values

| Gap | Parameter | Decision | Recorded from owner selection |
|---|---|---|---|
| B2 | directory hash | Adopt `g3_holdout.compute_directory_hash` | "Adopt all" |
| C2 | uptime/latency/alert checks | Not applicable to one-shot G3 holdout evaluation; keep for deployment gates | "Adopt all" |
| D1 | top_n rule | `top-n-derivation-v1`: `top_n = src/crispdm/portfolio.py LONG_COUNT` (currently 15) | "I, drelope, project owner, adopt top-n-derivation-v1: top_n equals src/crispdm/portfolio.py LONG_COUNT (currently 15) for the long-only DEC-004 book on 2026-12-04." |
| D2 | window_days | 1 | "1 (daily)" |
| D3 | impact overlap | Keep components summed (conservative) | "Adopt all" |
| D5 | fed_funds_rate | 0.0389 (DFF 3.89%, 2026-12-03) | "Adopt 3.89%" |
| D6 | leverage | 0.0 | "0.0 unlevered" |
| D7 | gross return | Total return including dividends; drop the "minus dividends paid out" formula text | "Adopt all" |
| D8 | benchmark | FRED `SP500` price index rejected; Yahoo `^SP500TR` total-return series accepted | "Require total return"; then "I, drelope, project owner, accept the Yahoo Finance ^SP500TR total-return series as the DEC-004 benchmark source with the recorded provenance." |
| D8 | exposure matching | Drop automated matching; rely on the manual monthly exposure report | "I, drelope, project owner, amend DEC-004 to drop automated exposure matching and rely on a manual monthly exposure report on 2026-12-04." |
| D9 | Sharpe/IR | Report per period and annualised with `sqrt(periods per year)` | "Adopt all" |

## Still pending

- C1 numeric model-performance threshold and C3 definition of two independent
  clean executions (not required to generate cost evidence, but required for
  acceptance).
- Holdout freeze: completed 2026-12-05T06:04:09Z under the separate owner
  sentence recorded in `dec-002-holdout-freeze-amendment-2026-12-04.md`.

No G3 execution, DEC closure, promotion, release, tag, cutover, or AC closure is
created by this decision.
