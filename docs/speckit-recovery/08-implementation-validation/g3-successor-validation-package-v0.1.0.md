# G3 Successor Validation Package (DRAFT planning record)

| Field | Value |
|---|---|
| Package | `G3-SUCCESSOR-VALIDATION-PACKAGE-V0.1.0` |
| Status | draft_planning (not approved, not executed) |
| Date | 2026-12-06 |
| Owner decision basis | `holdout-failure-disposition-draft-2026-12-06.md` (new holdout authorized for a future model revision) |
| Failed holdout (closed) | `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` (hash `sha256:61d368bcdd48d3c4a98d08b6c25abf37699e890f87cd501bc7f45b7c5c643d3d`, 2025-10-31, 2618 rows) — **no reuse, no tuning** |
| Promotion claim | false |

## 1. Purpose

Define the minimum planning package for a future model revision and its successor frozen-holdout evaluation. This package authorizes no implementation, no freeze, no evaluation run, no promotion, and no AC closure.

## 2. Revision scope (future model revision)

The successor revision must be a **new model revision** (new revision id/version; not an in-place retune of the failed evaluation). Scope is limited to changes that can plausibly address the observed C1 failure mode while preserving governance controls.

In scope (candidate):
- Signal/ranking logic that produced negative rank IC (review feature directionality, scaling, weighting, and score composition).
- Feature eligibility/quality guards that prevent stale or degenerate inputs from dominating rank.
- Deterministic scoring-path changes covered by tests and manifest/run identity.
- Portfolio construction remains `top-n-derivation-v1` / `LONG_COUNT` (owner decision 2026-12-06; no new freeze authorized by that decision).

Out of scope:
- Any use of `HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` for tuning, feature selection, threshold selection, or debugging feedback loops.
- Production cutover, promotion, release/tag, AC closure.
- AC-P0-08 production-integration evidence (deferred).
- AI-IOS-AMEND-001 ratification/preparation (deferred).
- Rule-scoring default change (`rule_scoring_v1` remains production default until separately authorized).

## 3. Hypotheses (pre-registered, to test on successor holdout only)

| ID | Hypothesis | Failure signal it addresses | Falsification |
|---|---|---|---|
| H1 | Score direction/composition is misaligned with forward returns, causing negative rank IC. | mean rank IC `-0.1279841166` (FAIL) | Successor holdout mean rank IC <= 0 under identical C1 rule |
| H2 | Feature scaling/normalization or stale-feature leakage within the candidate set degrades rank ordering (without using the failed holdout). | Negative IC with small positive net spread | Rank IC does not improve on successor holdout; ablation on non-holdout dev data shows no directionality issue |
| H3 | The small positive net spread (`+0.0049947183`) was not robust and may not persist. | Spread passed but IC failed | Successor holdout net return spread <= 0 |
| H4 | Concentration risk remains material under retained `top-n-derivation-v1`/`LONG_COUNT`. | 11/11 sector tolerance breaches on prior evaluation | Exposure report still shows unmanaged concentration; recorded as risk (not a C1 gate unless owner adds one) |

All hypotheses are evaluated only after successor holdout freeze and execution authorization. No hypothesis may be "confirmed" by iterating on the failed/closed holdout.

## 4. New freeze / snapshot requirements (DEC-002 compatible)

Before any successor evaluation:

- Create a new holdout id: `HOLDOUT-EVAL-V2-CANDIDATE-<YYYY-MM-DD>` (date = freeze date).
- Select an as-of window/snapshot **not equal to** the closed holdout snapshot and not used for model-revision development decisions.
- Record `snapshot_hash` (SHA-256), `freeze_date_utc`, owner, storage location, row count, schema validation, missing/duplicate checks.
- Store under `data/holdouts/frozen/<holdout-id>/` (gitignored) with a freeze report in `g3-execution-evidence/preflight/`.
- Apply DEC-002 freeze protocol: read-only, hash recorded, no modifications after freeze, evaluation restricted to approved policy.
- Access follows `holdout-access-policy-v1.0.0.md`; integrity verified before evaluation.
- Produce a new DEC-002 freeze record/amendment for the successor holdout (do not overwrite v1.0.0 history; append a new versioned record).

## 5. Holdout window (selection criteria)

The actual window is selected at freeze time; it must satisfy:

| Criterion | Requirement |
|---|---|
| Temporal relation | Post-dates the model-revision training/selection data cutoff; no overlap with closed holdout as-of `2025-10-31` snapshot used for the failed run |
| Minimum size | >= 1 evaluation period; prefer >= 2 periods if data quality allows (to reduce single-period fragility noted in C1 limitation) |
| Data quality | `missing_rate` and duplicate policy documented; schema validation passed; PIT/availability constraints satisfied |
| Eligibility | All rows PIT-eligible for the chosen as-of date(s); no post-as-of data |
| Independence | Not inspected for model tuning; only accessed through approved evaluation protocol after freeze |
| Benchmark/exposure inputs | SPX return series and available exposure inputs for the same window; missing inputs recorded as blockers/limits, not silently omitted |

Candidate window placeholder (to be confirmed at freeze): first eligible quarterly/period-end as-of after the revision cutoff with complete PIT inputs and benchmark coverage, excluding `2025-10-31`.

## 6. Success thresholds for C1

Primary gate (unchanged, owner-approved C1 v1.1.0):

| Metric | Threshold | Source |
|---|---:|---|
| `mean_rank_ic` | `> 0.0` | `holdout-evaluation-record.json` metrics.mean_rank_ic |
| `net_return_spread` | `> 0.0` | `cost-benchmark-evidence-record.json` summary.return_spread_net_mean |
| Combination | all (AND) | `dec-003-c1-threshold-v1.1.0.json` |

Required reporting (not additional pass gates unless owner approves):
- 95% CI for mean rank IC (descriptive; report lower/upper bound).
- Gross/net return, cost drag, turnover, benchmark return/spread.
- Exposure report (sector/market-cap/factor) with explicit blocked/missing inputs.
- Two clean-environment reproducibility hash comparison.

Readiness-improvement signal for deferred work: successor holdout demonstrates C1 PASS with reproducible evidence and no governance blockers. This does **not** authorize promotion by itself.

## 7. Required evidence artifacts

The successor evaluation is incomplete without:

- `preflight/holdout-freeze-report-<date>.json` and new DEC-002 freeze record JSON/md.
- `preflight/governance-readiness-audit-<date>.json` (0 blockers, no promotion claims).
- `preflight/g3-methodology-inputs-<date>.json` and benchmark return input for the window.
- `holdout-evaluation/holdout-evaluation-record.json` (metrics, provenance, hash).
- `holdout-evaluation/cost-benchmark-evidence-record.json` + gross/net CSVs.
- `holdout-evaluation/acceptance-threshold-result.json` (C1 rule result, CI).
- `holdout-evaluation/exposure-match-report.json` (complete or explicit partial/blockers).
- `verification/c3-two-executions.json` (hash-equivalent clean runs).
- `verification/manual-exposure-report-<asof>.json`.
- `g3-holdout-outcome-<date>.md` and updated `g3-execution-evidence-record.json`.
- Execution-log row and tracker update; evidence closeout pass.

## 8. Deferred (explicit)

- AC-P0-08 production-integration evidence: deferred until successor holdout demonstrates readiness improvements.
- AI-IOS-AMEND-001 ratification preparation: deferred until successor holdout demonstrates readiness improvements.
- AI-IOS scope remains reference-only / blocked per `ai-ios-scope-disposition-2026-12-05.md`.
- Spread-robustness policy is versioned/approved (`dec-003-spread-robustness-policy-v1.0.0.json`, `SPREAD-ROBUSTNESS-WINSOR-P1P99-V1`) and implemented as diagnostic/gated metric in code+tests. Successor freeze, formal evaluation, and promotion remain blocked until a successor candidate passes pre-registered dev criteria and owner authorizes freeze/evaluation.

## 9. Exit criteria for this planning package

This package is complete when reviewed by owner. It becomes executable only after: model revision implemented+tested, successor holdout frozen, governance readiness audit passes, and owner authorizes the evaluation run.
