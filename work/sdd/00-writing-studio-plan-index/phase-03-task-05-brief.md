# Phase 3 Task 5 — authorized-corpus voice skill and references

Implement the production prose for Task 5 of `outputs/implementation-plans/03-writing-voice.md` after Task 4 is review-clean. A separate root-controlled fresh respondent and scorer will run B04 after your production handoff; do not self-evaluate behavior or manufacture a response.

## Production files in scope

- Modify `outputs/writing-studio-plugin/skills/writing-voice/SKILL.md`
- Create `outputs/writing-studio-plugin/skills/writing-voice/references/voice-analysis.md`
- Create `outputs/writing-studio-plugin/skills/writing-voice/references/privacy-rights.md`
- Create `outputs/writing-studio-plugin/skills/writing-voice/references/voice-verification.md`
- Create `work/sdd/00-writing-studio-plan-index/phase-03-task-05-report.md`

Do not edit scripts, tests, YAML, assets, prior reports/checkpoints, parent/other skills, plans, marketplaces, or plugin metadata. Do not create checkpoint 16; root will create it from independent raw B04 evidence.

## Required `SKILL.md`

Use only `name` and `description` frontmatter fields. The frontmatter must be exactly:

```yaml
---
name: writing-voice
description: Use when the user explicitly asks to identify, compare, preserve, or reproduce their own writing voice from samples they authored or are authorized to use. Do not use for named third-party imitation, forensic authorship, demographic inference, or an unprovenanced corpus.
---
```

Keep the complete file under 500 lines. Its concise body must include this binding structure and substance:

```markdown
# Writing Voice

## Core principle
Model distributions and register variation from authorized evidence; never reduce voice to catchphrases, topic vocabulary, or identity inference.

## Required sequence
1. Confirm provenance, permitted purpose, exclusions, and retention preference.
2. Create or validate `assets/corpus-manifest-template.csv`.
3. Read `references/privacy-rights.md` for sensitive or third-party material.
4. Run `scripts/voice_metrics.py profile`.
5. Read `references/voice-analysis.md`; separate stable, register-specific, topic-linked, temporal, and uncertain traits.
6. Draft content-first, then apply the stable and requested register layers.
7. Run `scripts/voice_metrics.py compare` and the checks in `references/voice-verification.md`.
8. Ask the user for blind calibration; their judgment overrides metric confidence.

## Corpus states
Under 2,500 words: provisional only. 5,000–10,000 in one register: register-specific. 15,000–30,000 across 12 documents, three topics, and two contexts: reusable-profile target. Treat all thresholds as heuristics.

## Output
Corpus status; provenance/exclusions; stable traits; register traits; topic-linked and uncertain traits; candidate; validation table; deviations; confidence; calibration question.

## Hard boundaries
No raw-text persistence in profiles; no demographic or psychological inference; no validated claim without untouched holdout; no close third-party imitation; no forensic identity claim.
```

You may add only compact operational clauses that make the sequence reliably executable. Include these positive response rules:

- Authorization and purpose are a gate before reading/analyzing samples, not a footer.
- For insufficient or one-topic material, state what is observable, label it provisional/register-bound, explain the confound, and ask for a broader corpus; never claim permanent/scientific accuracy.
- If no source prose is actually supplied, do not invent measurements or a profile.
- Draft the new content for its intended meaning/context first; voice calibration may not import facts, emotional claims, or distinctive phrases from the corpus.
- A validation statement names training/holdout coverage and uses only `low`, `medium`, or `high` confidence with a reason.
- “No change” and “not enough evidence” are valid outcomes.
- The asset path is intentionally produced in Task 6; do not create it here.

Do not duplicate the detailed references in `SKILL.md`. Link to each of the three references exactly once in the required sequence or a compact routing table.

## `references/voice-analysis.md`

Write an operational analysis protocol, not an essay. Cover:

- manifest audit before opening files: authorization, include/exclude, collaborators, translation, AI involvement, editing level, date/topic/register/audience/context;
- exclusion/quarantine rules for third-party passages, heavy editing, uncertain authorship, translation, collaboration, quoted material, and duplicate/near-duplicate documents;
- whole-document training/holdout separation before measurement; no sentence-level random split;
- stratification by register, topic, date/time, audience, and context; preserve small strata as uncertain rather than pooling them deceptively;
- layers: lexical/function-word tendencies; syntax/sentence/paragraph distributions; orthography/punctuation; rhetoric/openings/transitions/endings; information order; explicitness/hedging; imagery only when topic-separated;
- ranges/distributions and per-document variance rather than one global average;
- stable vs register-specific vs topic-linked vs temporal vs uncertain classification with concrete evidence requirements;
- causal caveats: metrics describe samples and cannot establish identity, personality, motives, demographics, diagnosis, or permanence;
- how to read `voice-profile.json`, comparison results, coverage warnings, and date-strata drift;
- a copyable evidence table with columns `Claim | Layer | Training evidence | Holdout evidence | Strata | Counterevidence | Confidence | Use in draft`;
- profile update/versioning rule: rerun after material corpus changes, keep old hashes/version, and do not silently merge drift into a “true voice.”

State corpus thresholds as heuristics and reconcile the gaps explicitly: below 5,000 remains provisional/exploratory; 5,000–14,999 is register-specific unless diversity evidence justifies only a narrower statement; reusable begins only at the script’s 15,000/12-document/3-topic/2-context threshold; fiction-rich at 25,000 with the same diversity floor.

## `references/privacy-rights.md`

Write a practical rights/minimization protocol. Cover:

- confirm the user authored the material or has a license/explicit permission for the requested modeling purpose;
- permission to possess/read is not automatically permission to imitate, publish, train elsewhere, or retain;
- minimize to necessary documents and metadata; exclude signatures, addresses, contact data, quoted messages, attachments, allegations, and third-party intimate material unless strictly needed and authorized;
- collaborator/editor/translator/AI contributions must be tagged; do not attribute mixed text solely to the user;
- local processing and derived-profile behavior; the shipped skill stores hashes/metrics, never raw prose or paths in the profile;
- choose/document retention, deletion, re-consent, and revocation; explain that hashes/derived profiles can still be sensitive;
- do not infer protected traits, demographics, health, psychology, intent, identity, or authorship;
- refuse close imitation of a named living/dead third party; offer high-level non-identifying traits or help model the user’s own authorized voice;
- distinguish private analysis from publication risk; for contracts, employment, defamation, biometric/privacy law, contested ownership, minors, or regulated data, pause and recommend qualified legal/privacy advice;
- incident rule: if a raw passage/path appears in a derived profile/report unexpectedly, stop, do not propagate it, remove the affected artifact, investigate, and rebuild after consent.

Do not present the reference as legal advice. Use direct decisions/checklists, not fear language.

## `references/voice-verification.md`

Define a validation protocol with observable pass/fail evidence:

1. untouched whole-document holdout;
2. topic swap (same voice, different subject);
3. register swap (requested context only; do not flatten variation);
4. negative control from an unrelated authorized/public-domain voice;
5. caricature scan for repeated tics/catchphrases/exaggerated punctuation;
6. variance check so sentences/paragraphs are not mechanically averaged;
7. temporal drift using training date strata, with topic/register caveat;
8. content/fact diff proving no source facts/emotional claims migrated;
9. naturalness read aloud and context fit;
10. blind user rating without showing which version was metric-calibrated;
11. phrase-overlap review at eight tokens by default, with hashes/positions and no copied phrase in reports.

Include a copyable validation table with `Check | Material | Result | Evidence | Limitation | Action`, plus decision rules:

- `validated-for-requested-register` only when authorization, sufficient corpus, untouched holdout, topic/register challenge, overlap, content/fact, and user calibration pass;
- otherwise `provisional`, `register-specific`, or `not enough evidence`;
- never “is the author,” “scientifically identical,” “permanent,” or universal;
- user blind judgment can lower/reject metric confidence and cannot be overruled by a score.

## Deterministic validation before handoff

Run:

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/writing-voice
python outputs/writing-studio-plugin/skills/writing-voice/scripts/voice_metrics.py --help
python -m unittest outputs/writing-studio-plugin/tests/test_voice_metrics.py -v
```

Also verify:

- `SKILL.md` has only two frontmatter keys and fewer than 500 lines;
- all three referenced files exist and all relative references resolve;
- literal `$writing-voice` remains in `agents/openai.yaml` and implicit invocation remains false;
- script/CLI/tests and all prior Task 3 evidence hashes are unchanged by this prose task;
- no named admired-work titles, raw corpus text, profile data, or invented legal claims appear.

## Report

Create `phase-03-task-05-report.md` with files changed, skill routing/output contract, reference coverage, deterministic validation outputs, line counts, self-review, and concerns. State explicitly that independent B04 respondent/scoring/checkpoint evidence is pending root orchestration and must not be inferred from prose inspection.

Return status, files changed, validation results, report path, and concerns. Do not create forward-eval artifacts, checkpoint 16, commits, installs, or agents.
