# Checkpoint 15 — Writing Voice comparison, overlap, drift, and CLI

## Scope

Phase 3 Task 4 changed only the approved production module and its unit test module, then added this checkpoint and the Task 4 report. The implementation uses only the Python standard library. It does not persist source prose, candidate prose, source paths, or manifest paths.

## TDD evidence

Task 3 began GREEN:

```text
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
Ran 57 tests in 0.655s
OK
```

After all Task 4 behavior tests were added and before production changed, the natural RED was:

```text
AttributeError: module 'voice_metrics' has no attribute 'compare_candidate'
Exit code: 1
```

The first implementation made the full Task 4 set GREEN at 76 tests. A self-review then added two malformed-profile mutation cases before their fixes. Their focused RED was:

```text
Ran 2 tests in 0.007s
FAILED (failures=1, errors=1)

- non-finite training mean: ValueError was not raised
- mixed integer/string date keys: TypeError leaked from sorted(date_strata)
```

The minimal finite-number and string-date-key validation fix produced:

```text
Ran 2 tests in 0.006s
OK
```

The full post-hardening run was:

```text
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
Ran 76 tests in 0.721s
OK
```

The 57 reviewed Task 1–3 tests remain present and passing; Task 4 adds 19 behavior-bearing test methods plus focused malformed-data subcases.

## External CLI smoke evidence

The smoke corpus was synthetic and isolated under `C:\tmp\voice-task4-smoke`. Each successful command ran the production script as a process.

### Profile

```powershell
python outputs\writing-studio-plugin\skills\writing-voice\scripts\voice_metrics.py profile --manifest C:\tmp\voice-task4-smoke\corpus-manifest.csv --output C:\tmp\voice-task4-smoke\voice-profile.json --report C:\tmp\voice-task4-smoke\voice-profile.md --holdout-fraction 0.25 --seed 17
```

Result: exit `0`. The JSON parsed with schema `1.0`, tier `provisional`, three training documents, and one holdout document. The Markdown contained only schema, SHA-256 hashes, corpus/split counts, tier, tokenizer coverage, and confidence.

### Compare

```powershell
python outputs\writing-studio-plugin\skills\writing-voice\scripts\voice_metrics.py compare --profile C:\tmp\voice-task4-smoke\voice-profile.json --input C:\tmp\voice-task4-smoke\candidate.txt --output C:\tmp\voice-task4-smoke\comparison.json
```

Result: exit `0`. The JSON parsed with schema `1.0` and 26 evaluated features. It contained metric values, ranges, fit summaries, deviations, coverage, and non-identity reminders, but no candidate prose.

### Drift

```powershell
python outputs\writing-studio-plugin\skills\writing-voice\scripts\voice_metrics.py drift --profile C:\tmp\voice-task4-smoke\voice-profile.json --output C:\tmp\voice-task4-smoke\drift.json
```

Result: exit `0`. The JSON parsed with `status="descriptive-only"` and three persisted training date strata. No corpus source was reopened.

### Expected input failures

Malformed profile JSON and a missing candidate input each returned exit `2` and exactly one concise `error: ...` line. The malformed JSON message contained only the parser location; the missing-input message identified the unavailable file and did not include corpus or candidate contents. Unit tests also cover invalid manifest/profile structures, standard argparse exit `2`, and propagation of an injected unexpected `RuntimeError`.

## Persistence privacy inspection

Four persisted outputs were scanned:

- `voice-profile.json`
- `voice-profile.md`
- `comparison.json`
- `drift.json`

The scan checked the synthetic corpus secret, the synthetic candidate secret, the absolute source path, the absolute manifest path, and both paths in JSON-escaped form.

```text
Privacy scan: 0 matches across 4 persisted outputs and 6 secret/path patterns
```

Phrase-overlap tests independently prove that findings contain only source/candidate token positions, token counts, and a SHA-256 digest—not the matched phrase.

## Exact workspace files changed

- `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- `work/checkpoints/15-voice-cli.md`
- `work/sdd/00-writing-studio-plan-index/phase-03-task-04-report.md`

## Interpretation boundary

Comparison and drift are deterministic descriptive measurements. They do not establish semantic equivalence, naturalness, authorship, identity, personality, psychological change, or a universal/permanent voice. Human reading and content/fact comparison remain separate requirements.

## Review fix round 1/5 — 2026-08-08

Independent review identified mixed-key exception leaks, incomplete genuine-range validation, non-finite derived arithmetic, and permissive JSON serialization. Six new behavior-bearing methods were added before production changes; the total is now 82 tests. The earlier 76-test entries above remain the historical initial-implementation evidence.

### Focused RED

```text
Ran 6 tests in 0.019s
FAILED (failures=8, errors=2)
```

Exact observed mutations:

- mixed string/integer training feature keys leaked `TypeError` during sorting;
- mixed string/integer nested drift metric keys leaked `TypeError` during flattening;
- `p10 < min`, `p90 > max`, `mean < min`, and `mean > max` were accepted;
- a finite tiny standard deviation allowed a non-finite derived z-score;
- finite drift endpoints allowed non-finite absolute and relative deltas;
- `write_profile({"x": inf})` emitted non-standard JSON rather than raising `ValueError`.

The same range-invariant test also explicitly covers boolean values, negative standard deviation, ordinary inverted `min`/`max`, and ordinary inverted `p10`/`p90`; those four cases already passed during RED and remained protected.

### Minimal fix and focused GREEN

Mapping keys are now validated before sorting, recursive metric flattening rejects non-string/empty keys, range validation enforces `min <= p10 <= p90 <= max` and `min <= mean <= max`, derived numeric results pass through a finite guard, and JSON serialization uses `allow_nan=False`.

```text
Ran 6 tests in 0.016s
OK
```

### Full GREEN and compile

```text
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
Ran 82 tests in 0.743s
OK

python -m py_compile outputs\writing-studio-plugin\skills\writing-voice\scripts\voice_metrics.py outputs\writing-studio-plugin\tests\test_voice_metrics.py
Exit code: 0
```

### Refreshed external CLI evidence

The `profile`, `compare`, and `drift` commands were rerun against a new isolated synthetic corpus. All three exited `0`. Readback again showed profile schema `1.0`, provisional tier, training/holdout split `3/1`, 26 comparison features, and descriptive-only drift over three persisted dates.

Malformed JSON, missing candidate input, and a finite-input derived z-score overflow each exited `2` with one concise `error: ...` line. The overflow message was:

```text
error: numeric result must be finite
```

The refreshed persistence scan found zero matches across the four JSON/Markdown outputs for the synthetic corpus secret, candidate secret, raw source/manifest paths, and their JSON-escaped forms. The isolated smoke directory was removed after evidence capture.

### Exact tested mutation map

| Behavior | Explicit mutations exercised |
|---|---|
| Mapping validation | Mixed integer/string feature keys; mixed integer/string nested drift metric keys |
| Range value types | Boolean range value; non-finite range mean |
| Range ordering | `min > max`; `p10 > p90`; `p10 < min`; `p90 > max` |
| Range center/spread | `mean < min`; `mean > max`; negative standard deviation; zero standard deviation |
| Derived arithmetic | Infinite z-score; infinite absolute delta; infinite relative delta |
| JSON compliance | Direct `Infinity` value passed to `write_profile` |

No stdev-feasibility inference beyond non-negativity is claimed or implemented.
