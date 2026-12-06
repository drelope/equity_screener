# G3 Holdout And Cost/Benchmark Evaluation

Holdout evaluation: RUN on 2026-12-04 against the frozen holdout
`data/holdouts/frozen/holdout-eval-v1-final-2026-12-02/` (2,618 rows,
`sha256:61d368bc…`). See `holdout-evaluation-record.json`.

Descriptive result: mean rank IC `-0.1279841166`, IC hit rate `0.0`, mean
top-minus-bottom quintile return `-0.1197754827`. Under the owner-approved C1
rule v1.1.0 (`IC>0 and spread>0`), the verdict is **FAIL**: IC is negative while
the net spread `0.0049947183` passes. One period of data is not a pass.

Cost/benchmark evidence: RUN on 2026-12-05 with the owner-ruled inputs
(`top-n-derivation-v1` = 15, `window_days=1`, fed funds 0.0389, leverage 0.0,
`^SP500TR` benchmark). Gross `0.1244889945`, net `0.1238619952`, benchmark
`0.1194942762`, net spread `+0.0049947183`, one period. Exposure matching is the
amended manual monthly report. See `cost-benchmark-evidence-record.json`
(`status=complete`, `blockers=[]`).

Limitations: one period, so Sharpe/IR are not defined; the manual exposure
report and two-clean-environment reproducibility are not yet produced.

Promotion claim: `false`. No DEC closure, promotion, release, tag, cutover, or
AC closure is created.
