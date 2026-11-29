# US4 Verification: Reproducible Runtime and Blocking Gates

**Feature**: `specs/001-p0-recovery/spec.md`

**Scope**: T030–T035 (P2)

**Status**: Approved DEC-008 lock enforcement and regression gates verified; container build proof failed and second-platform parity is unavailable, so AC-P0-09 remains blocked

## T030 — DEC-008 ratification

`decision-unknown-tracker.md` and `reproducibility-lock-policy-draft.md` record DEC-008 approval by `drelope / project owner` on 2026-11-28 for exact pins plus lock-file SHA-256, with separate runtime/dev locks. Per-package hashes are not used because the lock files contain exact pins but no hash column. The approval is reproducibility-only and makes no promotion, release, tag, cutover, or performance claim.

## T031 — Locked installs

- `.github/workflows/ci.yml` installs `requirements-dev.lock.txt` in lint, test, security, and reproducibility jobs; `pip-audit` uses `requirements.lock.txt`.
- `Dockerfile` copies and installs `requirements.lock.txt`; the unpinned pillow override was removed.
- Lock files parse with 220 pinned entries each.

## T032 — Dependency identity

`src/crispdm/run_manifest.py` records lock-file SHA-256 values, `lock_strategy=exact_pins_plus_lock_sha256`, `lock_strategy_version=1.0.0`, Python version, OS, and machine identity.

## T033 — Blocking regression gates

A `p0-regression-gates` CI job runs PIT/determinism guards, artifact-contract/promotion-gap guards, advertised dry-run guards, and clean-environment lock parity. These are blocking CI gates.

## T034 — Enforcement reporting

`scripts/check_reproducibility_enforcement.py` reports `pass_local_enforcement` with `enforcement_claim=true` when the local CI/Docker/manifest/policy checks pass for the approved DEC-008 record. `--require-enforced` now verifies the approval record and `pass_local_parity`, and reports `pass_enforced`; it still makes no promotion claim.

## T035 — Clean-environment parity

`scripts/check_clean_environment_parity.py` verifies both lock files parse, have matching pin sets (220 each), and produce stable lock identity metadata. Local result: `pass_local_parity`. A fresh native `docker build` from subject commit `f83a8d1` installed all 220 lock pins successfully but failed at the OpenBB prebuild step (`Failed to import extensions. Are any installed?`); `docker buildx` is unavailable, so no second-platform clean build was exercised. Evidence: `container-build-proof-attempt-2026-11-28.json`.

## US4 checkpoint

Approved local runtime identity, CI/Docker lock enforcement, and blocking gates are verified. The container build proof failed at OpenBB prebuild and cross-platform clean-build parity was not exercised; full AC-P0-09 closure remains blocked.
