# Phase 3 Task 3 checkpoint — deterministic voice profile

## Natural RED

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `1`

Output:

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
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 30, in <module>
    analyze_text = VOICE_METRICS.analyze_text
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'voice_metrics' has no attribute 'analyze_text'
```

Failure reason: the behavior-bearing Task 3 tests were loaded before production changes, and the first required public function, `analyze_text`, did not exist. This is the expected natural missing-function RED.

## Full-module GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`

Output:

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
test_profile_aggregates_training_corpus_strata_and_metric_ranges (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregates_training_corpus_strata_and_metric_ranges) ... ok
test_profile_excludes_holdout_text (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_excludes_holdout_text) ... ok
test_profile_has_exact_top_level_schema_and_split_metadata (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_has_exact_top_level_schema_and_split_metadata) ... ok
test_profile_hashes_supplied_normalized_manifest_path (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_hashes_supplied_normalized_manifest_path) ... ok
test_profile_marks_omitted_manifest_path_unavailable (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_marks_omitted_manifest_path_unavailable) ... ok
test_profile_rejects_duplicate_document_ids (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_duplicate_document_ids) ... ok
test_profile_rejects_non_file_source (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_non_file_source) ... ok
test_profile_rejects_non_utf8_source (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_non_utf8_source) ... ok
test_profile_rejects_unknown_holdout_id (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_rejects_unknown_holdout_id) ... ok
test_profile_reports_reduced_training_coverage_and_lowers_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_reports_reduced_training_coverage_and_lowers_confidence) ... ok
test_profile_requires_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_requires_holdout) ... ok
test_profile_requires_remaining_training_documents (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_requires_remaining_training_documents) ... ok
test_profile_stores_hashes_not_raw_text_or_paths (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_stores_hashes_not_raw_text_or_paths) ... ok
test_rates_count_supported_punctuation_and_first_person (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_rates_count_supported_punctuation_and_first_person) ... ok
test_register_specific_complete_coverage_has_medium_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_register_specific_complete_coverage_has_medium_confidence) ... ok
test_reusable_complete_coverage_has_high_confidence (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_reusable_complete_coverage_has_high_confidence) ... ok
test_tokenizer_coverage_is_full_at_sixty_percent (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_coverage_is_full_at_sixty_percent) ... ok
test_tokenizer_coverage_is_reduced_below_sixty_percent (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_coverage_is_reduced_below_sixty_percent) ... ok
test_tokenizer_keeps_internal_straight_and_curly_apostrophes (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_keeps_internal_straight_and_curly_apostrophes) ... ok
test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips) ... ok

----------------------------------------------------------------------
Ran 50 tests in 0.386s

OK
```

All 50 tests passed: 23 reviewed Task 2 tests and 27 new Task 3 tests.

## Inspected synthetic profile

The inspection emitted only derived schema facts:

- Schema version: `1.0`.
- Training IDs: `doc-1`, `doc-2`, `doc-3`; holdout ID: `doc-4`.
- Manifest hash status: `present`; the manifest hash and all four content hashes are 64-character SHA-256 values.
- Training and holdout each contain 26 flattened numeric range features; examples include paragraph-length mean, median, p10, and p90.
- Training-only date strata: `2024-01-01`, `2024-01-02`, `2024-01-03`; the holdout date is absent.
- Coverage: `latin-word-v1`, not reduced, with no reduced training document IDs.
- Confidence: `low`, explicitly heuristic, based on a provisional training tier and complete training tokenizer coverage.
- Privacy checks: `unique secret sentence` absent = `true`; escaped absolute source paths absent = `true`; escaped absolute manifest path absent = `true`.

## Privacy boundary

Profiles contain authorized-document content hashes, derived counts/distributions/ranges, permitted corpus metadata, and hashed sentence-starter feature keys. They contain no source prose, excerpts, raw corpus-specific tokens, source paths, manifest paths, inferred names, demographic traits, or psychological traits. Holdout metrics remain a separate validation artifact and do not affect corpus status, the training baseline, training date strata, or confidence.

## Exact files changed

- `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- `work/checkpoints/14-voice-profile.md`
- `work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md`

## Review fix round 1

### Verified root causes

Direct reproduction before test or production edits reported:

```text
aggregate_reduced= False
source_reduced= True
extended_latin_token_count= 0
extended_latin_coverage_reduced= False
write_hex= 7b0d0a20202278223a20310d0a7d0d0a
```

The aggregate inserted a supported period, coverage and tokenization used different Latin definitions, and text-mode output translated LF to CRLF on Windows.

### Natural RED for the three defects

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips -v
```

Exit code: `1`.

```text
test_profile_aggregate_coverage_uses_only_source_characters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters) ... FAIL
test_tokenizer_accepts_extended_unicode_latin_letters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters) ... FAIL
test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips) ... FAIL

======================================================================
FAIL: test_profile_aggregate_coverage_uses_only_source_characters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_coverage_uses_only_source_characters)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 380, in test_profile_aggregate_coverage_uses_only_source_characters
    self.assertTrue(profile["training"]["metrics"]["coverage"]["reduced"])
AssertionError: False is not true

======================================================================
FAIL: test_tokenizer_accepts_extended_unicode_latin_letters (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_tokenizer_accepts_extended_unicode_latin_letters)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 366, in test_tokenizer_accepts_extended_unicode_latin_letters
    self.assertEqual(metrics["token_count"], 2)
AssertionError: 0 != 2

======================================================================
FAIL: test_write_profile_emits_deterministic_utf8_json_and_round_trips (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_write_profile_emits_deterministic_utf8_json_and_round_trips)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 598, in test_write_profile_emits_deterministic_utf8_json_and_round_trips
    self.assertEqual(output.read_bytes(), expected)
AssertionError: b'{\r\n  "a": {\r\n    "value": 1\r\n  },\r\n  "z": "caf\xc3\xa9"\r\n}\r\n' != b'{\n  "a": {\n    "value": 1\n  },\n  "z": "caf\xc3\xa9"\n}\n'

----------------------------------------------------------------------
Ran 3 tests in 0.012s

FAILED (failures=3)
```

### Controlled mutation REDs

Each mutation was applied narrowly, tested once, and restored immediately.

#### Global TTR substituted for MATTR

```text
test_mattr_caps_window_at_fifty_tokens (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_mattr_caps_window_at_fifty_tokens) ... FAIL

======================================================================
FAIL: test_mattr_caps_window_at_fifty_tokens (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_mattr_caps_window_at_fifty_tokens)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 325, in test_mattr_caps_window_at_fifty_tokens
    self.assertEqual(metrics["diversity"]["mattr"], 0.03)
AssertionError: 0.039216 != 0.03

----------------------------------------------------------------------
Ran 1 test in 0.004s

FAILED (failures=1)
```

#### Range p10 substituted with minimum

```text
test_profile_metric_ranges_use_numeric_document_values (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_metric_ranges_use_numeric_document_values) ... FAIL

======================================================================
FAIL: test_profile_metric_ranges_use_numeric_document_values (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_metric_ranges_use_numeric_document_values)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 497, in test_profile_metric_ranges_use_numeric_document_values
    self.assertEqual(ranges, {"min": 1, "max": 5, "mean": 3, "p10": 1.4, "p90": 4.6, "stdev": 1.632993})
AssertionError: {'min': 1, 'max': 5, 'mean': 3, 'p10': 1, 'p90': 4.6, 'stdev': 1.632993} != {'min': 1, 'max': 5, 'mean': 3, 'p10': 1.4, 'p90': 4.6, 'stdev': 1.632993}

----------------------------------------------------------------------
Ran 1 test in 0.016s

FAILED (failures=1)
```

#### Question count substituted with zero

```text
test_question_and_exclamation_rates_use_sentence_denominator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_question_and_exclamation_rates_use_sentence_denominator) ... FAIL

======================================================================
FAIL: test_question_and_exclamation_rates_use_sentence_denominator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_question_and_exclamation_rates_use_sentence_denominator)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 345, in test_question_and_exclamation_rates_use_sentence_denominator
    self.assertEqual(rates["question_per_100_sentences"], 33.333333)
AssertionError: 0 != 33.333333

----------------------------------------------------------------------
Ran 1 test in 0.004s

FAILED (failures=1)
```

#### Top-level coverage contaminated with all documents

```text
test_holdout_changes_do_not_change_training_baseline (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_holdout_changes_do_not_change_training_baseline) ... FAIL

======================================================================
FAIL: test_holdout_changes_do_not_change_training_baseline (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_holdout_changes_do_not_change_training_baseline)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin\tests\test_voice_metrics.py", line 519, in test_holdout_changes_do_not_change_training_baseline
    self.assertEqual(changed["coverage"], original["coverage"])
AssertionError: {'tokenizer': 'latin-word-v1', 'reduced': True, 'reduced_document_ids': ['doc-4']} != {'tokenizer': 'latin-word-v1', 'reduced': False, 'reduced_document_ids': []}

----------------------------------------------------------------------
Ran 1 test in 0.012s

FAILED (failures=1)
```

### Focused GREEN after all mutations were restored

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

### Full-module GREEN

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

All 54 tests passed: all 23 reviewed Task 2 tests and 31 Task 3 tests.

### Post-fix synthetic inspection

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
  "training_date_strata": [
    "2024-01-01",
    "2024-01-02",
    "2024-01-03"
  ]
}
```

### Corrected mutation/value claims

| Test | Concrete break proved |
|---|---|
| `test_profile_aggregate_coverage_uses_only_source_characters` | Fails when aggregation appends a supported period and flips 2/4 reduced coverage to 3/5 full. |
| `test_tokenizer_accepts_extended_unicode_latin_letters` | Fails when Unicode Latin accepted by coverage is dropped by tokenization. |
| `test_write_profile_emits_deterministic_utf8_json_and_round_trips` | Fails on CRLF bytes even though text-mode readback normalizes them. |
| `test_mattr_caps_window_at_fifty_tokens` | Fails when 51-token moving-window MATTR `.03` is replaced by global TTR `.039216`. |
| `test_profile_metric_ranges_use_numeric_document_values` | Fails when the `[1,3,5]` p10 is changed from interpolated `1.4` to minimum `1`. |
| `test_question_and_exclamation_rates_use_sentence_denominator` | Fails when the question rate changes from `33.333333` to zero; it also pins the exclamation value. |
| `test_holdout_changes_do_not_change_training_baseline` | Fails when top-level coverage uses all documents and admits reduced holdout `doc-4`. |

## Review fix round 2

### Root cause

Round 1 added form feed to the one module-level sentence-split expression. That expression served both public `analyze_text` and private profile aggregation, so an internal document-boundary sentinel became an undocumented public sentence terminator. Direct reproduction showed public `one\ftwo` as two tokens and two sentences, while two real unterminated training documents correctly aggregated as two tokens, two sentences, two paragraphs, full coverage, and zero measured punctuation rates.

Round 2 introduced separate public and aggregate split expressions, which fixed the public contract but retained a collision-prone aggregate sentinel. Round 3 supersedes that approach with document-wise aggregation and no sentinel.

### Natural focused RED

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

The aggregate characterization passed during RED, proving the regression was confined to the public sentence contract.

### Focused GREEN

```text
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.008s

OK
```

### Full-module GREEN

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
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok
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
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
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
Ran 56 tests in 0.690s

OK
```

All 56 tests passed: 23 reviewed Task 2 tests and 33 Task 3 tests.

### Compilation and regression inspection

Production was compiled with `py_compile.compile(..., doraise=True)` to a temporary bytecode path; no additional workspace file was created.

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

| Test | Break caught |
|---|---|
| `test_public_analyze_text_form_feed_is_not_a_sentence_terminator` | Fails if any internal aggregation delimiter leaks into the public `.?!`-only terminator contract; hand-counted result is two tokens in one unterminated sentence. |
| `test_profile_aggregate_preserves_private_document_boundaries` | Fails if the private boundary is removed or contaminates source metrics; two unterminated training documents must yield two tokens, two sentences, two paragraphs, full coverage, and all-zero measured rates. |

## Review fix round 3

### Root cause

Even after public and aggregate split expressions were separated, `_aggregate_metrics` still joined source documents with a form-feed sentinel and then treated every form feed as a boundary. A real form feed inside source prose was therefore indistinguishable from the inserted delimiter. For training texts `one\ftwo` and `three`, public analysis correctly sees one sentence per document, but sentinel aggregation produced three aggregate sentences.

The sentinel approach has been removed entirely. `_analyze_texts(texts)` now derives tokens, `.?!` sentence segments, paragraph blocks, and punctuation counts independently for each whole document, then merges only those derived values. Coverage combines sources with ignored whitespace, and MATTR uses the concatenated derived token stream. Public `analyze_text(text)` calls `_analyze_texts([text])`; no public signature changed.

### Natural focused RED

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

Both prior boundary regressions stayed green during the natural RED.

### Focused GREEN

```text
test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed) ... ok
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.013s

OK
```

### Full-module GREEN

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
test_profile_aggregate_does_not_split_real_source_form_feed (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_does_not_split_real_source_form_feed) ... ok
test_profile_aggregate_preserves_private_document_boundaries (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_profile_aggregate_preserves_private_document_boundaries) ... ok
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
test_public_analyze_text_form_feed_is_not_a_sentence_terminator (outputs.writing-studio-plugin.tests.test_voice_metrics.VoiceMetricTests.test_public_analyze_text_form_feed_is_not_a_sentence_terminator) ... ok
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
Ran 57 tests in 0.641s

OK
```

All 57 tests passed: 23 reviewed Task 2 tests and 34 Task 3 tests.

### Compilation and regression inspection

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

Compilation used a temporary bytecode path and created no extra workspace file.

### Mutation/value map addition

| Test | Break caught |
|---|---|
| `test_profile_aggregate_does_not_split_real_source_form_feed` | Any character-sentinel aggregation splits a real source form feed into an extra sentence/starter. The hand-derived aggregate is three tokens, two sentences, two paragraphs, sentence lengths `[2,1]`, two 50% hashed starters, full coverage, and zero punctuation rates. |
