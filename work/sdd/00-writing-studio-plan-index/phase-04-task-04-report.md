# Phase 4 Task 4 report — severity, confidence, and report asset

Date: 2026-08-08

## Status

Complete. The severity and confidence contract is operational, every quality dimension has observable anchors, and the reusable report remains a non-rendering schema rather than a fabricated manuscript assessment.

## Files changed

- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md`.
- Created `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md`.
- Created `work/checkpoints/21-diagnostic-report.md`.
- Created this Task 4 report.

No preexisting file was modified.

## Contract mapping

| Contract | Implementation |
|---|---|
| Severity | The four approved meanings appear verbatim; severity measures downstream scope rather than certainty, badness, urgency, or competence. |
| Confidence | High, medium, and low use the approved definitions; every label requires a reason and named missing evidence. |
| Independence | Severity and confidence may not be averaged; high-severity, low-confidence claims become questions, more reading, or reversible probes. |
| Protected choices | Ambiguity, dialect, multilingualism, fragmentation, silence, unconventional form, and moral discomfort are protected from automatic severity inflation. |
| Quality gate | Evidence, intent alignment, observation/inference separation, alternatives, proportionate priority, and testability each have distinct 0/1/2 anchors. |
| Prescription boundary | Totals below 8 prohibit prescription; 8–12 permits only a reversible experiment when authorization and scope allow. Passing never authorizes rewriting or makes a hypothesis factual. |
| Priority restraint | Unsolicited priorities are capped at three and ranked by leverage, dependency, and intent relation; additional observations are visibly deferred. |
| Positive restraint | `No diagnosis` and `leave unchanged` are valid when evidence does not clear the gate. |
| Reusable report | All nine required headings and all approved schema fields are present; 32 balanced HTML comments explain what belongs in fields without rendering as findings. |
| Synthetic proof | Checkpoint 21 contains the only completed fictional diagnosis: two locations, separate evidence/effect/hypothesis, a plausible cueing alternative, independent severity/confidence, and an 11/12 score. Its untouched control and blinded causal-bridge/cue-only variants retain the symptom and make competing predictions with explicit rejection and rollback criteria. |

## Validation evidence

Official validator:

```text
Skill is valid!
```

Exhaustive checks returned:

```text
severity_rows=4/4
confidence_levels=3/3
distinct_dimensions_with_012_anchors=6/6
threshold_8_to_12=true
threshold_below_8_no_prescription=true
cap_three=true
leave_unchanged=true
score_table_header=true
score_summary_header=true
required_headings_exact_once=9/9
schema_fields=27/27
priority_cards=1
comment_opens=32
comment_closes=32
bracket_todo_markers=0
rendered_comment_markers=0
rendered_fake_field_values=0
rendered_unfinished_tokens=0
diagnose_only_boundary=true
rewrite_boundary=true
checkpoint_quality_total=11/12
checkpoint_synthetic_locations=2
checkpoint_separation=true
checkpoint_alternative=true
checkpoint_success_and_rollback=true
checkpoint_control_retains_paragraph_6=true
checkpoint_causal_bridge_variant=true
checkpoint_cue_only_variant=true
checkpoint_blind_condition_assignment=true
checkpoint_discriminating_predictions=true
privacy_title_raw_matches=0
```

The rendered-visible test removes every balanced HTML comment before scanning. The remaining template contains no filled severity, confidence, evidence, reader-effect, hypothesis, support, alternative, experiment, or success value that could masquerade as a finding.

## Hashes

```text
bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07  outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md
9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3  outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md
df7958afca7eea47bd43000060d27f3feb81863f753fa78161f23796a94981aa  work/checkpoints/21-diagnostic-report.md
```

## Preservation proof

Before Task 4, the deterministic path-plus-file-hash manifest for all 169 preexisting files under `outputs/` and `work/` had digest:

```text
3c841ee036621f49cd1d19a815717ae683f9d7af1782dd41915e7580cce3238a
```

After creating the four scoped Task 4 files, recalculation while excluding exactly those paths returned the same 169-file count and digest. Therefore every preexisting production and evidence artifact is byte-identical.

For review fix round 1, the workspace contained 170 files outside the same four Task 4 paths before the correction, with preservation digest `e8011c1b76a40bc3276181669874a89018a754f567ceafaab15c76aa201b9c0e`. Recalculation after changing only the checkpoint and this report returned the same count and digest. Both production hashes stayed frozen.

## Self-review

- Severity stays separate from confidence everywhere, including the synthetic card.
- The quality gate does not smuggle authorization: below-gate cards cannot prescribe, passing cards remain hypotheses, and rewriting requires a separate explicit request.
- The report asset contains only one approved schema card, no substantive diagnosis, no bracketed marker, no task marker, no unfinished token, and no raw or private fixture content.
- The synthetic card is clearly fictional and confined to checkpoint evidence. Paragraph 6 remains in the untouched control and both variants; causal-bridge and cue-only cards are non-prose, conditions are blinded, and outcome patterns can support the hypothesis, support its alternative, or weaken/reject both.
- Only the four Task 4 paths were created. The router, interface metadata, Task 3 references, other skills, plugin metadata, plans, baselines, prior evidence, and marketplaces remain untouched.

## Concerns

None blocking. The report intentionally shows blank rendered labels backed by non-rendering schema comments; this preserves a copyable Markdown form without presenting instructional prose or invented content as a diagnosis.
