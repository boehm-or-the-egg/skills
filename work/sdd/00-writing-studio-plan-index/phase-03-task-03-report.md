# Phase 3 Task 3 report — deterministic voice metrics and privacy-safe profile

## Status

DONE

Task 3 is implemented within its four-file scope. Tasks 1 and 2 remain behaviorally unchanged; all 23 reviewed Task 2 tests pass alongside 34 Task 3 tests after review fix round 3.

## Files changed

- Modified `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`.
- Modified `outputs/writing-studio-plugin/tests/test_voice_metrics.py`.
- Created `work/checkpoints/14-voice-profile.md`.
- Created `work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md`.

No skill prose, agent policy, reference, asset, package, other specialist, phase, or prior-task evidence file was changed.

## Public interface delivered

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

The approved two-argument `build_profile(documents, holdout_ids)` call remains valid. The implementation uses only the Python standard library.

## Schema and implementation decisions

- `analyze_text` emits the exact approved metric schema, including zero-safe distributions/rates, `latin-word-v1` coverage, MATTR, fixed-set function-word rates, and sorted sentence-starter rates.
- Latin tokens preserve internal straight and curly apostrophes. Percentiles use linear interpolation, standard deviation is population standard deviation, and nonintegral measurements are rounded to six decimal places.
- Coverage is a character-support warning only. It switches to reduced below the 60% supported/non-whitespace boundary and makes no language, identity, demographic, or psychological inference.
- Profiles use the exact required top-level keys and schema version `1.0`. The UTC timestamp is timezone-aware and ends in `Z`.
- Exact UTF-8 source bytes are content-hashed. A supplied normalized absolute manifest path is hashed; the path itself is never stored. Omission produces `null` plus `unavailable`.
- Training and holdout have separate aggregate metrics and flattened numeric ranges. Corpus tier, counts, strata, coverage, confidence, and training date strata derive only from training documents.
- Per the parent clarification, `training["date_strata"]` is keyed by sorted nonempty dates. Each value holds sorted training-only document IDs, aggregate metrics, and numeric ranges so Task 4 can build drift reports without reopening prose. Holdout dates and content cannot enter this structure.
- `exclusions` is represented as the sorted holdout `document_ids` plus the fixed reason `reserved-for-validation`.
- Persisted sentence-starter feature keys are SHA-256 hashed. This preserves count/range utility without serializing corpus-specific tokens. Fixed English function-word keys remain content-independent.
- Confidence is explicitly heuristic: provisional is low, register-specific is medium, reusable/fiction-rich is high, with a one-level reduction for any reduced-coverage training document.
- `write_profile` creates the output parent when necessary and writes sorted, indented, Unicode-preserving JSON with exactly one final newline.

## RED → GREEN evidence

### Natural RED

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `1`.

The Task 3 tests were present before production code. Module loading failed naturally with:

```text
AttributeError: module 'voice_metrics' has no attribute 'analyze_text'
```

This was the expected missing-function failure. No production mutation or manufactured evidence was used.

### Full GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`.

```text
Ran 50 tests in 0.386s

OK
```

The complete command output and inspected-profile evidence are recorded in `work/checkpoints/14-voice-profile.md`.

## New-test mutation/value map

| New test | Production break caught | Independent value/behavior asserted |
|---|---|---|
| `test_analyze_text_returns_normalized_metrics` | Missing analyzer or missing required families | Hand-counted 10 tokens and required schema members |
| `test_empty_text_has_exact_zero_safe_metric_schema` | Division by zero, extra/missing keys, nonzero empty metrics | Complete literal empty-text schema |
| `test_distributions_use_linear_percentiles_and_population_stdev` | Nearest-rank percentile or sample stdev | `[1, 3, 5]` gives p10 `1.4`, p90 `4.6`, population stdev `1.632993` |
| `test_mattr_uses_available_window_and_is_deterministic` | Fixed 50-token short-text window or nondeterminism | Four-token window and MATTR `0.75`, identical rerun |
| `test_mattr_caps_window_at_fifty_tokens` | Window allowed above 50 | 51 tokens still use window 50 |
| `test_tokenizer_keeps_internal_straight_and_curly_apostrophes` | Apostrophes split contractions | Two tokens and two contraction hits (`1000` per 1000) |
| `test_rates_count_supported_punctuation_and_first_person` | Omitted punctuation form or wrong denominator | Literal rates for comma, semicolon, colon, three dash forms, two ellipsis forms, and first person |
| `test_function_words_and_sentence_starters_are_sorted` | Unstable lexical map order | Literal sorted key sequences |
| `test_tokenizer_coverage_is_reduced_below_sixty_percent` | Threshold disabled or comparison reversed | 2/4 supported characters yields reduced plus a 60% reason |
| `test_tokenizer_coverage_is_full_at_sixty_percent` | Incorrect `<= 0.60` boundary | 3/5 supported characters is full coverage |
| `test_profile_excludes_holdout_text` | Holdout ID included in training | Literal split IDs |
| `test_profile_has_exact_top_level_schema_and_split_metadata` | Schema drift, wrong version/timestamp/exclusion shape | Literal key sequence, `1.0`, `Z`, sorted IDs, fixed exclusion reason |
| `test_profile_stores_hashes_not_raw_text_or_paths` | Wrong byte hash or leakage of prose, starter token, or escaped path | Independently computed SHA-256 and explicit absence checks |
| `test_profile_hashes_supplied_normalized_manifest_path` | Raw or non-normalized manifest provenance | Independently computed SHA-256 of the resolved path and `present` status |
| `test_profile_marks_omitted_manifest_path_unavailable` | Invented provenance when no path is supplied | Literal `null`/`unavailable` state |
| `test_profile_aggregates_training_corpus_strata_and_metric_ranges` | Holdout-count contamination, unsorted strata, missing range/date-stratum fields | Hand-counted 9 words, three documents, literal strata, range keys/order, sorted training dates |
| `test_holdout_changes_do_not_change_training_baseline` | Holdout content/date affects training, corpus, confidence, or date strata | Exact equality before/after incompatible holdout mutation and absent future date |
| `test_register_specific_complete_coverage_has_medium_confidence` | Wrong base confidence mapping | 5,000-word complete-coverage training tier maps to medium |
| `test_reusable_complete_coverage_has_high_confidence` | Diversity thresholds ignored in high-confidence mapping | 15,000 words/12 docs/3 topics/2 contexts maps to reusable/high |
| `test_profile_reports_reduced_training_coverage_and_lowers_confidence` | Reduced document IDs omitted or confidence not lowered | Literal reduced coverage object; register-specific medium lowers to low |
| `test_profile_rejects_unknown_holdout_id` | Unknown IDs silently ignored | `ValueError` containing `unknown holdout` |
| `test_profile_rejects_duplicate_document_ids` | Hash/metric entries silently overwritten | `ValueError` containing `duplicate` |
| `test_profile_requires_holdout` | Profile built without validation split | `ValueError` containing `holdout` |
| `test_profile_requires_remaining_training_documents` | All documents assigned to holdout | `ValueError` containing `training` |
| `test_profile_rejects_non_file_source` | Directories accepted as corpus files | `ValueError` containing `not a file` |
| `test_profile_rejects_non_utf8_source` | Invalid bytes silently replaced/skipped | Real UTF-8 decoder raises `UnicodeDecodeError` |
| `test_write_profile_emits_deterministic_utf8_json_and_round_trips` | Unsorted/ASCII-escaped JSON, missing parent, newline drift, or data loss | Exact independently built JSON string and equality after parse |

## Self-review

- Re-read the Task 3 brief and checked every required analyzer field, boundary, profile top-level key, validation case, privacy prohibition, and output rule against production and tests.
- Confirmed holdout content and date changes leave `training`, `corpus`, `confidence`, and `training.date_strata` exactly unchanged.
- Confirmed hashes are computed from exact bytes, while the manifest provenance hashes only a normalized absolute path string.
- Confirmed persisted aggregate/date-stratum starter features use hashes, not raw tokens.
- Confirmed every new public function is directly exercised and all new tests use real filesystem/data behavior without mocks.
- Confirmed the full suite retains all 23 reviewed Task 2 tests.
- The workspace is not a Git repository, so no commit or repository-diff operation was performed.

## Concerns and handoff

No blocking concern for Task 3.

Task 4 should consume `training.date_strata` directly for drift and should apply the same sentence-starter hashing when comparing candidate features. This profile is an engineering heuristic for style measurements and validation; it does not establish scientific identity, forensic authorship, or universal/permanent voice replication. Task 4 CLI/comparison/drift behavior remains intentionally unimplemented.

## Review fix round 1/5

### Findings verified and fixes applied

1. `_aggregate_metrics` appended a supported period. For `ab天地`, source coverage was reduced at 2/4, but the aggregate became 3/5 and incorrectly full. Final aggregation now analyzes each whole document independently and merges derived values, with no inserted delimiter or measured character.
2. Coverage used Unicode character names while tokenization used bounded regex ranges. A shared `_is_latin_letter` predicate and scanner now accept all alphabetic characters whose Unicode name contains `LATIN`, including Extended-D `Ꜳ/ꜳ`, while retaining only internal straight/curly apostrophes.
3. `write_profile` used text-mode output and therefore produced CRLF on Windows. It now writes explicit UTF-8 bytes for the sorted JSON plus one LF.
4. MATTR, range summaries, and question/exclamation rates now have independent numeric assertions. Each caught a narrow controlled production mutation before that mutation was restored.
5. Holdout isolation now asserts the entire top-level `coverage` object remains unchanged. It caught a controlled mutation that derived coverage from all documents rather than training documents.

### Exact natural RED evidence

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips -v
```

Exit code: `1`.

```text
test_profile_aggregate_coverage_uses_only_source_characters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters) ... FAIL
test_tokenizer_accepts_extended_unicode_latin_letters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters) ... FAIL
test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips) ... FAIL

FAIL: test_profile_aggregate_coverage_uses_only_source_characters
AssertionError: False is not true

FAIL: test_tokenizer_accepts_extended_unicode_latin_letters
AssertionError: 0 != 2

FAIL: test_write_profile_emits_deterministic_utf8_json_and_round_trips
AssertionError: b'{\r\n  "a": {\r\n    "value": 1\r\n  },\r\n  "z": "caf\xc3\xa9"\r\n}\r\n' != b'{\n  "a": {\n    "value": 1\n  },\n  "z": "caf\xc3\xa9"\n}\n'

----------------------------------------------------------------------
Ran 3 tests in 0.012s

FAILED (failures=3)
```

The complete tracebacks are preserved in `work/checkpoints/14-voice-profile.md`.

### Exact controlled mutation RED evidence

All four mutations were restored immediately after their focused failing command.

```text
MATTR mutation:
AssertionError: 0.039216 != 0.03
Ran 1 test in 0.004s
FAILED (failures=1)

Range p10 mutation:
AssertionError: {'min': 1, 'max': 5, 'mean': 3, 'p10': 1, 'p90': 4.6, 'stdev': 1.632993} != {'min': 1, 'max': 5, 'mean': 3, 'p10': 1.4, 'p90': 4.6, 'stdev': 1.632993}
Ran 1 test in 0.016s
FAILED (failures=1)

Question-rate mutation:
AssertionError: 0 != 33.333333
Ran 1 test in 0.004s
FAILED (failures=1)

All-document coverage mutation:
AssertionError: {'tokenizer': 'latin-word-v1', 'reduced': True, 'reduced_document_ids': ['doc-4']} != {'tokenizer': 'latin-word-v1', 'reduced': False, 'reduced_document_ids': []}
Ran 1 test in 0.012s
FAILED (failures=1)
```

### Exact focused GREEN

```text
test_profile_aggregate_coverage_uses_only_source_characters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters) ... ok
test_tokenizer_accepts_extended_unicode_latin_letters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters) ... ok
test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips) ... ok
test_mattr_caps_window_at_fifty_tokens (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_mattr_caps_window_at_fifty_tokens) ... ok
test_profile_metric_ranges_use_numeric_document_values (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_metric_ranges_use_numeric_document_values) ... ok
test_question_and_exclamation_rates_use_sentence_denominator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_question_and_exclamation_rates_use_sentence_denominator) ... ok
test_holdout_changes_do_not_change_training_baseline (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_holdout_changes_do_not_change_training_baseline) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.031s

OK
```

### Exact full-module GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`.

```text
test_fiction_rich_tier_requires_reusable_diversity (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_fiction_rich_tier_requires_reusable_diversity) ... ok
test_five_documents_at_point_two_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_five_documents_at_point_two_fraction_has_two_holdouts) ... ok
test_four_documents_at_quarter_fraction_has_one_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_four_documents_at_quarter_fraction_has_one_holdout) ... ok
test_loads_exact_header_with_metadata_only (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_loads_exact_header_with_metadata_only) ... ok
test_register_specific_tier_requires_five_thousand_words (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_register_specific_tier_requires_five_thousand_words) ... ok
test_rejects_duplicate_included_document_ids (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_duplicate_included_document_ids) ... ok
test_rejects_invalid_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_authorization) ... ok
test_rejects_invalid_include (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_include) ... ok
test_rejects_missing_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_authorization) ... ok
test_rejects_missing_required_header_column (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_required_header_column) ... ok
test_rejects_missing_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_source_file) ... ok
test_rejects_reordered_complete_header (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_reordered_complete_header) ... ok
test_rejects_source_path_that_is_not_a_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_source_path_that_is_not_a_file) ... ok
test_resolves_relative_source_paths_against_manifest_directory (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_resolves_relative_source_paths_against_manifest_directory) ... ok
test_reusable_tier_requires_all_diversity_thresholds (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_reusable_tier_requires_all_diversity_thresholds) ... ok
test_skips_excluded_row_before_requiring_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_skips_excluded_row_before_requiring_source_file) ... ok
test_split_is_whole_document_and_deterministic (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_is_whole_document_and_deterministic) ... ok
test_split_preserves_every_input_once_and_keeps_training_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_preserves_every_input_once_and_keeps_training_document) ... ok
test_split_rejects_empty_documents (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_empty_documents) ... ok
test_split_rejects_invalid_holdout_fraction (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_invalid_holdout_fraction) ... ok
test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts) ... ok
test_tiny_corpus_is_provisional (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_tiny_corpus_is_provisional) ... ok
test_two_holdouts_are_used_when_feasible_within_one_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_two_holdouts_are_used_when_feasible_within_one_document) ... ok
test_analyze_text_returns_normalized_metrics (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_analyze_text_returns_normalized_metrics) ... ok
test_distributions_use_linear_percentiles_and_population_stdev (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_distributions_use_linear_percentiles_and_population_stdev) ... ok
test_empty_text_has_exact_zero_safe_metric_schema (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_empty_text_has_exact_zero_safe_metric_schema) ... ok
test_function_words_and_sentence_starters_are_sorted (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_function_words_and_sentence_starters_are_sorted) ... ok
test_holdout_changes_do_not_change_training_baseline (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_holdout_changes_do_not_change_training_baseline) ... ok
test_mattr_caps_window_at_fifty_tokens (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_mattr_caps_window_at_fifty_tokens) ... ok
test_mattr_uses_available_window_and_is_deterministic (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_mattr_uses_available_window_and_is_deterministic) ... ok
test_profile_aggregate_coverage_uses_only_source_characters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters) ... ok
test_profile_aggregates_training_corpus_strata_and_metric_ranges (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregates_training_corpus_strata_and_metric_ranges) ... ok
test_profile_excludes_holdout_text (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_excludes_holdout_text) ... ok
test_profile_has_exact_top_level_schema_and_split_metadata (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_has_exact_top_level_schema_and_split_metadata) ... ok
test_profile_hashes_supplied_normalized_manifest_path (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_hashes_supplied_normalized_manifest_path) ... ok
test_profile_marks_omitted_manifest_path_unavailable (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_marks_omitted_manifest_path_unavailable) ... ok
test_profile_metric_ranges_use_numeric_document_values (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_metric_ranges_use_numeric_document_values) ... ok
test_profile_rejects_duplicate_document_ids (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_duplicate_document_ids) ... ok
test_profile_rejects_non_file_source (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_non_file_source) ... ok
test_profile_rejects_non_utf8_source (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_non_utf8_source) ... ok
test_profile_rejects_unknown_holdout_id (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_unknown_holdout_id) ... ok
test_profile_reports_reduced_training_coverage_and_lowers_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_reports_reduced_training_coverage_and_lowers_confidence) ... ok
test_profile_requires_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_requires_holdout) ... ok
test_profile_requires_remaining_training_documents (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_requires_remaining_training_documents) ... ok
test_profile_stores_hashes_not_raw_text_or_paths (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_stores_hashes_not_raw_text_or_paths) ... ok
test_question_and_exclamation_rates_use_sentence_denominator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_question_and_exclamation_rates_use_sentence_denominator) ... ok
test_rates_count_supported_punctuation_and_first_person (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_rates_count_supported_punctuation_and_first_person) ... ok
test_register_specific_complete_coverage_has_medium_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_register_specific_complete_coverage_has_medium_confidence) ... ok
test_reusable_complete_coverage_has_high_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_reusable_complete_coverage_has_high_confidence) ... ok
test_tokenizer_accepts_extended_unicode_latin_letters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters) ... ok
test_tokenizer_coverage_is_full_at_sixty_percent (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_coverage_is_full_at_sixty_percent) ... ok
test_tokenizer_coverage_is_reduced_below_sixty_percent (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_coverage_is_reduced_below_sixty_percent) ... ok
test_tokenizer_keeps_internal_straight_and_curly_apostrophes (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_keeps_internal_straight_and_curly_apostrophes) ... ok
test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips) ... ok

----------------------------------------------------------------------
Ran 54 tests in 0.639s

OK
```

### Post-fix inspection

```json
{
  "at_threshold_aggregate_reduced": false,
  "below_threshold_aggregate_reduced": true,
  "holdout_date_absent_from_training_strata": true,
  "manifest_path_absent": true,
  "output_ends_single_lf": true,
  "output_has_crlf": false,
  "secret_sentence_absent": true,
  "source_paths_absent": true,
  "training_date_strata": ["2024-01-01", "2024-01-02", "2024-01-03"]
}
```

### Corrected mutation/value map

| Test | Corrected value claim and demonstrated mutation |
|---|---|
| `test_profile_aggregate_coverage_uses_only_source_characters` | Source `ab天地` remains reduced in aggregate; the former synthetic period made it full. |
| `test_tokenizer_accepts_extended_unicode_latin_letters` | `Ꜳ ꜳ` yields two tokens and full coverage; bounded Latin ranges yielded zero tokens. |
| `test_write_profile_emits_deterministic_utf8_json_and_round_trips` | Exact bytes equal UTF-8 of `json.dumps(...) + "\n"`; prior text-mode write emitted CRLF. |
| `test_mattr_caps_window_at_fifty_tokens` | 50 `a` plus `b` yields moving-window MATTR `.03`; global TTR mutation yielded `.039216`. |
| `test_profile_metric_ranges_use_numeric_document_values` | Per-document means `[1,3,5]` yield min `1`, max `5`, mean `3`, p10 `1.4`, p90 `4.6`, stdev `1.632993`; p10-as-min failed. |
| `test_question_and_exclamation_rates_use_sentence_denominator` | One question and one exclamation across three sentences each yield `33.333333`; zero-question mutation failed. |
| `test_holdout_changes_do_not_change_training_baseline` | Training, corpus, coverage, confidence, and date strata remain identical after a reduced-coverage holdout/date mutation; all-document coverage mutation failed. |

### Review-round concerns

No blocking concern remains from the five findings. Document boundaries are preserved through document-wise derived aggregation rather than a sentinel. The profile remains an engineering heuristic rather than identity or forensic evidence.

## Review fix round 2/5

### Root cause and correction

Round 1 correctly removed synthetic measured characters, but it added form feed to a single module-level sentence-split expression shared by public analysis and private aggregation. Consequently, public `analyze_text("one\ftwo")` treated form feed as a sentence terminator even though the brief permits only `.`, `?`, and `!`.

Round 2 separated the public and aggregate split expressions, fixing public semantics but retaining a collision-prone aggregate sentinel. Round 3 supersedes that intermediate implementation with document-wise derived aggregation and no delimiter.

### Exact focused RED

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries -v
```

Exit code: `1`.

```text
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... FAIL
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

======================================================================
FAIL: test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 270, in test_public_analyze_text_form_feed_is_not_a_sentence_terminator
    self.assertEqual(metrics["sentence_count"], 1)
AssertionError: 2 != 1

----------------------------------------------------------------------
Ran 2 tests in 0.009s

FAILED (failures=1)
```

The aggregate test passing during RED confirmed that only the public contract was regressed.

### Exact focused GREEN

```text
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.008s

OK
```

### Exact full-module GREEN summary

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`.

```text
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok

----------------------------------------------------------------------
Ran 56 tests in 0.690s

OK
```

The complete exact 56-test output is appended under review fix round 2 in `work/checkpoints/14-voice-profile.md`. It includes all 23 Task 2 tests and 33 Task 3 tests.

### Compilation and regression inspection

`voice_metrics.py` compiled successfully with `py_compile.compile(..., doraise=True)` to a temporary bytecode path.

```json
{
  "aggregate_coverage_reduced": false,
  "aggregate_paragraphs": 2,
  "aggregate_rates_all_zero": true,
  "aggregate_sentences": 2,
  "aggregate_tokens": 2,
  "at_threshold_aggregate_reduced": false,
  "below_threshold_aggregate_reduced": true,
  "compile_ok": true,
  "holdout_date_absent_from_training_strata": true,
  "manifest_path_absent": true,
  "output_ends_single_lf": true,
  "output_has_crlf": false,
  "public_form_feed_sentences": 1,
  "public_form_feed_tokens": 2,
  "secret_sentence_absent": true,
  "source_paths_absent": true,
  "unicode_latin_coverage_reduced": false,
  "unicode_latin_tokens": 2
}
```

### Mutation/value map addition

| Test | Concrete break caught |
|---|---|
| `test_public_analyze_text_form_feed_is_not_a_sentence_terminator` | Shared private/public delimiter state makes two public sentences instead of the hand-counted one token-bearing unterminated sentence. |
| `test_profile_aggregate_preserves_private_document_boundaries` | Removing or contaminating the private boundary changes two unterminated source documents away from two tokens, two sentences, two paragraphs, full coverage, and zero measured rates. |

### Concerns

No blocking concern remains from this regression. Form feed is ordinary source whitespace in both public and aggregate analysis; document boundaries are represented structurally by the input list, not by inserted text.

## Review fix round 3/5

### Root cause and correction

The round-2 private sentinel still shared a value with real source data. Joining `one\ftwo` and `three` with form feed produced two indistinguishable form feeds: one authored and one inserted. Aggregate splitting therefore returned three sentences although each source document has one token-bearing unterminated sentence.

Delimiter joining has been removed. `_analyze_texts(texts)` independently derives each document's tokens, `.?!` sentence segments, paragraph blocks, and punctuation counts; it then merges those derived values. Source coverage combines only through ignored whitespace and MATTR runs over the combined derived token stream. Public `analyze_text(text)` delegates to `_analyze_texts([text])`, preserving the public signature and semantics.

### Exact natural focused RED

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries -v
```

Exit code: `1`.

```text
test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed) ... FAIL
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

======================================================================
FAIL: test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 419, in test_profile_aggregate_does_not_split_real_source_form_feed
    self.assertEqual(metrics["sentence_count"], 2)
AssertionError: 3 != 2

----------------------------------------------------------------------
Ran 3 tests in 0.013s

FAILED (failures=1)
```

### Exact focused GREEN

```text
test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed) ... ok
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.013s

OK
```

### Exact full-module GREEN summary

```text
test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed) ... ok
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

----------------------------------------------------------------------
Ran 57 tests in 0.641s

OK
```

The complete exact 57-test output is appended under review fix round 3 in `work/checkpoints/14-voice-profile.md`. It includes all 23 Task 2 tests and 34 Task 3 tests.

### Compilation and regression inspection

Temporary-path compilation succeeded. The derived profile inspection reported:

```json
{
  "aggregate_coverage_reduced": false,
  "aggregate_paragraphs": 2,
  "aggregate_rates_all_zero": true,
  "aggregate_sentence_length": {
    "mean": 1.5,
    "median": 1.5,
    "p10": 1.1,
    "p90": 1.9,
    "stdev": 0.5
  },
  "aggregate_sentence_starters": {
    "sha256:7692c3ad3540bb803c020b3aee66cd8887123234ea0c6e7143c0add73ff431ed": 50,
    "sha256:8b5b9db0c13db24256c829aa364aa90c6d2eba318b9232a4ab9313b954d3555f": 50
  },
  "aggregate_sentences": 2,
  "aggregate_tokens": 3,
  "at_threshold_aggregate_reduced": false,
  "below_threshold_aggregate_reduced": true,
  "compile_ok": true,
  "holdout_date_absent_from_training_strata": true,
  "manifest_path_absent": true,
  "output_ends_single_lf": true,
  "output_has_crlf": false,
  "public_form_feed_sentences": 1,
  "public_form_feed_tokens": 2,
  "secret_sentence_absent": true,
  "source_paths_absent": true,
  "unicode_latin_coverage_reduced": false,
  "unicode_latin_tokens": 2
}
```

### Mutation/value map addition

| Test | Concrete break caught |
|---|---|
| `test_profile_aggregate_does_not_split_real_source_form_feed` | A delimiter join turns one authored form feed plus one inserted form feed into three sentences/starters. Document-wise aggregation must yield three tokens, two sentences, two paragraphs, sentence lengths `[2,1]`, two 50% hashed starters, full coverage, and zero punctuation rates. |

### Concerns

No blocking concern remains. Aggregation no longer depends on a character that can collide with source text.
