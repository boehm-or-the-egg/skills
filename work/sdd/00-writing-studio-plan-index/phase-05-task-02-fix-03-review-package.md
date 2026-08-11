# Phase 5 Task 2 — Fix Round 3 Scoped Re-review Package

## Integrity

Prior immutable packages:

- original `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`
- fix 1 `bf30188c313321df0b186e45bba444f55d506623643a8175c8a244f09524295c`
- fix 2 `ef060e48d4b523c073b2443753329159f3b6029dedfb99526832ba14480cea6e`

Current pins:

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `15b4f5a62d040e31757516d0fc37326cc55c14de8b0be565b780ff5eb8519e66` |
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| `work/checkpoints/24-state-schema-red.md` | `a1404a1cd98c503cdb69fa18669c7096aab90429367b95a28a8a99cea39edd4a` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md` | `89a2c273bf72ab5c40cb846ec55c6e4ca869fb147a7c3722101c6571c96a3ff1` |

Validator remains absent; canonical inventory remains 35; three caches remain noncanonical.

## Remaining finding

Fix 2 still correlated semantic keys with lexical IDs:

- reference kind/owner-ID order could be reproduced by incomplete ID/target sorts;
- chronology sequence order mirrored event ID order;
- fact-use context-kind order mirrored context ID order.

## Claimed correction

- Reference test now uses a character owner with lexically later non-kind-prefixed ID and an event owner with lexically earlier ID, plus owner/target pairs whose target order opposes owner-ID order.
- Chronology test now uses a low-sequence event with lexically later ID and a high-sequence event with lexically earlier ID, while retaining equal-sequence ID ties.
- Fact-use test now uses a character context with lexically later ID and event context with lexically earlier ID, while retaining context-ID and same-context fact-ID ties.
- Test count remains 47. Transition composite/tie tests, 48-case reference matrix, report memberships, incomplete resume, and fixtures/template remain unchanged.
- Evidence explicitly maps the opposing pairs and removes prior correlation overclaims. Natural RED, validators, preservation, and caches remain as recorded.

## Final scoped contract

1. Verify every pin and prior package hash.
2. For reference, chronology, and fact-use tests, write out the actual correct tuple order and the order produced by each incomplete primary/correlated substitute; confirm they differ.
3. Confirm the opposing IDs are not invalid merely because of a kind-prefix convention—the schema requires nonempty global IDs, not prefixes.
4. Confirm previously addressed transition, matrix, report, and resume tests did not regress.
5. Confirm 47 unique tests compile in memory, exact natural RED remains the absent module, validator remains absent, fixtures/template unchanged, 35/35 preservation, validators, caches, and evidence claims.
6. Inspect only current test/checkpoint/report plus unchanged fixtures/template and prior packages.

Return findings first, then `RE-REVIEW: PASS` only if the remaining correlation finding is fully addressed and there is no new Critical/Important regression; otherwise `RE-REVIEW: FAIL`.

Read-only; do not edit files or create validator code.
