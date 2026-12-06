# Concentration Policy Disposition — 2026-12-06

schema: owner_decision_record/v1
status: recorded
date: 2026-12-06
approver: drelope
approver_role: project owner
approval_sentence: "I, drelope, project owner, retain the existing concentration policy (top-n-derivation-v1 / LONG_COUNT) on 2026-12-06; no new freeze is authorized by this decision."
outcome: retain_existing_policy
policy: top-n-derivation-v1
parameter: LONG_COUNT
new_freeze_authorized: false
promotion_claim: false

## Effect

- `top-n-derivation-v1` / `LONG_COUNT` remains the portfolio-construction setting.
- No new holdout freeze is authorized by this decision.
- The failed holdout `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` remains closed and must not be reused or tuned against.
- No promotion, DEC-003 closure, G3 acceptance, release, tag, or cutover is authorized.
