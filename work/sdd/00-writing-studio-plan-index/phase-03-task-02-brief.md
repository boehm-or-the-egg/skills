# Phase 3 Task 2 brief — manifest validation and deterministic split

Read this first. It is your complete task-local requirements; do not read the whole phase plan.

## Context

The `writing-voice` scaffold is review-clean. This task creates the first Python production script and its tests. Do not edit the parent skill or the scaffold UI/frontmatter. Later tasks will extend the same script and test module.

## Required process

- Read and follow `superpowers:test-driven-development` and its `writing-good-tests.md` reference before acting.
- Use strict RED→GREEN: write the specified tests first, run them, and capture expected missing-module/missing-symbol failure. Only then create production code. Re-run the focused module until green.
- Do not weaken or rewrite a test to fit implementation.
- Use Python 3 standard library only.
- This workspace has no Git repository. Do not initialize Git or create commits.
- Do not add final metrics, profile, comparison, drift, overlap, or CLI behavior yet.
- Raw corpus text must not be stored in manifests or returned by `load_manifest`.

## Files

Create:

- `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- `outputs/writing-studio-plugin/tests/test_voice_metrics.py`
- `work/checkpoints/13-voice-manifest.md`

## Exact public interfaces

```python
@dataclass(frozen=True)
class CorpusDocument:
    document_id: str
    path: Path
    date: str
    topic: str
    register: str
    audience: str
    context: str
    authorization: str
    editing_level: str
    collaborators: str
    translation: str
    ai_involvement: str

class ManifestError(ValueError):
    pass

def load_manifest(path: Path) -> list[CorpusDocument]:
    """Load included, authorized, existing whole-document sources; reject duplicate IDs."""

def split_documents(
    documents: list[CorpusDocument],
    holdout_fraction: float = 0.25,
    seed: int = 17,
) -> tuple[list[CorpusDocument], list[CorpusDocument]]:
    """Return deterministic whole-document train and holdout lists with at least two holdouts when feasible."""

def corpus_tier(total_words: int, document_count: int, topic_count: int, context_count: int) -> str:
    """Return provisional, register-specific, reusable, or fiction-rich using engineering heuristics."""
```

Interpret the available-input corpus tiers deterministically:

- `fiction-rich` when total words are at least 25,000 and the reusable diversity thresholds are met;
- `reusable` when total words are at least 15,000, document count at least 12, topic count at least 3, and context count at least 2;
- `register-specific` when total words are at least 5,000 but reusable thresholds are not met;
- otherwise `provisional`.

These labels are engineering heuristics only; this function must not make forensic or identity claims.

## Exact manifest contract

Header, in this exact order:

```csv
document_id,path,date,topic,register,audience,context,authorization,editing_level,collaborators,translation,ai_involvement,include
```

Allowed `authorization` values:

- `self-authored`
- `licensed`
- `explicit-permission`

Allowed `include` values: lowercase `true` or `false`.

`load_manifest` must:

- reject missing required columns/values with `ManifestError` naming the field;
- reject invalid authorization/include values;
- skip rows with `include=false` before requiring their source file;
- resolve relative source paths against the manifest directory;
- require included paths to exist and be files;
- reject duplicate included `document_id` values;
- return metadata and paths only, never source text.

`split_documents` must:

- split whole `CorpusDocument` objects only;
- reject an empty document list and holdout fractions outside `(0, 1)` with `ValueError`;
- be deterministic for identical documents/fraction/seed;
- return disjoint train/holdout IDs and preserve every input document exactly once;
- keep at least one training document;
- select at least one holdout, and at least two when the corpus has enough documents for two holdouts without violating the requested fraction by more than one document. For four documents at `0.25`, one holdout is correct.

## Required tests

Use `unittest` and `tempfile.TemporaryDirectory`. The shared setup creates four short UTF-8 source files, constructs `self.documents`, and provides `write_manifest(rows)` that writes the exact header and sets/returns `self.manifest_path`. Include `unique secret sentence` in `doc-1`; reserve `doc-4` for later profile holdout tests.

At minimum include and run these exact behavior tests:

```python
class ManifestTests(unittest.TestCase):
    def test_rejects_missing_authorization(self):
        with self.assertRaisesRegex(ManifestError, "authorization"):
            load_manifest(self.manifest_path)

    def test_rejects_missing_source_file(self):
        with self.assertRaisesRegex(ManifestError, "does not exist"):
            load_manifest(self.manifest_path)

    def test_split_is_whole_document_and_deterministic(self):
        train_a, holdout_a = split_documents(self.documents, 0.25, 17)
        train_b, holdout_b = split_documents(self.documents, 0.25, 17)
        self.assertEqual([d.document_id for d in holdout_a], [d.document_id for d in holdout_b])
        self.assertFalse(set(d.document_id for d in train_a) & set(d.document_id for d in holdout_a))

    def test_tiny_corpus_is_provisional(self):
        self.assertEqual(corpus_tier(1200, 1, 1, 1), "provisional")
```

Also cover exact header success, `include=false`, invalid authorization, invalid include, duplicate IDs, relative path resolution, empty split, invalid fraction, input preservation, and all four tier branches. Name the production mutation each test would catch in comments or the task report.

Because the skill folder contains a hyphen, load `voice_metrics.py` in tests with a stable `importlib.util.spec_from_file_location` path derived from the test file, not by changing package names.

## RED and GREEN commands

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

RED must fail because the production module/symbols do not exist. GREEN must exit 0 with every Task 2 test passing and no warnings.

## Checkpoint

Write `work/checkpoints/13-voice-manifest.md` with:

- test file written before production;
- exact RED command/output/exit code and why the failure was expected;
- exact GREEN command/output/exit code;
- public-interface summary;
- explicit statement that `load_manifest` stores no raw text.

## Report contract

Write the full report to:

`work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md`

Include files created, RED/GREEN order and timestamps if available, exact commands/outputs, mutation coverage, self-review, and concerns. Return only:

- `Status: DONE|DONE_WITH_CONCERNS|NEEDS_CONTEXT|BLOCKED`
- `Commits: N/A`
- one-line test summary
- concerns
- report path
