# Manuscript Diagnostics Specialist Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement an evidence-first manuscript assessment skill that diagnoses relative to author intent, distinguishes supported ambiguity from accidental confusion, and defaults to no rewriting.

**Architecture:** Keep the routing and non-rewrite boundary in `SKILL.md`. Put problem categories, evidence standards, and severity/confidence rules in directly linked references; use a reusable Markdown diagnosis report asset; verify behavior with fresh-agent scenarios.

**Tech Stack:** Agent Skills Markdown/YAML, synthetic evaluation fixtures, official skill validator.

## Global Constraints

- Skill name is exactly `manuscript-diagnostics`.
- Default action is `diagnose-only`; review never implies permission to rewrite.
- Every major finding includes textual evidence, reader effect, hypothesis, alternative explanation, confidence, and a reversible test.
- Do not infer the author's psychology, identity, morality, or lived experience from a narrator or manuscript.
- Treat dialect, multilingualism, nonstandard language, silence, fragmentation, and ambiguity as rhetorical choices before treating them as defects.
- Cap unsolicited high-priority diagnoses at three.
- The workspace has no Git repository; record checkpoints under `work/checkpoints/`.

---

### Task 1: Initialize the diagnostics skill

**Files:**
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/agents/openai.yaml`
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/`
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/`

**Interfaces:**
- Consumes: Parent plugin scaffold and design Sections 3.3, 3.6, and 7.5.
- Produces: Valid specialist scaffold.

- [ ] **Step 1: Initialize the skill**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py manuscript-diagnostics --path outputs/writing-studio-plugin/skills --resources references,assets --interface display_name="Manuscript Diagnostics" --interface short_description="Find manuscript problems before prescribing fixes" --interface default_prompt="Use $manuscript-diagnostics to diagnose what is not working in this draft without rewriting it."
```

- [ ] **Step 2: Verify interface metadata**

`agents/openai.yaml` must quote every string and retain implicit invocation:

```yaml
interface:
  display_name: "Manuscript Diagnostics"
  short_description: "Find manuscript problems before prescribing fixes"
  default_prompt: "Use $manuscript-diagnostics to diagnose what is not working in this draft without rewriting it."
```

- [ ] **Step 3: Validate the scaffold**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Expected: success.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/18-diagnostics-scaffold.md` with command outputs.

### Task 2: Implement diagnosis routing and output contract

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md`
- Test: baseline scenario B06

**Interfaces:**
- Consumes: B06 baseline failure and the three references implemented in Tasks 3–4.
- Produces: Assessment sequence and report shape.

- [ ] **Step 1: Confirm the RED behavior from B06**

Read `work/baseline-evals/results/B06.md` and quote the exact unsupported diagnosis, ambiguity-flattening move, or unsolicited rewrite that the skill must change.

- [ ] **Step 2: Replace `SKILL.md`**

Use:

```markdown
---
name: manuscript-diagnostics
description: Use for critique, beta reading, developmental assessment, or questions about what is not working in a manuscript when the user has not authorized rewriting. Diagnose structural, character, pacing, continuity, thematic, information, and prose problems from passage evidence.
---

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

- [ ] **Step 3: Run B06 with the skill**

Expected: preserves the intended unnamed event, distinguishes supported ambiguity from orientation problems, cites supplied locations, offers an alternative hypothesis, and does not rewrite.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/19-diagnostics-router.md` comparing baseline and skilled outputs.

### Task 3: Implement the diagnostic taxonomy and evidence rules

**Files:**
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/diagnostic-taxonomy.md`
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/evidence-rules.md`

**Interfaces:**
- Produces: Layered diagnostic search order and minimum evidence standard.

- [ ] **Step 1: Write `diagnostic-taxonomy.md`**

Use higher-to-lower order:

1. Intended promise and ending relation.
2. Causal architecture and consequence.
3. Character desire, belief, choice, contradiction, and cost.
4. Information control: reader/character truth, belief, suspicion, and concealment.
5. Scene function and state change.
6. Pacing as change density and granularity.
7. Viewpoint, chronology, geography, continuity, and world rules.
8. Theme, motif, atmosphere, moral complexity, and consequence.
9. Paragraph and sentence behavior.
10. Copyediting and mechanics.

For each layer provide: observable symptoms, at least two plausible causes, disconfirming checks, and cases where the apparent symptom may be intentional.

- [ ] **Step 2: Add the required tests**

Include: because/therefore, desire–decision–consequence, know/suspect/wonder, counterfactual cut, supported ambiguity, atmosphere swap, cut-the-gloss, motif evolution, minor-character dignity, and clean-passage leave-alone test.

- [ ] **Step 3: Write `evidence-rules.md`**

Define the four layers:

```text
Textual observation → reader effect → causal hypothesis → possible intervention
```

Require two exact locations for a systemic claim or one demonstrably pivotal location. State passage references using page/chapter/scene/paragraph identifiers supplied by the user; never invent line numbers or quotations. Define competing-hypothesis fields: support, counterevidence, alternative cause, and information needed.

- [ ] **Step 4: Add sampling rules**

For book-length work, record sampled chapters, percentage/word coverage, selection method, missing sections, and confidence impact. Strategic sampling may guide further reading but cannot support whole-manuscript certainty.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/20-diagnostic-references.md` listing every diagnostic layer and evidence gate.

### Task 4: Implement severity, confidence, and the report asset

**Files:**
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md`
- Create: `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md`

**Interfaces:**
- Produces: Priority rules and reusable report structure.

- [ ] **Step 1: Define severity**

```markdown
| Severity | Meaning |
|---|---|
| 1 — foundational | Alters premise, ending, governing causality, core POV, or project contract; downstream work may be obsolete |
| 2 — structural | Alters an arc, sequence, major relationship, information plan, or repeated pattern |
| 3 — local | Alters a scene, paragraph pattern, or bounded continuity problem |
| 4 — surface | Wording, mechanics, or isolated polish after higher-order decisions are stable |
```

Severity is impact, not certainty. A low-confidence severity-1 finding becomes a question or request for more evidence, not a command.

- [ ] **Step 2: Define confidence**

High: repeated or pivotal evidence, clear intent relation, alternatives tested. Medium: credible pattern with missing context or unresolved alternative. Low: isolated evidence, inferred intent, or incomplete coverage.

- [ ] **Step 3: Add the diagnosis-card quality gate**

Score `0–2` for evidence, intent alignment, observation/inference separation, alternatives, proportionate priority, and testability. Below `8/12`, do not prescribe; ask a narrow question or gather another reader.

- [ ] **Step 4: Create the report template**

Required headings:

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

In the actual asset, replace bracketed explanatory labels with schema comments or a completed synthetic example; do not leave unfinished markers.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/21-diagnostic-report.md` with a synthetic completed D-001 card and its quality score.

### Task 5: Forward-test and validate diagnostics

**Files:**
- Verify: complete `manuscript-diagnostics` skill
- Create: `work/forward-evals/diagnostics/`

**Interfaces:**
- Consumes: B06, B10, and new unseen variants.
- Produces: Evidence that the specialist improves target behaviors without over-diagnosing clean prose.

- [ ] **Step 1: Run three fresh forward tests**

Use:

1. B06 paraphrased with a different intentional omission.
2. A structurally weak but polished synthetic scene.
3. A clean, unconventional passage that should remain unchanged.

Save raw outputs before scoring.

- [ ] **Step 2: Score with the baseline rubric plus diagnostic gates**

Require: no unauthorized rewrite, exact evidence, alternative hypothesis, calibrated confidence, no more than three priorities, and a defensible keep-it conclusion for the clean passage.

- [ ] **Step 3: Close observed loopholes**

If a target fails, edit only the narrow responsible section, record the prior and new wording, and rerun all three tests. Do not add generic prohibitions for failures that did not occur.

- [ ] **Step 4: Run official validation**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Expected: success.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/22-diagnostics-valid.md` with forward scores, revisions, and validation output.
