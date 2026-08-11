# Phase 3 Task 3 fix round 1 review snapshot

Original review package: `work/sdd/00-writing-studio-plan-index/phase-03-task-03-review-package.md`  
Binding brief: `work/sdd/00-writing-studio-plan-index/phase-03-task-03-brief.md`  
Current report: `work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md`  
Current checkpoint: `work/checkpoints/14-voice-profile.md`

This is a non-Git workspace. Recompute every current hash before review; return `SNAPSHOT_MISMATCH` if any differs. This is a scoped re-review of the five original Important findings plus regressions introduced by their correction. Do not reopen clean scope, edit, dispatch, or rerun the full suite.

## Original findings to re-review

1. Synthetic `.` document boundaries contaminate aggregate coverage and can flip `ab天地` from reduced to full.
2. Coverage accepts Unicode Latin letters that the bounded token regex drops, such as Extended-D `Ꜳ`.
3. `write_profile` uses translated text output on Windows, producing CRLF while a text-mode test/report falsely claims exact LF protection.
4. MATTR-over-50, metric-range numeric statistics, and question/exclamation math are not protected by mutation-bearing assertions.
5. The holdout mutation test does not assert top-level training-derived `coverage` remains isolated.

Original verdicts: `Spec compliance: FAIL`; `Task quality: CHANGES_REQUIRED`; no Critical or Minor findings.

## OLD → NEW hashes

```text
UNCHANGED
205b0c414f1cfb33996d7874377b2290d26b63512cb93880b15a2d61d95c6e0f  outputs/implementation-plans/03-writing-voice.md
993de03a4d1f2b2a0df9bf78dbd728cd2bfba905a306982cfe8f6e701c00c91f  work/sdd/00-writing-studio-plan-index/phase-03-task-03-brief.md
8a160884b29b9adac3121d2ad0e72f7791c1741969358f374ec497d0af2097ae  outputs/writing-studio-plugin/skills/writing-voice/SKILL.md
e85f6ff0fbcdac048323b9f23c7430939a74310c06b567588ad4f7351f09efed  outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml
f28edcc13252a7b21097c6e39f186ce16212111be00425bcc4b190a9866c7a4c  work/checkpoints/13-voice-manifest.md
cef89d52821d66e35c45ad9828447397ca7066930b7947c5b3e14418672e92d2  work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md

CHANGED
6b9a5b678e5c55b40efbe0e144f7cc2d7d60dbcdef88c18b11b8baf371eaacc3 -> 849ffa1f26e971619eef24fd9f946b8439134c005474fa8c6bf416a9cbdb6986  outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
8510966eeb55afbe5967ae7badea7c80ad7ab66cf95d0cb80a27b3e5ce25dea7 -> 80338cbba8ec2a7bd0371e6ac3537a88f4713ee882ee294f13a764790f4ce1f6  outputs/writing-studio-plugin/tests/test_voice_metrics.py
276db0893fedcbdc5ddb992da16e156b3660f70e707e35da890f385e39365d02 -> 4f65b8f5b983fdcc8795f7105a04c215d45852db4d41e345fe008a5ae1e40bff  work/checkpoints/14-voice-profile.md
7b59ae37e97913d55edb45c8c8c3bbd06daaff972cb2f2ca1f49d3a1a1a9649c -> d9b47b1b0be0390474af719e6263846cf31a9c9110e74f1d9095f2a2aff8df01  work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md
```

## Correction landmarks

- Private form-feed document boundary: sentence split at `voice_metrics.py:130`; source-only aggregate join at `voice_metrics.py:415-418`.
- Shared Unicode Latin predicate/scanner: `voice_metrics.py:298-320`; coverage reuses the predicate at `323-338`.
- Byte-exact writer: `voice_metrics.py:639-647`.
- Natural-defect tests: `test_profile_aggregate_coverage_uses_only_source_characters`, `test_tokenizer_accepts_extended_unicode_latin_letters`, and byte-level `test_write_profile_emits_deterministic_utf8_json_and_round_trips`.
- Numeric/isolation tests: `.03` 51-token MATTR, exact `[1,3,5]` range summary, exact question/exclamation rates, and exact top-level coverage equality after reduced holdout mutation.

The checkpoint/report appendices record three natural REDs, four narrow controlled mutation REDs with immediate restoration, a seven-test focused GREEN, a 54-test full GREEN, post-fix privacy/threshold/byte inspection, and corrected evidence claims.

## Controller verification

Fresh controller commands:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
python -m py_compile outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
```

Fresh result:

```text
Ran 54 tests in 0.628s
OK
Both exit codes: 0
```

## Scoped re-review contract

Verify current hashes, then read the changed implementation/tests and the fix appendices. For each original finding return exactly one line:

- `Finding 1: ADDRESSED|NOT_ADDRESSED`
- `Finding 2: ADDRESSED|NOT_ADDRESSED`
- `Finding 3: ADDRESSED|NOT_ADDRESSED`
- `Finding 4: ADDRESSED|NOT_ADDRESSED`
- `Finding 5: ADDRESSED|NOT_ADDRESSED`

Inspect only for regressions introduced by the fixes, including form-feed effects on sentences/paragraphs/rates, Unicode scanner/apostrophe behavior, privacy, and exact bytes. Confirm controlled mutations were restored and evidence claims match code/tests. List any new Critical/Important/Minor finding with exact paths/lines.

End with exactly:

`RE-REVIEW: PASS` or `RE-REVIEW: FAIL`
