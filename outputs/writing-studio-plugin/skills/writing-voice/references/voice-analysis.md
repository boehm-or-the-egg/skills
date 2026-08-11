# Voice Analysis Protocol

Use this protocol to turn an authorized corpus into evidence-bound, revisable observations.

## 1. Audit before opening files

1. Inspect the manifest without opening source documents.
2. Require an authorization value and an explicit modeling purpose for every included row.
3. Check `include`, collaborators, translation, AI involvement, editing level, date, topic, register, audience, and context.
4. Exclude rows marked out. Quarantine third-party passages, quotations, heavy editing, uncertain authorship, translation, collaboration, or substantial AI involvement until their contribution and permission are clear.
5. Detect duplicate and near-duplicate documents. Keep one measurement copy or mark the dependency; do not let repetition masquerade as consistency.
6. Record every exclusion or quarantine reason before measurement.

## 2. Split and stratify

1. Split training and holdout by whole document before measuring anything. Never make a sentence-level random split or use holdout content to construct the training profile.
2. Preserve strata for register, topic, date/time, audience, and context. Keep a small stratum uncertain instead of deceptively pooling it into a global pattern.
3. Treat corpus tiers as engineering heuristics:
   - Below 5,000 words: provisional/exploratory.
   - 5,000–14,999 words: register-specific; make only a narrower statement when diversity is weak.
   - At least 15,000 words, 12 documents, three topics, and two contexts: reusable-profile threshold.
   - At least 25,000 words with the same diversity floor: fiction-rich threshold.

## 3. Measure by layer

Use ranges, distributions, and per-document variance—not one global average.

| Layer | Examine | Guardrail |
|---|---|---|
| Lexical | Function-word tendencies, word-length distribution, diversity | Separate topic vocabulary from reusable tendencies |
| Syntax | Sentence and paragraph distributions, clause and starter patterns | Preserve variation; do not force every unit toward the mean |
| Orthography | Punctuation, capitalization, contraction, dash, and ellipsis rates | Treat formatting and editor effects as possible confounds |
| Rhetoric | Openings, transitions, endings, questions, qualification | Require recurrence across whole documents |
| Information order | Context, claim, evidence, qualification, implication | Compare like-purpose documents and requested context |
| Explicitness | Directness, hedging, compression, explanation | Distinguish register and audience effects |
| Imagery | Image density, abstraction, sensory emphasis | Classify only after topic-separated comparison |

## 4. Classify claims

- **Stable:** recurs across multiple training topics or contexts and is supported by untouched holdout documents without material counterevidence.
- **Register-specific:** recurs within a register and differs in other sufficiently sampled registers; apply only when that register is requested.
- **Topic-linked:** rises with a subject or vocabulary field and lacks topic-swapped support; do not transfer it as voice.
- **Temporal:** changes across date strata after checking topic and register composition; report as descriptive drift, not personal change.
- **Uncertain:** rests on too few independent documents, mixed provenance, incompatible coverage, or meaningful counterevidence.

Record counterevidence. “Not enough evidence” is preferable to forcing a category. Metrics describe samples; they cannot establish identity, authorship, personality, motives, demographics, diagnosis, or permanence.

## 5. Read the artifacts

- In `voice-profile.json`, verify schema version, corpus tier, exclusions, training and holdout document IDs, coverage, metric ranges, per-document strata, and confidence. A reduced-coverage warning limits comparison; it is not permission to invent comparability.
- In comparison output, read feature coverage, training and holdout range fit, and standardized deviations where variance permits. Treat reminders about meaning and naturalness as mandatory follow-up checks, not metric features.
- In drift output, inspect ordered training date strata and its caveats. Check whether topic or register composition explains the apparent movement before using it.
- Never collapse any artifact into a match score or an author-identification verdict.

## Evidence record

| Claim | Layer | Training evidence | Holdout evidence | Strata | Counterevidence | Confidence | Use in draft |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

## Version updates

Rerun the profile after a material corpus, authorization, exclusion, or metadata change. Create a new version; retain the prior version identifier and document hashes for comparison. Never silently merge temporal drift or new material into a single “true voice.” Apply the current retention decision to superseded artifacts.
