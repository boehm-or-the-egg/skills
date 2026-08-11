# Phase 5 Task 3 Report — core schema and reference validator

Date: 2026-08-09  
Scope: Phase 5 Task 3 only

## Outcome

Created `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` with strict input loading, structural schema validation, deterministic global ID collection and duplicate detection, and complete typed reference validation. The initial exact Task 3 focus was 21/21 GREEN. Review fix round 1 strengthens it to 24/24 GREEN; the full 50-test module remains partial GREEN with only Task 4-owned failures/errors.

No chronology, transition-chain, fact-use/status, report, or CLI behavior was implemented. Fix round 1 changed the test module only to add the three documented regressions; it did not change the template, fixtures, prior canonical artifacts, review packages, installation state, marketplace entry, or progress ledger. The Task 3 implementer dispatched no agents.

## Authority and hashes

The three immutable inputs matched before they were read:

```text
56eeec637963283fb6264f3a357b8690d70a4784ef6a90cc9f7108084ef8c750  work/sdd/00-writing-studio-plan-index/phase-05-task-03-brief.md
68e51ef2cefb24fe5616f7ad2474902c3cc258e28985d4ed5763de2b2ee32358  work/sdd/00-writing-studio-plan-index/phase-05-task-02-review.md
6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178  work/research/phase-05-state-contract.md
```

Required skills/authority, relevant plans/design sections, and the complete template, fixtures, and 898-line/47-test module were fully read before implementation.

Files added:

- `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` — initial SHA-256 `2d24b34336e37a51b080bd8ad6cd829143c24031756a8105f80684959bbef9f9`; fix-round-1 SHA-256 `5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6`
- `outputs/writing-studio-plugin/tests/test_validate_project_state.py` — review fix `aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431` → `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4`
- `work/checkpoints/25-state-core.md`
- this report

The two evidence-file hashes are recorded externally in the handoff to avoid self-referential hashes.

## TDD sequence

### 1. Reviewed pre-task natural RED

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

Pre-command validator state: `ABSENT`. Observed exit: `1`. The reviewed line-28 dynamic import raised `FileNotFoundError` for the absent module.

### 2. First implementation RED

Added only the importable Task 3 public surface with deliberate unimplemented bodies, then reran the exact full command:

```text
Ran 47 tests in 0.238s
FAILED (failures=2, errors=231)
EXIT_CODE=1
```

The two failures were the CLI exit-one and exit-two assertions; behavioral calls errored through the stubs. This was preserved before implementing input/schema/ID/reference behavior.

### 3. Incremental GREEN boundaries

- Input boundary: all three `StateInputTests` passed.
- Schema/ID boundary: 11/11 selected schema, valid-fixture, duplicate/collision, and schema/duplicate-order tests passed.
- Reference boundary: all five `StateReferenceTests`, the direct unknown-reference test, and the adversarial reference-ordering test passed. The matrix executed all 48 subcases.
- A first 21-test run was RED at 20 pass/1 failure because a non-object entity emitted only a type error and suppressed required-field paths. Root-cause inspection showed exactly five core smoke errors. The narrow schema correction reports the malformed type plus its missing required paths while later phases still skip the node. No test changed.
- An invalid-byte public-API probe then demonstrated a chained `UnicodeDecodeError`; changing exception chaining to `from None` made the same probe green with a path-specific `StateInputError`.

### 4. Initial exact focused Task 3 GREEN

Exact runner source/command:

```powershell
@'
import importlib.util
import sys
import unittest
from pathlib import Path

path = Path('outputs/writing-studio-plugin/tests/test_validate_project_state.py').resolve()
spec = importlib.util.spec_from_file_location('task3_tests', path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)

tests = [
    ('StateInputTests', 'test_invalid_json_raises_path_specific_state_input_error'),
    ('StateInputTests', 'test_non_object_root_raises_path_specific_state_input_error'),
    ('StateInputTests', 'test_wrong_schema_version_raises_path_specific_state_input_error'),
    ('StateSchemaTests', 'test_requires_every_top_level_field'),
    ('StateSchemaTests', 'test_requires_every_project_north_star_and_resume_field'),
    ('StateSchemaTests', 'test_requires_every_entity_and_nested_field'),
    ('StateSchemaTests', 'test_rejects_wrong_container_types'),
    ('StateSchemaTests', 'test_rejects_invalid_enum_values'),
    ('StateSchemaTests', 'test_rejects_empty_entity_and_external_source_ids'),
    ('StateReferenceTests', 'test_rejects_cross_collection_and_external_source_id_collisions'),
    ('StateReferenceTests', 'test_accepts_every_allowed_fact_source_namespace'),
    ('StateReferenceTests', 'test_rejects_unknown_fact_source'),
    ('StateReferenceTests', 'test_rejects_self_source'),
    ('StateReferenceTests', 'test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field'),
    ('StateValidationTests', 'test_valid_fixture_has_no_errors'),
    ('StateValidationTests', 'test_rejects_duplicate_ids'),
    ('StateValidationTests', 'test_rejects_unknown_reference'),
    ('StateDeterminismAndReportTests', 'test_invalid_fixture_is_deterministic_and_malformed_nodes_do_not_crash'),
    ('StateDeterminismAndReportTests', 'test_schema_errors_sort_by_json_path'),
    ('StateDeterminismAndReportTests', 'test_duplicate_errors_sort_by_duplicated_id'),
    ('StateDeterminismAndReportTests', 'test_reference_errors_sort_by_owner_kind_id_field_and_target'),
]
suite = unittest.TestSuite(getattr(module, case)(name) for case, name in tests)
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
'@ | python -B -
```

Exact result:

```text
21 named tests printed ok
Ran 21 tests in 0.074s
OK
EXIT_CODE=0
```

### 5. Initial full-suite partial GREEN

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

```text
Ran 47 tests in 0.230s
FAILED (failures=14, errors=7)
EXIT_CODE=1
```

Exact Task 3/positive-acceptance passes (26):

```text
StateChronologyTests.test_accepts_equal_date_simultaneity_with_unique_sequences
StateChronologyTests.test_sequence_requires_integer_and_rejects_boolean
StateDeterminismAndReportTests.test_duplicate_errors_sort_by_duplicated_id
StateDeterminismAndReportTests.test_invalid_fixture_is_deterministic_and_malformed_nodes_do_not_crash
StateDeterminismAndReportTests.test_reference_errors_sort_by_owner_kind_id_field_and_target
StateDeterminismAndReportTests.test_schema_errors_sort_by_json_path
StateInputTests.test_invalid_json_raises_path_specific_state_input_error
StateInputTests.test_non_object_root_raises_path_specific_state_input_error
StateInputTests.test_wrong_schema_version_raises_path_specific_state_input_error
StateReferenceTests.test_accepts_every_allowed_fact_source_namespace
StateReferenceTests.test_rejects_cross_collection_and_external_source_id_collisions
StateReferenceTests.test_rejects_self_source
StateReferenceTests.test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field
StateReferenceTests.test_rejects_unknown_fact_source
StateSchemaTests.test_rejects_empty_entity_and_external_source_ids
StateSchemaTests.test_rejects_invalid_enum_values
StateSchemaTests.test_rejects_wrong_container_types
StateSchemaTests.test_requires_every_entity_and_nested_field
StateSchemaTests.test_requires_every_project_north_star_and_resume_field
StateSchemaTests.test_requires_every_top_level_field
StateTransitionAndFactUseTests.test_accepts_non_null_first_declared_transition
StateTransitionAndFactUseTests.test_accepts_null_first_transition_and_interleaved_independent_fields
StateTransitionAndFactUseTests.test_transitions_sort_events_by_sequence_and_id_not_storage_order
StateValidationTests.test_rejects_duplicate_ids
StateValidationTests.test_rejects_unknown_reference
StateValidationTests.test_valid_fixture_has_no_errors
```

Exact Task 4-owned failures (14):

```text
StateChronologyTests.test_rejects_cause_that_occurs_later
StateChronologyTests.test_rejects_duplicate_sequence
StateChronologyTests.test_rejects_inverted_iso_date_interval
StateDeterminismAndReportTests.test_cli_exit_one_writes_parseable_invalid_report
StateDeterminismAndReportTests.test_cli_exit_two_for_input_error
StateTransitionAndFactUseTests.test_rejects_closed_thread_without_closure_scene
StateTransitionAndFactUseTests.test_rejects_empty_motif_recurrence_meaning
StateTransitionAndFactUseTests.test_rejects_intentionally_unknown_fact_marked_known
StateTransitionAndFactUseTests.test_rejects_paid_promise_without_payoff_candidate
StateTransitionAndFactUseTests.test_rejects_rejected_decision_as_canonical_fact_source
StateTransitionAndFactUseTests.test_rejects_rejected_fact_used_by_canonical_event
StateTransitionAndFactUseTests.test_transition_tie_breaks_equal_sequence_by_event_id
StateValidationTests.test_rejects_impossible_declared_transition
StateValidationTests.test_rejects_provisional_fact_used_as_canon
```

Exact Task 4-owned errors (7):

```text
StateDeterminismAndReportTests.test_build_report_has_exact_shape_counts_and_sorted_lists
StateDeterminismAndReportTests.test_build_report_marks_structurally_incomplete_resume
StateDeterminismAndReportTests.test_chronology_errors_sort_by_sequence_and_event_id_with_ties
StateDeterminismAndReportTests.test_cli_exit_zero_writes_parseable_valid_report
StateDeterminismAndReportTests.test_errors_follow_phase_order
StateDeterminismAndReportTests.test_fact_use_errors_sort_by_context_kind_id_and_fact_id
StateDeterminismAndReportTests.test_transition_errors_sort_by_entity_id_field_and_sequence
```

### 6. Exact focused Task 4 RED

Exact runner source/command:

```powershell
@'
import importlib.util
import sys
import unittest
from pathlib import Path

path = Path('outputs/writing-studio-plugin/tests/test_validate_project_state.py').resolve()
spec = importlib.util.spec_from_file_location('task4_red_tests', path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)

tests = [
    ('StateValidationTests', 'test_rejects_provisional_fact_used_as_canon'),
    ('StateChronologyTests', 'test_rejects_duplicate_sequence'),
    ('StateValidationTests', 'test_rejects_impossible_declared_transition'),
    ('StateTransitionAndFactUseTests', 'test_rejects_rejected_fact_used_by_canonical_event'),
    ('StateDeterminismAndReportTests', 'test_chronology_errors_sort_by_sequence_and_event_id_with_ties'),
    ('StateDeterminismAndReportTests', 'test_transition_errors_sort_by_entity_id_field_and_sequence'),
    ('StateDeterminismAndReportTests', 'test_fact_use_errors_sort_by_context_kind_id_and_fact_id'),
    ('StateDeterminismAndReportTests', 'test_build_report_has_exact_shape_counts_and_sorted_lists'),
    ('StateDeterminismAndReportTests', 'test_build_report_marks_structurally_incomplete_resume'),
    ('StateDeterminismAndReportTests', 'test_cli_exit_zero_writes_parseable_valid_report'),
    ('StateDeterminismAndReportTests', 'test_cli_exit_one_writes_parseable_invalid_report'),
    ('StateDeterminismAndReportTests', 'test_cli_exit_two_for_input_error'),
]
suite = unittest.TestSuite(getattr(module, case)(name) for case, name in tests)
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(1 if not result.wasSuccessful() else 0)
'@ | python -B -
```

Exact result:

```text
provisional canonical use                         FAIL
duplicate sequence                               FAIL
impossible transition                            FAIL
rejected fact use                                FAIL
chronology ordering                              ERROR (StopIteration: no chronology errors)
transition ordering                              ERROR (StopIteration: no transition errors)
fact-use ordering                                ERROR (StopIteration: no fact-use errors)
exact report                                     ERROR (build_report absent)
incomplete resume                                ERROR (build_report absent)
CLI valid exit/output                            ERROR (report file absent)
CLI invalid exit/output                          FAIL (0 != 1)
CLI input-error exit                             FAIL (0 != 2)
Ran 12 tests in 0.146s
FAILED (failures=6, errors=6)
EXIT_CODE=1
```

Ownership map: chronology owns duplicate sequence/ordering; transitions own impossible transition/ordering; fact-use owns provisional/rejected use and ordering; report owns exact shape and resume completeness; CLI owns exits 0/1/2.

## Public/private implementation boundary

Public interfaces:

```python
class StateInputError(ValueError): ...
ALLOWED_FACT_STATES = {...six approved states...}
def load_state(path: Path) -> dict[str, object]: ...
def collect_ids(state: dict) -> dict[str, set[str]]: ...
def validate_references(state: dict, ids: dict) -> list[str]: ...
def validate_state(state: dict[str, object]) -> dict[str, list[str]]: ...
```

Private helpers implement only structural type/enum/required-path checks, safe nested-object traversal, declared-ID occurrence scanning, duplicate ordering, object-node iteration, and typed-reference tuple collection. `validate_state` concatenates exactly schema → duplicate → reference, and returns only stable `errors` and `warnings` keys at this boundary.

No `validate_timeline`, `validate_state_transitions`, `validate_fact_usage`, `build_report`, argument parser, output writer, or `__main__` CLI exists.

## Schema/entity/reference coverage inventory

Structural schema covers:

- all 14 top-level keys;
- all project, six north-star, and five resume fields;
- all required fields for 11 entity arrays;
- character knowledge, event state change, and motif recurrence nested fields;
- object/list/string/number/integer/container types, with booleans rejected as integer sequences;
- every approved enum, including `intentionally-unknown` and the six-state world-rule enum;
- nonempty project/entity/external-source IDs and nonempty provisional/cut status;
- malformed-node reporting plus safe skip in later phases;
- schema errors sorted by JSON path.

ID behavior covers the project, every entity collection, and `project.external_source_ids`; duplicate occurrence counting happens before set loss. Global duplicates sort by duplicated ID and preserve exact `duplicate id fact-001`.

All 48 matrix cases pass: unknown and globally-existing wrong-namespace variants for each of these 24 families:

1. fact `supersedes`
2. fact `source_id`
3. knowledge `fact_id`
4. knowledge `learned_event_id`
5. event participants
6. event causes
7. event consequences
8. event facts
9. state-change entity
10. scene events
11. scene threads
12. scene promises
13. scene motifs
14. scene viewpoint character
15. thread opened scene
16. thread last-advanced scene
17. thread dependencies
18. promise created scene
19. promise payoff candidates
20. motif recurrence scene
21. world-rule evidence facts
22. decision supersession
23. provisional-idea source
24. cut-item source

Fact sources accept scene, event, decision, external source, or another fact; fact self-source is invalid. Reference text always includes owner kind, owner ID, field, and target. The adversarial ordering test proves sorting by `(owner_kind, owner_id, field, target)` rather than storage order or correlated substitutes.

## Determinism, integrity, validators, and preservation

- Schema-path, duplicate-ID, and full four-key reference ordering tests: GREEN.
- Invalid fixture repeated 20 times: byte-for-byte equal report objects, 20/20.
- In-memory syntax compilation and import: PASS.
- Imports: `json`, `pathlib`; standard library only.
- Strict UTF-8, no BOM, LF-only, exactly one final LF: PASS.
- Production scan: no absolute local paths, private prose, admired-title content, nonstandard dependency, or placeholder/TODO/FIXME text.
- Official long-story skill validator: `Skill is valid!`, exit `0`.
- Official plugin validator: `Plugin validation passed`, exit `0`.
- Complete pre-task canonical baseline: 35 files. Initial post-task comparison: `35/35 MATCH` by path/SHA-256. Current canonical plugin count remains 36. Review fix round 1 changes the scoped validator and test module only; all other `34/34` canonical files match.
- Runtime caches are noncanonical and tracked separately: new validator `.pyc` plus the three pre-existing voice/test caches. Cleanup remains Phase 6-owned.

## Self-review, concerns, and ambiguity

No design deviation was needed. The initial report overstated required-container coverage and lacked independent mutation locks for project-ID participation and core phase order. Review fix round 1 corrects those claims and adds behavior-bearing tests. The earlier narrow malformed-node interpretation remains unchanged.

The module validates declarations; it does not claim artistic plausibility or genuine author authorization. Task 4 chronology, transitions, fact-use/status rules, report generation, and CLI behavior remain explicitly unimplemented, with focused RED evidence preserved. No placeholder behavior falsely satisfies or suppresses that boundary.

## Review fix round 1/5

### Review authority and technical evaluation

The original review package matched SHA-256 `4f1a5074d13a9ab5887ebe5ecd256906f2c785e89e83060c63f0622caa7168c0`. The new review summary was fully read. Its findings reproduced against the code:

1. `dict.get()` plus `value is not None` treated explicit `null` as if the required container were absent, so no path/type schema error was emitted.
2. Production already included project IDs in duplicate scanning and already concatenated schema → duplicates → references, but the reviewed tests did not independently fail if either invariant were removed/reordered.

### Tests-first RED

Added exactly three behavior tests before modifying production:

```text
StateSchemaTests.test_rejects_null_for_every_required_object_and_collection_container
StateReferenceTests.test_rejects_project_id_collision_with_entity_id
StateDeterminismAndReportTests.test_core_errors_follow_schema_duplicate_reference_phase_order
```

The first is table-driven over these literal required-container paths and expected types:

```text
$.project object
$.resume object
$.project.north_star object
$.facts list
$.characters list
$.events list
$.scenes list
$.threads list
$.promises list
$.motifs list
$.world_rules list
$.decisions list
$.provisional_ideas list
$.cut_archive list
```

Exact RED command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_validate_project_state.StateSchemaTests.test_rejects_null_for_every_required_object_and_collection_container outputs.writing-studio-plugin.tests.test_validate_project_state.StateReferenceTests.test_rejects_project_id_collision_with_entity_id outputs.writing-studio-plugin.tests.test_validate_project_state.StateDeterminismAndReportTests.test_core_errors_follow_schema_duplicate_reference_phase_order -v
```

Exact result:

```text
null-container method: 14 failing subtests
project-ID collision method: ok
core phase-order method: ok
Ran 3 tests in 0.010s
FAILED (failures=14)
EXIT_CODE=1
```

This is the expected natural combined RED: the production defect fails, while the two pre-existing invariants become mutation-locked.

### Minimal production fix

Required-container validation now tests key presence separately from value type:

- `project` and `resume`: if the key exists, its value must be an object;
- `project.north_star`: if the nested key exists, its value must be an object;
- each of the 11 entity keys: if present, its value must be a list.

Missing-field diagnostics remain owned by `_require_fields`; malformed nodes and later phases remain safe. No other production branch changed.

### Updated Task 3 focus

The exact prior 21-selection in-memory runner was updated by inserting:

```python
('StateSchemaTests', 'test_rejects_null_for_every_required_object_and_collection_container'),
('StateReferenceTests', 'test_rejects_project_id_collision_with_entity_id'),
('StateDeterminismAndReportTests', 'test_core_errors_follow_schema_duplicate_reference_phase_order'),
```

It dynamically imports `outputs/writing-studio-plugin/tests/test_validate_project_state.py`, builds an explicit `unittest.TestSuite`, and executes through `python -B -` without a focus switch or additional file.

```text
Ran 24 tests in 0.077s
OK
EXIT_CODE=0
```

### Updated full-suite split

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

```text
Ran 50 tests in 0.254s
FAILED (failures=14, errors=7)
EXIT_CODE=1
```

Current split: 29 pass, 14 fail, 7 error. The 14 failure names and 7 error names are exactly the Task 4-owned names already listed in the initial full-suite section. The only count change is the three new Task 3 passes.

### Task 4/reference boundary

The exact 12-test Task 4 focus remains:

```text
Ran 12 tests in 0.146s
FAILED (failures=6, errors=6)
```

All 48 literal unknown/wrong-namespace reference cases still execute and pass. No chronology, transitions, fact-use/status, report, or CLI behavior was added.

### Fix-round verification and preservation

- Python AST: 50 unique test methods; module/test syntax PASS.
- Imports: standard-library `json` and `pathlib` only.
- Invalid-fixture determinism: 100/100 identical results.
- Module/test encoding: strict UTF-8, no BOM, LF-only, one final LF.
- Module/test privacy and placeholder scan: PASS.
- Official long-story skill validator: exit `0`.
- Official plugin validator: exit `0`.
- Unscoped canonical preservation: `34/34 MATCH`.
- Scoped production/test hashes are recorded above.
- Runtime caches remain noncanonical: validator/test `.pyc` files refreshed; both voice caches unchanged; total cache count remains four.
- Review summary/package, progress ledger, template, fixtures, plans, Task 2 artifacts, and Task 4 behavior remain untouched.

### Corrected claims and remaining ambiguity

The initial generic container-type tests did not cover explicit `null`; only after this fix does required-container coverage include both wrong non-null types and explicit null at every implicated path. The new project-ID collision and core-phase-order tests independently protect those invariants from the review's mutations.

Ambiguity: none beyond the previously documented malformed-node interpretation. The Task 3/Task 4 boundary is unchanged.
