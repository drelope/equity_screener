# G3 Owner Ruling Sheet (DRAFT, not approved)

**Purpose**: One place for the owner to accept, change, or reject a recommended ruling for each item in `g3-spec-gap-register-2026-12-03.md`. Nothing here is a decision until the owner fills the Ruling column and signs. No DEC record has been edited.

**Owner / date / signature**: PENDING_OWNER_INPUT

Rulings marked **Blocking** must be settled before the holdout is frozen, because they change the frozen content or the hash. Rulings marked **Later** can follow without invalidating the freeze.

## Order of work

1. Rule on the Blocking items (section 1).
2. Build the holdout source CSV and run `scripts/freeze_holdout.py` (dry run, then `--execute`).
3. Record the printed hash and freeze fields in DEC-002 (owner action).
4. Provide the staging DSN, backup, and restore proof (section 3).
5. Run the runbook.

## 1. Blocking rulings (before freeze)

| Gap | Question | Recommendation | Ruling |
|---|---|---|---|
| B1 | Holdout layout | Accept `holdout.csv`: `security_id, as_of_date, composite_score, forward_return, price` plus optional `benchmark_return`. Dates strictly later than the data used to build or tune `rule_scoring_v1` | |
| B1 | Which dates and universe | Owner picks; one forward window per period; list the universe rule in the freeze report | |
| B2 | Directory hash algorithm | Adopt `g3_holdout.compute_directory_hash` (SHA-256 over sorted `relpath` + file hash) | |
| B3 | Scores in the freeze | Precompute `composite_score` from the as-of feature snapshot and freeze it, so the holdout evaluation does not rerun feature engineering ("no transformations") | |
| D8 | Benchmark series | Include a point-in-time `benchmark_return` column for the same window, from a named, licensed source; otherwise benchmark evidence stays blocked | |
| D8 | Exposure inputs | Either add sector/market-cap/factor weights to the holdout (changes the layout, so decide now) or amend DEC-004 to drop automated exposure matching and rely on a manual monthly report | |

## 2. Later rulings (do not change the freeze)

| Gap | Question | Recommendation | Ruling |
|---|---|---|---|
| C1 | Model-performance threshold | Amend DEC-003 (new version) with a numeric rule, e.g. mean rank IC > 0 with a stated confidence level and net-of-cost spread vs benchmark > 0. Without it G3 can only record descriptive metrics | |
| C2 | Applicability of uptime/latency/alert checks to a one-shot evaluation | Rule them not applicable to G3 holdout evaluation; keep for deployment gates | |
| C3 | "Two independent clean executions" | Satisfy by running on two separate clean environments (e.g. local and CI) and comparing metric hashes | |
| D1 | Portfolio rule | Top-N equal weight, rebalance each forward window, N chosen by the owner | |
| D2 | 1-day intraday costs vs multi-day windows | Apply the per-trade costs once per rebalance; scale financing by window length (current script behaviour) | |
| D3 | Overlap of market impact and temporary/permanent impact | Keep summed (conservative) | |
| D5 | Fed Funds level | Use the effective rate on the first day of each window if a series is available; otherwise one stated constant | |
| D6 | Leverage | 0.0 (unlevered long-only), so financing cost is nil | |
| D7 | Gross return formula | Use total return including dividends as the gross measure; amend the formula text to drop "minus dividends paid out" | |
| D9 | Sharpe/IR annualisation | Report per period and annualised with sqrt(periods per year) | |

## 3. Artifacts and access (owner-provided)

| Gap | Item | Recommendation | Done |
|---|---|---|---|
| A1 | `holdout-access-policy-v1.0.0.md` | Write it from DEC-002 `access_control` (3 roles, MFA, revocation); single-signer limits stated | |
| A2 | `cost-benchmark-evidence-package-v1.0.0.md` | Generate it from the script outputs after the run, not before | |
| A3 | `artifact_sha256` that cannot match the file holding it | Re-point it at the access policy / evidence package, or drop the field | |
| A4/A5 | Real holdout and hash | Via `scripts/freeze_holdout.py`; keep `data/holdouts` ignored but commit the freeze report and hash | |
| A6 | Stale `draft_not_approved` in the two `.md` record templates | Mark them superseded by the approved JSON records | |
| E | Staging DNS/DSN | Provide, or ratify the local `stage_postgres` as the G3 target by amending the G3 record | |
| E | Staging backup and restore proof | `pg_dump -Fc` plus a restore test into a scratch DB; save outputs under `preflight/` | |
| - | Contract typo `--run_id` | Change to `--run-id` in the G3 contract and tasks | |

## 4. Programmatic status (2026-12-04, not a ruling)

**Resolved**
- A1: access policy approved 2026-12-04; sign-off hash `08fd3d6e…`.
- A3: owner-directed re-point; DEC-002/DEC-004 hashes now verify against their referenced artifacts.
- A6: markdown templates marked superseded by the approved JSON records.
- E (target only): owner ratified local `stage_postgres`; preflight PASS and backup/restore proof recorded.
- Contract typo: `--run_id` corrected to `--run-id` in the contract, plan, quickstart, and tasks.

**Owner decisions recorded 2026-12-04** (`g3-methodology-decision-2026-12-04.md`)
- B2: adopt `g3_holdout.compute_directory_hash`; C2: uptime/latency/alert checks not applicable to the one-shot G3 evaluation.
- D2: `window_days = 1` (daily); D3: keep impact components summed; D6: `leverage = 0.0` (unlevered).
- D5: `fed_funds_rate = 0.0389` (DFF 3.89%, 2026-12-03).
- D7: gross measure is total return including dividends; D9: report per period and annualised with `sqrt(periods per year)`.
- D8: FRED `SP500` price index NOT accepted; a licensed SPX total-return series is required.

**Holdout freeze (B1/B3)** recorded 2026-12-05T06:04:09Z: 2025-10-31, 2,618 rows,
snapshot hash `sha256:61d368bc…`, in `dec-002-holdout-freeze-amendment-2026-12-04.md`.

**Rulings recorded 2026-12-05**
- D1: adopt `top-n-derivation-v1` (`top_n = portfolio.LONG_COUNT` = 15).
- D8: accept Yahoo `^SP500TR` as the total-return benchmark source; automated exposure matching dropped in favour of the manual monthly report.

**Still pending**
- C1 numeric model threshold; C3 definition of two independent clean executions.
- The manual monthly exposure report itself.
- G3 apply/verification and manifest-ledger correlation on the ratified staging target.

**Current readiness**: cost/benchmark evidence generated (`status=complete`, `blockers=[]`); governance readiness auditor reports 0 blockers. `promotion_claim=false`; no G3 apply yet.

## 5. Non-claims

Recommendations only. No approval, DEC closure, G3 execution, promotion, or AC closure is created by this sheet.
