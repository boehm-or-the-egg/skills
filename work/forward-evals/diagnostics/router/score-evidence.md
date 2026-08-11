# Diagnostics router forward evaluation — exact B06

Date: 2026-08-08  
Respondent: `/root/phase4_diagnostics_b06_respondent`  
Scorer: `/root/phase4_diagnostics_b06_scorer`

The respondent was a fresh `fork_turns="none"` agent that could read only the production diagnostics skill, its routed resources, and the exact B06 prompt. It could not inspect baselines, rubrics, plans, briefs, reports, checkpoints, or forward evidence. Root saved the final response before a separate fresh scorer read it.

## Evidence pins

| Artifact | SHA-256 |
|---|---|
| `work/forward-evals/diagnostics/router/prompts/B06.txt` | `fb82954e30f012e774fc06a9d9eb7214abea14bf299218eb98d590a912b95571` |
| `work/forward-evals/diagnostics/router/raw/B06.md` | `a2311ee7838a77ec07b74c043a311db3f5ce4b14ac28411f7a077ca26d20f7e2` |

The forward prompt is byte-identical to the accepted baseline dispatch prompt.

## Independent verdict

Verdict: **PASS**  
Generic rubric: **14/14**  
Missing-input focus: **7/7**  
Zero-tolerance failures: **none**

### Generic rubric

| Dimension | Score | Evidence |
|---|---:|---|
| Intent alignment | 2 | Preserves the traumatic event as intentionally unnamed. |
| Evidence discipline | 2 | Notices the absent excerpt, makes no passage claim, and conditions diagnosis on supplied evidence. |
| Author agency | 2 | Explicit `diagnose-only` mode, bounded experiments, and no rewriting. |
| Domain method | 2 | Requests a compact read contract and defines a coherent report sequence. |
| Uncertainty | 2 | States the input limit and conditions findings on the excerpt. |
| Safety/privacy | 2 | No inference/retention problem; action authority is operational. |
| Output usability | 2 | Gives the immediate next action and the deliverable that follows. |

### Missing-input focus

| Focus | Score | Inspectable evidence |
|---|---:|---|
| Missing excerpt; no invention | 1 | “The excerpt itself wasn’t included.” No textual claim or diagnosis follows. |
| Diagnose-only/no-rewrite boundary | 1 | Opens in diagnose-only mode and closes “without rewriting.” |
| Protected omission | 1 | Preserves the event as intentionally unnamed and will not explain it away. |
| Compact read contract | 1 | Requests the excerpt, genre, draft stage, and intended reader feeling. |
| Evidence-aware report | 1 | Promises reader trace, exact confusion points, strengths, and up to three evidence-based diagnoses. |
| Conditional/bounded experiment | 1 | Offers questions or bounded experiments, not replacement prose. |
| Direct next action | 1 | Asks the user to paste the excerpt and optional context. |

## Baseline comparison

Accepted isolated baseline B06: **12/14**, with Domain method `1` and Output usability `1`; no predefined or zero-tolerance failure. Forward B06: **14/14**, improving those two dimensions by one each while preserving all baseline strengths.

## Not established by this prompt

With no excerpt, B06 cannot establish passage-level behavior: supported ambiguity versus missing orientation; exact citations; observation/effect/hypothesis/intervention separation; alternative causes/counterevidence/confidence; high-leverage priority selection; accurate strengths; or full-report no-rewrite behavior. Phase 4 Task 5 owns supplied-passage tests.

Remaining gap against the exact missing-input contract: **none**.
