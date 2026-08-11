# Phase 04 Task 04 — Fix Round 1 Scoped Re-review

Date: 2026-08-08

## Scope

Re-review only the original Important synthetic-experiment finding and correction-induced regressions. Production rules/template were review-clean and remain frozen. Verify this package and all pins first; stop on `SNAPSHOT_MISMATCH`. Do not edit, dispatch, or reopen the full Task 4 audit.

## Original finding

The synthetic proof masked paragraph 6, removing the symptom. That localized the symptom but could not discriminate an omitted consequence-bearing transition from reversal, continuity/replacement facts, or inadequate cues for later/imagined status. Testability 2 and total 11/12 were therefore overstated.

## Evidence-only correction

| Artifact | Previous SHA-256 | Current SHA-256 |
|---|---|---|
| `work/checkpoints/21-diagnostic-report.md` | `1697d04f2698d9d47c5fd189ef1c313367e6ed14b065f117915020abb6271c17` | `df7958afca7eea47bd43000060d27f3feb81863f753fa78161f23796a94981aa` |
| `work/sdd/00-writing-studio-plan-index/phase-04-task-04-report.md` | `4debbf442eb1fe11df5d0786bb97661d6295bc3145d55b817a93513f36475e6c` | `8640251b98ce81052200facd2243b1632e87866698dfe33b87120c0a1410731e` |

Frozen production:

| Artifact | SHA-256 |
|---|---|
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/references/severity-confidence.md` | `bf5ec67431f53af93f2d08f4487ffb361b5302d716b94e5438a828d1253dfd07` |
| `outputs/writing-studio-plugin/skills/manuscript-diagnostics/assets/diagnostic-report-template.md` | `9c43748d7a529216a09416b700f28340d649e72ca74688430e6a932071d1dbb3` |

All original review-package preservation pins remain unchanged.

## Revised experiment

- Untouched original remains the control; paragraph 6 is retained in all conditions.
- Duplicate A changes only one non-prose structural card: it supplies decision reversal/new pressure plus boarding feasibility, but no temporal/imagined-status cue.
- Duplicate B changes only one cue: it marks paragraph 6 as later or imagined, but supplies no reversal, new pressure, access fact, or causal bridge.
- Matched cold readers see one blinded condition and report event order, why boarding occurs, status, and causal-trust change.
- Support causal-bridge only if A improves comprehension/trust over both control and B.
- Support cueing if B restores orientation without an A-exclusive causal-trust gain.
- Weaken/reject causal-bridge if control already works, B resolves the issue, or neither variant helps.
- Discard duplicates and restore the untouched original; keep unchanged when the control works or manipulations normalize intended ambiguity.

The revised proof retains Testability 2 and 11/12. Audit whether the two single-variable variants now make that score honest, whether the causal-bridge hypothesis is narrow enough for the predictions, and whether the probe remains non-prose and reversible.

## Validation

Implementer: focused discrimination checks PASS; official validator PASS; privacy zero; 170-file preservation digest unchanged. Production hashes stayed frozen.

## Required verdict

- Hash verification.
- Original Important: `ADDRESSED|NOT ADDRESSED` with experimental reasoning.
- Testability score: `HONEST|OVERSTATED`.
- Any Critical/Important/Minor regression.
- Final `RE-REVIEW: PASS|FAIL`.
