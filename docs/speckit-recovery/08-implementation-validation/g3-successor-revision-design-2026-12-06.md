# G3 Successor Revision Design (DRAFT, dev-only)

status: draft_dev_only
date: 2026-12-06
promotion_claim: false

## Inputs (dev-only)

- Closed holdout excluded: `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (2025-10-31). No reuse/tuning.
- Candidate freeze window excluded from diagnostics: 2025-09-30.
- Dev diagnostics (`g3-successor-dev-component-diagnostics-2026-12-06.json`, 2025-08-29..2025-04-30): composite mean rank IC -0.0106; dividend_income_score -0.0232; sustainability +0.0367; appreciation +0.0851; risk +0.2027; valuation +0.1785.
- v2 candidate (appreciation inversion) worsened IC on 2025-08-29 dev sanity; it remains non-default/unpromoted.

## Design conclusion

H1/H2 (appreciation direction) is **not supported** by dev diagnostics (appreciation IC positive). Income score shows negative dev IC; however, changing direction from the same windows used for diagnosis would be circular. No new revision is promoted.

## Next revision candidate (proposed, not implemented as default)

- Candidate hypothesis H5: dividend-income component direction/definition misaligned on these dev windows.
- Required before coding/selection: pre-register independent dev evaluation windows (excluding 2025-10-31, 2025-09-30, and the 2025-08-29..2025-04-30 diagnostic windows) and a pass/fail dev sanity criterion.
- Any implementation must be a new revision id, keep `rule_scoring_v1` default, include tests, and show dev-slice improvement on pre-registered windows.

## Owner gates (blocking)

- Approve revision scope + independent dev window set.
- Approve successor holdout window and authorize DEC-002 freeze (new id/hash; != 2025-10-31).
- Decide whether >=2 evaluation periods are required.
- Authorize evaluation run only after freeze + readiness audit pass.
