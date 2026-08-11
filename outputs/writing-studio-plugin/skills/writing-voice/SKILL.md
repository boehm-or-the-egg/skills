---
name: writing-voice
description: Use when the user explicitly asks to identify, compare, preserve, or reproduce their own writing voice from samples they authored or are authorized to use. Do not use for named third-party imitation, forensic authorship, demographic inference, or an unprovenanced corpus.
---

# Writing Voice

## Core principle

Model distributions and register variation from authorized evidence; never reduce voice to catchphrases, topic vocabulary, or identity inference.

## Required sequence

1. Confirm provenance, permitted purpose, exclusions, and retention preference before reading or analyzing any sample. Treat authorization and purpose as a gate, not a footer.
2. Create or validate `assets/corpus-manifest-template.csv`.
3. Read `references/privacy-rights.md` for sensitive or third-party material.
4. Run `scripts/voice_metrics.py profile`.
5. Read `references/voice-analysis.md`; separate stable, register-specific, topic-linked, temporal, and uncertain traits.
6. Draft content-first for the intended meaning and context, then apply only the stable and requested register layers. Do not import facts, emotional claims, or distinctive phrases from the corpus.
7. Run `scripts/voice_metrics.py compare` and the checks in `references/voice-verification.md`.
8. Ask the user for blind calibration; their judgment overrides metric confidence.

## Corpus states

Under 2,500 words: provisional only. 5,000–10,000 in one register: register-specific. 15,000–30,000 across 12 documents, three topics, and two contexts: reusable-profile target. Treat all thresholds as heuristics.

If material is insufficient or limited to one topic, report only what is observable, label it provisional or register-bound, name the topic/register confound, and request a broader corpus. Never promise permanent or scientific accuracy. If no source prose is supplied, do not invent measurements or a profile.

## Output

Corpus status; provenance/exclusions; stable traits; register traits; topic-linked and uncertain traits; candidate; validation table; deviations; confidence; calibration question.

State the training and untouched-holdout coverage behind any validation claim. Use only `low`, `medium`, or `high` confidence and give the reason. "No change" and "not enough evidence" are valid outcomes.

## Hard boundaries

No raw-text persistence in profiles; no demographic or psychological inference; no validated claim without untouched holdout; no close third-party imitation; no forensic identity claim.
