# G3 Apply: NOT RUN

No V0110/V0111 SQL was applied.

Reason: preflight was BLOCKED because the G3 staging target could not be reached/verified (`staging-postgres-db.internal` DNS resolution failed), `psql` is unavailable, no staging backup/restore evidence exists, the frozen holdout is missing with a pending DEC-002 snapshot hash, and required evaluation/cost scripts are absent.

Timestamp (UTC): `2026-12-03T06:08:44Z`  
Stop condition: preflight failure before mutation  
Promotion claim: `false`
