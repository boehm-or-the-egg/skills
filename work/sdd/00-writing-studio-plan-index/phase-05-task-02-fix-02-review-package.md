# Phase 5 Task 2 — Fix Round 2 Scoped Re-review Package

## Integrity

- Original package SHA-256: `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`
- Fix-round-1 package SHA-256: `bf30188c313321df0b186e45bba444f55d506623643a8175c8a244f09524295c`

Verify all current pins before review:

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `0f02eb09154a872e943bf6a5279f673468459434c6dd3222a209e065b5053644` |
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| `work/checkpoints/24-state-schema-red.md` | `546679cbe63318bca1f76a24134d7c2e5daa82d63f7800f74a8cc6be1cc7cabb` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md` | `bba4bef57911224a56ab3439ca5e93f908a48274dd840a2c3bf1e850be874f21` |

Validator must remain absent. Canonical inventory must be exactly 35 files; three runtime caches remain noncanonical.

## Remaining findings from fix round 1

1. Unique-sequence reversal proved sequence sorting but not event-ID tie-breaking for `(sequence,id)` transition order.
2. Reference, chronology, transition, and fact-use ordering tests exercised only part of their composite within-phase keys.

The original reference-family matrix and report/resume findings were already `ADDRESSED`; confirm they have not regressed but do not reopen them without new evidence.

## Claimed round-2 corrections

- Test inventory is 47 methods.
- A reversed-storage equal-sequence `event-tie-b`/`event-tie-a` pair forms one character/field transition chain that is consistent only under event-ID ordering. The test requires the duplicate-sequence chronology error and forbids a transition mismatch.
- Reference ordering now creates precedence conflicts across owner kind, owner ID, field, and target.
- Chronology ordering now creates precedence conflicts across sequence and event ID, including equal-sequence ties.
- Transition ordering now creates precedence conflicts across entity ID, field, and sequence.
- Fact-use ordering now creates precedence conflicts across context kind, context ID, and fact ID.
- Evidence now maps each tuple component to exact tests and removes the prior overclaims.
- Template/fixtures remain unchanged; exact unittest remains a natural missing-module RED; validators and 35/35 preservation pass.

## Re-review contract

1. Return `ADDRESSED` or `NOT ADDRESSED` for each remaining finding with exact line evidence.
2. For the event tie-break test, prove that a stable `sorted(events, key=sequence)` implementation fails while correct `(sequence,id)` ordering produces only the expected chronology error.
3. For each composite ordering test, enumerate every tuple component and the pair/tie that discriminates it. Reject correlated values or assertions that could pass primary-key-only sorting.
4. Confirm original reference/report fixes remain intact, 47 unique tests compile in memory, fixtures/template are unchanged, validator is absent, natural RED is meaningful, preservation/validator evidence is current, and checkpoint/report claims are exact.
5. Inspect only current test/checkpoint/report plus unchanged template/fixtures and prior packages for regression.

Return findings first and then `RE-REVIEW: PASS` only if both remaining findings are addressed with no new Critical/Important regression; otherwise `RE-REVIEW: FAIL`.

Read-only; do not edit files or create the validator.
