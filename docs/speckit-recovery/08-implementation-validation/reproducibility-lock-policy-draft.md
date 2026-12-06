# Reproducibility / Lock Policy (RM-06, DEC-008 approved)

| Field | Value |
|---|---|
| Date | 2026-11-16 |
| Status | **Approved by drelope / project owner on 2026-11-28; owner-approved lock amendment on 2026-11-29** — exact pins plus lock-file SHA-256; non-promotion scope only |
| Scope | Dependency/runtime lock artifacts, CI hooks, manifest linkage |

## Current artifacts
- `requirements.txt`, `requirements-dev.txt`: human-maintained dependency intent (current install inputs; dev pins `pytest`, `ruff`, `pip-audit`).
- `requirements.lock.txt`: approved exact-pin runtime lock; identity is the file SHA-256 plus exact package pins. No per-package hashes are used.
- `requirements-dev.lock.txt`: approved exact-pin development/CI lock; identity is the file SHA-256.
- `scripts/check_reproducibility_locks.py`: validates lock file presence and pinned-entry parseability (scaffolding check).
- `.github/workflows/ci.yml`: added non-blocking `reproducibility` job to run lock check and dry-run lock resolution.
## DEC-008 approval record

| Field | Value |
|---|---|
| Status | Approved as proposed |
| Approver / authority | drelope / project owner |
| Decision date | 2026-11-28 |
| Evidence reference | Owner decision recorded in session; green main CI run `https://github.com/drelope/equity_screener/actions/runs/46196055241` on merge commit `ddf3817433d3241763322849b551274d397be74f`. |
| Original approved scope | Exact pins in `requirements.lock.txt` and `requirements-dev.lock.txt` (220 entries each), whole-file lock SHA-256 identity `1cd66f9cfa28490407821bf4948c5e366e7fd9a64ab897502c92fd4315c6cfcd`, no per-package hashes, local/CI/Docker enforcement. |
| Current approved scope | Exact pins in `requirements.lock.txt` and `requirements-dev.lock.txt` (224 entries each), whole-file lock SHA-256 identity `fd08d6360a27a976ca57451d25db557b75c7ee484d5a75fd86abd9e296e8c8fa`, no per-package hashes, local/CI/Docker enforcement. |
| Non-promotion scope | No promotion claim: reproducibility enforcement only; this approval does not authorize release, tag, migration promotion, cutover, or performance claims. |

## Owner-approved lock amendment (2026-11-29)

| Field | Value |
|---|---|
| Status | Owner-approved lock amendment |
| Approver / authority | drelope / project owner |
| Decision date | 2026-11-29 |
| Approved change | Add `openbb-economy==1.6.2`, `openbb-equity==1.6.2`, `openbb-etf==1.6.2`, and `openbb-fixedincome==1.6.2` to both lock files; strengthen the Dockerfile OpenBB prebuild assertion to require a generated extensions module, non-empty `paths`, and non-empty `routers`. |
| Rationale | `openbb-core` ships no routes; the prior Tiingo-only lock produced an empty SDK. The four router extensions correspond to namespaces used by the application. |
| Evidence reference | `container-build-proof-attempt-2026-11-28.json` records the failed proof; `container-build-proof-fix-2026-11-28.json` records the passing native build. |
| Non-promotion scope | No promotion claim: the amendment covers reproducibility enforcement and container build proof only; release, tag, migration promotion, cutover, and performance claims remain blocked. |

## Known gaps / decisions required (DEC-008)

- Approved format: plain pinned requirements files with SHA-256 identity and separate runtime/dev locks; per-package hashes are not used under DEC-008.
- Hash policy: no per-package hashes; verify lock file SHA-256 and record it in manifests.
- Enforce locked installs in CI and Docker; local/dev workflow must use the same lock files.
- Capture lock hashes, strategy version, Python version, OS, and machine identity in run manifests.
- Reconcile `requirements.txt` (largely unpinned) and large environment freeze (includes platform/CUDA-specific packages) with deployable runtime images.

## Enforcement gap checker (2026-11-16)

`scripts/check_reproducibility_enforcement.py` is a read-only reporter. It checks that lock files parse, that CI/Docker do not install from unpinned `requirements*.txt`, that lock-file scaffolding runs in CI, that the manifest code captures lock hashes, that the Compose Postgres image is digest-pinned, and that this policy records the approved DEC-008 strategy.

```bash
python3 scripts/check_reproducibility_enforcement.py
python3 scripts/check_reproducibility_enforcement.py --json
python3 scripts/check_reproducibility_enforcement.py --require-enforced
```

After US4 enforcement, CI and Docker install from lock files. Local clean-environment parity reports `pass_local_parity`; `--require-enforced` records an enforcement claim for the approved strategy only and still makes no promotion, release, tag, cutover, or performance claim.

## Non-claims
- No cross-platform guarantee beyond the exercised `linux/amd64` and `linux/arm64` builds, no AC-P0-wide closure, and no promotion, release, tag, cutover, or performance claim is made. The amended lock passes native and second-platform container build proofs with matching OpenBB SDK metadata.
