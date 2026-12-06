# Human/External Action Package (2026-11-15)

| Field | Value |
|---|---|
| Date | 2026-11-15 |
| Purpose | Make every human/external blocked item actionable with owners-to-confirm, decisions requested, evidence to collect, and ready-to-use templates/checklists |
| Status | **M1 approval, DEC-008, UNK-004 named sign-off, and fail-closed historical decision recorded; other DEC/UNK/EX closure evidence and named decisions remain due under their own dates** |
| Constraints | Evidence-based preparation only. No legal determinations, no fabricated approvals, no source/test/config changes, no shared-DB writes. |

## 0. How to use
1. Hold M1 review per `stakeholder-review-pack.md`, `m1-readiness-checklist.md`, `execution-sequence.md`.
2. Record outcomes in `m1-decision-log-template.md` and `decision-unknown-tracker.md`.
3. Assign owners and execute requests/checklists below; attach evidence links/paths and dates.
4. After required approvals/gates, convert `m2-specify-p0.md`, `m2-plan-p0.md`, `m2-tasks-p0.md` to traced execution artifacts.

## 1. M1 approvals and governance (human)

### 1.1 Constitution ratification request
- **Requested action:** Ratify or disposition all 14 principles / 95 rules and record authority/date.
- **Artifacts:** `../03-constitution/constitution-draft.md`, `constitution-disposition-and-exceptions.md`.
- **Capture in:** `m1-decision-log-template.md` §2, §6.

| Prompt for reviewers | Response fields |
|---|---|
| Ratify constitution as drafted, modified, deferred, or rejected (batch/per-rule as needed)? | Decision, authority, date, scope, notes |
| Are Descriptive vs Aspirational classifications accepted? | Decision + adjustments |
| What evidence is required before any Aspirational rule is treated as enforced? | Rule IDs, verification, owner |

### 1.2 Critical exception dispositions (EX-001..EX-005)
- **Requested action:** For each exception choose: approve time-bounded exception, require remediation, or mark resolved; provide compensating controls, owner, expiry/review date, authority.
- **Artifacts:** `constitution-disposition-and-exceptions.md`, `../04-migration/risk-register.md`.
- **Capture in:** `m1-decision-log-template.md` §3.

| ID | Related | Draft recommendation (not approved) | Decision requested | Compensating controls (if exception) | Owner | Expiry/review | Authority/date |
|---|---|---|---|---|---|---|---|
| EX-001 | `FR-UNI-01`, `NFR-PIT-02`, `RK-01` | Time-bounded; label outputs survivor-biased/non-decision-grade until RM-01 verified | Approve/Remediate/Resolve | e.g. PIT caveat labels, no promotion claims, RM-01 plan+date |  |  |  |
| EX-002 | `FR-DIV-07`, `RK-05/10` | Time-bounded; explicit adjustment/caveat labeling until RM-03/04 verified | Approve/Remediate/Resolve | e.g. basis labels, reconciliation plan |  |  |  |
| EX-003 | `NFR-PIT-01`, `RK-02` | Remediation plan required; no PIT filing-date compliance claim for affected logic | Approve/Remediate/Resolve | e.g. restrict affected use, filing-date remediation milestone |  |  |  |
| EX-004 | `NFR-PIT-02`, `RK-01` | Same posture as EX-001 | Approve/Remediate/Resolve |  |  |  |  |
| EX-005 | `NFR-PIT-03/04/05`, `RK-09` | Require simulation/caveat/as-of/fetch-time labeling per approved contracts | Approve/Remediate/Resolve | e.g. UI/report metadata requirements, interim labels |  |  |  |

## 2. External/policy decisions (DEC-001..DEC-008)

Record in `m1-decision-log-template.md` §4 and `decision-unknown-tracker.md`.

| ID | Decision requested | Suggested owner (confirm) | Needed by | Evidence/input | Draft recommendation (not approved) |
|---|---|---|---|---|---|
| DEC-001 | Provider licensing/terms for internal use, caching, redistribution, derived data (yfinance, FMP, SEC, OpenBB, others used) | Data Governance + Legal | M2/M4 | Completed `provider-terms-inventory-template.md`, ToS/API terms, redistribution/cache clauses, Unknowns recorded | Do not claim redistribution rights; restrict use per documented terms; record Unknown where terms unavailable |
| DEC-002 | Frozen holdout ownership, storage, access, freeze/eval protocol | Quant Research Lead | M2; decision approved 2026-11-29T07:33:46Z | Holdout spec, access control, run ledger/manifest field | Approved as proposed by `drelope / project owner`; define untouched holdout and access policy before any promotion-grade claim; closure evidence pending |
| DEC-003 | Acceptance-policy versioning and change-control authority/process | Quant Research + Governance | M2; decision approved 2026-11-29T07:33:46Z | Policy ID/version scheme, effective date, manifest field, change approval flow | Approved as proposed by `drelope / project owner`; version policy and include policy/version/hash in manifests; closure evidence pending |
| DEC-004 | Cost model and exposure-matched benchmark for published backtests | Quant Research Lead | M2 spec / M4 evidence | Trading/financing/cash assumptions, gross/net, benchmark definition | Specify comparable assumptions in spec before performance claims |
| DEC-005 | ML promotion gate ownership and evidence package (rule score remains default) | Model Owner/Quant Lead | M2; decision approved 2026-11-29T07:33:46Z | Written gate, evidence package, production default confirmation | Approved as proposed by `drelope / project owner`; keep `rule_scoring_v1` (or current rule default) until explicit promotion evidence approved; closure evidence pending |
| DEC-006 | Streamlit direct warehouse-read boundary: formalize exception or route via API/service | Architecture/Security Lead | M4/M5 | Allowed reads, credentials/roles, controls, threat/risk note | Document explicit boundary/exception with compensating controls; prefer service boundary if feasible |
| DEC-007 | `sql/silver_schema.sql` disposition and canonical schema declaration | Data/Engineering Lead | M2 | Runtime references, reconciliation with `sql/schema.sql`/migrations | Declare canonical schema source; archive or document non-runtime artifacts |
| DEC-008 | Dependency/lock strategy (tooling, hash policy, CI/Docker/local enforcement) | Platform/DevOps Lead; approved by drelope / project owner | 2026-11-28; amendment 2026-11-29 | Approved record in `reproducibility-lock-policy-draft.md`; main CI run `46196055241`; merge commit `ddf3817433d3241763322849b551274d397be74f`; amendment evidence `container-build-proof-fix-2026-11-28.json` | Approved as proposed: exact pins plus lock-file SHA-256, no per-package hashes, local/CI/Docker enforcement; owner approved four OpenBB router pins and stronger Dockerfile prebuild assertion on 2026-11-29; no promotion claim |

## 3. UNK-004 — Reports Center UI/runtime confirmation (human review of automated evidence)

- **Status:** code evidence and automated Chromium/Playwright runtime evidence recorded on 2026-11-29 (`08-implementation-validation/unk004-ui-runtime-verification-2026-11-29.json`, screenshots, downloaded report, browser observations, and headless AppTest log). No shared/production DB writes were attempted.
- **Recorded action:** `drelope / project owner` reviewed the recorded runtime evidence on 2026-11-29, completed the human sign-off fields in `unk004-ui-verification-checklist.md`, and annotated `reports-center-asof-contract-draft.md` with the fail-closed historical-report decision.
- **Output:** named human sign-off + fail-closed historical decision recorded. AC-P0-08 still requires production API/pipeline integration evidence and V0110/V0111 promotion gates.

## 4. UNK-005 — contract approval and project-path validation (human decision + controlled test)

- **Status:** isolated synthetic and actual-`DIVIDEND_UPSERT` tests completed (disposable DB) — see `unk005-isolated-batch-test-2026-11-15.md`, `unk005-actual-upsert-isolated-test-2026-11-15.md`.
- **Human decisions requested:**
  1. Conflict key/feed-evidence strategy (keep provider-only PK with defined supersession, include `feed` in key, or append-only evidence + curated projection).
  2. Deterministic in-batch pre-dedupe precedence (e.g. feed priority, retrieval time, completeness, declaration presence, amount basis).
  3. Date/field preservation rule (`COALESCE` for non-NULL dates/fields vs explicit versioned correction flow).
  4. Quarantine/reconciliation audit behavior for runtime corrections.
- **Controlled validation requested (after decision):** run actual loader batching/runtime path in **isolated project test DB/schema with rollback/teardown** (no shared DB writes). Record evidence in tracker.
- **Draft recommendation (not approved):** deterministic pre-dedupe, preserve existing non-NULL dates unless explicit audited correction, retain feed-level evidence/provenance.

## 5. UNK-001/002 — canonical basis decisions (human/quant/data)

- **Status:** read-only evidence advanced (`unk001-unk002-basis-analysis-2026-11-15.md`).
- **Decisions requested:**
  - `UNK-001`: canonical `raw.market_data.close`/adjusted semantics and required storage/compute/consumer contract (`FR-ADJ-01`).
  - `UNK-002`: per-provider/feed dividend amount and `adjusted_amount` basis, canonical field(s) for consumers, and reconciliation rules (`FR-DIV-08`).
- **Evidence to collect:** broader samples, provider documentation/terms where permitted, consumer impact list, M2 spec updates (`TSK-019/021`).

## 6. UNK-007 — external systems evidence requests (platform/SRE/governance/providers)

- **Status:** local/dev and repo-config evidence gathered (`unk007-local-systems-evidence-2026-11-15.md`); template `external-systems-inventory-template.md`.
- **Requests to send/complete:**

| Area | Question/evidence requested | Owner | Evidence format |
|---|---|---|---|
| Scheduler/orchestrator | What schedules nightly ETL and ops jobs per environment? run history, retry/alerting, access controls | Platform/SRE | Config ref, screenshots/export, runbook |
| Object/artifact store | Where are manifests/reports/artifacts stored? retention, immutability, encryption, access | Platform/Data Eng | Bucket/path policy, retention config |
| DB backup/restore | Backup frequency, encryption, retention, last **tested restore** date/result, RPO/RTO | DBA/Platform | Backup policy + restore test record |
| Secret management | How are DB/API/provider credentials injected/rotated? audit trail | Security/Platform | Secret manager policy/config ref (no values) |
| CI/CD | How are dependencies/locks enforced? artifact provenance, environment parity | DevOps | Pipeline config/ref, policy |
| Provider audit/terms | ToS/redistribution/cache terms and request/audit log availability for yfinance/FMP/SEC/OpenBB/others | Data Governance/Legal | Completed `provider-terms-inventory-template.md` entries |

## 7. UNK-003 — post-RM-01 comparison (blocked by design, human planning)

- **Status:** proxy evidence only; true delta blocked by RM-01 PIT membership reconstruction.
- **Requested action:** include RM-01 design/milestone in approved plan; after PIT-ready slice, assign owner/date to run read-only or isolated survivor-vs-PIT comparison per `validation-plans-unk001-007.md` and record materiality.

## 8. Ready-to-send request templates

### 8.1 M1 review meeting request
> Subject: M1 Review — SpecKit Recovery Ratification, Exceptions (EX-001..05), and Decisions (DEC-001..08)
>
> Please review `docs/speckit-recovery/06-execution-prep/stakeholder-review-pack.md` and `m1-readiness-checklist.md`. In the session we need: (1) constitution disposition/authority, (2) EX-001..05 dispositions with controls/owner/expiry, (3) owners/dates/evidence for DEC-001..08 and UNK-001..07, (4) go/no-go to convert P0 M2 drafts. Outcomes will be recorded in `m1-decision-log-template.md`.

### 8.2 Evidence request (UNK-007 / DEC-001)
> Subject: Evidence request — external systems inventory and provider terms (SpecKit recovery M1/M2)
>
> Please complete relevant rows in `docs/speckit-recovery/06-execution-prep/external-systems-inventory-template.md` and `provider-terms-inventory-template.md` with owner, environment, control/retention summary, and evidence reference (no secret values). Mark unknowns explicitly with follow-up owner/date.

### 8.3 UNK-004 UI verification request
> Subject: UI evidence review — Reports Center as-of/fetch-time (UNK-004)
>
> Automated browser evidence is recorded in `docs/speckit-recovery/08-implementation-validation/unk004-ui-runtime-verification-2026-11-29.json` with screenshots, downloaded report, browser observations, and headless probe log. Please review that evidence, add named sign-off to `docs/speckit-recovery/06-execution-prep/unk004-ui-verification-checklist.md`, approve/annotate `reports-center-asof-contract-draft.md`, and update `decision-unknown-tracker.md`.

## 9. Completion criteria for clearing human/external blockers
- [x] M1 decision log completed with authority/date and no unbounded Critical exceptions.
- [ ] DEC-001..08 recorded with owners/dates/evidence (or explicit accepted unknown/deferral); DEC-008 complete, others remain due.
- [x] UNK-004 checklist completed with automated runtime evidence; named human sign-off recorded by drelope / project owner and fail-closed historical decision annotated on 2026-11-29.
- [ ] UNK-005 contract decisions recorded and isolated project-path validation evidence attached.
- [ ] UNK-001/002 canonical basis decisions recorded.
- [ ] UNK-007 inventory completed for relevant environments (or gaps explicitly owned).
- [ ] UNK-003 scheduled/executed after RM-01 readiness.

## 10. 2026-12-15 intake scope (no promotion claim)
- DEC-002 and DEC-003 are approved as proposed by `drelope / project owner` on 2026-11-29T07:33:46Z; collect the policy/protocol artifacts, named implementation owners, dates, and evidence references. DEC-005 is approved as proposed with the same date; collect the written gate, evidence package, and production-default confirmation. DEC-004 outcome was approved as proposed by `drelope`, explicitly signing as DEC-004 Quant approver, on 2026-11-29T09:10:20Z; collect cost assumptions, benchmark construction, gross/net metrics, evidence references, and closure artifacts. The single-signer separation waiver was accepted by `drelope / project owner` at 2026-11-29T09:42:14Z for documentation only; it does not satisfy role separation implementation or closure evidence. DEC-007 still needs named approvals, dates, artifacts, and evidence references. DEC-008 is approved with date and evidence; no further intake is required for it.
- UNK-001, UNK-002, UNK-004, UNK-005: attach canonical basis decisions, runtime UI evidence with recorded UNK-004 sign-off/fail-closed decision, and approved batch/key/date contract evidence.
- EX-001..EX-005 remain time-bounded with compensating controls; they are not closed by M1 approval or PR #11 merge.
- DEC-001, DEC-006, UNK-003, and UNK-007 remain due on later dates/RM-01 readiness; do not pull them into the 2026-12-15 intake as closed.
