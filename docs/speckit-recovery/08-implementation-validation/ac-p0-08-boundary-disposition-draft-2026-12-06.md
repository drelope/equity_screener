# AC-P0-08 Integration Boundary Disposition (DRAFT — owner decision required)

schema: owner_decision_record/v1
status: draft_pending_owner_input
date: 2026-12-06
approver: PENDING_OWNER_INPUT
approver_role: project owner
promotion_claim: false

## Context

- AC-P0-08 is Partial. Recorded boundary (2026-11-29, drelope): offline scaffolding plus non-prod read-only tests; live provider calls, real MCP transport, production writes, migration promotion, and AC-P0-08 closure remain out of scope.
- Evidence exists for run-keyed manifest/outputs, Reports Center provenance/export, fail-closed historical behavior, isolated candidate DB/CLI, and offline provider-integration adapters.

## Decision required (choose one)

### Option A — Confirm boundary sufficient (keep AC-P0-08 Partial)
> I, drelope, project owner, confirm the existing AC-P0-08 offline/non-prod boundary is sufficient for now on <DATE>; AC-P0-08 remains Partial and no production integration or closure is claimed.

### Option B — Scope production integration evidence
> I, drelope, project owner, authorize scoping production run-keyed integration evidence for AC-P0-08 on <DATE> (real providers, real MCP transport/approval, and production API/pipeline tests), with no promotion or closure implied until evidence passes.

## Constraints
- No live provider calls, credentials, real MCP transport, or production writes without explicit recorded authorization.
- No AC-P0-08 closure claim from this draft.
