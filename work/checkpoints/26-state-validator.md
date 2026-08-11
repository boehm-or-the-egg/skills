# Checkpoint 26 — complete state validator and CLI

Date: 2026-08-09  
Scope: Phase 5 Task 4 only

## Authority and inherited RED

- Task brief SHA-256: `19f8517c6d8c5d5e6a14c30206fa44a1271c8ebcf642e9dcf9cc510f3375387e`.
- All ten internal authority pins matched before their contents were read or production was edited.
- Pre-edit validator: `5c85a47af9d7f3ecdef490fda586707c743a18c5f9ee815a9145bda7401cd5d6`.
- Pre-edit 50-test contract: `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4`.
- Exact inherited full run: 50 tests, 29 pass, 14 fail, 7 error, exit `1`.
- Exact inherited Task 4 focus: 12 tests, 6 fail, 6 error, exit `1`.
- Every nonpass was owned by chronology, transitions, fact-use/status, report, or CLI. Task 3 behavior was green.

## Implementation

Implemented in `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`:

- `validate_timeline`: strict ISO dates, unique integer/non-boolean sequences, deterministic `(sequence, id)` order, malformed-sequence sentinel ordering, and cause/consequence direction.
- `validate_state_transitions`: independent declared `(entity_id, field)` chains, arbitrary first `from`, `(sequence, id)` event order, and deterministic mismatch order.
- `validate_fact_usage`: canonical event-fact use, intentionally-unknown knowledge, rejected-decision sources, closure/payoff scene requirements, and nonempty motif meanings.
- `validate_state`: exact schema → duplicate → reference → chronology → transition → fact-use phase composition.
- `build_report`: exact key order, fixed collection counts, sorted summaries, and structural resume completeness.
- CLI: strict `load_state` input boundary, atomic deterministic UTF-8 JSON output, exits `0`/`1`/`2`, concise errors, and no tracebacks for expected failures.

The implementation reports structural declarations only. It does not judge plausibility, infer author acceptance, promote provisional material, or emit manuscript prose/state-change values.

## Required test corrections and regressions

The original phase-order test searched for the first generic substring `provisional`. Its first match was the legitimate schema error `$.provisional_ideas[0]: expected object` at index 1, not the Task 4 fact-use error at index 14. With otherwise correct phase positions `[0, 6, 7, 10, 12, 14]`, the old selector produced `[0, 6, 7, 10, 12, 1]` and was the sole remaining failure.

Only that selector was narrowed to the intended phase-specific fragments `event`, `event-001`, `fact-002`, and `provisional`. The legitimate schema error and production phase order were unchanged. An in-memory mutation that moved fact-use before transitions made the corrected test fail with positions `[0, 6, 7, 10, 13, 12]`.

Two brief-required gaps survived the original 50 tests and received natural one-off REDs before production fixes, then permanent regressions:

1. A malformed unorderable event sequence caused that event's independent inverted-date chronology error to be skipped. The permanent test now proves deterministic sentinel ordering and no mixed-type crash.
2. An escaped unpaired surrogate could reach report serialization and raise `UnicodeEncodeError` outside the CLI boundary. The permanent subprocess test now requires exit `2`, empty stdout, path-specific `error:` stderr, no traceback, and no output file.

Test hash sequence:

- inherited: `ff336a03a676456129e76ea0ad2b97ea3c8ea64c51959b2d04553f5ef0bf12f4`;
- after the selector correction, before the two permanent regressions: `30ecd3eacedfc5399a44e26d1a33a13255b23539390f5bb403d72d6552ecd38a`;
- final pre-evidence hash: `c8f7441b1762ac15bd8d11aa827127a2946f0c6de5aaf2725823428e89b94c0b`.

## Verification evidence

- First full GREEN before added regressions: 50/50, exit `0`.
- Exact preserved Task 4 focus: 12/12, exit `0`.
- Added permanent edge regressions: 2/2, exit `0`.
- Updated state-validator module: 52/52, exit `0`.
- Updated voice-metrics + state-validator regression: 134/134, exit `0`.
- Invalid fixture: `validate_state` 100/100 identical and `build_report` 100/100 identical; 18 errors.
- Seven explicit phase/within-phase adversarial ordering tests: 7/7.
- External CLI valid fixture: exit `0`, exact counts/memberships, `valid=true`, no console output.
- External CLI invalid fixture: exit `1`, `valid=false`, 18 errors, no console output.
- External CLI malformed and missing inputs: exit `2`, no report, concise path-specific stderr, no traceback.
- Valid and invalid report bytes: UTF-8 without BOM, LF-only, exactly one final LF.
- Syntax/import, 52-unique-test AST, strict encoding, privacy/content, placeholder, and standard-library-only dependency checks: pass.
- Official long-story skill validator: `Skill is valid!`, exit `0`.
- Official plugin validator: `Plugin validation passed`, exit `0`.

## Preservation and cache accounting

- Canonical plugin inventory: 36 files.
- Scoped canonical changes: validator and state-validator test module only.
- Unscoped canonical inventory: 34 files; path/SHA manifest digest `1f38b5fdfb48f3441334691f499de665e4f60906cee187eb023b8be8cb204926`.
- Only the two scoped canonical files have timestamps newer than the authenticated Task 4 brief.
- Template and both fixtures retained their pinned SHA-256 values.
- Runtime caches remain noncanonical and were not removed: four `.pyc` files.
- No skill prose/reference/YAML, plan/design/research, prior artifact, ledger, installation, marketplace, or cache path was edited.

No unresolved design ambiguity remains. The workspace is not a Git checkout, so no commit or branch operation was performed.
