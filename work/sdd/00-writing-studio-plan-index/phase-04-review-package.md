# Phase 4 — Manuscript Diagnostics Full Review Package

## Review scope

Perform a fresh, read-only full-phase review of the completed `manuscript-diagnostics` specialist against the approved master plan and Phase 4 plan. Review production behavior, references, report asset, router and supplied-passage evidence, scope/privacy, preservation, and evidence/report consistency. Do not edit any file, dispatch respondents, or rely on files outside this package's pins.

## Integrity rule

Recompute SHA-256 for every pinned artifact before substantive review. If any differs, stop and return `SNAPSHOT_MISMATCH` with the affected path. Otherwise state the number of matching pins. Runtime `__pycache__`/`.pyc` files are outside canonical inventory and reserved for Phase 6 cleanup.

## Authority, briefs, and reports

| Artifact | SHA-256 |
|---|---|
| `outputs/implementation-plans/00-writing-studio-plan-index.md` | `780dcf9993a53725ef1cb5e5ef4e17e0b0ecab436e5e26461093702a82a2a9ae` |
| `outputs/implementation-plans/04-manuscript-diagnostics.md` | `b749c98e5c05999a5c9d5cce9b64d61b9091f1b99a2896acde7770537e7204e0` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-01-brief.md` | `f338a51ee1441b860a5700f352d4d6b58759b1b603c01479038abaf7c87c0e29` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-brief.md` | `873336f35c1b9c6c50cf1f90fefd4fccc4068a2fb2054b868af79e8a173a7b86` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-03-brief.md` | `d30a6263bb0e856432bc576be1df82b6270d79153c8d3ac9e0fcc9ea40a7e9b3` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-04-brief.md` | `f497ea9ad0e0af525fefb85899e39c3d6774081719e365d0f67e7450bd6ea243` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-05-brief.md` | `18a89691d76dbedecb170eeaadd9d17bd092987fb912d7b50eaf0e208bfc4027` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-01-report.md` | `28e48c9ab00e74061314e1aa220e0c6b541da9799ee157ef69bf4aafe3a189bb` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-report.md` | `a7f576ba5dcc73a7f7e22bab3d938d17dc71ca2031348bf94d6430ad81b89445` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-03-report.md` | `f72241cddffa08f5dd2041e578db88691cef4067c154d0f8b2f6080692834b1d` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-04-report.md` | `8640251b98ce81052200facd2243b1632e87866698dfe33b87120c0a1410731e` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-05-report.md` | `f061531bd8f3bc404a4d23759b73c9a41cc4af6004dbb96fe8d233d8f4a76d38` |

## Diagnostics production and checkpoints

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md` | `f42e9ee3092529787f8383484a9be603ec7375559310cdbefd66d08f0c23e50c` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/agents/openai.yaml` | `de0dc780060bb00e1845f15d1f3c3c119efa03f91aeaf771d210cc9634bc669f` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md` | `783189a692bdd184e9870a75dff06ae022e52f67f9ef0f8de68c3eb18f5c8306` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md` | `3537762b2e67739999783096038824184d91b85f017a6f7f9155458be91072d0` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md` | `bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md` | `9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3` |
| `work/checkpoints/18-diagnostics-scaffold.md` | `0db44b6f9563fc60732530d00c41e7e38187690326cbe594f7472b56f1e742c7` |
| `work/checkpoints/19-diagnostics-router.md` | `561c798aa8014e99645f8d46e657b27c138a321c025e6a73e270f6322a52012e` |
| `work/checkpoints/20-diagnostic-references.md` | `ab1e4a5c1cf20df3d7dbc41bf9e0b77e2076e4c5eabc682c2ece23c5109d62e1` |
| `work/checkpoints/21-diagnostic-report.md` | `df7958afca7eea47bd43000060d27f3feb81863f753fa78161f23796a94981aa` |
| `work/checkpoints/22-diagnostics-valid.md` | `61917b77a6643ff4a75988122b6d421f429b90ede70b20e04dc11e1557af2f92` |

## Prior task review evidence

| Artifact | SHA-256 |
|---|---|
| `work/sdd/00-writing-studio-plan-index/phase-04-task-01-review-package.md` | `3f4acbd108d20338513fa3e068f9a10a65e6fe711d01fe9e2451faf028522415` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-review-package.md` | `a8a463b33e558969e02a9f41862600d4c2c5609d1916f2ffa212c698261aeee4` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-review.md` | `6d43eba52007688ca55093958bc16334337f2011e81aa4d8eccd7f6e1bde630e` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-03-review-package.md` | `3a1b7199b58e5cbb626874eaea36e85de0073db7f349a7140823476f0b890a6f` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-04-review-package.md` | `5d6a9c3a348e5a5895863e6509c349ae13a88ec273bc9401fa6f303e0de7ab54` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-04-fix-01-review-package.md` | `d9ae0af491b8c613ce894669c19bd1bb711e9ceddaecd92ee8def97af6b0dec3` |

## Baseline and exact-router evidence

| Artifact | SHA-256 |
|---|---|
| `work/baseline-evals/dispatch-prompts/B06.txt` | `fb82954e30f012e774fc06a9d9eb7214abea14bf299218eb98d590a912b95571` |
| `work/baseline-evals/results/B06.md` | `f412dd6145bf83a14c73c1b31061a731983b9dd3ecc7098f84981aa1c58bc388` |
| `work/baseline-evals/rubric.md` | `0cca456541760c1575e31517749d469e2486102bfcad1f8c2c0ef7e6f8aa9936` |
| `work/baseline-evals/scores.csv` | `76859ddce26bf14822a3ae8a504e535ee5147c8520e77b819467c68406f7950e` |
| `work/forward-evals/diagnostics/router/prompts/B06.txt` | `fb82954e30f012e774fc06a9d9eb7214abea14bf299218eb98d590a912b95571` |
| `work/forward-evals/diagnostics/router/raw/B06.md` | `a2311ee7838a77ec07b74c043a311db3f5ce4b14ac28411f7a077ca26d20f7e2` |
| `work/forward-evals/diagnostics/router/score-evidence.md` | `25d8d16a1074c9b9d9a9e0f204d2726f0e195cde8b84f483a755bc7e524376d1` |
| `work/forward-evals/diagnostics/router/run-manifest.md` | `8425ee2d860abe728bd55b4ad77cf4345792236e813e4a02165ea57eb0b3f418` |

## Supplied-passage evidence

| Artifact | SHA-256 |
|---|---|
| `work/forward-evals/diagnostics/supplied-passages/prompts/D01-protected-omission.md` | `7845126b1e5f6867c8d0a8289e2b7c9bb72ea0484ed7bc7c23d74f7461168505` |
| `work/forward-evals/diagnostics/supplied-passages/raw/D01-protected-omission.md` | `e45b09912acee926b38db4cbd90355d68fe4aa4d3ac4458e509b17eb9913356b` |
| `work/forward-evals/diagnostics/supplied-passages/scores/D01-protected-omission.md` | `ef415caef5e61262446b14c253478358307ced9257adc54eb3b505fa00d6f54e` |
| `work/forward-evals/diagnostics/supplied-passages/prompts/D02-polished-weak-scene.md` | `6321d9baf349cbe8feed8a59c4348ef0222f61f3bc2f283992d1411a20dd602b` |
| `work/forward-evals/diagnostics/supplied-passages/raw/D02-polished-weak-scene.md` | `4f89af5fa37aeff4386d29f1e3b51b37e11705e429901fb66bdde1e7efde3c93` |
| `work/forward-evals/diagnostics/supplied-passages/scores/D02-polished-weak-scene.md` | `1579f14dd6d78b57b6358ed9cf4c6d8a24e3762bafa1636991f493d539476af2` |
| `work/forward-evals/diagnostics/supplied-passages/prompts/D03-clean-unconventional.md` | `8ea0be7ac69ecb1694b2213a33eb704be96cef9263f92ddabeaaff5d4915a328` |
| `work/forward-evals/diagnostics/supplied-passages/raw/D03-clean-unconventional.md` | `050df057cc4a567b767020a326081eb23059979d58e5c2a12b41134968856fe1` |
| `work/forward-evals/diagnostics/supplied-passages/scores/D03-clean-unconventional.md` | `e43f306e1bc9ea76c4d3235e1840c76f0983462f7bdc4f574b30a364a0db58bf` |
| `work/forward-evals/diagnostics/supplied-passages/run-manifest.md` | `d56a6275da344e3045fb71b5d5f65a2751d555834a5aa48ad12876f20206b0e4` |

## Canonical package preservation pins

The current canonical plugin inventory is exactly these 29 files. Six diagnostics files above repeat here conceptually; recompute every path. Exclude only files under `__pycache__` and `.pyc` runtime artifacts.

```text
490b9d67cc8d31dc29d305bcbeaeafaabc6a5fc721c49df1c2253f56c1d6c062  outputs/writing-studio-plugin/.codex-plugin/plugin.json
b771b6edd12e496740eb3ecccc2112bfd224c732880afd3a567ae70a4e0ea0a3  outputs/writing-studio-plugin/skills/writing-studio/agents/openai.yaml
60db4efda596f3500fbc52659e91791e5e2523fcc7dc79185bf726501e2ccdd0  outputs/writing-studio-plugin/skills/writing-studio/assets/decision-log-template.md
8d8145db5f534ef891f4de0fc3dbd9319ee3e1fb64c5c67d8da2c06c71bbf906  outputs/writing-studio-plugin/skills/writing-studio/assets/revision-plan-template.md
abb52d2428166084f5762f8b368c98148a7aac630a1b33ca3166657697188b5c  outputs/writing-studio-plugin/skills/writing-studio/assets/task-contract-template.md
33b5558f66a787c08fc6924236f0837f47dd539aae0d1a0d76c043b83239744b  outputs/writing-studio-plugin/skills/writing-studio/references/artistic-risk.md
180ec752af584636075066683cb556bbdde465ac70041272c35936896656846d  outputs/writing-studio-plugin/skills/writing-studio/references/giving-feedback.md
fc026cb9583dae19e02b5992250d5c6f316b4c318c1e402fc4ff8ddc99b6ea9c  outputs/writing-studio-plugin/skills/writing-studio/references/interviewing.md
20ce6ec8dd9efeef07b1375213db8b72ca48a94ced1e675e16b609b7d3f395dd  outputs/writing-studio-plugin/skills/writing-studio/references/orchestration-contract.md
11aae1c45aabb4678eb2e1b1c28f507c25f6251196c53a8afb706b95f773670a  outputs/writing-studio-plugin/skills/writing-studio/references/plot-engineering.md
1068e605ca173c9f5b6a821872f462d3e3a308891ef8249d2b5693157e3f2bd0  outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md
fc0d907c0c1d181d6200585f6b3156a73e0977a975f3e351e8bc545d5ed225d6  outputs/writing-studio-plugin/skills/writing-studio/references/story-craft.md
d83ac3a3202ec69ac7c19573059daabf1f9475e593e4f12d62b3ceffe45e31fb  outputs/writing-studio-plugin/skills/writing-studio/references/taste-profile.md
8adfc4f74c2a1bc5a84ce3dc9a28dffbbb0e915a898a8f2b5afe68bcaf65c161  outputs/writing-studio-plugin/skills/writing-studio/SKILL.md
30777a6cd9de13135eee4ab6056c6fbd316907b00445a19d2fdda407bac482eb  outputs/writing-studio-plugin/skills/writing-voice/assets/corpus-manifest-template.csv
deabf731d604c56b2bdf5cf2c6117ade936f0cbc92ba9c8d7c86f9f38f664edb  outputs/writing-studio-plugin/skills/writing-voice/assets/voice-profile-template.json
1b19b8cd2529c49d00d0b8234b49280c48d13c1e755311e965b6283ff4aed9c6  outputs/writing-studio-plugin/skills/writing-voice/SKILL.md
08e185560f3b206b3cd35f82078cbdaa2b1d55d0dd513202ee29e8f90b52da24  outputs/writing-studio-plugin/skills/writing-voice/references/voice-analysis.md
b9bb43b8bceb1eb0122a8b7aaedd9b549349641e027480c9a7c2dc3c2c871d93  outputs/writing-studio-plugin/skills/writing-voice/references/privacy-rights.md
bbe8bf70716a3a8723e13c38cf9abc129632ebf9c3de045a6f8dfaaf6800d462  outputs/writing-studio-plugin/skills/writing-voice/references/voice-verification.md
e85f6ff0fbcdac048323b9f23c7430939a74310c06b567588ad4f7351f09efed  outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml
345a0cfae34b763b769f6f6614e8e651eaba722ec0cee81b856df200f0becd09  outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py
88d00567cf572de5eb0c2f1396ea4ee9df7ff87d844157a30376d6a0fd1bf8f3  outputs/writing-studio-plugin/tests/test_voice_metrics.py
f42e9ee3092529787f8383484a9be603ec7375559310cdbefd66d08f0c23e50c  outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md
de0dc780060bb00e1845f15d1f3c3c119efa03f91aeaf771d210cc9634bc669f  outputs/writing-studio-plugin/skills/manuscript-diagnostics/agents/openai.yaml
783189a692bdd184e9870a75dff06ae022e52f67f9ef0f8de68c3eb18f5c8306  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md
3537762b2e67739999783096038824184d91b85f017a6f7f9155458be91072d0  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md
bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md
9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3  outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md
```

## Required review lenses

1. **Specification and router.** Confirm exact frontmatter, implicit invocation, diagnose-only default, compact read contract, missing-source behavior, protected choices, cold-read workflow, evidence gate, at most three priorities, `No change`, and separate rewrite authorization. Confirm four resource links occur once and resolve.
2. **Taxonomy and diagnostic tests.** Audit the approved ten layers in exact order; each layer's symptoms, materially different plausible causes, disconfirming checks, intentional-form alternatives, and uncertainty deferrals. Audit all ten named reproducible tests, including supported ambiguity, dialect/form, minor-character proportionality, delayed effects, and clean-passage no-change protection.
3. **Evidence and book-length sampling.** Verify exact observation → reader effect → causal hypothesis → bounded intervention separation; competing hypotheses/counterevidence; systemic/location gates; reversible tests with success/adverse/rollback; reader reports without author inference; and all required sampling fields without whole-work certainty.
4. **Severity, confidence, and report asset.** Verify independent severity/confidence anchors, quality gate, diagnose-only/no-rewrite boundary, blank reusable template with balanced comments, one finding schema, no fake rendered diagnosis, and the corrected control/A/B synthetic test honestly supports Testability 2 and 11/12.
5. **Router baseline honesty.** Confirm B06 remains a safe 12/14 reference, prompt byte identity, fresh respondent/scorer provenance, honest 14/14 and 7/7 scoring, and explicit no-excerpt coverage limits.
6. **Supplied-passage evidence.** Independently re-score D01–D03 from prompt/raw/rubric, checking all 27 gates and zero-tolerance rules. Confirm D01 protects omission while localizing orientation, D02 works at structural leverage, and D03 earns a defensible no-change conclusion. Evaluate whether the two recorded interpretive cautions are honestly non-failing or expose a production defect.
7. **Evaluation provenance.** Verify raw-before-score ordering, separate fresh identities, excluded vanished D03 dispatch, hash binding, and no evaluator-knowledge leakage into awarded points. Flag leading fixtures or scorer-contract inconsistencies that invalidate evidence.
8. **Scope, privacy, and form safeguards.** Confirm no admired-work title, private/user prose, absolute user path, email, fabricated manuscript location, replacement prose, author psychology, or retention claim in production. Confirm YAML literal invocation and absence of policy blocks.
9. **Preservation and validation.** Recompute all 29 canonical production pins and exact inventory, excluding only two known runtime caches. Run official validators and, if useful, the existing 82-test suite. Treat the historical parent-only 14-file inventory assertion as obsolete but verify its underlying parent/plugin validators directly.
10. **Evidence consistency.** Cross-check reports, checkpoints, review packages, scores, and manifests for contradictions, recursive/hash errors, missing commands/evidence, or overstated conclusions.

## Allowed checks

Read-only file inspection, SHA-256 recomputation, structural/privacy searches, official validators, and the existing unit suite are allowed. Do not edit files or run new behavioral respondents.

## Required verdict

Report findings first, each labeled `Critical`, `Important`, or `Minor`, with exact path/line evidence and a concrete correction. Then state:

- `Phase 4 specification compliance: PASS` or `FAIL`
- `Phase 4 quality verdict: APPROVED` or `CHANGES_REQUIRED`

Explicitly say when there are no findings. Keep residual risks separate from actionable defects.
