# Phase 3 Task 2 fix round 2 review snapshot

Task brief: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-brief.md`  
Prior scoped review: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-fix-01-review-package.md`  
Implementer report: `work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md`

This is a non-Git workspace. Recompute each current hash and return `SNAPSHOT_MISMATCH` if any differs. This review is limited to the one finding left open by fix round 1 and regressions introduced by fix round 2. Finding 2 was already `ADDRESSED`; the Minor remains deferred.

## Open finding

`Finding 1: NOT_ADDRESSED` because the first correction used `< 1`, while “without violating the requested fraction by more than one document” includes an exact difference of one. Five documents at `0.2` must use two holdouts, while the explicit four-document/0.25 case must continue to use one.

## OLD → NEW hashes

```text
UNCHANGED
4e5f4c625de1c850936d058440c9aebcdb2d209c4b94e8237284638d484f0599  work/sdd/00-writing-studio-plan-index/phase-03-task-02-brief.md
8a160884b29b9adac3121d2ad0e72f7791c1741969358f374ec497d0af2097ae  outputs/writing-studio-plugin/skills/writing-voice/SKILL.md
e85f6ff0fbcdac048323b9f23c7430939a74310c06b567588ad4f7351f09efed  outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml

CHANGED IN FIX ROUND 2
463f62effdc7ec455150216d08e51f5b69dac45142db7cff00bba40aa8af6cb2 -> 2815b6055ff3d42345ae1301ea061f748b0ff2b9f280e964e2eaafc91cf34769  outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
987e8c23d826b6df9f6a4e5e972ab2cf4337290cfb99b25019e7a79017464670 -> 10809437d400e8052db4b0a51499121473b6e3ea3e4f0612149b574e79add8e9  outputs/writing-studio-plugin/tests/test_voice_metrics.py
c58e1399e626558bc4459b0d916d9c6a5a96336c9340fb2a45f8181052562edf -> f28edcc13252a7b21097c6e39f186ce16212111be00425bcc4b190a9866c7a4c  work/checkpoints/13-voice-manifest.md
dce251f40395bab1aa2d21524c93117c29fadedd864d48d5378f00daa49d11dc -> cef89d52821d66e35c45ad9828447397ca7066930b7947c5b3e14418672e92d2  work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md
```

## Correction and controller verification

- The implementation now permits `abs(2 - requested_count) <= 1` and separately preserves the exact four-document/0.25 exception.
- The new test `test_five_documents_at_point_two_fraction_has_two_holdouts` recorded a natural `1 != 2` RED before production changed.
- A focused GREEN covers 5/.2 → two, 4/.25 → one, and 3/.4 → two.
- Fresh controller full-module result:

```text
Ran 23 tests in 0.057s
OK
Exit code: 0
```

## Re-review contract

Read the brief, current implementation/test, and the fix-round-2 appendices in the report/checkpoint. Verify hashes. Inspect the changed files only for the open boundary and fix-round-2 regressions. Do not edit, dispatch, or reopen the addressed header finding and deferred Minor. Return:

`Finding 1: ADDRESSED|NOT_ADDRESSED`

End with exactly:

`RE-REVIEW: PASS` or `RE-REVIEW: FAIL`
