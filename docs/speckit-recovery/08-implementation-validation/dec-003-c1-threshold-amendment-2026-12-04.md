# DEC-003 C1 numeric threshold amendment — 2026-12-04

schema: owner_decision_record/v1
status: approved
approver: drelope
approver_role: project owner
approval_date: 2026-12-04
owner_selection_label: "IC>0 and spread>0"
scope: adds a numeric model-performance threshold without editing the approved DEC-003 v1.0.0 record

## Decision

On 2026-12-04 the project owner selected the option **"IC>0 and spread>0"** for
gap C1. The rule is recorded in `dec-003-c1-threshold-v1.1.0.json`:

- mean rank IC must be greater than 0;
- net-of-cost return spread versus the benchmark must be greater than 0;
- both conditions must hold.

## Consequence for the current holdout

| Metric | Observed | Required | Result |
|---|---:|---:|---|
| mean rank IC | -0.1279841166 | > 0 | FAIL |
| net return spread | 0.0049947183 | > 0 | PASS |
| Overall | — | both | **FAIL** |

The current holdout therefore does **not** meet the owner's acceptance rule.
This is an acceptance-evidence result, not a promotion, and it does not close
DEC-003 or G3.

## Limitations

One holdout period only; no confidence interval, multiple-testing control, or
two-independent-clean-environment reproducibility. The numeric rule is a
minimum gate, not proof of skill.

## Non-claims

No DEC-003 closure, G3 acceptance, promotion, release, tag, cutover, or AC
closure is created by this amendment. `promotion_claim=false`.
