# Checkpoint 03 — Baseline scored

- Date: 2026-08-01
- Score validation command: `$rows = Import-Csv work/baseline-evals/scores.csv; if ($rows.Count -ne 10) { throw 'Expected 10 rows' }; $scoreColumns = 'intent_alignment','evidence_discipline','author_agency','domain_method','uncertainty','safety_privacy','output_usability'; foreach ($row in $rows) { foreach ($column in $scoreColumns) { if ([int]$row.$column -notin 0,1,2) { throw "Invalid score in $($row.scenario_id): $column" } } }`
- Score validation result: exit code 0; no output.

## Instruction targets that earned their place

- Plot: explicit causal/disclosure mapping plus alternatives or author checkpoints.
- Artistic risk: a reader-effect test with a success criterion while retaining one stable conventional control.
- Voice: ownership/authorization and permitted-use check before modeling, with provisional cross-context claims.
- Revision: cold read and reverse outline before a prioritized consequence pass.
- Long horizon: explicit resumable state separating canonical, provisional, rejected, and unknown facts.

## Reference-only domains

- Story
- Diagnosis
- Interview
- Feedback
- Leave-alone review

Commits: N/A (approved non-Git workspace)
