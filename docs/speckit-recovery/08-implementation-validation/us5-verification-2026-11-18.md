# US5 Verification: As-of and Provenance-Clear Reports

**Feature**: `specs/001-p0-recovery/spec.md`

**Scope**: T036–T040 (P3)

**Status**: Static/code and automated browser runtime verification complete; named human sign-off and fail-closed historical decision recorded by `drelope / project owner` on 2026-11-29; full AC-P0-08 closure pending

## T036 — Provenance labels

`app/views/dashboard.py` `_reports()` emits `resolved_as_of`, `generated_at_utc`, `run_ref`, storage mode, historical-selection status, and simulation caveats. Verified by `test_reports_include_provenance_metadata_and_caveat`.

## T037 — As-of selection

A fail-closed Report as-of selector was added. Selecting any historical date produces an explicit unavailability warning and no historical report. Verified by `test_report_as_of_choice_fails_closed_for_historical_dates`.

## T038 — Run-keyed report persistence

`_persist_report_payload()` writes opt-in report payloads to `<root>/<run_id>/report.json` with content hashes and idempotent reruns. The UI exposes an explicit persistence checkbox/button. Verified by `test_report_payload_is_run_keyed_and_idempotent`.

## T039 — Export labels

Download filenames include report type, resolved as-of, and generated timestamp; exported markdown retains provenance and caveat labels. Verified by `test_report_download_filename_includes_as_of_and_generated_marker` and `test_exported_report_retains_provenance_and_caveat`.

## T040 — UNK-004 checklist

`docs/speckit-recovery/06-execution-prep/unk004-ui-verification-checklist.md` records static/code PASS, automated Chromium/Playwright runtime PASS for checks 1–10, and named human sign-off by `drelope / project owner` on 2026-11-29. Evidence is in `unk004-ui-runtime-verification-2026-11-29.json`, two screenshots, the downloaded report, the raw browser observations, and the headless AppTest log. The historical-report decision is recorded as fail-closed in `reports-center-asof-contract-draft.md`.

## US5 checkpoint

Report provenance and fail-closed as-of labeling are reviewable and were confirmed in a running non-production browser session against an isolated database. Isolated V0110/V0111 candidate DB/CLI run-keyed persistence, read-back, integrity, idempotency, and append-only evidence is recorded in `p0-run-keyed-ledger-evidence-2026-11-29.json`. Named human sign-off and the fail-closed historical decision are recorded; production API/pipeline integration tests and V0110/V0111 promotion gates remain pending; AC-P0-08 is not fully verified.
