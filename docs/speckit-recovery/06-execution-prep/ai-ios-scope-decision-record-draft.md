# AI-IOS Scope Decision Record (DRAFT, not approved)

| Field | Value |
|---|---|
| Record | AI-IOS-SCOPE-001 |
| Status | draft_not_approved |
| Authorization granted | No |
| Source | `../09-future-vision/AI-IOS-source.md` (non-normative) |
| Traceability | `../09-future-vision/AI-IOS-traceability.md` |
| Approver | PENDING_OWNER_INPUT |
| Decision date (UTC) | PENDING_OWNER_INPUT |

## 1. Proposal

Promote **one** AI-IOS section from "reference" to "candidate": **Section 7, Macro State Engine**, as a future feature `003-macro-state-engine`. Every other section stays reference-only.

## 2. Preconditions (all must be true before approval is recorded)

| # | Precondition | State at drafting (2026-12-03) |
|---|---|---|
| 1 | P0 closed per owner record; G3 executed against the authorized staging target with real evidence | Not met: G3 blocked at preflight |
| 2 | G6-G11 and AC-P0-08 dispositioned | Not met |
| 3 | Constitution amendment `AI-IOS-AMEND-001` approved | Not met (draft) |
| 4 | Owner rulings on the G3 spec-gap register | Not met |

### Current precondition status (2026-12-05)

| # | Precondition | Current evidence | Verdict |
|---|---|---|---|
| 1 | P0 closed; G3 executed with real evidence | G3 staging apply+verify passed, but the holdout **failed** the owner C1 rule (IC -0.128, spread +0.005) | NOT MET |
| 2 | G6-G11 and AC-P0-08 dispositioned | G6-G11 recorded; AC-P0-08 Partial | NOT MET |
| 3 | Amendment `AI-IOS-AMEND-001` approved | Ratified 2026-12-08 (`ai-ios-constitution-amendment-2026-12-08.md`), rung 1 cap | MET |
| 4 | Owner rulings on the G3 register | Most recorded; D8 exposure disposition open | PARTIAL |

Approval packet: `ai-ios-migration-approval-packet-2026-12-05.md`. Migration is
**not ready for approval**; this record remains `draft_not_approved`.

## 3. Boundaries of the candidate

In scope: deterministic, point-in-time scores for the 8 AI-IOS dimensions, regime label, confidence, computed from versioned inputs through existing provider adapters; every run logged in the V0110 manifest ledger.

Out of scope: any LLM agent, knowledge graph, TradingView, identity-provider change, Kubernetes, Redis/DuckDB, committee workflow, portfolio actions, order execution, and the v4-v6 roadmap.

## 4. Open questions for Spec Kit `clarify`

1. Scoring method per dimension; the AI-IOS example (`71.2`, "Late Expansion", `0.84`) has no stated method.
2. Regime taxonomy and transition rules.
3. Definition and backtest of `confidence`.
4. Input sources, vintage handling, and licensing (existing `provider-terms-inventory-template.md`).
5. Relationship to the existing `src/crispdm/regime.py` `MacroState` and its neutral baseline.
6. How a Macro State output enters the manifest ledger and feeds `rule_scoring_v1` (or not).

## 5. Execution authority ceiling

Recommendations only. Live execution is not authorized and not in scope; see `AI-IOS-AMEND-001` section 3.

## 6. Non-claims

Approval of this record would not approve the AI-IOS document, create requirements, change P0 scope, or authorize implementation. It only permits starting `/speckit.specify` for one feature.
