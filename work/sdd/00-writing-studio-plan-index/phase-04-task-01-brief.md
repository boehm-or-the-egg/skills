# Phase 4 Task 1 — manuscript-diagnostics scaffold

Implement only Task 1 of `outputs/implementation-plans/04-manuscript-diagnostics.md` after Phase 3 is review-clean.

## Scope

Create only:

- `outputs/writing-studio-plugin/skills/manuscript-diagnostics/SKILL.md`
- `outputs/writing-studio-plugin/skills/manuscript-diagnostics/agents/openai.yaml`
- `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/` directory
- `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/` directory
- `work/checkpoints/18-diagnostics-scaffold.md`
- `work/sdd/00-writing-studio-plan-index/phase-04-task-01-report.md`

Do not edit parent/voice skills, plugin metadata, plans, baselines, marketplaces, or any other checkpoint/report. Do not install, commit, or dispatch agents.

## Required initialization

Run the approved initializer exactly:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py manuscript-diagnostics --path outputs/writing-studio-plugin/skills --resources references,assets --interface display_name="Manuscript Diagnostics" --interface short_description="Find manuscript problems before prescribing fixes" --interface default_prompt="Use $manuscript-diagnostics to diagnose what is not working in this draft without rewriting it."
```

If PowerShell expands `$manuscript-diagnostics`, use an argument form that preserves the literal value while keeping all other parameters identical. Do not hand-create an alternative scaffold unless the official initializer fails; record any such failure before the fallback.

`agents/openai.yaml` must be exactly:

```yaml
interface:
  display_name: "Manuscript Diagnostics"
  short_description: "Find manuscript problems before prescribing fixes"
  default_prompt: "Use $manuscript-diagnostics to diagnose what is not working in this draft without rewriting it."
```

All strings are quoted. Do not add `policy.allow_implicit_invocation: false`; this specialist intentionally retains normal implicit invocation.

For the generated scaffold `SKILL.md`:

- keep only `name` and `description` frontmatter keys;
- name must be `manuscript-diagnostics`;
- keep it validator-clean and under 500 lines;
- do not implement Task 2 routing prose early;
- remove only clearly irrelevant generated example resources if the initializer creates them outside the allowed directories/files.

## Validation

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/manuscript-diagnostics
```

Also verify:

- exact YAML bytes/keys and literal `$manuscript-diagnostics`;
- no policy block and therefore no explicit-only setting;
- exact two-key `SKILL.md` frontmatter and line count under 500;
- `references/` and `assets/` exist and contain no invented production resources;
- no admired-work title, raw evaluation text, third-party quotation, or copied voice profile appears;
- all preexisting output/evidence hashes are unchanged.

## Evidence

Checkpoint 18 must include command outputs, exact file/directory inventory, hashes, structural checks, and preservation result. The Task 1 report must state files changed, initializer/validation results, self-review, and concerns.

Return status, exact files created, hashes, validator output, checkpoint/report paths, and concerns.
