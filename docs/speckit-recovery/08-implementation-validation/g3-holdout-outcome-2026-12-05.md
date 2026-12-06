# G3 Holdout Outcome — 2026-12-05

status: fail_acceptance_threshold
gate: G3
holdout_id: HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02
holdout_snapshot_hash: sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d
acceptance_rule: dec-003-c1-threshold-v1.1.0.json (`IC>0 and spread>0`)
promotion_claim: false
production_default: rule_scoring_v1 (unchanged per DEC-005)

## Result

| Item | Result |
|---|---|
| Staging V0110/V0111 apply + verify | PASS |
| Mean rank IC | -0.1279841166 (required > 0) → FAIL |
| Net return spread | 0.0049947183 (required > 0) → PASS |
| Overall C1 verdict | **FAIL** |
| Descriptive 95% CI for IC | approximately [-0.165, -0.090] |

The holdout does not meet the owner's numeric acceptance rule. It is also only
one evaluation period, and the confidence interval is cross-sectional and
descriptive.

## Concentration finding

The top-15 book's sector weights versus SPY breach all 11 tolerance bands. The
largest positions are communication services 33.3% (SPY 9.2%) and financials
33.3% (SPY 12.5%); the book has no technology exposure (SPY 35.8%). Sector
evidence is complete; market-cap is portfolio-only; factor benchmark exposures
are missing.

## Governance consequences

1. No promotion. `rule_scoring_v1` remains the production default.
2. This holdout must not be reused or tuned against. Any model change requires
   a new holdout and a new freeze.
3. The failed result is recorded evidence, not a defect to be "fixed" by
   changing the threshold or the holdout.

## Owner decisions still open

- Accept the failed holdout and pause model promotion, or authorize a new
  holdout for a future model revision.
- Keep or prospectively revise `top-n-derivation-v1` / `LONG_COUNT` given the
  concentration finding (do not revise on this holdout's results).
- Obtain licensed SPX market-cap and factor inputs, or amend DEC-004 to accept
  the partial exposure report.

## Non-claims

No DEC-003 closure, G3 acceptance, promotion, release, tag, cutover, or AC
closure is created by this record.
