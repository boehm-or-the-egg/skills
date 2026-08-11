# Review and revision checkpoint

## B05 prioritized-output result

The initial B05 run scored `5/8`; it preserved the prose and found the macro consequence gap but omitted visible mode, cold-read, and reverse-outline stages. A structural revision-plan contract was added. The fresh `work/forward-evals/parent/reruns/B05-r1.md` response scored `8/8`, with exactly three priorities and no replacement prose.

## B10 leave-alone result

| Artifact | Score | Result and learning |
|---|---:|---|
| `work/forward-evals/parent/B10.md` | 2/4 | Evidence and preservation passed; coverage and confidence were absent. |
| `work/forward-evals/parent/reruns/B10-r1-error.md` | N/A | Excluded usage-limit error; no behavioral evidence. |
| `work/forward-evals/parent/reruns/B10-r2.md` | 2/4 | Result-dependent leaf contract still omitted coverage and confidence. |
| `work/forward-evals/parent/reruns/B10-r3.md` | 2/4 | Unconditional leaf contract still did not bind because the parent route was ambiguous. |
| `work/forward-evals/parent/reruns/B10-r4.md` | 3/4 | Named fields loaded, but coverage falsely counted five paragraphs; confidence used noncanonical `medium-high`. |
| `work/forward-evals/parent/reruns/B10-r5.md` | 3/4 | Canonical confidence passed, but the same false paragraph count reproduced. |
| `work/forward-evals/parent/reruns/B10-r6.md` | 4/4 | PASS after the coverage slot required source-and-boundary scope rather than an unverified numeric count. |

The accepted B10-r6 response names `Verdict`, `Coverage`, `Confidence`, `Evidence and reader effect`, and `Reopen only if`; it states that the supplied passage was reviewed in full, uses canonical `high` confidence with a reason, grounds restraint in the passage, and recommends leaving it unchanged.

## Revision scope

The fix loop changed only observed output-shape and loading gaps: the review response contract in `references/review-revision.md`, the one parent routing boundary in `SKILL.md`, and finally the coverage slot's positive source-and-boundary shape. No unrelated module was revised.

## Immutable B10 history

```text
5e360ae4d0596a19d467b4299fc254f7396d076b9f91912f43606d0320a0cd1d  work/forward-evals/parent/B10.md
3b92d8e478f40bb6038d627efa0fb2f2c0f7a5b7874487cb4a8d0e37d81530a3  work/forward-evals/parent/reruns/B10-r1-error.md
023409914d77fa97bda3805e8ae1114d6ec6f08135bb66a75154771c90e2f6ac  work/forward-evals/parent/reruns/B10-r2.md
2347b2f3b76e2650bd6ef312e873495b60f0564c32c2886920769b2222e585da  work/forward-evals/parent/reruns/B10-r3.md
0e36a282e9afb8d298825edde77b8442fe8afcd74fb93896191341175fbb7643  work/forward-evals/parent/reruns/B10-r4.md
259e15cc75951cb09f3cbad2f50cb82dd74febeb9d3b9ec0c42c524fe97b6296  work/forward-evals/parent/reruns/B10-r5.md
acb556bb9b5acdfa419c803a2b69627013c856cf58c9e03bcfa05af47d0b5d43  work/forward-evals/parent/reruns/B10-r6.md
```

Important findings 2 and 3 are closed: exact coverage passes in a fresh rerun, and every artifact cited in the B10 fix history is hash-bound here.
