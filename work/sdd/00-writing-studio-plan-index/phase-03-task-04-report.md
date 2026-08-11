# Phase 3 Task 4 Report — comparison, overlap, temporal drift, and CLI

## Status

Implemented the approved Task 4 interfaces in `voice_metrics.py`, extended the existing voice test module test-first, and recorded external CLI/privacy evidence in checkpoint 15. No skill prose, YAML, references, assets, prior reports/checkpoints, or approved plans were edited.

## Public interfaces and schema choices

### `compare_candidate(profile, text)`

The comparison validates schema `1.0`, profile coverage, training ranges, and holdout ranges before analysis. Tested invalid cases—missing fields, non-mapping structures, mixed/non-string feature keys, boolean or non-finite values, negative standard deviation, inverted bounds, percentiles outside min/max, and means outside min/max—raise `ValueError` rather than leaking structural exceptions. More elaborate standard-deviation feasibility is intentionally not inferred.

Candidate leaves are flattened only from `distributions`, `rates`, and `diversity`, matching Task 3 dotted metric keys. The exact top-level result is:

```text
schema_version
candidate_coverage
features_evaluated
features_inside_training_p10_p90
features_inside_training_min_max
features_inside_holdout_p10_p90
features_inside_holdout_min_max
deviations
reminders
```

`features_evaluated` is integral. Each fit object stores integral `count`/`total` and a ratio rounded to six decimal places, with `0.0` for an empty denominator. Deviations are sorted by dotted feature name and store:

- candidate numeric value;
- nested training range;
- training p10–p90 and min–max booleans;
- a six-decimal z-score only when training standard deviation is nonzero;
- nested holdout range and matching booleans, or explicit `null` values when unavailable.

Stable reminders keep semantic-content review, human naturalness reading, and non-authorship/non-identity boundaries explicit. Reduced candidate tokenizer coverage adds a deterministic warning. No timestamp or input prose enters the result, so identical inputs serialize identically.

### `find_phrase_overlaps(source_texts, candidate, min_tokens=8)`

Overlap uses the existing Latin-word tokenizer, case-folding and whitespace-insensitive token positions. It finds deterministic maximal contiguous blocks with standard-library logic. Matches are deduplicated/contained-filtered and ordered by source index, candidate start, source start, then descending token count.

Each result contains exactly source/candidate token offsets, token count, and SHA-256 of normalized tokens joined with one ASCII space. Matched text is never returned. A documented `COMMON_PHRASES` tuple has three explicit eight-or-more-token entries. Only a full match exactly equal to a listed phrase is excluded; a longer distinctive match containing that phrase remains reportable. Invalid minima raise `ValueError`.

### `build_drift_report(profile)`

Drift reads only `profile["training"]["date_strata"]`. It never opens a corpus or consumes provenance paths. Usable nonempty strata must have nonempty document IDs, the three metric sections, finite numeric leaves, and nonempty string date keys.

With fewer than two usable strata, the exact result reports `insufficient-data`, available usable dates, a null comparison, and a plain limitation. Otherwise it reports `descriptive-only`, all usable sorted dates, earliest/latest endpoints, and sorted per-feature changes with absolute and relative deltas rounded to six decimals. A zero earlier value produces a null relative delta. The caution names topic/register/editing variation and rejects identity or psychological-change inference.

### `main(argv=None)` and subcommands

`argparse` provides the required `profile`, `compare`, and `drift` forms. `profile` loads and splits the manifest, passes `manifest_path` to `build_profile`, writes deterministic JSON, and writes a concise hash/count/tier/split/coverage/confidence Markdown summary. `compare` and `drift` read persisted JSON and write sorted, indented UTF-8 JSON with a final newline.

Only expected user/input failures are caught: `OSError`, `UnicodeError`, `JSONDecodeError`, `ManifestError`, and `ValueError`. They emit one `error: ...` line and return `2`. Standard argparse errors retain exit `2`; unexpected internal exception types propagate. The normal module guard raises `SystemExit(main())`.

## Test mutation-value map

| Protected behavior | Mutation caught by the test |
|---|---|
| Exact deterministic comparison schema | Adds/removes/reorders top-level fields or introduces timestamps |
| Separate training/holdout p10–p90 and min–max fits | Reuses one range or denominator for all four summaries |
| Standardized deviation | Computes a zero-variance z-score, uses the wrong mean/stdev, or accepts NaN |
| Missing holdout feature | Omits explicit null range/booleans or counts it in holdout totals |
| Coverage/reminders | Drops reduced-coverage, semantic, naturalness, or non-identity warnings |
| Profile validation | Missing structures, wrong schema, mixed integer/string keys, boolean values, NaN, negative standard deviation, `min > max`, `p10 > p90`, `p10 < min`, `p90 > max`, or mean outside min/max |
| Derived numeric finiteness | Infinite comparison z-score, infinite drift absolute delta, or infinite drift relative delta |
| Standards-compliant JSON | Direct Infinity value passed to `write_profile` |
| Eight/seven-token boundary | Uses an off-by-one threshold |
| Normalization and privacy | Becomes case/whitespace-sensitive or returns matched/source prose |
| Common phrase exclusion | Fails to exclude an exact listed phrase or over-filters a longer distinctive block |
| Maximal overlap ordering/deduplication | Returns contained blocks, nondeterministic order, or duplicate spans |
| Persisted-only drift | Reopens a path placed in unrelated provenance data |
| Drift endpoints/deltas | Compares insertion order, mishandles zero relative delta, or emits unsorted changes |
| Insufficient drift data | Invents a trend from fewer than two usable strata |
| CLI success paths | Fails to write parseable profile/report/comparison/drift artifacts |
| Expected CLI failures | Returns the wrong code, emits multiline stderr, or swallows unexpected exceptions |
| Persistence privacy | Stores synthetic corpus/candidate secrets or raw/escaped source/manifest paths |

## RED and GREEN

Baseline: 57/57 reviewed Task 1–3 tests passed.

Natural Task 4 RED before production:

```text
AttributeError: module 'voice_metrics' has no attribute 'compare_candidate'
```

First full Task 4 GREEN: 76/76 tests passed. Self-review then introduced two focused failing malformed-data cases: accepted NaN and mixed date keys leaking `TypeError`. After minimal validation changes, the focused tests passed and the full suite returned to 76/76.

Latest pre-report full run:

```text
Ran 76 tests in 0.721s
OK
```

## CLI and privacy evidence

All three external subcommands returned `0`. Readback confirmed:

- profile schema `1.0`, provisional tier, training/holdout split `3/1`;
- comparison schema `1.0` with 26 evaluated features;
- descriptive-only drift over three persisted training dates.

Malformed JSON and missing candidate input returned `2` with one concise error line each. A scan of profile JSON/Markdown, comparison JSON, and drift JSON found zero occurrences of synthetic source/candidate secrets or raw/JSON-escaped source/manifest paths. Full commands and inspected summaries are in `work/checkpoints/15-voice-cli.md`.

## Self-review

- Confirmed only the four Task 4 workspace files are changed/created.
- Confirmed standard-library imports only.
- Confirmed Task 1–3 public behavior remains covered by the original 57 tests.
- Confirmed comparison has no timestamp and deviation keys are sorted.
- Confirmed overlap results never include matched text and common exclusions are exact-match only.
- Confirmed drift consumes persisted training date strata and ignores unrelated provenance paths.
- Confirmed CLI catches only the approved expected exception families and propagates an injected `RuntimeError`.
- Confirmed persisted JSON and Markdown contain no sampled source/candidate prose or source/manifest path strings.

## Concerns and limitations

- Metric comparisons cannot establish semantic equivalence or naturalness; both require separate content review and human reading.
- The common-phrase tuple is a small explicit engineering safeguard, not a complete boilerplate detector.
- Drift date ordering is deterministic lexical ordering and is most meaningful for consistently normalized date keys such as ISO dates.
- The overlap implementation favors deterministic, transparent standard-library logic over large-corpus indexing; very large corpora may require separate performance work.
- Nothing in this task determines authorship, identity, personality, psychological change, or a universal/permanent voice.

## Review fix round 1/5

Independent review found three Important issues and one Minor evidence overclaim. Six focused regression methods were added before production changes.

### Natural RED

```text
Ran 6 tests in 0.019s
FAILED (failures=8, errors=2)
```

The two errors were the requested mixed-key `TypeError` leaks. The eight failures were four genuine-range invariant gaps, non-finite z-score, non-finite absolute and relative drift deltas, and permissive Infinity serialization. Boolean, negative-stdev, ordinary min/max inversion, and ordinary p10/p90 inversion cases were present in the same focused run and already passed.

### Fix

- Validate feature and nested metric mapping keys before sorting.
- Enforce `min <= p10 <= p90 <= max` and `min <= mean <= max`.
- Reject non-finite rounded/derived numeric results with `ValueError`.
- Route z-score and relative-delta arithmetic through the finite guard.
- Serialize every JSON output with `allow_nan=False`.

### GREEN and refreshed evidence

```text
Focused: Ran 6 tests in 0.016s — OK
Full: Ran 82 tests in 0.743s — OK
Compile: voice_metrics.py and test_voice_metrics.py — exit 0
```

External `profile`, `compare`, and `drift` smokes each exited `0` and produced parseable outputs with the previously documented schemas and counts. Malformed JSON, missing input, and derived overflow each exited `2` with one concise error line. The refreshed four-output privacy scan again found zero synthetic-secret or raw/escaped source/manifest-path matches. The temporary smoke directory was removed afterward.

The exact tested mutation map and command-level evidence are appended to `work/checkpoints/15-voice-cli.md`. No untested stdev-feasibility guarantee is claimed.
