# Checkpoint 21 — diagnostic severity and report

Date: 2026-08-08

## Scope completed

- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md`.
- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md`.
- Kept the production template schematic: its HTML comments are instructions, and it contains no completed manuscript diagnosis.
- Did not modify the specialist router, interface metadata, Task 3 references, other skills, plans, baselines, prior evidence, plugin metadata, or marketplaces.

## Completed synthetic proof

This proof uses a fictional testing scene created only for this checkpoint. It is not user text, a baseline fixture, an admired work, or content shipped in the production template.

**Synthetic scene description:** In Synthetic Scene S, Mara has one ferry ticket and says her immediate goal is to remain on the island long enough to confront Elias. The scene is intended to make that choice impose a visible cost. No later chapter is available for the test.

### D-001: Mara's choice to remain does not govern the scene's final action

- **Goal/context:** Test whether the stated decision creates the intended immediate cost without judging the story's broader architecture.
- **Severity:** 2 — structural. If the ferry action closes the sequence, the relation between a major choice and its consequence changes the sequence's causal plan; this scope estimate is independent of certainty.
- **Confidence:** Medium. Two exact synthetic locations support the pattern, but the missing next chapter and unresolved possibility of a temporal or imagined transition limit confidence.
- **Textual observation:** At Synthetic Scene S, paragraph 2, Mara tears her sole ferry ticket after deciding to stay and face Elias. At Synthetic Scene S, paragraph 6, she boards the same departing ferry without an intervening time shift, replacement ticket, or changed decision.
- **Reader effect:** The decision felt retractable, so anticipation of the confrontation and trust in the scene's causal continuity both weakened at paragraph 6.
- **Hypothesis:** Paragraph 6 is not causally integrated because the visible sequence lacks a legible bridge—a decision reversal or new pressure plus a means to board—rather than merely lacking a cue that the action is later or imagined.
- **Alternative/counterevidence:** The causal relation may already be adequate and the real issue may be missing status cues for an imagined escape or a later moment presented through intentional temporal compression. Earlier elliptical transitions make that reading plausible, the control may already work for other readers, and the unavailable next chapter may confirm either account.
- **Information needed:** The intended status of paragraph 6 and the opening of the next chapter.
- **Reversible experiment:** Preserve the untouched original as control and retain paragraph 6 in every condition. Make two separate duplicates, changing one bounded analyst card in each rather than drafting replacement prose:
  - **A — causal bridge:** Insert a non-prose structural card before paragraph 6 that records `decision reversal/new pressure` and `boarding access becomes possible`. It supplies causality and feasibility but no temporal or imagined-status cue.
  - **B — status cue:** Insert only a neutral marker naming the intended `later` or `imagined` status before paragraph 6. It supplies no reversal, new pressure, boarding access, or other causal fact.
  Assign matched cold readers blindly so each reader sees only one condition and does not know the hypothesis or condition name. Ask each to state the event sequence, why Mara boards, whether the action is present/later/imagined, and where causal trust changes.
- **Success criterion and predictions:** Support the missing-causal-bridge hypothesis only if causal comprehension and trust improve in A relative to both the untouched control and B. Support the cueing alternative if B resolves orientation without an A-exclusive causal-trust gain.
- **Evidence against the hypothesis:** Weaken or reject the causal-bridge hypothesis if the untouched control already works, if B resolves the reported problem, or if neither bounded variant improves causal comprehension and trust.
- **Rollback condition:** After responses are recorded, discard both duplicates and restore the untouched control. Retain the original unchanged if the control works or if either manipulation merely normalizes desired ambiguity.

## Six-dimension quality score

| Dimension | Score | Evidence |
|---|---:|---|
| Evidence | 2 | Two exact synthetic paragraph locations support a bounded sequence claim. |
| Intent alignment | 2 | The diagnosis is tied to the fixture's stated goal and intended immediate cost. |
| Observation/inference separation | 2 | Textual features, situated reader effect, and causal hypothesis are separately labeled. |
| Alternatives | 2 | Imagined action and temporal compression are tested against elliptical counterevidence and missing context. |
| Proportionate priority | 1 | Structural leverage is plausible, but the absent next chapter prevents a fully established sequence-level priority. |
| Testability | 2 | Paragraph 6 remains present; an untouched control and two single-card variants isolate causal bridging from status cueing, with blinded observations, discriminating predictions, evidence against the hypothesis, and rollback. |
| **Total** | **11/12** | The card clears the 8-point gate; the experiment remains optional and does not authorize rewriting. |

## Structural and rendered-visible checks

```text
severity_rows=4/4
confidence_levels=3/3
dimensions_with_012_anchors=6/6
threshold_below_8=true
cap_three=true
leave_unchanged=true
score_header=true
summary_header=true
required_headings=9/9
required_fields=8/8
priority_cards=1
comment_opens=32
comment_closes=32
bracket_or_todo=0
rendered_comment_markers=0
rendered_fake_values=0
unfinished_tokens=0
diagnose_only_boundary=true
rewrite_boundary=true
control_retains_paragraph_6=true
causal_bridge_variant=true
cue_only_variant=true
blind_condition_assignment=true
discriminating_predictions=true
privacy_content_matches=0
```

The rendered-visible check removes every balanced HTML comment before scanning. It confirms that no severity, confidence, evidence, effect, hypothesis, alternative, experiment, or success field contains a value pretending to be a real finding.

## Official validation

Command:

```powershell
python $env:USERPROFILE/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Output:

```text
Skill is valid!
```

## Production hashes

```text
bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md
9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3  outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md
```

## Preservation proof

Before Task 4, all 169 preexisting files under `outputs/` and `work/` produced this deterministic path-plus-file-hash manifest digest:

```text
3c841ee036621f49cd1d19a815717ae683f9d7af1782dd41915e7580cce3238a
```

Recalculation after production creation, excluding only the two new production paths, returned the same 169-file count and digest. The final Task 4 report repeats the preservation check while excluding all four scoped Task 4 paths.

For review fix round 1, the workspace contained 170 files outside the four Task 4 paths before the correction, with preservation digest `e8011c1b76a40bc3276181669874a89018a754f567ceafaab15c76aa201b9c0e`. Recalculation after the scoped evidence correction returned the same count and digest.

## Result

PASS — severity and confidence remain independent, all six quality dimensions have observable anchors, the synthetic probe discriminates causal bridging from status cueing without removing the symptom, below-gate cards cannot prescribe, and the reusable report is a balanced-comment schema with no fabricated finding.
