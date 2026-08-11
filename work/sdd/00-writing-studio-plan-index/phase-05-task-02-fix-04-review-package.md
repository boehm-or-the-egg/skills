# Phase 5 Task 2 — Fix Round 4 Final Scoped Re-review Package

## Integrity

Prior package hashes:

- original `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`
- fix 1 `bf30188c313321df0b186e45bba444f55d506623643a8175c8a244f09524295c`
- fix 2 `ef060e48d4b523c073b2443753329159f3b6029dedfb99526832ba14480cea6e`
- fix 3 `bbd0b280e8578d922da17156fc4ba4b6af716a2c2ddbbaa118079648faba4d16`

Current pins:

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431` |
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| `work/checkpoints/24-state-schema-red.md` | `6914f6be60ee16202a589584b98a0a5cd060da4c3b794c7fa23c3d48a19e1c85` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md` | `e01cb893b6155ec1bb871cd9dba5e0a5252f7730d971710880af0b770312389d` |

Validator remains absent; canonical inventory 35; caches 3.

## Sole remaining finding

Reference field precedence remained correlated with target order: `fact_ids` happened to precede `participant_ids` under both correct field sorting and a wrong target-only shortcut.

## Claimed narrow correction

For one `alpha-owner`, the test now places:

- `fact_ids` target `zulu-field-target`
- `participant_ids` target `alpha-field-target`

Correct semantic order puts `fact_ids:zulu-field-target` before `participant_ids:alpha-field-target`; omitting field and sorting by target reverses them. A separate same-owner/same-`fact_ids` pair retains the target-order tie test. Owner-kind and owner-ID conflicts from round 3 remain.

Only test/checkpoint/report changed. Test count remains 47. All other ordering, matrix, report/resume, template, and fixture evidence remains unchanged. Natural RED, validators, preservation, caches, and scope checks pass.

## Final contract

1. Verify all current/prior pins.
2. Write out correct reference tuple order and the order under a `(owner_kind,owner_id,target)` sorter that omits field; confirm the new pair reverses.
3. Confirm separate owner-kind, owner-ID, field, and target discriminator pairs all coexist without correlation.
4. Confirm no regression in chronology, transition, fact-use, reference matrix, report, resume, syntax/test count, natural RED, absent validator, preservation, caches, or evidence consistency.
5. Inspect only current test/checkpoint/report, unchanged fixtures/template, and prior packages.

Return findings first, then `RE-REVIEW: PASS` only if all original Important findings are now addressed and no new Critical/Important regression exists; otherwise `RE-REVIEW: FAIL`.

Read-only; do not edit or create validator code.
