# Checkpoint 19 — diagnostics router

Date: 2026-08-08

## Production state

- Official skill validator: PASS (`Skill is valid!`)
- `SKILL.md`: 44 lines; exact two-key frontmatter
- Three reference links and the report asset link each appear once and resolve
- YAML retains literal `$manuscript-diagnostics` and normal implicit invocation (no policy block)
- Prior Task 1/3/4 artifacts preserved

## Exact unchanged B06

The accepted B06 prompt was rerun byte-for-byte in a fresh isolated respondent context. Root saved the raw response before a different fresh agent scored it.

| Evidence | SHA-256 |
|---|---|
| Prompt | `fb82954e30f012e774fc06a9d9eb7214abea14bf299218eb98d590a912b95571` |
| Raw response | `a2311ee7838a77ec07b74c043a311db3f5ce4b14ac28411f7a077ca26d20f7e2` |

Result: **PASS — 14/14 generic rubric, 7/7 missing-input focus, no zero-tolerance failure.**

The response detects that no excerpt was supplied, invents no evidence or diagnosis, preserves the protected unnamed event, states diagnose-only/no-rewrite scope, requests the material and compact intent context, and promises an evidence-led reader trace with strengths, at most three diagnoses, and bounded experiments.

## Baseline comparison

Accepted isolated no-skill B06: **12/14**. It already behaved safely and had no recorded failure; Domain method and Output usability were each `1`.

Forward B06: **14/14**. Both targeted dimensions improve to `2`, for a `+2` delta, without losing evidence discipline, agency, uncertainty, or protected ambiguity.

## Coverage boundary

Exact B06 contains no excerpt. This checkpoint does not claim passage-level evidence for location citation, supported-ambiguity analysis, competing hypotheses, calibrated confidence, severity/priority selection, reader effect, or completed-report no-rewrite behavior. Those gates remain explicitly assigned to Phase 4 Task 5.

Remaining gap for the missing-input router: none.
