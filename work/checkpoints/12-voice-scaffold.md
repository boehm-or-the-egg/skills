# Writing Voice scaffold checkpoint

## Initializer command

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py writing-voice --path outputs/writing-studio-plugin/skills --resources references,scripts,assets --interface display_name="Writing Voice" --interface short_description="Model and preserve an authorized personal voice" --interface 'default_prompt=Use $writing-voice to analyze my authorized samples and build a validated voice profile.'
```

## Validation

```text
Command: python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
Exit code: 0
Output:
Skill is valid!
```

## Inventory

```text
DIR  agents
DIR  assets
DIR  references
DIR  scripts
FILE SKILL.md
FILE agents\openai.yaml
```

The required resource directories are intentionally empty. No placeholder or example text remains. No parent-skill files were changed.
