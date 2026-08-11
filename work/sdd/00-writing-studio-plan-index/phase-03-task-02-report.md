# Phase 3 Task 2 report — manifest validation and deterministic split

## Status

DONE

## Files created

- `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- `work/checkpoints/13-voice-manifest.md`
- `work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md`

## RED → GREEN record

The unittest module was created before production code. The initial RED run occurred while `voice_metrics.py` was absent.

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

This was the expected missing-production-module failure.

After the first minimal implementation, the four-document holdout test correctly exposed an over-eager two-holdout condition. The production split condition was corrected without changing that test, then the focused suite was rerun.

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

## Interface delivered

- `CorpusDocument`: frozen metadata-only dataclass.
- `ManifestError`: manifest validation exception.
- `load_manifest`: exact header validation; permitted authorization/include values; exclusion before source validation; manifest-relative paths; file checks; duplicate included-ID rejection; metadata-only return.
- `split_documents`: deterministic seeded whole-document splitting, validation, disjointness, preservation, one training document minimum, and the required holdout sizing behavior.
- `corpus_tier`: deterministic `provisional`, `register-specific`, `reusable`, and `fiction-rich` classification using only the given thresholds.

## Mutation coverage

| Protected behavior | Mutations caught by tests |
| --- | --- |
| Manifest header and field validation | Remove/reorder a required header, omit an included metadata value, accept invalid authorization/include values. |
| Source safety | Validate excluded source paths, permit a missing included source, accept a directory, or stop resolving relative paths at the manifest directory. |
| Included identity and metadata-only result | Permit duplicate included IDs, omit returned metadata/path, or add source text to the returned document. |
| Split rules | Remove empty/fraction validation, make the result seed-dependent, overlap train/holdout, drop/duplicate an input, leave no training item, or use the wrong 4/5-document holdout count. |
| Tier thresholds | Shift any 5,000/15,000/25,000 boundary or omit document/topic/context diversity checks. |

## Self-review

- Production code uses only the Python standard library.
- Tests load the hyphenated skill folder through `importlib.util.spec_from_file_location` using a path derived from the test file.
- No profile, comparison, drift, overlap, final metric, or CLI behavior was added.
- `load_manifest` never reads source files; it checks their paths only. No raw corpus text is stored in manifests or returned by `load_manifest`.
- No repository initialization or commits were performed.

## Concerns

None.

## Review round 1 corrections

Root cause: `split_documents` had a hard `len(shuffled) >= 5` gate for two holdouts. This incorrectly excluded a three-document corpus at `0.4`, where two holdouts are within one document of the requested `1.2` and leave one training document. The gate is now the requested-count condition `len(shuffled) >= 3 and abs(2 - requested_count) < 1`, which preserves the explicitly required four-document/0.25 one-holdout result.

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

Temporary mutation: change `fieldnames != list(MANIFEST_FIELDS)` to `set(fieldnames or []) != set(MANIFEST_FIELDS)`. The correct ordered comparison was restored immediately after the test.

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
test_split_rejects_invalid_holdout_fraction (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_rejects_invalid_holdout_fraction) ... ok
test_three_documents_with_point_four_fraction_has_two_holdouts (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_three_documents_with_point_four_fraction_has_two_holdouts) ... ok
test_tiny_corpus_is_provisional (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_tiny_corpus_is_provisional) ... ok
test_two_holdouts_are_used_when_feasible_within_one_document (outputs.writing-studio-plugin.tests.test_voice_metrics.ManifestTests.test_two_holdouts_are_used_when_feasible_within_one_document) ... ok

----------------------------------------------------------------------
Ran 22 tests in 0.057s

OK
```

The report’s mutation coverage is now accurate: the new complete-header reorder test fails under unordered-equivalence validation, and the new three-document boundary test fails under the removed hard gate. The reviewer’s dataclass/privacy mutation-coverage minor is recorded as deferred, without scope expansion.

## Review round 2 correction

Root cause: `split_documents` used a strict `< 1` comparison for the two-holdout distance. The requirement permits a difference of exactly one document, so 5 documents at `0.2` (requested holdouts: `1.0`) must select two. The implementation now uses `<= 1`, with the specified 4 documents at `0.25` exception retained explicitly.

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

Files changed in this correction: `outputs/writing-studio-plugin/tests/test_voice_metrics.py`, `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`, `work/checkpoints/13-voice-manifest.md`, and this report. The deferred dataclass/privacy minor remains out of scope as directed.
