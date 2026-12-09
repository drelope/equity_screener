# M1 Decision and Approval Log (Template)

| Field | Value |
|---|---|
| Stage | 6 — Execution preparation / M1 gate |
| Date | 2026-11-15 (template created) |
| Status | **Owner-supplied M1 approval and CI PASS recorded; promotion and release blocked** |
| Purpose | Record formal approvals, dispositions, and decision outcomes required for M1 exit |

> **Instructions:** Complete during/after stakeholder review. Attach or link evidence artifacts. Do not backfill approvals without authority/date.
>
> **Preparation basis:** Recommendations were prepared in `m1-ratification-packet-2026-11-18.md` and `project-constitution-ratification-draft.md`. The M1 approval record supersedes commit `86f6a59` by a new commit without history rewrite: approver name `drelope`, approval date `2026-11-27`, repository https://github.com/drelope/equity_screener, owner-supplied CI run URL https://github.com/drelope/equity_screener/actions/runs/46188464476, full CI workflow run URL https://github.com/drelope/equity_screener/actions/runs/46188464459, and approved SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`. Both runs completed successfully on the approved SHA; the owner-supplied run is Governance Validation and the other is the full CI workflow. Historical failed evidence remains recorded only in the execution log and correction audit.

## 1. Review session record

| Field | Entry |
|---|---|
| Session date/time | 2026-11-27 (owner-supplied approval date) |
| Facilitator | drelope |
| Participants (name/role) | drelope (owner/approver); agent as recorder only |
| Artifacts reviewed | `stakeholder-review-pack.md`, `../05-speckit/executive-summary.md`, `constitution-disposition-and-exceptions.md`, `m2-specify-p0.md`, `m2-plan-p0.md`, `m2-tasks-p0.md`, CI evidence records |
| Scope confirmed (yes/no + notes) | Yes; M1 approval and CI PASS recorded for exact SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa` |
| Go/No-Go to proceed to M2 drafting (pending/yes/no) | Yes for M2 drafting after evidence commit; no promotion, cutover, release, or tag authorization |

## 2. Constitution ratification

| Item | Decision (approve/modify/defer/reject) | Authority | Date | Evidence/notes |
|---|---|---|---|---|
| 14 principles (PE-01..30 basis) | Pending review: 3 Practised, 11 Partial recorded as evidence snapshot | Pending | Pending | No approval recorded |
| 95-rule disposition batch (see `constitution-disposition-and-exceptions.md`) | Pending review: 30 Descriptive, 65 Aspirational proposed | Pending | Pending | No approval recorded |
| Descriptive vs Aspirational classification accepted/adjusted | Pending review | Pending | Pending | Separate classifications retained |

## 3. Critical exception dispositions (EX-001..EX-005)

| ID | Related reqs | Disposition (approve exception / require remediation / time-bounded / resolved) | Compensating controls | Owner | Expiry/review date | Authority/date | Evidence |
|---|---|---|---|---|---|---|---|
| EX-001 | FR-UNI-01, NFR-PIT-02, RK-01 | Time-bounded exception | Survivorship-biased label; prohibit promotion claims; RM-01 PIT delta | Data/Quant Lead | 2026-12-31 | Pending | Close via RM-01 evidence |
| EX-002 | FR-DIV-07, RK-05/10 | Time-bounded exception | Adjustment-basis caveat labeling; RM-03/RM-04 verification | Data Engineering + Quant | 2026-12-31 | Pending | Close via evidence |
| EX-003 | NFR-PIT-01, RK-02 | Remediation required | No filing-time compliance claim until timing gates pass | Data Engineering Lead | 2026-12-31 | Pending | RM-02/RM-07 |
| EX-004 | NFR-PIT-02, RK-01 | Time-bounded exception | Treat affected timing evidence as non-decision-grade | Data/QA Lead | 2026-12-31 | Pending | Same posture as EX-001 |
| EX-005 | NFR-PIT-03/04/05, RK-09 | Time-bounded exception | Store/display as-of/fetch time and simulation caveats | App/Data Lead | 2026-12-31 | Pending | Contract required |

## 4. Decision outcomes (DEC-001..DEC-008)

| ID | Decision outcome | Owner | Due date | Evidence/reference | Status |
|---|---|---|---|---|---|
| DEC-001 | Defer; inventory due 2026-12-31; blocks distribution claims | Data Governance + Legal | 2026-12-31 | `provider-terms-inventory-template.md` | Proposed deferral; pending approval |
| DEC-002 | Quant Research Lead owns frozen holdout/access/freeze protocol | Quant Research Lead | 2026-12-15 | `promotion-policy-template.json`; `dec-002-003-005-owner-decision-2026-11-29.md` | Approved as proposed by `drelope / project owner` on 2026-11-29T07:33:46Z; closure evidence pending |
| DEC-003 | Versioned policy; post-hoc changes invalidate evidence | Quant Research + Governance | 2026-12-15 | `promotion-policy-template.json`; `dec-002-003-005-owner-decision-2026-11-29.md` | Approved as proposed by `drelope / project owner` on 2026-11-29T07:33:46Z; closure evidence pending |
| DEC-004 | Gross/net, costs, cash treatment, exposure-matched benchmark required | Quant Research Lead; approved by `drelope` | 2026-12-15 | `promotion-gate-contract-draft.md`, `multi-role-signoff-dec-004-owner-decision-2026-11-29.md` | Approved as proposed by `drelope` on 2026-11-29T09:10:20Z; closure evidence pending |
| DEC-005 | `rule_scoring_v1` remains production default until explicit promotion | Model Owner/Quant Lead | 2026-12-15 intake scope | `constitution-disposition-and-exceptions.md`; `dec-002-003-005-owner-decision-2026-11-29.md` | Approved as proposed by `drelope / project owner` on 2026-11-29T07:33:46Z; closure evidence pending |
| DEC-006 | Defer Streamlit DB boundary decision | Architecture/Security Lead | 2026-12-31 | `decision-unknown-tracker.md` | Proposed deferral; pending approval |
| DEC-007 | `sql/schema.sql` is runtime canonical; mark silver schema non-runtime | Data/Engineering Lead | 2026-12-15 | `decision-unknown-tracker.md` | Proposed outcome; pending approval |
| DEC-008 | Approve lock/hash strategy with local/CI/Docker enforcement | Platform/DevOps Lead; approved by drelope / project owner | 2026-11-28; amendment 2026-11-29 | `reproducibility-lock-policy-draft.md`; main CI run `https://github.com/drelope/equity_screener/actions/runs/46196055241`; merge commit `ddf3817433d3241763322849b551274d397be74f`; owner-approved amendment evidence `container-build-proof-fix-2026-11-28.json` | Approved as proposed; amended lock adds four OpenBB router pins and strengthens the Dockerfile prebuild assertion; no promotion claim |

## 5. Validation assignments (UNK-001..UNK-007)

| ID | Assigned owner | Due date | Approved plan/reference | Status |
|---|---|---|---|---|
| UNK-001 | Data Engineering/Quant | 2026-12-15 | `validation-plans-unk001-007.md` | Assigned |
| UNK-002 | Data Engineering | 2026-12-15 | `validation-plans-unk001-007.md` | Assigned |
| UNK-003 | Quant/Data Lead | 2026-12-31 | `validation-plans-unk001-007.md` (blocked by RM-01) | Assigned |
| UNK-004 | App/UI Lead | 2026-12-15 | `reports-center-asof-contract-draft.md`, `validation-plans-unk001-007.md` | Assigned |
| UNK-005 | Data Engineering | 2026-12-15 | `dividend-batch-key-contract-draft.md`, `validation-plans-unk001-007.md` | Assigned |
| UNK-006 | Data/Platform Lead | 2026-12-15 | Resolved (optional rationale) | Resolved |
| UNK-007 | Platform/SRE + Data Governance | 2026-12-31 | `external-systems-inventory-template.md`, `validation-plans-unk001-007.md` | Assigned |

## 6. M1 exit confirmation

| Criterion | Met? | Evidence |
|---|---|---|
| Constitution disposition recorded with authority/date | Met | Role-based authority, 2026-11-18 |
| EX-001..EX-005 resolved or time-bounded with controls/expiry | Met | Time-bounded to 2026-12-31 with controls |
| DEC-002/003/004/008 sufficient for M2 drafting | Met | Outcomes recorded; evidence due 2026-12-15 |
| UNK-001..007 owners/dates/plans assigned | Met | Assigned in section 5 |
| Approved to convert P0 M2 drafts to traced execution artifacts | Met | Owner approval `2026-11-27` by drelope; approved SHA `e6c3bd234afb484fdeb1b66f79060c4f320c5baa`; passing CI URLs recorded |

**M1 status:** CI PASS recorded; PR #11 merged as `1bbc3ee518a990cbf917b4966218c0710d880aae` after CI passed on evidence-record commit `3319ca7acb52b93f0eac562655070b3dc4ee852e`; release and tag blocked
**Approval record:** supersedes `86f6a59` by new commit; no history rewrite
**approver name:** drelope
**approval date:** 2026-11-27
**repository:** https://github.com/drelope/equity_screener
**CI run URL (owner-supplied, Governance Validation):** https://github.com/drelope/equity_screener/actions/runs/46188464476
**CI run URL (full CI workflow):** https://github.com/drelope/equity_screener/actions/runs/46188464459
**approved SHA:** e6c3bd234afb484fdeb1b66f79060c4f320c5baa
**Authorized by / date:** drelope / 2026-11-27
**Next review date:** 2026-12-15 for DEC/UNK closure evidence; promotion remains blocked


## 7. Draft recommendations (evidence-based, not approved)

> These are preparation notes to accelerate review; they are **not decisions or approvals**.

| ID | Draft recommendation | Rationale / evidence | Required approver |
|---|---|---|---|
| EX-001 | Time-bounded exception with explicit "survivor-biased, not decision-grade" labeling until RM-01 verified | `FR-UNI-01` Missing; inactive securities/scores/features exist but no `delisted_date`/PIT membership (`UNK-003` proxy) | Data/Quant + Governance |
| EX-002 | Time-bounded exception; require explicit split-adjustment/caveat labeling on outputs until RM-03/RM-04 verified | `FR-DIV-07` Missing; `adjusted_close` NULL and dividend basis heterogeneity observed (`UNK-001/002`) | Data Eng + Quant |
| EX-003 | Require remediation plan; do not claim PIT filing-date compliance for affected effective-date logic | `NFR-PIT-01` Partial/Critical (`FR-DIV-03` Missing, `FR-FEAT-01` risk) | Data Eng + Governance |
| EX-004 | Same control posture as EX-001 (survivorship/PIT universe) | `NFR-PIT-02` Partial/Critical | Data/Quant + Governance |
| EX-005 | Require UI/report labels for simulation/caveats/as-of-fetch-time in M2/P0 contracts | `NFR-PIT-03/04/05` Partial; Reports Center current behavior evidence gathered (`UNK-004`) | Product/Quant + App Lead |
| DEC-002 | Define frozen holdout + access policy before any promotion-grade evaluation claim | `FR-EVAL-03` Missing | Quant Research Lead |
| DEC-003 | Version acceptance policy and include policy/version hash in manifests | `NFR-GOV-01` Partial, `RK-04` | Quant Research + Governance |
| DEC-004 | Specify gross/net/cost and exposure-matched benchmark in spec before comparable backtest claims | `FR-BT-03/04/05` gaps | Quant Research Lead |
| DEC-008 | Adopt explicit lock/hash strategy enforced in CI/Docker/local workflow | `NFR-REPRO-01/02` Partial | Platform/DevOps Lead |
| UNK-005 | Approve deterministic in-batch pre-dedupe precedence + `COALESCE`/date-preservation + feed-evidence strategy; validate in isolated project test DB | Isolated tests show CardinalityViolation (multi-values same-key) and NULL overwrite (`unk005-isolated-batch-test-2026-11-15.md`) | Data Engineering Lead |

## 8. AI-IOS constitution amendment ratification

| Field | Entry |
|---|---|
| Amendment | AI-IOS-AMEND-001 |
| Decision | Ratified AI-01..AI-05 with execution authority capped at rung 1 |
| Named authority | drelope / project owner |
| Date | 2026-12-08 |
| Affected rule IDs (confirmed) | AI-01 -> AU-01..AU-05, AU-11, RP-07..RP-09, GP-03, ES-06; AI-02 -> DC-01, GP-03, Governance 1/3/10; AI-03 -> CM-07, CM-09, ES-10, Governance 10; AI-04 -> CM-01, CM-02, DG-06, DEC-002; AI-05 -> AU-06, AU-07, DC-11, GP-05 |
| Rationale | Preserve reproducible, human-approved, provenance-bearing behavior if non-deterministic AI-IOS components are ever adopted |
| Migration plan | No existing artifact rewritten; principles apply only to new AI-IOS features; each feature spec must include an AI-01..AI-05 constitution check; main constitution-text incorporation deferred to a separate owner-authorized edit |
| Record | `ai-ios-constitution-amendment-2026-12-08.md` (old draft path is a superseded stub) |
| Non-claims | No AI-IOS section promotion, implementation, agent, integration, execution rung 2-5, promotion, release, or AC closure |
