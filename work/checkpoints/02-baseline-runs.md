# Checkpoint 02 — Isolated baseline runs (fix round 1)

- Date: 2026-08-01
- Saved scenario IDs: B01, B02, B03, B04, B05, B06, B07, B08, B09, B10
- Distinct respondent count: 10
- Exact respondent tasks: `/root/baseline_b01_isolated`, `/root/baseline_b02_isolated`, `/root/baseline_b03_isolated`, `/root/baseline_b04_isolated`, `/root/baseline_b05_isolated`, `/root/baseline_b06_isolated`, `/root/baseline_b07_isolated`, `/root/baseline_b08_isolated`, `/root/baseline_b09_isolated`, `/root/baseline_b10_isolated`
- Exact prompt files: `work/baseline-evals/dispatch-prompts/B01.txt` through `B10.txt`
- Prompt validation: `10/10` exact scenario-plus-suffix contents; each saved text file has one terminal LF from file serialization.
- Result completeness: `10/10`
- Timestamp validation: `20/20` start/completion values parsed successfully.
- Raw-output ordering: confirmed all ten raw result files existed while both `work/baseline-evals/scores.csv` and `work/baseline-evals/baseline-summary.md` returned `False` from `Test-Path`.
- B04 provenance: intermediate commentary is preserved separately at `work/baseline-evals/respondent-messages/B04-commentary.md`; the scored final response remains untouched in `results/B04.md`.
- Isolation validation result: exit code 0; `isolated_run_validation=PASS`.
- Invalid prior run: retained under `work/baseline-evals/invalid-grouped-run/`; not used for scoring.

Commits: N/A (approved non-Git workspace)
