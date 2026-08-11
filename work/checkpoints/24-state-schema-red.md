# Checkpoint 24 — Project-state schema natural RED

Date: 2026-08-09  
Task: Phase 5 Task 2 only

## Authority and preconditions

- `work/sdd/00-writing-studio-plan-index/phase-05-task-02-brief.md` SHA-256: `2e1f6beca15e4d6bd8a9ef4bcde3689f67ba3e9b579a83c917faff484b5a5361` — MATCH.
- `work/research/phase-05-state-contract.md` SHA-256: `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` — MATCH.
- Phase 5 Task 1 independent review: `APPROVED`, no findings.
- Required local skill, TDD, plan-index, Phase 5 Tasks 2–4, and design Sections 7.9, 8, and 9.2 authority was read before writes.
- The pre-task plugin inventory was 31 canonical files plus two noncanonical runtime caches. All six Task 2 target paths were absent.

## Files created

Production/test artifacts:

- `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json`
- `outputs/writing-studio-plugin/tests/test_validate_project_state.py`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json`

Evidence:

- `work/checkpoints/24-state-schema-red.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md`

The validator path `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` was absent before and after Task 2. No validator behavior was implemented.

## Fixture and schema inventory

All three JSON artifacts use these ordered top-level keys exactly:

`schema_version`, `project`, `facts`, `characters`, `events`, `scenes`, `threads`, `promises`, `motifs`, `world_rules`, `decisions`, `provisional_ideas`, `cut_archive`, `resume`.

The template keeps all 11 entity arrays empty and uses the approved synthetic project and north-star values. `project.external_source_ids` is present as an empty array. The valid fixture inventory is:

| Collection | Count |
|---|---:|
| external source IDs | 1 |
| facts | 6 |
| characters | 2 |
| events | 4 |
| scenes | 3 |
| threads | 3 |
| promises | 3 |
| motifs | 1 |
| world rules | 2 |
| decisions | 4 |
| provisional ideas | 1 |
| cut archive items | 1 |

Exact entity fields:

- fact: `id`, `state`, `statement`, `source_id`, `effective_from`, `confidence`, `supersedes`
- character: `id`, `display_name`, `current_state`, `knowledge`
- knowledge item: `fact_id`, `status`, `learned_event_id`
- event: `id`, `sequence`, `time_label`, `starts_at`, `ends_at`, `location`, `participant_ids`, `cause_ids`, `consequence_ids`, `fact_ids`, `state_changes`
- state change: `entity_id`, `field`, `from`, `to`
- scene: `id`, `status`, `event_ids`, `thread_ids`, `promise_ids`, `motif_ids`, `viewpoint_character_id`, `intended_change`
- thread: `id`, `status`, `opened_scene_id`, `last_advanced_scene_id`, `target_window`, `dependency_ids`
- promise: `id`, `status`, `created_scene_id`, `expected_scale`, `due_window`, `payoff_candidate_ids`
- motif: `id`, `recurrences`; recurrence: `scene_id`, `meaning`
- world rule: `id`, `state`, `rule`, `exceptions`, `evidence_fact_ids`, `cost`
- decision: `id`, `date`, `owner`, `status`, `choice`, `reason`, `supersedes`
- provisional/cut item: `id`, `description`, `source_id`, `status`

The valid fixture contains canonical `fact-001`, a provisional fact, all five source namespaces, two unique-sequence simultaneous events, a participant-bearing first event, three chained/interleaved character transitions, intentional unknowns, a dormant thread, transformed and paid promises, a believed contradicted fact as a character misbelief, changed motif meanings, accepted/rejected/superseded decisions, a provisional idea, a cut item, and populated resume references. All content is synthetic.

The invalid fixture inventory is 1 external source, 4 facts, 1 character, 2 events, 1 scene, 1 thread, 1 promise, 1 motif, 1 world rule, 1 decision, 1 deliberately malformed provisional-idea node, and 1 cut item. It deterministically spans schema, duplicate, reference, chronology, transition, and fact-use failures, plus closed-thread, paid-promise, empty-recurrence, rejected-decision-source, and malformed-node crash-resistance cases.

## Behavior-bearing tests

The Python AST contains 47 tests and the reference-matrix test contains 48 table-driven subcases:

1. `test_valid_fixture_has_no_errors`
2. `test_rejects_duplicate_ids`
3. `test_rejects_provisional_fact_used_as_canon`
4. `test_rejects_unknown_reference`
5. `test_rejects_impossible_declared_transition`
6. `test_invalid_json_raises_path_specific_state_input_error`
7. `test_non_object_root_raises_path_specific_state_input_error`
8. `test_wrong_schema_version_raises_path_specific_state_input_error`
9. `test_requires_every_top_level_field`
10. `test_requires_every_project_north_star_and_resume_field`
11. `test_requires_every_entity_and_nested_field`
12. `test_rejects_wrong_container_types`
13. `test_rejects_invalid_enum_values`
14. `test_rejects_empty_entity_and_external_source_ids`
15. `test_rejects_cross_collection_and_external_source_id_collisions`
16. `test_accepts_every_allowed_fact_source_namespace`
17. `test_rejects_unknown_fact_source`
18. `test_rejects_self_source`
19. `test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field`
20. `test_sequence_requires_integer_and_rejects_boolean`
21. `test_rejects_duplicate_sequence`
22. `test_rejects_inverted_iso_date_interval`
23. `test_rejects_cause_that_occurs_later`
24. `test_accepts_equal_date_simultaneity_with_unique_sequences`
25. `test_accepts_null_first_transition_and_interleaved_independent_fields`
26. `test_transitions_sort_events_by_sequence_and_id_not_storage_order`
27. `test_accepts_non_null_first_declared_transition`
28. `test_transition_tie_breaks_equal_sequence_by_event_id`
29. `test_rejects_rejected_fact_used_by_canonical_event`
30. `test_rejects_intentionally_unknown_fact_marked_known`
31. `test_rejects_closed_thread_without_closure_scene`
32. `test_rejects_paid_promise_without_payoff_candidate`
33. `test_rejects_empty_motif_recurrence_meaning`
34. `test_rejects_rejected_decision_as_canonical_fact_source`
35. `test_invalid_fixture_is_deterministic_and_malformed_nodes_do_not_crash`
36. `test_errors_follow_phase_order`
37. `test_schema_errors_sort_by_json_path`
38. `test_duplicate_errors_sort_by_duplicated_id`
39. `test_reference_errors_sort_by_owner_kind_id_field_and_target`
40. `test_chronology_errors_sort_by_sequence_and_event_id_with_ties`
41. `test_transition_errors_sort_by_entity_id_field_and_sequence`
42. `test_fact_use_errors_sort_by_context_kind_id_and_fact_id`
43. `test_build_report_has_exact_shape_counts_and_sorted_lists`
44. `test_build_report_marks_structurally_incomplete_resume`
45. `test_cli_exit_zero_writes_parseable_valid_report`
46. `test_cli_exit_one_writes_parseable_invalid_report`
47. `test_cli_exit_two_for_input_error`

The four approved mutation helpers each deep-copy `self.valid_state`, apply exactly one mutation, and return the in-memory mapping. The duplicate assertion preserves exact text `duplicate id fact-001`. All paths resolve relative to `__file__`; no longitudinal evaluation file is loaded. The future hyphenated-path validator is loaded with the established `importlib.util.spec_from_file_location` pattern.

## Review fix round 1/5 mapping

| Reviewer finding | Tests that now freeze the behavior |
|---|---|
| Unknown and wrong-namespace coverage for every reference family, with owner kind/ID, field, and target in one error | `test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field` contains 48 cases covering 24 required families; round-2 tuple ordering is mapped below |
| Transition validation must ignore storage order and allow a non-null first `from` | Round 1 added unique-sequence storage reordering and non-null-first acceptance; equal-sequence ID tie-breaking remained unproven until round 2 |
| Every phase needs reverse-storage-order within-phase sorting evidence | Round 1 proved schema-path and duplicate-ID sorting but its four composite tests did not discriminate every tuple component; those overclaims are superseded by the round-2 mapping below |
| Report lists need exact nonempty semantics and incomplete resume behavior | `test_build_report_has_exact_shape_counts_and_sorted_lists` now pins the four exact lists; `test_build_report_marks_structurally_incomplete_resume` requires `resume_complete: false` for empty `current_unit` |

No fixture change was necessary for the review fixes.

## Review fix round 2/5 residual

Round 2 established the full tuple shapes and the discriminating transition `(sequence, id)` tie-break. A fresh review found that reference owner-kind, chronology sequence, and fact-use context-kind identifiers were still correlated with their higher-priority keys. The prior claims for those three components are superseded below. Transition entity/field/sequence ordering, schema-path ordering, duplicate-ID ordering, malformed-node crash resistance, and cross-phase ordering remain discriminating.

## Review fix round 3/5 opposing-key evidence

- References — `test_reference_errors_sort_by_owner_kind_id_field_and_target`:
  - owner kind: character owner `zulu-owner` must precede event owner `alpha-owner`, even though owner-ID-only sorting puts alpha first;
  - owner ID: within event `participant_ids`, earlier owner `alpha-owner` carries later target `zulu-target`, while later owner `omega-owner` carries earlier target `alpha-target`; target-only sorting therefore reverses the required owner order;
  - field (round-3 residual): storage order opposed field order, but target lexicography did not independently oppose field precedence; the prior claim is superseded by round 4 below;
  - target: the same `fact_ids` list stores later targets before `alpha-tie-target`, while semantic target order requires alpha first.
- Chronology — `test_chronology_errors_sort_by_sequence_and_event_id_with_ties`:
  - sequence: low-sequence `zulu-time` must precede high-sequence `alpha-time`, opposing event-ID-only order;
  - ID tie-break: equal-sequence `zeta-tie` is stored before `alpha-tie`, while semantic ID order is alpha → zeta.
- Fact-use — `test_fact_use_errors_sort_by_context_kind_id_and_fact_id`:
  - context kind: character `zulu-context` must precede event `alpha-context`, opposing context-ID-only order and event-first top-level storage;
  - context ID: earlier `alpha-context` carries later `fact-005`, while later `omega-context` carries earlier `fact-002`, so fact-only sorting reverses context order;
  - fact ID: `alpha-context` stores `fact-005` before `fact-002`, while semantic fact order is 002 → 005.
- Synthetic adversarial IDs begin with ordering words (`alpha`, `omega`, `zeta`, `zulu`) rather than owner/context kinds, preventing kind-prefix correlation.

## Review fix round 4/5 independent reference-field evidence

- Field precedence: within event owner `alpha-owner`, `fact_ids` target `zulu-field-target` must precede `participant_ids` target `alpha-field-target`; target-only sorting produces the opposite order. Both errors share the same owner, so owner kind and owner ID cannot determine the pair.
- Target tie-break: separately within `alpha-owner.fact_ids`, reversed storage places `zulu-tie-target` before `alpha-tie-target`, while target ordering requires alpha before zulu.
- The prior owner-kind and owner-ID conflicts remain in the same test unchanged. Chronology, fact-use, transition, matrix, report, fixtures, and template were not changed in round 4.

Four reviewer-owned packages were not created or modified by this implementation round and were preserved: `work/sdd/00-writing-studio-plan-index/phase-05-task-02-review-package.md` at SHA-256 `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`, `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-01-review-package.md` at SHA-256 `bf30188c313321df0b186e45bba444f55d506623643a8175c8a244f09524295c`, `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-02-review-package.md` at SHA-256 `ef060e48d4b523c073b2443753329159f3b6029dedfb99526832ba14480cea6e`, and `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-03-review-package.md` at SHA-256 `bbd0b280e8578d922da17156fc4ba4b6af716a2c2ddbbaa118079648faba4d16`. The nonstandard-suffix packages are reviewer-owned scope observations, not implementation artifacts. The progress ledger was not edited.

## Natural RED evidence

Validator existence immediately before command: `ABSENT`.

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

Standard output: empty.

Standard error:

```text
Traceback (most recent call last):
  File "<frozen runpy>", line 203, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:\Python314\Lib\unittest\__main__.py", line 18, in <module>
    main(module=None)
    ~~~~^^^^^^^^^^^^^
  File "C:\Python314\Lib\unittest\main.py", line 103, in __init__
    self.parseArgs(argv)
    ~~~~~~~~~~~~~~^^^^^^
  File "C:\Python314\Lib\unittest\main.py", line 142, in parseArgs
    self.createTests()
    ~~~~~~~~~~~~~~~~^^
  File "C:\Python314\Lib\unittest\main.py", line 153, in createTests
    self.test = self.testLoader.loadTestsFromNames(self.testNames,
                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
                                                   self.module)
                                                   ^^^^^^^^^^^^
  File "C:\Python314\Lib\unittest\loader.py", line 207, in loadTestsFromNames
    suites = [self.loadTestsFromName(name, module) for name in names]
              ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "C:\Python314\Lib\unittest\loader.py", line 137, in loadTestsFromName
    module = __import__(module_name)
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_validate_project_state.py", line 28, in <module>
    SPEC.loader.exec_module(VALIDATOR)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "<frozen importlib._bootstrap_external>", line 755, in exec_module
  File "<frozen importlib._bootstrap_external>", line 892, in get_code
  File "<frozen importlib._bootstrap_external>", line 950, in get_data
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\skills\\long-story-architect\\scripts\\validate_project_state.py'
```

Exit code: `1`.  
Accepted RED cause: the production validator module does not exist.  
Validator existence immediately after command: `ABSENT`.

## Verification

- Strict UTF-8 decoding without BOM: PASS for all four scoped artifacts.
- LF-only, exactly one final LF: PASS for all four scoped artifacts.
- JSON parsing and deterministic `ensure_ascii=False`, two-space-indented serialization: PASS for template and both fixtures.
- Ordered top-level and exact entity/nested inventories: PASS.
- Valid-fixture IDs, references, enums, dates, sequence uniqueness, transition chains, status invariants, and required edge representations: PASS.
- Python AST parse: PASS; 47 tests and 48 reference-matrix subcases.
- Privacy/content scan: no private/user paths, emails, admired-work titles, placeholders, user-reference prose, literal external absolute paths, or nonsynthetic fixture content in the four shipped artifacts. Absolute local paths above are only verbatim command evidence.
- Official skill validator: `Skill is valid!` (exit `0`).
- Official plugin validator: `Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin` (exit `0`).
- Preservation: `31/31` prior canonical paths and SHA-256 values match. Current canonical inventory is 35 files; the only additions are the four scoped artifacts.
- Fix-round preservation: final expected canonical inventory is `35/35 MATCH`; relative to the prior Task 2 handoff, only `test_validate_project_state.py` changed and the other `34/34` canonical hashes remained exact.
- Runtime caches are recorded separately: the two prior cache hashes remain unchanged, and final fix-round-4 RED refreshed `outputs/writing-studio-plugin/tests/__pycache__/test_validate_project_state.cpython-314.pyc` to SHA-256 `e96fdb8cd2d1211aa349005398d5f43e3feebe5fff8f03bad4fb747b424195cf`. All three are noncanonical; cleanup remains deferred to Phase 6.

Fix-round prior/new production-test hashes:

```text
ROUND4    15b4f5a62d040e31757516d0fc37326cc55c14de8b0be565b780ff5eb8519e66 -> aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
ROUND3    0f02eb09154a872e943bf6a5279f673468459434c6dd3222a209e065b5053644 -> 15b4f5a62d040e31757516d0fc37326cc55c14de8b0be565b780ff5eb8519e66  outputs/writing-studio-plugin/tests/test_validate_project_state.py
ROUND2    d357c23df67ab241bb679813f5755524a0914ab984753f70e3b557eda166f653 -> 0f02eb09154a872e943bf6a5279f673468459434c6dd3222a209e065b5053644  outputs/writing-studio-plugin/tests/test_validate_project_state.py
UNCHANGED 07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d -> 07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d  outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json
CHANGED   c31ad48128db42fd01711bc5d72ed5d18aa4ec8b73041f3b02ffcffed949fad3 -> aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
UNCHANGED beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9 -> beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9  outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json
UNCHANGED b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd -> b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd  outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json
```

## Final artifact hashes

```text
07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d  outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json
aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9  outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json
b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd  outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json
```

## Self-review and expected-RED ownership

- Task 2 defines tests and fixtures only; it does not claim validation behavior is implemented.
- Task 3 owns input loading, schema, duplicate-ID, global-ID, source/reference, and unknown-reference GREEN behavior.
- Task 4 owns chronology, transition, fact-use, thread/promise/motif/decision status, deterministic report, and CLI GREEN behavior. In particular, provisional-use and transition tests remain expected RED through Task 3 under the research contract.
- Task 4's `build_report` symbol is resolved inside its test, not at module import, so its absence does not prevent Task 3 from reaching its intended partial-GREEN tests.
- The current missing-module RED masks all 47 tests by design. Task 3 must preserve Task 4 failures rather than weaken or delete them.
- No design deviation or unresolved schema ambiguity was found. The only sequencing ambiguity is the intentional Task 3/4 partial-GREEN ownership above, resolved by `work/research/phase-05-state-contract.md`.
