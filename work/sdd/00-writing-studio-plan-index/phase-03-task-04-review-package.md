# Phase 3 Task 4 review snapshot

Approved phase plan: `outputs/implementation-plans/03-writing-voice.md`  
Binding task brief: `work/sdd/00-writing-studio-plan-index/phase-03-task-04-brief.md`  
Report/checkpoint: `work/sdd/00-writing-studio-plan-index/phase-03-task-04-report.md`, `work/checkpoints/15-voice-cli.md`

This is a non-Git workspace. Recompute all hashes before review and return `SNAPSHOT_MISMATCH` if any differs. Do not edit files, dispatch agents, or rerun the complete suite/CLI smokes.

## Immutable hashes

```text
205b0c414f1cfb33996d7874377b2290d26b63512cb93880b15a2d61d95c6e0f  outputs/implementation-plans/03-writing-voice.md
e629907e7340597e1a675d0d4525feea00afe1b5a4c540671cf81b4650804aac  work/sdd/00-writing-studio-plan-index/phase-03-task-04-brief.md
93c9e8a056adc09a21509d77683153c54f4b38ed5d827d2d4ffb4572b316b364  outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
812f2806a3527815c49c17c63dd3e471e2be793f88148fcf603176e962a76e81  outputs/writing-studio-plugin/tests/test_voice_metrics.py
07d31df77f7f6a83d5385bf6afc213ee7c0305076a9f2e6c6567f2a744921b7c  work/checkpoints/15-voice-cli.md
f0dd76e9510404ceeb6d87808e9f2656b5c2bbf843e81bef0aa675120555f344  work/sdd/00-writing-studio-plan-index/phase-03-task-04-report.md

PRESERVED REVIEWED ARTIFACTS
8a160884b29b9adac3121d2ad0e72f7791c1741969358f374ec497d0af2097ae  outputs/writing-studio-plugin/skills/writing-voice/SKILL.md
e85f6ff0fbcdac048323b9f23c7430939a74310c06b567588ad4f7351f09efed  outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml
cb597383b66a19cc2d7fc60cf48b81079e75a51a4d7f8f4fcdac70f5e9d38c3a  work/checkpoints/14-voice-profile.md
ffcde3e6344774bccb97a5c6b939e667a87b4b3cf460257fbbf33e464aede8f2  work/sdd/00-writing-studio-plan-index/phase-03-task-03-report.md
f28edcc13252a7b21097c6e39f186ce16212111be00425bcc4b190a9866c7a4c  work/checkpoints/13-voice-manifest.md
cef89d52821d66e35c45ad9828447397ca7066930b7947c5b3e14418672e92d2  work/sdd/00-writing-studio-plan-index/phase-03-task-02-report.md
```

The production/test hashes supersede Task 3 by adding Task 4 behavior. All 57 reviewed prior tests remain present and green; prior task evidence/scaffold hashes are unchanged.

## Controller verification

Fresh controller commands/results:

```text
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
Ran 76 tests in 0.709s
OK

python -m py_compile outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
Exit code: 0

python outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py --help
Shows required {profile,compare,drift}; exit 0
```

The implementer’s external smokes used an isolated synthetic corpus and then removed it. Checkpoint 15 records three exit-0 commands with parsed results, two expected exit-2 cases, and zero privacy-scan matches across four persisted outputs/six patterns.

## Binding review lens

### Comparison

- Exact deterministic top-level schema; only distributions/rates/diversity features; separate training/holdout p10–p90 and min–max fits; correct denominators and zero behavior.
- Correct z-score and explicit null for zero variance or missing holdout; candidate coverage warning and stable semantic/naturalness/non-identity reminders.
- Profile/range validation converts expected malformed input to `ValueError`, rejects booleans/non-finite/negative stdev/inverted bounds, and does not leak `KeyError`/`TypeError`.
- Inspect relational range invariants and finite derived arithmetic skeptically; distinguish a real requirement defect from optional hardening.
- No candidate prose, timestamp, identity inference, authorship verdict, or universal/permanent claim.

### Phrase overlap

- Exact eight-token acceptance/seven-token rejection; Unicode Latin case/whitespace normalization; deterministic maximal contiguous blocks; dedup/containment/order.
- Exactly positions/count/hash fields, exclusive token ends, SHA-256 of one-space normalized tokens, never matched/source/candidate prose.
- Three explicit common phrases of at least eight tokens; exact full-match exclusion without erasing a longer distinctive block; valid `min_tokens` handling.
- Inspect repeated-token/repeated-block and iterable edge cases for correctness, privacy, and pathological duplicates.

### Drift

- Reads only persisted training date strata; never source/provenance paths.
- Valid usable-stratum filtering; candid insufficient-data; deterministic usable date ordering; earliest/latest feature intersection; exact absolute/relative delta rules and zero handling.
- Nonempty string dates, finite leaves, and malformed structures handled as specified; descriptive caution rejects identity/psychological inference.

### CLI/evidence

- Exact three command forms; profile passes manifest provenance; JSON/Markdown exact content boundary; no source/candidate prose or paths.
- Expected input failures alone become one-line stderr/exit 2; argparse exit 2 remains; unexpected exceptions propagate.
- JSON output uses deterministic UTF-8/LF writer; Markdown output uses LF.
- Tests are behavior-bearing and mutation claims honest. Natural missing-function RED predates production; later NaN/mixed-key REDs predate their hardening fixes; final GREEN and external evidence are internally consistent.
- Standard library only; no Task 5 prose or prior-evidence edits; all 57 reviewed tests preserved.

## Reviewer contract

Read all pinned task files and the relevant current code/tests. Return:

- `Spec compliance: PASS|FAIL`
- `Task quality: APPROVED|CHANGES_REQUIRED`

List Critical, Important, and Minor findings with exact paths/lines and concrete failure modes. Treat performance limitations as findings only when they break the approved contract. Do not edit, rerun the full suite/smokes, or dispatch. End with a concise summary.
