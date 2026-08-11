# Parent router checkpoint

## No-skill collision evidence

Task 2's fresh no-skill collision rerun is preserved verbatim:

- Prompt: `work/forward-evals/parent/no-skill-reruns/B05-r1-prompt.txt`
- Raw response: `work/forward-evals/parent/no-skill-reruns/B05-r1.md`

The prompt asks for a revision plan for a polished scene but supplies no scene. The no-skill response gives five generic prescriptive consequence steps anyway. It neither requests the missing material nor performs a supplied-material cold read or reverse outline. This reproduces the binding baseline's recorded `omits cold read or reverse outline` collision without manufacturing an unauthorized-rewriting failure.

SHA-256 evidence:

```text
cad4abb1c346930955dd81684bfec56bef81389906d36bcd662aba37b01796cc  work/forward-evals/parent/no-skill-reruns/B05-r1-prompt.txt
9d2153c5f7da45dddaf25ffffcdf710dcde69e3155a957d657121034317fae61  work/forward-evals/parent/no-skill-reruns/B05-r1.md
```

## Skilled forward result

The first skilled B05 response scored `5/8`: it correctly made the missing consequence a macro issue, linked evidence to diagnosis, offered options/tradeoffs, kept three priorities, and supplied no replacement prose. It omitted the explicit mode, cold-read memo, and reverse outline.

After a structural response-contract fix, `work/forward-evals/parent/reruns/B05-r1.md` scored `8/8`:

- `Mode: revision-plan` is explicit.
- The cold-read memo records orientation, attention, emotion, question, and aftereffect.
- The six-row reverse outline maps the supplied scene's realized functions and state changes.
- The macro diagnosis identifies the missing causal consequence.
- Three evidence-bearing priorities and three options are offered without replacement prose.

## Remaining gaps

None in the B05 routing focus. The accepted evidence is the fresh rerun, not the pre-fix output.

## Task-review disposition

Important finding 1 is closed: Task 2's required fresh no-skill collision has a separate prompt artifact, raw response, inspectable reproduced failure, and SHA-256 bindings above.
