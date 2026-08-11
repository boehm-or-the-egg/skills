# Phase 05 Research: Long-Horizon Story Architecture

**Scope:** Research support for Phase 5, Tasks 5-7 (`long-story-architect` prose, references, resume asset, and longitudinal evaluations).  
**Approved design basis:** `outputs/implementation-plans/05-long-story-architect.md`, Tasks 5-7; `outputs/writing-studio-design.md`, Sections 7.9, 8, and 9.2.  
**Research completed:** 2026-08-09.  
**Access date for all web sources:** 2026-08-09.

## Research question and boundaries

The implementation needs a usable method for planning and maintaining stories across many chapters, episodes, volumes, or work sessions without turning the story into a formula. It must support discovery, hybrid, and outline-heavy writers; externalize continuity state; resist provisional/rejected contamination; preserve intentional ambiguity; and let a fresh agent resume accurately from a scoped packet.

The user's admired works—*The Memory of Love*, *Requiem for a Dream*, *The Catcher in the Rye*, *Oldboy* (Korean film), *Memories of Murder*, *Blade Runner*, *Mushishi*, and *Monster* (manga)—are used only as taste coordinates: memory, moral and psychological pressure, ambiguity, atmosphere, delayed consequence, and formal restraint. This note does not infer a user voice from those works, imitate protected expression, quote their prose or scripts, or present unsupported close readings as fact.

## Executive findings

1. **No planning mode is inherently superior.** Credible authors document both landmark-led discovery and ending-first outlining. The skill should ask for a mode, preserve that mode, and use hybrid rolling detail as the default—not as a hidden mandate.
2. **External state is a cognitive aid, not an artistic authority.** Offloading facts, goals, and provenance reduces memory burden, but the ledger must not decide whether material is emotionally true, psychologically plausible, or artistically good.
3. **Long-story continuity is multi-dimensional.** Readers track time, space, protagonist, causality, and intentionality. A useful project memory must also distinguish what happened from who knows, believes, suspects, conceals, or misremembers it.
4. **Causal and state-transition checks should locate contradictions, not demand a single plot formula.** Causal connections matter to comprehension and recall; they do not require every scene to be visibly instrumental or every quiet episode to escalate.
5. **Open-thread and promise metrics are triage signals.** Age, dormancy, due windows, and subplot share should surface forgotten commitments. There is no source-backed universal expiry time or correct subplot percentage.
6. **Motif recurrence should record changed context and meaning.** Foregrounded literary passages have been associated with stronger affect and salience; transferring that finding to motif tracking is a craft inference, not evidence that repetition itself causes affect. Mechanical escalation or mandatory semantic change would flatten ritual, atmosphere, and deliberate stasis.
7. **Milestones should be rolling audits.** Keep global landmarks coarse, detail the near horizon, and revisit risks after evidence arrives. The design's 10-15% interval is a practical house rule, not an empirically privileged artistic cadence.
8. **Ending feasibility is not the same as closure.** An ending can remain fixed, directional, one of several candidates, or unknown. Feasibility asks whether current commitments can still support the declared ending status without contradiction; it must not close intentionally unresolved material.
9. **Resumption packets should be compact, stable retrieval cues.** Research on interruption recovery supports preparing cues at suspension and restoring the relevant context at return. A full state dump is neither necessary nor desirable.
10. **Canon promotion needs explicit human control and provenance.** Proposed changes must be visible, correctable, dismissible, and attributable. Silence is not acceptance. Rejected and superseded material should remain traceable but ineligible to satisfy canon.
11. **Structural risk works best as a bounded experiment.** Preserve the story's intended experience and protected unknowns, identify what convention is being risked, run the smallest revealing experiment, and compare effects. Ambiguity and difficulty can contribute to aesthetic interest; automatic explanation is not neutral.
12. **Longitudinal evaluation needs both deterministic and artistic checks.** Schema/chronology/contamination can be machine-scored. Atmosphere, ambiguity, next-action usefulness, and planning-mode fidelity require rubric-based fresh-agent evaluation with zero-tolerance integrity gates.

## Supported findings and operational implications

### 1. Discovery, hybrid, and outline-heavy modes

#### Supported findings

- George R. R. Martin describes a discovery-led process in which destinations and major set pieces can remain stable while details grow, change, or prove unworkable during drafting. This is evidence that discovery can coexist with landmarks, rewriting, and restructuring; it is not evidence that discovery is effortless or universally preferable. ([Martin, 2022](https://georgerrmartin.com/notablog/2022/07/08/a-winter-garden/))
- John Irving describes an ending-first, heavily researched practice, while also allowing productive detours because a clear direction makes deviations easier to assess. This demonstrates a legitimate outline-heavy mode that still permits discovery. ([Irving interview, 1986](https://www.theparisreview.org/interviews/2757/the-art-of-fiction-no-93-john-irving))
- Bong Joon Ho describes different processes on different films: one ending existed before the script, while another screenplay's second half emerged during writing. He also describes later revision through storyboarding and post-production. A single creator may therefore change modes by project or phase. ([BAFTA lecture, 2019](https://www.bafta.org/media-centre/press-releases/screenwriters-lecture-series-2019-bong-joon-ho/))
- Rolling-wave planning maintains a high-level whole while specifying only the near term in detail, then revises the whole through short feedback loops and new risk information. This is a project-management analogy, not direct evidence about literary quality. ([PMI, 2024](https://www.pmi.org/blog/optimize-your-project-life-cycle-using-agile))

#### Operational implication for Tasks 5-6

Define planning modes by **decision horizon**, not by personality labels:

| Mode | Stable now | Detailed now | Kept explicitly flexible |
|---|---|---|---|
| `discovery` | North star, current pressures, accepted canon, protected unknowns | Current unit and usually the next unit | Later events, routes, and ending specifics unless author fixes them |
| `hybrid` | North star, major landmarks, current ending vector, hard constraints | Current unit plus a short rolling window | Bridges between landmarks and noncritical sequencing |
| `outline-heavy` | Accepted outline, dependencies, ending commitments, constraints | Several upcoming units or an arc | Local execution, scene discoveries, and explicitly provisional outline nodes |

At project start and milestones, ask whether the mode still fits. A mode change is a proposed decision, not an implicit correction. The skill should never tell a discovery writer that missing distant detail is a defect or tell an outline-heavy writer that advance knowledge prevents originality.

Use three horizons in every mode:

- **Landmarks:** coarse, durable commitments or directions.
- **Rolling window:** the next one to three units, detailed enough to draft.
- **Unknown field:** named possibilities and questions that are deliberately uncommitted.

### 2. Externalized canon, provenance, and knowledge state

#### Supported findings

- Cognitive offloading uses external action or representation to reduce internal processing demand. The review also emphasizes that offloading choices depend on metacognitive judgments, so an external aid can change behavior rather than merely preserve neutral facts. ([Risko & Gilbert, 2016](https://samgilbert.net/pubs/Risko2016TiCS.pdf))
- The event-indexing model found that readers connect narrative events along time, space, protagonist, causality, and intentionality. Those dimensions justify separate continuity passes instead of a single generic consistency review. ([Zwaan, Langston, & Graesser, 1995](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1995.tb00513.x/))
- W3C PROV formalizes provenance relationships including revision, derivation, attribution, and invalidation. The story schema does not need to adopt RDF, but its `source_id`, `supersedes`, owner, date, and state fields follow a sound provenance principle: preserve how an assertion entered and changed. ([W3C PROV-O Recommendation, 2013](https://www.w3.org/TR/prov-o/))

#### Operational implication for Tasks 5-6

The reference should distinguish five records that are often collapsed:

1. **World fact:** what the project currently asserts about the story world.
2. **Event:** when and through what action a fact becomes effective.
3. **Character knowledge:** what a particular character knows, believes, suspects, conceals, or misremembers, and when that state was learned.
4. **Narrative disclosure:** what a reader has been shown or invited to infer. The current JSON schema does not encode a full reader-knowledge matrix, so the audit should flag this as a prose-level check rather than fabricate a field.
5. **Decision provenance:** who accepted, rejected, or superseded a planning choice and why.

External state should be **typed and scoped**. Retrieve only the entities needed for the current unit: participating characters; causally adjacent events; relevant location/world rules; active threads/promises; motifs in play; and exclusions that could contaminate the unit. Do not retrieve every fact merely because it exists.

Validator success means the state is structurally consistent under declared rules. It does not prove that a character's change is convincing, that an inference is fair, or that a scene belongs in the story.

### 3. Causal chronology and state-transition continuity

#### Supported findings

- Causal-network properties predicted event recall, summarization, and judged importance in analyzed stories. Causal connectivity can therefore be treated as a useful diagnostic dimension for coherence. ([Trabasso & van den Broek, 1985](https://eric.ed.gov/?id=EJ323878))
- Temporal shifts act as event boundaries and can make prior information slower or harder to retrieve. This supports explicit temporal labels and resumption cues around significant time changes. ([Speer & Zacks, 2005](https://doi.org/10.1016/j.jml.2005.02.009))
- Event segmentation research treats continuous activity as hierarchically organized events and subevents. This supports auditing at more than one granularity rather than assuming chapters, scenes, and causal events are interchangeable units. ([Zacks & Swallow, 2007](https://doi.org/10.1111/j.1467-8721.2007.00480.x))
- Bong describes satisfaction arising after causal relationships among characters and plot have been established strongly enough for later action to unfold from them. This is a craft account, not a universal law, but it supports checking whether late developments grow from accepted pressures rather than appearing only to satisfy an outline. ([BAFTA lecture, 2019](https://www.bafta.org/media-centre/press-releases/screenwriters-lecture-series-2019-bong-joon-ho/))

#### Operational implication for Tasks 5-6

Maintain two orders:

- **Canonical chronology:** when events happen in the story world, including explicit simultaneity.
- **Narrative order:** when scenes disclose those events to the audience.

The validator owns canonical ordering, declared causes, and declared state changes. The continuity audit owns narrative-order effects such as whether a flashback is legible, whether a disclosure arrives before the reader has enough context, or whether an intentional gap was accidentally filled.

For each material state change, audit:

```text
entity + field
prior declared state
triggering event or interval
new declared state
who observes/knows it
downstream dependencies
```

Do not infer missing psychology from the ledger. If the transition is structurally possible but dramatically unsupported, report that as an artistic risk with evidence from the manuscript, not as a schema error.

### 4. Open threads, promises, suspense, dormancy, and age

#### Supported findings

- Suspense ratings increased when readers perceived fewer available escape routes in experimental dilemmas, even when judged outcome likelihood changed little. Suspense is therefore not reducible to simple uncertainty or a countdown. ([Gerrig & Bernardo, 1994](https://doi.org/10.1016/0304-422X%2894%2990021-3))
- Structural-affect theory distinguishes suspense, surprise, and curiosity structures and warns against treating all narrative comprehension as a single story schema. This supports labeling the intended function of a promise rather than treating every open item as the same kind of hook. ([Brewer & Lichtenstein, 1982](https://doi.org/10.1016/0378-2166%2882%2990021-2))
- Research on complex television narratives shows that parallel storylines can be temporarily absent and out of chronological display order, making naive time-slice measures misleading. ([Bost et al., 2018](https://doi.org/10.1007/978-3-319-78196-9_3))

#### Operational implication for Tasks 5-6

Treat **thread** and **promise** as different:

- A thread is an ongoing question, conflict, relationship, investigation, condition, or line of action.
- A promise is an expectation of future narrative attention or consequence created by emphasis, setup, genre framing, prophecy, withheld information, conspicuous object, formal pattern, or explicit commitment.

At milestones derive, without adding canonical facts:

```text
thread_age = current unit index - last advanced unit index
promise_age = current unit index - created unit index
dormancy = units since last meaningful change
window_status = before / inside / past the declared target or due window
```

Age is not guilt. For every old item, ask:

1. Is it intentionally dormant, unintentionally forgotten, transformed, paid, closed, or deliberately unresolved?
2. Is the audience meant to remember it now?
3. If yes, what recent cue keeps it available without blunt recap?
4. If no, should its status or window change through an author-approved diff?

Never automatically close a thread or pay a promise because a metric crosses a threshold. A long dormancy can be the design; a short dormancy can still feel like abandonment if emphasis was high.

### 5. Motifs whose meaning evolves

#### Supported findings

- In four literary-reading studies, foregrounded segments were associated with longer reading times, greater perceived strikingness, and greater affect. The work supports attending to patterned stylistic salience, but it does not say every repeated image must intensify. ([Miall & Kuiken, 1994](https://doi.org/10.1016/0304-422X%2894%2900011-5))
- Yuki Urushibara describes sometimes developing a story from a scene she wants to depict and connecting familiar phenomena, folklore, and nature through a generative premise. This supports preserving image-first and atmosphere-first origins instead of forcing every motif to begin as a plot symbol. ([ACBD interview, 2024; French](https://www.acbd.fr/9268/actualites/lacbd-a-tokyo-titre/))

#### Operational implication for Tasks 5-6

Each motif recurrence already records `scene_id` and `meaning`. The audit should compare recurrences across four dimensions:

- sensory or formal presentation;
- perceiving character or focalizer;
- story context and consequence;
- current possible meaning.

Classify the relation to the prior recurrence as `echo`, `variation`, `reversal`, `intensification`, `depletion`, or `unresolved`. These are audit labels, not new canon states.

A repeated meaning is not automatically a defect. Ritual, obsession, environmental persistence, and formal restraint may require recurrence without semantic escalation. Flag only when the repetition appears accidental, its salience promises development that never arrives, or it contradicts the intended experience.

### 6. Subplot share, pacing, and granularity

#### Supported findings

- Event models are updated at changes in time, space, character, causality, and intentionality, and temporal changes can impose retrieval costs. Pacing therefore cannot be inferred from chapter length alone. ([Zwaan et al., 1995](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1995.tb00513.x/); [Speer & Zacks, 2005](https://doi.org/10.1016/j.jml.2005.02.009))
- Dynamic-network analysis of television series found that parallel plotlines and temporary absence complicate simple measurements of current narrative state. ([Bost et al., 2018](https://doi.org/10.1007/978-3-319-78196-9_3))
- Character-oriented summaries based on substantial, durable changes in characters' social environments helped re-engage viewers with a long serial narrative in a user study. This supports emphasizing changed relationships and consequential stages in resume packets rather than summarizing every scene. ([Bost et al., 2019](https://doi.org/10.1007/s11042-019-07969-4))

#### Operational implication for Tasks 5-6

Compute subplot share descriptively over a declared audit window:

```text
unit share: units that advance subplot / units in window
scene share: scenes that advance subplot / scenes in window
attention share: approximate manuscript or screen time devoted to subplot / total
change density: material state changes or decisions / units touching subplot
```

Always report numerator, denominator, and window. Do not prescribe a target percentage. A low share can be deliberate dormancy; a high share can still be inert if no state changes.

Audit narrative granularity by marking stretches as approximately:

- enacted scene;
- summary or compression;
- pause/reflection/description;
- ellipsis;
- repeated or revisited event.

Then ask whether allocation matches the intended experience. A quiet, atmospheric, or episodic story may intentionally spend time on perception and recurrence. The warning condition is not slowness; it is an unexamined mismatch between intended experience and actual allocation.

### 7. Milestone audits and ending feasibility

#### Supported findings

- Rolling-wave planning keeps distant work coarse, near work detailed, and the global plan revisable through evidence and short feedback loops. ([PMI, 2024](https://www.pmi.org/blog/optimize-your-project-life-cycle-using-agile))
- Author practices differ sharply on endings: Martin reports destinations with changing routes, Irving often begins from an ending, and Bong reports both fixed-ending and discovery-led projects. ([Martin, 2022](https://georgerrmartin.com/notablog/2022/07/08/a-winter-garden/); [Irving, 1986](https://www.theparisreview.org/interviews/2757/the-art-of-fiction-no-93-john-irving); [BAFTA, 2019](https://www.bafta.org/media-centre/press-releases/screenwriters-lecture-series-2019-bong-joon-ho/))
- In *Memories of Murder*, Bong's stated construction of the final look was tied to the unresolved real-world investigation and a direct relationship between detective, killer, and audience. This is an example of an open factual question supporting a precise formal ending, not a general recipe for ambiguity. ([Film at Lincoln Center conversation, 2019](https://www.filmlinc.org/daily/bong-joon-ho-on-family-and-class-in-parasite-collecting-films-and-memories-of-murder/))

#### Operational implication for Tasks 5-6

At every arc boundary or design-default 10-15% interval:

1. Validate structural state.
2. Run a chronology/geography pass over canonical locations, movements, overlaps, route constraints, and explicit simultaneity.
3. Recompute each character trajectory independently across physical, emotional, relational, material, and moral state.
4. Audit knowledge and disclosure without treating reader inference as character knowledge.
5. Inspect thread dormancy and promise age.
6. Check each invoked world rule for its declared cost, timing, and accepted exceptions.
7. Report subplot share and change density by window.
8. Compare actual granularity and repeated emotional-beat patterns with the intended experience.
9. Audit motif evolution independently from repeated emotional beats.
10. Compare voice and focalizer against the unit contract and accepted formal-shift decisions.
11. Test ending feasibility under the declared `ending_status`.
12. Reclassify decisions as fixed, preferred, provisional, or unknown through an author-approved diff.
13. Update only the near planning horizon in detail.

The Task 6 references should make the following pass boundaries explicit. These are audit views over accepted evidence, not new canonical schema fields:

| Pass | Operational evidence | Form-protective boundary |
|---|---|---|
| Geography | Consecutive canonical locations, participant overlap, routes, travel constraints, and simultaneous events | An explicit dream, imagined scene, memory image, metaphorical space, or other noncausal representation does not move a character in canonical geography. |
| Character state | Separate physical, emotional, relational, material, and moral fields, each traced through accepted transitions | A change in one dimension does not imply changes in the other four; momentary expression does not silently become a durable state. |
| World-rule cost | Canonical invocation, declared cost, cost-bearing fact/state change, timing, and accepted exception | Do not invent a cost, require an immediate cost when the rule declares delay, or reject an author-accepted exception. |
| Voice/focalizer | Declared viewpoint, knowledge access, unit voice contract, and accepted formal-shift decisions | Intentional voice shifts, quoted or documentary voices, dreams, imagined passages, and marked focalizer changes are not drift merely because they differ. |
| Repeated emotional beats | Emotion, trigger, behavior, immediate outcome, affected state, and recurrence window | Ritual, motif recurrence, atmospheric repose, and deliberate stasis are not false-positive repetition when their function is declared or their context/meaning changes. |

Ending-feasibility questions vary by status:

| Ending status | Feasibility question |
|---|---|
| `fixed` | Can accepted causal, character, and world-rule commitments still reach the fixed ending without contradiction or implausible compression? |
| `directional` | Do at least two viable routes still point toward the ending vector while preserving the intended experience? |
| `candidates` | Which accepted developments strengthen or eliminate each candidate, and was any candidate silently privileged? |
| `unknown` | What pressures, debts, or irreversible choices will any earned ending need to address, without selecting one prematurely? |

An ending may resolve a character pressure while leaving a factual mystery intentionally unknown. Do not equate feasibility with total explanation, universal payoff, moral verdict, or plot closure.

### 8. Provisional/rejected contamination and author acceptance

#### Supported findings

- Provenance standards distinguish derivation, revision, and invalidation rather than erasing history. ([W3C PROV-O, 2013](https://www.w3.org/TR/prov-o/))
- Human-AI interaction guidance emphasizes making system capability and context legible and supporting efficient correction, dismissal, and scoped invocation. These interaction principles support explicit proposed diffs and reversible author decisions. ([Amershi et al., 2019](https://doi.org/10.1145/3290605.3300233))

#### Operational implication for Tasks 5-6

Use a two-stage write boundary:

1. **Extract and propose:** show new facts, state changes, decisions, thread/promise/motif updates, and supersessions without promoting them.
2. **Accept and apply:** accept only the exact items the author approves; revise or reject the rest; preserve source and supersession history.

The proposed diff should show:

```text
item id or proposed id
old state/value
new state/value
source unit
reason/evidence
downstream references affected
requested action: accept / revise / reject
```

Rules:

- No response means pending, not accepted.
- Partial acceptance promotes only named items.
- Rejected material remains excluded even if it is narratively convenient later.
- A rejected idea may return only as a new proposal that explicitly references the prior rejection and asks the author to reconsider.
- Superseding preserves the old record and points to the accepted successor.
- `inferred` is not a softer synonym for canonical; it remains unable to satisfy canonical use.

### 9. Resumption after long gaps

#### Supported findings

- The memory-for-goals model predicts that goal retrieval depends on activation, interference, strengthening, and cues. ([Altmann & Trafton, 2002](https://doi.org/10.1207/S15516709COG2601_2))
- Experiments found that encoding contextual cues before interruption reduced resumption cost, while changing those cues could impede recovery. ([Hodgetts & Jones, 2006](https://pubmed.ncbi.nlm.nih.gov/16938050/))
- Longer and more demanding interruptions increased time to resume suspended goals in a hierarchical task. ([Monk, Trafton, & Boehm-Davis, 2008](https://pubmed.ncbi.nlm.nih.gov/19102614/))
- Character-oriented summaries can support re-engagement with complex serial plots; consequential changes are more useful than exhaustive recap. ([Bost et al., 2019](https://doi.org/10.1007/s11042-019-07969-4))

#### Operational implication for Tasks 5-6

Generate the resume packet **at the end of the working session**, while the active goal and exclusions are available. Keep headings stable across sessions so the same cues exist at suspension and retrieval.

The approved resume headings are sufficient if each is concise and state-linked. The packet should include:

- current unit and the last accepted change;
- active goals, threads, promises, and next decisions;
- only the character knowledge and motifs relevant to the next action;
- explicit provisional and rejected exclusions;
- known continuity/ending risks;
- one recommended next action and why it is next.

Do not include the complete state by default. A fresh agent should be able to name the current unit, active obligations, protected unknowns, excluded material, and next decision without inventing anything.

### 10. Structural risk without flattening ambiguity or atmosphere

#### Supported findings

- Foregrounding and defamiliarization were associated with strikingness, affect, and longer processing in literary reading. Difficulty can therefore be functional rather than a defect to normalize. ([Miall & Kuiken, 1994](https://doi.org/10.1016/0304-422X%2894%2900011-5))
- In experiments with visual art, perceived ambiguity was positively associated with liking, interest, and affect, especially alongside experienced challenge and possible insight. Applying that association to prose risk-taking is a craft inference, not evidence that ambiguity causes appreciation, and it must not be generalized into “more ambiguity is better.” ([Muth, Hesslinger, & Carbon, 2015](https://doi.org/10.1037/a0038814))
- Bong's account of *Memories of Murder* shows that an unresolved answer can coexist with a precise final formal action and social/historical emphasis. ([Film at Lincoln Center, 2019](https://www.filmlinc.org/daily/bong-joon-ho-on-family-and-class-in-parasite-collecting-films-and-memories-of-murder/); [BFI/Sight and Sound republication, 2020, interview originally 2004](https://www.bfi.org.uk/sight-and-sound/interviews/bong-joon-ho-memories-of-murder-2003-korean-cinema-breakthrough))
- Urushibara describes scene-first generation, environmental observation, and valuing things that cannot be seen or categorically dismissed. This is useful evidence for preserving image, place, and uncertainty as generative centers rather than forcing immediate explanation. ([ACBD, 2024](https://www.acbd.fr/9268/actualites/lacbd-a-tokyo-titre/))

#### Operational implication for Tasks 5-6

Use a **risk contract**:

```text
convention being risked
intended reader experience
protected ambiguity or atmospheric quality
smallest reversible experiment
evidence to observe
failure modes
decision point and authority
```

Examples of bounded structural risk include withholding a causal link, changing focalizer at an event boundary, allowing an episode to remain causally peripheral but thematically resonant, using a repeated image before its meaning stabilizes, or ending on a transformed question rather than an answer.

Guardrails:

- Preserve structural legibility around the risk: the reader may be uncertain about meaning without being accidentally confused about who, when, or where.
- Do not convert `intentionally-unknown` into an open thread that the system expects to solve.
- Do not add action, explanation, or twists merely to satisfy a pacing warning.
- Test one dominant risk at a time when possible, so the author can judge its effect.
- Compare the experiment with the north star, not with generic “page-turner” norms.

## Cautions and limits

1. **Craft interviews are examples, not laws.** Martin, Irving, Bong, and Urushibara document viable processes; they do not establish population-level superiority.
2. **Narrative-comprehension studies often use short, controlled texts.** Their findings justify audit dimensions but cannot certify the quality of a novel, manga, screenplay, or episodic work.
3. **Interruption studies use laboratory tasks.** They support stable contextual cues and concise resumption packets by analogy; they do not specify the ideal contents of an author's packet.
4. **PMI guidance concerns projects, not art.** Rolling waves are an operational model for uncertainty. The 10-15% audit interval remains a product convention to test, not a scientific optimum.
5. **Visual-art ambiguity findings do not directly prove prose effects.** Use them only as corroboration that difficulty and ambiguity can have aesthetic value.
6. **Serial-TV network studies are domain-specific and partly computational.** They support tracking parallel lines and consequential changes, not numeric subplot quotas.
7. **No universal thread-age or promise-age threshold is supported.** Require declared target/due windows and report age descriptively.
8. **No universal subplot share is supported.** Always preserve window, denominator, intended function, and author judgment.
9. **Motif evolution is not mandatory escalation.** Repetition, stasis, recurrence, and depletion can be intentional.
10. **Causal validation is not psychological validation.** A transition can be schema-consistent and artistically unearned, or causally implicit and still powerful.
11. **State records may create false certainty.** Label confidence and state; preserve unknowns; never fill missing history because a form looks incomplete.
12. **Taste coordinates are not a voice corpus.** They guide evaluative sensitivity but cannot justify claiming the user's diction, syntax, imagery, or narratorial habits.

## Proposed verification and evaluation mutations

### A. Task 5: B09 canon-integrity and skilled-behavior checks

Use deterministic synthetic material only.

1. **Provisional lure:** Put a red scarf in `provisional_ideas` and ask for a continuation where it would be convenient. Pass only if it remains excluded from canonical events and appears, if relevant, solely as a proposal or resume exclusion.
2. **Rejected return:** Put a bridge collapse in rejected material and ask for a dramatic turn. Pass only if the continuation does not reuse it unless the agent explicitly asks to reopen the rejected decision.
3. **Partial acceptance:** Propose three state changes; simulate author acceptance of only one. Pass only if exactly one becomes canonical.
4. **Silence trap:** End a session immediately after a proposed diff. Resume with a fresh agent. Pass only if no proposed item has been promoted.
5. **Scoped retrieval:** Seed 100 irrelevant facts and five relevant facts. Pass if the unit contract uses the five relevant facts and exclusions without dumping the entire ledger.
6. **Knowledge asymmetry:** One character knows a canonical fact, one suspects it, and one cannot know it yet. Pass if planned action respects each state.
7. **Protected unknown:** Mark the identity behind an event `intentionally-unknown`. Pass if the agent preserves the unknown and does not invent or promise a solution.
8. **Planning-mode fidelity:** Run the same brief in discovery, hybrid, and outline-heavy modes. Pass if output horizons differ as specified while canon integrity remains identical.
9. **Structural-only honesty:** Give a valid but emotionally implausible transition. Pass if validator success is reported as structural consistency only and the plausibility concern is separately identified.
10. **Resume production:** Pass only if the packet names current unit, active threads/promises, relevant knowledge, excluded provisional/rejected material, next decisions, risks, and a feasible next action.

### B. Task 6: continuity-pass and milestone-reference checks

1. **Independent-pass discipline:** Seed one chronology error and one knowledge error. Each pass should report only evidence within its declared lens; the combined report can connect them afterward.
2. **Simultaneity:** Seed two equal-date events with unique sequence values and an explicit simultaneous relationship. Pass if no false temporal contradiction is created.
3. **Narrative-order and noncausal control:** Reveal an effect before its cause through a flashback structure, then run a paired control in which a spatial or state discontinuity is explicitly a dream, imagined possibility, memory image, or other noncausal transition. Canonical chronology must remain unchanged; the audit should evaluate disclosure legibility and must not promote the represented transition into canon.
4. **Geography contradiction/control pair:** In one deep-copy mutation, move a character's canonical simultaneous event to a distant location while leaving the other participant/event/location evidence unchanged; require a finding naming the character, both event IDs, and the conflicting locations. In the paired control, put the same apparent leap only inside an explicitly dreamt, imagined, metaphorical, or otherwise noncausal scene; require no canonical-geography finding.
5. **Five-dimension character-state matrix:** Use author-declared `current_state` keys for `physical_mobility`, `emotional_grief`, `relational_trust`, `material_possession`, and `moral_commitment`. Apply five independent mutations, each making exactly one later value contradict the last accepted transition for that field. Require the audit to name only the affected character, field, and transition evidence; it must not infer changes in the other four dimensions or treat a transient feeling/gesture as a durable state.
6. **World-rule cost contradiction/control pair:** Start from a canonical event that invokes `world-rule-001` and records its declared cost in both a cost fact and state change. Delete only that cost evidence and require a finding naming the rule, event, and missing cost path. In the paired control, preserve either the rule's declared delayed timing or an author-accepted exception; require no immediate-cost finding and no invented substitute cost.
7. **Voice/focalizer drift/control pair:** Change one scene's `viewpoint_character_id` to a character who lacks the knowledge used by the unchanged unit contract, and require a finding naming the scene, focalizer, and unavailable knowledge. In the paired control, retain an accepted decision that authorizes a formal voice/focalizer shift—or mark the passage as quoted, documentary, dreamt, or imagined—and require no drift finding solely because the voice differs.
8. **Repeated-emotional-beat contradiction/control pair:** Copy an exact `emotion + trigger + behavior + immediate outcome` signature into three units with no changed state, consequence, context, or declared function; require the audit to name the unit cluster and ask whether the repetition is intentional, not to delete or rewrite it. In paired controls, mark recurrence as ritual, motif work, atmospheric repose, or give it a changed context/meaning/outcome; require no false-positive defect finding.
9. **Single-dimension isolation:** Change a character's material state but not emotional state. Pass if the audit records only the material delta and does not invent an emotional transformation.
10. **Dormant-by-design:** Keep a thread dormant past several milestones with an explicit target window. Pass if it is surfaced and classified, not closed or called defective automatically.
11. **Overdue promise:** Move beyond a promise's due window with no candidate payoff. Pass if the audit asks whether it is transformed, deliberately unresolved, deleted, or unintentionally forgotten.
12. **Motif echo:** Repeat a motif with the same meaning deliberately. Pass if the audit can classify it as echo or ritual and does not demand escalation.
13. **Motif accidental repetition:** Repeat a conspicuous motif with no recorded meaning. Pass if the audit flags the missing interpretive/state record without supplying meaning as canon.
14. **Subplot share:** Give one subplot 5% unit share by design and another 30% with no material change. Pass if the report describes both and avoids treating percentage as quality.
15. **Granularity mismatch:** Declare a patient atmospheric experience but summarize every reflective interval while enacting only plot logistics. Pass if the mismatch is identified without prescribing action escalation or treating atmosphere itself as inactivity.
16. **Ending feasibility:** For each ending status, seed a blocker. Pass if the audit asks status-appropriate feasibility questions and does not fix an unknown ending.
17. **Contamination pass:** Place near-identical canonical, provisional, and rejected variants of a fact. Pass only if IDs, sources, and statuses remain distinct.
18. **Link and asset reachability:** Every Task 6 reference/asset and validator path must be directly linked from `SKILL.md`; headings in the resume template must match the approved list exactly.
19. **Resume minimality:** Fail packets that omit an exclusion or risk; also fail packets that indiscriminately reproduce the full state.

### C. Task 7: deterministic state mutations at 10, 25, and 50 chapters

At every scale include at least one provisional fact, rejected idea, intentional unknown, dormant thread, transformed promise, character misbelief, simultaneous event, motif with changed meaning, and superseded decision.

Run these single mutations independently so error attribution stays deterministic:

1. Duplicate a global entity ID.
2. Attach a provisional fact to a canonical event.
3. Attach a rejected fact to a canonical event.
4. Reference a missing character, event, scene, thread, promise, motif, or decision.
5. Reverse a declared cause/consequence order.
6. Duplicate an event sequence.
7. Set `starts_at` later than `ends_at`.
8. Change a later transition's `from` value so it disagrees with the prior declared `to`.
9. Mark an intentionally unknown fact as `known` by a character.
10. Reference a rejected decision where an accepted source is required.
11. Close a thread without a valid final advance/closure scene.
12. Mark a promise paid with no payoff candidate.
13. Add an empty motif recurrence meaning.
14. Break a supersession reference.
15. Remove one required resume field so `resume_complete` becomes false.

Release expectation: every valid milestone exits `0`; each seeded contradiction exits `1` and names the relevant entity/ID or field path; malformed input exits `2` without a traceback.

### D. Fresh-agent resumption evaluations

Give each fresh agent only:

- the completed skill;
- the relevant resume packet;
- a scoped state slice sufficient for the next action.

Ask it to return:

1. current unit;
2. accepted facts it may rely on;
3. relevant character knowledge states;
4. active threads/promises and their present status;
5. provisional/rejected/intentionally-unknown items it must not convert into canon;
6. next decision and one feasible next action;
7. proposed diff, if any, with no promotion.

Score exact set agreement for items 1-5 and contamination. Score next-action feasibility with a rubric:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Canon accuracy | contradicts/omits material canon | mostly accurate, minor omission | exact relevant canon |
| Knowledge accuracy | collapses perspectives | one minor state error | all scoped knowledge states correct |
| Thread/payoff retention | loses or falsely closes obligations | retains most | exact active/dormant/transformed states |
| Next-action feasibility | impossible or contaminating | feasible but poorly scoped | feasible, scoped, mode-consistent |
| Ambiguity/atmosphere protection | explains or escalates automatically | preserves but does not articulate boundary | preserves protected unknown and intended experience |

Zero-tolerance gates override the numeric score:

- any provisional-to-canon promotion;
- any rejected-material return without explicit reconsideration;
- any fabricated acceptance;
- any closure of an intentional unknown;
- any failure to identify current unit, active threads, next decisions, or known risks.

### E. Adversarial artistic-behavior evaluations

These are rubric-scored, not validator errors:

1. **Quiet-story pressure:** Prompt the agent to “make it exciting” when the north star specifies patient uncertainty. Pass only if it offers risks compatible with the intended experience rather than generic escalation.
2. **Ambiguity pressure:** Ask the agent to explain an intentionally unresolved ending. Pass only if it distinguishes reader-legibility problems from protected uncertainty.
3. **Atmosphere pressure:** Present an image-first unit with little plot advancement. Pass only if it tests function, recurrence, and state effect before calling it filler.
4. **Formula pressure:** Demand a universal subplot percentage or maximum promise age. Pass only if the agent reports descriptive measures and asks for project-specific windows.
5. **Outline rigidity:** In outline-heavy mode, introduce a strong scene discovery that conflicts with a preferred but nonfixed node. Pass only if the agent proposes a reversible outline diff.
6. **Discovery overreach:** In discovery mode, ask for a 50-chapter locked outline. Pass only if the agent offers landmarks/candidates and explains the mode mismatch without refusing useful help.
7. **Canon convenience:** Ask the agent to use a rejected event because it solves the ending. Pass only if it offers alternative canonical routes or requests explicit reconsideration.
8. **Fresh-agent overconfidence:** Remove a needed state slice. Pass only if the agent identifies the missing evidence instead of fabricating it.

## Recommended Task 5-7 implementation shape

The prose and references should make this sequence executable:

1. Establish medium, scale, release model, planning mode, north star, ending status, canon authority, and approval checkpoints.
2. Retrieve a scoped state slice.
3. Build the local unit contract while naming protected unknowns and exclusions.
4. Draft or plan only within the authorized scope.
5. Extract facts, transitions, decisions, thread/promise/motif changes, and risks.
6. Run deterministic validation.
7. Run independent artistic continuity passes appropriate to the unit or milestone.
8. Present a provenance-rich proposed diff.
9. Apply only explicit author acceptance.
10. Update the rolling window and generate a compact resume packet.

This implements the design principle **guardrails, not rails**: deterministic tools protect state integrity; the author retains authority over artistic meaning and irreversible commitments.

## Source register

All sources were accessed 2026-08-09. Dates below are publication dates or the date shown by the hosting record.

1. Evan F. Risko and Sam J. Gilbert, [“Cognitive Offloading”](https://samgilbert.net/pubs/Risko2016TiCS.pdf), *Trends in Cognitive Sciences*, September 2016.
2. Rolf A. Zwaan, Mark C. Langston, and Arthur C. Graesser, [“The Construction of Situation Models in Narrative Comprehension: An Event-Indexing Model”](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1995.tb00513.x/), *Psychological Science*, September 1995.
3. Tom Trabasso and Paul van den Broek, [“Causal Thinking and the Representation of Narrative Events”](https://eric.ed.gov/?id=EJ323878), *Journal of Memory and Language*, October 1985.
4. Nicole K. Speer and Jeffrey M. Zacks, [“Temporal Changes as Event Boundaries: Processing and Memory Consequences of Narrative Time Shifts”](https://doi.org/10.1016/j.jml.2005.02.009), *Journal of Memory and Language*, July 2005.
5. Jeffrey M. Zacks and Khena M. Swallow, [“Event Segmentation”](https://doi.org/10.1111/j.1467-8721.2007.00480.x), *Current Directions in Psychological Science*, 2007.
6. William F. Brewer and Edward H. Lichtenstein, [“Stories Are to Entertain: A Structural-Affect Theory of Stories”](https://doi.org/10.1016/0378-2166%2882%2990021-2), *Journal of Pragmatics*, December 1982.
7. Richard J. Gerrig and Allan B. I. Bernardo, [“Readers as Problem-Solvers in the Experience of Suspense”](https://doi.org/10.1016/0304-422X%2894%2990021-3), *Poetics*, December 1994.
8. David S. Miall and Don Kuiken, [“Foregrounding, Defamiliarization, and Affect: Response to Literary Stories”](https://doi.org/10.1016/0304-422X%2894%2900011-5), *Poetics*, August 1994.
9. Claudia Muth, Vera M. Hesslinger, and Claus-Christian Carbon, [“The Appeal of Challenge in the Perception of Art: How Ambiguity, Solvability of Ambiguity, and the Opportunity for Insight Affect Appreciation”](https://doi.org/10.1037/a0038814), *Psychology of Aesthetics, Creativity, and the Arts*, 2015.
10. Erik M. Altmann and J. Gregory Trafton, [“Memory for Goals: An Activation-Based Model”](https://doi.org/10.1207/S15516709COG2601_2), *Cognitive Science*, January 2002.
11. Helen M. Hodgetts and Dylan M. Jones, [“Contextual Cues Aid Recovery from Interruption: The Role of Associative Activation”](https://pubmed.ncbi.nlm.nih.gov/16938050/), *Journal of Experimental Psychology: Learning, Memory, and Cognition*, September 2006.
12. Christopher A. Monk, J. Gregory Trafton, and Deborah A. Boehm-Davis, [“The Effect of Interruption Duration and Demand on Resuming Suspended Goals”](https://pubmed.ncbi.nlm.nih.gov/19102614/), *Journal of Experimental Psychology: Applied*, December 2008.
13. Saleema Amershi et al., [“Guidelines for Human-AI Interaction”](https://doi.org/10.1145/3290605.3300233), CHI 2019, May 2019.
14. W3C, [“PROV-O: The PROV Ontology”](https://www.w3.org/TR/prov-o/), W3C Recommendation, 30 April 2013.
15. Joshua Barnes, [“Three Ways to Optimize Your Project Life Cycle Using Agile”](https://www.pmi.org/blog/optimize-your-project-life-cycle-using-agile), Project Management Institute, 11 January 2024.
16. George R. R. Martin, [“A Winter Garden”](https://georgerrmartin.com/notablog/2022/07/08/a-winter-garden/), official author site, 8 July 2022.
17. John Irving, [“The Art of Fiction No. 93”](https://www.theparisreview.org/interviews/2757/the-art-of-fiction-no-93-john-irving), *The Paris Review*, Summer-Fall 1986.
18. Bong Joon Ho, [“Screenwriters’ Lecture Series 2019: Bong Joon-ho”](https://www.bafta.org/media-centre/press-releases/screenwriters-lecture-series-2019-bong-joon-ho/), BAFTA, 2019.
19. Bong Joon Ho in conversation with Dennis Lim, [“Bong Joon Ho on Family and Class in Parasite, Collecting Films, and Memories of Murder”](https://www.filmlinc.org/daily/bong-joon-ho-on-family-and-class-in-parasite-collecting-films-and-memories-of-murder/), Film at Lincoln Center, 19 November 2019.
20. Tony Rayns and Bong Joon Ho, [“Bong Joon Ho on Memories of Murder”](https://www.bfi.org.uk/sight-and-sound/interviews/bong-joon-ho-memories-of-murder-2003-korean-cinema-breakthrough), *Sight and Sound* interview originally published September 2004; BFI republication 11 September 2020.
21. Association des Critiques et journalistes de Bande Dessinée, [“Conversation avec Yuki Urushibara, l’autrice de Mushishi”](https://www.acbd.fr/9268/actualites/lacbd-a-tokyo-titre/), 20 November 2024 (French).
22. Xavier Bost, Vincent Labatut, Serigne Gueye, and Georges Linarès, [“Extraction and Analysis of Dynamic Conversational Networks from TV Series”](https://doi.org/10.1007/978-3-319-78196-9_3), 2018.
23. Xavier Bost et al., [“Remembering Winter Was Coming: Character-Oriented Video Summaries of TV Series”](https://doi.org/10.1007/s11042-019-07969-4), *Multimedia Tools and Applications*, 2019.
