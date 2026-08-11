# Phase 3 Task 2 fix round 1 review snapshot

Task brief: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-brief.md`  
Original review package: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-review-package.md`  
Implementer report: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md`

This is a non-Git workspace. Recompute every current hash before reviewing; return `SNAPSHOT_MISMATCH` if any current hash differs. This is a scoped re-review of the two Important findings from the original review. Do not reopen clean Task 1 scope or expand the deferred Minor finding.

## Original findings to re-review

1. **Important — holdout sizing:** `split_documents` used a `len >= 5` gate for two holdouts, so three documents at `holdout_fraction=0.4` incorrectly produced one holdout even though two are feasible within one document of the requested count and one training document remains.
2. **Important — ordered-header test quality/evidence:** the suite did not meaningfully protect exact header ordering; replacing ordered equality with unordered set equality remained green, while the report overstated mutation coverage.
3. **Minor — deferred, not in this fix:** the metadata/privacy test does not assert the exact dataclass field set or independently prove that source contents were not read. Production still respected the boundary. Keep this deferred unless the fix itself introduced a regression.

## OLD → NEW hashes

```text
UNCHANGED
4e5f4c625de1c850936d058440c9aebcdb2d209c4b94e8237284638d484f0599  work/sdd/00-writing-studio-plan-index/phase-03-task-02-brief.md
8a160884b29b9adac3121d2ad0e72f7791c1741969358f374ec497d0af2097ae  outputs/writing-studio-plugin/skills/writing-voice/SKILL.md
e85f6ff0fbcdac048323b9f23c7430939a74310c06b567588ad4f7351f09efed  outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml

CHANGED
b761e46d7798e4def7edbe97a50effef8dd4ae3455d40b4c299f746175aa36aa -> 463f62effdc7ec455150216d08e51f5b69dac45142db7cff00bba40aa8af6cb2  outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
167f8c85e57694c778bafa7e599b180c08dcd242074d6c2c0a71db073e7eddf3 -> 987e8c23d826b6df9f6a4e5e972ab2cf4337290cfb99b25019e7a79017464670  outputs/writing-studio-plugin/tests/test_voice_metrics.py
5a7e9f9e32131b432e9d1c7ca023bc15c98aa9c462fd1c82ff5cb7dcffd4ec9b -> c58e1399e626558bc4459b0d916d9c6a5a96336c9340fb2a45f8181052562edf  work/checkpoints/13-voice-manifest.md
e3e5aa2084d8e68cdf5050627a72c405c8aad7f706578a999b43e57e2b493558 -> dce251f40395bab1aa2d21524c93117c29fadedd864d48d5378f00daa49d11dc  work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md
```

## Correction landmarks

- Ordered header equality remains restored at `voice_metrics.py:56`; a complete reordered-header test is at `test_voice_metrics.py:112`.
- Requested-count sizing is at `voice_metrics.py:127-131`; the three-document/0.4 regression test is at `test_voice_metrics.py:190`.
- The report and checkpoint record the natural RED for the three-document boundary, a temporary unordered-header mutation RED, restoration, and final GREEN.

## Controller verification

Fresh controller command:

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Fresh result:

```text
Ran 22 tests in 0.055s
OK
Exit code: 0
```

The recorded natural RED is `1 != 2` for three documents at 0.4. The recorded controlled mutation RED changes ordered header equality to set equality and makes `test_rejects_reordered_complete_header` fail because the code proceeds to source validation instead of rejecting the header. The correct implementation was restored before the final 22-test GREEN and before the hashes above were computed.

## Re-review contract

Read the brief, original review package, current script, current tests, report, and checkpoint. Recompute the hashes. For each original Important finding, return exactly one of:

- `Finding 1: ADDRESSED|NOT_ADDRESSED`
- `Finding 2: ADDRESSED|NOT_ADDRESSED`

Then inspect the four changed files only for regressions introduced by this correction. Preserve the Minor finding as deferred unless the correction worsened it. Do not edit files and do not dispatch agents. End with exactly:

`RE-REVIEW: PASS` or `RE-REVIEW: FAIL`
