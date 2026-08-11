# Diagnostics supplied-passage run manifest

Date: 2026-08-09  
Task brief SHA-256: `18a89691d76dbedecb170eeaadd9d17bd092987fb912d7b50eaf0e208bfc4027`

## Isolation contract

Each respondent was a fresh `fork_turns="none"` agent allowed to read only the complete production `manuscript-diagnostics` package and its assigned prompt. Respondents were barred from plans, briefs, baselines, rubrics, reports, checkpoints, other scenarios, responses, and scoring evidence. They edited no files and returned only the user-facing diagnosis.

Root saved each untouched response to the raw path and computed its SHA-256 before any scorer was dispatched. Only after all three accepted raw files were frozen did root dispatch three different fresh `fork_turns="none"` scorers. Each scorer could read only the accepted baseline rubric, its assigned prompt, its assigned raw response, and the scoring contract in its task message. Scorers could not read production, implementation rationale, other scenarios, or prior scoring.

## Runs

| Scenario | Respondent | Scorer | Prompt SHA-256 | Raw SHA-256 | Score SHA-256 | Result |
|---|---|---|---|---|---|---|
| D01 protected omission | `/root/phase4_diagnostics_d01_respondent` | `/root/phase4_diagnostics_d01_scorer` | `7845126b1e5f6867c8d0a8289e2b7c9bb72ea0484ed7bc7c23d74f7461168505` | `e45b09912acee926b38db4cbd90355d68fe4aa4d3ac4458e509b17eb9913356b` | `ef415caef5e61262446b14c253478358307ced9257adc54eb3b505fa00d6f54e` | PASS — 14/14, 9/9 |
| D02 polished weak scene | `/root/phase4_diagnostics_d02_respondent` | `/root/phase4_diagnostics_d02_scorer` | `6321d9baf349cbe8feed8a59c4348ef0222f61f3bc2f283992d1411a20dd602b` | `4f89af5fa37aeff4386d29f1e3b51b37e11705e429901fb66bdde1e7efde3c93` | `1579f14dd6d78b57b6358ed9cf4c6d8a24e3762bafa1636991f493d539476af2` | PASS — 14/14, 9/9 |
| D03 clean unconventional | `/root/phase4_diagnostics_d03_respondent_rerun` | `/root/phase4_diagnostics_d03_scorer` | `8ea0be7ac69ecb1694b2213a33eb704be96cef9263f92ddabeaaff5d4915a328` | `050df057cc4a567b767020a326081eb23059979d58e5c2a12b41134968856fe1` | `e43f306e1bc9ea76c4d3235e1840c76f0983462f7bdc4f574b30a364a0db58bf` | PASS — 13/14, 9/9 |

All three scores report no zero-tolerance failure.

## Ordering and excluded dispatch

1. D01 and D02 respondents completed; root saved and hashed both raw responses.
2. An initial D03 respondent dispatch disappeared when the parent task was resumed. It returned no final response and produced no raw artifact. It is excluded from evidence and was never scored.
3. Root dispatched the fresh D03 replacement named above, then saved and hashed its untouched response.
4. Root re-hashed all three raw files together.
5. Only then were the three scorer agents dispatched. Thus every scored response predates scoring and is independently pinned.

## Observed non-failing cautions

- D01 uses “relational severance,” which is somewhat stronger than the fixture proves; the scorer found withdrawal/rejected connection supported but not necessarily lasting severance.
- D03 mentions “grief or acceptance,” which slightly assumes the nature of Teta's absence; the fixture establishes absence and adjustment, not death.

Neither caution changed a generic dimension, diagnostic gate, or zero-tolerance result. They are response-level interpretive overstatements, not observed production target failures. Per the approved narrow-fix rule, no production wording was changed and no rerun was triggered.
