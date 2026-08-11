# Phase 5 Task 2 Report — Project-state schema and natural RED

Date: 2026-08-09  
Scope: Phase 5 Task 2 only

## Result

Created the version `1.0` project-state template, a populated valid synthetic fixture, a deliberately invalid multi-phase synthetic fixture, and 47 behavior-bearing standard-library `unittest` tests. The reference-matrix test contains 48 table-driven unknown/wrong-namespace cases. The exact required test command produces the accepted natural RED because `validate_project_state.py` is intentionally absent. No validation behavior was implemented.

## Authority and preconditions

- Brief SHA-256: `2e1f6beca15e4d6bd8a9ef4bcde3689f67ba3e9b579a83c917faff484b5a5361` — exact match.
- State-contract SHA-256: `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` — exact match.
- Phase 5 Task 1 independent review verdict: `APPROVED` with no findings.
- Fully read the required local skill/TDD instructions, plan index, Phase 5 Global Constraints and Tasks 2–4, design Sections 7.9, 8, and 9.2, the state contract, and the Task 2 brief before editing.
- No agents were dispatched.
- Immediate pre-task inventory: 31 canonical plugin files and two noncanonical runtime caches; all six scoped Task 2 paths were absent.

## Exact files changed

Created production/test artifacts:

- `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json`
- `outputs/writing-studio-plugin/tests/test_validate_project_state.py`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json`
- `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json`

Created evidence:

- `work/checkpoints/24-state-schema-red.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-02-report.md`

No other canonical file was created, modified, or removed. This implementation/fix round did not create or edit review packages or the progress ledger. It observed and preserved four reviewer-owned packages: `work/sdd/00-writing-studio-plan-index/phase-05-task-02-review-package.md` at SHA-256 `1530d7b70692946ec689cc5c3ac19a409901cc5218361c70c88c92c7c220055a`, `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-01-review-package.md` at SHA-256 `bf30188c313321df0b186e45bba444f55d506623643a8175c8a244f09524295c`, `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-02-review-package.md` at SHA-256 `ef060e48d4b523c073b2443753329159f3b6029dedfb99526832ba14480cea6e`, and `work/sdd/00-writing-studio-plan-index/phase-05-task-02-fix-03-review-package.md` at SHA-256 `bbd0b280e8578d922da17156fc4ba4b6af716a2c2ddbbaa118079648faba4d16`. The nonstandard-suffix packages are recorded as reviewer-owned scope, not implementation artifacts. `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py` did not exist before Task 2 and does not exist now.

## Schema and fixture inventory

Template and fixtures use the exact ordered top-level inventory:

`schema_version`, `project`, `facts`, `characters`, `events`, `scenes`, `threads`, `promises`, `motifs`, `world_rules`, `decisions`, `provisional_ideas`, `cut_archive`, `resume`.

The template uses the approved `Synthetic River Story` project and north-star literals, schema `1.0`, hybrid planning, directional ending, required `project.external_source_ids: []`, an exact resume object, and 11 empty copyable entity arrays.

Exact populated valid-fixture counts:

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

Exact entity/nested fields:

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

The valid fixture contains canonical `fact-001`; provisional, contradicted, rejected, and intentionally-unknown facts; sources from scene, event, decision, external-source, and other-fact namespaces; two equal-date simultaneous events with unique integer sequences; a participant-bearing first event; interleaved independent state fields and a three-step `trust` chain; scenes and resume references; a dormant thread; transformed and paid promises; a believed contradicted fact representing misbelief; evolving motif meanings; two world rules; accepted, rejected, superseded, and superseding decisions; one provisional idea; and one cut item.

The invalid fixture contains 1 external source, 4 facts, 1 character, 2 events, 1 scene, 1 thread, 1 promise, 1 motif, 1 world rule, 1 decision, 1 deliberately malformed provisional-idea node, and 1 cut item. Its independent smoke failures cover every deterministic validation phase and malformed-node crash resistance.

All fixture prose is newly synthetic. No user prose or admired-work text was used.

## Behavior-bearing test inventory

The test module contains exactly 47 tests:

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

The four required mutation helpers each use `copy.deepcopy(self.valid_state)`, make exactly one named mutation, and return the mapping. The exact duplicate assertion is `duplicate id fact-001`. Setup loads `story-state-valid.json` relative to `__file__` and writes a temporary copy to `self.valid_path`. The test module does not load `evals/longitudinal-10.json`. The absent hyphenated-path module uses the established dynamic-import pattern.

The reference matrix covers both an unknown target and a globally existing target from the wrong namespace for each of these 24 families: fact supersedes/source; character knowledge fact/learned event; event participants/causes/consequences/facts/state-change entity; scene events/threads/promises/motifs/viewpoint; thread opened/last-advanced/dependencies; promise created/payoffs; motif recurrence scene; world-rule evidence facts; decision supersedes; provisional source; cut source. Every subcase requires one error containing the owner kind, owner ID, exact field, and target.

## Review fix round 1/5 mapping

| Important finding | Contract added |
|---|---|
| Reference coverage sampled only a few families and could pass with global-only existence checks | Added `test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field` with 48 table-driven cases and full owner/field/target assertions |
| Transition acceptance did not prove storage-order independence or non-null first `from` | Round 1 added unique-sequence storage reordering and non-null-first acceptance; equal-sequence ID tie-breaking remained unproven until round 2 |
| Determinism checked phase order but not within-phase keys | Round 1 proved schema-path and duplicate-ID sorting, but its four composite ordering tests did not discriminate every tuple component; those overclaims are superseded by round 2 |
| Report tests allowed empty lists to satisfy sorting and did not check incomplete resume | Pinned exact nonempty lists and added `test_build_report_marks_structurally_incomplete_resume` |

Fixtures already contained all data needed for these tests and were not changed.

## Review fix round 2/5 residual

Round 2 established each semantic tuple and the discriminating transition `(sequence, id)` tie-break. A fresh review found correlated identifiers in the reference owner-kind, chronology sequence, and fact-use context-kind setups. Claims that those three cases fully excluded lower-key substitute sorting are superseded by round 3. The transition entity/field/sequence tuple, schema path, duplicate ID, phase order, and malformed-node cases remain discriminating.

## Review fix round 3/5 opposing-pair mapping

| Required precedence | Deliberately opposing pair |
|---|---|
| Reference owner kind | Character `zulu-owner` must sort before event `alpha-owner`; owner-ID-only sorting produces the opposite result. |
| Reference owner ID | Earlier event owner `alpha-owner` has later participant target `zulu-target`; later owner `omega-owner` has earlier target `alpha-target`; target-only sorting reverses owner order. |
| Reference field (round-3 residual) | Storage order opposed field order, but target lexicography did not independently oppose field precedence; this claim is superseded by round 4. |
| Reference target tie | `alpha-owner.fact_ids` stores later targets before `alpha-tie-target`, but target ordering requires alpha first. |
| Chronology sequence | Sequence-5 `zulu-time` must precede sequence-6 `alpha-time`; event-ID-only sorting reverses them. |
| Chronology event-ID tie | Equal-sequence `zeta-tie` is stored before `alpha-tie`, but ID tie-breaking requires alpha first. |
| Fact-use context kind | Character `zulu-context` must precede event `alpha-context`; context-ID-only sorting and event-first top-level storage both oppose the required kind order. |
| Fact-use context ID | Earlier `alpha-context` carries later `fact-005`, while later `omega-context` carries earlier `fact-002`; fact-only sorting reverses context order. |
| Fact-use fact-ID tie | `alpha-context` stores `fact-005` before `fact-002`, but fact ordering requires 002 first. |

The exact adversarial tests are `test_reference_errors_sort_by_owner_kind_id_field_and_target`, `test_chronology_errors_sort_by_sequence_and_event_id_with_ties`, and `test_fact_use_errors_sort_by_context_kind_id_and_fact_id`. Their synthetic IDs begin with ordering words rather than owner/context kind prefixes. The round-2 `test_transition_errors_sort_by_entity_id_field_and_sequence` and `test_transition_tie_breaks_equal_sequence_by_event_id` remain unchanged and discriminating.

## Review fix round 4/5 independent reference-field mapping

| Required precedence | Deliberately opposing pair |
|---|---|
| Reference field | For the same event owner `alpha-owner`, `fact_ids` target `zulu-field-target` must precede `participant_ids` target `alpha-field-target`; target-only sorting produces the opposite result. |
| Reference target tie | Separately within `alpha-owner.fact_ids`, reversed storage places `zulu-tie-target` before `alpha-tie-target`, while target ordering requires alpha before zulu. |

The reference owner-kind and owner-ID conflicts remain unchanged. Chronology, fact-use, transition, matrix, report, fixtures, and template were not changed in round 4.

## Exact natural RED

Pre-command validator existence: `ABSENT`.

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
RED classification: accepted natural missing-file/module failure.  
Post-command validator existence: `ABSENT`.

## Encoding, schema, privacy, and deterministic checks

- All four artifacts decode as strict UTF-8, have no UTF-8 BOM, use LF only, and end in exactly one LF.
- The template and fixtures parse as JSON and byte-match deterministic `json.dumps(..., ensure_ascii=False, indent=2) + "\n"` output.
- Ordered top-level keys and all exact entity/nested field inventories match the contract.
- Valid-fixture semantic audit passed: global IDs (including external IDs) are nonempty and unique; source namespaces and references resolve; sequences are unique integers; date intervals and causes are ordered; declared transition chains are consistent by `(entity_id, field)`; canonical events use canonical facts; closed/paid/recurrence rules are valid; resume references resolve.
- Python AST parse passed with 47 test methods and 48 reference-matrix subcases.
- Scoped privacy/content scan found no private/user paths, emails, admired-work titles, placeholders, user-reference prose, literal external absolute paths, or nonsynthetic fixture content. Absolute local paths in this report occur only in verbatim internal command output required by the brief.

## Official validators

```text
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/long-story-architect
Skill is valid!
Exit code: 0
```

```text
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py outputs/writing-studio-plugin
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
Exit code: 0
```

## Preservation and runtime caches

Post-task comparison against the immediate pre-task inventory:

- Prior canonical preservation: `31/31 MATCH` by path and SHA-256.
- Current canonical count: 35.
- Only canonical additions: the four scoped production/test artifacts listed above.
- No prior canonical path was modified or removed.
- Fix-round full inventory: `35/35 MATCH`; relative to the prior Task 2 handoff, only `outputs/writing-studio-plugin/tests/test_validate_project_state.py` changed and the remaining `34/34` canonical hashes stayed exact.
- Prior runtime cache `outputs/writing-studio-plugin/skills/writing-voice/scripts/__pycache__/voice_metrics.cpython-314.pyc` remains hash `1a6cf5fe93f175406075891f740a505feedd9d8e4a174a19e3b0c33606d3008d`.
- Prior runtime cache `outputs/writing-studio-plugin/tests/__pycache__/test_voice_metrics.cpython-314.pyc` remains hash `ec37e45b5f1ddd2f3948ca817983f3e0c1d72407c9f3f81fd8420d1c97a7bfd9`.
- Final fix-round-4 natural RED refreshed noncanonical runtime cache `outputs/writing-studio-plugin/tests/__pycache__/test_validate_project_state.cpython-314.pyc` to observed hash `e96fdb8cd2d1211aa349005398d5f43e3feebe5fff8f03bad4fb747b424195cf`.
- Runtime-cache cleanup is deferred to Phase 6 as required.

## Final production/test hashes

Fix-round prior/new comparison:

```text
ROUND4    15b4f5a62d040e31757516d0fc37326cc55c14de8b0be565b780ff5eb8519e66 -> aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
ROUND3    0f02eb09154a872e943bf6a5279f673468459434c6dd3222a209e065b5053644 -> 15b4f5a62d040e31757516d0fc37326cc55c14de8b0be565b780ff5eb8519e66  outputs/writing-studio-plugin/tests/test_validate_project_state.py
ROUND2    d357c23df67ab241bb679813f5755524a0914ab984753f70e3b557eda166f653 -> 0f02eb09154a872e943bf6a5279f673468459434c6dd3222a209e065b5053644  outputs/writing-studio-plugin/tests/test_validate_project_state.py
UNCHANGED 07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d -> 07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d  outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json
CHANGED   c31ad48128db42fd01711bc5d72ed5d18aa4ec8b73041f3b02ffcffed949fad3 -> aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
UNCHANGED beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9 -> beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9  outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json
UNCHANGED b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd -> b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd  outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json
```

Current hashes:

```text
07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d  outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json
aaef159e5b809320d15ecfc888cfcda09d7dbb02575a30d5b3716e99768b3431  outputs/writing-studio-plugin/tests/test_validate_project_state.py
beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9  outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json
b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd  outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json
```

## Self-review, ownership, and ambiguity

- The implementation stops at the Task 2 deterministic contract. It does not create `validate_project_state.py`, prose references, longitudinal fixtures, workflow files, or downstream Task 3–7 assets.
- Task 3 owns `StateInputError`, input loading, schema/container/enum/ID checks, duplicate collection/global IDs, allowed/unknown/self sources, and general reference checks.
- Task 4 owns chronology, equal-date semantics, transition chains, fact-use rules, closed-thread/paid-promise/motif/rejected-decision checks, deterministic report generation, and CLI exits/output.
- Per the state-contract authority, provisional-use and impossible-transition tests remain expected RED after Task 3 until Task 4. The chronology/status/report/CLI tests are likewise Task 4-owned.
- `VALIDATOR.build_report` is looked up only inside its Task 4 test, so Task 3's module can load and expose its intended partial-GREEN behavior before that symbol exists.
- The current natural missing-module RED masks all 47 behavior tests as intended. Later tasks must make their owned tests green without weakening the downstream RED tests.
- No schema/design deviation was needed. Ambiguity: none beyond the intentional Task 3/4 partial-GREEN boundary already resolved by the pinned research contract.
