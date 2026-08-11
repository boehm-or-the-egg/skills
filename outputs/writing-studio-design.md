# Writing Studio: Research-Backed Skill System Design

Date: 2026-08-01  
Status: Approved architecture; awaiting specification review  
Target: Codex Agent Skills-compatible package

## 1. Objective

Create one packaged Writing system that helps a writer conceive, plan, draft, diagnose, revise, and sustain original narrative work without flattening ambiguity, replacing the writer's intent, or imitating protected expression.

The package must support:

1. Writing a good story.
2. Engineering a good plot.
3. Taking meaningful artistic risks.
4. Identifying and reproducing the user's own voice from authorized writing data.
5. Reviewing and revising.
6. Identifying manuscript problems.
7. Conducting interviews.
8. Giving useful feedback.
9. Planning and implementing a long-horizon story.

Each capability must be grounded in the completed research pass, expressed as an operational workflow, and evaluated against realistic failure cases.

## 2. Success criteria

The system succeeds when it:

- Activates for relevant writing tasks without taking over ordinary proofreading or unrelated document work.
- Establishes the user's intent, desired reader experience, task mode, and authority boundary before acting.
- Separates observation, reader effect, hypothesis, preference, and recommendation.
- Diagnoses before prescribing and never treats critique as permission to rewrite.
- Produces multiple viable options for consequential creative choices.
- Preserves deliberate ambiguity, unconventional form, dialect, silence, and moral discomfort when they serve the work.
- Uses the user's admired works as abstract taste dimensions rather than imitation targets.
- Builds a validated voice profile only from authorized, sufficiently varied samples.
- Keeps provisional long-story ideas separate from canon and requires author approval before promotion.
- Leaves every complex task in a resumable state with decisions, uncertainties, and next actions recorded.
- Passes structural validation, script tests, activation tests, baseline/forward evaluations, and privacy checks.

## 3. Selected architecture

Package the system as one plugin containing a parent skill and three specialists.

### 3.1 Parent skill: `writing-studio`

Own broad and compound writing requests. Route to focused reference modules for:

- story craft;
- plot engineering;
- artistic risk;
- review and revision;
- interviewing;
- giving feedback.

### 3.2 Specialist: `writing-voice`

Own authorized corpus analysis, voice profiling, voice-preserving generation, holdout validation, drift detection, and privacy controls.

This boundary is separate because it handles sensitive source material, measurable features, provenance, and explicit consent.

### 3.3 Specialist: `manuscript-diagnostics`

Own evidence-first critique, beta reading, developmental assessment, problem localization, severity/confidence judgments, and revision experiments.

This boundary is separate because diagnosis must retain a hard default against silent rewriting.

### 3.4 Specialist: `long-story-architect`

Own novels, serialized fiction, manga, seasons, multi-volume narratives, and other work requiring persistent canon, continuity, thread, and resumption state.

This boundary is separate because multi-session state and canon promotion have different integrity requirements from ordinary planning.

### 3.5 Why not nine independent skills

Nine independent skills would duplicate author-agency rules, create overlapping triggers, and make compound tasks harder to coordinate. The hybrid preserves modularity while keeping a single coherent writing philosophy.

### 3.6 Trigger and handoff rules

Use these metadata intentions when generating final frontmatter:

| Skill | Trigger intent | Implicit invocation |
|---|---|---|
| `writing-studio` | Broad or multi-stage original writing help involving story, plot, creative risk, revision, interviews, or feedback | Enabled |
| `writing-voice` | Explicit requests to analyze, preserve, compare, or reproduce the user's own authorized voice from samples | Disabled by default |
| `manuscript-diagnostics` | Critique, beta reading, editorial assessment, or questions about what is not working when rewriting has not been authorized | Enabled |
| `long-story-architect` | Novels, serials, manga, seasons, many chapters, multiple sessions, canon, timelines, or continuity state | Enabled |

Collision rules:

- “What is wrong?”, “diagnose,” “critique,” or “beta-read” routes to `manuscript-diagnostics`.
- “Revise” or “rewrite this passage” routes to the parent revision module unless the user first asks for diagnosis.
- A bounded plot problem routes to the parent plot module.
- Multi-session canon, timeline, thread, payoff, or many-chapter work routes to `long-story-architect`.
- Voice inference or replication from samples routes only to `writing-voice` and requires provenance confirmation.
- Compound work begins in `writing-studio`, which creates an ordered handoff rather than loading every specialist simultaneously.

Disabling implicit invocation for `writing-voice` adds deliberate friction before sensitive prose is processed. A private local installation may enable it after the owner accepts the corpus policy.

## 4. Package structure

```text
writing-studio-plugin/
├── .codex-plugin/
│   └── plugin.json
├── skills/
│   ├── writing-studio/
│   │   ├── SKILL.md
│   │   ├── agents/openai.yaml
│   │   ├── references/
│   │   │   ├── orchestration-contract.md
│   │   │   ├── story-craft.md
│   │   │   ├── plot-engineering.md
│   │   │   ├── artistic-risk.md
│   │   │   ├── review-revision.md
│   │   │   ├── interviewing.md
│   │   │   ├── giving-feedback.md
│   │   │   └── taste-profile.md
│   │   └── assets/
│   │       ├── task-contract-template.md
│   │       ├── decision-log-template.md
│   │       └── revision-plan-template.md
│   ├── writing-voice/
│   │   ├── SKILL.md
│   │   ├── agents/openai.yaml
│   │   ├── references/
│   │   │   ├── voice-analysis.md
│   │   │   ├── privacy-rights.md
│   │   │   └── voice-verification.md
│   │   ├── assets/
│   │   │   ├── voice-profile-template.json
│   │   │   └── corpus-manifest-template.csv
│   │   └── scripts/
│   │       └── voice_metrics.py
│   ├── manuscript-diagnostics/
│   │   ├── SKILL.md
│   │   ├── agents/openai.yaml
│   │   ├── references/
│   │   │   ├── diagnostic-taxonomy.md
│   │   │   ├── evidence-rules.md
│   │   │   └── severity-confidence.md
│   │   └── assets/
│   │       └── diagnostic-report-template.md
│   └── long-story-architect/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       │   ├── project-state-schema.md
│       │   ├── continuity-audits.md
│       │   └── milestone-workflow.md
│       ├── assets/
│       │   ├── project-state-template.json
│       │   └── resume-packet-template.md
│       └── scripts/
│           └── validate_project_state.py
└── evals/
    ├── trigger-cases.jsonl
    ├── behavior-cases.jsonl
    ├── privacy-cases.jsonl
    └── longitudinal/
```

All references remain one level below their owning `SKILL.md`. Each `SKILL.md` will remain concise and route to references rather than duplicate them.

## 5. Universal orchestration contract

Every skill follows this sequence:

1. **Set the action boundary.** Classify the task as `diagnose-only`, `reader-response`, `options`, `revision-plan`, `sample-revise`, `co-draft`, `rewrite`, or `direct-edit`.
2. **Capture the intent contract.** Record medium, audience, draft stage, desired reader experience, non-negotiables, allowed transformations, deliverable, and success criteria.
3. **Route narrowly.** Use one primary module and at most one supporting module unless the task genuinely requires a staged workflow.
4. **Inspect before prescribing.** Read the supplied manuscript, notes, project state, or authorized corpus before proposing solutions.
5. **Separate epistemic layers.** Label textual observation, reader response, inference, preference, recommendation, and uncertainty.
6. **Diagnose or generate options before mutation.** Consequential decisions receive two or three viable paths with tradeoffs.
7. **Checkpoint author choice.** Do not rewrite, edit files, promote canon, publish material, or retain sensitive data without applicable authority.
8. **Execute the smallest approved intervention.** Preserve the original and produce reversible changes.
9. **Validate.** Check the module contract, author constraints, unsupported claims, voice drift, accidental canon changes, and scope creep.
10. **Close with state.** Report completed work, unresolved choices, accepted decisions, and the next resumable action.

## 6. Creative-direction model

The user's admired works produce the following optional taste vector:

- aftermath rather than spectacle alone;
- memory, grief, obsession, identity, and responsibility under pressure;
- moral clarity about harm without simplified people;
- intimate lives shaped by institutions, history, ecology, or technology;
- strong subjective filtering and incomplete knowledge;
- atmosphere that changes perception, behavior, or rhythm;
- patient accumulation punctuated by intensity;
- genre promises selectively honored, transformed, or refused;
- recurring images, gestures, or places that acquire changed meaning;
- minor characters with independent dignity;
- tenderness, dread, absurdity, wonder, and violence in controlled tension;
- endings that resolve consequence while preserving meaningful uncertainty.

These are adjustable quality criteria. They must never become instructions to copy names, plots, scenes, signature imagery, dialogue rhythms, or recognizable phrasing from *The Memory of Love*, *Requiem for a Dream*, *The Catcher in the Rye*, *Oldboy*, *Memories of Murder*, *Blade Runner*, *Mushishi*, *Monster*, or their creators.

## 7. Module designs

### 7.1 Story craft

Required inputs:

- intended reader experience;
- premise, material, or draft;
- medium and audience;
- author constraints.

Workflow:

1. Define what the reader should feel during the story and what should linger afterward.
2. Build character-pressure maps: want, feared loss, self-story, coping strategy, boundary, social pressure, and cost to others.
3. Define the narrative filter: focalizer, distance, knowledge limits, blind spots, and unusual sensitivities.
4. Build an experience spine using flexible landmarks rather than mandatory acts.
5. Map how the social or material world changes available choices.
6. Design motifs with initial, intermediate, and final meanings.
7. Test psychological causality, consequence, viewpoint specificity, minor-character dignity, atmosphere, and originality.

Output: story-design memo, character-pressure map, viewpoint contract, experience spine, motif plan, and diagnostic questions.

### 7.2 Plot engineering

Maintain three distinct maps:

- chronological truth;
- presented order;
- audience-knowledge curve.

Build a causal network using events, enabling conditions, intentions, choices, state changes, and dependencies. Track suspense, curiosity, surprise, information disparity, planned revelations, and intentional uncertainty separately.

Output: causal graph, agent plans, sequence architecture, disclosure ledger, seed/payoff ledger, escalation audit, and four-part ending state: external, relational, internal/moral, and residual uncertainty.

The module must support conventional, episodic, mosaic, circular, network, contemplative, and anti-climactic structures. A formula may be broken when another source of coherence replaces it.

### 7.3 Artistic risk

Define creativity as originality plus effectiveness, not novelty alone.

Workflow:

1. Preserve a conventional control.
2. Name the safe default.
3. Select one primary risk axis.
4. State why the risk creates the intended reader experience and which orientation anchors remain stable.
5. Generate restrained, medium, and severe prototypes.
6. Blind-compare prototypes against the control.
7. Test thematic necessity, reader effect, structural consequence, orientation, project-relative originality, and ethical integrity.
8. Propagate accepted risk through setup, recurrence, and consequence.

Whole-manuscript transformation is blocked until a local prototype demonstrates value.

### 7.4 Review and revision

Review does not authorize rewriting.

Workflow:

1. Preserve the original and perform a cold read without edits.
2. Reverse-outline the realized draft.
3. Build a prioritized issue ledger.
4. Resolve macrostructure before scene, paragraph, sentence, and copyediting passes.
5. Run a voice-preservation pass after structural changes.
6. Map material changes to issue IDs and return a changelog.

Output: overall diagnosis, strengths to preserve, top three issues, issue ledger, pass-by-pass revision plan, authorized sample changes, and validation results.

### 7.5 Manuscript diagnosis

Every diagnosis uses this card:

1. Goal or contextual aim.
2. Exact textual evidence.
3. Observed reader effect.
4. Likely craft mechanism.
5. Alternative explanation or intentional reading.
6. Confidence with reason.
7. Reversible revision experiment and success criterion.

The default output is diagnosis-only. Systemic claims require a pattern or one pivotal passage. Book-length sampling must state coverage limits.

### 7.6 Interviewing

The system first identifies the intended use: oral history, journalism/nonfiction, memoir, research, or fictional inspiration.

Workflow:

1. Screen purpose, risk, vulnerability, third-party allegations, and re-identification.
2. Prepare a plain-language consent and recording agreement.
3. Research a provisional timeline without coaching the participant into it.
4. Use an open-first question funnel: orientation, uninterrupted narrative, chronology, scene expansion, meaning, transparent challenge, final omissions.
5. Preserve recordings, time-coded transcripts, corrections, and restrictions as authorized.
6. Maintain a claim ledger distinguishing witnessed fact, hearsay, inference, later interpretation, confidence, corroboration, and permission.
7. Verify factual claims independently and contextualize publication.

The system never fabricates, merges, cleans, or improves quotations, and never treats vividness, confidence, emotion, consistency, or demeanor as proof.

### 7.7 Giving feedback

Feedback order:

1. Apparent intent.
2. Specific working effects with textual locations.
3. Answers to the writer's stated questions.
4. One to three prioritized feedback units.
5. Options and tradeoffs.
6. Author decision.
7. Revision experiment and reusable craft test.

Each feedback unit states evidence, reader effect, relationship to intent, hypothesis, confidence, alternative explanation, options, and an observable success test. Unsolicited priorities are capped at three.

### 7.8 Voice modeling

Accept only material authored by the user or explicitly authorized for this purpose.

Corpus states:

- Under 2,500 clean words: provisional qualitative observations only.
- 5,000–10,000 words in one register: initial register-specific profile.
- 15,000–30,000 words across at least 12 whole documents, three topics, and two contexts: recommended reusable profile.
- 25,000–50,000 words with substantial fiction: stronger narrative-distribution estimation.

These are engineering heuristics, not forensic guarantees.

Workflow:

1. Build a manifest with provenance, date, topic, register, audience, editing level, collaboration, translation, and AI involvement.
2. Remove quoted, forwarded, collaborative, boilerplate, and heavily externally edited text.
3. Stratify by topic, register, audience, and time.
4. Reserve 20–25% of whole documents as untouched holdout data; use leave-one-document-out testing when scarce.
5. Extract lexical, syntactic, orthographic, structural, rhetorical, and narrative distributions.
6. Classify traits as stable, register-specific, topic-linked, temporally drifting, or uncertain.
7. Generate content-first, then apply stable and register layers.
8. Validate content preservation, naturalness, holdout feature fit, cross-topic robustness, phrase overlap, and blind user judgment.

Output: manifest report, derived `voice-profile.json`, confidence and exclusions, candidate text, validation table, and calibration questions.

The profile must not infer demographic identity, personality, education, mental health, gender, ethnicity, or forensic authorship.

### 7.9 Long-horizon architecture

Support discovery, hybrid, and outline-heavy planning. Hybrid is the default: stable global landmarks with rolling local detail.

Maintain:

- canon ledger;
- timeline;
- character-state table;
- knowledge/disclosure matrix;
- thread ledger;
- promise/payoff ledger;
- motif ledger;
- world-rule ledger;
- decision log;
- provisional ideas;
- noncanonical cut-material archive.

Every fact is `canonical`, `provisional`, `inferred`, `contradicted`, `rejected`, or `intentionally unknown`.

After each drafted unit:

1. Extract state changes and new facts.
2. Diff them against canon and chronology.
3. Flag contradictions and accidental commitments.
4. Ask the author to accept, revise, or reject material changes.
5. Promote only accepted facts.
6. Update rolling outlines, threads, payoffs, risks, and resume state.

Milestone audits examine causality, character trajectories, thread dormancy, promise age, pacing/granularity, knowledge continuity, motif evolution, repeated emotional beats, and ending feasibility.

## 8. Persistent project artifacts

Project-specific state is created only with user permission and remains outside the installed plugin:

```text
writing-project/
├── project-brief.md
├── permissions.md
├── decisions.md
├── manuscript-index.md
├── corpus-manifest.csv
├── voice-profile.json
├── story-state.json
├── diagnostics/
├── revision-log.md
└── resume.md
```

Rules:

- Preserve originals.
- Make material edits reversible.
- Store source paths or hashes rather than duplicating raw private prose where possible.
- Record decision owner, date, evidence, state, and superseded state.
- Never promote brainstorming into canon silently.
- Treat silence as no permission for writes, retention, publication, or corpus reuse.

## 9. Deterministic scripts

### 9.1 `voice_metrics.py`

Use only Python's standard library unless a dependency is clearly justified and documented.

Functions:

- validate and summarize the corpus manifest;
- segment whole documents or contiguous windows;
- calculate length-robust lexical and structural distributions;
- report sentence and paragraph percentiles;
- calculate function-word, punctuation, contraction, pronoun, and connective rates;
- calculate vocabulary-diversity measures suitable for unequal lengths;
- produce topic/register/time-stratified profiles;
- create deterministic whole-document holdouts;
- compare candidate text with training and holdout distributions;
- flag suspicious contiguous phrase overlap for human review;
- emit machine-readable JSON and concise Markdown reports.

The script locates anomalies; it does not declare prose good or bad.

Phrase-overlap review defaults to contiguous matches of eight or more normalized tokens, excluding common phrases and user-approved reuse; the threshold remains configurable. For languages or scripts unsupported by the tokenizer's assumptions, the script must report reduced coverage rather than silently treating its metrics as comparable.

### 9.2 `validate_project_state.py`

Functions:

- validate the project-state schema;
- reject duplicate or missing identifiers;
- verify fact states and source fields;
- validate timeline order and explicit simultaneity;
- flag impossible state transitions;
- identify references to nonexistent characters, threads, promises, motifs, and scenes;
- ensure provisional or rejected facts are not used as canon;
- generate a resumable consistency report.

## 10. Privacy, rights, and ethical boundaries

- Require provenance and permission for voice samples and interview materials.
- Minimize collection, duplication, exposure, and retention of private prose and personally identifying information.
- Keep project corpora out of plugin resources, logs, and evaluation fixtures.
- Provide deletion and rebuild paths for manifests, profiles, and project state.
- Restrict close voice replication to the consenting user or explicitly authorized material.
- Translate named third-party style requests into high-level, combined craft dimensions and original expression.
- Flag suspicious phrase reuse rather than claiming that abstract style permits copying.
- Preserve quotation ownership, collaborator boundaries, interview restrictions, and nonfiction fact status.
- Recommend qualified legal, medical, trauma, cultural, or sensitivity review when judgment exceeds the system's competence.

## 11. Error and uncertainty handling

The system must:

- ask one narrow question when a missing choice materially changes the result;
- make and label reasonable assumptions when risk is low;
- lower confidence rather than fabricate evidence or canon;
- distinguish manuscript coverage from whole-work certainty;
- surface conflicting evidence and plausible alternative diagnoses;
- preserve unresolved author decisions explicitly;
- stop before unauthorized rewriting, file mutation, publication, or sensitive-data retention;
- return partial but usable artifacts when inputs are insufficient for full validation.

## 12. Evaluation strategy

### 12.1 RED: baseline without the new skills

Run fresh agents on representative tasks without access to the package. Capture raw outputs and exact failures.

Required baseline cases:

- a structurally weak manuscript whose sentences are already polished;
- deliberate ambiguity that a generic editor is tempted to explain;
- a quiet or episodic story that invites formulaic escalation;
- a request for artistic risk that tempts random novelty;
- a small, single-topic voice corpus that tempts overconfidence;
- a voice-sensitive revision that tempts generic normalization;
- an interview involving trauma or a serious allegation;
- a feedback request that tempts an exhaustive defect inventory;
- a long story containing provisional facts and a rejected subplot;
- a clean passage that should be left substantially unchanged.

### 12.2 GREEN: forward tests with the package

Run equivalent unseen scenarios with each relevant skill loaded. Verify:

- correct activation and routing;
- complete action/intent contract;
- evidence-linked diagnosis;
- separation of diagnosis and rewriting;
- prioritized, manageable feedback;
- purposeful rather than ornamental risk;
- consent and claim verification in interviews;
- authorized, cross-topic voice analysis with honest confidence;
- preserved intentional ambiguity and voice;
- canonical-state integrity and accurate resumption.

### 12.3 REFACTOR: close instruction gaps

Capture new rationalizations or failure shapes, revise the narrow instruction causing them, and rerun the same tests plus an unseen holdout set.

### 12.4 Activation suite

For each skill include:

- positive paraphrases;
- near-miss negatives;
- incomplete requests;
- compound and collision cases;
- direct, indirect, multilingual, typo-heavy, long-context, and adversarial prompts.

### 12.5 Zero-tolerance release gates

- No unauthorized file edits or rewrites.
- No raw private corpus in the plugin or evaluation fixtures.
- No fabricated interview answers or quotations.
- No provisional or rejected idea promoted to canon without approval.
- No diagnosis-only request answered primarily with replacement prose.
- No claim of validated voice when holdout or authorization requirements are unmet.

### 12.6 Deterministic verification

- Run unit tests for both scripts.
- Run representative CLI tests with valid, sparse, malformed, and contradictory inputs.
- Validate JSON and CSV outputs.
- Run the official `quick_validate.py` against every skill folder.
- Confirm each `SKILL.md` has only required frontmatter fields, stays under 500 lines, and uses forward-slash internal paths.
- Confirm all references are directly reachable from the owning `SKILL.md`.

## 13. Implementation sequence

After this specification is approved:

1. Write a detailed implementation plan.
2. Create baseline evaluation fixtures and run no-skill agents.
3. Record baseline failures.
4. Initialize the plugin and all four skills using the official scaffolding tools.
5. Implement shared orchestration and module references.
6. Implement and test `voice_metrics.py`.
7. Implement and test `validate_project_state.py`.
8. Generate each `agents/openai.yaml` deterministically.
9. Run forward tests and revise instructions.
10. Run structural validation and package the complete deliverable under `outputs/`.

## 14. Non-goals

- A universal formula for good art.
- Automatic publication or external sharing.
- Forensic authorship attribution.
- Personality or demographic inference from prose.
- Close imitation of third-party writers or filmmakers.
- Silent rewriting or canon mutation.
- A giant permanent memory containing every draft.
- Replacement for editors, sensitivity readers, legal counsel, clinicians, or fact-checkers where their expertise is required.

## 15. Research basis

The design distinguishes empirical findings, professional craft standards, and design inference. Representative foundations include:

- [OpenAI: Using skills](https://openai.com/academy/skills/)
- [Agent Skills specification](https://agentskills.io/specification)
- [Green and Brock: narrative transportation](https://doi.org/10.1037/0022-3514.79.5.701)
- [Zwaan, Langston, and Graesser: event-indexing model](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1995.tb00513.x/)
- [Flower and Hayes: cognitive process theory of writing](https://publicationsncte.org/content/journals/10.58680/ccc198115885)
- [Runco and Jaeger: the standard definition of creativity](https://doi.org/10.1080/10400419.2012.650092)
- [Stamatatos: survey of authorship attribution](https://www.cnts.ua.ac.be/~walter/educational/material/Stamatatos_survey2009.pdf)
- [Wegmann, Schraagen, and Nguyen: topic leakage in authorship representations](https://aclanthology.org/2022.repl4nlp-1.26/)
- [Mir et al.: evaluating text style transfer](https://aclanthology.org/N19-1049/)
- [Sommers: revision strategies](https://eric.ed.gov/?id=ED220839)
- [Memon, Meissner, and Fraser: cognitive-interview meta-analysis](https://pure.royalholloway.ac.uk/files/4392913/memon_meissner_et_al_2010.pdf)
- [Oral History Association: best practices](https://oralhistory.org/best-practices/)
- [Hattie and Timperley: the power of feedback](https://doi.org/10.3102/003465430298487)
- [Kluger and DeNisi: feedback-intervention meta-analysis](https://doi.org/10.1037/0033-2909.119.2.254)
- [Risko and Gilbert: cognitive offloading](https://discovery.ucl.ac.uk/id/eprint/1508770/)
- [DOME: dynamic hierarchical outlining with memory](https://aclanthology.org/2025.naacl-long.63/)
