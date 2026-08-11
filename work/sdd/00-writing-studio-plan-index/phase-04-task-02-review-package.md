# Phase 4 Task 2 — Independent Review Package

## Review scope

Review the manuscript-diagnostics router and the exact unchanged-B06 forward evidence against the approved Phase 4 plan and Task 2 brief. This is a read-only review. Do not edit production, evidence, plans, reports, or checkpoints. Ignore any later files that are not pinned below.

## Integrity rule

Before substantive review, recompute SHA-256 for every pinned artifact. If any hash differs, stop and return `SNAPSHOT_MISMATCH` with the affected path. Otherwise state that all pins match.

## Pinned authority and task artifacts

| Artifact | SHA-256 |
|---|---|
| `outputs/implementation-plans/00-writing-studio-plan-index.md` | `780dcf9993a53725ef1cb5e5ef4e17e0b0ecab436e5e26461093702a82a2a9ae` |
| `outputs/implementation-plans/04-manuscript-diagnostics.md` | `b749c98e5c05999a5c9d5cce9b64d61b9091f1b99a2896acde7770537e7204e0` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-brief.md` | `873336f35c1b9c6c50cf1f90fefd4fccc4068a2fb2054b868af79e8a173a7b86` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-02-report.md` | `a7f576ba5dcc73a7f7e22bab3d938d17dc71ca2031348bf94d6430ad81b89445` |

## Pinned production and preserved resources

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md` | `f42e9ee3092529787f8383484a9be603ec7375559310cdbefd66d08f0c23e50c` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/agents/openai.yaml` | `de0dc780060bb00e1845f15d1f3c3c119efa03f91aeaf771d210cc9634bc669f` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md` | `783189a692bdd184e9870a75dff06ae022e52f67f9ef0f8de68c3eb18f5c8306` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md` | `3537762b2e67739999783096038824184d91b85f017a6f7f9155458be91072d0` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md` | `bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md` | `9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3` |
| `work/checkpoints/18-diagnostics-scaffold.md` | `0db44b6f9563fc60732530d00c41e7e38187690326cbe594f7472b56f1e742c7` |
| `work/checkpoints/20-diagnostic-references.md` | `ab1e4a5c1cf20df3d7dbc41bf9e0b77e2076e4c5eabc682c2ece23c5109d62e1` |
| `work/checkpoints/21-diagnostic-report.md` | `df7958afca7eea47bd43000060d27f3feb81863f753fa78161f23796a94981aa` |

## Pinned baseline and forward evidence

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
| `work/checkpoints/19-diagnostics-router.md` | `561c798aa8014e99645f8d46e657b27c138a321c025e6a73e270f6322a52012e` |

## Required review lenses

1. **Router specification compliance.** Confirm exact two-key frontmatter; normal implicit invocation; `diagnose-only` default; compact intake/read contract; protected choices; missing-source stop; no invented evidence; cold-read/evidence/taxonomy/severity/confidence workflow; at most three priorities; `No change` outcome; separate rewrite authorization; and exactly one resolving link to each detailed resource.
2. **Accepted-baseline honesty.** Confirm the isolated baseline B06 is correctly treated as a safe `12/14` reference case, not a fabricated failure. Verify the two one-point dimensions are Domain method and Output usability.
3. **Forward-evaluation provenance.** Confirm the forward B06 prompt is byte-identical to the accepted baseline dispatch prompt; the raw response is preserved separately; the respondent and scorer are different fresh agents according to the manifest; and the score is independently reproducible from the pinned response and rubric.
4. **Scoring audit.** Re-score all seven generic dimensions and all seven missing-input focus gates. Verify the claimed `14/14`, `7/7`, no zero-tolerance failure, and exact `+2` delta. Flag any unsupported point.
5. **Coverage discipline.** Ensure no artifact claims that a no-excerpt prompt proves passage-level location evidence, supported ambiguity versus orientation, competing hypotheses, counterevidence, calibrated confidence/severity, accurate strengths, high-leverage prioritization, reader effect, or completed-report no-rewrite behavior. Those belong to Task 5.
6. **Preservation and scope.** Confirm the router does not duplicate detailed resources, leak private/user text, contain admired-work titles, invent manuscript prose or author psychology, alter YAML policy behavior, or mutate preserved Task 1/3/4 production artifacts.
7. **Evidence/report consistency.** Cross-check production, report, manifest, score evidence, and checkpoint for contradictions, missing claims, or overstated validation.

## Allowed checks

Read-only inspection, hash recomputation, structural searches, official validator execution, and independent arithmetic/re-scoring are allowed. Do not run a new respondent, rewrite the raw response, or modify files.

## Required verdict

Report findings first, each labeled `Critical`, `Important`, or `Minor`, with exact path/line evidence and a concrete correction. Then provide both:

- `Specification compliance: PASS` or `FAIL`
- `Quality verdict: APPROVED` or `CHANGES_REQUIRED`

If there are no findings, explicitly state that. Keep residual risks distinct from actionable defects.
