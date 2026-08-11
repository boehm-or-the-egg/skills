# Phase 5 Task 3 Independent Review Package

Date: 2026-08-09  
Review target: long-story project-state core schema, ID, and typed-reference validator  
Reviewer mode: read-only; do not modify production, tests, fixtures, templates, checkpoints, reports, plans, or ledger

## Integrity gate

Before substantive review, recompute the SHA-256 of this package and every pinned artifact. Stop and report `SNAPSHOT_MISMATCH` if any pin differs. The package hash is supplied by the parent after this file is written.

| Artifact | Required SHA-256 |
|---|---|
| `outputs/implementation-plans/05-long-story-architect.md` | `3fd2290ee075c456cfbb106067c4fd4ce0685f8554e6029ed439f5479993f415` |
| `outputs/writing-studio-design.md` | `e0866a33b6595737546f5b96676ae022ed85c7d43ec86edbfa684907932bff97` |
| `work/research/phase-05-state-contract.md` | `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-03-brief.md` | `56eeec637963283fb6264f3a357b8690d70a4784ef6a90cc9f7108084ef8c750` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-review.md` | `68e51ef2cefb24fe5616f7ad2474902c3cc258e28985d4ed5763de2b2ee32358` |
| `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` | `2d24b34336e37a51b080bd8ad6cd829143c24031756a8105f80684959bbef9f9` |
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431` |
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| `work/checkpoints/25-state-core.md` | `b693657aa5451ddf237ed0610dce653b1990fcc3f708cc5628bd50b7eb38084c` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-03-report.md` | `275e9937b87700b4d68f3419832c9769da1a9b378d961d39d4a75795f597e6b9` |

Read every pinned artifact completely before deciding the verdict.

## Required verdict

Return findings first, ordered Critical, Important, Minor. Each actionable finding must cite an exact path and line or test, state the violated authority, and explain a reproducible failure. Distinguish production defects from evidence-only defects. If there are no findings, say so explicitly. End with exactly one of:

- `REVIEW: PASS`
- `REVIEW: FAIL`

Critical or Important findings require `REVIEW: FAIL`. Minor-only findings may pass only when they do not undermine contract proof, determinism, privacy, scope, or the Task 4 RED boundary.

## Review lenses

### 1. Public surface and dependencies

Verify the module is standard-library only and exports the required Task 3 surface:

- `StateInputError`
- `ALLOWED_FACT_STATES`
- `load_state(path)`
- `collect_ids(state)`
- `validate_references(state, ids)`
- `validate_state(state)`

Reject hidden reliance on packages, environment state, filesystem order, current directory beyond an explicitly supplied path, or mutable module-global validation state.

### 2. Input boundary

Independently probe missing/unreadable files, invalid UTF-8, malformed JSON, a non-object root, and a wrong schema version. Errors must be concise, path-specific `StateInputError` messages with no raw traceback/chained decoder detail exposed by the public call.

### 3. Structural schema and safe malformed handling

Audit all 14 top-level fields; project, north-star, and resume fields; all 11 entity collections; nested character knowledge, event state changes, and motif recurrences; required containers/types/enums/nonempty IDs. Booleans must not satisfy integer sequence. Errors must sort by JSON path.

Specifically assess the documented narrow interpretation for malformed non-object entities: type plus required-field errors may be emitted, but later phases must skip safely and deterministically. Confirm it does not crash, fabricate IDs/references, or suppress unrelated errors.

### 4. IDs and duplicates

Verify global ID collection includes project, all entity kinds, and `project.external_source_ids`. Duplicate occurrence counting must happen before set collapse. Collision behavior and exact deterministic duplicate ordering/message must match the contract.

### 5. Typed references

Audit all 24 reference families and both unknown/wrong-namespace variants (48 cases), including fact-source namespace acceptance and self-source rejection. Every reference error must identify owner kind, owner ID, field, and target. Confirm ordering is genuinely `(owner_kind, owner_id, field, target)` under adversarial values, not storage order or a correlated shortcut.

### 6. Phase composition and strict scope

At this boundary `validate_state` must concatenate only schema, duplicate, and reference phases in that order and return stable `errors`/`warnings`. Task 3 must not implement, fake, or suppress Task 4 behavior: chronology, transition chains, fact-use/status validation, `build_report`, output writing, argument parsing, or `__main__` CLI.

### 7. Independent test evidence

Run the exact 21-test focus from the Task 3 report and require 21/21 green. Run the full 47-test module and independently classify every result: exactly 26 pass, 14 fail, and 7 error are expected at this boundary, with every nonpass owned by Task 4 and no Task 3 failure hidden. Run the exact 12-test Task 4 focus and require the documented 6 failures/6 errors RED. Confirm all 48 table-driven reference subcases actually execute.

Do not weaken tests, change expected outcomes, or implement Task 4 during review.

### 8. Determinism and mutation resistance

Repeat invalid-fixture validation enough times to rule out set/dict/storage-order leakage. Inspect whether mutations to schema-path sorting, duplicate sorting, reference tuple sorting, wrong-namespace checks, fact-source namespaces, self-source rejection, malformed-node skipping, or phase order would be detected by tests. Report any required behavior that could be removed or materially altered while all relevant tests still pass.

### 9. Preservation, encoding, privacy, and evidence honesty

Confirm the test, template, fixtures, prior 35 canonical plugin files, progress ledger, and earlier review packages were not changed by Task 3. Current canonical plugin inventory should be 36 with the validator as the only addition; runtime caches are noncanonical and must be reported separately. Re-run official skill/plugin validators. Check strict UTF-8, LF-only, one final LF, syntax/import, and absence of local absolute paths, private prose, admired-title content, placeholders, or nonstandard dependencies.

Reconcile checkpoint/report claims with fresh evidence. In particular, verify the first stub RED, focused 21 GREEN, full partial-GREEN split, exact Task 4 RED, public/private boundary, and the malformed-node interpretation are neither overstated nor internally contradictory.

## Scope constraints

- Read-only review. Do not edit any file.
- Do not clean runtime caches.
- Do not modify installation or marketplace state.
- Do not update the progress ledger.
- Do not accept a placeholder implementation merely because the intended Task 4 tests remain red.
