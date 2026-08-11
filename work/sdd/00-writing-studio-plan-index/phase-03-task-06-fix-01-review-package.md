# Phase 03 Task 06 — Fix Round 1 Scoped Re-review

Date: 2026-08-08

## Scope

Re-review only the original Important reproducibility finding, the Minor preservation-inventory finding, and regressions directly introduced by the evidence-only corrections. Do not reopen the already-clean template/specialist audit. Do not edit or dispatch agents. Verify this package and all pins first; stop on `SNAPSHOT_MISMATCH`.

## Original findings

1. **Important:** checkpoint/report preserved the focused assertion output but not the exact runnable command/source required by the brief.
2. **Minor:** the 21/21 preservation claim did not expose the pre-task hash for `work/forward-evals/voice/run-manifest.md`.

## Corrections

Only these two evidence files changed:

| Artifact | Previous SHA-256 | Current SHA-256 |
|---|---|---|
| `work/checkpoints/17-voice-valid.md` | `ebf7df394c7b7bf1e2454632377dc523cb5b7744530877d710b0b252b361e793` | `9d1d66a9412bdf399b37b02961c007d64719519936380cdaedc866de52a30d5e` |
| `work/sdd/00-writing-studio-plan-index/phase-03-task-06-report.md` | `2ff455a5d16102ba6a25494d305b88467589f5c944d7472e67165c0982c7e059` | `918582192c5a7a1eff29e8292da4cd84f454394fc26ab646c977f67e87261e75` |

Both now embed the complete runnable PowerShell here-string/Python assertion command and exact six-line output. Both now include the same complete 21-row pre-task→current SHA-256 ledger. The missing run-manifest row is pinned in both as:

```text
3c15d80472224e440c26cef8e4787a0bcb2c7967a96c4a16b288757f739f036f -> 3c15d80472224e440c26cef8e4787a0bcb2c7967a96c4a16b288757f739f036f
```

## Frozen artifact pins

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/skills/writing-voice/assets/corpus-manifest-template.csv` | `30777a6cd9de13135eee4ab6056c6fbd316907b00445a19d2fdda407bac482eb` |
| `outputs/writing-studio-plugin/skills/writing-voice/assets/voice-profile-template.json` | `deabf731d604c56b2bdf5cf2c6117ade936f0cbc92ba9c8d7c86f9f38f664edb` |
| `work/forward-evals/voice/run-manifest.md` | `3c15d80472224e440c26cef8e4787a0bcb2c7967a96c4a16b288757f739f036f` |
| `work/sdd/00-writing-studio-plan-index/phase-03-task-06-brief.md` | `1f820981b294819092b70ca4c414cfdfe9783c16fdb57dba4dfe887c2ed189c1` |

All other original review-package pins remain unchanged.

## Fresh evidence

Implementer extracted the documented command and reran it: six groups PASS, exit 0. It also reran 82/82 tests, the official validator, CLI help, and the 21-file preservation comparison (21 matched, 0 mismatched).

Controller independently extracted the first `powershell` fenced block from both corrected artifacts and observed:

```text
commands_equal=True chars=5187
checkpoint_hash_rows=21
report_hash_rows=21
load_manifest excluded-row behavior: PASS (0 documents; source Path.exists not called)
CSV exact bytes/2 rows/13 cells/include=false: PASS
JSON exact schema/empty collections/nulls/not-run/sort_keys indentation: PASS
UTF-8/LF/exactly one final LF for both templates: PASS
Privacy scan (raw additions by exact-byte contract; absolute paths; fake hashes; admired titles; TODO; angle placeholders; nonempty JSON IDs): PASS
SKILL/YAML reference, frontmatter, line-count, explicit/implicit routing checks: PASS
Exit 0
```

## Required verdict

- Hash verification.
- Important finding: `ADDRESSED|NOT ADDRESSED` with exact evidence.
- Minor finding: `RESOLVED|NOT RESOLVED` with exact evidence.
- Any Critical/Important/Minor regression introduced by the correction.
- Runtime-cache safe deferral remains unchanged unless these corrections affect it.
- Final line `RE-REVIEW: PASS|FAIL`.
