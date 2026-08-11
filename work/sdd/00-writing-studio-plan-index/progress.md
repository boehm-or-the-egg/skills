# SDD ledger — plan: outputs/implementation-plans/00-writing-studio-plan-index.md

Execution adaptation: this workspace is intentionally not a Git repository. The approved plan forbids initializing Git solely for this task. Use isolated reports, checkpoints, file inventories, hashes, and direct read-only review instead of commits and Git diff packages.

## Global constraints

- Preserve the approved hybrid architecture: one parent skill and exactly three specialist skills.
- Establish and save no-skill baselines before creating `outputs/writing-studio-plugin/`.
- Use only synthetic, public-domain, or explicitly authorized text in deliverables and evaluations.
- Keep user-facing deliverables under `outputs/`; keep raw test transcripts and execution artifacts under `work/`.
- Keep every `SKILL.md` under 500 lines with only `name` and `description` frontmatter fields.
- Use forward slashes in plugin-internal paths.
- Do not install the plugin or modify a marketplace without a separate user request.
- Test deterministic scripts with RED-GREEN evidence and forward-test each skill before moving to the next.

## Phase ledger

Phase 1: in progress — baseline evaluations (`01-baseline-evaluations.md`)
Phase 1: fix round 1/5 started — rerun ten scenarios in ten isolated contexts; preserve grouped run as invalid audit evidence; rescore without manufacturing rationalizations.
Phase 1: fix round 1/5 complete (4 addressed, 0 open; non-Git checkpoint package `phase-01-fix-01-review-package.md`).
Phase 1: complete (review clean; controller verification: `PASS scenarios=10 prompts_exact=10 agents_distinct=10 results=10 scores=10 checkpoints=3 plugin_absent=true`).
Phase 2: pending — plugin scaffold and parent skill (`02-parent-package.md`)
Phase 2: in progress — production artifacts and deterministic validation first; fresh forward tests will be dispatched by root after the implementer releases the sole respondent slot.
Phase 2: task review failed — missing fresh no-skill B05 rerun; accepted B10 coverage says five paragraphs for a four-paragraph passage; checkpoint 08 fix history was not fully hash-bound.
Phase 2: minor (deferred) — B10-r4 used `medium-high` although the production contract enumerates `low`, `medium`, or `high`.
Phase 2: minor (deferred) — score-evidence.md retains an initial 36/41 summary before its later final 41/41 table, creating a conflicting lead summary.
Phase 2: fix round 1/5 started — produce a fresh exact no-skill B05 rerun, obtain a B10 result with exact coverage and canonical confidence, correct evidence summaries/checkpoints, and hash-bind the complete fix history.
Phase 2: fix round 1/5 complete (3 addressed, 0 open — fresh no-skill B05 evidence; exact B10 coverage; complete B10 history; scoped package `phase-02-fix-01-review-package.md`).
Phase 2: complete (non-Git hash snapshot; controller validation PASS; task re-review clean).
Phase 3: pending — authorized-corpus voice specialist (`03-writing-voice.md`)
Phase 3: in progress — writing-voice specialist (`03-writing-voice.md`).
Phase 3 Task 1: in progress — initialize specialist and explicit-invocation interface.
Phase 3 Task 1: complete (non-Git hash snapshot; spec PASS; quality APPROVED; no findings).
Phase 3 Task 2: in progress — manifest validation, whole-document split, and corpus tier.
Phase 3 Task 2: task review failed — 3-document/0.4 holdout boundary violates the two-holdout rule; reordered complete headers lack a mutation-bearing test.
Phase 3 Task 2: minor (deferred) — metadata/privacy test does not assert the exact dataclass field set or prove source files are never opened, although current production respects the boundary on inspection.
Phase 3 Task 2: fix round 1/5 started — add boundary coverage, correct split sizing, and prove ordered-header test effectiveness.
Phase 3 Task 2: fix round 1/5 re-review failed — ordered-header finding addressed; split still excludes the exact-one-document boundary (for example, five documents at 0.2), contrary to “not more than one”; the explicit four-document/0.25 exception remains required.
Phase 3 Task 2: fix round 2/5 started — add the exact-one boundary regression, preserve the explicit four-document/0.25 exception, correct the split condition, and update evidence.
Phase 3 Task 2: fix round 2/5 complete (1 addressed, 0 open; scoped package `phase-03-task-02-fix-02-review-package.md`).
Phase 3 Task 2: complete (non-Git hash snapshot; original header finding and holdout boundary both addressed; scoped re-review PASS; deferred Minor preserved).
Phase 3 Task 3: in progress — deterministic text metrics and privacy-safe profile construction.
Phase 3 Task 3: task review failed — synthetic sentence-boundary punctuation can flip aggregate coverage; tokenizer coverage accepts Latin characters the tokenizer drops; Windows output is CRLF instead of exact LF; required range/MATTR/question-exclamation math lacks mutation-bearing assertions; top-level coverage holdout isolation is unprotected.
Phase 3 Task 3: fix round 1/5 started — remove aggregate-metric contamination, align Unicode Latin tokenization and coverage, enforce byte-exact LF output, add numeric math and coverage-isolation tests, and correct evidence claims.
Phase 3 Task 3: fix round 1/5 re-review failed — all five original findings addressed, but the form-feed document delimiter leaked into public `analyze_text` semantics and violates the `.?!`-only sentence rule for real source form feeds.
Phase 3 Task 3: fix round 2/5 started — isolate the document-boundary sentinel to aggregate analysis, preserve public `.?!` semantics, and protect both public form-feed and aggregate document-boundary behavior.
Phase 3 Task 3: fix round 2/5 re-review failed — public semantics are restored, but a real source form feed collides with the aggregate sentinel and overcounts sentences.
Phase 3 Task 3: fix round 3/5 started — remove sentinel joining entirely; analyze whole documents independently, then merge derived tokens/sentences/paragraphs/counts with source-only coverage.
Phase 3 Task 3: fix round 3/5 complete (collision addressed, 0 open; scoped package `phase-03-task-03-fix-03-review-package.md`).
Phase 3 Task 3: complete (non-Git hash snapshot; 57 tests; controller verification PASS; scoped re-review clean with no findings).
Phase 3 Task 4: in progress — candidate comparison, phrase overlap, temporal drift, and three-command CLI.
Phase 3 Task 4: task review failed — mixed profile metric keys can leak `TypeError`; impossible cross-inverted range relationships are accepted; finite extremes can overflow derived values into non-standard `Infinity` JSON; the malformed-range mutation map overstates coverage.
Phase 3 Task 4: fix round 1/5 started — normalize malformed mappings to `ValueError`, enforce basic range invariants, reject non-finite derived/serialized output, add behavior-bearing regressions, and correct evidence claims.
Phase 3 Task 4: fix round 1/5 complete (3 Important addressed, 0 open; Minor evidence claim resolved; scoped package `phase-03-task-04-fix-01-review-package.md`).
Phase 3 Task 4: complete (non-Git hash snapshot; 82 tests; controller verification PASS; scoped re-review clean with no regressions).
Phase 3 Task 5: in progress — authorized-corpus voice workflow and operational analysis/privacy/verification references; independent B04 evidence remains root-controlled after production handoff.
Phase 3 Task 5: complete (spec PASS; quality APPROVED; B04 14/14 generic and 7/7 focused with no zero-tolerance failure; one stale-report Minor corrected and scoped re-review PASS).
Phase 3 Task 6: in progress — copyable manifest/profile templates and final specialist validation.
Phase 3 Task 6: task review failed — focused template assertions preserve output but not the exact runnable command/source; the 21/21 preservation claim omits the recoverable pre-task hash for the B04 run manifest.
Phase 3 Task 6: fix round 1/5 started — embed and rerun the exact focused assertion command in both evidence artifacts and make the complete 21-file pre/post hash inventory self-contained; keep templates and production frozen.
Phase 3 Task 6: fix round 1/5 complete (Important reproducibility finding addressed; Minor preservation inventory resolved; 0 regressions; scoped re-review PASS).
Phase 3 Task 6: complete (templates correct; 82 tests; validator/CLI/focused checks PASS; runtime cache safely deferred to mandatory Phase 6 cleanup).
Phase 3: complete — `writing-voice` specialist is review-clean with authorized-corpus workflow, deterministic metrics/CLI, independent B04 behavior evidence, and inert templates.
Phase 4: in progress — manuscript diagnostics specialist (`04-manuscript-diagnostics.md`).
Phase 4 Task 1: in progress — initialize diagnostics skill and implicit-invocation interface.
Phase 4 Task 1: complete (non-Git hash snapshot; spec PASS; quality APPROVED; no findings).
Phase 4 execution order: dependency-first adaptation — implement Task 3 and Task 4 references/assets before final Task 2 router and B06 behavior, because the approved Task 2 interface consumes those later-task files.
Phase 4 Task 3: in progress — diagnostic taxonomy, reproducible diagnostic tests, and evidence/sampling rules.
Phase 4 Task 3: complete (non-Git hash snapshot; spec PASS; quality APPROVED; no findings).
Phase 4 Task 4: in progress — severity/confidence rules, diagnosis-card quality gate, and reusable report asset.
Phase 4 Task 4: task review failed — the synthetic mask/reveal probe removes the symptom and localizes it but cannot discriminate the claimed missing-transition mechanism from cueing, reversal, continuity, or imagined/later-time alternatives; its Testability 2 and 11/12 score are overstated.
Phase 4 Task 4: fix round 1/5 started — keep production frozen; replace only the synthetic evidence probe with a control-versus-causal-bridge-versus-cue-only comparison that can distinguish mechanisms, then rescore honestly.
Phase 4 Task 4: fix round 1/5 complete (mechanism discrimination addressed; Testability 2 and 11/12 independently confirmed honest; 0 regressions; scoped re-review PASS).
Phase 4 Task 4: complete (severity/confidence/gate and report asset review-clean).
Phase 4 Task 2: in progress — install the final diagnostics router/output contract, then root-orchestrate exact unchanged B06 response/scoring/checkpoint evidence.
Phase 4 Task 2: complete (spec PASS; quality APPROVED; exact B06 14/14 generic and 7/7 missing-input focus; honest no-excerpt coverage boundary; no findings).
Phase 4 Task 5: in progress — three fresh supplied-passage diagnostics tests, independent scoring, validation, and checkpoint 22.
Phase 4 Task 5: complete (D01 14/14+9/9, D02 14/14+9/9, D03 13/14+9/9; no zero-tolerance failures; no production correction required; validators and 82 tests PASS).
Phase 4 full review: in progress — fresh specification, evidence, preservation, and quality audit.
Phase 4: complete (full review spec PASS; quality APPROVED; 70 unique pins matched; B06/D01/D02/D03 independently rescored clean; no findings).
Phase 5 Task 1: in progress — initialize and validate the long-story architect scaffold without downstream behavior.
Phase 5 Task 1: complete (spec PASS; quality APPROVED; 29/29 preserved; exact 31-file canonical inventory; no findings).
Phase 5 Task 2: in progress — define schema 1.0 fixtures and behavior-bearing validator tests, then capture the natural missing-module RED.
Phase 5 Task 2: task review failed — reference-family coverage, event-order transition semantics, within-phase deterministic ordering, and populated report/resume semantics were not fully behavior-locked.
Phase 5 Task 2: fix round 1/5 started — strengthen tests only, preserve fixtures unless narrowly necessary, keep validator absent, and recapture the exact natural RED plus evidence.
Phase 5 Task 2: fix round 1/5 incomplete — full reference coverage and report semantics addressed, but sequence-ID tie-breaking and four composite within-phase ordering contracts remain under-tested.
Phase 5 Task 2: fix round 2/5 started — add conflicting precedence/tie cases for every required ordering tuple, correct evidence overclaims, and preserve the natural missing-module RED.
Phase 5 Task 2: fix round 2/5 incomplete — event-ID transition and most tuple keys addressed, but reference kind/owner-ID, chronology sequence, and fact-use context-kind remain correlated with lexical IDs.
Phase 5 Task 2: fix round 3/5 started — use deliberately opposing identifiers/targets so incomplete or correlated ordering implementations cannot pass.
Phase 5 Task 2: fix round 3/5 incomplete — owner-kind/ID, chronology, and fact-use correlations addressed; one reference field-vs-target correlation remains.
Phase 5 Task 2: fix round 4/5 started — replace the single correlated reference-field pair with opposing target order and correct evidence.
Phase 5 Task 2: fix round 4/5 complete (all four original Important findings addressed; 47 tests + 48 reference cases; natural RED preserved; scoped re-review PASS).
Phase 5 Task 2: complete (schema/template/fixtures and behavior-bearing RED contract review-clean).
Phase 5 Task 3: in progress — implement strict input, structural schema, global IDs, and full reference validation to the reviewed partial-GREEN boundary.
Phase 5 Task 3: task review failed — required object/list containers explicitly set to `null` can evade type errors; project-ID duplicate participation and core schema → duplicate → reference phase order are not mutation-locked.
Phase 5 Task 3: fix round 1/5 started — add focused regressions for null containers, project-ID collisions, and core phase order, then make the minimum Task-3-only repair and correct evidence claims.
Phase 5 Task 3: fix round 1/5 complete — both Important findings addressed; 14/14 null-container cases, project-ID collision, and core phase order mutation-locked; 24/24 focused GREEN; scoped re-review PASS.
Phase 5 Task 3: complete (core schema/ID/reference boundary review-clean; full 50-test split remains 29 pass plus the exact 14 failures/7 errors owned by Task 4; final documentation-only re-review has no findings).
Phase 5 Task 4: in progress — implement chronology, declared transitions, fact-use/status rules, deterministic report construction, and validator CLI to full GREEN.
Phase 5: in progress — long-story architect specialist (`05-long-story-architect.md`).
Phase 6: pending — integration and release (`06-integration-release.md`)

## Deferred minors and rulings

None.
