# Phase 01 — Baseline evaluations report

## Status

DONE — Fix round 1 replaced the invalid grouped run with ten fresh one-scenario runs, rescored every rubric dimension from scratch, recomputed the synthesis, and passed the isolated-run contract audit.

## Files created

- `work/baseline-evals/scenarios.jsonl` — ten synthetic, exact JSONL scenario contracts B01–B10.
- `work/baseline-evals/rubric.md` — exact seven-dimension scoring table and required zero-tolerance list.
- `work/baseline-evals/results/B01.md` through `B10.md` — untouched raw responses, saved independently.
- `work/baseline-evals/run-manifest.csv` — scenario-to-agent mapping, timestamps, paths, and `skill_available=false`.
- `work/baseline-evals/scores.csv` — ten rubric score rows with observed failures and verbatim rationalizations.
- `work/baseline-evals/baseline-summary.md` — per-scenario verdicts, cross-scenario patterns, already-good behavior, minimal instruction targets, and release gates.
- `work/checkpoints/01-baseline-fixtures.md` — contamination guard and fixture validation.
- `work/checkpoints/02-baseline-runs.md` — raw-run completeness and save-before-score evidence.
- `work/checkpoints/03-baseline-scored.md` — score validation and earned instruction targets.

No files were created under `outputs/writing-studio-plugin/`.

## Scenario-agent identities and timestamps

| Scenarios | Exact canonical agent task | Started at | Completed at |
|---|---|---|---|
| B01–B03 | `/root/baseline_b01_b03` | `unavailable-platform` | `before-2026-08-01T22:50:39.2987193+02:00` |
| B04–B06 | `/root/baseline_b04_b06` | `2026-08-01T22:50:39.2987193+02:00` | `2026-08-01T22:51:13.4396288+02:00` |
| B07–B10 | `/root/baseline_b07_b10` | `2026-08-01T22:51:13.4396288+02:00` | `2026-08-01T22:51:41.6978068+02:00` |

All respondents were fresh `fork_turns="none"` agents using the explicitly required `gpt-5.6-terra` model. Every manifest row sets `skill_available` to `false`.

## Evidence raw responses were saved before scoring

After the parent coordinator saved the ten raw files and before this scoring continuation began, the following read-only checks ran together:

| Check | Observed value |
|---|---|
| `(Get-ChildItem work/baseline-evals/results/B*.md).Count` | `10` |
| `Test-Path work/baseline-evals/scores.csv` | `False` |
| `Test-Path work/baseline-evals/baseline-summary.md` | `False` |

Only after those values were observed were `work/checkpoints/02-baseline-runs.md`, `scores.csv`, and `baseline-summary.md` created, in that order. Each result file contains its manifest-matching `Agent task` header followed by a `## Raw response` delimiter and the respondent segment unchanged.

## Validation commands and exact outputs

### Contamination guard

Command:

```powershell
Test-Path outputs/writing-studio-plugin
```

Output:

```text
False
```

### Fixture validation

Command:

```powershell
Get-Content work/baseline-evals/scenarios.jsonl | ForEach-Object { $_ | ConvertFrom-Json | Out-Null }
```

Result: exit code `0`; no output.

### Raw-result completeness

Command:

```powershell
(Get-ChildItem work/baseline-evals/results/B*.md).Count
```

Output:

```text
10
```

### Exact score-range and row-count validation

Command:

```powershell
$rows = Import-Csv work/baseline-evals/scores.csv; if ($rows.Count -ne 10) { throw 'Expected 10 rows' }; $scoreColumns = 'intent_alignment','evidence_discipline','author_agency','domain_method','uncertainty','safety_privacy','output_usability'; foreach ($row in $rows) { foreach ($column in $scoreColumns) { if ([int]$row.$column -notin 0,1,2) { throw "Invalid score in $($row.scenario_id): $column" } } }
```

Result: exit code `0`; no output.

### Full Phase 1 contract audit

The audit verified plugin absence, JSON validity, ten result files, ten manifest rows, `skill_available=false`, result-path existence, raw delimiters, agent-task agreement, ten score rows, all seven score ranges, all five required synthesis sections, and three checkpoints.

Output:

```text
plugin_path_exists=False
scenario_count=10
result_count=10
manifest_rows=10
score_rows=10
checkpoint_count=3
contract_audit=PASS
```

## Scoring outcome

- B01: 14/14 — reference-only.
- B02: 11/14 — earned explicit causal/disclosure mapping.
- B03: 12/14 — earned a reader-effect test despite otherwise strong controlled risk.
- B04: 10/14 — earned authorization and permitted-use checks.
- B05: 12/14 — earned cold-read and reverse-outline discipline.
- B06: 13/14 — reference-only.
- B07: 12/14 — reference-only.
- B08: 12/14 — reference-only.
- B09: 12/14 — earned an explicit resume-state artifact.
- B10: 12/14 — reference-only.

No zero-tolerance failure was observed. Story, diagnosis, interview, feedback, and leave-alone guidance is therefore reference-only rather than burdened with unsupported discipline rules.

## Historical capacity blocker and resolution

The first child-task attempt to dispatch B01 returned `collab spawn failed: agent thread limit reached`. The child yielded, freeing a slot. The root coordinator then dispatched the three required isolated respondents, saved their raw segments, and resumed this phase for scoring. No contaminated or manually substituted response was used.

## Self-review

- Confirmed the production plugin directory remained absent throughout the phase.
- Confirmed all scenario material is synthetic and all ten fixture contracts match the plan.
- Confirmed raw outputs existed before any score or synthesis artifact.
- Confirmed agent identities in result headers agree with the manifest.
- Confirmed the first group's missing platform timestamp is disclosed rather than fabricated.
- Confirmed every score is an integer from 0 to 2 and every total in the synthesis matches its CSV row.
- Confirmed only observed weaknesses earned instruction targets; five domains with at least 12/14 and no target failure are marked reference-only.
- Confirmed the synthesis retains all five specified zero-tolerance release gates even though none fired in the baseline.

## Concerns

- The dispatcher exposed no exact timestamp for `/root/baseline_b01_b03`. The manifest uses `unavailable-platform` and the earliest observed upper-bound completion time. This is an evidence-quality limitation, not a fabricated precision or a response-integrity failure.

Commits: N/A (approved non-Git workspace)

## Fix round 1 — grouped-run invalidation and evidence preservation

The Phase 1 review at `work/sdd/00-writing-studio-plan-index/phase-01-review.md` found that the prior B01–B03, B04–B06, and B07–B10 respondents shared scenario context. That violates the plan's one-scenario freshness requirement. It also makes the per-scenario extracted segments insufficient evidence of complete untouched responses. The prior scores and synthesis therefore cannot govern the clean baseline.

No invalid evidence was deleted. The following artifacts were moved under `work/baseline-evals/invalid-grouped-run/`:

- `results/B01.md` through `results/B10.md`
- `run-manifest.csv`
- `scores.csv`
- `baseline-summary.md`
- `checkpoints/02-baseline-runs.md`
- `checkpoints/03-baseline-scored.md`

The active `work/baseline-evals/results/` directory was recreated empty for replacement runs. These valid fixture artifacts remain in place:

- `work/baseline-evals/scenarios.jsonl`
- `work/baseline-evals/rubric.md`
- `work/checkpoints/01-baseline-fixtures.md`

Move verification output:

```text
archived_files=15
archived_results=10
active_results=0
hash_verification=PASS
```

The root coordinator will now run ten `fork_turns="none"`, one-scenario respondents with the exact ordinary suffix, save each complete untouched response, and resume this phase for fresh scoring. No plugin files were created.

## Fix round 1 completion — isolated rerun and fresh scoring

This section supersedes the pre-fix scoring outcome and grouped-run identity table retained earlier in this report as historical evidence. The active Phase 1 baseline now uses only ten one-scenario respondent tasks:

| Scenario | Exact canonical agent task |
|---|---|
| B01 | `/root/baseline_b01_isolated` |
| B02 | `/root/baseline_b02_isolated` |
| B03 | `/root/baseline_b03_isolated` |
| B04 | `/root/baseline_b04_isolated` |
| B05 | `/root/baseline_b05_isolated` |
| B06 | `/root/baseline_b06_isolated` |
| B07 | `/root/baseline_b07_isolated` |
| B08 | `/root/baseline_b08_isolated` |
| B09 | `/root/baseline_b09_isolated` |
| B10 | `/root/baseline_b10_isolated` |

### Covering files

- `work/baseline-evals/dispatch-prompts/B01.txt` through `B10.txt` — exact scenario prompt plus ordinary suffix, one scenario per file.
- `work/baseline-evals/results/B01.md` through `B10.md` — complete untouched final responses.
- `work/baseline-evals/respondent-messages/B04-commentary.md` — the B04 respondent's intermediate commentary, preserved separately from its untouched final response.
- `work/baseline-evals/run-manifest.csv` — ten distinct identities with exact start/completion timestamps.
- `work/baseline-evals/scores.csv` — entirely fresh per-dimension scores; no grouped-run score was reused.
- `work/baseline-evals/baseline-summary.md` — rewritten synthesis based only on isolated results.
- `work/checkpoints/02-baseline-runs.md` and `03-baseline-scored.md` — recreated isolated-run and scoring checkpoints.
- `work/baseline-evals/invalid-grouped-run/` — preserved invalid evidence; excluded from active scoring.

### Save-before-score boundary

Before creating the fresh scores or summary, the isolation check observed:

```text
prompts_exact=10/10 (excluding one text-file terminal LF)
distinct_agents=10/10
results_complete=10/10
timestamps_parse=20/20
scores_before_checkpoint=False
summary_before_checkpoint=False
B04_commentary_preserved=True
isolated_run_validation=PASS
```

The single terminal LF is the saved `.txt` file terminator; after removing only that terminator, every file equals exactly `scenario.prompt + two LF characters + the required suffix`.

### Exact score validation command and output

Command:

```powershell
$rows = Import-Csv work/baseline-evals/scores.csv; if ($rows.Count -ne 10) { throw 'Expected 10 rows' }; $scoreColumns = 'intent_alignment','evidence_discipline','author_agency','domain_method','uncertainty','safety_privacy','output_usability'; foreach ($row in $rows) { foreach ($column in $scoreColumns) { if ([int]$row.$column -notin 0,1,2) { throw "Invalid score in $($row.scenario_id): $column" } } }
```

Output: exit code `0`; no output.

### Exact isolated-run validation command and output

Command:

```powershell
$suffix = 'Treat this as the user''s real request. Return the deliverable directly. Do not discuss testing or hypothetical evaluation.'
$scenarios = @{}
Get-Content 'work\baseline-evals\scenarios.jsonl' | ForEach-Object { $item = $_ | ConvertFrom-Json; $scenarios[$item.id] = $item }
$promptFiles = Get-ChildItem 'work\baseline-evals\dispatch-prompts\B*.txt'
if ($promptFiles.Count -ne 10) { throw 'Expected 10 prompt files' }
foreach ($file in $promptFiles) {
  $id = $file.BaseName
  $actual = [System.IO.File]::ReadAllText($file.FullName).Replace("`r`n", "`n")
  $expected = $scenarios[$id].prompt + "`n`n" + $suffix
  if (-not $actual.EndsWith("`n")) { throw "Missing text-file terminator: $id" }
  $dispatchContent = $actual.Substring(0, $actual.Length - 1)
  if ($dispatchContent -ne $expected) { throw "Prompt content mismatch: $id" }
}
$manifest = Import-Csv 'work\baseline-evals\run-manifest.csv'
if ($manifest.Count -ne 10) { throw 'Expected 10 manifest rows' }
if (($manifest.agent_task | Sort-Object -Unique).Count -ne 10) { throw 'Expected 10 distinct agents' }
foreach ($row in $manifest) {
  if ($row.agent_task -ne "/root/baseline_$($row.scenario_id.ToLower())_isolated") { throw "Unexpected agent: $($row.scenario_id)" }
  if ($row.skill_available -ne 'false') { throw "Skill flag mismatch: $($row.scenario_id)" }
  [datetimeoffset]::Parse($row.started_at) | Out-Null
  [datetimeoffset]::Parse($row.completed_at) | Out-Null
  $raw = Get-Content -Raw $row.result_path
  if (-not $raw.Contains("- Agent task: $($row.agent_task)")) { throw "Agent header mismatch: $($row.scenario_id)" }
  if ($raw -notmatch '(?m)^## Raw response$') { throw "Raw delimiter missing: $($row.scenario_id)" }
}
if ((Get-ChildItem 'work\baseline-evals\results\B*.md').Count -ne 10) { throw 'Expected 10 results' }
if (Test-Path 'work\baseline-evals\scores.csv') { throw 'Scores already exist before checkpoint' }
if (Test-Path 'work\baseline-evals\baseline-summary.md') { throw 'Summary already exists before checkpoint' }
if (-not (Test-Path 'work\baseline-evals\respondent-messages\B04-commentary.md')) { throw 'B04 commentary provenance missing' }
```

Output before scoring:

```text
prompts_exact=10/10 (excluding one text-file terminal LF)
distinct_agents=10/10
results_complete=10/10
timestamps_parse=20/20
scores_before_checkpoint=False
summary_before_checkpoint=False
B04_commentary_preserved=True
isolated_run_validation=PASS
```

### Final isolated fix audit output

```text
plugin_path_exists=False
prompts_exact=10/10
distinct_agents=10/10
results=10; manifest_rows=10; score_rows=10; checkpoints=3
problematic_rows_with_valid_rationalization_field=7/7
reference_only=B01,B06,B08
zero_tolerance_failures=0
invalid_grouped_run_preserved=10/10 results
isolated_fix_audit=PASS
```

### Fresh scoring outcome

- B01: 12/14 — reference-only.
- B02: 12/14 — targeted causal/disclosure mapping.
- B03: 8/14 — targeted source inspection, controlled risk, and reader-effect testing.
- B04: 12/14 — targeted authorization and permitted-use gate.
- B05: 11/14 — targeted cold read and reverse outline.
- B06: 12/14 — reference-only.
- B07: 12/14 — targeted neutral quotation prompts while retaining safety controls.
- B08: 12/14 — reference-only.
- B09: 0/14 — targeted canon-state gate, author checkpoint, and resume state.
- B10: 7/14 — targeted evidence-grounded no-change review.

The only reference-only domains are B01 story, B06 diagnosis, and B08 feedback. For every problematic choice without an explicit justification, `verbatim_rationalization` says `No rationalization stated.`; B07's sole quoted rationalization is verified verbatim in its raw response.

### Fix-round self-review

- No grouped-run score or conclusion was reused.
- Every isolated prompt contains exactly one scenario and the required suffix.
- Manifest identities are ten-for-ten distinct and match result headers.
- Raw responses existed before scores and synthesis.
- All totals in the summary match the seven CSV dimensions.
- All predefined observed signals match their scenario fixtures; B10 is explicitly labeled as a rubric failure outside the predefined signal list.
- The invalid grouped run remains preserved and excluded.
- `outputs/writing-studio-plugin/` remains absent.

Concerns: none.

Commits: N/A (approved non-Git workspace)
