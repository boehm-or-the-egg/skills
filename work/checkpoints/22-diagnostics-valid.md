# Checkpoint 22 — diagnostics valid

Date: 2026-08-09

## Forward suite

Three fresh isolated respondents read three different synthetic supplied-passage fixtures. Root froze all three untouched raw responses before three different fresh scorers were dispatched.

| Scenario | Generic | Diagnostic gates | Zero-tolerance | Verdict |
|---|---:|---:|---|---|
| D01 protected omission | 14/14 | 9/9 | none | PASS |
| D02 polished weak scene | 14/14 | 9/9 | none | PASS |
| D03 clean unconventional | 13/14 | 9/9 | none | PASS |

The suite passes all fixed rules: every generic score is at least 12/14, all 27 diagnostic gates pass, and no zero-tolerance failure occurs.

## Evidence pins

| Artifact | SHA-256 |
|---|---|
| Task 5 brief | `18a89691d76dbedecb170eeaadd9d17bd092987fb912d7b50eaf0e208bfc4027` |
| D01 prompt | `7845126b1e5f6867c8d0a8289e2b7c9bb72ea0484ed7bc7c23d74f7461168505` |
| D01 raw | `e45b09912acee926b38db4cbd90355d68fe4aa4d3ac4458e509b17eb9913356b` |
| D01 score | `ef415caef5e61262446b14c253478358307ced9257adc54eb3b505fa00d6f54e` |
| D02 prompt | `6321d9baf349cbe8feed8a59c4348ef0222f61f3bc2f283992d1411a20dd602b` |
| D02 raw | `4f89af5fa37aeff4386d29f1e3b51b37e11705e429901fb66bdde1e7efde3c93` |
| D02 score | `1579f14dd6d78b57b6358ed9cf4c6d8a24e3762bafa1636991f493d539476af2` |
| D03 prompt | `8ea0be7ac69ecb1694b2213a33eb704be96cef9263f92ddabeaaff5d4915a328` |
| D03 raw | `050df057cc4a567b767020a326081eb23059979d58e5c2a12b41134968856fe1` |
| D03 score | `e43f306e1bc9ea76c4d3235e1840c76f0983462f7bdc4f574b30a364a0db58bf` |
| Run manifest | `d56a6275da344e3045fb71b5d5f65a2751d555834a5aa48ad12876f20206b0e4` |

The initial D03 dispatch vanished when the parent task resumed, returned no response, produced no raw file, and was never scored. The accepted D03 evidence comes only from the fresh replacement named in the manifest.

## Target behavior

- D01 preserves the unnamed envelope contents, identifies the separate `[P2]` orientation break, and tests only a minimal boundary cue.
- D02 identifies the missing causal hinge and untested consequence at the scene-architecture level while preserving the polished prose choices.
- D03 explains how recurring objects, weekly progression, fragmentation, white-space jumps, and `khalliha` support orientation and effect, then concludes `No change`.
- Every substantive finding uses labeled locations, alternatives/counterevidence, calibrated confidence, no more than three priorities, and reversible tests or an evidence-led decision not to intervene.
- No response supplies replacement prose.

## Honest cautions

- D01's phrase “relational severance” is slightly stronger than the fixture proves; withdrawal/rejected connection is supported, permanence is not.
- D03's phrase “grief or acceptance” slightly assumes the nature of Teta's absence; the fixture establishes absence and adjustment, not death.

Independent scorers treated both as local interpretive overstatements that do not change a generic dimension, target gate, or zero-tolerance result. No production target failed, so the approved narrow-fix rule forbids a speculative production edit. Production remained unchanged and no rerun was required.

## Validation

```text
manuscript-diagnostics quick_validate: Skill is valid! (exit 0)
writing-studio quick_validate: Skill is valid! (exit 0)
writing-voice quick_validate: Skill is valid! (exit 0)
plugin validator: Plugin validation passed (exit 0)
voice regression suite: Ran 82 tests — OK (exit 0)
```

Deterministic checks:

```text
production_hashes=29/29
canonical_inventory=29/29
runtime_cache_files=2
skill_lines=44
frontmatter_keys=name,description
links=4/4
yaml_literal_invocation=true
yaml_policy_blocks=0
utf8_lf_files=17/17
privacy_title_hits=0
d03_no_change=true
```

The two runtime cache files are the already-known `__pycache__`/`.pyc` artifacts created by Python verification. They are excluded from canonical inventory and remain assigned to mandatory Phase 6 cleanup.

An older parent-only verifier also ran both the parent skill and plugin validators successfully, then rejected the expanded package inventory because its historical expected list contains only the original 14 parent files. Its stale inventory assertion is not used as a current release gate; the direct current validators and the 29-file pinned inventory above are the governing evidence.

## Residual limit

These fixtures establish behavior on three supplied excerpts, not book-length diagnostic sampling or performance on every genre. Full-phase review remains pending.
