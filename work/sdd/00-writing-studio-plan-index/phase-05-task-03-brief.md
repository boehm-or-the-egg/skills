# Phase 5 Task 3 — core schema and reference validator

## Objective

Create the standard-library validator module and implement strict input loading, structural schema validation, deterministic global ID collection, duplicate detection, and complete typed reference validation. Reach the reviewed Task 3 partial-GREEN boundary while preserving explicit RED evidence for chronology, transitions, fact-use, report, and CLI behavior owned by Task 4.

## Preconditions and authority

Fully read and follow local `superpowers:using-superpowers`, `superpowers:test-driven-development`, `superpowers:systematic-debugging`, and `superpowers:verification-before-completion` instructions. Then read:

- `outputs/implementation-plans/00-writing-studio-plan-index.md`
- `outputs/implementation-plans/05-long-story-architect.md`, Global Constraints and Tasks 2–4
- `outputs/writing-studio-design.md`, Sections 7.9, 8, and 9.2
- `work/research/phase-05-state-contract.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-02-review.md`
- the complete current template, fixtures, and 47-test module
- this brief

Do not dispatch agents.

## Allowed writes

Create:

- `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`
- `work/checkpoints/25-state-core.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-03-report.md`

Modify `outputs/writing-studio-plugin/tests/test_validate_project_state.py` only if implementation exposes a genuine test-contract defect; capture the failing evidence first and explain the narrow correction. Do not weaken a reviewed test or change it merely to fit implementation. Do not modify template/fixtures, scaffold, other skills/tests, plans, prior evidence/review packages, marketplace, installation state, or progress ledger. Do not implement Task 4 chronology, transition, fact-use, report, or CLI behavior.

## Required public interfaces

Implement:

```python
class StateInputError(ValueError):
    pass

ALLOWED_FACT_STATES = {
    "canonical",
    "provisional",
    "inferred",
    "contradicted",
    "rejected",
    "intentionally-unknown",
}

def load_state(path: Path) -> dict[str, object]: ...
def collect_ids(state: dict) -> dict[str, set[str]]: ...
def validate_references(state: dict, ids: dict) -> list[str]: ...
def validate_state(state: dict[str, object]) -> dict[str, list[str]]: ...
```

Private helpers are allowed when they make validation readable and deterministic. Use Python's standard library only.

## Input behavior

`load_state` must:

- read strict UTF-8 JSON from the supplied `Path`;
- reject invalid bytes/JSON with `StateInputError` whose concise message names the path and input problem;
- require an object root and `schema_version == "1.0"`, also with path-specific `StateInputError`;
- never leak a raw traceback through its public API.

Do not make `load_state` perform the full structural validation; `validate_state` owns reportable schema errors.

## Structural schema behavior

Implement every reviewed structural requirement represented by `StateSchemaTests` and the valid fixture:

- exact required top-level fields and required `project`, `north_star`, and `resume` nested fields;
- required fields for facts, characters/knowledge, events/state changes, scenes, threads, promises, motifs/recurrences, world rules, decisions, provisional ideas, and cut archive;
- object/list/string/number/container types, treating booleans as not integers where appropriate;
- exact approved enums, including hyphenated `intentionally-unknown` and six-state `world_rule.state`;
- nonempty entity and external-source IDs;
- schema errors stable-sorted by JSON path;
- malformed nodes reported and safely skipped by later duplicate/reference phases rather than crashing.

Keep validation structural. Do not claim artistic plausibility or genuine author authorization.

## IDs and duplicates

- Collect IDs for every entity collection plus `project.external_source_ids`.
- Enforce global uniqueness across all internal collections and external IDs so a union-typed source cannot be ambiguous.
- Return deterministic duplicate errors sorted by duplicated ID.
- Preserve the exact required message `duplicate id fact-001`.
- Do not silently coerce IDs or discard duplicate occurrences before reporting.

## Typed reference behavior

Pass the full reviewed 48-case matrix. Validate every required family and namespace:

- fact `source_id` and `supersedes`;
- character knowledge `fact_id` and `learned_event_id`;
- event participants, causes, consequences, facts, and state-change entity;
- scene events, threads, promises, motifs, and viewpoint character;
- thread opening/last-advanced scenes and dependencies;
- promise creation and payoff candidates;
- motif recurrence scene;
- world-rule evidence facts;
- decision supersession;
- provisional-idea and cut-item sources.

`source_id` may resolve to a scene, event, decision, external source, or another fact; fact self-source is invalid. Wrong-namespace IDs must fail even when they exist globally. Error text must contain owner kind, owner ID, field, and target so the matrix can identify the exact fault.

Reference errors must be sorted by `(owner_kind, owner_id, field, target)`. The reviewed adversarial test deliberately opposes lexical IDs/targets to semantic keys; do not rely on storage order or a correlated substitute.

## Deterministic phase boundary

At Task 3, `validate_state` concatenates only:

1. schema errors
2. duplicate errors
3. reference errors

Return at least stable `errors` and `warnings` lists. Do not add placeholder implementations that falsely satisfy or suppress Task 4 behaviors. Chronology, transitions, and fact-use remain absent from the phase pipeline until Task 4.

## TDD and verification sequence

1. Reconfirm the reviewed pre-task natural RED: exact full unittest command exits 1 at missing module.
2. Create the smallest module that imports, then run the full 47-test suite and preserve the first implementation RED.
3. Implement input/schema/ID/reference behavior incrementally from failing tests.
4. Run a focused in-memory `unittest` suite containing exactly these 21 Task 3 tests and require 21/21 GREEN:
   - all `StateInputTests`;
   - all `StateSchemaTests`;
   - all `StateReferenceTests`;
   - `StateValidationTests.test_valid_fixture_has_no_errors`;
   - `StateValidationTests.test_rejects_duplicate_ids`;
   - `StateValidationTests.test_rejects_unknown_reference`;
   - `StateDeterminismAndReportTests.test_invalid_fixture_is_deterministic_and_malformed_nodes_do_not_crash`;
   - schema, duplicate, and reference within-phase ordering tests.
5. Run the full 47-test module. It must remain nonzero for genuine unimplemented Task 4 behaviors, not for any Task 3 test. Record exact pass/fail/error names and output; do not require a predetermined failure count because some positive acceptance tests can pass vacuously before their negative counterparts exist.
6. Run a focused later-task RED set that includes provisional canonical use, duplicate sequence, impossible transition, rejected fact use, chronology/transition/fact-use ordering, exact report, incomplete resume, and all three CLI exit tests. Require the expected later-task failures/errors and map each to Task 4.

The focused runner may be an inline, no-write standard-library script that dynamically imports the reviewed test module and builds an explicit `unittest.TestSuite`. Preserve its exact source/command and output in evidence. Do not modify the test module to add a focus switch.

## Validation and preservation

- Run in-memory syntax compilation and standard-library import checks without creating avoidable cache artifacts.
- Run official long-story skill and plugin validators; both must pass.
- Verify strict UTF-8 without BOM, LF-only with one final LF, deterministic error output across repeated calls, no non-standard dependencies, no absolute local paths/private prose/admired titles in production, and no placeholder/TODO text.
- Capture complete canonical path/SHA-256 inventory before the task and compare after. Every prior canonical file must match; the only canonical addition is `validate_project_state.py` unless a separately justified test correction occurred.
- Record all runtime caches separately for mandatory Phase 6 cleanup. Do not claim them as canonical.

## Evidence

Checkpoint 25 and Task 3 report must include:

- files changed and hashes;
- confirmed pre-task RED and first implementation RED;
- exact public/private implementation boundary;
- 21-test focused GREEN command/source/output;
- full-suite partial-GREEN output with exact names;
- focused Task 4 RED output and ownership map;
- schema/entity/reference coverage inventory, including all 48 matrix cases;
- deterministic ordering evidence for implemented phases;
- validator, encoding/privacy, dependency, canonical preservation, and cache results;
- self-review, concerns, and explicit statement that Task 4 behavior remains unimplemented.

Do not create a review package. Handoff exact paths/hashes, focused/full results, preservation, validators, and ambiguity to root.
