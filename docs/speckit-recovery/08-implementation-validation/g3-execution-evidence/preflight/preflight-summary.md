# G3 Preflight Summary

| Field | Result |
|---|---|
| Run timestamp (UTC) | `2026-12-03T06:08:44Z` |
| Authority | PASS: G3 v1.0.0 `approved`, decision `2026-12-02T00:54:09Z` |
| Scope read-back | PASS: staging-only; `staging-postgres-db.internal`; `equity_screener_staging`; V0110/V0111 |
| Exact hashes | PASS: all four authorized/rollback SHA-256 values match |
| Candidate checker | PASS: `check_migration_candidates.py --json` exit 0 |
| Policy checker | PASS: `check_manifest_ledger_policy.py --json` exit 0 (`status=approved`) |
| Target/tooling | FAIL: `getent hosts staging-postgres-db.internal` failed DNS resolution; local `DATABASE_URL` is `localhost/dividend`, not the G3 target |
| Tooling remediation | PASS at `2026-12-03T14:02:54Z`: Docker-backed `psql`/`pg_isready`/`pg_dump`/`pg_restore` wrappers installed; target still unresolved |
| G2 policy authorization | PASS at `2026-12-03T23:41:23Z`: signed approval recorded; approved policy hash; `check_manifest_ledger_policy.py --require-approved` exit 0; `check_evidence_closeout` exit 0 |
| Preflight rerun | FAIL at `2026-12-03T23:41:23Z`: local Docker DB is `dividend@localhost`, not `equity_screener_staging@staging-postgres-db.internal`; staging DNS, backup/restore, holdout, and scripts remain unresolved |
| Backup/restore | FAIL: no staging backup or restore-test evidence found |
| Frozen holdout | FAIL: `data/holdouts/frozen/holdout-eval-v1-final-2026-12-02/` missing; DEC-002 `snapshot_hash=sha256:pending_initial_freeze_computation` |
| Evaluation/cost scripts | FAIL: `scripts/evaluate_rule_scoring_v1.py` and `scripts/generate_cost_benchmark_evidence.py` are missing |
| Apply | NOT RUN: blocked before mutation |
| Verification/immutability | NOT RUN: no applied schema to verify |
| Holdout evaluation | NOT RUN: holdout and evaluation script unavailable |
| Cost/benchmark results | NOT RUN: script unavailable |
| Ledger integrity | NOT RUN: no staging connection or applied ledger |
| Rollback | NOT REQUIRED: no apply occurred |
| Outcome | **BLOCKED** |
| Promotion claim | `false` |

## Stop conditions triggered

- G3 target could not be proven reachable/isolated as `staging-postgres-db.internal`/`equity_screener_staging`.
- Original `psql` tooling gap was remediated via Docker-backed wrappers; staging DNS/DSN/target proof remains unavailable.
- The local Docker PostgreSQL instance is the `dividend` warehouse at `localhost`, not the authorized G3 staging target.
- Backup/restore capability is not confirmed.
- Frozen holdout is inaccessible and its DEC-002 snapshot hash is still pending.
- Required holdout evaluation and cost/benchmark scripts are absent.

## Non-claims

No migration was applied. No schema/trigger/immutability verification, holdout evaluation, cost/benchmark result, or ledger integrity evidence was produced. This artifact does not authorize production, promotion, AC closure, G6-G11, roles/grants, retention, incident controls, or V0112/V0113. G2 policy authorization is recorded separately and is complete.
