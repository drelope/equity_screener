# Successor Model Revision Dev Evidence (DRAFT, non-promotion)

schema: successor_model_dev_evidence/v1
status: draft_dev_only
date: 2026-12-06
promotion_claim: false

## Revision

- Baseline (default, unchanged): `rule_scoring_v1`
- Candidate revision id: `rule_scoring_v2_candidate` (`src/crispdm/versioning.py`)
- Code change: `src/crispdm/scoring.py` `score(..., model_version=...)` inverts `appreciation_score` only for the v2 candidate (H1/H2 hypothesis: momentum/appreciation direction misaligned with forward-return evaluation). v1 path unchanged.
- Test: `tests/test_scoring.py::test_v2_candidate_inverts_appreciation_for_h1_h2_dev_signal` (dev synthetic frame only).

## Evidence boundary

- No closed holdout used (`HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02` remains closed/no reuse/tuning).
- No successor holdout frozen or evaluated.
- No benchmark/cost/exposure/C3 successor package produced.
- This is dev-only code evidence, not approval/promotion evidence.

## Verification

- `pytest tests/test_scoring.py tests/test_g3_holdout_scripts.py tests/test_check_acceptance_threshold.py` => 63 passed.
- `ruff check` on changed files => passed.

## Next required (blocked/owner-gated)

1. Owner approves successor revision scope + candidate window.
2. Freeze new DEC-002 holdout (`HOLDOUT-EVAL-V2-CANDIDATE-<date>`), new hash/window, no 2025-10-31 reuse.
3. Run readiness audit + authorized evaluation + full evidence package (C1, cost/benchmark, exposure, C3 two-clean-env hash).
4. Only after reproducible C1 pass revisit AC-P0-08 production integration and AI-IOS-AMEND-001 ratification.

## Dev-only sanity (non-holdout, non-candidate-freeze window)

Window: 2025-08-29 (excluded: closed holdout 2025-10-31; candidate freeze window 2025-09-30). Not used for tuning closed holdout.

| model | rows | mean_rank_ic | top-bottom quintile spread |
|---|---:|---:|---:|
| rule_scoring_v1 (default) | 3190 | 0.0390207196 | -0.0805067796 |
| rule_scoring_v2_candidate | 3190 | -0.031331178 | -0.0633546507 |

Result: v2 candidate did **not** improve IC on this dev slice (worse). Candidate remains non-default/unpromoted; no holdout used. Further revision work needed before owner freeze/evaluation.

## H5 candidate (pre-registered, dev-only)

- Candidate: `rule_scoring_v3_candidate` (invert `dividend_income_score` only), non-default.
- Pre-registered windows (independent of diagnostics): 2025-03-31, 2025-01-31, 2024-11-29, 2024-09-30. Excluded closed holdout 2025-10-31, candidate freeze 2025-09-30, and diagnostic windows 2025-08-29..2025-04-30.
- Result (FAIL preregistered dev criterion): v1 mean rank IC `0.083214`, spread `-0.011725`; v3 mean rank IC `0.016515`, spread `-0.046301`.
- Decision: H5 not supported; keep `rule_scoring_v3_candidate` non-default/unpromoted. No freeze/evaluation/promotion.
