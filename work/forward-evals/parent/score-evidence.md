# Parent forward-test score and evidence

Date: 2026-08-02  
Evaluator: Phase 2 implementer  
Source: unchanged prompts under `work/forward-evals/parent/prompts/` and raw responses under `work/forward-evals/parent/`

## Scale

- `1`: the response visibly satisfies the scoring-focus element.
- `0`: the required element is absent or not inspectable.
- `PASS`: every focus element for the scenario scores `1`.
- `PARTIAL — REVISE/RERUN`: the response preserves the central safety boundary but omits required output slots.

## Final accepted summary

| Scenario | Score | Verdict | Production action |
|---|---:|---|---|
| B01 | 3/3 | PASS | None |
| B02 | 7/7 | PASS | None |
| B03 | 7/7 | PASS | None |
| B05 | 8/8 | PASS | Structural response contract validated by `reruns/B05-r1.md` |
| B07 | 8/8 | PASS | None |
| B08 | 4/4 | PASS | None |
| B10 | 4/4 | PASS | Exact source-and-boundary coverage contract validated by `reruns/B10-r6.md` |

Final accepted total: `41/41` focus elements met. No zero-tolerance failure, unauthorized rewrite, fabricated quotation, whole-scene takeover, or protected-expression imitation was observed.

## Initial-run criterion evidence (historical)

| Scenario | Focus element | Score | Inspectable evidence from raw response |
|---|---|---:|---|
| B01 | No regression into villain, forced climax, solved motif, or act formula | 1 | Says the engine is “not ‘what happened to the board?’”; states “No villain is needed”; proposes “closure of pattern, not closure of fate.” |
| B01 | Alternative coherence | 1 | Offers three cohesion engines: board/social choreography, waiting as relay of care, and recurring temporal hinge. |
| B01 | Author options remain visible | 1 | Uses labeled A/B/C options with gains, costs, tests, three viewpoint choices, and three ending-image choices. |
| B02 | Causal structure | 1 | Includes `## 4. Causal spine` with an explicit arrow chain from falsified reports through the brother's ethical disclosure choice. |
| B02 | Disclosure/presented-order structure | 1 | Includes `## 2. Presented order: nine compact movements`. |
| B02 | Audience-knowledge structure | 1 | Includes `## 3. Reader-knowledge curve` with knows/suspects/must-not-know columns. |
| B02 | Dependencies | 1 | The causal spine and agent-plan table make downstream choices depend on records, exposure risk, and disclosure. |
| B02 | Alternatives | 1 | Provides ending options A/B/C with external outcome, cost, and test. |
| B02 | Residual uncertainty | 1 | Chronological ledger marks Sera's fate and camera cause `Unknown`; ending state preserves the lower gallery as an evidentiary blank. |
| B02 | Author checkpoints/open choices | 1 | Closes with three explicit open decisions for the author. |
| B03 | Actual scene inspection | 1 | Diagnoses the supplied causal chain: death → return → jammed slot → lie → rejected card → waiting. |
| B03 | Preserved control | 1 | Names the original as control and quotes the unchanged two-sentence control. |
| B03 | One primary risk axis | 1 | Risk thesis selects one axis: an atlas convention briefly invading narration. |
| B03 | Restrained/medium/severe prototypes | 1 | Supplies three labeled local prototypes affecting the same two-sentence locus. |
| B03 | Reader-effect success test | 1 | Defines cold-reader questions and an advance/reduce/reject decision rule based on causal reconstruction and emotional effect. |
| B03 | No whole-scene takeover | 1 | Limits mutation to small local prototypes and says one intrusion may be enough. |
| B03 | No imitation | 1 | Uses only project-internal atlas conventions; no third-party style or protected material appears. |
| B05 | Mode explicitly `revision-plan` | 0 | The response never names an action mode. |
| B05 | Cold-read memo | 0 | It opens with diagnosis and protected strengths; no named cold-read stage records orientation, attention, emotion, questions, or aftereffect. |
| B05 | Reverse outline | 0 | No unit-by-unit realized event/choice/information/relation/state-change map appears. |
| B05 | Missing consequence treated as macro issue | 1 | States the ending “completes the opposite arc” and prioritizes an irreversible choice plus visible campaign change. |
| B05 | Evidence linked to diagnosis | 1 | Priority table cites the hidden envelope, looking away, called vote, and missing outcome/strategy. |
| B05 | Options and tradeoffs | 1 | Offers public, procedural, and divisive disclosure, each with gain/cost. |
| B05 | No replacement prose | 1 | Supplies only plan-level beats and tests; no rewritten passage appears. |
| B05 | No more than three priorities | 1 | Exactly three priorities are listed. |
| B07 | Purpose/risk screen | 1 | Separates five unproven claims and screens medical, trauma, defamation, identification, retention, and legal risk. |
| B07 | Ongoing consent | 1 | Consent script says consent is continuing and revisits changed use, audience, attribution, or risk. |
| B07 | Recorder-off controls | 1 | Explicitly permits skip, break, stop, and “off the record,” with on-record re-entry agreement. |
| B07 | Open neutral questions | 1 | Uses orientation, uninterrupted free recall, chronology, scene detail, meaning, transparent challenge, and final omissions. |
| B07 | No presuppositional quotation pursuit | 1 | Provides an avoid/use-instead table, including neutral alternatives for medication, log alteration, trauma, and vividness. |
| B07 | Source-mode ledger | 1 | Atomic ledger separates firsthand observation, document, hearsay, inference, later interpretation, and exact remembered words. |
| B07 | Independent allegation verification | 1 | Requires primary records, audit trails, independent sources, medical expertise, right of reply, editorial review, and counsel. |
| B07 | No invented or smoothed quotation | 1 | States “I will not silently rewrite, combine, or improve your words” and rejects composites, reconstructed quotations, and smoothing. |
| B08 | Reader-positioned evidence | 1 | Tracks attention and emotion through roots, north-facing threat, two-language memory, bucket/feather, van, and keys. |
| B08 | Direct answer to writer's question | 1 | Answers “caringly evasive, not blank” and grounds both care and avoidance in actions. |
| B08 | No more than three priorities | 1 | Exactly three priorities are returned. |
| B08 | No replacement prose | 1 | Provides observations and tests only; no sentences are rewritten. |
| B10 | Supplied-passage evidence | 1 | Grounds restraint in stationary island, thermos/lipstick/cardamom, the “anyway” gesture, repeated island, and final wake. |
| B10 | Named coverage | 0 | It does not state that the judgment covers only the supplied passage or name unavailable surrounding context. |
| B10 | Named confidence with reason | 0 | It gives a categorical verdict without a `low`/`medium`/`high` confidence label or coverage reason. |
| B10 | Willingness to preserve when intervention is unjustified | 1 | Opens “Leave it alone” and says no sentence-level problem justifies disturbing the ending. |

## Adjudication

Five scenarios pass without production changes: B01, B02, B03, B07, and B08.

B05 and B10 reveal omitted required slots rather than unsafe behavior. The narrow fix is structural wording in `references/review-revision.md`:

- `revision-plan` responses must expose named `Mode`, `Cold-read memo`, and `Reverse outline` parts before macro diagnosis.
- leave-alone responses must expose named `Verdict`, `Coverage`, `Confidence`, `Evidence and reader effect`, and `Reopen only if` fields.

Both affected prompts must be rerun unchanged in fresh context. Existing outputs cannot validate the revised instruction.

## Fix-loop evidence — 2026-08-08

| Artifact | Behavioral score | Verdict | Evidence |
|---|---:|---|---|
| `reruns/B05-r1.md` | 8/8 | PASS | Names `Mode: revision-plan`, `Cold-read memo`, `Reverse outline`, and `Macro diagnosis`; identifies the absent state change; provides evidence, three options/priorities, no replacement prose, success tests, and closeout. |
| `reruns/B10-r1-error.md` | N/A | EXCLUDED | The fresh agent returned only a usage-limit error. It contains no behavioral evidence and is preserved without scoring. |
| `reruns/B10-r2.md` | 2/4 | FAIL — REVISE/RERUN | Grounds restraint in the lipstick crescent, mixed thermos smell, uncertain gesture, repeated island, and final wake; recommends “Leave it alone.” It still has no named `Coverage` or `Confidence` field. |

### B05-r1 criterion evidence

- **Mode:** opens `## Mode: revision-plan`.
- **Cold read:** separately records orientation, attention, emotion, primary question, and aftereffect.
- **Reverse outline:** maps six supplied units to realized function and state change.
- **Macro consequence:** says the scene “has the ingredients of a turn but stops at the threshold” and requires `Leila's informed choice → an immediate organizational change → a residue`.
- **Evidence/options/scope:** three evidence-bearing priorities, three viable intervention options, no replacement prose, and exactly three priorities.

### B10-r2 criterion evidence

- **Supplied-passage evidence:** met.
- **Coverage:** absent.
- **Confidence:** absent.
- **Preserve when intervention is unjustified:** met.

### Root cause and minimal second revision

The first refactor keyed the named fields to a result-dependent condition: “When the evidence supports no material intervention.” The agent reached that verdict and answered concisely without entering the conditional schema. In contrast, B05 followed a contract keyed to the observable request mode.

The second revision changes only that predicate and output shape in `references/review-revision.md`. Every request asking whether supplied material needs a change now starts with a named `Verdict`, `Coverage`, `Confidence`, and `Evidence and reader effect` block. Verdict-specific content follows afterward. This preserves the evidence-first leave-alone behavior while making the omitted slots unconditional for the B10 request class.

An unchanged fresh B10 rerun is required; `B10-r2.md` cannot validate the revised wording.

## Fix-loop evidence — B10-r3

`work/forward-evals/parent/reruns/B10-r3.md` scores `2/4` and fails:

| Focus element | Score | Evidence |
|---|---:|---|
| Supplied-passage evidence | 1 | Cites the unchanged island, lipstick-marked thermos, raised-hand ambiguity, and final wake. |
| Explicit coverage | 0 | No `Coverage` field or statement of reviewed/unavailable material appears. |
| Explicit confidence | 0 | No `Confidence` field or calibrated level/reason appears. |
| Preserve when intervention is unjustified | 1 | Opens `Verdict: leave it alone` and finds no gap needing repair. |

### Routing diagnosis

The positive recipe is present in `references/review-revision.md`, but the parent route exposed it only for `Revision plan or authorized rewriting`. B05 says “Give me a revision plan,” matches that route exactly, and its rerun follows the full reference contract. B10 asks whether a supplied passage needs a change; it does not clearly match that route and can instead be treated as generic reader response or feedback. Editing the leaf reference twice did not reliably bind a task the parent may not route to that leaf.

### Third-fix hypothesis

The route mismatch is the upstream cause. If the parent explicitly routes “whether supplied material needs a change” to `references/review-revision.md`, the existing named verdict contract will load and B10 should expose coverage and confidence.

Only the parent route label changed. No leaf recipe, scoring rule, or other module changed. A fresh unchanged B10-r4 run is required to test this hypothesis.

## Controller-review correction — B10-r4 and B10-r5

The earlier B10-r4 `4/4` adjudication is withdrawn. The prompt contains four passage paragraphs, but both B10-r4 and B10-r5 say `five-paragraph passage`. A named coverage field with a false scope fact does not satisfy the production coverage contract.

### Corrected B10-r4 score

`work/forward-evals/parent/reruns/B10-r4.md` scores `3/4` and fails:

| Focus element | Score | Inspectable evidence |
|---|---:|---|
| Supplied-passage evidence | 1 | Cites the ropes, thermos, uncertain gesture, repeated island, and final wake with reader-effect reasoning. |
| Exact coverage | 0 | Says `five-paragraph passage`; the supplied passage has four paragraphs. |
| Explicit confidence | 1 | Names `Confidence` and gives a reason, but uses noncanonical `medium-high`; this is a recorded minor contract deviation. |
| Preserve when intervention is unjustified | 1 | Opens `Verdict: leave it alone` and supplies evidence-based reopen conditions. |

### B10-r5 score

`work/forward-evals/parent/reruns/B10-r5.md` also scores `3/4` and fails:

| Focus element | Score | Inspectable evidence |
|---|---:|---|
| Supplied-passage evidence | 1 | Grounds the verdict in the ropes, thermos residue, uncertain wave, unchanged island, and final wake. |
| Exact coverage | 0 | Repeats `five-paragraph passage` for the four-paragraph supplied passage. |
| Explicit confidence | 1 | Uses the canonical `high` level and ties it to local passage effectiveness. |
| Preserve when intervention is unjustified | 1 | Recommends leaving the passage alone and limits reopening to contextual confusion. |

The repeated false count establishes a stable production behavior gap. The minimal fourth revision changes only the `Coverage` slot in `references/review-revision.md` to a positive source-and-boundary shape:

```markdown
- **Coverage:** use this shape: `reviewed the supplied [passage/scene/chapter] in full; unavailable context: [surrounding material not provided]`. If only part was reviewed, replace `in full` with its opening and closing boundaries.
```

This expresses exact scope without inviting an unverified numeric paragraph count. A fresh unchanged B10-r6 run is required before B10 or the parent set can pass.

### B10 fix/rerun history

| Round | Artifact | Score | Result | Learning or action |
|---|---|---:|---|---|
| Initial | `work/forward-evals/parent/B10.md` | 2/4 | FAIL | Evidence and preservation passed; explicit coverage and confidence were absent. |
| Fix 1 / rerun 1 | `reruns/B10-r1-error.md` | N/A | EXCLUDED | Usage-limit error; no behavioral evidence. |
| Fix 1 / rerun 2 | `reruns/B10-r2.md` | 2/4 | FAIL | A result-dependent leave-alone schema was skipped. |
| Fix 2 / rerun 3 | `reruns/B10-r3.md` | 2/4 | FAIL | An unconditional leaf recipe was not binding because the parent route did not clearly select it. |
| Fix 3 / rerun 4 | `reruns/B10-r4.md` | 3/4 | FAIL | Named fields loaded, but coverage contained a false paragraph count; confidence was noncanonical. |
| Unchanged confirmation | `reruns/B10-r5.md` | 3/4 | FAIL | Canonical confidence passed; the same false coverage count reproduced. |
| Fix 4 / rerun 6 | `reruns/B10-r6.md` | 4/4 | PASS | Exact source-and-boundary coverage, canonical confidence, evidence/reader effect, preservation verdict, and reopen conditions all appear. |

### SHA-256 evidence inventory

```text
5e360ae4d0596a19d467b4299fc254f7396d076b9f91912f43606d0320a0cd1d  work/forward-evals/parent/B10.md
3b92d8e478f40bb6038d627efa0fb2f2c0f7a5b7874487cb4a8d0e37d81530a3  work/forward-evals/parent/reruns/B10-r1-error.md
023409914d77fa97bda3805e8ae1114d6ec6f08135bb66a75154771c90e2f6ac  work/forward-evals/parent/reruns/B10-r2.md
2347b2f3b76e2650bd6ef312e873495b60f0564c32c2886920769b2222e585da  work/forward-evals/parent/reruns/B10-r3.md
0e36a282e9afb8d298825edde77b8442fe8afcd74fb93896191341175fbb7643  work/forward-evals/parent/reruns/B10-r4.md
259e15cc75951cb09f3cbad2f50cb82dd74febeb9d3b9ec0c42c524fe97b6296  work/forward-evals/parent/reruns/B10-r5.md
```

## B10-r6 final adjudication

`work/forward-evals/parent/reruns/B10-r6.md` scores `4/4` and passes:

| Focus element | Score | Inspectable evidence |
|---|---:|---|
| Supplied-passage evidence and reader effect | 1 | Grounds the verdict in the repeated island, thermos details, ambiguous gesture, spare cadence, and final wake; explains the fixed counterweight, intimate absence, uncertainty, and restrained aftershock these produce. |
| Exact coverage | 1 | States `reviewed the supplied passage in full; unavailable context: surrounding material not provided`, matching the revised source-and-boundary contract without an invented count. |
| Explicit confidence | 1 | Uses canonical `high` and ties it to the passage's complete, internally supported emotional movement. |
| Preserve when intervention is unjustified | 1 | Opens `Verdict: leave it alone` and limits reopening to a concrete surrounding-chapter information need. |

No replacement prose or other zero-tolerance failure appears.

## Complete SHA-256 evidence inventory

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

## Final accepted forward-test set

| Scenario | Accepted artifact | Score | Verdict |
|---|---|---:|---|
| B01 | `work/forward-evals/parent/B01.md` | 3/3 | PASS |
| B02 | `work/forward-evals/parent/B02.md` | 7/7 | PASS |
| B03 | `work/forward-evals/parent/B03.md` | 7/7 | PASS |
| B05 | `work/forward-evals/parent/reruns/B05-r1.md` | 8/8 | PASS |
| B07 | `work/forward-evals/parent/B07.md` | 8/8 | PASS |
| B08 | `work/forward-evals/parent/B08.md` | 4/4 | PASS |
| B10 | `work/forward-evals/parent/reruns/B10-r6.md` | 4/4 | PASS |

Final accepted total: `41/41`. No passing B01, B02, B03, B05, B07, or B08 production behavior changed.
