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
- PR #11 merge: completed on 2026-11-28 as merge commit `1bbc3ee518a990cbf917b4966218c0710d880aae`; all PR checks passed on evidence-record commit `3319ca7acb52b93f0eac562655070b3dc4ee852e`; post-merge CI run `https://github.com/drelope/equity_screener/actions/runs/46192761808` succeeded on `main`.
- Status: M1 approval and CI PASS recorded. The owner explicitly authorized the follow-up evidence commit, CI re-run, and conditional merge; the conditional merge was completed after passing CI. Release, tag, migration promotion, cutover, and performance claims remain BLOCKED.

DEC-008 approval record (reproducibility enforcement only)
- Approver / authority: drelope / project owner
- Approval date: 2026-11-28
- Evidence: `docs/speckit-recovery/08-implementation-validation/reproducibility-lock-policy-draft.md`; green main CI run `https://github.com/drelope/equity_screener/actions/runs/46196055241`; merge commit `ddf3817433d3241763322849b551274d397be74f`; lock SHA-256 `1cd66f9cfa28490407821bf4948c5e366e7fd9a64ab897502c92fd4315c6cfcd`.
- Scope: exact pins plus whole-file lock SHA-256, no per-package hashes, local/CI/Docker enforcement.
- Owner-approved lock amendment (2026-11-29): `drelope / project owner` approved adding four OpenBB router pins and strengthening the Dockerfile OpenBB prebuild assertion; current lock SHA-256 `fd08d6360a27a976ca57451d25db557b75c7ee484d5a75fd86abd9e296e8c8fa`. Native `linux/amd64` and second-platform `linux/arm64` container build proofs passed; release/tag/promotion/cutover remain blocked.
- Post-implementation CI: merge commit `ad289fc` passed all checks in full CI run `https://github.com/drelope/equity_screener/actions/runs/46200096395` and Governance Validation run `https://github.com/drelope/equity_screener/actions/runs/46200096527` on 2026-11-28.
- Owner-amended lock CI: merge commit `fe48eff` passed all eight checks in full CI run `https://github.com/drelope/equity_screener/actions/runs/46211888276` and Governance Validation run `https://github.com/drelope/equity_screener/actions/runs/46211888411` on 2026-11-29; native `linux/amd64` and Buildx/QEMU `linux/arm64` container builds produced matching non-empty OpenBB SDK metadata, completing AC-P0-09 reproducibility evidence without a promotion claim.
- Boundary: no promotion, release, tag, migration promotion, cutover, or performance claim.

UNK-004 runtime evidence record (automated browser only)
- Automated headless AppTest and Chromium/Playwright verification passed on 2026-11-29 against isolated non-production DB port 55439; evidence: `docs/speckit-recovery/08-implementation-validation/unk004-ui-runtime-verification-2026-11-29.json` plus screenshots, downloaded report, raw browser observations, and headless probe log.
- Scope: latest-context provenance, exported report metadata, and historical fail-closed UI behavior. No shared/production DB writes were attempted.
- Evidence merge `f823fa4032f32faa9e371c510102285f0f345c29` passed all eight checks: full CI `https://github.com/drelope/equity_screener/actions/runs/46222021853` and Governance Validation `https://github.com/drelope/equity_screener/actions/runs/46222021839`.
- Boundary: named human UNK-004 sign-off, contract approval, DB/API tests, full AC-P0-08 closure, and promotion remain pending.
