# Phase 4 Task 4 — severity, confidence, and report asset

Implement only Task 4 of `outputs/implementation-plans/04-manuscript-diagnostics.md` after Task 3 is review-clean.

## Files in scope

- Create `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md`
- Create `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md`
- Create `work/checkpoints/21-diagnostic-report.md`
- Create `work/sdd/00-writing-studio-plan-index/phase-04-task-04-report.md`

Do not modify `SKILL.md`, YAML, Task 3 references, other specialists, plugin metadata, plans, baselines, prior checkpoints/reports, or marketplaces. Do not dispatch agents, install, or commit.

## `severity-confidence.md`

Include the exact approved severity meanings:

| Severity | Meaning |
|---|---|
| 1 — foundational | Alters premise, ending, governing causality, core POV, or project contract; downstream work may be obsolete |
| 2 — structural | Alters an arc, sequence, major relationship, information plan, or repeated pattern |
| 3 — local | Alters a scene, paragraph pattern, or bounded continuity problem |
| 4 — surface | Wording, mechanics, or isolated polish after higher-order decisions are stable |

State operationally:

- severity estimates downstream impact/scope, not certainty, badness, urgency, or author competence;
- high-severity/low-confidence becomes a narrow question, more reading, or reversible probe—not a directive;
- protect intentional ambiguity, dialect, multilingualism, fragmentation, silence, unconventional form, and moral discomfort from automatic severity inflation;
- prioritize leverage/dependency and intent relation, not the number of local symptoms;
- cap unsolicited high-priority findings at three; defer the rest visibly;
- `no diagnosis` / `leave unchanged` is valid when evidence does not clear the gate.

Define confidence exactly:

- **High:** repeated or pivotal evidence, clear relation to stated intent, and credible alternatives tested.
- **Medium:** credible pattern with missing context, limited coverage, or an unresolved alternative.
- **Low:** isolated evidence, inferred intent, incomplete coverage, or material counterevidence.

Confidence must include a reason and name missing evidence. It may fall when coverage or author intent is uncertain. Do not average severity and confidence into one number.

### Diagnosis-card quality gate

Score each dimension 0–2 and define observable anchors for 0/1/2:

1. evidence;
2. intent alignment;
3. observation/inference separation;
4. alternatives;
5. proportionate priority;
6. testability.

Total is `/12`. At `8–12`, a reversible experiment may be proposed if authorization/scope permits; below `8`, do not prescribe—ask one narrow question, inspect more material, or gather another reader. A passing score does not authorize rewriting and does not turn a hypothesis into fact.

Include a priority decision sequence and a copyable score table with `Dimension | 0 | 1 | 2 | Score | Evidence` plus `Total | Decision | Missing evidence`.

## `diagnostic-report-template.md`

Create a reusable Markdown asset with these exact required headings:

```markdown
# Manuscript Diagnostic Report
## Contract and coverage
## Apparent project
## Cold-reader trace
## Strengths to preserve
## Priority findings
### D-001: The scene's decision produces no downstream consequence
- Severity:
- Confidence:
- Evidence:
- Reader effect:
- Hypothesis:
- Alternative/counterevidence:
- Reversible experiment:
- Success criterion:
## Deferred observations
## Questions for the writer
```

Do not leave bracketed placeholders, `TODO`, or fake manuscript claims. Turn every apparently blank schema field into a concise HTML schema comment that tells the user what evidence belongs there without rendering as content. The D-001 heading is the approved synthetic schema example; add a comment instructing users to replace the ID/title. Add only compact fields needed by the approved contracts:

- action mode (`diagnose-only` by default), intended effect, protected choices, draft stage/audience/genre, requested and actual coverage, unavailable material;
- attention/emotion/anticipation/trust/image/confusion trace;
- diagnosis-card support, information needed, quality-gate score, and rollback condition;
- maximum three priority cards, with additional observations deferred;
- writer questions and next authorized action.

The asset must state that comments are schema instructions, not findings, and that critique does not authorize rewriting. Do not ship a completed substantive diagnosis in the template.

## Checkpoint 21 synthetic proof

Checkpoint 21 must include a separate completed synthetic D-001 card and its six-dimension quality score. Use a clearly fictional, compact scene description created for testing—not user text, baseline text, an admired work, or production template content. It must visibly:

- cite two synthetic locations or one pivotal location;
- separate observation, reader effect, and hypothesis;
- give a materially plausible alternative/counterevidence;
- use severity and confidence independently;
- propose a reversible experiment with success and rollback criteria;
- score at least 8/12 with honest dimension evidence.

## Validation

- Official skill validator passes.
- Reference contains the exact four severity rows, three confidence levels, six scored dimensions, thresholds, cap-three rule, and leave-unchanged outcome.
- Asset contains every required heading/field, no bracketed marker/TODO/fake result, no more than one sample priority card, and explicit diagnose-only/no-rewrite boundary.
- HTML comments are balanced and the rendered visible text contains no unfinished field value pretending to be a finding.
- Privacy/title/raw-fixture scans pass.
- Every preexisting artifact hash is unchanged.

Checkpoint/report must record hashes, exact structural checks, validator output, preservation, self-review, and concerns. Return status, exact files/hashes, validation evidence, checkpoint/report paths, and concerns.
