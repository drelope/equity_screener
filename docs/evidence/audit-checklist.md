# M1 Audit Checklist

## Canonical Evidence

- [x] m1.md exists
- [x] m1-ci-evidence.md exists
- [x] m1-attestation.md exists

## CI Evidence

- [x] Workflow run exists
- [x] Workflow URL recorded
- [x] Workflow success verified
- [x] Tested SHA recorded
- [x] SHA exists in repository history

## Documentation Integrity

- [x] No TBD values
- [x] No TODO values
- [x] No placeholder URLs
- [x] No placeholder SHAs
- [x] No unsupported claims
- [x] No contradictory statuses

## Governance

- [x] Attestation completed
- [x] Attestation references CI run
- [x] Attestation references tested SHA
- [x] Attestation committed

---

## Status Determination

### BLOCKED

Use when:

- CI URL missing
- SHA missing
- placeholders remain
- evidence missing

### CI PASS

Use when:

- workflow verified
- URL verified
- SHA verified
- evidence committed

### COMPLETE

Use when:

- CI PASS achieved
- attestation completed
- audit checklist complete
- no unsupported claims remain
