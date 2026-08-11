# Checkpoint 25 — project-state core validator

Date: 2026-08-09  
Scope: Phase 5 Task 3 only

## Result and authority

Implemented the standard-library core validator at `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`. The initial Task 3 focus was 21/21 GREEN. After review fix round 1, the strengthened Task 3 focus is 24/24 GREEN and the full 50-test module remains intentionally nonzero only for Task 4 behavior.

Verified authority hashes before reading or editing:

- Task 3 brief: `56eeec637963283fb6264f3a357b8690d70a4784ef6a90cc9f7108084ef8c750`
- Task 2 review: `68e51ef2cefb24fe5616f7ad2474902c3cc258e28985d4ed5763de2b2ee32358`
- Phase 5 state contract: `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178`

Fully read the required local TDD/debugging/verification guidance, plan index, Phase 5 Global Constraints and Tasks 2–4, design Sections 7.9, 8, and 9.2, predecessor review, research contract, complete template, both fixtures, and the complete 898-line/47-test module. No agents were dispatched.

## Files changed and hashes

- Added, then fixed, `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` — initial SHA-256 `2d24b34336e37a51b080bd8ad6cd829143c24031756a8105f80684959bbef9f9`; fix-round-1 SHA-256 `5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6`
- Review fix round 1 modified `outputs/writing-studio-plugin/tests/test_validate_project_state.py` — `aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431` → `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4`
- Added this checkpoint and `work/sdd/00-writing-studio-plan-index/phase-05-task-03-report.md`; their final hashes are recorded in the Task 3 handoff because a file cannot contain its own stable hash.
- The initial implementation changed no reviewed test. Review fix round 1 changed only the scoped validator/test/evidence files; no fixture, template, review package/summary, prior Task 2 artifact, plan, or progress-ledger file changed.

## TDD evidence

### Pre-task natural RED

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

Observed validator state: `ABSENT`. Exit: `1`. Failure: the reviewed line-28 dynamic import raised `FileNotFoundError` for absent `validate_project_state.py`.

### First implementation RED

Created only the public class/constant/function surface with deliberate `NotImplementedError` bodies, then reran the exact full command. Exit: `1`.

```text
Ran 47 tests in 0.238s
FAILED (failures=2, errors=231)
```

The two failures were the unimplemented CLI exit-one and exit-two assertions; all behavioral calls errored through the deliberate stubs. This established the first implementation RED before behavior was added.

### Initial focused Task 3 GREEN

Exact no-write runner shape:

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

Output:

```text
Ran 21 tests in 0.074s
OK
EXIT_CODE=0
```

All named tests printed `ok`. An earlier focused run exposed one genuine schema gap: a non-object entity node reported its wrong type but suppressed required-field paths, leaving only five smoke errors. After root-cause inspection, the narrow fix reports the type and required paths, then still skips duplicate/reference traversal. No test changed.

### Initial full-suite partial GREEN

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

```text
Ran 47 tests in 0.230s
FAILED (failures=14, errors=7)
EXIT_CODE=1
```

Exact passing names (26):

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

### Focused Task 4 RED

The explicit no-write suite selected provisional canonical use, duplicate sequence, impossible transition, rejected fact use, all three later-phase ordering tests, exact report, incomplete resume, and all three CLI exits.

```text
Ran 12 tests in 0.146s
FAILED (failures=6, errors=6)
EXIT_CODE=1
```

Mapping: chronology owns duplicate sequence and chronology ordering; transitions own impossible transition and transition ordering; fact-use/status owns provisional/rejected use and fact-use ordering; reporting owns exact report and incomplete resume; CLI owns exits 0/1/2. None is present in the module.

## Implementation boundary and coverage

Public interfaces implemented exactly: `StateInputError`, `ALLOWED_FACT_STATES`, `load_state`, `collect_ids`, `validate_references`, and `validate_state`. Private helpers own schema types/enums/required paths, safe nested traversal, declared-ID occurrence counting, duplicate reporting, and typed reference tuple collection. `validate_state` concatenates schema, duplicate, and reference errors only and returns stable `errors`/`warnings` lists.

Structural coverage includes every required top-level, project, north-star, resume, entity, knowledge, state-change, and recurrence field; object/list/string/number/integer checks; boolean rejection for integer sequence; all reviewed enums; nonempty project/entity/external IDs; six-state world rules; malformed-node safety; JSON-path sorting; and global internal/external duplicate detection.

The 48-case matrix is GREEN for unknown and wrong-namespace targets across 24 families: fact supersedes/source; character knowledge fact/event; event participants/causes/consequences/facts/state-change entity; scene events/threads/promises/motifs/viewpoint; thread opened/last-advanced/dependencies; promise creation/payoffs; motif recurrence scene; world-rule evidence facts; decision supersedes; provisional source; cut source. Allowed fact sources cover scene, event, decision, external source, and other fact; self-source fails. Reference errors sort by the exact `(owner_kind, owner_id, field, target)` tuple; the adversarial test is GREEN.

## Verification and preservation

- Invalid-byte public API RED/GREEN probe: path-specific `StateInputError`, invalid UTF-8 named, decoder cause suppressed.
- In-memory compile/import: PASS; imports are standard-library `json` and `pathlib` only.
- Encoding: strict UTF-8, no BOM, LF-only, exactly one final LF.
- Production privacy/content scan: no absolute local path, private prose, placeholder/TODO/FIXME token, or admired-title content.
- Repeated invalid-fixture validation: identical output 100/100 after fix round 1.
- Official skill validator: `Skill is valid!`, exit `0`.
- Official plugin validator: `Plugin validation passed`, exit `0`.
- Initial prior canonical preservation: `35/35 MATCH`; current canonical plugin count remains `36`. Review fix round 1 changed only the validator and reviewed test module; the other `34/34` canonical files match.
- Runtime caches, excluded from canonical inventory: four `.pyc` files. New validator cache hash `af7398cec470636d6b3fda08da8727bf5ff4c479eea02affa1ed680306b405d1`; existing voice/test caches remain separately tracked for Phase 6 cleanup.

## Self-review and concerns

No design deviation was needed. The initial evidence overstated required-container coverage and did not mutation-lock project-ID participation or core phase order. Review fix round 1 adds behavior-bearing tests for those contracts. The earlier narrow malformed-node interpretation remains unchanged. The validator is structural and does not claim artistic plausibility or author authorization.

Task 4 chronology, transition-chain validation, fact-use/status rules, report generation, and CLI behavior remain explicitly unimplemented. No placeholder implementations suppress those RED tests.

## Review fix round 1/5

Independent review package SHA-256 `4f1a5074d13a9ab5887ebe5ecd256906f2c785e89e83060c63f0622caa7168c0` matched before the review summary was read. The review found two Important evidence/behavior gaps: explicit `null` containers were skipped, and project-ID/global-phase invariants were not independently mutation-locked.

Three tests were added before production changed:

```text
StateSchemaTests.test_rejects_null_for_every_required_object_and_collection_container
StateReferenceTests.test_rejects_project_id_collision_with_entity_id
StateDeterminismAndReportTests.test_core_errors_follow_schema_duplicate_reference_phase_order
```

Natural focused RED against unchanged production:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_validate_project_state.StateSchemaTests.test_rejects_null_for_every_required_object_and_collection_container outputs.writing-studio-plugin.tests.test_validate_project_state.StateReferenceTests.test_rejects_project_id_collision_with_entity_id outputs.writing-studio-plugin.tests.test_validate_project_state.StateDeterminismAndReportTests.test_core_errors_follow_schema_duplicate_reference_phase_order -v
```

```text
null-container test: FAIL in all 14 subcases
project-ID collision test: ok
core schema → duplicate → reference phase-order test: ok
Ran 3 tests in 0.010s
FAILED (failures=14)
EXIT_CODE=1
```

The minimal production fix replaced `None`-value short-circuits with key-presence checks at `project`, `project.north_star`, `resume`, and all 11 entity collections. The same three-test command then ran 3/3 GREEN.

The updated explicit Task 3 focus is the original 21 selections plus the three methods above. The runner dynamically imports the reviewed test module, builds an explicit `unittest.TestSuite`, and executes with `python -B -`; it does not modify the test module to add a focus switch.

```text
Ran 24 tests in 0.077s
OK
EXIT_CODE=0
```

Updated full command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

```text
Ran 50 tests in 0.254s
FAILED (failures=14, errors=7)
EXIT_CODE=1
```

Thus 29 tests pass. The exact same 14 Task 4-owned failures and 7 Task 4-owned errors listed in the initial full-suite section remain; the three new Task 3 tests are green. The exact 12-test Task 4 focus remains `FAILED (failures=6, errors=6)`, and all 48 reference-matrix cases still execute and pass.

Fix-round verification:

- strict UTF-8/no BOM/LF-only/one final LF, AST syntax, standard-library imports, privacy and placeholder scans: PASS;
- invalid-fixture determinism: 100/100 identical;
- official skill and plugin validators: exit `0`;
- unscoped canonical preservation: `34/34 MATCH`;
- four runtime caches remain noncanonical and separately accounted: validator/test caches refreshed; voice caches unchanged;
- no chronology, transition, fact-use, report, or CLI behavior was added.
