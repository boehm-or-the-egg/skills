# Phase 5 Task 2 — Independent Schema/RED Review Package

## Scope and integrity

Review the schema 1.0 template, synthetic fixtures, behavior-bearing tests, and natural missing-module RED. Work read-only. Recompute every pin first; return `SNAPSHOT_MISMATCH` and stop if any differs.

| Artifact | SHA-256 |
|---|---|
| `outputs/implementation-plans/00-writing-studio-plan-index.md` | `780dcf9993a53725ef1cb5e5ef4e17e0b0ecab436e5e26461093702a82a2a9ae` |
| `outputs/implementation-plans/05-long-story-architect.md` | `3fd2290ee075c456cfbb106067c4fd4ce0685f8554e6029ed439f5479993f415` |
| `outputs/writing-studio-design.md` | `e0866a33b6595737546f5b96676ae022ed85c7d43ec86edbfa684907932bff97` |
| `work/research/phase-05-state-contract.md` | `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-brief.md` | `2e1f6beca15e4d6bd8a9ef4bcde3689f67ba3e9b579a83c917faff484b5a5361` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-01-review.md` | `597ab20d0885416da10bb8b744c7fab9a4f97ca465f59c98dcdf6d575e8124bb` |
| `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json` | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| `outputs/writing-studio-plugin/tests/test_validate_project_state.py` | `c31ad48128db42fd01711bc5d72ed5d18aa4ec8b73041f3b02ffcffed949fad3` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json` | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json` | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| `outputs/writing-studio-plugin/skills/long-story-architect/SKILL.md` | `ed04530931043bfb1980d6266e75d68ebf74b65b6bf28e5ba38a9635ad8d0c22` |
| `outputs/writing-studio-plugin/skills/long-story-architect/agents/openai.yaml` | `1c6b890b60893a4e5199318235257a7bb886c4ccbed010368507049165fb9d59` |
| `work/checkpoints/24-state-schema-red.md` | `5fe1afb65597a5af00a7f77475ebee3de4d95453fa5f8a7bfb1204e8147098a9` |
| `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md` | `2ac0d0dedf7dfac5b6cc5a8f4ceac92119ce983985c91a69f327b48769cb3647` |

## Required review lenses

1. **Plan-faithful gap resolution.** Confirm the research contract resolves, rather than broadens, the missing `evals/longitudinal-10.json`, canonical-event, external-source, transition bootstrap, provisional-use, simultaneity, status-rule, spelling, and author-acceptance gaps.
2. **Template schema.** Confirm schema version `1.0`, exact approved top-level arrays/objects, approved north-star sample, added `project.external_source_ids`, required `resume` shape, allowed enums, and no downstream workflow prose or validator output.
3. **Valid fixture.** Verify all references and declared transitions are internally coherent on inspection; every exact entity/nested field is present; IDs are nonempty and globally unique; event sequences are unique integers; equal-date simultaneity retains unique order; required fact states and research elements exist; and the fixture supports every mutation helper.
4. **Invalid fixture.** Verify it is deterministic, synthetic, intentionally invalid in multiple validation phases, and usable for the future ordered-error/crash-resistance test rather than accidentally malformed JSON.
5. **Mutation discipline.** Inspect each named helper to prove it deep-copies `self.valid_state`, performs exactly one required mutation, and returns the mapping. Verify “first event” means lowest `(sequence, id)` and the transition helper corrupts the later transition in one entity/field chain.
6. **Test quality.** Audit all 36 tests for behavior rather than implementation detail; exact required five methods/messages; path-specific input errors; schema/nested/container/enum/ID checks; source/reference rules; chronology/simultaneity; transitions; fact use; status rules; deterministic phase order; report shape; and CLI exits/output. Flag tautologies, tests that cannot fail under a wrong implementation, shared-state mutations, invalid assumptions, or tests inconsistent with the research contract.
7. **Meaningful RED.** Confirm test source is syntactically valid without executing imports, the production validator path is absent, and the exact unittest command fails naturally at dynamic import with the recorded `FileNotFoundError`. Ensure no earlier syntax/fixture/path error masks the intended RED. Do not create the module.
8. **Scope/format/privacy.** Confirm strict UTF-8 without BOM, LF-only with final LF, deterministic JSON formatting, synthetic-only fixture prose, no admired titles/private user material/absolute external path/email, and exactly four canonical additions.
9. **Preservation/evidence.** Recompute all 31 prior canonical hashes and recorded runtime-cache inventory from checkpoint/report; verify skill/plugin validators; cross-check exact test/fixture counts, RED traceback, absent-module claims, and Task 3/4 partial-GREEN ownership. Three runtime caches are noncanonical and remain Phase 6 cleanup work.

## Allowed checks

Read-only hashes, JSON parsing, AST/compile-in-memory checks, structural searches, exact RED rerun, and official validators. Avoid checks that create new cache files. Do not edit files, create the validator, dispatch agents, or change the RED boundary.

## Verdict

Findings first as `Critical`, `Important`, or `Minor`, with exact path/line and correction. Then state:

- `Specification compliance: PASS` or `FAIL`
- `Quality verdict: APPROVED` or `CHANGES_REQUIRED`

Explicitly state if no findings and separate residual risks.
