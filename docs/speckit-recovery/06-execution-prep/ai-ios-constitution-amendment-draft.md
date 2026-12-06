# AI-IOS Constitution Amendment (DRAFT, not approved)

| Field | Value |
|---|---|
| Amendment | AI-IOS-AMEND-001 |
| Status | draft_not_approved |
| Named authority | PENDING_OWNER_INPUT |
| Date | PENDING_OWNER_INPUT |
| Process | `.specify/memory/constitution.md` section 5 (named authority, date, rationale, affected rule IDs, migration plan; log in `m1-decision-log-template.md`) |
| Affected rule IDs | PENDING (new group AI-xx; to be mapped against existing GP-/CM- rules by the owner) |

## Rationale

AI-IOS introduces non-deterministic components (LLM agents) and, long term, possible portfolio actions. Existing rules (reproducible promotion decisions, versioned holdouts, post-hoc invalidation) assume deterministic, reviewable runs. These principles keep that guarantee if AI-IOS work is ever adopted.

## 1. Proposed principles

- **AI-01 Reproducible agent runs.** Any model-assisted output MUST be recorded in the run manifest ledger with model identifier and version, prompt hash, input hashes, parameters (including seed where supported), and output hash. Unrecorded outputs MUST NOT feed any evidence, score, or recommendation.
- **AI-02 Human approval.** A named human MUST approve every consequential action. No agent consensus substitutes for it.
- **AI-03 No autonomous change.** Agents MUST NOT change model versions, weights, thresholds, policies, or committee composition without a recorded human decision and, where a holdout applies, a new freeze.
- **AI-04 Holdout integrity.** Agents MUST NOT read frozen holdouts except through the approved evaluation protocol (DEC-002).
- **AI-05 Provenance on outputs.** Every recommendation MUST cite the manifest `run_id`s it depends on and state `promotion_grade` honestly.

## 2. Role-separation requirement

Until independent role separation exists, single-signer approvals (currently waived for documentation only) MUST NOT be used to satisfy AI-02 for anything beyond recommendations.

## 3. Execution authority ladder

Output authority is capped at the highest approved rung. Each rung needs its own recorded owner decision; none is granted by this amendment.

1. Recommendations only (human acts outside the system).
2. Paper trading (simulated orders, measured track record).
3. Compliance/regulatory review (advisory vs. discretionary status in the applicable jurisdiction).
4. Live orders, human approval on every order.
5. Live orders within hard limits (position, loss, kill switch, credential controls).

Rungs 3-5 are BLOCKED. The current ceiling is rung 1.

## 4. Migration plan

No existing artifact changes. Applies only to new AI-IOS features; each feature spec must include a constitution check against AI-01..AI-05.

## 5. Non-claims

Draft only. Not ratified; changes no current rule; authorizes no implementation, agent, integration, or execution.
