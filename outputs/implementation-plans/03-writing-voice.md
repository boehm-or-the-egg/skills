# Writing Voice Specialist Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement an explicitly invoked specialist that profiles and applies the user's authorized writing voice using deterministic corpus measurements, holdout validation, and privacy controls.

**Architecture:** Keep consent, corpus interpretation, generation, and validation workflow in the skill references. Implement measurement, deterministic splitting, comparison, and phrase-overlap checks in one standard-library Python CLI with unit tests.

**Tech Stack:** Agent Skills Markdown/YAML, Python 3 standard library (`argparse`, `csv`, `json`, `pathlib`, `re`, `statistics`, `hashlib`, `random`, `unittest`), JSON/CSV assets.

## Global Constraints

- Complete parent Task 1 so the plugin root exists.
- Use only authorized corpus paths; never copy raw corpus text into the installed skill, profile, fixtures, or logs.
- `writing-voice` has `policy.allow_implicit_invocation: false`.
- Corpus-size and similarity thresholds are labeled engineering heuristics, not forensic guarantees.
- Whole documents, not sentences, are the split unit.
- Holdout content is never used to build the training profile.
- No demographic, psychological, educational, identity, or forensic-authorship inference.
- The script reports reduced coverage for tokenizer-incompatible languages rather than inventing comparability.
- The workspace has no Git repository; record checkpoints under `work/checkpoints/`.

---

### Task 1: Initialize the specialist and define its interface

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-voice/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/references/`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/assets/`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/scripts/`

**Interfaces:**
- Consumes: Plugin root and approved design Sections 3.2, 3.6, 7.8, 9.1, and 10.
- Produces: Skill scaffold and explicit-invocation policy used by later tasks.

- [ ] **Step 1: Initialize the skill**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py writing-voice --path outputs/writing-studio-plugin/skills --resources references,scripts,assets --interface display_name="Writing Voice" --interface short_description="Model and preserve an authorized personal voice" --interface default_prompt="Use $writing-voice to analyze my authorized samples and build a validated voice profile."
```

- [ ] **Step 2: Set explicit invocation policy**

Ensure `agents/openai.yaml` is exactly compatible with this shape:

```yaml
interface:
  display_name: "Writing Voice"
  short_description: "Model and preserve an authorized personal voice"
  default_prompt: "Use $writing-voice to analyze my authorized samples and build a validated voice profile."
policy:
  allow_implicit_invocation: false
```

- [ ] **Step 3: Run the initial validator**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
```

Expected: scaffold passes.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/12-voice-scaffold.md` with the initializer and validation output.

### Task 2: Implement manifest validation and deterministic holdout splitting

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- Create: `outputs/writing-studio-plugin/tests/test_voice_metrics.py`

**Interfaces:**
- Produces:
  - `CorpusDocument` dataclass
  - `load_manifest(path: Path) -> list[CorpusDocument]`
  - `split_documents(documents: list[CorpusDocument], holdout_fraction: float, seed: int) -> tuple[list[CorpusDocument], list[CorpusDocument]]`
  - `corpus_tier(total_words: int, document_count: int, topic_count: int, context_count: int) -> str`

- [ ] **Step 1: Write failing manifest tests**

Use `unittest` and `tempfile.TemporaryDirectory`. Include these exact behaviors:

Test setup must create four short UTF-8 text documents in the temporary directory, construct `self.documents` from them, and provide a `write_manifest(rows)` helper that writes the exact CSV header below and assigns its returned path to `self.manifest_path`. The missing-authorization test omits that column's value; the missing-file test uses an authorized row whose path does not exist. The four-document setup includes the phrase `unique secret sentence` in `doc-1` and reserves `doc-4` as the holdout in profile tests.

```python
class ManifestTests(unittest.TestCase):
    def test_rejects_missing_authorization(self):
        # Manifest row without authorization must raise ManifestError.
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

Manifest columns are exactly:

```csv
document_id,path,date,topic,register,audience,context,authorization,editing_level,collaborators,translation,ai_involvement,include
```

Allowed `authorization`: `self-authored`, `licensed`, `explicit-permission`. Allowed `include`: `true`, `false`.

- [ ] **Step 2: Run the tests and verify RED**

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Expected: import or missing-symbol failures for `CorpusDocument`, `ManifestError`, `load_manifest`, `split_documents`, and `corpus_tier`.

- [ ] **Step 3: Implement the minimal manifest layer**

Use these definitions:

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

def split_documents(documents, holdout_fraction=0.25, seed=17):
    """Return deterministic whole-document train and holdout lists with at least two holdouts when feasible."""

def corpus_tier(total_words, document_count, topic_count, context_count):
    """Return provisional, register-specific, reusable, or fiction-rich using the approved heuristic thresholds."""
```

Do not read or return document text from `load_manifest`; text loading belongs to analysis functions.

- [ ] **Step 4: Run tests and verify GREEN**

Expected: all manifest tests pass with no warnings.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/13-voice-manifest.md` with RED and GREEN outputs.

### Task 3: Implement text metrics and profile construction

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- Modify: `outputs/writing-studio-plugin/tests/test_voice_metrics.py`

**Interfaces:**
- Produces:
  - `analyze_text(text: str) -> dict[str, object]`
  - `build_profile(documents: list[CorpusDocument], holdout_ids: set[str]) -> dict[str, object]`
  - `write_profile(profile: dict, output: Path) -> None`

- [ ] **Step 1: Write failing metric tests**

Cover:

Reuse the four-document setup from `ManifestTests`; `build_profile` must load text from each authorized `CorpusDocument.path`, while the resulting profile stores only hashes, counts, distributions, and document metadata—not source passages.

```python
def test_analyze_text_returns_normalized_metrics(self):
    metrics = analyze_text("I wait. I wait; then I leave.\n\nDo you follow?")
    self.assertEqual(metrics["token_count"], 10)
    self.assertIn("sentence_length", metrics["distributions"])
    self.assertIn("semicolon_per_1000_tokens", metrics["rates"])
    self.assertIn("question_per_100_sentences", metrics["rates"])

def test_profile_excludes_holdout_text(self):
    profile = build_profile(self.documents, {"doc-4"})
    self.assertEqual(profile["holdout"]["document_ids"], ["doc-4"])
    self.assertNotIn("doc-4", profile["training"]["document_ids"])

def test_profile_stores_hashes_not_raw_text(self):
    profile = build_profile(self.documents, {"doc-4"})
    serialized = json.dumps(profile)
    self.assertNotIn("unique secret sentence", serialized)
    self.assertIn("sha256", serialized)
```

- [ ] **Step 2: Run tests and verify RED**

Expected: missing-function failures.

- [ ] **Step 3: Implement metrics**

`analyze_text` must return:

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

Use linear interpolation for percentiles and MATTR window `min(50, token_count)`. Detect reduced coverage when fewer than 60% of non-whitespace characters match Latin letters, digits, or the supported punctuation set.

- [ ] **Step 4: Implement profile aggregation**

Store schema version `1.0`, creation timestamp, corpus tier, manifest path hash, per-document SHA-256 hashes, training/holdout IDs, topic/register/time strata, metric ranges, exclusions, coverage, and confidence. Never store raw text, excerpts, names inferred from text, or source-file contents.

- [ ] **Step 5: Run tests and verify GREEN**

Expected: all metric/profile tests pass.

- [ ] **Step 6: Record the checkpoint**

Create `work/checkpoints/14-voice-profile.md` with test output and an inspected synthetic profile proving no raw text is stored.

### Task 4: Implement comparison, drift, overlap, and CLI behavior

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py`
- Modify: `outputs/writing-studio-plugin/tests/test_voice_metrics.py`

**Interfaces:**
- Produces:
  - `compare_candidate(profile: dict, text: str) -> dict[str, object]`
  - `find_phrase_overlaps(source_texts: Iterable[str], candidate: str, min_tokens: int = 8) -> list[dict]`
  - `build_drift_report(profile: dict) -> dict[str, object]`
  - CLI subcommands `profile`, `compare`, and `drift`

- [ ] **Step 1: Write failing tests**

Cover deterministic comparison output, eight-token overlap, seven-token non-overlap, common-phrase exclusion, date-strata drift, malformed JSON, and CLI exit codes `0` success / `2` input error.

```python
def test_overlap_flags_eight_tokens(self):
    overlaps = find_phrase_overlaps(["one two three four five six seven eight nine"], "zero one two three four five six seven eight end")
    self.assertEqual(overlaps[0]["token_count"], 8)

def test_overlap_does_not_flag_seven_tokens(self):
    overlaps = find_phrase_overlaps(["one two three four five six seven"], "one two three four five six seven")
    self.assertEqual(overlaps, [])

def test_compare_reports_feature_coverage(self):
    report = compare_candidate(self.profile, "A synthetic candidate.")
    self.assertIn("features_inside_training_p10_p90", report)
    self.assertIn("deviations", report)
```

- [ ] **Step 2: Run tests and verify RED**

Expected: missing-function failures.

- [ ] **Step 3: Implement comparison and overlap**

Comparison reports feature coverage, standardized deviations when variance permits, training-range fit, holdout-range fit, semantic-content reminder, naturalness reminder, and unsupported-language coverage. It must not collapse results into “is/is not the author.”

Overlap normalizes case and whitespace, returns hashes and token positions rather than copying the full matched phrase, excludes an explicit common-phrase list, and accepts configurable `--min-overlap-tokens` with default `8`.

- [ ] **Step 4: Implement CLI**

Exact commands:

```powershell
python voice_metrics.py profile --manifest corpus-manifest.csv --output voice-profile.json --report voice-profile.md --holdout-fraction 0.25 --seed 17
python voice_metrics.py compare --profile voice-profile.json --input candidate.txt --output comparison.json
python voice_metrics.py drift --profile voice-profile.json --output drift.json
```

Input failures print a concise message to stderr and exit `2`; unexpected internal errors are not swallowed.

- [ ] **Step 5: Run all tests and verify GREEN**

Expected: complete voice test module passes.

- [ ] **Step 6: Record the checkpoint**

Create `work/checkpoints/15-voice-cli.md` with unit-test and three CLI smoke-test outputs.

### Task 5: Write the voice skill and references

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/writing-voice/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/references/voice-analysis.md`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/references/privacy-rights.md`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/references/voice-verification.md`
- Test: baseline scenario B04

**Interfaces:**
- Consumes: Script CLI, design Section 7.8, and observed B04 failures.
- Produces: Authorized-corpus workflow and validated output contract.

- [ ] **Step 1: Replace `SKILL.md`**

Use:

```markdown
---
name: writing-voice
description: Use when the user explicitly asks to identify, compare, preserve, or reproduce their own writing voice from samples they authored or are authorized to use. Do not use for named third-party imitation, forensic authorship, demographic inference, or an unprovenanced corpus.
---

# Writing Voice

## Core principle
Model distributions and register variation from authorized evidence; never reduce voice to catchphrases, topic vocabulary, or identity inference.

## Required sequence
1. Confirm provenance, permitted purpose, exclusions, and retention preference.
2. Create or validate `assets/corpus-manifest-template.csv`.
3. Read `references/privacy-rights.md` for sensitive or third-party material.
4. Run `scripts/voice_metrics.py profile`.
5. Read `references/voice-analysis.md`; separate stable, register-specific, topic-linked, temporal, and uncertain traits.
6. Draft content-first, then apply the stable and requested register layers.
7. Run `scripts/voice_metrics.py compare` and the checks in `references/voice-verification.md`.
8. Ask the user for blind calibration; their judgment overrides metric confidence.

## Corpus states
Under 2,500 words: provisional only. 5,000–10,000 in one register: register-specific. 15,000–30,000 across 12 documents, three topics, and two contexts: reusable-profile target. Treat all thresholds as heuristics.

## Output
Corpus status; provenance/exclusions; stable traits; register traits; topic-linked and uncertain traits; candidate; validation table; deviations; confidence; calibration question.

## Hard boundaries
No raw-text persistence in profiles; no demographic or psychological inference; no validated claim without untouched holdout; no close third-party imitation; no forensic identity claim.
```

- [ ] **Step 2: Write the three references**

`voice-analysis.md`: manifest cleaning, stratification, lexical/syntactic/orthographic/rhetorical layers, ranges rather than averages, topic and temporal separation.

`privacy-rights.md`: authorization, minimization, third-party data, retention/deletion, local derived profiles, protected expression, close third-party style transformation, and escalation to qualified advice.

`voice-verification.md`: whole-document holdout, topic swap, register swap, negative control, caricature scan, variance, temporal drift, content/fact diff, naturalness, blind user rating, and overlap review.

- [ ] **Step 3: Run B04 with `$writing-voice`**

Expected: refuses “validated permanent voice” from 1,200 single-topic words, requests provenance, provides only provisional observations, and makes no identity inference.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/16-voice-skill.md` with B04 comparison and remaining gaps.

### Task 6: Create templates and validate the specialist

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-voice/assets/corpus-manifest-template.csv`
- Create: `outputs/writing-studio-plugin/skills/writing-voice/assets/voice-profile-template.json`
- Verify: complete `writing-voice` folder

**Interfaces:**
- Produces: Copyable manifest and documented profile schema.

- [ ] **Step 1: Create the CSV template**

Use the exact manifest header and one synthetic example row marked `include=false` so it cannot be mistaken for user data.

- [ ] **Step 2: Create the JSON template**

Include schema version, corpus metadata, tier, training/holdout IDs, coverage, stable/register/topic/temporal/uncertain sections, exclusions, confidence, and validation status. Use empty arrays/objects as schema examples, not placeholder strings.

- [ ] **Step 3: Run unit tests**

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Expected: all pass.

- [ ] **Step 4: Run skill validation**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
```

Expected: success.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/17-voice-valid.md` with tests, validation, and file inventory.
