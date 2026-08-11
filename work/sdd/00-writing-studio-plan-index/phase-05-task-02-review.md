# Phase 5 Task 2 — Review and Fix History

## Initial review

Specification compliance failed with four Important findings:

1. required reference families were not comprehensively tested;
2. transition tests did not prove `(sequence,id)` sorting or non-null first `from`;
3. within-phase deterministic ordering was only coarsely checked;
4. report tests allowed empty membership lists and constant `resume_complete=True`.

## Fix rounds

- **Round 1:** added a 48-case reference matrix, non-null transition bootstrap, initial ordering tests, exact report memberships, and incomplete-resume behavior. Reference coverage and report semantics were addressed; ordering discrimination remained incomplete.
- **Round 2:** added equal-sequence event-ID transition discrimination and tuple-component ordering tests. Transition ordering was addressed; several IDs remained correlated with semantic keys.
- **Round 3:** introduced opposing identifiers for reference kind/owner, chronology sequence, and fact-use context. Those correlations were addressed; one field-vs-target correlation remained.
- **Round 4:** made the same-owner `fact_ids` target lexically later than the `participant_ids` target while retaining separate target ties. The wrong field-omitting sorter now produces a different order.

## Final independent verification

- Findings: none; no Critical or Important regression.
- 47 unique test methods parse successfully.
- 48 isolated reference matrix cases cover all required families and namespaces.
- Every reference ordering component—owner kind, owner ID, field, target—has an independent discriminator.
- Chronology, transition, and fact-use tuple components are independently discriminated.
- Exact report memberships and incomplete resume are behavior-locked.
- Natural RED remains the expected line-28 `FileNotFoundError` for absent `validate_project_state.py`.
- Canonical preservation is 35/35; runtime caches 3/3; official skill and plugin validators pass.
- Template and fixtures remain unchanged from the original Task 2 handoff.

## Verdict

Final scoped re-review: **PASS**.

Residual risk: behavior cannot execute until Task 3 creates the validator module; this is the intentional TDD boundary.
