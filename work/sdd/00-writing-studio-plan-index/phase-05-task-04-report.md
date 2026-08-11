# Phase 5 Task 4 Report — complete state validator and CLI

Date: 2026-08-09  
Scope: Phase 5 Task 4 only

## Outcome

Completed the standard-library project-state validator with chronology, declared transition chains, fact-use/status rules, deterministic summary reporting, and an executable CLI. The updated state-validator module is 52/52 GREEN, and the combined voice-metrics/state-validator regression is 134/134 GREEN.

Production remains a structural continuity validator. It does not judge narrative quality or plausibility, infer author permission, invent canon, silently promote provisional/rejected material, or echo manuscript prose and state-change values into reports.

## Authority gate

The Task 4 brief matched SHA-256 `19f8517c6d8c5d5e6a14c30206fa44a1271c8ebcf642e9dcf9cc510f3375387e`. Every immutable internal authority matched before it was read or edited:

```text
3fd2290ee075c456cfbb106067c4fd4ce0685f8554e6029ed439f5479993f415  outputs/implementation-plans/05-long-story-architect.md
e0866a33b6595737546f5b96676ae022ed85c7d43ec86edbfa684907932bff97  outputs/writing-studio-design.md
6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178  work/research/phase-05-state-contract.md
5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6  pre-edit validator
ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4  pre-edit 50-test contract
07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d  project-state template
beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9  valid fixture
b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd  invalid fixture
97573ade4637f1f4402edede59a5a0248d757b9e5bd593a1aeb73413d0eb191c  final Task 3 report
0e4cc9d760ee1ac9a995806c1dbacedb294ce7dc383ef1bd7e6276cbff1d2175  final Task 3 no-findings re-review
```

The complete plan Task 4 section, cited design Sections 7.9/8/9.2, research, current validator, all 50 tests, template, fixtures, Task 3 report, and final re-review were read before production changes.

## Inherited TDD boundary

Pre-edit hashes were rechecked immediately before the RED runs. The exact full command was:

```powershell
python -B -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

Result:

```text
Ran 50 tests in 0.232s
FAILED (failures=14, errors=7)
EXIT_CODE=1
```

This is exactly 29 pass / 14 fail / 7 error. The 14 failures and seven errors matched the Task 3 ownership map: chronology, transitions, fact-use/status, report, and CLI only.

The exact preserved 12-test Task 4 runner from the Task 3 report produced:

```text
Ran 12 tests in 0.146s
FAILED (failures=6, errors=6)
EXIT_CODE=1
```

No placeholder method was added. This authenticated inherited behavior-bearing RED was the production TDD boundary.

## Incremental implementation

### Chronology

Implemented strict ISO `YYYY-MM-DD` validation, interval direction, unique integer/non-boolean sequence checks, deterministic `(sequence, id)` order, cause/consequence direction, equal-date simultaneity, and a deterministic after-valid sentinel for chronology errors on malformed sequence values. Unknown/ambiguous references and malformed IDs remain owned by earlier phases and are skipped safely.

Chronology focus after the first slice: 6/6 GREEN. Full suite moved from 29 pass / 21 nonpass to 34 pass / 16 nonpass without a Task 3 regression.

### Declared transition chains

Implemented independent `(entity_id, field)` chains over events sorted by `(sequence, id)`. The first declared `from` may be null or non-null; later `from` must equal the previous declared `to`. No character-current-state bootstrap exists, and equal-sequence events use ID as the application tie-break.

Transition focus: 6/6 GREEN.

### Fact-use and status

Implemented:

- canonical-only event fact use;
- allowed character knowledge with `intentionally-unknown` never `known`;
- rejected decisions barred as canonical fact sources;
- reference-valid closure scenes for closed threads;
- at least one reference-valid payoff scene for paid promises;
- nonempty motif recurrence meanings.

Fact-use/status focus: 8/8 GREEN.

### Report and CLI

Implemented the exact nine-key report order, fixed collection counts, four sorted summary lists, structural `resume_complete`, and `valid` iff errors are empty.

The CLI loads only through `load_state`, builds one report, and atomically writes deterministic JSON with `ensure_ascii=False`, `allow_nan=False`, indentation, UTF-8/no BOM, LF-only bytes, and exactly one final LF. Valid/invalid states exit `0`/`1` with a report. Input, argument, output, and strict UTF-8 serialization failures exit `2` through concise `error:` stderr with no traceback. Temporary atomic-write files are cleaned on failure.

Report/CLI focus: 5/5 GREEN. The first complete existing module run was 50/50 GREEN.

## Required test-module changes

### Phase-selector defect

Once all six phases existed, `test_errors_follow_phase_order` was the only failure. Its generic last selector searched for the first `provisional`. The invalid fixture deliberately contains a malformed `provisional_ideas` node, so the first match was the legitimate schema error at index 1:

```text
0: $.project.planning_mode: invalid enum value 'improvised'
1: $.provisional_ideas[0]: expected object
6: duplicate id fact-001
7: event event-001 participant_ids references unknown character character-missing
10: event event-001 sequence 1: duplicate sequence 1
12: transition character-001.trust at event event-002 sequence 1 does not continue the previous declared value
14: event event-001 fact fact-002 uses provisional fact as canon
```

The old selector therefore generated `[0, 6, 7, 10, 12, 1]`, contradicting both the intended target and the required schema-first order. Production could not satisfy the selector without suppressing the legitimate schema error or violating phase composition.

The test changed only its last selector to require `event`, `event-001`, `fact-002`, and `provisional`. An in-memory mutation that moved fact-use before transitions made the corrected test fail with `[0, 6, 7, 10, 13, 12]`, proving the correction still detects a phase-order regression.

### Permanent brief-gap regressions

Self-review found two required mutations not locked by the original 50 tests. Each had a natural one-off RED before its production fix, then received a permanent behavior regression under root direction.

1. **Malformed-sequence sentinel.** Before the fix, an event with an unorderable list sequence and an inverted date interval was silently omitted from `validate_timeline`; only the well-formed event error remained. The permanent test now repeats the call, proves byte-stable error lists, proves no mixed-type crash, and proves the well-formed sequence error sorts before the malformed sentinel error.
2. **Strict report UTF-8 serialization.** Before the fix, an escaped unpaired surrogate in a structurally parseable state raised `UnicodeEncodeError` outside the CLI boundary. The permanent subprocess test reaches report serialization and requires exit `2`, empty stdout, path-specific `error:` stderr, no traceback, and no report file.

Test hashes:

```text
ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4  inherited 50-test contract
30ecd3eacedfc5399a44e26d1a33a13255b23539390f5bb403d72d6552ecd38a  selector-corrected, before permanent regressions
c8f7441b1762ac15bd8d11aa827127a2946f0c6de5aaf2725823428e89b94c0b  final pre-evidence 52-test module
```

No assertion was weakened to make production easier. The schema error, exact phase order, all earlier assertions, and Task 3 behavior remain intact.

## Verification

### Automated tests

```powershell
python -B -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

```text
Ran 52 tests in 0.419s
OK
EXIT_CODE=0
```

The exact preserved Task 4 focus is 12/12 GREEN, exit `0`.

```powershell
python -B -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py outputs/writing-studio-plugin/tests/test_validate_project_state.py -q
```

```text
Ran 134 tests in 1.156s
OK
EXIT_CODE=0
```

### Determinism and ordering

- Invalid fixture `validate_state`: 100/100 JSON-normalized results identical; 18 errors.
- Invalid fixture `build_report`: 100/100 JSON-normalized results identical.
- Schema, duplicate, reference, chronology, transition, fact-use, and phase-order adversarial tests: 7/7 GREEN.
- Phase-selector mutation: caught as an expected failing test.

### External CLI smokes

The validator was invoked as an external script against valid, invalid, malformed, and missing inputs. The temporary smoke directory was resolved under the system temp root and removed after evidence capture.

```text
VALID exit=0 valid=True capture_count=0 no_bom=True lf_only_one_final=True
VALID counts={facts:6,characters:2,events:4,scenes:3,threads:3,promises:3,motifs:1,world_rules:2,decisions:4,provisional_ideas:1,cut_archive:1}
VALID open_threads=thread-001,thread-002
VALID open_promises=promise-001,promise-002
VALID intentionally_unresolved=fact-003
VALID provisional_items=fact-002,provisional-idea-001
VALID resume_complete=True

INVALID exit=1 valid=False errors=18 capture_count=0 no_bom=True lf_only_one_final=True
MALFORMED exit=2 output_exists=False concise_error=True traceback=False
MISSING exit=2 output_exists=False concise_error=True traceback=False
```

### Integrity and official validators

- Validator/test syntax and import: pass.
- Public interfaces callable: pass.
- AST: 52 unique test methods.
- Imports: `argparse`, `datetime`, `json`, `os`, `pathlib`, `sys`, `tempfile`; standard library only.
- Validator/test encoding: strict UTF-8, no BOM, LF-only, exactly one final LF.
- Production privacy/content/placeholder scan: pass; no local absolute path, admired-title content, fixture prose, TODO/FIXME, or `NotImplemented`.
- Official skill validator: `Skill is valid!`, exit `0`.
- Official plugin validator: `Plugin validation passed`, exit `0`.

## Preservation and caches

Current canonical plugin inventory is 36 files. Exactly two canonical files are scoped and newer than the authenticated Task 4 brief:

```text
ee2cebf7ca0d72d9ebac04637e3bf4563e2ac863d19deaa8cc48b335e78e41af  skills/long-story-architect/scripts/validate_project_state.py
c8f7441b1762ac15bd8d11aa827127a2946f0c6de5aaf2725823428e89b94c0b  tests/test_validate_project_state.py
```

The remaining 34 unscoped canonical paths are preserved. Their sorted path/SHA-256 manifest digest is `1f38b5fdfb48f3441334691f499de665e4f60906cee187eb023b8be8cb204926`. The template and fixtures remain pinned. No skill prose/reference/YAML, plan/design/research, prior checkpoint/report/review, progress ledger, installation, marketplace, or runtime-cache path was edited.

Four runtime caches remain noncanonical and were not removed:

```text
b0d5d579752862175aa690d02619603e2ef463dc443773a8d62d6e9dee4a6240  skills/long-story-architect/scripts/__pycache__/validate_project_state.cpython-314.pyc
1a6cf5fe93f175406075891f740a505feedd9d8e4a174a19e3b0c33606d3008d  skills/writing-voice/scripts/__pycache__/voice_metrics.cpython-314.pyc
f94af301049ec2a8fa4f4fbaab44d7974124f1a6314b0de8042ca5fc3b0bb8e6  tests/__pycache__/test_validate_project_state.cpython-314.pyc
ec37e45b5f1ddd2f3948ca817983f3e0c1d72407c9f3f81fd8420d1c97a7bfd9  tests/__pycache__/test_voice_metrics.cpython-314.pyc
```

## Self-review and limitations

The implementation satisfies the pinned structural contract and preserves Task 3 behavior. The phase-selector defect and both genuine mutation gaps are documented rather than hidden. No further ambiguity remains.

Deliberate limitations:

- declarations are validated, not artistic truth or plausibility;
- genuine author acceptance remains a later workflow guarantee because schema 1.0 has no acceptance evidence;
- malformed earlier-phase nodes are skipped or sentinel-ordered, never interpreted as canon;
- the workspace is not a Git checkout, so no commit/branch action was available or performed;
- no subagents were dispatched by this Task 4 implementer.

Evidence-file hashes are supplied in the final handoff to avoid self-referential content.
