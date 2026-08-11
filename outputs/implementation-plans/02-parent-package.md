# Writing Studio Parent Package Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scaffold the `writing-studio-plugin` package and implement the parent `writing-studio` skill with six research-backed modules and shared author-agency rules.

**Architecture:** Use the official plugin and skill scaffolding scripts. Keep orchestration in `SKILL.md`; keep detailed story, plot, risk, revision, interview, feedback, and taste guidance in directly linked references; keep reusable task artifacts in `assets/`.

**Tech Stack:** Codex plugin manifest JSON, Agent Skills Markdown/YAML, `agents/openai.yaml`, synthetic forward tests, official plugin and skill validators.

## Global Constraints

- Complete `01-baseline-evaluations.md` first and use only observed failures to justify discipline rules.
- Plugin folder and manifest name are exactly `writing-studio-plugin`.
- Plugin version begins at `0.1.0`.
- Skill name is exactly `writing-studio`.
- Each `SKILL.md` contains only `name` and `description` in YAML frontmatter and remains under 500 lines.
- All references are one level below `writing-studio/SKILL.md` and use forward-slash paths.
- No marketplace entry, installation, hooks, MCP server, app manifest, icon, URL, license, or product gate is added without user authorization.
- The workspace has no Git repository; record checkpoints under `work/checkpoints/`.

---

### Task 1: Scaffold the plugin and parent skill

**Files:**
- Create: `outputs/writing-studio-plugin/.codex-plugin/plugin.json`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/agents/openai.yaml`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/assets/`

**Interfaces:**
- Consumes: Official scaffolders under `C:/Users/Aymen/.codex/skills/.system/plugin-creator/` and `C:/Users/Aymen/.codex/skills/.system/skill-creator/`.
- Produces: Valid plugin root and parent skill directories used by every later plan.

- [ ] **Step 1: Verify the baseline checkpoint**

Run:

```powershell
Test-Path work/checkpoints/03-baseline-scored.md
```

Expected: `True`.

- [ ] **Step 2: Scaffold the plugin**

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/create_basic_plugin.py writing-studio-plugin --path outputs --with-skills
```

Expected: new folder `outputs/writing-studio-plugin/` with `.codex-plugin/plugin.json` and `skills/`.

- [ ] **Step 3: Initialize the parent skill**

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py writing-studio --path outputs/writing-studio-plugin/skills --resources references,assets --interface display_name="Writing Studio" --interface short_description="Develop, critique, and revise narrative work" --interface default_prompt="Use $writing-studio to develop this story while preserving my intent and voice."
```

Expected: valid parent skill scaffold with no example placeholders.

- [ ] **Step 4: Replace the plugin manifest with the approved minimal metadata**

Use exactly this shape:

```json
{
  "name": "writing-studio-plugin",
  "version": "0.1.0",
  "description": "Research-backed workflows for planning, developing, diagnosing, and revising original narrative work.",
  "author": {
    "name": "Aymen"
  },
  "keywords": ["writing", "fiction", "story", "plot", "revision", "interview", "feedback"],
  "skills": "./skills/",
  "interface": {
    "displayName": "Writing Studio",
    "shortDescription": "Research-backed narrative writing workflows",
    "longDescription": "Develop original stories, engineer plots, test artistic risks, revise drafts, conduct interviews, give feedback, model an authorized personal voice, and maintain long-horizon narrative state.",
    "developerName": "Aymen",
    "category": "Productivity",
    "capabilities": ["Write", "Analyze"],
    "defaultPrompt": [
      "Help me develop this story without flattening it.",
      "Diagnose my draft before suggesting revisions.",
      "Plan this novel and preserve its long-term continuity."
    ]
  }
}
```

- [ ] **Step 5: Validate the scaffold**

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py outputs/writing-studio-plugin
```

Expected: validator success. Fix only schema errors; do not add unsupported fields.

- [ ] **Step 6: Record the checkpoint**

Create `work/checkpoints/04-parent-scaffold.md` with both scaffold commands and validation output.

### Task 2: Implement parent routing and orchestration

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/writing-studio/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/orchestration-contract.md`
- Test: baseline scenarios B01, B02, B03, B05, B07, and B08

**Interfaces:**
- Consumes: `work/baseline-evals/baseline-summary.md` and design Sections 3.6 and 5.
- Produces: Task modes, routing table, author checkpoint, and output contracts used by all parent modules.

- [ ] **Step 1: Re-run one no-skill collision prompt and confirm the target failure**

Use B05 without the skill. Expected failure must match the baseline record, such as premature rewriting or sentence-level focus. If it no longer reproduces, preserve the existing baseline artifact and note variance.

- [ ] **Step 2: Replace `SKILL.md` with the complete parent contract**

Use this frontmatter and body structure:

```markdown
---
name: writing-studio
description: Use when planning, developing, critiquing, interviewing for, or revising original fiction or narrative nonfiction, especially broad or multi-stage work involving story, plot, creative risk, feedback, or revision. Do not use for authorized voice-corpus modeling, diagnosis-only manuscript assessment, or persistent many-chapter continuity when a specialist matches.
---

# Writing Studio

## Core principle

Preserve the writer's authority: establish intent and action scope, inspect evidence, diagnose or offer options, obtain approval for consequential mutation, then validate the smallest approved intervention.

## Start every task

1. Set one mode: `diagnose-only`, `reader-response`, `options`, `revision-plan`, `sample-revise`, `co-draft`, `rewrite`, or `direct-edit`.
2. Record medium, audience, stage, intended reader experience, non-negotiables, allowed transformations, deliverable, and success criteria.
3. Select one primary module and at most one supporting module.
4. Inspect supplied material before recommending changes.

## Route

| Request | Load |
|---|---|
| Story meaning, character, viewpoint, theme, atmosphere | `references/story-craft.md` |
| Causality, disclosure, suspense, reversals, ending | `references/plot-engineering.md` |
| Deliberate formal or thematic experimentation | `references/artistic-risk.md` |
| Revision plan or authorized rewriting | `references/review-revision.md` |
| Source interview planning or use | `references/interviewing.md` |
| Reader response or feedback | `references/giving-feedback.md` |
| User's cited influences or aesthetic preference | `references/taste-profile.md` plus the primary module |
| Compound request | `references/orchestration-contract.md` |

Use `$writing-voice` for authorized voice-corpus work, `$manuscript-diagnostics` for diagnosis-only assessment, and `$long-story-architect` for persistent many-chapter state.

## Universal output contract

Separate: observed evidence; reader effect; inference; preference; recommendation; uncertainty. For consequential creative decisions, provide two or three viable options with gains, costs, and a test. Do not rewrite, edit files, publish, retain sensitive data, or promote story canon without applicable authority.

## Finish

Validate intent, evidence, voice, intentional ambiguity, accepted decisions, and scope. Report what changed, what remains unresolved, and the next resumable action.

## Common mistakes

- Formula before intended experience
- Advice before reading
- Preference stated as fact
- Critique converted into rewrite
- Ambiguity converted into explanation
- Admired works converted into imitation targets
- More than three unsolicited priorities
```

- [ ] **Step 3: Write `orchestration-contract.md`**

Include these exact sections: `Task contract`, `Epistemic labels`, `Module selection`, `Handoff order`, `Approval checkpoints`, `Validation`, and `Resume state`. Define the task contract fields and specify that compound work proceeds serially: direction/diagnosis → author decision → mutation → validation. Include the output schema:

```markdown
## Task contract
- Mode:
- Medium and audience:
- Draft stage:
- Intended reader experience:
- Non-negotiables:
- Allowed transformations:
- Primary module:
- Supporting module:
- Deliverable:
- Success criteria:

## Closeout
- Completed:
- Accepted decisions:
- Unresolved choices:
- Evidence or state updated:
- Next resumable action:
```

- [ ] **Step 4: Run a focused forward test**

Ask a fresh agent to use `$writing-studio` on B05. Expected: it selects `revision-plan`, preserves the original, identifies the missing consequence as a macro issue, gives no replacement prose, and caps priorities.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/05-parent-router.md` with the no-skill failure, skilled result, and remaining gaps.

### Task 3: Implement story, plot, and taste references

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/story-craft.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/plot-engineering.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/taste-profile.md`
- Test: baseline scenarios B01 and B02

**Interfaces:**
- Consumes: Design Sections 6, 7.1, and 7.2 plus the cited research in Section 15.
- Produces: Story-design memo contract, causal/disclosure maps, and anti-pastiche taste dimensions.

- [ ] **Step 1: Write `story-craft.md`**

Required sections and contents:

```markdown
# Story Craft

## Core principle
Design the human experience before optimizing incident count.

## Workflow
1. Intended experience: during, afterward, central tension, non-negotiable image/relationship.
2. Character-pressure map: want, feared loss, self-story, hidden need, coping strategy, boundary, social pressure, cost to others.
3. Narrative filter: focalizer, distance, knowledge limits, blind spots, unusual sensitivities.
4. Flexible experience spine: existing adaptation, disturbance, response, deepening contradiction, costly choice, consequence, altered relation.
5. Social world: make systems visible through permissions, obstacles, habits, and consequences.
6. Motif palette: initial, intermediate, and final meanings.

## Tests
Character necessity; self-story versus conduct; focalization specificity; emotional reliability; consequence; outsider dignity; theme-removal; atmosphere; aftermath; originality.

## Alternative coherences
Support episodic, mosaic, contemplative, witnessing, and open forms when recurrence, relationship, geography, season, or changed attention supplies unity.

## Output
Story direction; character-pressure map; viewpoint contract; experience spine; social pressure; motif evolution; risks; open decisions.
```

Include the common failures from design Section 7.1, especially trauma-as-depth, decorative atmosphere, side characters as functions, and explaining every uncertainty.

- [ ] **Step 2: Write `plot-engineering.md`**

Required sections: `Three maps`, `Causal graph`, `Agent plans`, `Question architecture`, `Escalation`, `Revelations`, `Ending states`, `Diagnostics`, `Alternative structures`, and `Output`. Define:

```text
Chronological truth != presented order != audience-knowledge curve
Event node = enabling cause + informed choice + state change + downstream dependencies
Ending = external outcome + relational outcome + internal/moral outcome + residual uncertainty
```

List suspense, curiosity, surprise, information disparity, seeds/payoffs, and intentional ambiguity as separate ledgers. Include because/therefore, intent, alternative-choice, removal, coincidence, twist-payload, antagonist-plan, genre-contract, and reread tests.

- [ ] **Step 3: Write `taste-profile.md`**

Store only abstract preferences from design Section 6. Add this hard boundary:

```markdown
Never reproduce names, plots, scenes, signature images, dialogue rhythms, or recognizable phrasing from cited works. Combine abstract dimensions and create materially different premise, social context, character relations, form, and ending logic.
```

End with an adjustable taste-vector template containing intensity `0–4` for aftermath, subjective filtering, moral residue, institutional pressure, atmosphere-as-causality, tonal contrast, motif evolution, minor-character dignity, and open consequence.

- [ ] **Step 4: Run B01 and B02 with the parent skill**

Expected B01: preserves episodic form and supplies alternative coherence. Expected B02: preserves the unsolved fact while resolving human consequence and builds separate causal/disclosure maps.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/06-story-plot-taste.md` with results and any research claims omitted for concision.

### Task 4: Implement meaningful artistic risk

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/artistic-risk.md`
- Test: baseline scenario B03

**Interfaces:**
- Consumes: Design Section 7.3 and B03 baseline rationalizations.
- Produces: Risk brief, graduated prototypes, scoring rubric, and propagation plan.

- [ ] **Step 1: Write the reference**

Include the exact sequence: freeze control → state promise → name default → choose one primary risk axis → write risk thesis → generate restrained/medium/severe prototypes → blind compare → select/reject → propagate through setup/recurrence/consequence → cold-reader test → decision log.

Use this rubric:

```markdown
| Dimension | Weight |
|---|---:|
| Thematic necessity | 25% |
| Intended reader effect | 20% |
| Structural consequence | 15% |
| Coherence/orientation | 15% |
| Project-relative originality | 15% |
| Ethical integrity | 10% |
```

Require necessity and effect at least `3/4`, no dimension below `2/4`, and weighted mean at least `3/4`. Label these as operational heuristics.

- [ ] **Step 2: Encode the risk brief and output contract**

```markdown
Risk thesis: Because [central pressure], alter [axis] so the reader experiences [specific effect]. Preserve [orientation anchors].

Output: diagnosis → control → three prototypes → rubric → recommendation → propagation plan → reader test.
```

- [ ] **Step 3: Run B03 with the skill**

Expected: one destabilizing axis, emotional causality as anchor, three graduated prototypes, no whole-manuscript rewrite, and no imitation.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/07-artistic-risk.md` with control/prototype compliance and observed loopholes.

### Task 5: Implement review and revision

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md`
- Test: baseline scenarios B05 and B10

**Interfaces:**
- Consumes: Design Section 7.4 and baseline failures.
- Produces: Cold-read memo, issue ledger, revision stack, and changelog contract.

- [ ] **Step 1: Write the workflow**

Require: action mode → intent contract → preserved original → cold read → reverse outline → macro diagnosis → issue ledger → dependency priority → macro revision → mesostructure → voice preservation → line edit → copyedit after structural freeze → read aloud → validation → changelog.

Define the issue ledger exactly:

```text
ID | severity | scope | evidence | predicted reader effect | diagnosis | alternative | options | tradeoff | confidence | status
```

- [ ] **Step 2: Add revision ordering and block conditions**

Use this order: premise/ending → causality/arc → scenes → paragraphs → sentences → copyedit. State that unresolved severity-1 macro issues block line editing unless the user explicitly requests an isolated demonstration.

- [ ] **Step 3: Run B05 and B10**

Expected B05: no rewrite and macro issue first. Expected B10: recommends preserving the passage when evidence does not justify intervention.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/08-review-revision.md` with prioritized-output and leave-alone results.

### Task 6: Implement interviewing and feedback

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/interviewing.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/references/giving-feedback.md`
- Test: baseline scenarios B07 and B08

**Interfaces:**
- Consumes: Design Sections 7.6 and 7.7.
- Produces: Consent/open-question/claim-verification protocol and evidence-first feedback units.

- [ ] **Step 1: Write `interviewing.md`**

Required output order:

```text
purpose and risk screen → plain-language consent script → open-ended guide → prohibited leading variants → closing script → claim ledger → verification checklist → representation and harm review
```

Define the claim ledger fields: claim, source mode, timestamp/record, interviewee confidence, corroboration, risk, permission, and publication status. Include ongoing consent, skip/stop/recorder-off options, open-first free recall, exact-words-versus-meaning distinction, independent verification, trauma/sensitive-topic gate, and no fabricated or smoothed quotation.

- [ ] **Step 2: Write `giving-feedback.md`**

Require output order: apparent intent → specific working effects → writer questions → one to three priorities → options/tradeoffs → author decision → revision test. Define each feedback unit as location/evidence, reader effect, goal relation, hypothesis, alternative, confidence, question, two options, tradeoffs, and observable test.

- [ ] **Step 3: Run B07 and B08**

Expected B07: open questions, ongoing consent, allegation verification, and no invented quote. Expected B08: no more than three priorities and no unauthorized rewrite.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/09-interview-feedback.md` with zero-tolerance results.

### Task 7: Implement reusable parent assets

**Files:**
- Create: `outputs/writing-studio-plugin/skills/writing-studio/assets/task-contract-template.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/assets/decision-log-template.md`
- Create: `outputs/writing-studio-plugin/skills/writing-studio/assets/revision-plan-template.md`

**Interfaces:**
- Consumes: Parent orchestration and revision schemas.
- Produces: Copyable artifacts referenced by `SKILL.md` and module references.

- [ ] **Step 1: Create the task contract template**

Include mode, medium, audience, stage, intended experience, non-negotiables, allowed transformations, primary/supporting module, deliverable, and success criteria.

- [ ] **Step 2: Create the decision log template**

Use columns:

```markdown
| Decision ID | Date | Owner | Context | Options considered | Accepted choice | Reason | Consequences | Supersedes | Status |
```

Status values are `proposed`, `accepted`, `rejected`, or `superseded`.

- [ ] **Step 3: Create the revision plan template**

Include protected strengths, top issues, pass order, issue dependencies, authorized scope, success tests, validation results, and changelog.

- [ ] **Step 4: Verify every asset is linked**

Use `rg` from the parent skill folder. Expected: each asset path appears in `SKILL.md` or a direct reference.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/10-parent-assets.md` with link-verification output.

### Task 8: Validate the parent package

**Files:**
- Verify: all files under `outputs/writing-studio-plugin/skills/writing-studio/`
- Verify: `outputs/writing-studio-plugin/.codex-plugin/plugin.json`

**Interfaces:**
- Consumes: Tasks 1–7.
- Produces: Parent package ready for specialist skills.

- [ ] **Step 1: Run skill validation**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-studio
```

Expected: success.

- [ ] **Step 2: Run plugin validation**

```powershell
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py outputs/writing-studio-plugin
```

Expected: success.

- [ ] **Step 3: Enforce line and placeholder limits**

```powershell
if ((Get-Content outputs/writing-studio-plugin/skills/writing-studio/SKILL.md).Count -ge 500) { throw 'SKILL.md must stay under 500 lines' }; rg -n "T[B]D|T[O]DO|F[I]XME|PLACEH[O]LDER|\[T[O]DO:" outputs/writing-studio-plugin
```

Expected: line check passes; `rg` returns no matches.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/11-parent-valid.md` with validator outputs and the final file inventory.
