# DEC-004 Cost/Benchmark Evidence Package v1.0.0

status: complete
version: 1.0.0
decision_ref: docs/speckit-recovery/08-implementation-validation/dec-004-cost-benchmark-methodology-v1.0.0.json
holdout_id: HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02
promotion_claim: false

This package is the artifact referenced by DEC-004 `artifact_tracking.evidence_path`.
It records one generated, reproducible cost/benchmark run on the frozen holdout.
It is not DEC-004 closure, G3 acceptance, or a promotion claim.

## Methodology inputs (owner-ruled)

| Gap | Parameter | Value | Source |
|---|---|---|---|
| D1 | top_n rule | `top-n-derivation-v1`: `top_n = portfolio.LONG_COUNT` = 15 | `g3-methodology-decision-2026-12-04.md` |
| D1 | weighting / rebalance | equal weight, full rebalance each period | gap register |
| D2 | window_days | 1 (daily) | `g3-methodology-decision-2026-12-04.md` |
| D5 | fed_funds_rate | 0.0389 (DFF 3.89%, 2026-12-03) | `g3-methodology-decision-2026-12-04.md`; FRED public CSV |
| D6 | leverage | 0.0 unlevered | `g3-methodology-decision-2026-12-04.md` |
| D8 | benchmark source | Yahoo `^SP500TR` S&P 500 total-return index | `g3-methodology-decision-2026-12-04.md`; `g3-execution-evidence/preflight/benchmark-return-holdout-window.json` |
| D8 | exposure matching | Automated matching dropped; manual monthly exposure report required | `g3-methodology-decision-2026-12-04.md` |
| D9 | Sharpe/IR | Per period and annualised with `sqrt(periods per year)` | `g3-methodology-decision-2026-12-04.md` |

The holdout was frozen on 2026-12-05T06:04:09Z (2,618 rows, snapshot hash
`sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d`).

## Generated evidence

Run: `generate_cost_benchmark_evidence.py --top-n-rule top-n-derivation-v1
--benchmark-csv ... --window-days 1 --fed-funds-rate 0.0389 --leverage 0.0`.

| Metric | Value |
|---|---|
| periods | 1 |
| selected names | 15 |
| mean gross return | 0.1244889945 |
| mean net return | 0.1238619952 |
| benchmark return (`^SP500TR`, 2025-10-31→2026-11-03) | 0.1194942762 |
| net return spread vs benchmark | 0.0049947183 |
| consistency (outperforming periods) | 100.0% |
| max drawdown (net) | 0.0 |
| Sharpe / information ratio | not computable from one period |

Artifacts in `g3-execution-evidence/holdout-evaluation/`:
`gross-return-analysis-v1.csv`, `net-return-analysis-v1.csv`,
`exposure-match-report.json` (`manual_monthly_report_required`),
`cost-benchmark-evidence-record.json` (`status=complete`, `blockers=[]`,
`promotion_claim=false`), and `holdout-evaluation-record.json`.

## Limitations

- One evaluation period only; Sharpe and information ratio are not defined.
- The manual monthly exposure report has not been produced; required inputs
  (sector, market-cap, factor weights) remain absent from the holdout layout.
- Two-independent-clean-execution reproducibility (C3) is not established.
- The benchmark source is a Yahoo Finance total-return index; its licensing is
  recorded as an owner-accepted source, not independently verified here.

## Non-claims

No DEC closure, G3 acceptance, promotion, release, tag, cutover, or AC closure
is created by this package. `promotion_claim=false`.
