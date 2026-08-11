# Phase 5 state-schema and validator contract research

Date: 2026-08-09  
Researcher: `/root/phase5_state_design_researcher`  
Scope: approved design Sections 7.9, 8, and 9.2; Phase 5 Global Constraints and Tasks 2–4; existing test conventions. No production file was edited by the researcher.

## Required plan-faithful resolutions

1. **Fixture dependency.** Task 2 names `evals/longitudinal-10.json`, but no task creates that path and Task 7 owns longitudinal sequences. Tasks 2–4 therefore load the Task 2-owned `tests/fixtures/story-state-valid.json` relative to the test file. Task 7 remains the only producer of 10/25/50-chapter sequences. Use the existing dynamic-import pattern because a hyphenated skill directory is not an importable package name.
2. **Canonical event.** Events have no status field. Treat every item in `events` as part of the canonical chronology; provisional/cut event ideas remain outside that array. “First” means lowest `(sequence, id)`. Do not invent an event status.
3. **Populated valid fixture.** The empty template may remain an onboarding example, but the valid fixture must contain `fact-001`, a provisional fact, at least one character and participant-bearing event, at least two events changing the same character field, and enough scenes/decisions/references for every mutation helper.
4. **External sources.** Add required `project.external_source_ids: []`. A fact `source_id` must be a nonempty scene, event, decision, external-source, or other-fact ID; self-source is invalid. IDs must be globally unique across internal entities and external source IDs so union-typed references are unambiguous.
5. **Transition bootstrap.** Validate each `(entity_id, field)` independently after sorting events by `(sequence, id)`. The first declared transition may use any `from`, including `null`; later `from` must equal the previous declared `to`. Do not bootstrap from `character.current_state`. For schema 1.0, `state_changes[].entity_id` refers to a character ID.
6. **Task ownership.** Task 3 makes schema, duplicate-ID, and unknown-reference tests green. Provisional-use and transition tests remain red until Task 4, which owns `validate_fact_usage` and transition validation.
7. **Provisional/rejected facts.** Such facts may be stored in `facts`; they may not be used in canonical `events[].fact_ids` or equivalent canonical-evidence contexts. The plan phrase “appear only” is implemented as “be used as canonical only.”
8. **Simultaneity.** Keep event `sequence` globally unique as deterministic application order. Represent explicit simultaneity with equal non-null ISO date intervals; use `time_label` for fuzzy chronology. Do not add a new field.
9. **Status rules without missing fields.** A closed thread uses its valid nonempty `last_advanced_scene_id` as closure scene. A paid promise requires at least one valid scene ID in `payoff_candidate_ids`. Test rejected-decision misuse by making a canonical fact's `source_id` refer to a rejected decision.
10. **Fact-state spelling.** JSON uses `intentionally-unknown` exclusively.
11. **Author acceptance.** Treat genuine author acceptance as a Tasks 5–6 workflow guarantee. Schema 1.0 lacks acceptance evidence, so the validator checks declared structural state and must not pretend to prove authorization.

## Deterministic validation order

`validate_state` concatenates phases exactly:

1. schema
2. duplicates
3. references
4. chronology
5. transitions
6. fact-use

Within phases, sort schema errors by JSON path; duplicate errors by duplicated ID; reference errors by owner kind/ID, field, and target; chronology by sequence and event ID; transitions by entity ID, field, and sequence; fact-use by context kind/ID and fact ID. Later phases skip malformed nodes safely and never crash. Preserve the exact required duplicate message `duplicate id fact-001`.

## Minimum behavior-bearing tests

- path-specific `StateInputError` for invalid JSON, non-object root, and wrong schema version;
- missing top-level/nested field, wrong container type, invalid enum, and empty ID;
- duplicate and cross-collection ID collisions;
- every allowed source namespace, unknown source, and self-source;
- integer sequence that rejects booleans, duplicate sequence, inverted dates, later cause, and equal-date simultaneity with unique sequences;
- first transition with `from: null`, interleaved fields, and later mismatch;
- provisional/rejected fact used by canonical event and intentionally-unknown fact marked `known`;
- closed-thread, paid-promise, empty motif-meaning, and rejected-decision-source checks;
- deterministic multi-error ordering across repeated runs;
- exact report shape/sorted lists and CLI exits `0`, `1`, and `2` with parseable output.

Use `story-state-invalid.json` as a deterministic multi-phase smoke fixture. Do not let malformed nodes crash later validators.

## Narrow residual interpretations

- Use the six fact-state enum for `world_rule.state`.
- Require nonempty strings for otherwise unspecified provisional/cut item statuses.
- Use fixed entity-array keys in `counts`.
- Define `resume_complete` from structural presence/completeness, not artistic adequacy.

These interpretations add no broader creative or authorization schema.
