# Phase 5 Task 2 — Fix Round 1 Scoped Re-review Package

## Integrity and scope

Original immutable review package: `work/sdd/00-writing-studio-plan-index/phase-05-task-02-review-package.md`, SHA-256 `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`.

Review only the four original Important findings and regression risk introduced by this fix. Work read-only. Verify every current pin before review.

| Artifact | Before SHA-256 | Current SHA-256 |
|---|---|---|
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `c31ad48128db42fd01711bc5d72ed5d18aa4ec8b73041f3b02ffcffed949fad3` | `d357c23df67ab241bb679813f5755524a0914ab984753f70e3b557eda166f653` |
| `work/checkpoints/24-state-schema-red.md` | `5fe1afb65597a5af00a7f77475ebee3de4d95453fa5f8a7bfb1204e8147098a9` | `30d37b42d0b369e468779b0e15774790d4d2f0ed6a466df4bf2132ac2ee9b9f1` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md` | `2ac0d0dedf7dfac5b6cc5a8f4ceac92119ce983985c91a69f327b48769cb3647` | `3ecc3c85d033df36a7d3cdd38e5b913d27a008bc54c9da6de66a09678721b074` |

Unchanged scoped artifacts:

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |

The validator path must remain absent. Canonical inventory must remain exactly 35 files; three runtime caches remain noncanonical.

## Original findings to re-review

1. Reference tests could pass a validator that ignores scene/event/thread/promise/motif/decision/dependency/consequence/recurrence/supersession families.
2. Transition acceptance did not prove sorting by `(sequence,id)` or allow a non-null first `from`.
3. Determinism tests did not enforce the within-phase ordering contract.
4. Report tests allowed empty lists and constant `resume_complete=True`.

## Claimed corrections

- Test inventory is now 46 methods plus a 48-case table-driven reference matrix. Each unknown and wrong-namespace reference case asserts owner kind/ID, field, and target.
- Transition tests reorder event storage while preserving sequences and separately accept a non-null initial `from`.
- Six tests seed reverse-storage-order errors and assert ordering within schema, duplicates, references, chronology, transitions, and fact-use.
- Report tests require exact lists: `open_threads=['thread-001','thread-002']`, `open_promises=['promise-001','promise-002']`, `intentionally_unresolved=['fact-003']`, and `provisional_items=['fact-002','provisional-idea-001']`; an incomplete resume must produce `resume_complete=False`.
- Template and fixtures are unchanged. The exact unittest command still fails naturally at import with `FileNotFoundError` for absent `validate_project_state.py`. Skill/plugin validators pass. All 35 canonical files match expected hashes; only the test changed from original Task 2 production.

## Re-review contract

1. For each original finding, return `ADDRESSED` or `NOT ADDRESSED` with exact test locations and explain why a plausible wrong implementation now fails.
2. Audit all new matrix cases for correct field paths, target namespaces, isolated per-subtest mutation, and non-tautological assertions.
3. Audit all six within-phase ordering tests against the research contract's actual keys. Reject ordering tests that only sort the test's expected strings or accidentally rely on fixture storage order.
4. Audit report memberships and incomplete-resume semantics for plan faithfulness and exact behavior lock.
5. Confirm syntax/test inventory, unchanged fixtures/template, meaningful natural RED, validator absence, preservation, validator outputs, and checkpoint/report consistency.
6. Inspect only the three changed files plus unchanged fixtures/template and original package for regression. Do not broaden the original review.

Return findings first with severity/path/line/correction, then:

- `RE-REVIEW: PASS` only if all four Important findings are addressed and no new Critical/Important regression exists; otherwise `RE-REVIEW: FAIL`.

Do not edit files or create the validator.
