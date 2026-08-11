# Voice manifest checkpoint

## Test-first record

`outputs/writing-studio-plugin/tests/test_voice_metrics.py` was written before `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`.

### RED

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
  File "C:\\Python314\\Lib\\unittest\\__main__.py", line 18, in <module>
    main(module=None)
    ~~~~^^^^^^^^^^^^^
  File "C:\\Python314\\Lib\\unittest\\main.py", line 103, in __init__
    self.parseArgs(argv)
    ~~~~~~~~~~~~~~^^^^^^
  File "C:\\Python314\\Lib\\unittest\\main.py", line 142, in parseArgs
    self.createTests()
    ~~~~~~~~~~~~~~~~^^
  File "C:\\Python314\\Lib\\unittest\\main.py", line 153, in createTests
    self.test = self.testLoader.loadTestsFromNames(self.testNames,
                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
                                                   self.module)
                                                   ^^^^^^^^^^^^
  File "C:\\Python314\\Lib\\unittest\\loader.py", line 207, in loadTestsFromNames
    suites = [self.loadTestsFromName(name, module) for name in names]
              ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "C:\\Python314\\Lib\\unittest\\loader.py", line 137, in loadTestsFromName
    module = __import__(module_name)
  File "C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\tests\\test_voice_metrics.py", line 18, in <module>
    SPEC.loader.exec_module(VOICE_METRICS)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap_external>", line 755, in exec_module
  File "<frozen importlib._bootstrap_external>", line 892, in get_code
  File "<frozen importlib._bootstrap_external>", line 950, in get_data
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\skills\\writing-voice\\scripts\\voice_metrics.py'
```

This failure was expected: the test harness attempted to load the specified production module before it existed.

### GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`

Output:

```text
test_fiction_rich_tier_requires_reusable_diversity (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_fiction_rich_tier_requires_reusable_diversity) ... ok
test_four_documents_at_quarter_fraction_has_one_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_four_documents_at_quarter_fraction_has_one_holdout) ... ok
test_loads_exact_header_with_metadata_only (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_loads_exact_header_with_metadata_only) ... ok
test_register_specific_tier_requires_five_thousand_words (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_register_specific_tier_requires_five_thousand_words) ... ok
test_rejects_duplicate_included_document_ids (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_duplicate_included_document_ids) ... ok
test_rejects_invalid_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_authorization) ... ok
test_rejects_invalid_include (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_include) ... ok
test_rejects_missing_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_authorization) ... ok
test_rejects_missing_required_header_column (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_required_header_column) ... ok
test_rejects_missing_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_source_file) ... ok
test_rejects_source_path_that_is_not_a_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_source_path_that_is_not_a_file) ... ok
test_resolves_relative_source_paths_against_manifest_directory (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_resolves_relative_source_paths_against_manifest_directory) ... ok
test_reusable_tier_requires_all_diversity_thresholds (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_reusable_tier_requires_all_diversity_thresholds) ... ok
test_skips_excluded_row_before_requiring_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_skips_excluded_row_before_requiring_source_file) ... ok
test_split_is_whole_document_and_deterministic (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_is_whole_document_and_deterministic) ... ok
test_split_preserves_every_input_once_and_keeps_training_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_preserves_every_input_once_and_keeps_training_document) ... ok
test_split_rejects_empty_documents (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_empty_documents) ... ok
test_split_rejects_invalid_holdout_fraction (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_invalid_holdout_fraction) ... ok
test_tiny_corpus_is_provisional (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_tiny_corpus_is_provisional) ... ok
test_two_holdouts_are_used_when_feasible_within_one_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_two_holdouts_are_used_when_feasible_within_one_document) ... ok

----------------------------------------------------------------------
Ran 20 tests in 0.052s

OK
```

## Public interface

- Frozen `CorpusDocument` metadata dataclass and `ManifestError`.
- `load_manifest(path)` validates the exact CSV header, inclusion and authorization values, included source files, and duplicate included IDs; it returns metadata plus paths only.
- `split_documents(documents, holdout_fraction=0.25, seed=17)` is seeded, whole-document, disjoint, preserves all inputs exactly once, rejects invalid inputs, and keeps a training document.
- `corpus_tier(...)` returns the four deterministic engineering-heuristic labels.

`load_manifest` stores no raw text: it never opens a corpus source file and `CorpusDocument` has no text field.

## Review round 1 corrections

Root cause: the previous two-holdout rule used a hard five-document gate. That gate incorrectly excluded three documents at fraction `0.4`, despite two holdouts differing from the requested `1.2` by only `0.8` while leaving one training document.

### Natural RED — three-document boundary

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `1`

Output:

```text
test_fiction_rich_tier_requires_reusable_diversity (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_fiction_rich_tier_requires_reusable_diversity) ... ok
test_four_documents_at_quarter_fraction_has_one_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_four_documents_at_quarter_fraction_has_one_holdout) ... ok
test_loads_exact_header_with_metadata_only (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_loads_exact_header_with_metadata_only) ... ok
test_register_specific_tier_requires_five_thousand_words (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_register_specific_tier_requires_five_thousand_words) ... ok
test_rejects_duplicate_included_document_ids (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_duplicate_included_document_ids) ... ok
test_rejects_invalid_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_authorization) ... ok
test_rejects_invalid_include (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_include) ... ok
test_rejects_missing_authorization (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_authorization) ... ok
test_rejects_missing_required_header_column (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_required_header_column) ... ok
test_rejects_missing_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_missing_source_file) ... ok
test_rejects_source_path_that_is_not_a_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_source_path_that_is_not_a_file) ... ok
test_resolves_relative_source_paths_against_manifest_directory (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_resolves_relative_source_paths_against_manifest_directory) ... ok
test_reusable_tier_requires_all_diversity_thresholds (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_reusable_tier_requires_all_diversity_thresholds) ... ok
test_skips_excluded_row_before_requiring_source_file (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_skips_excluded_row_before_requiring_source_file) ... ok
test_split_is_whole_document_and_deterministic (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_is_whole_document_and_deterministic) ... ok
test_split_preserves_every_input_once_and_keeps_training_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_preserves_every_input_once_and_keeps_training_document) ... ok
test_split_rejects_empty_documents (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_empty_documents) ... ok
test_split_rejects_invalid_holdout_fraction (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_split_rejects_invalid_holdout_fraction) ... ok
test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts) ... FAIL
test_tiny_corpus_is_provisional (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_tiny_corpus_is_provisional) ... ok
test_two_holdouts_are_used_when_feasible_within_one_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_two_holdouts_are_used_when_feasible_within_one_document) ... ok

======================================================================
FAIL: test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\tests\\test_voice_metrics.py", line 182, in test_three_documents_with_point_four_fraction_has_two_holdouts
    self.assertEqual(len(holdout), 2)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
AssertionError: 1 != 2

----------------------------------------------------------------------
Ran 21 tests in 0.054s

FAILED (failures=1)
```

### Temporary ordered-header mutation RED

Temporary mutation: replace `fieldnames != list(MANIFEST_FIELDS)` with `set(fieldnames or []) != set(MANIFEST_FIELDS)`. The mutation was restored immediately after this command.

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_reordered_complete_header -v
```

Exit code: `1`

Output:

```text
test_rejects_reordered_complete_header (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_reordered_complete_header) ... FAIL

======================================================================
FAIL: test_rejects_reordered_complete_header (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_reordered_complete_header)
----------------------------------------------------------------------
voice_metrics.ManifestError: source path does not exist: C:\\Users\\Aymen\\AppData\\Local\\Temp\\tmp1rhykik6\\doc-1

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\tests\\test_voice_metrics.py", line 119, in test_rejects_reordered_complete_header
    with self.assertRaisesRegex(ManifestError, "header"):
         ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: "header" does not match "source path does not exist: C:\\Users\\Aymen\\AppData\\Local\\Temp\\tmp1rhykik6\\doc-1"

----------------------------------------------------------------------
Ran 1 test in 0.009s

FAILED (failures=1)
```

### Final GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`

Output:

```text
test_fiction_rich_tier_requires_reusable_diversity (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_fiction_rich_tier_requires_reusable_diversity) ... ok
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

----------------------------------------------------------------------
Ran 22 tests in 0.057s

OK
```

The new tests catch the hard small-corpus holdout gate and an unordered complete-header validation mutation. The dataclass/privacy mutation-coverage minor is deferred as directed.

## Review round 2 correction

Root cause: the prior correction used `abs(2 - requested_count) < 1`. The contract permits a two-holdout result whose difference is exactly one document. The strict comparison therefore excluded five documents at `0.2` (`requested_count == 1.0`). The correction uses `<= 1` and preserves the explicit four-document/0.25 exception.

### Natural RED

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `1`

Output:

```text
test_five_documents_at_point_two_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_five_documents_at_point_two_fraction_has_two_holdouts) ... FAIL

======================================================================
FAIL: test_five_documents_at_point_two_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_five_documents_at_point_two_fraction_has_two_holdouts)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\\Users\\Aymen\\Documents\\Codex\\2026-08-01\\create-a-writing-skill-for-each\\outputs\\writing-studio-plugin\\tests\\test_voice_metrics.py", line 211, in test_five_documents_at_point_two_fraction_has_two_holdouts
    self.assertEqual(len(holdout), 2)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
AssertionError: 1 != 2

----------------------------------------------------------------------
Ran 23 tests in 0.060s

FAILED (failures=1)
```

### Focused GREEN

Command:

```powershell
python -m unittest outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_five_documents_at_point_two_fraction_has_two_holdouts outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_four_documents_at_quarter_fraction_has_one_holdout outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts -v
```

Exit code: `0`

Output:

```text
test_five_documents_at_point_two_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_five_documents_at_point_two_fraction_has_two_holdouts) ... ok
test_four_documents_at_quarter_fraction_has_one_holdout (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_four_documents_at_quarter_fraction_has_one_holdout) ... ok
test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.008s

OK
```

### Full-module GREEN

Command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Exit code: `0`

Output tail:

```text
test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts) ... ok
test_tiny_corpus_is_provisional (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_tiny_corpus_is_provisional) ... ok
test_two_holdouts_are_used_when_feasible_within_one_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_two_holdouts_are_used_when_feasible_within_one_document) ... ok

----------------------------------------------------------------------
Ran 23 tests in 0.057s

OK
```
