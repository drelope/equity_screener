# AI-IOS Gate 0 Planning Authorization (Section 7 only)

schema: owner_decision_record/v1
record_id: AI-IOS-GATE0-PLANNING-2026-12-08
status: approved
approver: drelope
approver_role: project owner
approval_date: 2026-12-08
scope: AI-IOS Section 7 (Macro State Engine) planning/governance only
supersedes: docs/speckit-recovery/08-implementation-validation/owner-decision-packet-2026-12-07.md
supersedes_scope: limited_planning_only
promotion_claim: false

## Decision

I, drelope, project owner, approve this Gate 0 record on 2026-12-08.

This record **supersedes** `docs/speckit-recovery/08-implementation-validation/owner-decision-packet-2026-12-07.md`
(Option 1, Pause / Accept No Promotion, 2026-12-07) **only for the limited purpose** of:

- Planning
- Specification
- Governance ratification
- Requirements clarification

This record does **not** reverse the no-promotion outcome, does **not** close
G3/DEC/AC items, and does **not** authorize execution beyond the restricted
allowed work below.

## Explicitly prohibited

- Model development
- Holdout freeze or holdout evaluation
- Promotion decisions
- Successor-model work
- Agent implementation
- Production, integration, or execution work
- Live provider or MCP writes
- Execution authority rungs 2-5

## Restricted allowed work (only)

- AI-IOS **Section 7 only** (Macro State Engine); all other AI-IOS sections remain
  reference-only per `docs/speckit-recovery/09-future-vision/AI-IOS-traceability.md`
- Documentation artifacts
- SpecKit lifecycle artifacts (specify, clarify, plan, tasks, and analyze
  artifacts only; no implementation)
- Constitution/rule mapping (including `AI-IOS-AMEND-001` drafting and
  ratification records)

## Constraints carried forward

- `ai-ios-scope-disposition-2026-12-05.md` remains in effect: **no AI-IOS scope
  promotion** is authorized by this Gate 0 record.
- `rule_scoring_v1` remains the production default.
- Closed holdout `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` remains closed; no
  reuse or tuning.
- Spread-robustness policy `SPREAD-ROBUSTNESS-WINSOR-P1P99-V1` is approved for
  metric versioning only; no successor freeze, formal evaluation, or promotion.
- AC-P0-08 remains Partial per the recorded boundary.
- AI-IOS remains blocked from implementation and promotion until all required
  gates and owner decisions are satisfied.

## Non-claims

No model development, holdout activity, promotion, successor-model work, agent
implementation, integration, execution, release, or AC closure is authorized.
