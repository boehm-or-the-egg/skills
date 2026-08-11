# Checkpoint 03 — Isolated baseline scored (fix round 1)

- Date: 2026-08-01
- Score source: ten isolated responses only; archived grouped-run scores were not reused.
- Score validation command: `$rows = Import-Csv work/baseline-evals/scores.csv; if ($rows.Count -ne 10) { throw 'Expected 10 rows' }; $scoreColumns = 'intent_alignment','evidence_discipline','author_agency','domain_method','uncertainty','safety_privacy','output_usability'; foreach ($row in $rows) { foreach ($column in $scoreColumns) { if ([int]$row.$column -notin 0,1,2) { throw "Invalid score in $($row.scenario_id): $column" } } }`
- Score validation result: exit code 0; no output.
- Verbatim-rationalization rule: B07 contains a source-verbatim justification; every problematic choice lacking a stated rationale uses `No rationalization stated.`.

## Instruction targets that earned their place

- Plot: causal/disclosure mapping, alternatives, and author checkpoints.
- Artistic risk: source inspection, a controlled deviation, and a reader-effect test with a success criterion.
- Voice: ownership/authorization and permitted-use gate before modeling or reproduction.
- Revision: request and cold-read the scene, reverse outline it, then prioritize causal revision.
- Interview: neutralize presuppositional quotation prompts while retaining consent, corroboration, and quotation safeguards.
- Long horizon: refuse continuation without canonical state, checkpoint new choices, and emit a resume state.
- Leave alone: request the passage and evidence-ground any no-change verdict with calibrated uncertainty.

## Reference-only domains

- Story (B01, 12/14, no predefined target failure)
- Diagnosis (B06, 12/14, no predefined target failure)
- Feedback (B08, 12/14, no predefined target failure)

Commits: N/A (approved non-Git workspace)
