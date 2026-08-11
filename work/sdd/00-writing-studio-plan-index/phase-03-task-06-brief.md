# Phase 3 Task 6 — templates and final writing-voice validation

Implement only Task 6 of `outputs/implementation-plans/03-writing-voice.md` after Task 5 is review-clean.

## Files in scope

- Create `outputs/writing-studio-plugin/skills/writing-voice/assets/corpus-manifest-template.csv`
- Create `outputs/writing-studio-plugin/skills/writing-voice/assets/voice-profile-template.json`
- Create `work/checkpoints/17-voice-valid.md`
- Create `work/sdd/00-writing-studio-plan-index/phase-03-task-06-report.md`

Do not modify any skill prose, reference, script, test, YAML, prior report/checkpoint, forward/baseline evidence, parent/other skill, plan, plugin metadata, or marketplace. Do not install, commit, or dispatch agents.

## CSV template

Write UTF-8 with LF endings, exactly two rows, and a final newline. The header must be byte-exact:

```csv
document_id,path,date,topic,register,audience,context,authorization,editing_level,collaborators,translation,ai_involvement,include
```

Use this fully synthetic example row so every field's expected shape is visible while the parser safely skips it before checking any path:

```csv
example-do-not-use,replace-with-authorized-source.txt,2026-01-01,example-topic,example-register,example-audience,example-context,self-authored,none,none,none,none,false
```

Do not add comments or blank rows. `include=false` is binding: the shipped example is not user data and cannot be ingested.

## JSON template

Write valid sorted/indented UTF-8 JSON with LF endings and one final newline. It is a copyable empty schema, not a generated profile and not a claim that validation occurred. Use this exact structure:

```json
{
  "schema_version": "1.0",
  "created_at": null,
  "provenance": {
    "manifest_path_sha256": null,
    "manifest_path_hash_status": "unavailable",
    "documents": {}
  },
  "corpus": {
    "tier": null,
    "total_word_count": 0,
    "document_count": 0,
    "strata": {
      "topic": {},
      "register": {},
      "date": {},
      "context": {}
    }
  },
  "training": {
    "document_ids": [],
    "metrics": {},
    "metric_ranges": {},
    "date_strata": {}
  },
  "holdout": {
    "document_ids": [],
    "metrics": {},
    "metric_ranges": {}
  },
  "exclusions": {
    "document_ids": [],
    "reason": null
  },
  "coverage": {
    "tokenizer": "latin-word-v1",
    "reduced": false,
    "reduced_document_ids": []
  },
  "confidence": {
    "level": null,
    "heuristic": true,
    "basis": []
  },
  "stable": [],
  "register": {},
  "topic": {},
  "temporal": [],
  "uncertain": [],
  "validation": {
    "status": "not-run",
    "checks": []
  }
}
```

`null`, empty arrays, empty objects, zeros, fixed schema/tokenizer identifiers, and the real `not-run` state are deliberate. Do not use `TODO`, `example`, angle-bracket placeholders, fake hashes, fake document IDs, fake confidence, raw prose, or source paths in JSON.

The computed core (`schema_version` through `confidence`) mirrors `build_profile`; the five evidence-classification sections implement the approved human-analysis schema; `validation.status=not-run` prevents the template from masquerading as an evaluated profile.

## Required validation

Run and record:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
python outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py --help
```

Also prove with behavior-bearing focused checks:

- `load_manifest()` on the shipped CSV returns an empty list without attempting to open the synthetic path;
- CSV header and row are exact, there are exactly two rows, and the row has 13 cells with `include=false`;
- JSON parses and has exactly the specified top-level/core/trait/validation shapes;
- every training/holdout ID list and every trait collection is empty; tier, created time, confidence level, and exclusion reason are null; validation is `not-run`;
- no raw prose, absolute path, fake hash, named admired-work title, `TODO`, angle-bracket placeholder, or nonempty document ID appears;
- both files contain no CRLF and end in exactly one LF;
- `SKILL.md` reference to the CSV now resolves, all three references still resolve, frontmatter remains two-key/under 500 lines, literal `$writing-voice` remains, and implicit invocation remains false;
- script, test, YAML, Task 5 production/evaluation/checkpoint artifacts, and all prior Phase 3 checkpoints/reports retain their pre-task SHA-256 values.

Do not change production code or add unit tests solely to validate static templates; use focused read-only assertions and preserve their exact command/output in the report/checkpoint.

## Checkpoint and report

`work/checkpoints/17-voice-valid.md` must contain:

- full writing-voice file inventory with hashes;
- template semantic checks and byte-format results;
- unit-test/skill-validator/CLI results;
- preservation result;
- status and remaining limitations.

`phase-03-task-06-report.md` must state exact files changed, exact validation evidence, template-contract mapping, file inventory, self-review, and concerns. Return status, files changed, hashes, validation results, checkpoint/report paths, and concerns.
