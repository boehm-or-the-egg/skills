# Checkpoint 01 — Baseline fixtures

- Date: 2026-08-01
- Scenario count: 10
- Rubric dimensions: 7
- Contamination guard: `Test-Path outputs/writing-studio-plugin` returned `False`.
- Fixture validation command: `Get-Content work/baseline-evals/scenarios.jsonl | ForEach-Object { $_ | ConvertFrom-Json | Out-Null }`
- Fixture validation result: exit code 0; no output.

Commits: N/A (approved non-Git workspace)
