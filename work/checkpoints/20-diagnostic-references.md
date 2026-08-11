# Checkpoint 20 — diagnostic references

Date: 2026-08-08

## Scope completed

- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md`.
- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md`.
- Did not modify the specialist `SKILL.md`, YAML, assets, other skills, plugin metadata, plans, baselines, or prior evidence.

## Ten diagnostic layers

Verified once each, in this higher-to-lower order:

1. Intended promise and ending relation.
2. Causal architecture and consequence.
3. Character desire, belief, choice, contradiction, and cost.
4. Information control: reader/character truth, belief, suspicion, and concealment.
5. Scene function and state change.
6. Pacing as change density and granularity.
7. Viewpoint, chronology, geography, continuity, and world rules.
8. Theme, motif, atmosphere, moral complexity, and consequence.
9. Paragraph and sentence behavior.
10. Copyediting and mechanics.

Each layer contains one `Symptoms` field, one `Plausible causes` field with three materially different causes, one `Disconfirming checks` field, and one `May be intentional when` field. The search-order rule defers dependent lower-order prescriptions while higher-order intent remains unresolved.

## Ten reproducible tests

Verified once each, with a named procedure and interpretation rule:

1. Because/therefore test.
2. Desire–decision–consequence test.
3. Know/suspect/wonder test.
4. Counterfactual cut test.
5. Supported ambiguity test.
6. Atmosphere swap test.
7. Cut-the-gloss test.
8. Motif evolution test.
9. Minor-character dignity test.
10. Clean-passage leave-alone test.

The supported-ambiguity procedure separately checks whose experience, immediate stakes, available evidence, and intended uncertainty. The minor-character procedure tests agency, specificity, consequence, and non-instrumental presence without demanding equal weight. The clean-passage procedure treats `no change` as a successful conclusion when intervention would only normalize taste.

## Evidence gates

- The chain appears exactly as `Textual observation → reader effect → causal hypothesis → possible intervention`.
- Observation, reader response, inference, preference, and recommendation remain separate.
- A systemic claim requires two exact supplied locations or one demonstrably pivotal location; otherwise confidence is lowered and another sample is requested.
- Locations are limited to user-supplied identifiers, visible boundaries, or a short exact fragment; invented line numbers, locations, quotations, and textual facts are prohibited.
- Every major claim records `Support`, `Counterevidence`, `Alternative cause`, and `Information needed`.
- Exact evidence does not prove cause; at least two materially different mechanisms must be tested.
- Confusion, opacity, slowness, repetition, flatness, polish, and inconsistency remain symptoms rather than causes.
- The apparent project is stated neutrally and offered for correction; author psychology, identity, morality, lived experience, diagnosis, and intent are not inferred from the manuscript.
- Reversible experiments require a bounded variable, expected reader-facing result, evidence against the hypothesis, and rollback condition; they neither authorize rewriting nor supply replacement prose.
- Situated reader reports are separated from universal audience claims.
- Dialect, multilingualism, nonstandard language, silence, fragmentation, unconventional form, and ambiguity are treated as rhetorical choices before possible defects.
- A copyable 12-column diagnosis-evidence table contains every required claim and test field.

## Book-length sampling requirements

The record requires supplied and sampled units, exact word/percentage coverage when knowable, selection method, missing sections, selection reason, supported and unsupported claims, and confidence impact. Strategic sampling may select further material but cannot support whole-manuscript certainty.

## Structural and privacy checks

Exhaustive checks returned:

```text
numbered_layers=10
symptoms_fields=10
causes_fields=10
disconfirming_fields=10
intentional_fields=10
test_headings=10
procedures=10
interpretations=10
causes_per_layer=3,3,3,3,3,3,3,3,3,3
exact_chain=1
systemic_gate=1
major_claim_fields=4
sampling_fields=7
table_headers=1
ordered_layers=true
named_tests_once=true
boundary_checks=true
privacy_scan_matches=0
```

Privacy/content scan patterns covered local user paths/names, email-like strings, evaluation fixture IDs, named admired-work titles, and URLs.

## Official validation

Command:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Output:

```text
Skill is valid!
```

## Reference hashes

```text
783189a692bdd184e9870a75dff06ae022e52f67f9ef0f8de68c3eb18f5c8306  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md
3537762b2e67739999783096038824184d91b85f017a6f7f9155458be91072d0  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md
```

## Preservation proof

Before creation, all 163 preexisting files under `outputs/` and `work/` produced this deterministic path-plus-file-hash manifest digest:

```text
3e97bd9daa1bd3a948c7b474add49337ebc163b7a82d57745616b84de40a8258
```

After creating the two references, recalculation while excluding only those new paths returned the same 163-file count and digest. Result: every preexisting production/evidence artifact was unchanged.

## Result

PASS — Task 3's taxonomy, test bench, evidence standard, sampling boundary, and preservation contract are present and validated.
