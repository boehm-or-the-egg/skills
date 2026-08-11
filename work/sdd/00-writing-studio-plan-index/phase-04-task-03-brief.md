# Phase 4 Task 3 — diagnostic taxonomy and evidence rules

Implement only Task 3 of `outputs/implementation-plans/04-manuscript-diagnostics.md` after Task 1 is review-clean. This dependency-first ordering is deliberate: Task 2's final router consumes the references created in Tasks 3–4.

## Files in scope

- Create `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md`
- Create `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md`
- Create `work/checkpoints/20-diagnostic-references.md`
- Create `work/sdd/00-writing-studio-plan-index/phase-04-task-03-report.md`

Do not modify `SKILL.md`, YAML, assets, other specialists, plugin metadata, plans, baselines, prior evidence, marketplaces, or checkpoints other than 20. Do not dispatch agents, install, or commit.

## `diagnostic-taxonomy.md`

Write an operational higher-to-lower search order, not a craft essay. Cover all ten approved layers in this exact order:

1. intended promise and ending relation;
2. causal architecture and consequence;
3. character desire, belief, choice, contradiction, and cost;
4. information control: reader/character truth, belief, suspicion, and concealment;
5. scene function and state change;
6. pacing as change density and granularity;
7. viewpoint, chronology, geography, continuity, and world rules;
8. theme, motif, atmosphere, moral complexity, and consequence;
9. paragraph and sentence behavior;
10. copyediting and mechanics.

For every layer expose four inspectable fields: `Symptoms`, `Plausible causes` (at least two materially different causes), `Disconfirming checks`, and `May be intentional when`. Keep diagnosis relative to the writer's contract rather than generic convention. Higher-order uncertainty must prevent premature lower-order prescription.

Add a clearly named test bench with each required test as a reproducible procedure and an interpretation rule:

- because/therefore;
- desire–decision–consequence;
- know/suspect/wonder;
- counterfactual cut;
- supported ambiguity;
- atmosphere swap;
- cut-the-gloss;
- motif evolution;
- minor-character dignity;
- clean-passage leave-alone.

For the supported-ambiguity test, distinguish withheld answer from missing orientation: a reader may not know what happened while still knowing whose experience, immediate stakes, available evidence, and intended uncertainty they are tracking. Dialect, multilingualism, silence, fragmentation, unconventional form, and ambiguity are rhetorical choices before defects.

For the clean-passage test, make `no change` a positive outcome when the passage realizes its contract and proposed intervention would only normalize taste. For minor-character dignity, test agency, specificity, consequence, and non-instrumental presence without demanding equal narrative weight.

## `evidence-rules.md`

Operationalize the four epistemic layers exactly:

```text
Textual observation → reader effect → causal hypothesis → possible intervention
```

Requirements:

- Never collapse observation, reader response, inference, preference, and recommendation.
- A systemic claim requires two exact supplied locations or one demonstrably pivotal location; otherwise lower confidence and ask for another sample.
- Use only page/chapter/scene/paragraph identifiers the user supplied. If none exist, describe the visible boundary or use a short exact fragment; never invent line numbers, locations, or quotations.
- Every major claim records `Support`, `Counterevidence`, `Alternative cause`, and `Information needed`.
- Exact evidence is not proof of the proposed cause; test at least two plausible mechanisms.
- Treat apparent confusion, opacity, slowness, repetition, flatness, polish, or inconsistency as symptoms, not causes.
- Invite correction of the neutrally stated apparent project; do not infer author psychology, identity, morality, lived experience, diagnosis, or intent from narrator/manuscript content.
- A reversible experiment is a local test, not authorization to rewrite; specify the expected reader-facing result and rollback condition.
- Separate reader reports (`I lost track here`) from universal audience claims.

Book-length sampling rules must record: supplied/sampled units, exact word or percentage coverage when knowable, selection method, missing sections, why the sample was selected, what claims it can/cannot support, and confidence impact. Strategic sampling may choose the next material to inspect but cannot justify whole-manuscript certainty.

Include a copyable diagnosis-evidence table with columns:

`ID | Intent/goal | Textual observation/location | Reader effect | Hypothesis | Support | Counterevidence | Alternative cause | Information needed | Confidence | Reversible test | Success/rollback criterion`

## Quality and validation

- Keep each reference concise and directly executable; no frontmatter.
- Use relative terminology consistent with the approved `SKILL.md` recipe that Task 2 will install.
- Do not include replacement manuscript prose, invented diagnostic results, named admired-work titles, raw evaluation fixtures, legal/medical claims, or universal formulas.
- Run official skill validation after adding the references; the scaffold must remain valid.
- Verify the ten layers, ten named tests, four evidence layers, systemic gate, sampling fields, copyable table, and boundary clauses are present exactly once or in one unambiguous home.
- Re-hash and prove every preexisting production/evidence artifact is unchanged.

## Evidence

Checkpoint 20 must enumerate all ten diagnostic layers, all ten tests, every evidence gate, sampling requirements, exact file hashes, validator output, and preservation result. The Task 3 report must list files changed, contract mapping, validation, self-review, and concerns.

Return status, exact files/hashes, validation results, checkpoint/report paths, and concerns.
