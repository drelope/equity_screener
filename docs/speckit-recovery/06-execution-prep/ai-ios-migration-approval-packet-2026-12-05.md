# AI-IOS Migration Approval Packet (DRAFT — not approved)

status: draft_pending_owner_input
date: 2026-12-05
scope_record: ai-ios-scope-decision-record-draft.md
constitution_amendment: ai-ios-constitution-amendment-2026-12-08.md
traceability: ../09-future-vision/AI-IOS-traceability.md
execution_authority_ceiling: rung 1 (recommendations only)
promotion_claim: false

This packet prepares the owner decisions needed before any AI-IOS migration. It
approves nothing and changes no requirement. The AI-IOS document remains a
non-normative future reference.

## 1. Precondition matrix (current)

| # | Precondition for promoting any AI-IOS section | Current evidence | Verdict |
|---|---|---|---|
| 1 | P0 closed; G3 executed with real evidence | G3 staging V0110/V0111 apply+verify PASS, but holdout acceptance under C1 is **FAIL** (mean rank IC -0.128, net spread +0.005) | **NOT MET** |
| 2 | G6-G11 and AC-P0-08 dispositioned | G6-G11 authorizations recorded; AC-P0-08 remains Partial (production integration and final review pending) | **NOT MET** |
| 3 | Constitution amendment `AI-IOS-AMEND-001` approved | Ratified 2026-12-08 by drelope / project owner; AI-01..AI-05 and rung 1 cap recorded in `ai-ios-constitution-amendment-2026-12-08.md` | **MET** |
| 4 | Owner rulings on the G3 spec-gap register | Most rulings recorded; D8 exposure disposition (accept partial report vs require full SPX inputs) remains open | **PARTIAL** |

**Result: AI-IOS migration is NOT READY for approval.**

## 2. What is already prepared

- Scope proposal: promote only Section 7 (Macro State Engine) to candidate
  `003-macro-state-engine`; every other section stays reference-only.
- Constitution amendment text: AI-01 reproducible agent runs, AI-02 human
  approval, AI-03 no autonomous change, AI-04 holdout integrity, AI-05
  provenance; execution ladder capped at rung 1.
- Traceability map of all 24 AI-IOS sections against P0.

## 3. Owner decisions, in order

### Decision A — disposition of the scope promotion

Recommended (keeps governance honest):

> I, drelope, project owner, keep AI-IOS reference-only and record no scope promotion on 2026-12-05 because the G3 holdout failed C1 and AC-P0-08 remains partial.

Alternative override (only with explicit residual-risk acceptance):

> I, drelope, project owner, accept the AI-IOS residual risk and promote Section 7 Macro State Engine to candidate feature 003-macro-state-engine on 2026-12-05 despite the unmet preconditions.

### Decision B — constitution amendment (optional, can precede scope promotion)

> I, drelope, project owner, ratify AI-IOS-AMEND-001 principles AI-01 through AI-05 with execution authority capped at rung 1 on 2026-12-05.

Before B can be recorded, the owner must map the affected GP-/CM- rule IDs and
name the approving authority in the amendment record.

**Recorded 2026-12-08:** Decision B completed. The owner ratified AI-01..AI-05
with the proposed rule-ID mapping, named authority `drelope / project owner`,
and rung 1 execution ceiling. See `ai-ios-constitution-amendment-2026-12-08.md`.

### Decision C — exposure disposition

> I, drelope, project owner, accept the partial exposure report (sector complete, market-cap portfolio-only, factor benchmark blocked) for G3 documentation on 2026-12-05.

or

> I, drelope, project owner, require full SPX sector, market-cap, and factor exposures before any AI-IOS or G3 acceptance decision on 2026-12-05.

## 4. Constraints that remain

- No LLM agent, knowledge graph, TradingView, identity-provider change,
  Kubernetes, Redis/DuckDB, committee workflow, portfolio action, or order
  execution is in scope.
- Rungs 2-5 of the execution ladder stay blocked.
- A failed holdout must not be reused or tuned against.

## 5. Non-claims

No AI-IOS section is promoted, no constitution rule is changed, and no
implementation, agent, integration, execution, promotion, release, or AC closure
is authorized by this packet.
