# GOVERNANCE.md — owner-supplied M1 approval recorded (CI PASS)

M1 approval authority
- Approver: drelope
- Delegate: none (single-person project)
- Independent reviewer: none available
- Approval label: self-approved, no independent review
- Approval must reference: commit SHA + CI run URL
- Agents and git identities cannot approve
- Approval record location: `GOVERNANCE.md`, `docs/evidence/m1.md`, `docs/evidence/ci/m1-ci-evidence.md`, `docs/evidence/attestations/m1-attestation.md`, `docs/speckit-recovery/06-execution-prep/m1-decision-log-template.md`, `docs/speckit-recovery/08-implementation-validation/p0-acceptance-evidence-tracker.md`, `docs/speckit-recovery/08-implementation-validation/execution-log.md`

M1 approval record (supersedes commit `86f6a59`; new commit, no history rewrite):
- approver name: drelope
- approval date: 2026-11-27
- repository: https://github.com/drelope/equity_screener
- CI run URL (owner-supplied, successful Governance Validation run): https://github.com/drelope/equity_screener/actions/runs/46188464476
- CI run URL (full CI workflow, successful on the approved SHA): https://github.com/drelope/equity_screener/actions/runs/46188464459
- approved SHA: e6c3bd234afb484fdeb1b66f79060c4f320c5baa
- Observed CI: all PR #11 checks passed on the approved SHA; the owner-supplied run is the Governance Validation workflow, and the full CI workflow run is recorded separately.
- Status: M1 approval and CI PASS recorded. The owner explicitly authorized the follow-up evidence commit, CI re-run, and conditional merge; release, tag, migration promotion, cutover, and performance claims remain BLOCKED.
