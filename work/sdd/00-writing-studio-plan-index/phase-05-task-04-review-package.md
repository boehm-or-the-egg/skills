# Phase 5 Task 4 Independent Review Package

Date: 2026-08-09  
Target: complete long-story project-state validator and CLI  
Mode: fresh reviewer, read-only

## Integrity gate

Root supplies this package hash after creation. Before review, recompute it and every pin below. Stop with `SNAPSHOT_MISMATCH` on any difference.

| Artifact | Required SHA-256 |
|---|---|
| `work/sdd/00-writing-studio-plan-index/phase-05-task-04-brief.md` | `19f8517c6d8c5d5e6a14c30206fa44a1271c8ebcf642e9dcf9cc510f3375387e` |
| `outputs/implementation-plans/05-long-story-architect.md` | `3fd2290ee075c456cfbb106067c4fd4ce0685f8554e6029ed439f5479993f415` |
| `outputs/writing-studio-design.md` | `e0866a33b6595737546f5b96676ae022ed85c7d43ec86edbfa684907932bff97` |
| `work/research/phase-05-state-contract.md` | `6db97208f3b66ca8df3caedf68a88fa4bd8eee3960e9ac4c8b8f2c67675be178` |
| Validator | `ee2cebf7ca0d72d9ebac04637e3bf4563e2ac863d19deaa8cc48b335e78e41af` |
| State-validator tests | `c8f7441b1762ac15bd8d11aa827127a2946f0c6de5aaf2725823428e89b94c0b` |
| Project-state template | `07ed109baf9b0f27cb1981fb77120a80d034fce0fabef4113d102c0b1e7bf19d` |
| Valid fixture | `beb3bc5b8454af8557be4eac2aaf67052b881cceafcd699ec1f8affc961fb3d9` |
| Invalid fixture | `b1c26e2ba3e49385ef9c0fd1ac43717e4ab0310328651f66dc661fde37464dfd` |
| Checkpoint 26 | `75c12601998fe9328fe6b511c4c0cf85b4fabbf9f65aded9b3f201b54cf1ac64` |
| Task 4 report | `024c53b698c22bfd67bc5185f3e0a976baf41a53355f2dd903c6fea80f6b735c` |
| Final Task 3 no-findings review | `0e4cc9d760ee1ac9a995806c1dbacedb294ce7dc383ef1bd7e6276cbff1d2175` |

Read every pinned artifact completely before judging.

## Verdict protocol

Findings first, ordered Critical, Important, Minor. Every actionable finding must cite exact file/line/test, authority, reproducer, and user impact. Distinguish production, test-contract, and evidence-only defects. Critical or Important means `REVIEW: FAIL`. End exactly `REVIEW: PASS` or `REVIEW: FAIL`.

## Review lenses

### 1. Task 3 preservation

Confirm all review-clean input/schema/null-container/global-ID/duplicate/reference behavior remains intact, including 14 null cases, project-ID collision, 48 reference matrix cases, core phase order, input error chaining suppression, and deterministic malformed-node handling. No schema/reference regression may be hidden by later phases.

### 2. Chronology

Audit `validate_timeline` for integer-not-bool unique sequences; strict `YYYY-MM-DD` or null; start/end interval order; later causes and inverted consequences; equal-date simultaneity; storage independence; and `(sequence, event_id)` error order. Directly probe malformed, mixed, huge/negative, duplicate, null-date, invalid calendar date, one-sided date, and cause/consequence cases. Confirm the malformed-sequence sentinel is deterministic and cannot collide unpredictably with well-formed order or leak a mixed-type comparison.

### 3. Declared transitions

Audit sorting by `(sequence,id)`, independent `(entity_id,field)` chains, arbitrary first `from`, no `current_state` bootstrap, later exact `from == prior to`, interleaving isolation, equal-sequence ID tie, malformed safe skip, and `(entity_id,field,sequence,event_id)` error order. Do not accept psychological-plausibility claims or prose/value leakage in errors.

### 4. Fact-use and status rules

Audit canonical-event fact use, prohibited provisional/rejected/inferred/contradicted/intentionally-unknown use, intentionally-unknown knowledge not marked known, canonical fact sourced by rejected decision, closed-thread closure scene, paid-promise payoff candidate, nonempty motif recurrence meaning, reference-valid status targets, and `(context_kind,context_id,fact_id)` ordering. Check malformed or unknown targets do not crash or produce misleading semantic errors.

### 5. Phase composition and deterministic failures

Require exact schema → duplicates → references → chronology → transitions → fact-use composition. Independently mutate or probe each order key and confirm the seven ordering tests are behavior-bearing. Review the corrected phase-selector test: it must select the intended fact-use error without suppressing the legitimate earlier `$.provisional_ideas` schema error and must fail under reordered composition.

### 6. Report

Audit exact nine-key insertion order, all 11 fixed counts, four sorted membership lists and exact fixture memberships, `valid`/errors/warnings consistency, and structural `resume_complete`. Probe missing/wrong/null/empty resume fields, malformed collections, duplicate IDs, and invalid state. Counts and memberships must not crash on malformed containers or convert artistic adequacy into a schema rule.

### 7. CLI and bytes

Freshly run valid, invalid, malformed JSON, missing file, unreadable/input error if feasible, output-write failure, non-existent output parent, and escaped unpaired-surrogate serialization cases. Require exits 0/1/2, report written only for 0/1, no misleading partial output on 2, concise path-specific `error:` stderr, no traceback, quiet success/validation-error console, strict standard JSON, UTF-8 no BOM, LF-only, one final LF, no NaN/Infinity, and deterministic ordering. Inspect whether output writes are sufficiently failure-safe for the brief; report any partial-file risk with a concrete reproducer.

### 8. Tests and TDD honesty

Reproduce inherited 29/50 and 6-fail/6-error RED from evidence or a controlled replay without altering files. Run current 52/52 and combined 134/134. Confirm 52 unique tests. Audit the single selector correction and two added permanent regressions: their natural RED evidence must be honest, and mutations reversing each behavior must fail. Search for contract behaviors that remain mutation-survivable.

### 9. Scope, dependencies, privacy, preservation, evidence

Require standard library only, public interfaces, syntax/import, strict encoding/final LF, privacy/content scans, official skill/plugin validators, canonical inventory 36, 34 unscoped pins preserved, four caches separate/unchanged, and no prohibited plan/template/fixture/skill/YAML/ledger/install/marketplace edits by the implementer. Reconcile every checkpoint/report claim with fresh outputs and hashes, including CLI 18-error invalid report, determinism 100/100, seven ordering tests, and final file totals.

## Constraints

- Read-only. Do not edit tests, production, evidence, ledger, or caches.
- Do not install or change marketplace state.
- Do not clean runtime caches.
- Do not infer artistic or authorial validity from structural success.
