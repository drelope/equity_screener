# M1 Review Checklist — owner approval recorded (CI PASS)

This artifact records the owner-supplied M1 review evidence. Release, tag, migration promotion, cutover, and performance claims remain blocked.

## 1. Scope and claims — review record

- [x] Review date: 2026-11-27
- [x] Candidate commit SHA: `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`
- [x] Candidate CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46188464459`
- [x] Owner-supplied CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46188464476` (Governance Validation)
- [x] Status recorded: CI PASS; M1 approval recorded; promotion, release, and tag blocked
- [x] No conditional GO, promotion, or release-ready claim is recorded
- [x] Owner approval was supplied by `drelope`; agent-generated rules were not substituted for owner approval

## 2. Task status — review record

- [x] T003 completed with approval date and named authority in `m1-decision-log-template.md`
- [x] T030 completed with DEC-008 approval by `drelope / project owner` on 2026-11-28
- [x] T042 completed with owner M1 ratification evidence
- [x] All non-approval-gated local tasks are complete
- [x] Recorded discrepancy: none affecting M1 CI PASS; DEC/UNK closure evidence remains due separately

## 3. Clean-checkout re-verification — review record

- [x] GitHub Actions ran on clean checkout of commit `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`
- [x] Locked installs from `requirements*.lock.txt` completed in CI
- [x] Closeout gate passed; record output: `pass_draft_not_promotion_grade`
- [x] Reproducibility enforcement passed; record output: `pass_local_enforcement`, `enforcement_claim=true`; `--require-enforced` now reports `pass_enforced` with no promotion claim
- [x] Candidate checker passed in CI
- [x] Lint/format passed in CI
- [x] Full pytest passed in CI; local equivalent: 2,080 passed, 3 skipped
- [x] Skipped tests are fixture-selection skips; no xfails were recorded

## 4. Guardrail integrity — review record

- [x] `promotion_grade=false`
- [x] `--require-promotion-grade` still fails
- [x] `--require-enforced` passes only with a complete DEC-008 approval record and local parity; it makes no promotion claim
- [x] Shared/production DSNs are refused by write helpers
- [x] Candidates remain outside `sql/migrations/`
- [x] No test was deleted, skipped, or loosened locally
- [x] No guardrail concern affects the M1 approval record

## 5. CI evidence — after external run

- [x] Full CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46188464459`
- [x] Owner-supplied Governance Validation run URL: `https://github.com/drelope/equity_screener/actions/runs/46188464476`
- [x] CI commit SHA: `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`
- [x] CI conclusion: success; all PR #11 checks passed
- [x] Test counts: full suite passed in CI; local equivalent 2,080 passed, 3 skipped
- [x] Skipped/xfailed tests: 3 fixture-selection skips locally; no xfails
- [x] CI SHA matches approved SHA
- [x] Recorded mismatches: none

## 6. Risks and exceptions — after evidence review

- [x] EX-001..EX-005 remain time-bounded with controls and expiry
- [x] DEC-001..DEC-007 closure evidence remains due; DEC-008 approval recorded on 2026-11-28
- [x] UNK-001..UNK-007 closure evidence remains due separately
- [x] No unbounded Critical exception affects the M1 approval record
- [x] Accepted risks: none newly accepted by this checklist
- [x] Rejected risks: none newly rejected by this checklist

## 7. Bias check — final review

- [x] Survivor-vs-PIT delta remains non-decision-grade pending RM-01
- [x] Adjustment/basis caveats remain required
- [x] Reports Center as-of and provenance has automated browser evidence for UNK-004; named human sign-off recorded by drelope / project owner on 2026-11-29 with fail-closed historical-report decision
- [x] Promotion benchmark/cost evidence remains incomplete
- [x] No new bias finding changes M1 CI PASS or approval evidence

## 8. Decision — project owner only

- [x] Approver name: drelope
- [x] Approver role: project owner / solo maintainer
- [x] Approval date: 2026-11-27
- [x] Approval label: M1 approval and CI PASS
- [x] Referenced commit SHA: `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`
- [x] Referenced CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46188464459`
- [x] Decision: approved; PR #11 merged as `1bbc3ee518a990cbf917b4966218c0710d880aae` after CI passed on evidence-record commit `3319ca7acb52b93f0eac562655070b3dc4ee852e`
- [x] Approval record location: `GOVERNANCE.md`, `docs/evidence/m1.md`, `docs/evidence/ci/m1-ci-evidence.md`, `docs/evidence/attestations/m1-attestation.md`
