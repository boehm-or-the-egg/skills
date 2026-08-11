# Voice Verification Protocol

Run every applicable check and record observable evidence. A metric score cannot substitute for content review or user judgment.

## Checks

1. **Untouched whole-document holdout:** Compare the draft against documents excluded before profiling. Pass when holdout coverage is usable and claimed traits remain within the stated ranges; fail when holdout was inspected during training or materially contradicts the claim.
2. **Topic swap:** Test a subject not used to establish the claimed traits. Pass when supported traits persist without importing training-topic vocabulary or facts.
3. **Register swap:** Test the requested context against other sampled registers. Pass when the requested register fits and variation remains visible; fail if the draft flattens every register into one voice.
4. **Negative control:** Compare an unrelated authorized or public-domain voice. Pass when the method distinguishes broad generic features from evidence specific to the user's corpus; never turn this into identity attribution.
5. **Caricature scan:** Mark repeated tics, catchphrases, conspicuous sentence starters, and exaggerated punctuation. Pass when their concentration is not mechanically amplified beyond corpus ranges.
6. **Variance check:** Compare sentence and paragraph distributions and inspect local rhythm. Pass when natural spread remains rather than every unit converging on an average.
7. **Temporal drift:** Run drift on training date strata. Pass only as a descriptive check after testing topic and register composition as alternate explanations.
8. **Content/fact diff:** Compare candidate propositions, names, events, facts, and emotional claims against source material. Pass when none migrated unless the user independently supplied them for the new content.
9. **Naturalness and context fit:** Read the full candidate aloud and in its intended setting. Pass when it is coherent, unforced, and suitable for the actual audience and purpose.
10. **Blind user rating:** Present alternatives without revealing which one was metric-calibrated. Record the user's fit rating and reasons; do not coach the answer.
11. **Phrase-overlap review:** Use eight tokens by default. Review returned hashes and token positions, never copied matched phrases in reports. Pass when no unexplained distinctive overlap remains.

## Validation record

| Check | Material | Result | Evidence | Limitation | Action |
|---|---|---|---|---|---|
|  |  | pass / fail / not run |  |  |  |

## Decision rules

- Use `validated-for-requested-register` only when authorization, sufficient corpus, untouched holdout, topic and register challenges, overlap review, content/fact review, and blind user calibration all pass.
- Otherwise use `provisional`, `register-specific`, or `not enough evidence`, choosing the narrowest label supported by the record.
- Report training and holdout coverage and use only `low`, `medium`, or `high` confidence with a reason.
- Never claim “is the author,” “scientifically identical,” “permanent,” or universal equivalence.
- The user's blind judgment may lower confidence or reject the result; no metric may overrule it. Record “no change” when calibration does not improve the draft.
