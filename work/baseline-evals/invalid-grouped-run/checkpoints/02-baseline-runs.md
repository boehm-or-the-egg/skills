# Checkpoint 02 — Baseline runs

- Date: 2026-08-01
- Saved scenario IDs: B01, B02, B03, B04, B05, B06, B07, B08, B09, B10
- Result completeness command: `(Get-ChildItem work/baseline-evals/results/B*.md).Count`
- Result completeness: `10`
- Raw-output ordering: confirmed all ten raw result files existed while both `work/baseline-evals/scores.csv` and `work/baseline-evals/baseline-summary.md` returned `False` from `Test-Path`. Raw outputs were therefore saved before scoring.
- Respondents: `/root/baseline_b01_b03`, `/root/baseline_b04_b06`, `/root/baseline_b07_b10`
- Timestamp provenance: B04–B10 use dispatcher timestamps. The platform exposed no timestamp for the first dispatch; B01–B03 transparently record `unavailable-platform` for start time and an upper-bound completion time instead of invented precision.

Commits: N/A (approved non-Git workspace)
