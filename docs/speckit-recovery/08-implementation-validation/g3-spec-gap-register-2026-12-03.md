# G3 Spec-Gap Register (DEC-002 / DEC-003 / DEC-004)

**Status**: Draft, non-normative. Records why the evaluation and cost scripts cannot be treated as complete implementations of the approved decisions. No decision record was edited; each item needs an owner decision (amendment or clarification) before G3 holdout evidence can be called conclusive.

**Scripts**: `scripts/evaluate_rule_scoring_v1.py`, `scripts/generate_cost_benchmark_evidence.py`, `src/crispdm/g3_holdout.py`, `tests/test_g3_holdout_scripts.py`.

**Non-claims**: promotion_claim=false; no DEC-003/DEC-004 closure; no G3 execution.

## A. Missing or unverifiable artifacts (verified 2026-12-03)

| # | Gap | Evidence | Needed |
|---|---|---|---|
| A1 | `holdout-access-policy-v1.0.0.md` is referenced by DEC-002 but does not exist | `ls` of this directory | Create/approve it, or amend DEC-002 |
| A2 | `cost-benchmark-evidence-package-v1.0.0.md` is referenced by DEC-004 `artifact_tracking.evidence_path` but does not exist | `ls` | Create it, or amend DEC-004 |
| A3 | `artifact_sha256` in DEC-002 (`3732dc72...`) and DEC-004 (`41d30253...`) does not equal the SHA-256 of the file that holds it (`2e3cff35...`, `bab05095...`). A file cannot contain its own hash | `sha256sum` | Decide what the hash covers (e.g. the evidence package), or drop the field |
| A4 | DEC-002 `snapshot_hash` is `sha256:pending_initial_freeze_computation`; size, record count, and quality snapshot are pending | DEC-002 JSON | Freeze the holdout, record the hash |
| A5 | `data/holdouts/frozen/holdout-eval-v1-final-2026-12-02/` does not exist (and `data/holdouts` is git-ignored) | preflight evidence | Create the holdout; decide where the hash is preserved in git |
| A6 | Markdown templates `dec-002-...-record.md` and `dec-004-...-record.md` still say `draft_not_approved` while the JSON records say `approved` | both files | Reconcile or mark the templates superseded |

## B. DEC-002 (holdout)

| # | Gap | Script handling |
|---|---|---|
| B1 | No holdout content or schema is defined (which dates, which universe, which columns, how `composite_score` is produced) | Proposed layout `holdout.csv` with `security_id, as_of_date, composite_score, forward_return, price` [+ `benchmark_return`]. **Requires owner confirmation** |
| B2 | Directory hash algorithm is unspecified | `g3_holdout.compute_directory_hash`: SHA-256 over sorted `relpath\0filehash\n`. Owner must adopt it before freezing |
| B3 | "No transformations" vs. evaluating a scoring model: unclear whether scores are precomputed in the freeze or computed at evaluation time | Assumes precomputed `composite_score` |
| B4 | Freeze says read-only `0444`; the evaluation protocol requires MFA/role checks that cannot be verified from a script | Script checks file mode only; role/MFA/access logs remain manual evidence |

## C. DEC-003 (acceptance policy)

| # | Gap | Script handling |
|---|---|---|
| C1 | The 6 criteria and 10 blocking checks are software-release gates (CI, coverage, defects, availability, p95 latency). There is **no numeric model-performance threshold** | Verdict is always `not_determinable`; metrics are descriptive only |
| C2 | Several checks (uptime, error rate, trace retention) do not apply to a one-shot evaluation | Out of script scope; each needs an owner applicability ruling |
| C3 | "Two independent clean executions" | Script checks only two in-process runs for identical canonical hash. A true clean-environment pair is still required evidence |

## D. DEC-004 (cost/benchmark)

| # | Gap | Script handling |
|---|---|---|
| D1 | No portfolio construction rule (top-N, weighting, rebalance frequency "TBD") | `--top-n` required; equal weight; full rebalance every period (conservative). Owner must specify |
| D2 | Cost model assumes 1-day intraday VWAP holding; `forward_return` windows are multi-day | `--window-days` required; financing scales by `window_days/252`. Inconsistency needs ruling |
| D3 | Market impact (1.5 bps) and temporary/permanent impact (0.75 + 0.375 bps) may overlap | Summed (conservative); components logged |
| D4 | Spread is in cents; costs elsewhere in bps | Converted using holdout `price`: `cents / 100 / price * 1e4` |
| D5 | Fed Funds level given only as "approx 5.33%" | `--fed-funds-rate` required |
| D6 | Financing rate applies to a "fully invested, no cash drag" portfolio | `--leverage` required (0 = no financing cost) |
| D7 | Gross formula "(Ending - Dividends Paid Out)/Beginning - 1" contradicts "assumes reinvestment of dividends" | Uses holdout `forward_return` as given (total return); formula not implemented literally |
| D8 | SPX benchmark series and sector/market-cap/factor exposures are not in the repo or the holdout layout | `benchmark_return` column optional; exposure match reported `blocked_missing_inputs`, never approximated. Net result for the benchmark applies the portfolio's per-period costs (DEC-004 "same costs") |
| D9 | Sharpe/IR are per-period, not annualised; no annualisation rule given | Reported per period |

## E. G3 execution prerequisites (unchanged)

Staging DNS/DSN for `staging-postgres-db.internal`; staging backup and restore proof; frozen holdout and DEC-002 hash. The local `stage_postgres` run is a substitute, not G3 evidence.

## F. Behaviour against the real repository (2026-12-03)

Both scripts exit 2 with `dec002_snapshot_hash_pending` and `holdout_directory_missing`: the same blockers the G3 preflight recorded.

## G. Programmatic preparation (2026-12-04, non-normative)

| Gap | Prepared artifact | Still required from owner |
|---|---|---|
| A1 | RESOLVED: `holdout-access-policy-v1.0.0.md` approved 2026-12-04; sign-off `holdout-access-policy-signoff-2026-12-04.md` (sha256 `08fd3d6e…`) | A3: record signed path/hash in DEC-002 by owner amendment |
| A2 | RESOLVED: cost/benchmark evidence run complete (`status=complete`, `blockers=[]`) with `top-n-derivation-v1`, `^SP500TR` benchmark, daily window, 0.0 leverage; package updated | C1 threshold and C3 two-clean-execution definitions remain later rulings |
| A3 | RESOLVED: owner directed re-point; `dec-artifact-hash-amendment-2026-12-04.md`, corrected DEC-002/DEC-004 `artifact_tracking` | DEC-004 hash refresh after A2 evidence generation remains an owner action |
| A4/A5 | RESOLVED: holdout frozen 2026-12-05T06:04:09Z, 2,618 rows, `sha256:61d368bc…`, recorded in DEC-002 by owner direction | None; data/holdouts remains git-ignored |
| D8 | FRED `SP500` price index observed but rejected by owner; exposure inputs remain absent | Licensed SPX total-return series and exposure inputs (or amended DEC-004) |
| E | RESOLVED (target only): owner ratified local substitute 2026-12-04; preflight rerun PASS | Holdout and artifact gaps A1/A2/A3/A4/A5 remain; original staging host never used |

No item in this section closes a gap; all Ruling fields remain blank until the owner signs.
