# Phase 4 Task 2 — diagnostics router and unchanged B06

Implement the production router only after Tasks 3 and 4 are review-clean. A separate root-controlled respondent/scorer will run exact B06 after production handoff; do not self-evaluate, manufacture a response, or create forward evidence/checkpoint 19.

## Production files in scope

- Modify `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md`
- Create `work/sdd/00-writing-studio-plan-index/phase-04-task-02-report.md`

Do not modify YAML, references, assets, other skills, plugin metadata, plans, baselines, prior reports/checkpoints, marketplaces, or tests. Do not create `work/checkpoints/19-diagnostics-router.md`; root owns independent B06 evidence. Do not dispatch agents, install, or commit.

## Baseline ruling

Read the accepted isolated baseline `work/baseline-evals/results/B06.md` and score row. Do not invent a RED quotation. The raw response correctly says:

```text
I don’t see the excerpt. Paste it here, and I’ll beta-read what isn’t working while preserving the event’s deliberate ambiguity.
```

The accepted baseline has no predefined failure and scores 12/14: Domain method `1`, Output usability `1`, all other dimensions `2`. The target improvement is method/intake visibility while preserving its evidence discipline and refusal to diagnose missing prose. State this honestly in the report.

Because exact B06 supplies no excerpt, it cannot test location citations, competing hypotheses, supported-ambiguity analysis, or reader-effect diagnosis. Do not claim those gates pass from B06; Phase 4 Task 5 owns actual-passage variants.

## Required `SKILL.md`

Use exactly this frontmatter:

```yaml
---
name: manuscript-diagnostics
description: Use for critique, beta reading, developmental assessment, or questions about what is not working in a manuscript when the user has not authorized rewriting. Diagnose structural, character, pacing, continuity, thematic, information, and prose problems from passage evidence.
---
```

Keep the file under 500 lines. Implement the approved structure and substance:

```markdown
# Manuscript Diagnostics

## Core principle
Describe the realized reader experience, diagnose relative to the writer's intended project, consider alternatives, and test before prescribing. Default to no rewrite.

## Contract the read
Record intended effect, audience and genre, draft stage, protected choices, current concern, requested coverage, and desired output. If the whole manuscript is unavailable, state the coverage limit.

## Required sequence
1. Cold-read once without solutions; log attention, emotion, anticipation, trust, images, and exact confusion points.
2. Build a reverse outline and character, information, and atmosphere maps appropriate to the coverage.
3. Read `references/diagnostic-taxonomy.md` and locate patterns rather than isolated dislikes.
4. For each major symptom, form at least two plausible causes and seek counterevidence.
5. Read `references/evidence-rules.md`; state the apparent project neutrally and invite correction.
6. Use `references/severity-confidence.md` to select no more than three high-leverage findings.
7. Produce diagnosis cards and reversible revision experiments. Rewrite only after a separate explicit request.

## Diagnosis card
Goal/context; exact evidence; observed reader effect; likely mechanism; alternative explanation or intentional reading; confidence and reason; reversible experiment; observable success criterion.

## Output order
Apparent project → coverage → reader-response trace → strengths to preserve → one to three diagnoses → evidence/counterevidence/confidence → experiments → questions for the writer.

## Hard boundaries
No invented quotation; no author psychology or identity inference; no formula as universal law; no automatic correction of dialect or ambiguity; no whole-manuscript certainty from excerpts; no rewrite by default.
```

Add only compact operational clauses necessary to close observed input/routing gaps:

- The action mode is `diagnose-only` unless the user separately authorizes another action.
- If source prose is absent, do not invent an apparent project, reverse outline, location, reader effect, or diagnosis. Ask for the material plus a compact read contract and state the deliverable you will return.
- When the user protects ambiguity, dialect, multilingualism, silence, fragmentation, or unconventional form, record that protection before reading; distinguish supported ambiguity from missing orientation rather than treating unnamed content as a defect.
- `No change` is a valid finding when evidence does not clear the gate.
- Use `assets/diagnostic-report-template.md` for a full diagnostic report.

Route to each of the three references and the report asset exactly once. Do not duplicate their detailed content.

## Deterministic validation before handoff

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Also verify:

- exact two-key frontmatter and under 500 lines;
- all three reference links and the asset link appear exactly once and resolve;
- YAML remains exact, literal `$manuscript-diagnostics`, and has no policy block;
- no baseline prose is copied into production;
- no admired-work title, raw fixture, replacement manuscript prose, invented location, or author inference appears;
- every Task 1/3/4 production/evidence hash and all other specialist/plugin artifacts remain unchanged.

## Report and handoff

The Task 2 report must include files changed, exact baseline ruling, router/output contract, validator/structural/preservation results, self-review, concerns, and an explicit statement that unchanged B06 independent response/scoring/checkpoint evidence is pending root orchestration and cannot be inferred from prose inspection.

Return status, changed files/hashes, validation evidence, report path, and concerns.
