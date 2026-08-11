# Phase 3 Task 4 — comparison, overlap, temporal drift, and CLI

Implement only Task 4 from `outputs/implementation-plans/03-writing-voice.md`, after Task 3 is review-clean. Preserve all prior reviewed behavior and work test-first.

## Files in scope

- Modify `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- Modify `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- Create `work/checkpoints/15-voice-cli.md`
- Create/update `work/sdd/00-writing-studio-plan-index/phase-03-task-04-report.md`

Do not edit the skill prose, YAML, references/assets, other skills, prior reports/checkpoints, or approved plans.

## Public interfaces

Add:

```python
def compare_candidate(profile: dict, text: str) -> dict[str, object]: ...
def find_phrase_overlaps(
    source_texts: Iterable[str],
    candidate: str,
    min_tokens: int = 8,
) -> list[dict[str, object]]: ...
def build_drift_report(profile: dict) -> dict[str, object]: ...
def main(argv: list[str] | None = None) -> int: ...
```

Provide CLI subcommands with these exact successful forms:

```powershell
python voice_metrics.py profile --manifest corpus-manifest.csv --output voice-profile.json --report voice-profile.md --holdout-fraction 0.25 --seed 17
python voice_metrics.py compare --profile voice-profile.json --input candidate.txt --output comparison.json
python voice_metrics.py drift --profile voice-profile.json --output drift.json
```

## Test-first contract

Add new tests and run them before production. Record a natural missing-function/CLI RED. At minimum preserve the approved behaviors:

```python
overlaps = find_phrase_overlaps(
    ["one two three four five six seven eight nine"],
    "zero one two three four five six seven eight end",
)
self.assertEqual(overlaps[0]["token_count"], 8)

self.assertEqual(
    find_phrase_overlaps(
        ["one two three four five six seven"],
        "one two three four five six seven",
    ),
    [],
)

report = compare_candidate(self.profile, "A synthetic candidate.")
self.assertIn("features_inside_training_p10_p90", report)
self.assertIn("deviations", report)
```

Also cover:

- deterministic comparison output and exact report schema;
- standardized deviation only when training standard deviation is nonzero;
- separate training p10–p90/min–max fit and holdout p10–p90/min–max fit;
- candidate reduced-coverage warning;
- semantic-content, naturalness, and non-identity reminders;
- malformed/missing profile structures raise `ValueError` rather than leaking `KeyError`;
- exact eight-token detection, seven-token rejection, deterministic maximal-block ordering, case/whitespace normalization, no matched phrase in output, common-phrase exclusion, and invalid `min_tokens`;
- date-strata drift uses persisted training-only `date_strata`, reports earliest-to-latest numeric changes deterministically, and returns a candid insufficient-data result for fewer than two usable strata;
- CLI `profile`, `compare`, and `drift` success paths return `0` and write parseable outputs;
- malformed JSON, missing input files, invalid manifest/profile data, and invalid arguments exit `2` with concise stderr; an injected unexpected internal exception is not swallowed;
- the profile Markdown report and all JSON outputs contain no source prose or source/manifest path strings.

## Candidate comparison

Use the reviewed `analyze_text`. Flatten candidate numeric leaves under `distributions`, `rates`, and `diversity` with the same dotted keys used by Task 3 `metric_ranges`. Validate the profile has schema `1.0`, training ranges, holdout ranges, and coverage before comparison.

Return exactly these top-level keys:

```text
schema_version, candidate_coverage, features_evaluated,
features_inside_training_p10_p90, features_inside_training_min_max,
features_inside_holdout_p10_p90, features_inside_holdout_min_max,
deviations, reminders
```

Each `features_inside_*` value is an object with integral `count`, integral `total`, and six-decimal `ratio` (zero when total is zero). `deviations` is a feature-keyed object sorted by dotted feature name; each value stores candidate value, the training range values, `inside_training_p10_p90`, `inside_training_min_max`, and `z_score`. Set `z_score` to `null` when training `stdev` is zero; otherwise `(candidate - mean) / stdev`, rounded to six decimals. Include matching holdout booleans/range values when that feature exists there, otherwise explicit `null`s.

`reminders` must contain stable strings for:

- semantic content still requiring separate comparison;
- naturalness requiring human reading rather than metric optimization;
- the report not determining authorship, identity, personality, or a universal/permanent voice.

No timestamp: identical inputs must serialize identically.

## Phrase overlap

Reuse the Latin word normalization rules from `analyze_text`; normalize case and whitespace. Require `min_tokens >= 1`. Detect maximal contiguous shared token blocks using deterministic standard-library logic. Do not return the matched phrase or any source prose.

Each match contains exactly:

```text
source_index, source_start_token, source_end_token,
candidate_start_token, candidate_end_token, token_count, sha256
```

Token ends are exclusive. `sha256` hashes normalized matched tokens joined with one ASCII space. Sort by source index, candidate start, source start, then descending token count; deduplicate identical/contained matches.

Define a module-level, documented `COMMON_PHRASES` tuple containing at least three explicit normalized phrases of eight or more tokens. Exclude a match whose full normalized token sequence is exactly on that list. Tests must use one actual list entry and prove that merely containing a shorter common expression does not erase a longer distinctive match.

## Temporal drift

Read only `profile["training"]["date_strata"]`; never reopen corpus files. Each usable sorted date stratum supplies aggregate metrics. Flatten the same numeric metric leaves and compare the earliest usable stratum with the latest.

Return exactly:

```text
schema_version, status, date_order, comparison, caution
```

- With fewer than two usable nonempty date strata: `status="insufficient-data"`, ordered available dates, `comparison=null`, and a plain limitation.
- Otherwise: `status="descriptive-only"`; `date_order` is all usable sorted date keys; `comparison` has `from_date`, `to_date`, and a feature-keyed sorted `changes` object. Each change stores `from`, `to`, `absolute_delta`, and `relative_delta`; relative delta is `null` when the earlier value is zero. Round to six decimals.
- `caution` states this is descriptive temporal variation, may reflect topic/register/editing changes, and is not evidence of identity or psychological change.

## CLI and errors

Use `argparse` and standard library only.

- `profile`: load manifest, split with requested fraction/seed, call `build_profile(..., manifest_path=manifest)`, write JSON, and write a concise Markdown summary containing hashes/counts/tier/split/coverage/confidence only—no prose, paths, or inferred traits.
- `compare`: parse profile JSON, read candidate UTF-8, compare, write sorted/indented UTF-8 JSON plus newline.
- `drift`: parse profile JSON, build drift report, write the same JSON format.

Catch expected user/input failures only (`OSError`, `UnicodeError`, `json.JSONDecodeError`, `ManifestError`, `ValueError`), print one `error: ...` line to stderr, and return `2`. Do not print corpus/candidate contents. Let unexpected exception types propagate. `argparse` retains its standard exit `2`. End with `raise SystemExit(main())` under the normal module guard.

## Evidence

After GREEN, create `work/checkpoints/15-voice-cli.md` with:

- natural RED;
- final full unit-test output/count;
- three successful CLI smoke commands and inspected output summaries;
- malformed JSON/input exit-2 smoke evidence;
- proof no synthetic secret phrase or source/manifest path occurs in persisted outputs;
- exact files changed and privacy/non-identity statement.

The report must include interface/schema choices, test mutation-value map, RED/GREEN, CLI evidence, self-review, and concerns. Do not claim scientific authorship detection, universal voice replication, or semantic equivalence.

## Completion command

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Return status, files changed, test count/result, report path, and concerns. Do not commit, install, or dispatch agents.
