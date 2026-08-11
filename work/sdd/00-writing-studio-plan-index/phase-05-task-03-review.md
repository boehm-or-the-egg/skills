# Phase 5 Task 3 Independent Review

Date: 2026-08-09  
Review package SHA-256: `4f1a5074d13a9ab5887ebe5ecd256906f2c785e89e83060c63f0622caa7168c0`

## Verdict

`REVIEW: FAIL`

No Critical findings. Two Important findings require a scoped fix and same-reviewer re-review.

## Important findings

1. Required JSON containers explicitly set to `null` receive no container-type error. The affected logic includes `project`, `project.north_star`, `resume`, and the required entity collections. A direct `world_rules: null` reproducer returned exactly `{"errors": [], "warnings": []}`. This violates the structural-schema contract and overstates the checkpoint/report container-coverage claims.
2. Two required core invariants are mutation-survivable in the Task 3 evidence. The collision tests do not prove that the project ID participates in global duplicate detection, and the only phase-order test is Task-4-bound and currently errors before it can assert. Mutations omitting the project ID or reordering the core phases still left the focused 21 green and the full split unchanged.

## Confirmed unaffected evidence

- Package and all 12 internal pins matched.
- Task 3 focus: 21/21 green.
- Full module: 26 pass, 14 fail, 7 error, with every nonpass Task-4-owned.
- Task 4 focus: 6 failures and 6 errors.
- All 48 reference-matrix subcases executed.
- Stub replay reproduced 2 failures and 231 errors.
- Input boundary, 100-run determinism, public surface, Task 3 scope, encoding, syntax/import, privacy, validators, and preservation otherwise passed.
- Prior canonical preservation was 35/35; the 36th canonical file was only the validator; four caches remained noncanonical.

## Required fix boundary

- Add behavior-bearing tests that reject explicit `null` for every required object/list container implicated by the finding.
- Add an independent project-ID collision test.
- Add a Task-3-only schema → duplicate → reference phase-order test that does not depend on chronology, transitions, fact-use, report, or CLI.
- Observe focused RED before production changes.
- Make the minimum schema-validation fix; do not implement Task 4 behavior.
- Correct checkpoint/report claims and preserve all prior production/evidence/review artifacts outside the scoped test, validator, checkpoint, and report.
- Re-run the updated Task 3 focus, full partial-GREEN boundary, exact Task 4 RED, official validators, preservation, encoding, privacy, and determinism checks.
