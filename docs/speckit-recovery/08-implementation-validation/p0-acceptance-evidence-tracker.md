# P0 Acceptance Evidence Tracker

| Field | Value |
|---|---|
| Scope | `AC-P0-01..11` from `validation-plan.md` |
| Date | 2026-11-18 |
| Updated | 2026-11-29 |
| Status | **M1 approval, CI PASS, DEC-008, AC-P0-09 reproducibility evidence, UNK-004 automated browser evidence with named owner sign-off and fail-closed historical decision, and isolated candidate run-keyed DB/CLI evidence recorded; broader P0 AC closure remains partial; promotion blocked** |
| Claim boundary | Local implementation scaffolding and validation are complete. M1 approval and CI evidence are recorded for the exact approved SHA; no AC closure, promotion, or production cutover is authorized |

## Overall status

| Category | Count |
|---|---:|
| Fully verified | 2 |
| Partial local evidence | 7 |
| Not verified / blocked | 2 |
| External gates required | DEC/UNK closure evidence except DEC-008 and UNK-004 sign-off/decision, production API/integration run-keyed tests, controlled recompute/benchmark evidence. Named M1 approval, DEC-008 approval, external CI evidence, automated UNK-004 browser evidence with named owner sign-off and fail-closed historical decision, and isolated candidate DB/CLI run-keyed evidence are recorded below. |

## Acceptance criteria

| AC | Requirement | Current local evidence | Status | Missing acceptance evidence | Owner / next action |
|---|---|---|---|---|---|
| AC-P0-01 | Fixed `as_of` returns identical PIT-eligible universe across reruns | `us1-verification-2026-11-18.md`; `pit.py` as-of helpers; `pit-delta-2026-11-18.md` proxy | Partial | Approved membership backfill, fixed-as_of rerun evidence, current-state-change comparison | Quant/Data Lead after RM-01 readiness |
| AC-P0-02 | PIT recomputes reproduce historical universe/scores | V0107 candidate structure; synthetic backfill rehearsal; proxy delta only | Not verified / blocked | Controlled recompute log and diff report from approved PIT inputs | Quant/Data Lead; resolve UNK-003 |
| AC-P0-03 | No feature/signal uses data with `available_at > as_of` | V0108 timing columns; readiness checks; PIT draft metadata | Partial | Consumer cutover to availability gates, leak regression tests, golden late/amended filing cases | Data Engineering; resolve UNK-001/002 and DEC timing basis |
| AC-P0-04 | Adjusted series/total-return correct for split/dividend cases | Adjustment/dividend audits; `pit-delta` caveat posture | Not verified / blocked | Golden split/dividend cases, continuity checks, canonical basis decision | Data/Quant; resolve UNK-001/002 |
| AC-P0-05 | Deterministic batch dedupe; NULL date preservation; evidence retained | `scripts/populate_dividend_data.py` local tests; isolated duplicate-key/NULL-overwrite evidence | Partial | Approved precedence/key/feed-evidence contract and production-path validation | Data Engineering; close UNK-005 |
| AC-P0-06 | Ex-dividend/adjustment outputs carry basis/caveat labels | Report/caveat labels and manifest draft fields | Partial | UI/API/report assertions tied to approved basis policy | Product/Quant/App Lead |
| AC-P0-07 | Material runs produce immutable manifests with required fields | `run_manifest.py`, ledger candidates, opt-in persistence, 2,080 local tests, prepared V0110/V0111 promotion approval package, role mapping approved as proposed, multi-role sign-offs recorded by `drelope` at 2026-11-29T09:10:20Z with explicit independence limitation, owner waiver recorded at 2026-11-29T09:42:14Z for documentation only | Partial | Applied immutable DB ledger/role model, production integration tests, implemented role separation | Platform/Data; close V0110/V0111 promotion gates |
| AC-P0-08 | Scores/reports/AI outputs run-keyed and Reports Center provenance visible | `output_store.py`, dashboard as-of selector, static UI verification, automated Chromium/Playwright browser proof of provenance/export/historical fail-closed behavior on isolated DB, named owner sign-off and fail-closed historical decision, isolated V0110/V0111 candidate DB/CLI proof of run-keyed persist/read-back/integrity/idempotency/append-only behavior, offline provider-integration API/CLI/tool evidence for `score`/`report`/`ai_analysis` run-keyed outputs | Partial | Production API/pipeline integration tests with real providers, MCP server integration, and V0110/V0111 promotion approval | App/UI Lead and Platform/Data; close remaining evidence gates |
| AC-P0-09 | Locked reproducible install/build in local/CI/Docker | DEC-008 approved 2026-11-28 and amended by owner on 2026-11-29; exact pins + lock SHA-256 enforced locally/CI/Docker, `pass_local_parity`, `pass_enforced`; owner-approved 224-pin lock and strengthened Dockerfile gate passed native `linux/amd64` and Buildx/QEMU `linux/arm64` builds with matching `3` paths and `2` routers; amended-lock CI passed all eight checks on `fe48eff` | Verified (reproducibility scope) | None for AC-P0-09 reproducibility; promotion and other AC-P0 gates remain blocked | Platform/DevOps; retain cross-platform evidence |
| AC-P0-10 | Frozen holdout, versioned policy, cost/exposure-matched benchmark enforced | Draft promotion contract; DEC-002/003/005 approved as proposed by `drelope / project owner` on 2026-11-29T07:33:46Z; DEC-004 outcome approved by `drelope` as DEC-004 Quant approver on 2026-11-29T09:10:20Z; named gaps; checker fails closed | Partial / blocked | Holdout freeze evidence, cost model values, exposure-matched benchmark construction, gross/net metrics, and DEC-002/003/004/005 closure evidence | Quant Research; close DEC-002/003/004/005 evidence packages |
| AC-P0-11 | Regression suite passes in CI | PR #11 full CI workflow passed on exact SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`; 2,080 passed, 3 skipped locally | Verified in CI | No CI evidence gap for the approved SHA | Platform/DevOps |

## Required external evidence package

1. Approver name `drelope`; approval date `2026-11-27`; approved SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`; owner-supplied CI run URL recorded.
2. DEC-001..007 and UNK-001..007 closure evidence or approved exceptions; DEC-008 is approved with authority/date/evidence.
3. Automated browser Reports Center verification (`unk004-ui-verification-checklist.md`, `unk004-ui-runtime-verification-2026-11-29.json`); named human sign-off recorded by `drelope / project owner` on 2026-11-29 with fail-closed historical decision.
4. Passing CI evidence: full CI workflow `https://github.com/drelope/equity_screener/actions/runs/46188464459`; owner-supplied Governance Validation run `https://github.com/drelope/equity_screener/actions/runs/46188464476`; both runs succeeded on the approved SHA. The earlier failed URL was rejected and is not a passing baseline.
5. Controlled PIT recompute, survivor-vs-PIT delta, and approved basis decisions.
6. Frozen holdout, acceptance-policy version, cost model, exposure-matched benchmark, and net-return evidence.
7. Final AC review with named approver and decision date.

## External-evidence availability check (updated 2026-11-28)

| Gate | Check | Result | Consequence |
|---|---|---|---|
| Named M1 approver | Supersedes `86f6a59` | drelope approved on 2026-11-27 for SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa` | M1 approval recorded; release and tag remain blocked without separate authorization |
| External CI | Full workflow and owner-supplied run | Repository `https://github.com/drelope/equity_screener`; full CI `46188464459`; owner-supplied Governance Validation `46188464476`; all checks passed on exact SHA | AC-P0-11 verified; no promotion or AC-wide closure inferred |
| Branch publication | `gh pr view 11` | PR #11 was open, mergeable, and clean on `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`; it was later merged as `1bbc3ee518a990cbf917b4966218c0710d880aae` | Owner authorized evidence-record commit, CI re-run, and conditional merge; merge completed after passing CI |
| Post-merge CI | `gh api .../check-runs` on `main` | All checks passed on merge commit `1bbc3ee518a990cbf917b4966218c0710d880aae`; run `46192761808` | Confirms merged `main` state; no promotion or AC-wide closure inferred |
| DEC-008 approval | `drelope / project owner`, 2026-11-28 | Exact pins plus lock-file SHA-256 approved; `pass_local_parity`; green main CI `46196055241` on `ddf3817433d3241763322849b551274d397be74f`; post-implementation CI `46200096395` and Governance Validation `46200096527` passed on merge commit `ad289fc` | Reproducibility enforcement recorded; no promotion, release, tag, cutover, or performance claim |
| UNK-004 automated UI verification | Chromium headless shell 159.0.8154.6 / Playwright 1.65.2, 2026-11-29 | Local non-prod Streamlit at `http://127.0.0.1:8502/dashboard` on isolated DB port 55439; HTTP 200; provenance/export and historical fail-closed checks passed; screenshots/report/log recorded | Runtime UI evidence recorded; no named human sign-off and no full AC-P0-08 closure inferred |
| UNK-004 evidence post-merge CI | `main` merge commit `f823fa4032f32faa9e371c510102285f0f345c29` | Full CI `https://github.com/drelope/equity_screener/actions/runs/46222021853` and Governance Validation `https://github.com/drelope/equity_screener/actions/runs/46222021839`; all eight checks passed | CI evidence recorded for the evidence merge; no broader AC-P0 closure, promotion, release, tag, or cutover inferred |
| Isolated run-keyed candidate DB validation | Disposable Docker Postgres `postgres:17-alpine` on 127.0.0.1:55449, working tree on `789dc2f` | V0110/V0111 apply→verify→rollback passed; opt-in persist wrote 1 manifest/3 output refs; idempotent rerun inserted 0; conflict exit 1; read-back returned matching hash and 3 outputs; integrity passed before/after; UPDATE/DELETE blocked with SQLSTATE 23000 | Candidate/CLI evidence only; no production API wiring, promotion, role/retention approval, AC-P0-08 closure, or named human sign-off inferred |
| Run-keyed ledger evidence post-merge CI | `main` merge commit `89855e3` | Full CI `https://github.com/drelope/equity_screener/actions/runs/46225633334` and Governance Validation `https://github.com/drelope/equity_screener/actions/runs/46225633292`; all eight checks passed | CI evidence recorded for the evidence merge; no broader AC-P0 closure, promotion, release, tag, cutover, or production API/pipeline evidence inferred |
| UNK-004 named human sign-off and historical decision | `drelope / project owner`, 2026-11-29T04:57:24Z | Reviewed automated browser evidence, signed off in `unk004-ui-verification-checklist.md`, and approved fail-closed historical-report behavior annotated in `reports-center-asof-contract-draft.md`; runtime JSON updated accordingly | UNK-004 sign-off/decision recorded; no production API/pipeline evidence, AC-P0-08 closure, migration promotion, or historical report generation capability claimed |
| Isolated provider-integration API/CLI/tool evidence | `provider-integration-isolated-evidence-2026-11-29.json` | Deterministic offline adapters for OpenBB, TradingView, SEC EDGAR, FRED, News, and credit ratings; guarded API routes, pipeline CLI dry-run/write/rerun, and in-app Tool framework registrations exercised on temporary output roots only; full suite `2098 passed, 3 skipped` | Offline adapter evidence only; no live provider calls, credentials, MCP server, production writes, promotion, or AC-P0-08 closure claimed |
| Isolated provider-integration CI evidence | `main` merge commit `a8f98d0` | Full CI `https://github.com/drelope/equity_screener/actions/runs/46233393661` and Governance Validation `https://github.com/drelope/equity_screener/actions/runs/46233393651`; all eight checks passed | CI evidence for offline scaffolding only; no live provider calls, MCP server, promotion, release, tag, cutover, production API writes, or AC-P0-08 closure inferred |
| AC-P0-08 integration boundary decision | `drelope / project owner`, 2026-11-29T06:50:17Z | Approved offline scaffolding plus non-prod read-only tests as the integration boundary; live provider calls, real MCP transport, production writes, migration promotion, and AC-P0-08 closure remain out of scope | Boundary decision recorded; production integration evidence, live provider contracts/credentials, real MCP approval, V0110/V0111 promotion gates, and final AC review remain pending |
| V0110/V0111 promotion approval package | `v0110-v0111-promotion-approval-package-draft-2026-11-29.md` and `.json` | Candidate hashes, rollback hashes, gate status, approved-as-proposed role/grant, retention, and incident boundaries, migration checklist, residual risks, named sign-offs, and documentation-only separation waiver recorded; candidates remain outside `sql/migrations` and not applied | Prepared only; DEC-002/003/004/005 closure evidence, role/grant application, retention implementation, incident implementation, implemented separation evidence, production run-keyed integration evidence, and separately authorized promotion remain pending; no promotion readiness claimed |
| DEC-002/003/005 owner decision | `drelope / project owner`, 2026-11-29T07:33:46Z | Approved the proposed holdout, acceptance-policy versioning, and rule-default promotion-gate outcomes; recorded in `dec-002-003-005-owner-decision-2026-11-29.md`, decision tracker, M1 log, and promotion package | Decision outcomes recorded only; closure artifacts, retention, incident, migration promotion, and final AC closure remain pending |
| Role/grant policy owner decision | `drelope / project owner` and DBA, 2026-11-29T07:59:33Z | Approved direct deployment role mapping and V0112 role/grant candidate as proposed; recorded in `role-grant-policy-owner-decision-2026-11-29.md`, policy template, policy draft, and promotion package | Decision only; no role provisioned, no grant applied, no candidate promoted; retention implementation, incident, migration promotion, and final AC closure remain pending |
| Retention policy owner decision | `drelope / project owner`, 2026-11-29T08:18:33Z | Approved minimum 2555 days, legal hold, and approved export-then-drop purge with approval and dual control; recorded in `retention-policy-owner-decision-2026-11-29.md`, policy template, policy draft, and promotion package | Decision only; no retention job, legal hold, or purge implemented or authorized; incident implementation, migration promotion, and final AC closure remain pending |
| Incident response owner decision | `drelope / project owner`, 2026-11-29T08:38:24Z | Approved break-glass runbook and V0113 governance-event candidate as proposed; recorded in `incident-response-owner-decision-2026-11-29.md`, `incident-response-runbook-draft-2026-11-29.md`, policy template, policy draft, and promotion package | Decision only; no incident log, trigger bypass, export job, or candidate applied; migration promotion and final AC closure remain pending |
| Multi-role sign-off and DEC-004 decision | `drelope`, explicitly signing all six capacities, 2026-11-29T09:10:20Z | Self-declared project owner/final AC, DBA, Platform/DevOps, Security, Governance/Quant, and DEC-004 Quant approval; approved DEC-004 proposed outcome; recorded in `multi-role-signoff-dec-004-owner-decision-2026-11-29.md`, decision tracker, M1 log, promotion package, gate contract, and policy template | Sign-offs and decision outcome only; independent separation, DEC closure evidence, migration promotion, and AC closure remain pending |
| Multi-role sign-off evidence post-merge CI | `main` merge commit `bf0796c12e735d8591a96a8e03e942ba42966180` | Full CI `https://github.com/drelope/equity_screener/actions/runs/46248165180` and Governance Validation `https://github.com/drelope/equity_screener/actions/runs/46248165254`; all eight checks passed | CI evidence for documented sign-offs only; no implementation, closure evidence, AC closure, promotion, release, tag, cutover, or performance claim inferred |
| Single-signer separation waiver | `drelope / project owner`, 2026-11-29T09:42:14Z | Accepted the single-signer multi-role sign-off for documentation purposes only; recorded in `single-signer-separation-waiver-owner-decision-2026-11-29.md`, decision tracker, blocked-items tracker, promotion package, and execution log | Waiver only; no independent review, separation implementation, DEC closure evidence, migration promotion, or AC closure created |

## Owner-supplied inputs (recorded)

| Field | Value | Status |
|---|---|---|
| approver name | drelope | Supersedes `86f6a59`; no history rewrite |
| approval date | 2026-11-27 | Recorded by owner |
| repository | https://github.com/drelope/equity_screener | Repository URL |
| CI run URL (full workflow) | https://github.com/drelope/equity_screener/actions/runs/46188464459 | Successful on approved SHA |
| CI run URL (owner-supplied) | https://github.com/drelope/equity_screener/actions/runs/46188464476 | Successful Governance Validation run on approved SHA |
| approved SHA | e6c3bd234afb484fdeb1b66f79060c4f320c5baa | Exact commit SHA approved by owner |

## Non-claims

- This tracker records M1 approval and CI PASS for the exact SHA above; it does not close all AC-P0 criteria or authorize promotion.
- Migration promotion, production cutover, release, tag, and performance claims remain blocked.
- It records UNK-004 human sign-off explicitly but does not convert local scaffolding, automated browser checks, or isolated candidate DB/CLI validation into production API evidence, external acceptance evidence, or full AC-P0-08 closure.
- DEC-008 approval enables reproducibility enforcement reporting only; it does not close AC-P0-09 or authorize promotion.
- Isolated offline provider adapters and in-app tool registrations are scaffolding evidence only; they do not establish live provider integrations, MCP transport, production API/pipeline wiring, or AC-P0-08 closure.
- The V0110/V0111 promotion package is prepared evidence only; it does not approve migrations, grants, retention, incident handling, or AC-P0-07/AC-P0-08 closure.
