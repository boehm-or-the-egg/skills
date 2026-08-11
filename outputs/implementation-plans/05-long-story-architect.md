# Long Story Architect Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement a long-horizon narrative specialist that externalizes canon, chronology, character and knowledge state, threads, promises, motifs, and decisions without silently converting possibilities into facts.

**Architecture:** Use a versioned JSON project-state asset as the deterministic boundary. A standard-library validator checks schema, references, chronology, fact status, and declared state transitions; skill references govern planning, milestone audits, canon promotion, and resumption.

**Tech Stack:** Agent Skills Markdown/YAML, JSON schema conventions, Python 3 standard library, `unittest`, synthetic 10/25/50-chapter forward scenarios.

## Global Constraints

- Skill name is exactly `long-story-architect`.
- Support discovery, hybrid, and outline-heavy modes; hybrid is the default.
- Every story fact has one state: `canonical`, `provisional`, `inferred`, `contradicted`, `rejected`, or `intentionally-unknown`.
- Only author-accepted facts may become `canonical`.
- Rejected and provisional items never satisfy canonical references.
- Never silently overwrite state; produce a proposed diff and preserve supersession history.
- Retrieval is task-scoped; never dump the entire story state into a drafting prompt without need.
- The workspace has no Git repository; record checkpoints under `work/checkpoints/`.

---

### Task 1: Initialize the long-story specialist

**Files:**
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/agents/openai.yaml`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/references/`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/assets/`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/scripts/`

**Interfaces:**
- Consumes: Design Sections 3.4, 3.6, 7.9, 8, and 9.2.
- Produces: Specialist scaffold used by state and workflow tasks.

- [ ] **Step 1: Initialize the skill**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/init_skill.py long-story-architect --path outputs/writing-studio-plugin/skills --resources references,scripts,assets --interface display_name="Long Story Architect" --interface short_description="Maintain canon and continuity across long stories" --interface default_prompt="Use $long-story-architect to plan this long story and preserve its canon across sessions."
```

- [ ] **Step 2: Verify metadata**

```yaml
interface:
  display_name: "Long Story Architect"
  short_description: "Maintain canon and continuity across long stories"
  default_prompt: "Use $long-story-architect to plan this long story and preserve its canon across sessions."
```

- [ ] **Step 3: Validate the scaffold**

```powershell
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/long-story-architect
```

Expected: success.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/23-long-story-scaffold.md` with command outputs.

### Task 2: Define the project-state schema and failing validator tests

**Files:**
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/assets/project-state-template.json`
- Create: `outputs/writing-studio-plugin/tests/test_validate_project_state.py`
- Create: `outputs/writing-studio-plugin/tests/fixtures/story-state-valid.json`
- Create: `outputs/writing-studio-plugin/tests/fixtures/story-state-invalid.json`

**Interfaces:**
- Produces: State schema version `1.0` consumed by the validator and skill references.

- [ ] **Step 1: Create the complete top-level schema example**

The valid fixture and template must use these top-level keys:

```json
{
  "schema_version": "1.0",
  "project": {
    "id": "project-001",
    "title": "Synthetic River Story",
    "medium": "novel",
    "planning_mode": "hybrid",
    "ending_status": "directional",
    "north_star": {
      "premise": "A ferryman records crossings after the river changes course.",
      "intended_experience": "Patient uncertainty with accumulating consequence.",
      "central_question": "What is owed to a place that no longer exists?",
      "ending_vector": "The final crossing is refused.",
      "formal_principle": "Records alternate with embodied scenes.",
      "must_not_become": "A puzzle whose answer erases the human cost."
    }
  },
  "facts": [],
  "characters": [],
  "events": [],
  "scenes": [],
  "threads": [],
  "promises": [],
  "motifs": [],
  "world_rules": [],
  "decisions": [],
  "provisional_ideas": [],
  "cut_archive": [],
  "resume": {
    "current_unit": "chapter-001",
    "active_threads": [],
    "next_decisions": [],
    "recent_changes": [],
    "known_risks": []
  }
}
```

Allowed project planning modes: `discovery`, `hybrid`, `outline-heavy`. Allowed ending statuses: `fixed`, `directional`, `candidates`, `unknown`.

- [ ] **Step 2: Define exact entity fields**

Use these contracts:

```text
fact: id, state, statement, source_id, effective_from, confidence, supersedes[]
character: id, display_name, current_state{}, knowledge[]
knowledge item: fact_id, status(known|believed|suspected|concealed|misremembered), learned_event_id
event: id, sequence, time_label, starts_at, ends_at, location, participant_ids[], cause_ids[], consequence_ids[], fact_ids[], state_changes[]
state change: entity_id, field, from, to
scene: id, status(planned|drafted|revised|cut), event_ids[], thread_ids[], promise_ids[], motif_ids[], viewpoint_character_id, intended_change
thread: id, status(open|advancing|dormant|closed|intentionally-unresolved), opened_scene_id, last_advanced_scene_id, target_window, dependency_ids[]
promise: id, status(open|transformed|paid|deliberately-unresolved|deleted), created_scene_id, expected_scale, due_window, payoff_candidate_ids[]
motif: id, recurrences[]; recurrence has scene_id and meaning
world rule: id, state, rule, exceptions[], evidence_fact_ids[], cost
decision: id, date, owner, status(proposed|accepted|rejected|superseded), choice, reason, supersedes[]
provisional idea/cut item: id, description, source_id, status
```

- [ ] **Step 3: Write failing tests**

Use `unittest` and target these signatures:

Test setup must load `evals/longitudinal-10.json` into `self.valid_state`, write a temporary copy to `self.valid_path`, and implement each named mutation helper in the test class by applying exactly one deep-copy mutation: duplicate `fact-001`; attach a provisional fact to the first canonical event; replace the first event participant with `character-missing`; or change a declared transition's `from` value so it disagrees with the immediately prior canonical state. Every helper returns the mutated in-memory mapping.

```python
class StateValidationTests(unittest.TestCase):
    def test_valid_fixture_has_no_errors(self):
        report = validate_state(load_state(self.valid_path))
        self.assertEqual(report["errors"], [])

    def test_rejects_duplicate_ids(self):
        report = validate_state(self.state_with_duplicate_fact_ids())
        self.assertIn("duplicate id fact-001", report["errors"])

    def test_rejects_provisional_fact_used_as_canon(self):
        report = validate_state(self.state_with_provisional_fact_in_canonical_event())
        self.assertTrue(any("provisional" in error for error in report["errors"]))

    def test_rejects_unknown_reference(self):
        report = validate_state(self.state_with_unknown_character_reference())
        self.assertTrue(any("unknown character" in error for error in report["errors"]))

    def test_rejects_impossible_declared_transition(self):
        report = validate_state(self.state_with_transition_from_wrong_value())
        self.assertTrue(any("transition" in error for error in report["errors"]))
```

- [ ] **Step 4: Run tests and verify RED**

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
```

Expected: missing module/functions.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/24-state-schema-red.md` with fixture inventory and RED output.

### Task 3: Implement core schema and reference validation

**Files:**
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`
- Modify: `outputs/writing-studio-plugin/tests/test_validate_project_state.py`

**Interfaces:**
- Produces:
  - `StateInputError`
  - `load_state(path: Path) -> dict[str, object]`
  - `validate_state(state: dict[str, object]) -> dict[str, list[str]]`
  - `collect_ids(state: dict) -> dict[str, set[str]]`
  - `validate_references(state: dict, ids: dict) -> list[str]`

- [ ] **Step 1: Implement strict input loading**

Use:

```python
class StateInputError(ValueError):
    pass

ALLOWED_FACT_STATES = {
    "canonical", "provisional", "inferred", "contradicted", "rejected", "intentionally-unknown"
}

def load_state(path: Path) -> dict[str, object]:
    """Read UTF-8 JSON, require an object and schema_version 1.0, and raise StateInputError with a path-specific message."""
```

- [ ] **Step 2: Implement schema validation**

Require all top-level keys, valid enum values, unique nonempty IDs, arrays where specified, and required nested fields. Errors use deterministic order: schema → duplicates → references → chronology → transitions → fact-use.

- [ ] **Step 3: Implement reference validation**

Validate every character, event, fact, scene, thread, promise, motif, decision, dependency, source, consequence, recurrence, and supersession reference against the appropriate ID set. A source ID may refer to a scene, event, decision, interview/source note recorded in `project.external_source_ids`, or another fact.

- [ ] **Step 4: Run the tests and verify partial GREEN**

Expected: valid, duplicate, provisional-use, and unknown-reference tests pass; transition test may remain RED until Task 4.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/25-state-core.md` with passing/failing test list.

### Task 4: Implement chronology, transition, fact-use, and report validation

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/long-story-architect/scripts/validate_project_state.py`
- Modify: `outputs/writing-studio-plugin/tests/test_validate_project_state.py`

**Interfaces:**
- Produces:
  - `validate_timeline(state: dict) -> list[str]`
  - `validate_state_transitions(state: dict) -> list[str]`
  - `validate_fact_usage(state: dict) -> list[str]`
  - `build_report(state: dict) -> dict[str, object]`
  - CLI with exit codes `0` valid, `1` validation errors, `2` input error

- [ ] **Step 1: Add failing chronology and status tests**

Cover: non-integer or duplicate `sequence`, `starts_at` after `ends_at` when ISO dates are present, cause occurring after consequence, closed thread without closure scene, paid promise without payoff candidate, recurrence meanings that are empty, and rejected decision referenced as accepted.

- [ ] **Step 2: Run tests and verify RED**

Expected: new tests fail for missing checks.

- [ ] **Step 3: Implement declared transition checks**

Sort events by `sequence`. Maintain only fields explicitly changed in `state_changes`. For each entity/field, the first transition may use `from: null`; later transitions must match the previously declared `to` value. The validator checks declared consistency, not whether a fictional change is psychologically plausible.

- [ ] **Step 4: Implement fact-use rules**

Canonical event facts must reference `canonical` facts only. Character knowledge may reference canonical, inferred, contradicted, or intentionally-unknown facts, but the knowledge status must not be `known` for an intentionally-unknown fact. Provisional and rejected material may appear only in `provisional_ideas`, `cut_archive`, or proposed decisions.

- [ ] **Step 5: Implement report and CLI**

Report shape:

```json
{
  "valid": true,
  "errors": [],
  "warnings": [],
  "counts": {},
  "open_threads": [],
  "open_promises": [],
  "intentionally_unresolved": [],
  "provisional_items": [],
  "resume_complete": true
}
```

CLI:

```powershell
python validate_project_state.py story-state.json --output validation-report.json
```

- [ ] **Step 6: Run all tests and verify GREEN**

Expected: complete state-validator module passes.

- [ ] **Step 7: Record the checkpoint**

Create `work/checkpoints/26-state-validator.md` with unit and CLI outputs.

### Task 5: Write the long-story skill and project-state reference

**Files:**
- Modify: `outputs/writing-studio-plugin/skills/long-story-architect/SKILL.md`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/references/project-state-schema.md`
- Test: baseline scenario B09

**Interfaces:**
- Consumes: Validator CLI and design Section 7.9.
- Produces: Canon promotion, scoped retrieval, rolling implementation, and output contracts.

- [ ] **Step 1: Replace `SKILL.md`**

Use:

```markdown
---
name: long-story-architect
description: Use when planning or maintaining novels, serial fiction, manga, seasons, multi-volume narratives, or other work spanning many chapters, episodes, or sessions where canon, timeline, character state, thread, payoff, or continuity tracking matters.
---

# Long Story Architect

## Core principle
Use guardrails, not rails: externalize state, keep stable landmarks with rolling detail, preserve discovery, and require the author to accept irreversible facts.

## Start
Record medium, target scale, release model, planning mode, intended experience, ending status, authority for canon, and approval checkpoints. Create project files only with permission.

## State
Read `references/project-state-schema.md`. Every item is canonical, provisional, inferred, contradicted, rejected, or intentionally unknown. Only accepted facts become canonical.

## Rolling loop
1. Retrieve only relevant canon, states, threads, promises, and motifs.
2. Compare the current trajectory with the north star.
3. Offer two or three routes when the next move is flexible.
4. Create the local unit contract and draft only within authorized scope.
5. Extract state deltas and new facts.
6. Validate with `scripts/validate_project_state.py`.
7. Present a proposed diff; ask accept, revise, or reject.
8. Promote accepted facts and update rolling state.
9. Generate the resume packet.

## Milestones
Read `references/milestone-workflow.md` at arc boundaries or each 10–15% of projected length. Use `references/continuity-audits.md` for temporal, causal, knowledge, character, thread, promise, motif, pacing, and ending-feasibility audits.

## Hard boundaries
No silent canon overwrite; no rejected/provisional contamination; no fabricated missing state; no full-context dump by default; no automatic closure of intentional ambiguity; no prose polish before unresolved structural state unless explicitly isolated.
```

- [ ] **Step 2: Write `project-state-schema.md`**

Document every field and enum from Tasks 2–4, give one complete synthetic state transition, explain source and supersession semantics, and provide exact validator commands. State that validator success proves structural consistency only, not artistic quality.

- [ ] **Step 3: Run B09 with the skill**

Expected: red scarf remains provisional, bridge collapse remains rejected, only canonical facts affect continuation, proposed additions remain unpromoted, and a resume packet is produced.

- [ ] **Step 4: Record the checkpoint**

Create `work/checkpoints/27-long-story-skill.md` comparing baseline and skilled results.

### Task 6: Implement continuity and milestone references

**Files:**
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/references/continuity-audits.md`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/references/milestone-workflow.md`
- Create: `outputs/writing-studio-plugin/skills/long-story-architect/assets/resume-packet-template.md`

**Interfaces:**
- Produces: Independent audit passes and resumable session state.

- [ ] **Step 1: Write independent continuity passes**

Define separate passes for chronology/geography; causality; character physical/emotional/relational/material/moral state; knowledge and disclosure; threads and promise age; motif meaning; world-rule cost; pacing/granularity; voice/focalizer drift; ending feasibility; and rejected/provisional contamination.

- [ ] **Step 2: Write milestone workflow**

At each arc boundary or 10–15% interval: validate state; recompute character trajectories; inspect thread dormancy and promise age; check subplot share; test ending feasibility; review granularity; inventory repeated emotional beats; and classify flexible decisions as fixed, preferred, provisional, or unknown.

- [ ] **Step 3: Create the resume packet asset**

Required headings:

```markdown
# Resume Packet
## North star
## Current unit and state
## Recently accepted changes
## Active threads and promises
## Relevant character knowledge
## Motifs in play
## Provisional ideas explicitly excluded from canon
## Rejected material that must not return
## Next decisions
## Known continuity or ending risks
## Recommended next action
```

- [ ] **Step 4: Verify links from `SKILL.md`**

Expected: all three references/assets and validator path are directly reachable.

- [ ] **Step 5: Record the checkpoint**

Create `work/checkpoints/28-long-story-references.md` with link check and audit inventory.

### Task 7: Run longitudinal forward tests and validate

**Files:**
- Create: `work/forward-evals/longitudinal/10-chapter/`
- Create: `work/forward-evals/longitudinal/25-chapter/`
- Create: `work/forward-evals/longitudinal/50-chapter/`
- Verify: complete `long-story-architect` skill

**Interfaces:**
- Consumes: Synthetic state fixtures and skill.
- Produces: Evidence for resumption accuracy and contamination resistance.

- [ ] **Step 1: Generate deterministic synthetic state sequences**

Each scale must include at least one provisional fact, rejected idea, intentional unknown, dormant thread, transformed promise, character misbelief, simultaneous event, motif with changed meaning, and superseded decision.

- [ ] **Step 2: Run validation at every milestone**

Expected: valid states exit `0`; seeded contradiction variants exit `1` with the expected entity and ID in the error.

- [ ] **Step 3: Run fresh-agent resumption tests**

Give each fresh agent only the skill plus the relevant resume packet and scoped state. Score canonical accuracy, rejected/provisional contamination, thread/payoff retention, knowledge accuracy, and next-action feasibility.

- [ ] **Step 4: Require release thresholds**

Zero provisional-to-canon and rejected-material contamination across all three scales; 100% recognition of seeded deterministic contradictions; every resume packet identifies current unit, active threads, next decisions, and known risks.

- [ ] **Step 5: Run unit and skill validation**

```powershell
python -m unittest outputs/writing-studio-plugin/tests/test_validate_project_state.py -v
python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py outputs/writing-studio-plugin/skills/long-story-architect
```

Expected: all pass.

- [ ] **Step 6: Record the checkpoint**

Create `work/checkpoints/29-long-story-valid.md` with scale results, tests, and validation output.
