# UNK-004 Reports Center UI Verification Checklist (Human)

| Field | Value |
|---|---|
| Date | 2026-11-15 |
| Status | **Automated/browser runtime verification PASS 2026-11-29; named human sign-off recorded by drelope / project owner 2026-11-29; fail-closed historical-report decision approved** |
| Related | `UNK-004`, `FR-REP-02`, `BI-37`, `AU-09`, `DA-20`, `reports-center-asof-contract-draft.md` |

## Pre-check (repo/runtime evidence already gathered)
- [x] Code evidence: `app/views/dashboard.py` generates deterministic in-memory markdown from loaded context; headers/filename use latest/path dates; no inspected persistence or stored `resolved_as_of`/`fetch_time` fields.
- [x] Runtime reachability: Streamlit container/service health reachable at `127.0.0.1:8501` (`/_stcore/health` ok) at 2026-11-15 check.
- [x] Code-level provenance verified: `_reports()` emits `resolved_as_of`, `generated_at_utc`, `run_ref`, storage mode, historical-selection status, and caveat labels; `test_reports_include_provenance_metadata_and_caveat` passes.
- [x] Code-level export verified: download filenames include report type, resolved as-of, and generated timestamp; `test_report_download_filename_includes_as_of_and_generated_marker` passes.
- [x] Code-level historical selection verified: historical dates fail closed with an explicit unavailability warning; `test_report_as_of_choice_fails_closed_for_historical_dates` passes.
- [x] Run-keyed persistence verified: report payloads write to `<run_id>/report.json` with content hashes and idempotent reruns; `test_report_payload_is_run_keyed_and_idempotent` passes.
- [x] Interactive UI behavior confirmed by automated Chromium/Playwright browser in a running non-prod environment; named human sign-off recorded by drelope / project owner on 2026-11-29.

## Environment
| Field | Entry |
|---|---|
| Date/time checked | 2026-11-29T03:22:43Z |
| Checker name/role | agent (automated Chromium/Playwright); named human reviewer drelope / project owner |
| Environment (local/non-prod/prod-readonly) | local non-prod Streamlit 1.67.0 with Chromium headless shell 159.0.8154.6 / Playwright 1.65.2 |
| App URL | `http://127.0.0.1:8502/dashboard` |
| Code version/SHA | `56a16c248a9acf169a1734524c4e785aea849275` |
| DB/data context notes | Isolated disposable Docker PostgreSQL on `127.0.0.1:55439`; transient in-memory report; persistence checkbox unchecked; no shared/production DB writes |

## Checklist
| # | Check | Expected/target contract | Observed | Pass/Fail/Gap | Evidence (screenshot/note) |
|---|---|---|---|---|---|
| 1 | Navigate to Reports Center tab/page | Reports Center accessible | HTTP 200; title `Dividend Equity CRISP-DM`; Reports Center tab present | Pass (browser) | `unk004-reports-center-latest-2026-11-29.png` |
| 2 | Resolved report as-of displayed | Explicit `resolved_as_of`/report date shown (not ambiguous) | Body and download showed `Resolved as-of`/`resolved_as_of` `2026-11-01` | Pass (static + browser) | `tests/test_dashboard_view.py::test_reports_include_provenance_metadata_and_caveat`; `unk004-ui-runtime-verification-2026-11-29.json` |
| 3 | Generation/fetch time displayed | `generated_at`/`fetch_time` shown (UTC or labeled timezone) | Body and download showed `Generated (UTC)`/`generated_at_utc` `2026-11-29T03:22:43+00:00` | Pass (static + browser) | same test; `unk004-morning-note-2026-11-01-20261129T032243Z.md` |
| 4 | Data/context date labeling | Labels distinguish latest score/formation/context dates as applicable | Downloaded report showed `formed` `2026-10-01` and `latest_context` `2026-11-01` | Pass (download) | `unk004-morning-note-2026-11-01-20261129T032243Z.md` |
| 5 | Historical as-of selection | User can select historical `report_as_of` or UI clearly states not supported | Selector offered `2026-11-01` and `2026-10-01`; selecting `2026-10-01` produced explicit unavailability warning | Pass (static + browser) | `tests/test_dashboard_view.py::test_report_as_of_choice_fails_closed_for_historical_dates`; `unk004-reports-center-historical-warning-2026-11-29.png` |
| 6 | Historical report correctness (if supported) | Output bounded to selected as-of context (not wall-clock/latest leakage) | Historical reports are not supported in this implementation; warning states the current-context report is not a substitute and resolved report content is absent after selection | Pass (fail-closed) | `unk004-reports-center-historical-warning-2026-11-29.png`; `unk004-ui-runtime-verification-2026-11-29.json` |
| 7 | Report metadata/provenance | report type/id/run/input identifiers or manifest refs visible or in artifact | Downloaded report retained `run_ref` `5b8083ce7e1647db`, storage mode, and historical-selection status | Pass (browser) | `unk004-morning-note-2026-11-01-20261129T032243Z.md` |
| 8 | Download filename/content | Filename/content include as-of/run identifiers as applicable; content matches displayed report | Filename `morning-note-2026-11-01-20261129T032243+0000.md`; content retained provenance and caveat | Pass (static + browser) | `test_report_download_filename_includes_as_of_and_generated_marker`, `test_exported_report_retains_provenance_and_caveat`; downloaded report artifact |
| 9 | Persistence/retrieval | Previously generated reports retrievable with same metadata (or explicitly transient) | Default remained transient in-memory draft; persistence checkbox unchecked; no persist action clicked | Pass (transient contract) | `test_report_payload_is_run_keyed_and_idempotent`; `unk004-ui-runtime-verification-2026-11-29.json` |
| 10 | Caveats/labels | Deterministic/simulation/caveat labels present as required | Body and download showed simulation caveat and `no analyst approval is implied` | Pass (browser) | `unk004-reports-center-latest-2026-11-29.png`; `unk004-browser-observations-2026-11-29.json` |

## Findings summary
| Gap ID | Finding | Severity | Related contract item | Recommended action |
|---|---|---|---|---|
| OBS-001 | Chromium logged two 404 console errors traced to Streamlit internal requests under the `/dashboard` path (`/dashboard/_stcore/host-config`, `/dashboard/_stcore/health`); page returned HTTP 200 and report checks passed | Low | Runtime environment note | Confirm reverse-proxy/base-path handling before deployment; no report-data gap inferred |
| SIGN-001 | Automated browser evidence was reviewed and signed off by drelope / project owner on 2026-11-29; fail-closed historical-report behavior approved | Resolved | UNK-004 closure / AC-P0-08 | Recorded in Sign-off section; production API/pipeline evidence remains separate |

## Sign-off
- **Result:** Automated browser runtime PASS for latest-context provenance, exported report provenance, and historical fail-closed behavior; named human sign-off recorded by drelope / project owner on 2026-11-29; historical report generation remains fail-closed by owner decision; AC-P0-08 remains partial pending production API/pipeline integration evidence and V0110/V0111 promotion gates
- **Attachments:** `unk004-ui-runtime-verification-2026-11-29.json`, `unk004-headless-probe-2026-11-29.log`, `unk004-browser-observations-2026-11-29.json`, `unk004-reports-center-latest-2026-11-29.png`, `unk004-reports-center-historical-warning-2026-11-29.png`, `unk004-morning-note-2026-11-01-20261129T032243Z.md`
- **Reviewer/date:** agent / 2026-11-29 (automated); drelope / project owner / 2026-11-29 (named human sign-off)
- **Tracker updated:** `decision-unknown-tracker.md` (UNK-004); `p0-acceptance-evidence-tracker.md` (AC-P0-08); `reports-center-asof-contract-draft.md` (fail-closed annotation)
