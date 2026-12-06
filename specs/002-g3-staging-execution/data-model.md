# Data Model: G3 Staging Manifest-Ledger Execution

This feature models authorization, execution, verification, and holdout-evaluation evidence. It does not define promotion or acceptance records.

## Entity: G3 Execution Authorization

| Field | Value/Type | Notes |
|---|---|---|
| gate_id | `G3` | Implementation/Execution Authorization |
| status | `approved` | From G3 v1.0.0 |
| decision_date_utc | `2026-12-02T00:54:09Z` | Approval timestamp |
| named_executor | `drelope` | Implementation engineer/deployment lead |
| named_approver | `drelope` | Project owner/execution authority |
| environment_class | `staging` | Only authorized class |
| target_host_sanitized | `staging-postgres-db.internal` | Non-production host |
| target_database | `equity_screener_staging` | Staging DB |
| authorized_versions | `V0110`, `V0111` | No other versions |
| source_artifact | `docs/speckit-recovery/08-implementation-validation/g3-implementation-execution-authorization-v1.0.0.json` | Authority record |

**Relationships**: Has many Migration Candidates; has many Stop Conditions; produces one Execution Evidence Record.

## Entity: Migration Candidate

| Field | Type | Notes |
|---|---|---|
| version | `V0110` \| `V0111` | Authorized version |
| file | path | Candidate SQL path |
| sha256 | 64-hex | Exact authorized hash |
| purpose | string | DDL intent |
| rollback_file | path | Paired rollback path |
| rollback_sha256 | 64-hex | Exact rollback hash |

**Invariants**: Hash must match before apply; files must not be copied/moved as part of this feature; rollback pair must exist.

## Entity: Staging Target

| Field | Type | Notes |
|---|---|---|
| environment_class | `staging` | Required proof |
| host | `staging-postgres-db.internal` | Required |
| database | `equity_screener_staging` | Required |
| dsn_format | `postgresql://<USER>@staging-postgres-db.internal:5432/equity_screener_staging` | Secrets not recorded |
| backup_evidence | artifact ref | Required before apply |
| restore_tested | boolean/evidence ref | Must be true |
| isolation_proof | artifact ref | No shared/production connections |

## Entity: Manifest Ledger Verification

| Field | Type | Notes |
|---|---|---|
| tables_verified | list | `run_manifest`, `manifest_outputs` |
| indexes_verified | list | From V0110 |
| triggers_verified | list | From V0111 |
| update_probe_result | SQLSTATE/text | Expected `23000` |
| delete_probe_result | SQLSTATE/text | Expected `23000` |
| integrity_check_output | artifact ref | `check_manifest_ledger_integrity.py` |
| readback_manifest_hash | hex | Must match stored manifest hash |

## Entity: Frozen Holdout Evaluation

| Field | Value/Type | Notes |
|---|---|---|
| holdout_id | `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` | DEC-002 |
| holdout_snapshot_hash | actual value | Record actual state; `pending_initial_freeze_computation` blocks closure |
| policy_id | `AP-P0-001` | DEC-003 |
| policy_version | `1.0.0` | DEC-003 |
| policy_artifact | `docs/speckit-recovery/08-implementation-validation/dec-003-acceptance-policy-ap-p0-001-v1.0.0.json` | Approved policy file |
| cost_model_id | `COST-MODEL-EQUITY-SCREENER-V1` | DEC-004 |
| benchmark_id | `BENCHMARK-SPX-MATCHED-V1` | DEC-004 |
| run_id | string | Manifest ledger run |
| promotion_claim | `false` | Mandatory non-claim |

**Invariants**: No holdout mutation, no re-training/tuning/cross-validation, no promotion claim; post-hoc policy change invalidates evaluation.

## Entity: Execution Evidence Bundle

| Field | Type | Notes |
|---|---|---|
| bundle_path | `docs/speckit-recovery/08-implementation-validation/g3-execution-evidence/` | Archive location |
| preflight_artifacts | list of paths | Checks, hashes, target isolation, backup/restore, holdout access |
| apply_artifacts | list of paths | V0110/V0111 commands, logs, exit codes |
| verification_artifacts | list of paths | Schema/trigger, probes, integrity, read-back |
| holdout_artifacts | list of paths | Evaluation + DEC-004 evidence |
| rollback_artifacts | list of paths | Readiness or actual rollback evidence |
| deviations | list | Any stop condition/incident |
| promotion_claim | `false` | Mandatory |
| outcome | `pass` \| `fail` \| `blocked` | Must not overclaim |

## State Transitions

```text
planned -> preflight_running -> preflight_failed (stop)
                             -> preflight_passed -> applying_v0110 -> applied_v0110
                                                    -> apply_failed (stop/rollback)
                                                    -> applying_v0111 -> applied_v0111
                                                    -> verify_failed (stop/rollback)
                                                    -> verified -> evaluating_holdout
                                                    -> eval_failed (stop, non-promotion)
                                                    -> eval_recorded -> evidence_assembled
```

No transition reaches `promotion_approved` or `ac_closed` in this feature.
