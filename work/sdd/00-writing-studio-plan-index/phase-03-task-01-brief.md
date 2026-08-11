# Phase 3 Task 1 brief — initialize writing-voice

Read this first. It is your complete task-local requirements; do not read the whole phase plan.

## Context

This is the first task of the approved `writing-voice` specialist inside the existing `outputs/writing-studio-plugin` package. The parent `writing-studio` skill is complete and must remain unchanged.

An isolated no-skill baseline already exists. B04 correctly refused a permanent/scientific voice claim from 1,200 single-topic words but omitted the required authorization/provenance check. Do not write final behavioral guidance in this scaffold task; later Task 5 will address that observed gap.

## Binding global constraints

- Use only authorized corpus paths; never copy raw corpus text into the installed skill, profile, fixtures, or logs.
- `writing-voice` must have `policy.allow_implicit_invocation: false`.
- Corpus-size and similarity thresholds are engineering heuristics, not forensic guarantees.
- Whole documents, not sentences, are the split unit; holdout content is never used to build training profiles.
- No demographic, psychological, educational, identity, or forensic-authorship inference.
- Unsupported tokenizer/language coverage must be reported as reduced rather than treated as comparable.
- This workspace intentionally has no Git repository. Do not initialize one and do not create commits.
- Do not install the plugin, edit a marketplace, or change parent-skill files.
- Production skill files live under `outputs/writing-studio-plugin/skills/writing-voice`; execution evidence lives under `work/`.
- Every `SKILL.md` must have only `name` and `description` frontmatter and remain below 500 lines.

## Required files

Create:

- `outputs/writing-studio-plugin/skills/writing-voice/SKILL.md`
- `outputs/writing-studio-plugin/skills/writing-voice/agents/openai.yaml`
- `outputs/writing-studio-plugin/skills/writing-voice/references/`
- `outputs/writing-studio-plugin/skills/writing-voice/assets/`
- `outputs/writing-studio-plugin/skills/writing-voice/scripts/`

## Required procedure

1. Read the current official `skill-creator` instructions and its `references/openai_yaml.md` before acting.
2. Initialize with the official script:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py writing-voice --path outputs/writing-studio-plugin/skills --resources references,scripts,assets --interface display_name="Writing Voice" --interface short_description="Model and preserve an authorized personal voice" --interface default_prompt="Use $writing-voice to analyze my authorized samples and build a validated voice profile."
```

Protect the literal `$writing-voice` from PowerShell interpolation.

3. Make `agents/openai.yaml` exactly compatible with:

```yaml
interface:
  display_name: "Writing Voice"
  short_description: "Model and preserve an authorized personal voice"
  default_prompt: "Use $writing-voice to analyze my authorized samples and build a validated voice profile."
policy:
  allow_implicit_invocation: false
```

4. Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
```

5. Remove any example placeholders introduced by scaffolding. Do not add final references, scripts, or assets yet; empty required resource directories are acceptable at this task boundary.
6. Create `work/checkpoints/12-voice-scaffold.md` with the initializer command, exact validation output, the file/directory inventory, and confirmation that parent files were not changed.

## Verification

Verify:

- official validator exits 0;
- exact skill folder/name is `writing-voice`;
- `agents/openai.yaml` has only the shown interface/policy shape and the literal `$writing-voice` prompt;
- explicit invocation is false;
- no placeholder/example files remain;
- no parent file changed.

## Report contract

Write the full implementation report to:

`work/sdd/00-writing-studio-plan-index/phase-03-task-01-report.md`

Include files created, commands run, exact output/exit codes, self-review, and concerns. Return only:

- `Status: DONE|DONE_WITH_CONCERNS|NEEDS_CONTEXT|BLOCKED`
- `Commits: N/A`
- one-line verification summary
- concerns
- report path
