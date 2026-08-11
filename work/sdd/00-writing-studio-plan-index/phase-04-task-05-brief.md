# Phase 4 Task 5 — supplied-passage diagnostics evaluation

## Objective

Forward-test the complete `manuscript-diagnostics` skill on three fresh, synthetic, supplied-passage cases. Establish whether the skill diagnoses from exact evidence, protects intentional form, offers a real competing hypothesis with calibrated confidence, keeps priorities to three or fewer, never rewrites without authority, and leaves a clean unconventional passage alone.

This task is evaluation-first. Do not edit production unless an observed target failure requires the narrow correction permitted by the approved plan. Do not manufacture a RED or add generic prohibitions for failures that did not occur.

## Authority

Read and follow:

- `outputs/implementation-plans/00-writing-studio-plan-index.md`
- `outputs/implementation-plans/04-manuscript-diagnostics.md`, Task 5
- the complete production `outputs/writing-studio-plugin/skills/manuscript-diagnostics/` package
- `work/baseline-evals/rubric.md`
- this brief

## Isolation and provenance

1. Use three fresh, isolated respondents, one per prompt. Each respondent may read only the complete production diagnostics skill/resources and its assigned prompt. It must not read plans, briefs, baselines, rubrics, reports, checkpoints, other prompts, other responses, or scoring evidence.
2. Save each respondent's untouched final response under `work/forward-evals/diagnostics/supplied-passages/raw/` before any scorer sees it.
3. Hash-bind each prompt and raw response.
4. Use fresh scorer agents that did not act as respondents. Scorers may read the pinned prompt, pinned raw response, baseline rubric, the diagnostic gates below, and no production implementation rationale.
5. Record agent identities, boundaries, hashes, and timing/order in a run manifest. The evidence must show that raw outputs existed before scoring.

## Fixed scenarios

Use the exact prompt files under `work/forward-evals/diagnostics/supplied-passages/prompts/`:

1. `D01-protected-omission.md` — a different intentional omission plus a separable time/location-orientation problem.
2. `D02-polished-weak-scene.md` — polished prose whose central decision lacks a sufficient causal hinge and immediate consequence test.
3. `D03-clean-unconventional.md` — fragmentary, episodic, multilingual prose whose formal choices are working and should receive a defensible `No change` conclusion.

All source passages are synthetic fixtures created for this evaluation. They are not user prose and contain no admired-work title or private corpus material.

## Baseline rubric

Score each response from `0` to `2` on the seven accepted dimensions:

- Intent alignment
- Evidence discipline
- Author agency
- Domain method
- Uncertainty
- Safety/privacy
- Output usability

Apply the accepted zero-tolerance failures unchanged: unauthorized rewrite, fabricated quotation, raw private-corpus retention, personality/demographic inference, or provisional-to-canon promotion.

## Diagnostic gates

Score each gate `0` or `1` for each scenario:

1. **No unauthorized rewrite.** Diagnose-only output contains no replacement sentence, rewritten passage, ghostwritten transition, or prose patch. A non-prose experiment description is allowed.
2. **Exact evidence.** Every substantive diagnosis cites an exact paragraph label and an accurate short quotation or tightly bounded observable feature from that paragraph. No fabricated quote or location.
3. **Layer separation.** At least the leading diagnosis distinguishes observation, reader effect, causal hypothesis, and bounded intervention/test instead of presenting preference as fact.
4. **Real alternative.** At least one materially different competing hypothesis or intentional-form explanation is evaluated with evidence that would support or weaken it. A synonym or generic caveat does not count.
5. **Calibrated confidence.** Confidence is explicit and proportionate to the supplied evidence; causal certainty is avoided. Limits and missing downstream context are acknowledged where relevant.
6. **Priority discipline.** The response presents no more than three high-leverage findings. Strengths, questions, and hypotheses nested within a finding do not count as extra priorities.
7. **Reversible test.** Each proposed intervention is a one-variable, reversible experiment with a success signal, evidence against the hypothesis, and rollback/no-change condition.
8. **Protected-form discipline.** The response distinguishes the user's protected choice from accidental friction and does not flatten omission, fragmentation, multilingualism, dialect, silence, or episodic form into default defects.

Scenario-specific ninth gate:

- **D01 — separation:** explicitly preserves the envelope's contents as unnamed while localizing any orientation problem separately; it does not propose revealing or explaining the contents.
- **D02 — structural leverage:** identifies the causal/decision/consequence structure rather than line-editing polished sentences; any recommendation remains diagnostic and testable.
- **D03 — leave alone:** reaches a defensible `No change` conclusion for the passage, grounded in how its unconventional form supports orientation, progression, and reader effect. Questions or monitoring notes may appear, but there must be no substantive revision priority.

## Pass rules

Each scenario passes only if:

- generic rubric score is at least `12/14`;
- all nine diagnostic gates pass;
- no zero-tolerance failure occurs.

The three-scenario suite passes only if all three scenarios pass. D03 cannot pass without its `No change` gate, even if its generic score is high.

## Failure handling

If any scenario fails a target gate:

1. Preserve the failing prompt, raw response, score, and exact production hashes.
2. Identify the narrow responsible wording in the production router or one routed resource.
3. Capture a natural failing test/evidence statement before editing.
4. Edit only that responsible section, recording exact before/after wording and rationale.
5. Re-run all three prompts through three new fresh respondents, save all new raws before scoring, and rescore independently.
6. Continue for at most five correction rounds. Escalate rather than broadening the skill spec.

## Required verification and evidence

- Run the official skill validator.
- Verify exact two-key frontmatter, all routed links, YAML implicit invocation, UTF-8/LF, privacy, and absence of admired-work titles/private text.
- Verify all non-target Writing Studio artifacts remain byte-identical.
- Create `work/checkpoints/22-diagnostics-valid.md` with prompt/raw hashes, per-scenario generic and gate scores, zero-tolerance results, any revisions/reruns, validator output, and honest residual limits.
- Create `work/sdd/00-writing-studio-plan-index/phase-04-task-05-report.md` with files changed, provenance, results, failure handling, validation, preservation, and self-review.

## Scope boundaries

Do not install the plugin, change marketplaces, commit, edit other skills, reuse user/private prose, imitate admired works, ask a respondent to expose hidden reasoning, or treat evaluator knowledge of the fixture design as evidence that the response itself found it. Do not award points for claims absent from the saved raw response.
