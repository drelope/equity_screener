# M1 CI Evidence

## Status

CI PASS

## Workflow Evidence

Workflow Name:

CI

GitHub Actions Run URL:

https://github.com/drelope/equity_screener/actions/runs/46188464459

Owner-supplied CI run URL:

https://github.com/drelope/equity_screener/actions/runs/46188464476 (Governance Validation run; successful on the tested SHA)

Workflow Result:

Success — all PR #11 checks passed on the tested SHA.

Post-merge CI evidence was also recorded for the merge result:

- Merge commit: `1bbc3ee518a990cbf917b4966218c0710d880aae`
- Post-merge CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46192761808`
- Post-merge CI result: success — all checks passed on `main`
- Evidence-record commit CI run URL: `https://github.com/drelope/equity_screener/actions/runs/46192178631`
- Evidence-record commit: `3319ca7acb52b93f0eac562655070b3dc4ee852e`

## Tested Commit

Branch:

fix/remove-m1-approval-claims

Commit SHA:

e6c3bd234afb484fdeb1b66f79060c4f320c5baa

## Approval Reference

Approver:

drelope

Approval Date:

2026-11-27

Approved SHA:

e6c3bd234afb484fdeb1b66f79060c4f320c5baa

## Validation

A valid CI record includes:

- real GitHub Actions workflow URL
- successful workflow result
- tested SHA
- commit existing in repository history

## Evidence Validity Rules

The following invalidate a CI PASS claim:

- blank workflow or commit fields
- URLs that are not GitHub Actions run URLs
- sample or non-existent commits
- failed workflow results
- URLs whose commit differs from the tested SHA

Invalid evidence requires a blocked status until corrected by a new commit without history rewrite.
