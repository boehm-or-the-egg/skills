# Phase 3 Task 3 — deterministic voice metrics and privacy-safe profile

Implement only Task 3 from `outputs/implementation-plans/03-writing-voice.md` after Phase 3 Task 2 is review-clean. Work test-first and preserve every reviewed Task 1/2 behavior.

## Files in scope

- Modify `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- Modify `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- Create `work/checkpoints/14-voice-profile.md`
- Create/update your report at `work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md`

Do not edit `SKILL.md`, `agents/openai.yaml`, parent-package files, references, assets, other specialist folders, or Phase 2/Task 2 reports and checkpoints.

## Required public behavior

Add:

```python
def analyze_text(text: str) -> dict[str, object]: ...

def build_profile(
    documents: list[CorpusDocument],
    holdout_ids: set[str],
    *,
    manifest_path: Path | None = None,
) -> dict[str, object]: ...

def write_profile(profile: dict, output: Path) -> None: ...
```

The approved two-argument `build_profile(documents, holdout_ids)` call remains valid. The compatibility-preserving optional keyword resolves an otherwise impossible provenance requirement: when supplied, hash the normalized absolute manifest path and store only that hash; when omitted, store `null` plus an explicit `unavailable` status. Task 4’s CLI will supply the manifest path. Never serialize the manifest path itself.

## Test-first contract

Add behavior-bearing tests before production. At minimum include the approved tests verbatim in effect:

```python
metrics = analyze_text("I wait. I wait; then I leave.\n\nDo you follow?")
self.assertEqual(metrics["token_count"], 10)
self.assertIn("sentence_length", metrics["distributions"])
self.assertIn("semicolon_per_1000_tokens", metrics["rates"])
self.assertIn("question_per_100_sentences", metrics["rates"])

profile = build_profile(self.documents, {"doc-4"})
self.assertEqual(profile["holdout"]["document_ids"], ["doc-4"])
self.assertNotIn("doc-4", profile["training"]["document_ids"])

serialized = json.dumps(profile)
self.assertNotIn("unique secret sentence", serialized)
self.assertIn("sha256", serialized)
```

Also protect:

- exact metric schema and zero-safe empty text;
- linear-interpolation percentiles and population standard deviation;
- MATTR window `min(50, token_count)` and deterministic output;
- reduced tokenizer coverage below 60% supported non-whitespace characters and full coverage at/above the threshold;
- holdout text/metrics never entering training aggregation;
- time-stratum data sufficient for the later drift report: `training["date_strata"]` contains training documents only, and a holdout date/content change cannot enter it;
- content SHA-256 values are correct but source prose and source/manifest path strings are absent from serialized profiles;
- supplied manifest-path hash versus omitted-path `unavailable` state;
- unknown holdout IDs, duplicate document IDs, no holdout, and no remaining training documents raise `ValueError`;
- `write_profile` emits sorted, indented UTF-8 JSON with one final newline and round-trips exactly.

Run the new tests before adding production. Record the natural RED with the expected missing-function/import failure. Do not manufacture or mutate evidence for this task.

## `analyze_text` rules

Use only the Python standard library. Tokenize Latin words with optional internal straight/curly apostrophes as one word (`latin-word-v1`); case-fold for lexical counts. Sentence terminators are `.`, `?`, and `!`; a token-bearing unterminated fragment is a sentence. Paragraphs are nonempty blocks separated by one or more blank lines.

Return exactly these top-level keys:

```json
{
  "coverage": {"tokenizer": "latin-word-v1", "reduced": false, "reason": null},
  "token_count": 0,
  "sentence_count": 0,
  "paragraph_count": 0,
  "distributions": {
    "sentence_length": {"mean": 0, "median": 0, "p10": 0, "p90": 0, "stdev": 0},
    "paragraph_length": {"mean": 0, "median": 0, "p10": 0, "p90": 0, "stdev": 0},
    "word_length": {"mean": 0, "median": 0, "p10": 0, "p90": 0, "stdev": 0}
  },
  "rates": {
    "comma_per_1000_tokens": 0,
    "semicolon_per_1000_tokens": 0,
    "colon_per_1000_tokens": 0,
    "dash_per_1000_tokens": 0,
    "ellipsis_per_1000_tokens": 0,
    "question_per_100_sentences": 0,
    "exclamation_per_100_sentences": 0,
    "contraction_per_1000_tokens": 0,
    "first_person_per_1000_tokens": 0
  },
  "diversity": {"mattr_window": 50, "mattr": 0},
  "function_words_per_1000": {},
  "sentence_starters_per_100": {}
}
```

For a zero-token input, counts and all numeric metrics are zero; `mattr_window` is zero. Otherwise its window is `min(50, token_count)`. Use linear interpolation for p10/p90 and population standard deviation (`0` for fewer than two observations). Round nonintegral measurements consistently to six decimal places; keep counts integral.

Count hyphen, en dash, and em dash for the dash rate; count both `...` and `…` as ellipses. First person includes `i, me, my, mine, myself, we, us, our, ours, ourselves`. Define a documented fixed English function-word set in the module; return observed members only, sorted by key. Sentence starters are first normalized tokens and are sorted by key.

Coverage denominator is all non-whitespace characters. Supported characters are Latin letters, digits, word apostrophes, the punctuation the analyzer measures, sentence punctuation, common paired quotes/brackets/parentheses, slash/backslash, and underscore. Set `reduced=true` with a concise reason naming the sub-60% threshold when supported/total is below `0.60`; for empty non-whitespace input, use `false/null`. This is a coverage warning, not language or identity detection.

## Profile schema and separation

Read each authorized `CorpusDocument.path` as UTF-8 only inside `build_profile`. Reject unreadable/non-files; do not silently skip them. Hash the exact UTF-8 bytes with SHA-256.

Return a JSON-serializable profile with these exact top-level keys:

```text
schema_version, created_at, provenance, corpus, training, holdout,
exclusions, coverage, confidence
```

Required shape:

- `schema_version`: exactly `"1.0"`.
- `created_at`: timezone-aware UTC ISO-8601 timestamp ending in `Z`.
- `provenance`: `manifest_path_sha256`, `manifest_path_hash_status` (`present` or `unavailable`), and `documents`; `documents` maps each sorted document ID to `content_sha256` only. Never store paths.
- `corpus`: training-derived `tier`, total training word count, training document count, and sorted count maps for `topic`, `register`, `date`, and `context` strata. The tier uses the reviewed `corpus_tier` heuristic and training documents only.
- `training`: sorted `document_ids`, aggregate `metrics` from training text only, `metric_ranges` computed across per-training-document numeric metric leaves, and `date_strata`. Key `date_strata` by sorted nonempty training date strings; each value contains sorted training-only `document_ids`, aggregate `metrics`, and `metric_ranges`. This derived, privacy-safe structure is what Task 4 will use for temporal drift without reopening source prose.
- `holdout`: sorted `document_ids`, aggregate validation `metrics`, and separate `metric_ranges`. Holdout-derived values must never contribute to `corpus`, `training`, or `confidence`.
- `exclusions`: the holdout IDs and reason `reserved-for-validation`; no invented exclusions.
- `coverage`: training tokenizer name, reduced flag, and a deterministic list of reduced-coverage training document IDs.
- `confidence`: `level` (`low`, `medium`, or `high`), `heuristic: true`, and a list of plain-language `basis` strings. Base this only on the training tier and training coverage: provisional=low; register-specific=medium; reusable/fiction-rich=high; reduce one level when any training document has reduced coverage.

For `metric_ranges`, recursively flatten numeric leaves under each document’s `distributions`, `rates`, and `diversity` using dotted keys such as `rates.semicolon_per_1000_tokens`. Each entry stores `min`, `max`, `mean`, `p10`, `p90`, and `stdev` using the same numeric rules. Do not include document IDs, source paths, text, excerpts, tokens, sentence strings, inferred names, demographic traits, or psychological traits.

The holdout section is a validation artifact, not part of the training baseline. The training aggregate must remain byte-for-byte identical (apart from `created_at`, which is outside it) when only holdout text changes; add a test that proves this.

## Output and evidence

`write_profile` writes `json.dumps(profile, indent=2, sort_keys=True, ensure_ascii=False) + "\n"` to the requested path in UTF-8. It may create the immediate parent directory when absent.

After GREEN, create `work/checkpoints/14-voice-profile.md` containing:

- the natural RED command/output and failure reason;
- the final full-module GREEN command/output and count;
- an inspected synthetic profile summary showing schema version, split IDs, hash fields, ranges, coverage, confidence, and proof that `unique secret sentence` and absolute source/manifest paths are absent;
- a short privacy-boundary statement and exact files changed.

Your report must include files changed, interface delivered, schema decisions, mutation/value map for each new test, RED/GREEN evidence, self-review, and concerns. Do not claim scientific identity verification or universal/permanent voice replication.

## Completion command

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Return status, files changed, test count/result, report path, and any concerns. Do not commit, install, or dispatch other agents.
