# M1 External Evidence Steps (CI PASS)

Status: **CI PASS** — owner-supplied M1 approval and passing CI evidence are recorded for the exact approved SHA. Release, tag, migration promotion, cutover, and performance claims remain blocked.

## Current local state

- Branch: `fix/remove-m1-approval-claims`
- Approved commit: `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`
- Repository: https://github.com/drelope/equity_screener
- Approval date: `2026-11-27`
- Approver name: `drelope`
- CI run URL (owner-supplied, Governance Validation): `https://github.com/drelope/equity_screener/actions/runs/46188464476`
- CI run URL (full CI workflow): `https://github.com/drelope/equity_screener/actions/runs/46188464459`
- Approved SHA: `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`

## Completed steps

- [x] 1. Project owner pushed the branch, or explicitly authorized the agent to push.
- [x] 2. CI ran on the exact commit SHA being approved.
- [x] 3. Passing CI run URLs were captured and validated.
- [x] 4. The exact commit SHA approved by the CI runs was confirmed.
- [x] 5. The approver name was supplied.
- [x] 6. Approver name, CI run URLs, and approved SHA were recorded in `GOVERNANCE.md`, `docs/speckit-recovery/06-execution-prep/m1-decision-log-template.md`, and `docs/speckit-recovery/08-implementation-validation/p0-acceptance-evidence-tracker.md`.
- [x] 7. The evidence index and closeout, governance, reproducibility, candidate, lint/format, and full-suite checks were refreshed.
- [x] 8. The record was committed locally.
- [x] 9. Merge was explicitly authorized only after a fresh CI run on the evidence-record commit succeeds.
- [x] 10. Fresh CI passed on evidence-record commit `3319ca7acb52b93f0eac562655070b3dc4ee852e`.
- [x] 11. PR #11 merged to `main` as `1bbc3ee518a990cbf917b4966218c0710d880aae`; post-merge CI run `46192761808` succeeded.

## Gate invariants

- The repository URL is not a CI run URL.
- CI run URLs reference the exact approved commit SHA.
- The previously committed rejected CI PASS claim was corrected in a new commit; history was not rewritten.
- `promotion_grade` remains `false`.
- M1 approval and CI status are recorded; release, tag, migration promotion, cutover, and performance claims remain BLOCKED.
