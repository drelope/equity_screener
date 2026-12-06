# Blocked Items Resolution (2026-11-15)

| Field | Value |
|---|---|
| Date | 2026-11-15 |
| Purpose | Address each remaining blocker with completed in-scope actions, residual constraints, and exact unblock steps |
| Constraints | No source/test/config changes; no shared-DB writes; no pipeline/test execution; approvals/policy decisions not fabricated |

## Summary

| Blocker | Status now | Addressed in-scope | Remaining to unblock |
|---|---|---|---|
| M1 approvals (`EX-001..05`, `DEC-001..08`) | **Blocked (human/governance)** | Checklists/templates prepared: `m1-readiness-checklist.md`, `m1-decision-log-template.md`, `constitution-disposition-and-exceptions.md`, `decision-unknown-tracker.md` | Stakeholder review session, named authority, recorded dispositions/owners/dates/evidence |
| UNK-004 Reports Center as-of/fetch-time | **Automated runtime evidence and named human sign-off recorded; AC-P0-08 remains partial** | Code evidence + `reports-center-asof-contract-draft.md`; automated Chromium/Playwright proof of `resolved_as_of`/generated time, export metadata/content, and historical fail-closed behavior on isolated DB; owner sign-off and fail-closed historical decision recorded 2026-11-29 | Production API/pipeline run-keyed integration evidence, V0110/V0111 promotion gates, and broader contract implementation remain separate |
| AC-P0-08 integration boundary | **Named owner decision recorded: offline scaffolding boundary approved** | `drelope / project owner` approved offline adapters plus non-prod read-only tests; live provider/MCP adapters remain out of scope | Production API/pipeline integration tests, live provider credentials/contracts, real MCP transport, V0110/V0111 promotion approval, and final AC review remain separate |
| V0110/V0111 promotion gates | **DEC decisions, role mapping, multi-role sign-offs, and single-signer waiver recorded; promotion remains blocked** | Candidate/rollback hashes, gate status, role/grant boundary, retention/incident controls, migration checklist, residual risks, and sign-off requests recorded in `v0110-v0111-promotion-approval-package-draft-2026-11-29.md/.json`; DEC-002/003/005 approved as proposed at `2026-11-29T07:33:46Z`; direct role mapping and V0112 candidate approved as proposed by `drelope / project owner` and DBA at `2026-11-29T07:59:33Z`; retention minimum/controls approved as proposed by `drelope / project owner` at `2026-11-29T08:18:33Z`; incident runbook and V0113 candidate approved as proposed at `2026-11-29T08:38:24Z`; six capacities self-declared by `drelope` at `2026-11-29T09:10:20Z`, including DEC-004 outcome approval; single-signer waiver recorded at `2026-11-29T09:42:14Z` for documentation purposes only | DEC-002/003/004/005 closure evidence, role/grant application, retention implementation, incident implementation, production run-keyed integration evidence, and separately authorized migration promotion remain pending |
| UNK-005 dividend batch duplicate-key/date overwrite | **Partially addressed** | Contract draft + isolated synthetic and actual-`DIVIDEND_UPSERT` disposable-DB tests (`postgres:17-alpine`, created/destroyed) in `unk005-isolated-batch-test-2026-11-15.md` and `unk005-actual-upsert-isolated-test-2026-11-15.md` (CardinalityViolation, NULL overwrite, feed collision at PK, deterministic pre-dedupe) | Approve precedence/date-preservation/feed-evidence contract; validate actual loader runtime/batch execution in isolated project test DB (no shared writes) |
| UNK-001/002 adjustment/basis | **Partially addressed** | Read-only DB/repo analysis in `unk001-unk002-basis-analysis-2026-11-15.md` and `repo-validations-2026-11-15.md` (adjusted_close NULL, split samples, provider/feed dividend matrix, cross-provider diffs) | Approved canonical basis decisions (`FR-ADJ-01`, `FR-DIV-08`), broader sample/provider confirmation, contract/spec updates |
| UNK-007 external systems | **Partially addressed (local)** | `external-systems-inventory-template.md` + `unk007-local-systems-evidence-2026-11-15.md`: local compose containers (`postgres:17.11`, api, worker, streamlit), ports/volumes/health, systemd ETL artifacts, and redacted env-key inventory observed | Owner-confirmed prod/external evidence for scheduler/run history, object/artifact store, backup+tested restore, secret mgmt, provider audit/terms across environments |
| UNK-003 survivorship/PIT delta | **Blocked (depends on RM-01)** | Proxy evidence documented (inactive securities/scores/features; no `delisted_date`) | PIT membership reconstruction/design (RM-01), then reproducible survivor-vs-PIT comparison |
| Phase 4 M2 conversion | **Blocked (gate)** | P0 drafts ready (`m2-specify-p0.md`, `m2-plan-p0.md`, `m2-tasks-p0.md`) | M1/Phase 2 approvals, then convert to traced execution artifacts with `AC-P0-*`/RTM gates |

## Detailed unblock actions

### 1) M1 approvals and decisions (human)
- **Action:** Run Phase 1 using `execution-sequence.md`; capture outcomes in `m1-decision-log-template.md`.
- **Minimum outputs:** constitution disposition authority/date, `EX-001..05` resolved or time-bounded with controls/expiry, owners/dates for `DEC-001..08` and `UNK-001..07`, go/no-go for M2 conversion.
- **Priority decisions for M2:** `DEC-002` (holdout), `DEC-003` (acceptance-policy versioning), `DEC-004` (cost/exposure-matched benchmark), `DEC-008` (lock strategy).

### 2) UNK-004 (interactive runtime confirmation)
- **Completed:** repo shows deterministic in-memory report generation and latest-date labeling/filename in `app/views/dashboard.py`; automated headless AppTest and Chromium/Playwright browser verification passed on 2026-11-29 against isolated DB port 55439. Evidence: `08-implementation-validation/unk004-ui-runtime-verification-2026-11-29.json`, two screenshots, downloaded report, raw browser observations, and headless probe log.
- **Recorded:** named human sign-off by `drelope / project owner` on 2026-11-29 in `unk004-ui-verification-checklist.md`; fail-closed historical-report decision annotated in `reports-center-asof-contract-draft.md` and `decision-unknown-tracker.md`.
- **Not claimed:** AC-P0-08 remains partial pending production API/pipeline run-keyed integration evidence and V0110/V0111 promotion gates; no historical report generation capability is claimed.

### 2A) AC-P0-08 integration boundary
- **Recorded:** `drelope / project owner` approved offline scaffolding plus non-prod read-only tests as the integration boundary on 2026-11-29T06:50:17Z.
- **In scope:** deterministic offline adapters, guarded API/pipeline/tool scaffolding, temporary output roots, and non-prod verification.
- **Not claimed:** live provider calls, real MCP transport, production writes, migration promotion, or AC-P0-08 closure.
- **Remaining unblock:** live provider contracts/credentials, real MCP design/approval, production API/pipeline integration evidence, V0110/V0111 promotion gates, and final named AC review.

### 2B) V0110/V0111 promotion gates
- **Prepared:** `08-implementation-validation/v0110-v0111-promotion-approval-package-draft-2026-11-29.md` and `.json` assemble candidate hashes, rollback hashes, gate status, proposed role/grant boundaries, retention/incident controls, migration checklist, residual risks, and named sign-offs.
- **Gated packet reconciled:** `08-implementation-validation/v0110-v0111-gated-implementation-authorization-packet-draft-2026-11-29.md` and `.json` are retained as the runbook and now point to active `g3-implementation-execution-authorization-v1.0.0.json`. The prior `draft_not_authorized_for_execution` status is superseded only for staging-only V0110/V0111 execution (drelope, 2026-12-02T00:54:09Z, `equity_screener_staging`). G2 is approved as of 2026-12-01T00:00:00Z; G1, G6-G11, production writes, promotion, and AC closure remain blocked.
- **Recorded:** `drelope` explicitly self-declared project owner/final AC, DBA, Platform/DevOps, Security, Governance/Quant, and DEC-004 Quant approver capacities at `2026-11-29T09:10:20Z`; see `multi-role-signoff-dec-004-owner-decision-2026-11-29.md`. The same person signed all capacities; independent separation of duties is not claimed.
- **Waiver recorded:** `drelope / project owner` accepted the single-signer limitation at `2026-11-29T09:42:14Z` for documentation purposes only; see `single-signer-separation-waiver-owner-decision-2026-11-29.md`. The waiver does not create independent review, control implementation, closure evidence, or promotion readiness.
- **Isolated rehearsal refreshed:** `08-implementation-validation/v0110-v0113-exact-hash-isolated-rehearsal-evidence-2026-11-29.json` records exact-hash apply/verify/rollback, ACL/negative role, append-only, governance-event, persistence/conflict/read-back, and integrity results on disposable databases; 32/32 probes passed. This is rehearsal evidence only and does not pass G1–G3 or G6–G11.
- **Not done:** no candidate was copied to `sql/migrations`, applied to a shared/production database, granted roles outside disposable rehearsal, assigned retention, or marked promotion-ready.
- **Remaining unblock:** DEC-002/003/004/005 closure evidence, provisioning and application of approved roles/grants, retention implementation, incident implementation, production run-keyed integration evidence, G6-G11 authorizations, and separately authorized promotion execution. G3 v1.0.0 covers staging-only V0110/V0111 execution and is not a production or promotion authorization.

### 3) UNK-005 (project-path validation)
- **Completed (safe):** isolated synthetic and actual-`DIVIDEND_UPSERT` tests confirm multi-values same-key CardinalityViolation, unconditional NULL overwrite of dates, provider-scoped PK feed collision/supersession, and deterministic pre-dedupe viability.
- **Needed:** approved contract (conflict key/feed evidence retention, pre-dedupe precedence, `COALESCE`/correction rules), then validate actual loader batching/runtime path in isolated project test DB/schema with rollback/teardown.
- **Do not:** run against shared `dividend` DB.

### 4) UNK-001/002 (canonical basis)
- **Completed:** read-only evidence matrices/samples captured.
- **Needed:** stakeholder/quant/data decision on canonical stored/derived bases, provider-term/documentation review as applicable (`DEC-001`), and M2 spec updates (`TSK-019/021`).

### 5) UNK-007 (external evidence)
- **Completed:** template and local/dev+repo-config observations recorded (`unk007-local-systems-evidence-2026-11-15.md`).
- **Needed:** platform/SRE/governance-completed inventory with evidence refs for prod/non-prod scheduler, artifact/object storage, DB backup and tested restore, secret management, CI/CD, and provider portal/audit-log retention.

### 6) UNK-003 (post-RM-01)
- **Needed:** implement/specify PIT membership reconstruction inputs, then run read-only or isolated comparison and record delta/materiality.

## Execution readiness statement
- **Ready now (after approvals):** convert P0 M2 drafts, finalize contracts/inventories, and run remaining controlled validations per `validation-plans-unk001-007.md`.
- **Not claimable now:** implementation complete, verification passed, promotion-grade/readiness beyond documented baseline, or resolution of human/external blocked items.
