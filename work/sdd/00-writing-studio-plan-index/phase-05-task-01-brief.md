# Phase 5 Task 1 — long-story architect scaffold

## Objective

Initialize only the `long-story-architect` specialist scaffold and implicit-invocation interface required by the approved plan. Keep downstream project-state schema, validator behavior, workflow prose, references, templates, fixtures, and tests for Tasks 2–7 out of this task.

## Required skills and authority

Before acting, fully read and follow the local `superpowers:using-superpowers`, `superpowers:writing-skills`, and `skill-creator` instructions. Then fully read:

- `outputs/implementation-plans/00-writing-studio-plan-index.md`
- `outputs/implementation-plans/05-long-story-architect.md`, Global Constraints and Task 1
- `outputs/writing-studio-design.md`, Sections 3.4, 3.6, 7.9, 8, and 9.2
- this brief

Use `superpowers:subagent-driven-development` only as the parent orchestration method; do not dispatch child agents from this scoped implementation task.

## Allowed production writes

Create only:

- `outputs/writing-studio-plugin/skills/long-story-architect/SKILL.md`
- `outputs/writing-studio-plugin/skills/long-story-architect/agents/openai.yaml`
- empty directory `outputs/writing-studio-plugin/skills/long-story-architect/references/`
- empty directory `outputs/writing-studio-plugin/skills/long-story-architect/assets/`
- empty directory `outputs/writing-studio-plugin/skills/long-story-architect/scripts/`

Create evidence only at:

- `work/checkpoints/23-long-story-scaffold.md`
- `work/sdd/00-writing-studio-plan-index/phase-05-task-01-report.md`

Do not modify plugin metadata, any existing skill, test, fixture, plan, baseline, evaluation, prior checkpoint/report, marketplace, installation state, or progress ledger. Do not create Task 2 files or a review package.

## Required implementation sequence

1. Capture a complete path/SHA-256 inventory of all existing canonical plugin files before initialization, excluding only runtime `__pycache__`/`.pyc` artifacts. Record the known runtime-cache inventory separately.
2. Run the exact official initializer command from Phase 5 Task 1. Preserve its command, stdout/stderr, exit code, and created inventory in checkpoint/report evidence.
3. Inspect the generated files before any correction. If the generated `SKILL.md` is not officially valid or contains generated placeholder/frontmatter structure beyond the approved contract, capture that natural validator result before the minimal correction.
4. Use `apply_patch` for any manual correction. Keep `SKILL.md` a neutral valid scaffold: exact two-key frontmatter (`name`, `description`), a heading, and no Task 2–7 operational/schema prose. The description must accurately trigger for novels, serials, manga, seasons, multi-volume or multi-session stories where canon, timeline, continuity, thread, payoff, or resumption state matters.
5. Make `agents/openai.yaml` exact UTF-8/LF bytes for:

```yaml
interface:
  display_name: "Long Story Architect"
  short_description: "Maintain canon and continuity across long stories"
  default_prompt: "Use $long-story-architect to plan this long story and preserve its canon across sessions."
```

The literal `$long-story-architect` must survive PowerShell interpolation. Add no `policy` block: implicit invocation remains enabled.
6. Verify `references/`, `assets/`, and `scripts/` exist and are empty. Do not add placeholder files merely to retain directories.
7. Run the official skill validator exactly as specified in the plan and require exit 0 with `Skill is valid!`.
8. Run the official plugin validator and require exit 0.
9. Verify exact two-key frontmatter, exact YAML bytes, literal invocation token, no policy block, strict UTF-8 without BOM, LF-only with final LF, no placeholder/TODO text, no admired-work title, no private/user prose or path, and exact scoped inventory.
10. Recompute the complete pre-task canonical production inventory. Every pre-existing canonical path/hash must match. The only canonical additions may be the new `SKILL.md` and YAML. Runtime caches must remain unchanged and must not be claimed as canonical.

## Evidence requirements

Checkpoint 23 and the Task 1 report must include:

- official initializer command/output/exit and exact created paths;
- untouched generated validation result, if correction was needed;
- exact correction rationale and final file shapes;
- official final skill and plugin validator outputs/exits;
- encoding, frontmatter, YAML, privacy/title, placeholder, empty-resource, and inventory checks;
- the complete before/current SHA-256 comparison for every pre-existing canonical plugin file, not only a count;
- runtime-cache paths/hashes and an explicit Phase 6 cleanup deferral;
- files changed, self-review, concerns, and final hashes of `SKILL.md` and YAML.

## Handoff

Return the exact files changed, final SHA-256 values, validator and preservation results, and any ambiguity. Do not describe Task 1 as completing state validation or long-horizon behavior; it only establishes a valid specialist scaffold for later tasks.
