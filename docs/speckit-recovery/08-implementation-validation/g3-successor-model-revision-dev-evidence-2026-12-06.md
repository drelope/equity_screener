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
