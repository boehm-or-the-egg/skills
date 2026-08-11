# Phase 5 Task 2 — project-state schema and natural RED

## Objective

Create the version 1.0 project-state template, populated valid and deliberately invalid synthetic fixtures, and behavior-bearing validator tests. Capture the required natural RED before any validator module exists. This task defines the deterministic boundary; it does not implement validation.

## Preconditions and authority

Begin only after Phase 5 Task 1 is independently review-clean. Fully read and follow local `superpowers:using-superpowers`, `superpowers:test-driven-development`, `superpowers:writing-skills`, and `skill-creator` instructions. Then read:

- `outputs/implementation-plans/00-writing-studio-plan-index.md`
- `outputs/implementation-plans/05-long-story-architect.md`, Global Constraints and Tasks 2–4
- `outputs/writing-studio-design.md`, Sections 7.9, 8, and 9.2
- `work/research/phase-05-state-contract.md`
- this brief

The research contract resolves literal plan gaps without broadening the approved design. Do not dispatch agents.

## Allowed production writes

Create only:

- `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json`
- `outputs/writing-studio-plugin/tests/test_validate_project_state.py`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json`

Create evidence only at:

- `work/checkpoints/24-state-schema-red.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md`

Do not create `validate_project_state.py`, longitudinal evals, project-state prose references, workflow files, or Task 3–7 assets. Do not edit existing production, plans, baselines, prior evidence, marketplaces, installation state, or the progress ledger.

## Schema 1.0 contract

The template and fixtures use the exact top-level keys from the approved plan:

- `schema_version`
- `project`
- `facts`
- `characters`
- `events`
- `scenes`
- `threads`
- `promises`
- `motifs`
- `world_rules`
- `decisions`
- `provisional_ideas`
- `cut_archive`
- `resume`

The `project` object also requires `external_source_ids: []`, the minimum plan-faithful field needed by Task 3's approved source-reference rule. Keep the approved synthetic project/north-star values. Allowed modes are `discovery`, `hybrid`, `outline-heavy`; allowed ending statuses are `fixed`, `directional`, `candidates`, `unknown`.

Use every exact entity/nested field in Phase 5 Task 2. JSON fact/world-rule states use only `canonical`, `provisional`, `inferred`, `contradicted`, `rejected`, `intentionally-unknown`. Events have no status field; every event in `events` is canonical chronology. Provisional or cut event ideas belong outside that array.

The template may keep empty entity arrays as a copyable starting point. The populated valid fixture must include enough internally consistent synthetic data to support every named mutation:

- canonical `fact-001` and at least one provisional fact;
- a nonempty `external_source_ids` example or valid internal sources that exercise the source contract;
- at least one character;
- at least two unique-sequence events that change the same character field so the second declared `from` can be corrupted;
- a participant-bearing first event;
- valid scenes, thread, promise, motif recurrence, world rule, accepted and rejected decisions, provisional idea, cut item, and resume references;
- at least one intentional unknown, dormant thread, transformed promise, character misbelief, equal-date simultaneous pair with unique sequences, changed motif meaning, and superseded decision where these can be represented without turning Task 2 into longitudinal Task 7.

Use only synthetic fixture content. Do not reuse user prose or admired works.

## Required test structure

Use `unittest`. Resolve all paths relative to `__file__`; do not load the nonexistent `evals/longitudinal-10.json`. When Task 3 creates the hyphenated-path module, import it with the established `importlib.util.spec_from_file_location` pattern used by `test_voice_metrics.py`.

At minimum, define the approved `StateValidationTests` names and helpers:

- `test_valid_fixture_has_no_errors`
- `test_rejects_duplicate_ids`
- `test_rejects_provisional_fact_used_as_canon`
- `test_rejects_unknown_reference`
- `test_rejects_impossible_declared_transition`
- `state_with_duplicate_fact_ids()` applying only duplicate `fact-001`
- `state_with_provisional_fact_in_canonical_event()` attaching only an existing provisional fact to the lowest `(sequence, id)` event
- `state_with_unknown_character_reference()` replacing only the first event participant with `character-missing`
- `state_with_transition_from_wrong_value()` changing only the second declared transition's `from` for one character/field chain

Every helper deep-copies `self.valid_state`, performs exactly one mutation, and returns the in-memory mapping. Setup loads `story-state-valid.json` and writes a temporary copy to `self.valid_path`.

Also add behavior-bearing tests required to freeze the Tasks 3–4 contract without implementing it:

- invalid JSON, non-object root, wrong schema version, and path-specific `StateInputError`;
- required top-level/nested fields, container types, enum values, and nonempty IDs;
- global/cross-collection ID uniqueness, allowed source namespaces, unknown source, and self-source;
- sequence integer excluding booleans, duplicate sequence, inverted dates, later cause, and equal-date simultaneity with unique sequences;
- first transition with `from: null`, interleaved independent fields, and later mismatch;
- provisional/rejected fact use, intentionally-unknown fact marked `known`;
- closed thread, paid promise, empty recurrence meaning, rejected decision as canonical fact source;
- deterministic phase/error ordering and malformed-node crash resistance using the invalid fixture;
- final report shape/sorted lists and CLI exits `0`, `1`, and `2`, including parseable `--output`.

Tests may be grouped into clear classes but must remain deterministic and standard-library-only. The required duplicate assertion must preserve exact text `duplicate id fact-001`.

## Natural RED

1. Create all four Task 2 production/test artifacts first.
2. Verify strict UTF-8 without BOM, LF-only with final LF, deterministic JSON formatting, and exact schema/fixture inventories.
3. Run the exact plan test command before any validator implementation exists:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

The accepted natural RED is an import/module/file failure caused by the absent `scripts/validate_project_state.py`. Preserve exact command, stdout/stderr, exit code, and the assertion that production validator path did not exist before or after this task. Do not weaken tests to create a different RED.

## Preservation and evidence

- Capture complete canonical plugin path/SHA-256 inventory immediately before Task 2 and compare after. Every prior canonical path must match; the only additions are the four scoped artifacts.
- Record runtime caches separately and defer cleanup to Phase 6.
- Run official long-story skill and plugin validators after adding fixtures/tests; both must still pass.
- Scan scoped files for private/user paths, emails, admired-work titles, placeholders, prose from the user's references, absolute external paths, and non-synthetic fixture content.
- Check template/fixture JSON parses and uses stable indentation, key order, UTF-8/LF, and final LF.

Checkpoint 24 and the Task 2 report must include files changed, exact fixture inventory, every behavior-bearing test name, the natural RED command/output/exit, encoding/privacy/schema/preservation results, final hashes, self-review, and unresolved Task 3/4 expected-red ownership. Do not claim validation behavior is implemented.

## Handoff

Return exact changed paths/hashes, fixture/entity/test counts, the natural RED evidence, validator/preservation results, and any ambiguity. Root owns the fresh task review and later implementation dispatch.
