# Phase 5 Task 4 Brief — complete state validator and CLI

Date: 2026-08-09  
Task owner: fresh implementation agent  
Method: inherited behavior-bearing RED, TDD, deterministic verification, independent review

## Objective

Complete the standard-library project-state validator by implementing chronology, declared transition chains, fact-use/status rules, the deterministic summary report, and the command-line interface. Make the current 50-test state-validator module fully GREEN without weakening its review-clean Task 3 behavior.

This is structural continuity validation. It must not judge artistic plausibility, infer author approval, invent canon, or silently promote provisional/rejected material.

## Immutable authority

Verify every hash before reading or editing. Stop with `SNAPSHOT_MISMATCH` if any differs.

| Artifact | SHA-256 |
|---|---|
| `outputs/implementation-plans/05-long-story-architect.md` | `3fd2290ee075c456cfbb106067c4fd4ce0685f8554e6029ed439f5479993f415` |
| `outputs/writing-studio-design.md` | `e0866a33b6595737546f5b96676ae022ed85c7d43ec86edbfa684907932bff97` |
| `work/research/phase-05-state-contract.md` | `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` |
| Review-clean Task 3 validator | `5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6` |
| Review-clean 50-test contract | `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4` |
| Project-state template | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| Valid fixture | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| Invalid fixture | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| Final Task 3 report | `97573ade4637f1f4402edede59a5a0248d757b9e5bd593a1aeb73413d0eb191c` |
| Final Task 3 no-findings re-review | `0e4cc9d760ee1ac9a995806c1dbacedb294ce7dc383ef1bd7e6276cbff1d2175` |

Read the complete plan Task 4 section, design sections it cites, state-contract research, validator, all 50 tests, template, and both fixtures before changing production.

## Scope

Allowed production change:

- modify `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`

Existing behavior contract:

- `outputs/writing-studio-plugin/tests/test_validate_project_state.py`

Do not change the test module merely to make implementation easier. It may change only if a real required invariant is found to be mutation-survivable; add a failing behavior regression first, preserve existing assertions, and document the reason. Do not modify the template or fixtures.

Required evidence additions:

- `work/checkpoints/26-state-validator.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-04-report.md`

Do not edit skill prose/references, YAML, other tests, prior checkpoints/reports/reviews, review packages, plans/design/research, the progress ledger, installation state, marketplace state, or runtime caches. Root owns review packages and ledger updates.

## Required public interfaces

Preserve all Task 3 interfaces and add:

```python
def validate_timeline(state: dict) -> list[str]: ...
def validate_state_transitions(state: dict) -> list[str]: ...
def validate_fact_usage(state: dict) -> list[str]: ...
def build_report(state: dict) -> dict[str, object]: ...
```

The module must also be an executable CLI:

```powershell
python validate_project_state.py story-state.json --output validation-report.json
```

Exit `0` for a valid state and written report, `1` for a structurally parseable state with validation errors and written report, and `2` for input/output/argument failure with no report written. Input failures must be concise and path-specific on stderr, with no traceback.

## Inherited RED boundary

Before editing, rerun the exact full module and the exact 12-test Task 4 focus preserved in the Task 3 report.

Required pre-edit evidence:

- full 50: 29 pass, 14 failures, 7 errors;
- Task 4 focus: 6 failures, 6 errors;
- all nonpasses have the documented Task 4 ownership;
- validator/test hashes still match above.

This reviewed inherited RED satisfies the test-first boundary. Do not add placeholder methods that falsely turn missing behavior green.

## Chronology contract

Implement `validate_timeline` with later-phase safe skipping of malformed nodes.

- Every canonical event is in `events`; do not invent an event status.
- A valid sequence is an integer but not a boolean. Sequence values are globally unique.
- Deterministic event order is `(sequence, id)`; storage order is irrelevant.
- `starts_at` and `ends_at` are either null or strict ISO `YYYY-MM-DD` dates. When both are present, `starts_at <= ends_at`.
- A referenced cause may not occur later than the event it causes; consequence relations must not invert the same ordering rule.
- Equal non-null date intervals are allowed to express simultaneity when sequences remain unique.
- Sort chronology errors by `(sequence, event_id)` with a deterministic sentinel for malformed/noninteger sequence values; do not let mixed types raise.

## Declared transition contract

Implement `validate_state_transitions` as declared consistency only.

- Sort well-formed events by `(sequence, id)`, never storage order.
- Track each `(entity_id, field)` independently.
- The first declared transition may have any `from`, including null or a non-null preexisting value.
- For every later transition on the same entity/field, `from` must equal the previous declared `to`.
- Do not bootstrap from `character.current_state` and do not require the first `from` to be null.
- Interleaved fields/entities must not contaminate one another.
- Equal-sequence events still use event ID as the transition application tie-break. A duplicate-sequence chronology error may coexist without a false transition mismatch.
- Sort transition errors by `(entity_id, field, sequence, event_id)` and skip malformed nodes safely.

## Fact-use and status contract

Implement `validate_fact_usage` with deterministic `(context_kind, context_id, fact_id)` ordering.

- Every event is canonical; every `events[].fact_ids` target must have fact state `canonical`. Provisional, rejected, inferred, contradicted, and intentionally-unknown facts may be stored, but must not be used there as canon.
- Character knowledge may reference canonical, inferred, contradicted, or intentionally-unknown facts. An intentionally-unknown fact may not have knowledge status `known`.
- A canonical fact may not cite a rejected decision as its source.
- A closed thread requires a nonempty, reference-valid `last_advanced_scene_id` as its closure scene.
- A paid promise requires at least one reference-valid scene ID in `payoff_candidate_ids`.
- Every motif recurrence meaning must be a nonempty string.
- Do not pretend the schema proves genuine author acceptance; this validates declared structural state only.

## Phase composition and deterministic order

`validate_state` must concatenate exactly:

1. schema
2. duplicate IDs
3. typed references
4. chronology
5. transitions
6. fact-use/status

Return stable `{"errors": [...], "warnings": [...]}`. Later phases must never crash on malformed lists, nodes, IDs, sequence/date values, or nested values already reported by schema. Do not deduplicate away independently useful errors unless the contract explicitly requires it.

## Report contract

`build_report(state)` must return keys in this exact insertion order:

1. `valid`
2. `errors`
3. `warnings`
4. `counts`
5. `open_threads`
6. `open_promises`
7. `intentionally_unresolved`
8. `provisional_items`
9. `resume_complete`

For the valid fixture, `counts` must be exactly:

```json
{
  "facts": 6,
  "characters": 2,
  "events": 4,
  "scenes": 3,
  "threads": 3,
  "promises": 3,
  "motifs": 1,
  "world_rules": 2,
  "decisions": 4,
  "provisional_ideas": 1,
  "cut_archive": 1
}
```

The four summary lists must be sorted and, for the valid fixture, exactly:

- `open_threads`: `thread-001`, `thread-002` (all non-closed threads)
- `open_promises`: `promise-001`, `promise-002` (all non-paid promises)
- `intentionally_unresolved`: `fact-003`
- `provisional_items`: `fact-002`, `provisional-idea-001`

`resume_complete` is structural, not artistic: the resume object must be well-formed with every required field, `current_unit` must be a nonempty string, and the remaining required fields must be lists; empty lists do not by themselves imply artistic inadequacy. It must become false for the existing incomplete-resume mutation.

The report is valid iff `errors` is empty. Warnings remain deterministic and honest; do not fabricate warnings to fill the field.

## CLI and output bytes

- Load only through the strict `load_state` boundary.
- Build one report and write it for exits 0/1.
- Serialize standard JSON with `ensure_ascii=False`, `allow_nan=False`, deterministic indentation/order, UTF-8 without BOM, LF-only, and exactly one final LF. Use byte writing or another method that prevents Windows newline translation.
- Do not emit source text, manuscript prose, local absolute paths except the user-supplied input/output path needed in a concise error, or raw exception tracebacks.
- On malformed JSON or other input failure: exit 2, concise `error:` line on stderr, and no output file.
- Handle output-write failures as concise exit-2 errors without leaving a misleading successful report.

## Verification

At minimum:

1. Capture the inherited 50-test and 12-test RED before edits.
2. Implement in small chronology → transitions → fact-use → report/CLI GREEN steps.
3. Run the complete state-validator module and require all tests green.
4. Run `outputs/writing-studio-plugin/tests/test_voice_metrics.py` and the state-validator module together; current expected total is 132 tests if no new tests are added.
5. Run external CLI smokes for valid, invalid, malformed JSON, and missing input. Inspect exit codes, parseable output, exact report memberships/counts, stderr, and no output on exit 2.
6. Demonstrate each within-phase ordering with the existing adversarial tests and repeat invalid-fixture validation at least 100 times.
7. Run syntax/import, standard-library dependency, strict encoding/LF/final-LF, privacy/content, official skill validator, and official plugin validator checks.
8. Preserve every unscoped canonical plugin artifact by path/SHA-256. Track runtime caches separately and do not remove them.
9. Record exact commands/results, pre/post hashes, any test additions with natural RED, self-review, and limitations in checkpoint 26 and the Task 4 report.

## Handoff

Return changed paths and SHA-256 hashes; exact test totals; CLI exit evidence; validator results; preservation/cache totals; and any ambiguity or concern. Do not claim completion until fresh final verification is green.
