# Phase 5 Task 3 Fix Round 1 Scoped Re-review Package

Date: 2026-08-09  
Reviewer: same independent reviewer as the original Task 3 review  
Mode: read-only

## Integrity gate

Recompute this package SHA-256 and all pins before review. Stop with `SNAPSHOT_MISMATCH` on any mismatch. The parent supplies this package hash after creation.

| Artifact | Required SHA-256 |
|---|---|
| Original review package: `work/sdd/00-writing-studio-plan-index/phase-05-task-03-review-package.md` | `4f1a5074d13a9ab5887ebe5ecd256906f2c785e89e83060c63f0622caa7168c0` |
| Original review summary: `work/sdd/00-writing-studio-plan-index/phase-05-task-03-review.md` | `0c671a30c7e2968588dfc65022e4d7e47707772ef64820238eb2d4980d61fde8` |
| Validator: `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` | `5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6` |
| Tests: `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4` |
| Checkpoint 25: `work/checkpoints/25-state-core.md` | `01c0e8f409cecc03e768afb19fc633156ba00ebf03ba69564c6e63bb2f7eef1a` |
| Task 3 report: `work/sdd/00-writing-studio-plan-index/phase-05-task-03-report.md` | `d0b1740ff2d4cf87f6183443c2a5b6c9f242bb9cb0a871388d0181065e91963e` |
| Template: `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| Valid fixture: `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| Invalid fixture: `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |

Read every pinned artifact completely. Re-review only the two original Important findings, the narrow repair, regressions, and evidence changes. Report any new Critical/Important regression independently.

## Finding 1: required null containers

Verify `test_rejects_null_for_every_required_object_and_collection_container` actually executes all 14 independent cases:

- `project`
- `resume`
- `project.north_star`
- each of the 11 required entity collections

For each, explicit JSON/Python `None` must yield a path-specific expected-object or expected-list schema error. Missing fields must still yield the missing-field contract. Malformed nodes must remain safely skippable later. Check that the production repair distinguishes key absence from explicit null and does not create duplicate/noisy errors or accidentally reject allowed null scalar fields such as event dates, fact effective dates, or transition `from`/`to` values.

Re-run the original direct reproducer (`world_rules = None`) and representative `project`, `north_star`, `resume`, `provisional_ideas`, and `cut_archive` cases.

## Finding 2: mutation-survivable invariants

Verify `test_rejects_project_id_collision_with_entity_id` fails if the project ID is omitted from global duplicate occurrence scanning. It must exercise the validator through `validate_state`, not only a helper.

Verify `test_core_errors_follow_schema_duplicate_reference_phase_order` contains one error from each core phase and asserts schema before duplicate before reference without using any chronology, transition, fact-use, report, or CLI behavior. Demonstrate that mutating `validate_state` to a different phase composition/order fails this test.

## TDD and boundary evidence

Confirm the natural fix RED was honest: before production changed, the three-method focus ran with all 14 null subcases failing while the project-ID and core-order tests passed. Confirm only after that RED did the presence-sensitive production repair occur.

Fresh required results:

- Updated Task 3 focus: exactly 24/24 green.
- Full updated module: exactly 50 tests, 29 pass, 14 fail, 7 error.
- Every full-suite nonpass must remain Task-4-owned with the same semantic ownership as before.
- Exact Task 4 focus: 6 failures and 6 errors.
- All 48 reference matrix subcases execute and pass.
- Invalid-fixture determinism remains stable over 100 repetitions.

Reject any chronology, transition, fact-use/status, report, output-writing, argument-parser, or CLI implementation in this fix.

## Regression, preservation, and evidence audit

Re-run input boundary probes, official skill/plugin validators, syntax/import, standard-library dependency, strict UTF-8/LF/final-LF, privacy/content scans, and canonical/cache accounting. Confirm the template and fixtures remain pinned, all 34 unscoped canonical plugin files are unchanged, and review artifacts/ledger were not changed by the implementer.

Reconcile checkpoint/report with the fix history. They must explicitly supersede the original 21/47 and complete-container/global-ID/phase-order overclaims, record the 24/50 evidence, preserve the exact Task 4 RED boundary, and avoid claiming more mutation coverage than the new tests provide.

## Verdict

Findings first. Classify each original Important finding `ADDRESSED`, `PARTIALLY ADDRESSED`, or `NOT ADDRESSED`. Then list any new regression findings. End with exactly:

- `RE-REVIEW: PASS`
- `RE-REVIEW: FAIL`

Any open Critical or Important issue requires `RE-REVIEW: FAIL`.

Do not edit any file, remove caches, update the ledger, or implement Task 4.
