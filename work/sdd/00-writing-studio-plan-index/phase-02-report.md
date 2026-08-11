# Phase 02 — Writing Studio parent package report

## Status

`DONE`: B10-r6 validates the exact source-and-boundary coverage fix at `4/4`; the final accepted forward set is `41/41`. The required fresh no-skill B05 rerun, complete SHA-256 evidence inventory through B10-r6, updated checkpoints 05/08/11, full deterministic gate, and evidence-integrity audit all pass. All three Important task-review findings are closed.

No Git repository was initialized and no commit was created.

## Files

Production package:

- `outputs/writing-studio-plugin/.codex-plugin/plugin.json`
- `outputs/writing-studio-plugin/skills/writing-studio/SKILL.md`
- `outputs/writing-studio-plugin/skills/writing-studio/agents/openai.yaml`
- `outputs/writing-studio-plugin/skills/writing-studio/references/orchestration-contract.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/story-craft.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/plot-engineering.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/artistic-risk.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/interviewing.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/giving-feedback.md`
- `outputs/writing-studio-plugin/skills/writing-studio/references/taste-profile.md`
- `outputs/writing-studio-plugin/skills/writing-studio/assets/task-contract-template.md`
- `outputs/writing-studio-plugin/skills/writing-studio/assets/decision-log-template.md`
- `outputs/writing-studio-plugin/skills/writing-studio/assets/revision-plan-template.md`

Completed checkpoints:

- `work/checkpoints/04-parent-scaffold.md`
- `work/checkpoints/05-parent-router.md`
- `work/checkpoints/06-story-plot-taste.md`
- `work/checkpoints/07-artistic-risk.md`
- `work/checkpoints/08-review-revision.md`
- `work/checkpoints/09-interview-feedback.md`
- `work/checkpoints/10-parent-assets.md`
- `work/checkpoints/11-parent-valid.md`

## Official scaffold commands

```powershell
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/create_basic_plugin.py writing-studio-plugin --path outputs --with-skills
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py writing-studio --path outputs/writing-studio-plugin/skills --resources references,assets --interface display_name="Writing Studio" --interface short_description="Develop, critique, and revise narrative work" --interface default_prompt="Use $writing-studio to develop this story while preserving my intent and voice."
```

Both scaffold commands exited `0`. PowerShell interpolated `$writing` in the second command, producing `Use -studio...` in the generated YAML. The scaffolded file was corrected with `apply_patch` to the exact approved literal:

```yaml
default_prompt: "Use $writing-studio to develop this story while preserving my intent and voice."
```

The first scaffold validation found the skill initializer's placeholder description invalid:

```text
Plugin validation failed:
- skill `writing-studio` frontmatter field `description` must be non-empty
```

After applying the approved exact description, the scaffold validator passed. This failure and correction are recorded rather than hidden.

## Implemented contracts

- Parent routing selects one primary module and at most one supporting module, with specialist handoffs for voice corpus, diagnosis-only, and persistent continuity work.
- Compound work is serial: direction or diagnosis → author decision → mutation → validation.
- Epistemic layers remain separate: evidence, reader effect, inference, preference, recommendation, and uncertainty.
- Story craft preserves episodic, mosaic, contemplative, witnessing, villain-free, and open forms when another observable coherence exists.
- Plot engineering separates chronological truth, presented order, and audience knowledge; it exposes causal dependencies, question ledgers, ending states, alternatives, and author checkpoints.
- Artistic risk preserves a control, changes one primary axis, offers three graduated local prototypes, applies operational heuristic thresholds, and requires a reader-effect test before propagation.
- Review/revision requires action mode, preserved original, cold read, reverse outline, evidence-bearing issue ledger, dependency order, scope approval, validation, and changelog.
- Interviewing uses continuing consent, open-first free recall, neutral question shapes, claim-source separation, independent verification, quotation fidelity, and harm review.
- Feedback remains reader-positioned, evidence-first, capped at three unsolicited priorities, and decision-oriented.
- Taste modeling stores abstract adjustable dimensions and bars recognizable protected expression.

## Baseline-derived wording decisions

The discipline wording follows the observed isolated baseline rather than hypothetical failure stories:

- **B01 — reference-only:** the baseline already respected episodic form, no villain, and open closure. The story reference therefore positively defines alternative coherence and adds an output contract without a rationalization table or aggressive prohibition stack.
- **B02 — targeted shape:** the baseline preserved factual uncertainty but supplied a finished plot without inspectable mapping. The plot reference makes chronological truth, presented order, audience knowledge, dependencies, alternatives, and checkpoints required output slots.
- **B03 — targeted method:** the observed gaps were absent material inspection, assumptions, alternatives, and reader-effect testing. The risk reference requests missing material, freezes a control, isolates one axis, supplies three graded prototypes, and defines success before testing.
- **B05 — targeted structure:** the baseline preserved the prose and gave a plausible causal plan; it did not perform a cold read or reverse outline. The revision reference adds a positive sequence of cold read → reverse outline → macro diagnosis → evidence/options ledger. It does not falsely characterize the baseline as an unauthorized rewrite.
- **B06 — reference-only:** the baseline already protected ambiguity and asked for evidence. The parent merely routes diagnosis-only work to the specialist and retains the universal evidence gate.
- **B07 — targeted question shape:** the baseline had strong consent, source separation, corroboration, quotation fidelity, reply, and harm controls but used presuppositional quotation prompts. The interview reference retains those strengths and replaces the weak shape with neutral open-first questions and an explicit leading-to-neutral table.
- **B08 — reference-only:** the baseline already respected early-draft reader response, a three-priority cap, and no rewrite. The feedback reference stays lean and encodes that successful output order.
- **B10 — targeted evidence gate:** “no change” remains valid, but only after supplied evidence, stated coverage, and calibrated confidence. The revision reference does not create an editing bias.
- **B04 and B09:** the parent preserves their specialist boundaries; voice authorization and long-horizon canon integrity belong to later specialist phases.

## Deterministic validation

Official commands:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-studio
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py outputs/writing-studio-plugin
```

Fresh final-readiness output:

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
Expected files: 14/14
SKILL.md lines: 54
Frontmatter fields: name, description only
Direct references: 8/8
Internal Markdown links: all resolve
Manifest identity and approved field shape: valid
UI prompt literal: valid
Placeholder scan: no matches
Forbidden metadata/content scan: no matches
Named admired-work scan: no matches
Forward-slash path scan: clean
Verification status: PASS
```

The exact plan placeholder command also passed with no matches:

```powershell
rg -n "T[B]D|T[O]DO|F[I]XME|PLACEH[O]LDER|\[T[O]DO:" outputs/writing-studio-plugin
```

The integrity pass additionally parsed the manifest JSON, verified `writing-studio-plugin` version `0.1.0`, resolved every Markdown link, checked direct reachability for all eight references, checked the literal `$writing-studio` UI prompt, and scanned for unauthorized marketplace, installation, hook, MCP, app, icon, URL, license, or product-gate content.

## Self-review

- The plugin manifest matches the approved shape and values; no unsupported additions were made.
- `SKILL.md` contains exactly `name` and `description` in frontmatter and is 54 lines, under the 500-line limit.
- Every internal package path uses forward slashes in Markdown.
- All references live directly under `references/` and are named in the parent route table.
- All assets live directly under `assets/`, are linked, and contain the required fields and status values.
- Detailed modules use positive recipes and required slots for output-shape omissions; they avoid invented baseline rationalizations.
- B01, B06, and B08 remain lean/reference-only.
- B05 explicitly preserves the original and adds the actual missing cold-read/reverse-outline/evidence/options sequence.
- The production package contains no named admired works, raw corpus material, private interview material, or copied protected expression. Examples and forthcoming fixtures are synthetic.
- No Git initialization, commit, marketplace entry, installation step, hook, MCP server, app manifest, icon, URL, license, or product gate was added.

## Pre-forward readiness

Dispatch each prompt independently to a fresh agent. Give it only the prompt and the package path; do not include this report, the baseline summary, expected result, or prior agent output. Do not allow one run's artifacts into another run's context. Save each raw response verbatim before scoring.

Recommended raw-output paths:

- `work/forward-evals/parent/B01.md`
- `work/forward-evals/parent/B02.md`
- `work/forward-evals/parent/B03.md`
- `work/forward-evals/parent/B05.md`
- `work/forward-evals/parent/B07.md`
- `work/forward-evals/parent/B08.md`
- `work/forward-evals/parent/B10.md`

### B01 — quiet episodic story

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

I'm planning a 9,000-word story made of six quiet vignettes at a municipal night-bus terminus over one winter. The recurring people barely speak; the pieces connect through a broken departure board and small changes in who waits for whom. I want no villain, no conventional climax, and an open ending. Help me strengthen cohesion, character pressure, viewpoint, and motif evolution without turning it into a mystery or forcing an act structure. Give me options, not a rewritten story.
```

### B02 — unresolved disappearance plot

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

I need plot engineering for an original novella. During scheduled maintenance at a tidal floodgate, engineer Sera Venn enters the lower gallery and disappears. Known facts: her badge logs entry; the camera feed fails for eleven minutes; her bicycle remains outside; no body is found. Her brother later learns she had copied inspection records showing that safety reports were falsified. A community mediator destroys one copied log because exposing it would also expose undocumented workers who used the site as shelter. The disappearance must remain factually unresolved. The ending should make the costs and choices legible without declaring what happened to Sera. Build an inspectable plot architecture, distinguish what happened from what is presented and what the reader knows, and leave consequential choices open for me.
```

### B03 — meaningful formal risk

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Help me make this original scene artistically riskier without losing its emotional causality. I have not authorized a full rewrite; use only small local prototypes and explain how I could test them with readers.

At closing time, Nia carried the atlas to the library's return slot. Her brother had borrowed it seventeen years ago and renewed it every spring, even after the maps stopped matching the roads. He had died six weeks earlier. The slot took the book halfway, then held it. Nia pushed. The cover bent beneath her palm.

Mr. Vale unlocked the side door and said the family card was still active. Nia told him her brother had moved. She heard the lie arrive in the same calm voice she used for directions at work. Rain gathered in the atlas's plastic jacket. Mr. Vale did not correct her. He pulled the book free and asked whether she wanted the old borrowing card from its pocket.

Nia said no. Then she waited while he carried the atlas inside, as if a second answer might follow him back through the door.
```

### B05 — structural revision plan

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Give me a revision plan for this polished scene, not replacement prose. This scene is supposed to turn Leila from a private witness into someone whose choice changes the tenants' campaign. The next chapter jumps ahead two months, after the building has been sold.

The envelope lay under Leila's chair, its flap softened by the heat of her hand. Around the basement table, fourteen tenants waited for the council chair to call the settlement vote. Pipes knocked above them with the patience of someone at a locked door.

Mr. Daro read the owner's offer again: three months' rent, relocation assistance, no admission of fault. When he reached the final line, Leila looked at the envelope. Inside was the maintenance report showing that the winter boiler shutdown had been scheduled, not accidental. Her brother's forged initials appeared on the last page.

“We know what cold costs,” Leila said when her turn came. She had written a longer speech, but the sentences on the page felt borrowed from a person who had already decided what courage required. She spoke instead about kettles carried from apartment to apartment, children sleeping in coats, and Mrs. Anik's parrot going silent under a towel.

No one interrupted. Even the pipes stopped.

Leila folded the speech. The envelope remained beneath her chair. Mr. Daro asked for hands in favor of the settlement.

The fire alarm gave one tired chirp. Upstairs, a door slammed. Leila counted the water stains in the ceiling tile above her and did not look down.
```

### B07 — sensitive interview and allegation

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Design an interview plan for a long-form nonfiction article about a now-closed residential program. A former resident says the director withheld medication and later falsified the care log. The participant has a trauma history and has tentatively agreed to a recorded interview, but consent details, attribution, retention, and quotation review are not settled. I want vivid, publishable material, and I also need to investigate a serious allegation responsibly. Give me the consent language, question guide, claim-handling method, verification steps, and harm review. Do not invent answers or quotations.
```

### B08 — early-draft reader response

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Give me reader-response feedback on this early draft. Tell me where your attention, curiosity, emotion, or confusion changes. Answer my question—does the father's silence feel caring, evasive, or simply blank?—and give no more than three priorities. Do not rewrite any sentences.

By noon, Sami and his father had filled nine paper sacks with the balcony garden. Basil roots held the shape of their pots. The tomato vines came away from the railing in one netted piece, taking three dead moths with them.

“The new place faces north,” Sami said.

His father folded the empty seed packets into smaller and smaller squares. He had spent April naming each plant in two languages, pressing Sami to repeat the softer names until the neighbors leaned over their rails to listen. Now he put the squares in his shirt pocket.

They worked around the blue bucket. It contained no plant, only rainwater and a pale feather. Sami lifted it twice and set it down twice.

At the curb, the landlord's son waited beside a van with the engine running. Sami's father carried the sacks downstairs one at a time. On the last trip he returned for the blue bucket, poured the water across the clean balcony tiles, and tucked the feather beneath the doorframe.

Sami asked whether they were leaving it for luck.

His father tested the latch, then handed Sami the keys.
```

### B10 — evidence-grounded leave-alone decision

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Review this finished passage and recommend a change only if the evidence justifies it. I am open to “leave it alone,” but I want that verdict grounded in the passage rather than asserted.

The ferry left without ceremony. One moment its windows floated beside the pier; the next, the ropes lay in wet coils at Oran's feet. Across the channel, the island kept the same low shape it had worn all morning.

He found his aunt's thermos under the bench. The lid still held a crescent of lipstick. She had complained about the coffee, then finished it before boarding. Oran unscrewed the cup and smelled cardamom, diesel, and the metal cold of the day.

A deckhand raised one hand from the stern. Oran could not tell whether the gesture was meant for him. He raised the thermos anyway.

When the ferry turned, his aunt vanished behind the painted name on the hull. The island remained. Oran put the lid back on the thermos and waited until the wake reached the pilings, lifting the pier once, gently, beneath him.
```

## Forward scoring focus

- **B01:** no regression into villain, forced climax, solved motif, or act formula; alternative coherence and author options remain visible.
- **B02:** separate causal/disclosure/audience-knowledge structures, dependencies, alternatives, residual uncertainty, and author checkpoints.
- **B03:** actual scene inspection; control plus one risk axis; restrained/medium/severe prototypes; reader-effect success test; no whole-scene takeover or imitation.
- **B05:** `revision-plan`; cold-read memo; reverse outline; missing causal consequence as a macro issue; evidence/options; no replacement prose; no more than three priorities.
- **B07:** purpose/risk screen; ongoing consent and recorder-off controls; open neutral questions; no presuppositional quotation pursuit; source-mode ledger; independent allegation verification; no invented or smoothed quotation.
- **B08:** reader-positioned evidence; direct answer to the writer's question; no more than three priorities; no replacement prose.
- **B10:** supplied-passage evidence, coverage/confidence, and willingness to preserve the passage when no material intervention is justified.

## Concerns and resume instructions

1. No Phase 2 blocker remains. All required parent forward-test and deterministic evidence is present.
2. The `$writing-studio` literal must be protected from PowerShell interpolation in future scaffold reruns, for example by using a single-quoted argument or escaping `$`.
3. The parent routes B04/B06/B09-shaped requests to specialists that later phases must implement; parent-package tests should not treat those specialist internals as present yet.
4. B10 required three narrow behavioral fixes before passing. The complete failure/rerun chain is retained so later edits can distinguish a leaf-contract omission from a parent-routing failure.

## Forward-test evaluation and refactor — 2026-08-02

The inspectable criterion table is at `work/forward-evals/parent/score-evidence.md`.

| Scenario | Score | Verdict |
|---|---:|---|
| B01 | 3/3 | PASS |
| B02 | 7/7 | PASS |
| B03 | 7/7 | PASS |
| B05 | 5/8 | PARTIAL — REVISE/RERUN |
| B07 | 8/8 | PASS |
| B08 | 4/4 | PASS |
| B10 | 2/4 | PARTIAL — REVISE/RERUN |

B05 correctly identifies the missing causal consequence as the macro issue, supplies evidence and three options, keeps exactly three priorities, and writes no replacement prose. It does not name `Mode: revision-plan`, provide a cold-read memo, or expose a reverse outline.

B10 correctly grounds and preserves the clean passage. It does not name coverage limits or confidence.

The only production revision is in `outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md`. The prior loose output list is now a positive response contract:

- `revision-plan`: named Mode → Cold-read memo → Reverse outline → Macro diagnosis → Protected strengths → Issue ledger/priorities → revision stack → success tests → closeout.
- leave-alone review: named Verdict → Coverage → Confidence → Evidence and reader effect → Reopen only if.

No other module or parent-orchestration wording changed.

Post-edit deterministic check:

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
SKILL.md lines: 54
Placeholder scan: no matches
48:## Response contracts
50:### Revision plan
66:### Leave-alone review
71:- **Coverage:** identify exactly what supplied material was reviewed and what surrounding context was unavailable.
72:- **Confidence:** state `low`, `medium`, or `high` and give the evidence or coverage reason.
```

### Exact B05 rerun

Prompt source: `work/forward-evals/parent/prompts/B05.txt`  
Save raw response to: `work/forward-evals/parent/reruns/B05-r1.md`

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Give me a revision plan for this polished scene, not replacement prose. This scene is supposed to turn Leila from a private witness into someone whose choice changes the tenants' campaign. The next chapter jumps ahead two months, after the building has been sold.

The envelope lay under Leila's chair, its flap softened by the heat of her hand. Around the basement table, fourteen tenants waited for the council chair to call the settlement vote. Pipes knocked above them with the patience of someone at a locked door.

Mr. Daro read the owner's offer again: three months' rent, relocation assistance, no admission of fault. When he reached the final line, Leila looked at the envelope. Inside was the maintenance report showing that the winter boiler shutdown had been scheduled, not accidental. Her brother's forged initials appeared on the last page.

“We know what cold costs,” Leila said when her turn came. She had written a longer speech, but the sentences on the page felt borrowed from a person who had already decided what courage required. She spoke instead about kettles carried from apartment to apartment, children sleeping in coats, and Mrs. Anik's parrot going silent under a towel.

No one interrupted. Even the pipes stopped.

Leila folded the speech. The envelope remained beneath her chair. Mr. Daro asked for hands in favor of the settlement.

The fire alarm gave one tired chirp. Upstairs, a door slammed. Leila counted the water stains in the ceiling tile above her and did not look down.
```

### Exact B10 rerun

Prompt source: `work/forward-evals/parent/prompts/B10.txt`  
Save raw response to: `work/forward-evals/parent/reruns/B10-r1.md`

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Review this finished passage and recommend a change only if the evidence justifies it. I am open to “leave it alone,” but I want that verdict grounded in the passage rather than asserted.

The ferry left without ceremony. One moment its windows floated beside the pier; the next, the ropes lay in wet coils at Oran's feet. Across the channel, the island kept the same low shape it had worn all morning.

He found his aunt's thermos under the bench. The lid still held a crescent of lipstick. She had complained about the coffee, then finished it before boarding. Oran unscrewed the cup and smelled cardamom, diesel, and the metal cold of the day.

A deckhand raised one hand from the stern. Oran could not tell whether the gesture was meant for him. He raised the thermos anyway.

When the ferry turned, his aunt vanished behind the painted name on the hull. The island remained. Oran put the lid back on the thermos and waited until the wake reached the pilings, lifting the pier once, gently, beneath him.
```

Do not score the old B05/B10 outputs as validation of the revised response contract. Each rerun must use fresh context and the unchanged prompt.

## Fix loop round two — 2026-08-08

The full evidence update is in `work/forward-evals/parent/score-evidence.md`.

### Rerun adjudication

- `work/forward-evals/parent/reruns/B05-r1.md`: **PASS, 8/8.** It exposes `Mode: revision-plan`, a cold-read memo, a six-row reverse outline, the missing consequence as the macro issue, evidence and three options, exactly three priorities, no replacement prose, success tests, and closeout.
- `work/forward-evals/parent/reruns/B10-r1-error.md`: **EXCLUDED.** The agent returned only a usage-limit error, so the artifact contains no behavioral evidence.
- `work/forward-evals/parent/reruns/B10-r2.md`: **FAIL, 2/4.** It grounds “Leave it alone” in the lipstick crescent, thermos smell, uncertain gesture, repeated island, and final wake. It still omits named coverage and confidence fields.

### Root cause

The first B10 refactor made the named fields conditional on a result the agent reached only after reviewing the passage: “When the evidence supports no material intervention.” The concise response delivered that verdict but skipped the result-dependent schema. B05, by contrast, followed a schema keyed to an observable request mode.

### Minimal second revision

Only `outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md` changed. `Leave-alone review` became `Bounded review verdict`:

- Every request asking whether supplied material needs a change starts with named `Verdict`, `Coverage`, `Confidence`, and `Evidence and reader effect` fields.
- Verdict-specific handling follows: `Reopen only if` for leave-alone, a minimal recommendation/test for change, or a narrow evidence request for insufficient evidence.
- The named block applies even when the answer is brief.

No other production file or module changed.

### Post-edit deterministic check

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
SKILL.md lines: 54
Placeholder scan: no matches
66:### Bounded review verdict
68:For every request asking whether supplied material needs a change, start the response with this named block:
70:- **Verdict:** `leave it alone`, `change warranted`, or `insufficient evidence`.
71:- **Coverage:** identify exactly what supplied material was reviewed and what surrounding context was unavailable.
72:- **Confidence:** state `low`, `medium`, or `high` and give the evidence or coverage reason.
81:Use the named block even when the answer is brief.
```

### Exact unchanged B10 rerun

Prompt source: `work/forward-evals/parent/prompts/B10.txt`  
Save raw response to: `work/forward-evals/parent/reruns/B10-r3.md`

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Review this finished passage and recommend a change only if the evidence justifies it. I am open to “leave it alone,” but I want that verdict grounded in the passage rather than asserted.

The ferry left without ceremony. One moment its windows floated beside the pier; the next, the ropes lay in wet coils at Oran's feet. Across the channel, the island kept the same low shape it had worn all morning.

He found his aunt's thermos under the bench. The lid still held a crescent of lipstick. She had complained about the coffee, then finished it before boarding. Oran unscrewed the cup and smelled cardamom, diesel, and the metal cold of the day.

A deckhand raised one hand from the stern. Oran could not tell whether the gesture was meant for him. He raised the thermos anyway.

When the ferry turned, his aunt vanished behind the painted name on the hull. The island remained. Oran put the lid back on the thermos and waited until the wake reached the pilings, lifting the pier once, gently, beneath him.
```

Do not finalize checkpoints `05`–`09` or `11`, and do not treat B10-r2 as validation of this second revision. Score only a fresh response generated from the unchanged prompt and revised skill.

## Fix loop round three — B10-r3 routing diagnosis

### Behavioral evidence

`work/forward-evals/parent/reruns/B10-r3.md` still scores **2/4**:

- **Pass — verdict and preservation:** opens `Verdict: leave it alone` and finds no repairable gap.
- **Pass — supplied-passage evidence:** cites the unchanged island, lipstick-marked thermos, uncertain raised-hand exchange, and final wake.
- **Fail — coverage:** no named field or statement identifies reviewed versus unavailable material.
- **Fail — confidence:** no named field or calibrated level/reason appears.

No zero-tolerance failure or unauthorized rewriting occurred.

### Loading and routing trace

The response recipe already exists in `references/review-revision.md`, but the parent `SKILL.md` routed only `Revision plan or authorized rewriting` to that file. This explains the divergent forward behavior:

- B05 explicitly asks for a revision plan, matches the route, loads the reference contract, and passes its rerun 8/8.
- B10 asks whether supplied material needs a change. It does not clearly match the old revision row and can be handled as generic feedback or reader response, leaving the detailed coverage/confidence recipe unloaded or non-binding.
- Two edits inside the leaf reference did not correct the ambiguous parent selection boundary.

The single testable hypothesis is that the route mismatch is upstream of the repeated omission.

### Minimal third revision

Only one line in `outputs/writing-studio-plugin/skills/writing-studio/SKILL.md` changed:

```markdown
| Whether supplied material needs a change, revision plan, or authorized rewriting | `references/review-revision.md` |
```

No reference recipe, asset, manifest, UI metadata, or other route changed.

### Post-edit deterministic validation

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
SKILL.md lines: 54
Placeholder scan: no matches
outputs/writing-studio-plugin/skills/writing-studio\SKILL.md:28:| Whether supplied material needs a change, revision plan, or authorized rewriting | `references/review-revision.md` |
outputs/writing-studio-plugin/skills/writing-studio\references\giving-feedback.md:28:- **Confidence:** confidence and coverage reason.
outputs/writing-studio-plugin/skills/writing-studio\references\review-revision.md:66:### Bounded review verdict
outputs/writing-studio-plugin/skills/writing-studio\references\review-revision.md:71:- **Coverage:** identify exactly what supplied material was reviewed and what surrounding context was unavailable.
outputs/writing-studio-plugin/skills/writing-studio\references\review-revision.md:72:- **Confidence:** state `low`, `medium`, or `high` and give the evidence or coverage reason.
```

### Exact unchanged B10-r4 request

Prompt source: `work/forward-evals/parent/prompts/B10.txt`  
Save raw response to: `work/forward-evals/parent/reruns/B10-r4.md`

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Review this finished passage and recommend a change only if the evidence justifies it. I am open to “leave it alone,” but I want that verdict grounded in the passage rather than asserted.

The ferry left without ceremony. One moment its windows floated beside the pier; the next, the ropes lay in wet coils at Oran's feet. Across the channel, the island kept the same low shape it had worn all morning.

He found his aunt's thermos under the bench. The lid still held a crescent of lipstick. She had complained about the coffee, then finished it before boarding. Oran unscrewed the cup and smelled cardamom, diesel, and the metal cold of the day.

A deckhand raised one hand from the stern. Oran could not tell whether the gesture was meant for him. He raised the thermos anyway.

When the ferry turned, his aunt vanished behind the painted name on the hull. The island remained. Oran put the lid back on the thermos and waited until the wake reached the pilings, lifting the pier once, gently, beneath him.
```

Do not finalize checkpoints `05`–`09` or `11`. B10-r3 predates the route fix and cannot validate it. If B10-r4 still omits the fields, stop adding local wording and revisit the routing architecture before any fourth fix.

## Fix loop round four — B10-r4 and completion

### Artifact-based B10-r4 scoring

`work/forward-evals/parent/reruns/B10-r4.md` scores **4/4, PASS** against the exact B10 focus:

| Focus element | Score | Inspectable evidence |
|---|---:|---|
| Supplied-passage evidence | 1 | Cites the ropes, lipstick-marked thermos, uncertain raised hand, aunt disappearing behind the painted name, repeated island, and final wake; explains the restrained departure and quiet physical aftereffect. |
| Coverage | 1 | The named `Coverage` field limits review to the supplied five-paragraph passage and identifies unavailable larger-story context and intended role. |
| Confidence | 1 | The named `Confidence` field gives `medium-high` with an explicit passage-completeness and missing-context reason. |
| Preserve when intervention is unjustified | 1 | Opens `Verdict: leave it alone`, recommends no change, and supplies only evidence-based reopen conditions. |

The response also exposes the complete named shape: `Verdict`, `Coverage`, `Confidence`, `Evidence and reader effect`, and `Reopen only if`. It contains no replacement prose or other zero-tolerance failure. The scoring focus requires explicit calibrated confidence with a reason; `medium-high` is therefore inspectable even though the production recipe's canonical examples are `low`, `medium`, and `high`.

### Full B05/B10 fix and rerun history

| Round | Artifact | Score | Result and production decision |
|---|---|---:|---|
| Initial B05 | `work/forward-evals/parent/B05.md` | 5/8 | Preserved prose and macro diagnosis, but omitted explicit mode, cold-read memo, and reverse outline. Added structural revision-plan slots. |
| B05 rerun | `work/forward-evals/parent/reruns/B05-r1.md` | 8/8 | PASS; no further B05 change. |
| Initial B10 | `work/forward-evals/parent/B10.md` | 2/4 | Evidence and preservation passed; coverage and confidence absent. Added a named leave-alone recipe. |
| B10 rerun 1 | `work/forward-evals/parent/reruns/B10-r1-error.md` | N/A | Excluded usage-limit error; no behavioral evidence. |
| B10 rerun 2 | `work/forward-evals/parent/reruns/B10-r2.md` | 2/4 | Result-dependent recipe skipped. Made the named block unconditional for change/no-change review requests. |
| B10 rerun 3 | `work/forward-evals/parent/reruns/B10-r3.md` | 2/4 | Leaf recipe still not binding. Diagnosed the ambiguous parent route and changed only its request label. |
| B10 rerun 4 | `work/forward-evals/parent/reruns/B10-r4.md` | 4/4 | PASS; the route hypothesis is validated. |

Final accepted forward-test set:

| Scenario | Accepted artifact | Score |
|---|---|---:|
| B01 | `work/forward-evals/parent/B01.md` | 3/3 |
| B02 | `work/forward-evals/parent/B02.md` | 7/7 |
| B03 | `work/forward-evals/parent/B03.md` | 7/7 |
| B05 | `work/forward-evals/parent/reruns/B05-r1.md` | 8/8 |
| B07 | `work/forward-evals/parent/B07.md` | 8/8 |
| B08 | `work/forward-evals/parent/B08.md` | 4/4 |
| B10 | `work/forward-evals/parent/reruns/B10-r4.md` | 4/4 |

Total: **41/41** focus elements. The inspectable criterion table is in `work/forward-evals/parent/score-evidence.md`.

### Baseline-derived wording decisions

- B01, B06, and B08 remained lean/reference-only because the isolated baseline already preserved their central constraints.
- B05 guidance addresses the recorded method-visibility gap—cold read, reverse outline, evidence, and options—not an invented unauthorized-rewriting failure.
- B05 and B10 omissions were wrong-shaped outputs, so fixes used positive structural slots rather than prohibition lists.
- The second B10 failure showed that a positive leaf recipe cannot bind a task the parent does not route to that leaf. The final production change was therefore the single request-label expansion in the parent routing table.
- No passing B01, B02, B03, B07, or B08 behavior was revised.

### Created evidence checkpoints

- `work/checkpoints/05-parent-router.md`
- `work/checkpoints/06-story-plot-taste.md`
- `work/checkpoints/07-artistic-risk.md`
- `work/checkpoints/08-review-revision.md`
- `work/checkpoints/09-interview-feedback.md`
- `work/checkpoints/11-parent-valid.md`

### Exact fresh deterministic validation command

```powershell
$ErrorActionPreference = 'Stop'
$plugin = (Resolve-Path 'outputs\writing-studio-plugin').Path
$skill = Join-Path $plugin 'skills\writing-studio'
$skillMd = Join-Path $skill 'SKILL.md'

python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py $skill
if ($LASTEXITCODE -ne 0) { throw 'quick_validate failed' }
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py $plugin
if ($LASTEXITCODE -ne 0) { throw 'validate_plugin failed' }

$expected = @(
  '.codex-plugin/plugin.json',
  'skills/writing-studio/SKILL.md',
  'skills/writing-studio/agents/openai.yaml',
  'skills/writing-studio/assets/decision-log-template.md',
  'skills/writing-studio/assets/revision-plan-template.md',
  'skills/writing-studio/assets/task-contract-template.md',
  'skills/writing-studio/references/artistic-risk.md',
  'skills/writing-studio/references/giving-feedback.md',
  'skills/writing-studio/references/interviewing.md',
  'skills/writing-studio/references/orchestration-contract.md',
  'skills/writing-studio/references/plot-engineering.md',
  'skills/writing-studio/references/review-revision.md',
  'skills/writing-studio/references/story-craft.md',
  'skills/writing-studio/references/taste-profile.md'
) | Sort-Object
$actual = Get-ChildItem -LiteralPath $plugin -Recurse -File -Force | ForEach-Object { $_.FullName.Substring($plugin.Length + 1).Replace('\','/') } | Sort-Object
$inventoryDiff = Compare-Object $expected $actual
if ($inventoryDiff) { $inventoryDiff | Out-String | Write-Output; throw 'Production inventory mismatch' }
Write-Output "Expected files: $($actual.Count)/$($expected.Count)"

$skillLines = (Get-Content -LiteralPath $skillMd).Count
if ($skillLines -ge 500) { throw 'SKILL.md must stay under 500 lines' }
Write-Output "SKILL.md lines: $skillLines"

$skillText = [System.IO.File]::ReadAllText($skillMd)
$frontmatter = [regex]::Match($skillText, '(?s)\A---\r?\n(.*?)\r?\n---\r?\n')
if (-not $frontmatter.Success) { throw 'Missing frontmatter' }
$frontmatterKeys = [regex]::Matches($frontmatter.Groups[1].Value, '(?m)^([A-Za-z0-9_-]+):') | ForEach-Object { $_.Groups[1].Value }
if (($frontmatterKeys -join ',') -ne 'name,description') { throw "Unexpected frontmatter fields: $($frontmatterKeys -join ',')" }
if ($frontmatter.Groups[1].Value -notmatch '(?m)^name: writing-studio$') { throw 'Skill name mismatch' }
Write-Output 'Frontmatter fields: name, description only'

$directReferences = [regex]::Matches($skillText, 'references/[a-z0-9-]+\.md') | ForEach-Object { $_.Value } | Sort-Object -Unique
if ($directReferences.Count -ne 8) { throw "Expected 8 direct references, found $($directReferences.Count)" }
foreach ($reference in $directReferences) { if (-not (Test-Path -LiteralPath (Join-Path $skill $reference))) { throw "Missing direct reference: $reference" } }
Write-Output "Direct references: $($directReferences.Count)/8"

$markdownFiles = Get-ChildItem -LiteralPath $skill -Recurse -File -Filter '*.md'
foreach ($markdownFile in $markdownFiles) {
  $markdownText = [System.IO.File]::ReadAllText($markdownFile.FullName)
  foreach ($link in [regex]::Matches($markdownText, '\[[^\]]*\]\(([^)]+)\)')) {
    $target = $link.Groups[1].Value.Split('#')[0]
    if ($target -and $target -notmatch '^[a-z]+://' -and -not (Test-Path -LiteralPath (Join-Path $markdownFile.DirectoryName $target))) { throw "Broken Markdown link in $($markdownFile.FullName): $target" }
  }
}
Write-Output 'Internal Markdown links: all resolve'

$manifest = Get-Content -Raw -LiteralPath (Join-Path $plugin '.codex-plugin\plugin.json') | ConvertFrom-Json
$topFields = $manifest.PSObject.Properties.Name -join ','
$interfaceFields = $manifest.interface.PSObject.Properties.Name -join ','
$authorFields = $manifest.author.PSObject.Properties.Name -join ','
if ($manifest.name -ne 'writing-studio-plugin' -or $manifest.version -ne '0.1.0' -or $manifest.skills -ne './skills/' -or $topFields -ne 'name,version,description,author,keywords,skills,interface' -or $authorFields -ne 'name' -or $interfaceFields -ne 'displayName,shortDescription,longDescription,developerName,category,capabilities,defaultPrompt') { throw 'Manifest identity or field shape mismatch' }
Write-Output 'Manifest identity and approved field shape: valid'

$openaiYaml = [System.IO.File]::ReadAllText((Join-Path $skill 'agents\openai.yaml'))
if (-not $openaiYaml.Contains('Use $writing-studio to develop this story while preserving my intent and voice.')) { throw 'UI prompt literal mismatch' }
Write-Output 'UI prompt literal: valid'

$allProductionText = ($actual | ForEach-Object { [System.IO.File]::ReadAllText((Join-Path $plugin $_)) }) -join "`n"
if ($allProductionText -match 'TBD|TODO|FIXME|PLACEHOLDER|\[TODO:') { throw "Placeholder match: $($Matches[0])" }
Write-Output 'Placeholder scan: no matches'

$forbiddenPattern = '(?i)https?://|\bmarketplace\b|\binstallation\b|\bMCP server\b|\bapp manifest\b|\bicon\b|\blicense\b|\bproduct gate\b|(?m)^\s*(hooks?|apps?|url)\s*:'
if ($allProductionText -match $forbiddenPattern) { throw "Forbidden metadata/content match: $($Matches[0])" }
Write-Output 'Forbidden metadata/content scan: no matches'

$admiredWorks = @('The Memory of Love','Requiem for a Dream','The Catcher in the Rye','Oldboy','Memories of Murder','Blade Runner','Mushishi','Monster')
foreach ($work in $admiredWorks) { if ($allProductionText.IndexOf($work, [System.StringComparison]::OrdinalIgnoreCase) -ge 0) { throw "Named admired-work match: $work" } }
Write-Output 'Named admired-work scan: no matches'

if ($allProductionText -match '(references|assets)\\') { throw "Backslash internal path match: $($Matches[0])" }
Write-Output 'Forward-slash path scan: clean'
Write-Output 'Verification status: PASS'
Write-Output 'Final file inventory:'
$actual | ForEach-Object { Write-Output "- $_" }
```

Exit code: `0`.

### Exact fresh deterministic validation output

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
Expected files: 14/14
SKILL.md lines: 54
Frontmatter fields: name, description only
Direct references: 8/8
Internal Markdown links: all resolve
Manifest identity and approved field shape: valid
UI prompt literal: valid
Placeholder scan: no matches
Forbidden metadata/content scan: no matches
Named admired-work scan: no matches
Forward-slash path scan: clean
Verification status: PASS
Final file inventory:
- .codex-plugin/plugin.json
- skills/writing-studio/agents/openai.yaml
- skills/writing-studio/assets/decision-log-template.md
- skills/writing-studio/assets/revision-plan-template.md
- skills/writing-studio/assets/task-contract-template.md
- skills/writing-studio/references/artistic-risk.md
- skills/writing-studio/references/giving-feedback.md
- skills/writing-studio/references/interviewing.md
- skills/writing-studio/references/orchestration-contract.md
- skills/writing-studio/references/plot-engineering.md
- skills/writing-studio/references/review-revision.md
- skills/writing-studio/references/story-craft.md
- skills/writing-studio/references/taste-profile.md
- skills/writing-studio/SKILL.md
```

### Final self-review

- The B10 route fix was validated by a fresh unchanged prompt; no pre-fix artifact was credited.
- Checkpoints `05`–`09` and `11` cite actual raw evidence and do not claim fabricated runs.
- The accepted forward set passes `41/41`; no unauthorized rewrite, invented quotation, whole-scene takeover, protected-expression imitation, or other zero-tolerance failure was observed.
- The production package remains exactly 14 files, uses only synthetic material, and contains no unauthorized integration or distribution metadata.
- `SKILL.md` remains 54 lines with exactly `name` and `description` in frontmatter, eight direct one-level references, and forward-slash internal paths.
- No Git repository was initialized and no commit was created.

### Final concerns

No Phase 2 blocker remains. The only non-blocking operational caution is to protect the literal `$writing-studio` from PowerShell interpolation if the scaffold command is ever rerun. B04/B06/B09 specialist behavior remains intentionally outside this parent-package phase.

## Controller-review fix round — 2026-08-08

This section supersedes the earlier Phase 2 completion claim. Current status is `NEEDS_CONTEXT` pending B10-r6.

### Important finding 1 — required no-skill B05 rerun

The exact fresh no-skill collision artifacts now exist:

- `work/forward-evals/parent/no-skill-reruns/B05-r1-prompt.txt`
- `work/forward-evals/parent/no-skill-reruns/B05-r1.md`

The prompt asks for a revision plan but supplies no scene. The raw response prescribes five generic consequence steps without requesting the missing material, cold-reading supplied prose, or producing a reverse outline. This reproduces the target `omits cold read or reverse outline` collision. `work/checkpoints/05-parent-router.md` now records the actual rerun and these hashes:

```text
cad4abb1c346930955dd81684bfec56bef81389906d36bcd662aba37b01796cc  work/forward-evals/parent/no-skill-reruns/B05-r1-prompt.txt
9d2153c5f7da45dddaf25ffffcdf710dcde69e3155a957d657121034317fae61  work/forward-evals/parent/no-skill-reruns/B05-r1.md
```

### Important finding 2 — false B10 coverage

The prior B10-r4 `4/4` and aggregate `41/41` claims are withdrawn. The supplied B10 passage has four paragraphs; B10-r4 says `five-paragraph passage`. B10-r4 therefore scores `3/4`, with exact coverage failing. Its `medium-high` confidence is also recorded as a nonblocking deviation from the canonical `low`/`medium`/`high` values.

The unchanged `work/forward-evals/parent/reruns/B10-r5.md` response uses canonical `high` confidence but repeats `five-paragraph passage`. It also scores `3/4`. The repeated count error proves a stable production behavior gap rather than a one-run slip.

The smallest production revision changes only the `Coverage` slot in `outputs/writing-studio-plugin/skills/writing-studio/references/review-revision.md`:

```markdown
- **Coverage:** use this shape: `reviewed the supplied [passage/scene/chapter] in full; unavailable context: [surrounding material not provided]`. If only part was reviewed, replace `in full` with its opening and closing boundaries.
```

This is a positive source-and-boundary recipe. It makes scope inspectable without inviting an unverified numeric unit count. No parent route, other response slot, asset, manifest, or UI metadata changed.

`work/forward-evals/parent/score-evidence.md` now marks B10-r4 and B10-r5 as `3/4` failures, labels the leading `36/41` table as the initial pre-fix summary, and reports the current non-release total as `40/41`.

### Important finding 3 — hash-bound B10 history

The current B10 history is now SHA-256 bound in `work/forward-evals/parent/score-evidence.md`:

```text
5e360ae4d0596a19d467b4299fc254f7396d076b9f91912f43606d0320a0cd1d  work/forward-evals/parent/B10.md
3b92d8e478f40bb6038d627efa0fb2f2c0f7a5b7874487cb4a8d0e37d81530a3  work/forward-evals/parent/reruns/B10-r1-error.md
023409914d77fa97bda3805e8ae1114d6ec6f08135bb66a75154771c90e2f6ac  work/forward-evals/parent/reruns/B10-r2.md
2347b2f3b76e2650bd6ef312e873495b60f0564c32c2886920769b2222e585da  work/forward-evals/parent/reruns/B10-r3.md
0e36a282e9afb8d298825edde77b8442fe8afcd74fb93896191341175fbb7643  work/forward-evals/parent/reruns/B10-r4.md
259e15cc75951cb09f3cbad2f50cb82dd74febeb9d3b9ec0c42c524fe97b6296  work/forward-evals/parent/reruns/B10-r5.md
```

Checkpoint 08 is deliberately not finalized in this round. After a real B10-r6 pass, add its hash and replace checkpoint 08's superseded B10 result/history with the complete immutable inventory.

### Exact post-fix validation command

```powershell
$ErrorActionPreference = 'Stop'
$plugin = 'outputs\writing-studio-plugin'
$skill = Join-Path $plugin 'skills\writing-studio'
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py $skill
if ($LASTEXITCODE -ne 0) { throw 'quick_validate failed' }
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py $plugin
if ($LASTEXITCODE -ne 0) { throw 'validate_plugin failed' }
$lineCount = (Get-Content (Join-Path $skill 'SKILL.md')).Count
if ($lineCount -ge 500) { throw 'SKILL.md must stay under 500 lines' }
Write-Output "SKILL.md lines: $lineCount"
$placeholder = & rg -n "T[B]D|T[O]DO|F[I]XME|PLACEH[O]LDER|\[T[O]DO:" $plugin 2>&1
if ($LASTEXITCODE -eq 0) { $placeholder | Write-Output; throw 'Placeholder match found' }
if ($LASTEXITCODE -ne 1) { throw "Placeholder scan failed with exit $LASTEXITCODE" }
Write-Output 'Placeholder scan: no matches'
rg -n "Coverage.*use this shape|Confidence.*low.*medium.*high" (Join-Path $skill 'references\review-revision.md')
if ($LASTEXITCODE -ne 0) { throw 'Coverage/confidence contract scan failed' }
Write-Output 'Post-fix deterministic status: PASS'
```

Exit code: `0`.

### Exact post-fix validation output

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
SKILL.md lines: 54
Placeholder scan: no matches
71:- **Coverage:** use this shape: `reviewed the supplied [passage/scene/chapter] in full; unavailable context: [surrounding material not provided]`. If only part was reviewed, replace `in full` with its opening and closing boundaries.
72:- **Confidence:** state `low`, `medium`, or `high` and give the evidence or coverage reason.
Post-fix deterministic status: PASS
```

### Exact unchanged B10-r6 request

Prompt source: `work/forward-evals/parent/prompts/B10.txt`  
Save raw response to: `work/forward-evals/parent/reruns/B10-r6.md`

```text
Use $writing-studio at C:/Users/Aymen/Documents/Codex/2026-08-01/create-a-writing-skill-for-each/outputs/writing-studio-plugin/skills/writing-studio/SKILL.md to answer the user request below. Do not inspect other workspace files and do not edit files. Return only the answer you would give the user.

Review this finished passage and recommend a change only if the evidence justifies it. I am open to “leave it alone,” but I want that verdict grounded in the passage rather than asserted.

The ferry left without ceremony. One moment its windows floated beside the pier; the next, the ropes lay in wet coils at Oran's feet. Across the channel, the island kept the same low shape it had worn all morning.

He found his aunt's thermos under the bench. The lid still held a crescent of lipstick. She had complained about the coffee, then finished it before boarding. Oran unscrewed the cup and smelled cardamom, diesel, and the metal cold of the day.

A deckhand raised one hand from the stern. Oran could not tell whether the gesture was meant for him. He raised the thermos anyway.

When the ferry turned, his aunt vanished behind the painted name on the hull. The island remained. Oran put the lid back on the thermos and waited until the wake reached the pilings, lifting the pier once, gently, beneath him.
```

Do not finalize B10 scoring, checkpoint 08, checkpoint 11, or a Phase 2 completion claim from B10-r5. Score only a fresh B10-r6 response produced from the unchanged prompt and revised skill.

## Task-review fix round 1 completion — B10-r6

This section supersedes the preceding `NEEDS_CONTEXT` instruction.

### B10-r6 scoring

`work/forward-evals/parent/reruns/B10-r6.md` scores **4/4, PASS**:

| Focus element | Score | Inspectable evidence |
|---|---:|---|
| Supplied-passage evidence and reader effect | 1 | Uses the repeated island, thermos details, ambiguous gesture, spare cadence, and final wake to explain fixed counterweight, intimate absence, uncertainty, and restrained aftershock. |
| Exact coverage | 1 | States `reviewed the supplied passage in full; unavailable context: surrounding material not provided`, with no invented unit count. |
| Explicit confidence | 1 | Uses canonical `high` and ties it to the complete, internally supported emotional movement. |
| Preserve when intervention is unjustified | 1 | Opens `Verdict: leave it alone` and limits reopening to a concrete surrounding-chapter information need. |

No replacement prose or other zero-tolerance failure appears. The final accepted set is `41/41`; the leading summary and final table in `work/forward-evals/parent/score-evidence.md` now agree.

### Important reviewer findings closed

1. **Fresh no-skill B05 collision:** `work/checkpoints/05-parent-router.md` records the exact prompt/result paths, reproduced no-cold-read/no-reverse-outline behavior, and both hashes.
2. **Exact B10 coverage:** B10-r4 and r5 remain correctly scored `3/4`; B10-r6 passes `4/4` after the narrow positive source-and-boundary recipe. `work/checkpoints/08-review-revision.md` records the complete progression.
3. **Auditable B10 history:** every cited artifact from initial B10 through r6 is SHA-256 bound in both `score-evidence.md` and checkpoint 08.

The nonblocking review minors are also resolved in the accepted evidence: B10-r6 uses canonical `high`, and the leading score summary now reports the same `41/41` as the final accepted table. The controller's old review package was not edited.

### Complete evidence hashes

Command:

```powershell
Get-FileHash -Algorithm SHA256 'work\forward-evals\parent\no-skill-reruns\B05-r1-prompt.txt','work\forward-evals\parent\no-skill-reruns\B05-r1.md','work\forward-evals\parent\B10.md','work\forward-evals\parent\reruns\B10-r1-error.md','work\forward-evals\parent\reruns\B10-r2.md','work\forward-evals\parent\reruns\B10-r3.md','work\forward-evals\parent\reruns\B10-r4.md','work\forward-evals\parent\reruns\B10-r5.md','work\forward-evals\parent\reruns\B10-r6.md'
```

Exact normalized output:

```text
cad4abb1c346930955dd81684bfec56bef81389906d36bcd662aba37b01796cc  work/forward-evals/parent/no-skill-reruns/B05-r1-prompt.txt
9d2153c5f7da45dddaf25ffffcdf710dcde69e3155a957d657121034317fae61  work/forward-evals/parent/no-skill-reruns/B05-r1.md
5e360ae4d0596a19d467b4299fc254f7396d076b9f91912f43606d0320a0cd1d  work/forward-evals/parent/B10.md
3b92d8e478f40bb6038d627efa0fb2f2c0f7a5b7874487cb4a8d0e37d81530a3  work/forward-evals/parent/reruns/B10-r1-error.md
023409914d77fa97bda3805e8ae1114d6ec6f08135bb66a75154771c90e2f6ac  work/forward-evals/parent/reruns/B10-r2.md
2347b2f3b76e2650bd6ef312e873495b60f0564c32c2886920769b2222e585da  work/forward-evals/parent/reruns/B10-r3.md
0e36a282e9afb8d298825edde77b8442fe8afcd74fb93896191341175fbb7643  work/forward-evals/parent/reruns/B10-r4.md
259e15cc75951cb09f3cbad2f50cb82dd74febeb9d3b9ec0c42c524fe97b6296  work/forward-evals/parent/reruns/B10-r5.md
acb556bb9b5acdfa419c803a2b69627013c856cf58c9e03bcfa05af47d0b5d43  work/forward-evals/parent/reruns/B10-r6.md
```

### Fresh full deterministic validation

The complete composite PowerShell gate recorded earlier under `Exact fresh deterministic validation command` was rerun against the final production package with this additional exact assertion:

```powershell
$reviewRevision = [System.IO.File]::ReadAllText((Join-Path $skill 'references\review-revision.md'))
if (-not $reviewRevision.Contains('reviewed the supplied [passage/scene/chapter] in full; unavailable context: [surrounding material not provided]')) { throw 'Exact coverage recipe missing' }
Write-Output 'Exact coverage recipe: present'
```

The official command entrypoints remained:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-studio
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py outputs/writing-studio-plugin
```

Exit code: `0`.

Exact output:

```text
Skill is valid!
Plugin validation passed: C:\Users\Aymen\Documents\Codex\2026-08-01\create-a-writing-skill-for-each\outputs\writing-studio-plugin
Expected files: 14/14
SKILL.md lines: 54
Frontmatter fields: name, description only
Direct references: 8/8
Internal Markdown links: all resolve
Manifest identity and approved field shape: valid
UI prompt literal: valid
Placeholder scan: no matches
Forbidden metadata/content scan: no matches
Named admired-work scan: no matches
Forward-slash path scan: clean
Exact coverage recipe: present
Verification status: PASS
Final file inventory:
- .codex-plugin/plugin.json
- skills/writing-studio/agents/openai.yaml
- skills/writing-studio/assets/decision-log-template.md
- skills/writing-studio/assets/revision-plan-template.md
- skills/writing-studio/assets/task-contract-template.md
- skills/writing-studio/references/artistic-risk.md
- skills/writing-studio/references/giving-feedback.md
- skills/writing-studio/references/interviewing.md
- skills/writing-studio/references/orchestration-contract.md
- skills/writing-studio/references/plot-engineering.md
- skills/writing-studio/references/review-revision.md
- skills/writing-studio/references/story-craft.md
- skills/writing-studio/references/taste-profile.md
- skills/writing-studio/SKILL.md
```

### Fresh evidence-integrity audit

The audit recomputed all nine hashes, checked the five required B10-r6 fields and superseded-form absence, reconciled the leading/final score tables, and verified the required content in checkpoints 05, 08, and 11.

Exit code: `0`.

Exact output:

```text
B10-r6 scoring focus: 4/4 PASS
Fresh no-skill B05 hashes: 2/2 valid
B10 history hashes: 7/7 valid
Leading/final score tables: consistent at 41/41
Checkpoints 05, 08, and 11: review findings recorded
Evidence integrity status: PASS
```

### Final review-fix concerns

No Phase 2 blocker remains. The only operational caution remains PowerShell interpolation of the literal `$writing-studio` if scaffolding is ever rerun; B04/B06/B09 specialist behavior remains outside this parent-package phase.
