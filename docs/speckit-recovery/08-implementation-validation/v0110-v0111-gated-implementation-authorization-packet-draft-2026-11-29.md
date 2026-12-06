# V0110/V0111 Gated Implementation Authorization Packet (Draft)

| Field | Value |
|---|---|
| Packet ID | `V0110-V0111-GATED-IMPLEMENTATION-PACKET-2026-11-29` |
| Status | **superseded_for_staging_v0110_v0111_execution (runbook)** |
| Generated | 2026-11-29T17:08:52Z |
| Updated | 2026-12-02T00:54:09Z |
| Promotion claim | **No** |
| Promotion grade | **No** |
| Implementation authorized (narrow) | **Yes — staging-only V0110/V0111 under G3 v1.0.0 only** |
| Production/shared DB writes authorized | **No** |
| Machine-readable packet | `v0110-v0111-gated-implementation-authorization-packet-draft-2026-11-29.json` |
| Authoritative G3 | `g3-implementation-execution-authorization-v1.0.0.json` (approved 2026-12-02T00:54:09Z, drelope) |

This packet defines the gates, evidence, and stop conditions for implementation of the V0110/V0111 manifest ledger, V0112 least-privilege grants, V0113 append-only governance events, retention/legal-hold controls, incident controls, and production run-keyed integration. Its earlier `draft_not_authorized_for_execution` status is **superseded only** by `g3-implementation-execution-authorization-v1.0.0.json`, which authorizes **staging-only execution of V0110/V0111** (target `equity_screener_staging`, executor/approver `drelope`, 2026-12-02T00:54:09Z) with exact candidate hashes and stop conditions. Use this packet as a runbook only within that explicit G3 v1.0.0 scope. It does not authorize production/shared DB writes, promotion, AC closure, V0112/V0113 application, roles/grants, retention, incident controls, or production integration; those gates remain separately governed.

## 1. Non-Claims And Boundary

- No candidate was copied to `sql/migrations/`, applied, promoted, released, tagged, or cut over.
- No PostgreSQL role, grant, retention job, legal hold, purge, incident log, or trigger bypass was created or executed.
- No shared/production database write, provider credential, live provider call, MCP server, or production API/pipeline write is authorized. Staging-only execution is authorized solely by G3 v1.0.0 for V0110/V0111.
- The offline provider boundary approved on 2026-11-29T06:50:17Z remains in force; this packet does not supersede it.
- The multi-role sign-off at 2026-11-29T09:10:20Z and the waiver at 2026-11-29T09:42:14Z are documentation records only. They do not supply independent review, control operation, implementation evidence, closure evidence, or execution authorization.
- G2 is approved: `g2-approved-policy-authorization.json` records `status=approved`, `evidence_sufficient=true`, `authorization_granted=true`, the approved policy hash, signed approval, and a successful `check_manifest_ledger_policy.py --require-approved` exit 0. G3 staging prerequisites remain separate.
- `check_evidence_closeout.py --require-promotion-grade` must continue to fail.
- No AC-P0-07 or AC-P0-08 closure, release readiness, performance claim, or promotion-grade evidence is inferred from this packet.

## 2. Candidate Inventory

| Version | Candidate | SHA-256 | Rollback | Rollback SHA-256 | Current status |
|---|---|---|---|---|---|
| V0110 | `sql-candidates/V0110_rm04_run_manifest_ledger.sql` | `4153eff0a30884c97ef1dde2ceab434e658ed4bf8f3dc5df8d68ac90ea3b1a5a` | `sql-candidates/rollback/V0110_rollback.sql` | `89901ceb3f6405ba1686a5edf47b0c529b61a3d4ad551aecb39074f4514e2935` | candidate_not_applied |
| V0111 | `sql-candidates/V0111_rm04_manifest_immutability.sql` | `9714d7c8b0bc190d7d14f3d1103c171b820e4d8196a8e27470b0110e96be9a51` | `sql-candidates/rollback/V0111_rollback.sql` | `c7ee03186a4d306ee2b330600ed747d38789d209e9f82a768225d089d889ff1d` | candidate_not_applied |
| V0112 | `sql-candidates/V0112_rm04_ledger_role_grants.sql` | `5d7ca4dfb544009580ae15cca9e1b2f8abfa6a68884ba313051bab55798b6956` | `sql-candidates/rollback/V0112_rollback.sql` | `bfe7dd20430341b38d7f5b5cf0a6e4d0a355cee13a3be1e162b844ff232a75b3` | approved_as_proposed_not_applied |
| V0113 | `sql-candidates/V0113_rm04_ledger_governance_events.sql` | `f9b26f525da884988efe2496d77e09fe23d7d1b19772af6da9afb888b18fd196` | `sql-candidates/rollback/V0113_rollback.sql` | `519d231321e792a7bd7470cd2149b5e75e52a2f88c2f0f44c8bcfcc6e7633e86` | approved_as_proposed_not_applied |

Conditional future apply order: V0110, V0111, V0112, V0113. Conditional rollback order: V0113, V0112, V0111, V0110. G3 v1.0.0 authorizes only V0110 then V0111 on staging; V0112/V0113 apply, roles/grants, retention/incident controls, promotion, and production integration require separate named execution authorizations and recorded targets.

## 3. Gate Matrix

| Gate | Requirement | Current state | Evidence to record before passing |
|---|---|---|---|
| G0 Static consistency | Candidate hashes match; candidate isolation is intact; evidence index matches | Pass for draft scope; candidate checker reports candidates consistent and NOT approved/applied | Command output with commit SHA, hashes, and timestamp |
| G1 Decision closure | DEC-002, DEC-003, DEC-004, and DEC-005 closure artifacts exist and are linked | Outcomes approved as proposed; closure evidence pending | Named approver, date, artifact path, scope, and residual-risk disposition for each decision |
| G2 Policy approval | Governance policy reaches an explicitly approved state and `--require-approved` succeeds | **Approved** 2026-12-01T00:00:00Z; G2 authorization completed 2026-12-03 with signed approval and exit 0 policy check | Approved policy hash, authority, date, and successful read-only policy check recorded in `g2-approved-policy-authorization.json` and `g2-policy-require-approved-check-2026-12-03.json` |
| G3 Execution authorization | Named authorization for each action, target, and environment; executor and approver recorded | **Approved staging-only V0110/V0111** via `g3-implementation-execution-authorization-v1.0.0.json`; `drelope` executor/approver, 2026-12-02T00:54:09Z; template record superseded. G2 approved; no production/promotion scope | G3 v1.0.0 authorization record; exact candidate/rollback hashes; stop conditions; single-signer risk acknowledged |
| G4 Environment safety | Disposable database for rehearsal; backup/restore evidence and explicit target identity for any non-isolated change | Isolated rehearsals only; no shared/production target authorized | Sanitized host/database, driver, backup ID, tested restore evidence, and safety-check output |
| G5 Rehearsal | Apply, verify, behavior probes, and rollback pass on a disposable database before any promotion | Exact-hash isolated rehearsal evidence refreshed; staging V0110/V0111 execution authorized under G3 v1.0.0 only | `v0110-v0113-exact-hash-isolated-rehearsal-evidence-2026-11-29.json`; G3 v1.0.0 target/command constraints and stop conditions |
| G6 Migration promotion | Separate authorization copies candidates into `sql/migrations/`; migration ledger rows are verified after apply | Not performed | Promotion commit SHA, migration ledger rows, object verification, and CI evidence |
| G7 Roles/grants | DBA provisions `manifest_writer`, `manifest_reader`, and `ledger_auditor` as `NOLOGIN NOINHERIT`; V0112 applied only after V0110/V0111; `PUBLIC` has no ledger privileges | Approved as proposed; not applied | `pg_roles` output, ACL verification, negative write probes, and V0112 apply evidence |
| G8 Retention/legal hold | Approved minimum of 2555 days, legal-hold state, export-before-purge, named approval, and dual control implemented and tested | Approved as proposed; no job, hold, or purge implemented | Retention config hash, hold records, export reference, dual-control records, and negative purge probes |
| G9 Incident controls | V0113 applied; runbook activated; `dba_admin` only for break-glass; separate executor/approver; ticket, export, scoped mutation, trigger re-enable, post-review, retained evidence | Approved as proposed; not implemented/applied | Incident ticket, event rows, export reference, re-enable verification, and review evidence |
| G10 Production run-keyed integration | Explicit owner decision supersedes the offline boundary; provider contracts/credentials, MCP design approval, API write guard configuration, DB/API/tool wiring, and output-root policy are recorded | Out of scope by recorded owner decision | Run ID, as-of date, provider mode, credential source reference only, status codes, output refs/hashes, ledger read-back, integrity result, and UI provenance evidence |
| G11 Acceptance closure | Named final AC review closes the applicable criteria | Partial evidence only | Final AC decision with name, date, linked evidence, and explicit scope |

A gate may not be marked passed by inference, self-attestation, documentation waiver, CI success alone, or an isolated rehearsal alone.

## 4. Read-Only Preflight

Run these checks against the exact authorization commit before any execution; preserve outputs as evidence.

1. `python3 scripts/check_migration_candidates.py`
2. `python3 scripts/check_manifest_ledger_policy.py`
3. `python3 scripts/check_manifest_ledger_policy.py --require-approved` — expected to exit `0`; G2 approval is recorded.
4. `python3 scripts/check_evidence_closeout.py`
5. `python3 scripts/check_evidence_closeout.py --require-promotion-grade` — expected to fail until acceptance evidence exists.
6. `python3 scripts/validate_m1_evidence.py`
7. `python3 scripts/check_reproducibility_enforcement.py`
8. `python3 -m ruff check .`
9. `python3 -m ruff format --check .`
10. `git -c core.whitespace=cr-at-eol diff --check`
11. Focused tests plus full `pytest`; record exact command, counts, skips, warnings, and duration.

Any hash mismatch, new candidate in `sql/migrations/`, policy state change without approval evidence, or partially green CI stops the sequence.

## 5. Conditional Execution Sequence

These steps are the authorized checklist **only** for staging V0110/V0111 within G3 v1.0.0. All other steps are conditional and separately authorized.

### 5.1 Isolated Rehearsal

Use a disposable PostgreSQL target only, with the explicit disposable acknowledgement and no shared-like name:

- `python3 scripts/rehearse_p0_full.py --dsn <DISPOSABLE_DSN> --drafts-dir docs/speckit-recovery/08-implementation-validation/sql-candidates --apply --verify --rollback --i-understand-disposable-target --out <EVIDENCE_JSON>`
- Verify V0110 tables, V0111 append-only triggers, V0112 ACL changes, and V0113 governance events before rollback.
- Probe direct `UPDATE`/`DELETE` on both ledger tables and on `audit.ledger_governance_events`; require SQLSTATE `23000` and unchanged rows.
- Confirm reverse rollback removes candidate objects while `public.schema_migrations` remains intact.

### 5.2 Run-Keyed Persistence And Read-Back

After an authorized ledger apply on a disposable target:

- `python3 scripts/persist_run_manifest.py --manifest <MANIFEST_JSON> --outputs <OUTPUTS_JSON> --dsn <DISPOSABLE_DSN> --dry-run --json`
- Only under a separate named write authorization: invoke the explicit persist acknowledgement form of the CLI with the approved target and recorder identity.
- Repeat the same payload and require idempotent insert behavior; repeat with a changed payload and require conflict exit `1`.
- `python3 scripts/show_run_ledger.py --run-id <RUN_ID> --dsn <DISPOSABLE_DSN> --json-out <READBACK_JSON>`
- `python3 scripts/check_manifest_ledger_integrity.py --dsn <DISPOSABLE_DSN> --json-out <INTEGRITY_JSON>`
- Require matching manifest hash, output references, row counts, and zero integrity issues.

### 5.3 Roles And Grants (not authorized by G3 v1.0.0)

- DBA provisions the three group roles directly with `NOLOGIN NOINHERIT`; V0112 does not create roles.
- Apply V0112 only after V0110/V0111 are present in the authorized target.
- Verify `manifest_writer` can `INSERT` but cannot `UPDATE`, `DELETE`, or `TRUNCATE`; verify reader/auditor are read-only; verify `PUBLIC` has no privileges on the ledger tables or output sequence.
- Verify `ledger_auditor` can read `public.schema_migrations` and that `dba_admin` is not used by application writers.
- Rollback V0112 revokes only its grants; it does not drop DBA-provisioned roles.

### 5.4 Retention And Legal Hold (not authorized by G3 v1.0.0)

- Retention minimum is `2555` days. Any shorter value is a stop condition.
- Legal-hold application and release must create append-only V0113 events with distinct actor and approver.
- Purge requires legal-hold clearance, named approval, export reference, dual control, and `export_then_drop` mode. No in-place mutation or unauthorized purge is permitted.
- Existing SQL candidates do not implement the retention job, legal-hold enforcement, or purge execution; a separate implementation artifact and test evidence are required.

### 5.5 Incident Controls (not authorized by G3 v1.0.0)

- Preferred remediation is an appended correction or incident record.
- Break-glass deletion or trigger disable is permitted only by `dba_admin`, with an incident ticket, distinct named approver, export before mutation, minimum-scope action, trigger re-enable verification, post-incident review, and retained evidence.
- Every incident and break-glass action must be recorded in `audit.ledger_governance_events`; invalid events without dual control or approver separation must fail by constraint.
- V0113 rollback drops the governance-event table and destroys evidence; export and archive the table first.

### 5.6 Production Run-Keyed Integration (not authorized by G3 v1.0.0)

Only after G1–G9 pass and a new named owner decision explicitly supersedes the approved offline boundary:

- Record provider contracts, credential source references without secret values, licensing/kernel status, output-root ownership, API-key management, and MCP transport design/approval.
- Keep `API_RUN_OUTPUT_WRITES_ENABLED` disabled unless the write path is explicitly authorized; require `X-API-Key` and `acknowledge_isolated_write=true` for the guarded POST route.
- For `score`, `report`, and `ai_analysis`, record the run ID, as-of date, provider mode, content hashes, output refs, conflict behavior, and idempotent rerun result.
- Wire manifest/output persistence to the approved ledger only after promotion and roles/grants are verified; never bypass DSN safety checks with shared-like names without a named, scope-limited authorization.
- Verify API read-back, CLI read-back, ledger integrity, in-app tool confirmation/deny-by-default behavior, and Reports Center provenance.
- Run full CI on the exact implementation commit and record all eight check results.

## 6. Evidence Envelope

Each executed action under a future authorization must produce one evidence record containing:

- action ID, packet ID, exact commit SHA, timestamp, environment class, and sanitized DSN target;
- named executor, named approver, authorization scope, and residual-risk acceptance;
- exact command or API request with secrets redacted, plus exit status or status code;
- candidate and rollback hashes, config hashes, and evidence artifact hashes;
- before/after object or privilege state, negative probes, and read-back/integrity results;
- deviations, stop conditions evaluated, and final disposition.

No secret value, raw credential, token, or connection password may be stored in evidence.

## 7. Stop Conditions

Stop immediately and record the failed gate if any of the following occurs:

- G0 hash mismatch, invalid evidence index, or candidate/rollback drift.
- G1 missing named closure evidence; G2 is approved; G3 valid only within `g3-implementation-execution-authorization-v1.0.0.json` staging V0110/V0111 scope; use of documentation waiver as execution authorization remains a stop condition.
- G2 policy authorization is missing, not approved, or `--require-approved` fails.
- Shared/production target, shared-like DSN, or unapproved DSN override.
- Backup/restore evidence absent or CI not fully green on the exact commit.
- Rehearsal, trigger, privilege, read-back, integrity, idempotency, conflict, or append-only probe fails.
- Retention below 2555 days, legal hold absent, export missing, or purge lacking dual control.
- Incident action lacking ticket, `dba_admin`, distinct approver, export, re-enable, review, or event record.
- Live provider call, credential use, or MCP transport outside an explicit new owner decision.
- Attempt to claim promotion grade, AC closure, release, tag, cutover, or performance readiness from this packet.

## 8. Rollback Boundaries

- Rollback is reverse order only: V0113, V0112, V0111, V0110, subject to named authorization.
- Export `audit.ledger_governance_events` before V0113 rollback because rollback destroys governance evidence.
- V0112 rollback does not drop DBA-provisioned roles.
- V0111 rollback drops only its trigger/function; V0110 tables and rows remain.
- V0110 rollback is destructive, drops both ledger tables, and requires manual `public.schema_migrations` cleanup with retained evidence.
- G3 v1.0.0 authorizes V0110/V0111 staging execution only; rollback, V0112/V0113, and all other actions require separate authorization.

## 9. Source Records

- `v0110-v0111-promotion-approval-package-draft-2026-11-29.md` and `.json`
- `manifest-ledger-governance-policy-template.json` and `manifest-ledger-governance-policy-draft.md`
- `role-grant-policy-owner-decision-2026-11-29.md`
- `retention-policy-owner-decision-2026-11-29.md`
- `incident-response-owner-decision-2026-11-29.md` and `incident-response-runbook-draft-2026-11-29.md`
- `single-signer-separation-waiver-owner-decision-2026-11-29.md`
- `provider-integration-isolated-evidence-2026-11-29.json`
- `v0110-v0113-exact-hash-isolated-rehearsal-evidence-2026-11-29.json`
- `g3-implementation-execution-authorization-v1.0.0.json` (active G3; supersedes draft-not-authorized status for narrow staging-only V0110/V0111 execution)
- `p0-acceptance-evidence-tracker.md`
- `execution-log.md`
- `evidence-closeout-index.json`
