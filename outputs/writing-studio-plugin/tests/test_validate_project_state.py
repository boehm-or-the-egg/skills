import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


TESTS_DIRECTORY = Path(__file__).resolve().parent
PLUGIN_DIRECTORY = TESTS_DIRECTORY.parent
FIXTURES_DIRECTORY = TESTS_DIRECTORY / "fixtures"
VALID_FIXTURE_PATH = FIXTURES_DIRECTORY / "story-state-valid.json"
INVALID_FIXTURE_PATH = FIXTURES_DIRECTORY / "story-state-invalid.json"
MODULE_PATH = (
    PLUGIN_DIRECTORY
    / "skills"
    / "long-story-architect"
    / "scripts"
    / "validate_project_state.py"
)
SPEC = importlib.util.spec_from_file_location("validate_project_state", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load validate_project_state from {MODULE_PATH}")
VALIDATOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VALIDATOR
SPEC.loader.exec_module(VALIDATOR)

StateInputError = VALIDATOR.StateInputError
load_state = VALIDATOR.load_state
validate_state = VALIDATOR.validate_state


class StateFixtureTestCase(unittest.TestCase):
    def setUp(self):
        self.valid_state = json.loads(VALID_FIXTURE_PATH.read_text(encoding="utf-8"))
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.valid_path = Path(self.temporary_directory.name) / "story-state.json"
        self.valid_path.write_text(
            json.dumps(self.valid_state, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )


class StateValidationTests(StateFixtureTestCase):
    def state_with_duplicate_fact_ids(self):
        state = copy.deepcopy(self.valid_state)
        state["facts"].append(copy.deepcopy(state["facts"][0]))
        return state

    def state_with_provisional_fact_in_canonical_event(self):
        state = copy.deepcopy(self.valid_state)
        provisional_id = next(
            fact["id"] for fact in state["facts"] if fact["state"] == "provisional"
        )
        first_event = min(state["events"], key=lambda event: (event["sequence"], event["id"]))
        first_event["fact_ids"].append(provisional_id)
        return state

    def state_with_unknown_character_reference(self):
        state = copy.deepcopy(self.valid_state)
        first_event = min(state["events"], key=lambda event: (event["sequence"], event["id"]))
        first_event["participant_ids"][0] = "character-missing"
        return state

    def state_with_transition_from_wrong_value(self):
        state = copy.deepcopy(self.valid_state)
        transitions = []
        for event in sorted(state["events"], key=lambda item: (item["sequence"], item["id"])):
            for change in event["state_changes"]:
                if change["entity_id"] == "character-001" and change["field"] == "trust":
                    transitions.append(change)
        transitions[1]["from"] = "impossible-prior-value"
        return state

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


class StateInputTests(StateFixtureTestCase):
    def test_invalid_json_raises_path_specific_state_input_error(self):
        path = Path(self.temporary_directory.name) / "invalid.json"
        path.write_text("{not-json\n", encoding="utf-8")
        with self.assertRaises(StateInputError) as raised:
            load_state(path)
        self.assertIn(str(path), str(raised.exception))
        self.assertIn("JSON", str(raised.exception))

    def test_non_object_root_raises_path_specific_state_input_error(self):
        path = Path(self.temporary_directory.name) / "array.json"
        path.write_text("[]\n", encoding="utf-8")
        with self.assertRaises(StateInputError) as raised:
            load_state(path)
        self.assertIn(str(path), str(raised.exception))
        self.assertIn("object", str(raised.exception))

    def test_wrong_schema_version_raises_path_specific_state_input_error(self):
        path = Path(self.temporary_directory.name) / "wrong-version.json"
        state = copy.deepcopy(self.valid_state)
        state["schema_version"] = "2.0"
        path.write_text(json.dumps(state) + "\n", encoding="utf-8")
        with self.assertRaises(StateInputError) as raised:
            load_state(path)
        self.assertIn(str(path), str(raised.exception))
        self.assertIn("schema_version", str(raised.exception))
        self.assertIn("1.0", str(raised.exception))


class StateSchemaTests(StateFixtureTestCase):
    def test_requires_every_top_level_field(self):
        for field in (
            "schema_version",
            "project",
            "facts",
            "characters",
            "events",
            "scenes",
            "threads",
            "promises",
            "motifs",
            "world_rules",
            "decisions",
            "provisional_ideas",
            "cut_archive",
            "resume",
        ):
            with self.subTest(field=field):
                state = copy.deepcopy(self.valid_state)
                del state[field]
                errors = validate_state(state)["errors"]
                self.assertTrue(any(f"$.{field}" in error for error in errors))

    def test_requires_every_project_north_star_and_resume_field(self):
        required = {
            "project": (
                "id",
                "title",
                "medium",
                "planning_mode",
                "ending_status",
                "north_star",
                "external_source_ids",
            ),
            "north_star": (
                "premise",
                "intended_experience",
                "central_question",
                "ending_vector",
                "formal_principle",
                "must_not_become",
            ),
            "resume": (
                "current_unit",
                "active_threads",
                "next_decisions",
                "recent_changes",
                "known_risks",
            ),
        }
        for owner, fields in required.items():
            for field in fields:
                with self.subTest(owner=owner, field=field):
                    state = copy.deepcopy(self.valid_state)
                    if owner == "north_star":
                        del state["project"]["north_star"][field]
                        path = f"$.project.north_star.{field}"
                    else:
                        del state[owner][field]
                        path = f"$.{owner}.{field}"
                    self.assertTrue(
                        any(path in error for error in validate_state(state)["errors"])
                    )

    def test_requires_every_entity_and_nested_field(self):
        required = {
            "facts": ("id", "state", "statement", "source_id", "effective_from", "confidence", "supersedes"),
            "characters": ("id", "display_name", "current_state", "knowledge"),
            "events": ("id", "sequence", "time_label", "starts_at", "ends_at", "location", "participant_ids", "cause_ids", "consequence_ids", "fact_ids", "state_changes"),
            "scenes": ("id", "status", "event_ids", "thread_ids", "promise_ids", "motif_ids", "viewpoint_character_id", "intended_change"),
            "threads": ("id", "status", "opened_scene_id", "last_advanced_scene_id", "target_window", "dependency_ids"),
            "promises": ("id", "status", "created_scene_id", "expected_scale", "due_window", "payoff_candidate_ids"),
            "motifs": ("id", "recurrences"),
            "world_rules": ("id", "state", "rule", "exceptions", "evidence_fact_ids", "cost"),
            "decisions": ("id", "date", "owner", "status", "choice", "reason", "supersedes"),
            "provisional_ideas": ("id", "description", "source_id", "status"),
            "cut_archive": ("id", "description", "source_id", "status"),
        }
        for collection, fields in required.items():
            for field in fields:
                with self.subTest(collection=collection, field=field):
                    state = copy.deepcopy(self.valid_state)
                    del state[collection][0][field]
                    path = f"$.{collection}[0].{field}"
                    self.assertTrue(
                        any(path in error for error in validate_state(state)["errors"])
                    )

        nested = {
            ("characters", "knowledge"): ("fact_id", "status", "learned_event_id"),
            ("events", "state_changes"): ("entity_id", "field", "from", "to"),
            ("motifs", "recurrences"): ("scene_id", "meaning"),
        }
        for (collection, nested_field), fields in nested.items():
            for field in fields:
                with self.subTest(collection=collection, nested=nested_field, field=field):
                    state = copy.deepcopy(self.valid_state)
                    del state[collection][0][nested_field][0][field]
                    path = f"$.{collection}[0].{nested_field}[0].{field}"
                    self.assertTrue(
                        any(path in error for error in validate_state(state)["errors"])
                    )

    def test_rejects_wrong_container_types(self):
        cases = (
            (("project",), []),
            (("project", "north_star"), []),
            (("project", "external_source_ids"), {}),
            (("facts",), {}),
            (("characters", 0, "current_state"), []),
            (("characters", 0, "knowledge"), {}),
            (("events", 0, "participant_ids"), {}),
            (("events", 0, "state_changes"), {}),
            (("motifs", 0, "recurrences"), {}),
            (("resume", "active_threads"), {}),
        )
        for path, replacement in cases:
            with self.subTest(path=path):
                state = copy.deepcopy(self.valid_state)
                target = state
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = replacement
                json_path = "$" + "".join(
                    f"[{part}]" if isinstance(part, int) else f".{part}" for part in path
                )
                self.assertTrue(
                    any(json_path in error for error in validate_state(state)["errors"])
                )

    def test_rejects_null_for_every_required_object_and_collection_container(self):
        cases = (
            (("project",), "object"),
            (("resume",), "object"),
            (("project", "north_star"), "object"),
            (("facts",), "list"),
            (("characters",), "list"),
            (("events",), "list"),
            (("scenes",), "list"),
            (("threads",), "list"),
            (("promises",), "list"),
            (("motifs",), "list"),
            (("world_rules",), "list"),
            (("decisions",), "list"),
            (("provisional_ideas",), "list"),
            (("cut_archive",), "list"),
        )
        for path, expected_type in cases:
            with self.subTest(path=path):
                state = copy.deepcopy(self.valid_state)
                target = state
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = None
                json_path = "$" + "".join(f".{part}" for part in path)
                errors = validate_state(state)["errors"]
                self.assertTrue(
                    any(json_path in error and expected_type in error for error in errors),
                    errors,
                )

    def test_rejects_invalid_enum_values(self):
        cases = (
            (("project", "planning_mode"), "improvised"),
            (("project", "ending_status"), "guaranteed"),
            (("facts", 0, "state"), "maybe"),
            (("characters", 0, "knowledge", 0, "status"), "forgotten"),
            (("scenes", 0, "status"), "published"),
            (("threads", 0, "status"), "paused"),
            (("promises", 0, "status"), "abandoned"),
            (("world_rules", 0, "state"), "optional"),
            (("decisions", 0, "status"), "pending"),
        )
        for path, replacement in cases:
            with self.subTest(path=path):
                state = copy.deepcopy(self.valid_state)
                target = state
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = replacement
                json_path = "$" + "".join(
                    f"[{part}]" if isinstance(part, int) else f".{part}" for part in path
                )
                self.assertTrue(
                    any(json_path in error for error in validate_state(state)["errors"])
                )

    def test_rejects_empty_entity_and_external_source_ids(self):
        cases = (
            ("project", None),
            ("external_source_ids", None),
            ("facts", 0),
            ("characters", 0),
            ("events", 0),
            ("scenes", 0),
            ("threads", 0),
            ("promises", 0),
            ("motifs", 0),
            ("world_rules", 0),
            ("decisions", 0),
            ("provisional_ideas", 0),
            ("cut_archive", 0),
        )
        for collection, index in cases:
            with self.subTest(collection=collection):
                state = copy.deepcopy(self.valid_state)
                if collection == "project":
                    state["project"]["id"] = ""
                elif collection == "external_source_ids":
                    state["project"]["external_source_ids"][0] = ""
                else:
                    state[collection][index]["id"] = ""
                self.assertTrue(
                    any("id" in error and "nonempty" in error for error in validate_state(state)["errors"])
                )


class StateReferenceTests(StateFixtureTestCase):
    def test_rejects_cross_collection_and_external_source_id_collisions(self):
        states = []
        cross_collection = copy.deepcopy(self.valid_state)
        cross_collection["characters"][0]["id"] = "fact-001"
        states.append(cross_collection)
        external_collision = copy.deepcopy(self.valid_state)
        external_collision["project"]["external_source_ids"][0] = "fact-001"
        states.append(external_collision)
        for state in states:
            with self.subTest(state=state):
                self.assertIn("duplicate id fact-001", validate_state(state)["errors"])

    def test_rejects_project_id_collision_with_entity_id(self):
        state = copy.deepcopy(self.valid_state)
        state["project"]["id"] = "fact-001"
        self.assertIn("duplicate id fact-001", validate_state(state)["errors"])

    def test_accepts_every_allowed_fact_source_namespace(self):
        for source_id in (
            "scene-001",
            "event-001",
            "decision-001",
            "source-note-001",
            "fact-004",
        ):
            with self.subTest(source_id=source_id):
                state = copy.deepcopy(self.valid_state)
                state["facts"][0]["source_id"] = source_id
                self.assertEqual(validate_state(state)["errors"], [])

    def test_rejects_unknown_fact_source(self):
        state = copy.deepcopy(self.valid_state)
        state["facts"][0]["source_id"] = "source-missing"
        errors = validate_state(state)["errors"]
        self.assertTrue(any("unknown source" in error and "source-missing" in error for error in errors))

    def test_rejects_self_source(self):
        state = copy.deepcopy(self.valid_state)
        state["facts"][0]["source_id"] = "fact-001"
        errors = validate_state(state)["errors"]
        self.assertTrue(any("self-source" in error and "fact-001" in error for error in errors))

    def test_rejects_unknown_and_wrong_namespace_references_by_owner_and_field(self):
        cases = (
            ("fact supersedes unknown", "fact", "fact-001", "supersedes", "fact-missing", lambda state: state["facts"][0]["supersedes"].append("fact-missing")),
            ("fact supersedes wrong namespace", "fact", "fact-001", "supersedes", "character-001", lambda state: state["facts"][0]["supersedes"].append("character-001")),
            ("fact source unknown", "fact", "fact-001", "source_id", "source-missing", lambda state: state["facts"][0].__setitem__("source_id", "source-missing")),
            ("fact source wrong namespace", "fact", "fact-001", "source_id", "character-001", lambda state: state["facts"][0].__setitem__("source_id", "character-001")),
            ("knowledge fact unknown", "character", "character-001", "knowledge.fact_id", "fact-missing", lambda state: state["characters"][0]["knowledge"][0].__setitem__("fact_id", "fact-missing")),
            ("knowledge fact wrong namespace", "character", "character-001", "knowledge.fact_id", "event-001", lambda state: state["characters"][0]["knowledge"][0].__setitem__("fact_id", "event-001")),
            ("knowledge event unknown", "character", "character-001", "knowledge.learned_event_id", "event-missing", lambda state: state["characters"][0]["knowledge"][0].__setitem__("learned_event_id", "event-missing")),
            ("knowledge event wrong namespace", "character", "character-001", "knowledge.learned_event_id", "fact-001", lambda state: state["characters"][0]["knowledge"][0].__setitem__("learned_event_id", "fact-001")),
            ("event participant unknown", "event", "event-001", "participant_ids", "character-missing", lambda state: state["events"][0]["participant_ids"].__setitem__(0, "character-missing")),
            ("event participant wrong namespace", "event", "event-001", "participant_ids", "fact-001", lambda state: state["events"][0]["participant_ids"].__setitem__(0, "fact-001")),
            ("event cause unknown", "event", "event-003", "cause_ids", "event-missing", lambda state: state["events"][2]["cause_ids"].__setitem__(0, "event-missing")),
            ("event cause wrong namespace", "event", "event-003", "cause_ids", "fact-001", lambda state: state["events"][2]["cause_ids"].__setitem__(0, "fact-001")),
            ("event consequence unknown", "event", "event-001", "consequence_ids", "event-missing", lambda state: state["events"][0]["consequence_ids"].__setitem__(0, "event-missing")),
            ("event consequence wrong namespace", "event", "event-001", "consequence_ids", "fact-001", lambda state: state["events"][0]["consequence_ids"].__setitem__(0, "fact-001")),
            ("event fact unknown", "event", "event-001", "fact_ids", "fact-missing", lambda state: state["events"][0]["fact_ids"].__setitem__(0, "fact-missing")),
            ("event fact wrong namespace", "event", "event-001", "fact_ids", "scene-001", lambda state: state["events"][0]["fact_ids"].__setitem__(0, "scene-001")),
            ("state change entity unknown", "event", "event-001", "state_changes.entity_id", "character-missing", lambda state: state["events"][0]["state_changes"][0].__setitem__("entity_id", "character-missing")),
            ("state change entity wrong namespace", "event", "event-001", "state_changes.entity_id", "fact-001", lambda state: state["events"][0]["state_changes"][0].__setitem__("entity_id", "fact-001")),
            ("scene event unknown", "scene", "scene-001", "event_ids", "event-missing", lambda state: state["scenes"][0]["event_ids"].__setitem__(0, "event-missing")),
            ("scene event wrong namespace", "scene", "scene-001", "event_ids", "fact-001", lambda state: state["scenes"][0]["event_ids"].__setitem__(0, "fact-001")),
            ("scene thread unknown", "scene", "scene-001", "thread_ids", "thread-missing", lambda state: state["scenes"][0]["thread_ids"].__setitem__(0, "thread-missing")),
            ("scene thread wrong namespace", "scene", "scene-001", "thread_ids", "fact-001", lambda state: state["scenes"][0]["thread_ids"].__setitem__(0, "fact-001")),
            ("scene promise unknown", "scene", "scene-001", "promise_ids", "promise-missing", lambda state: state["scenes"][0]["promise_ids"].__setitem__(0, "promise-missing")),
            ("scene promise wrong namespace", "scene", "scene-001", "promise_ids", "fact-001", lambda state: state["scenes"][0]["promise_ids"].__setitem__(0, "fact-001")),
            ("scene motif unknown", "scene", "scene-001", "motif_ids", "motif-missing", lambda state: state["scenes"][0]["motif_ids"].__setitem__(0, "motif-missing")),
            ("scene motif wrong namespace", "scene", "scene-001", "motif_ids", "fact-001", lambda state: state["scenes"][0]["motif_ids"].__setitem__(0, "fact-001")),
            ("scene viewpoint unknown", "scene", "scene-001", "viewpoint_character_id", "character-missing", lambda state: state["scenes"][0].__setitem__("viewpoint_character_id", "character-missing")),
            ("scene viewpoint wrong namespace", "scene", "scene-001", "viewpoint_character_id", "fact-001", lambda state: state["scenes"][0].__setitem__("viewpoint_character_id", "fact-001")),
            ("thread opened scene unknown", "thread", "thread-001", "opened_scene_id", "scene-missing", lambda state: state["threads"][0].__setitem__("opened_scene_id", "scene-missing")),
            ("thread opened scene wrong namespace", "thread", "thread-001", "opened_scene_id", "fact-001", lambda state: state["threads"][0].__setitem__("opened_scene_id", "fact-001")),
            ("thread last scene unknown", "thread", "thread-001", "last_advanced_scene_id", "scene-missing", lambda state: state["threads"][0].__setitem__("last_advanced_scene_id", "scene-missing")),
            ("thread last scene wrong namespace", "thread", "thread-001", "last_advanced_scene_id", "fact-001", lambda state: state["threads"][0].__setitem__("last_advanced_scene_id", "fact-001")),
            ("thread dependency unknown", "thread", "thread-002", "dependency_ids", "thread-missing", lambda state: state["threads"][1]["dependency_ids"].__setitem__(0, "thread-missing")),
            ("thread dependency wrong namespace", "thread", "thread-002", "dependency_ids", "fact-001", lambda state: state["threads"][1]["dependency_ids"].__setitem__(0, "fact-001")),
            ("promise created scene unknown", "promise", "promise-001", "created_scene_id", "scene-missing", lambda state: state["promises"][0].__setitem__("created_scene_id", "scene-missing")),
            ("promise created scene wrong namespace", "promise", "promise-001", "created_scene_id", "fact-001", lambda state: state["promises"][0].__setitem__("created_scene_id", "fact-001")),
            ("promise payoff unknown", "promise", "promise-001", "payoff_candidate_ids", "scene-missing", lambda state: state["promises"][0]["payoff_candidate_ids"].__setitem__(0, "scene-missing")),
            ("promise payoff wrong namespace", "promise", "promise-001", "payoff_candidate_ids", "fact-001", lambda state: state["promises"][0]["payoff_candidate_ids"].__setitem__(0, "fact-001")),
            ("motif recurrence scene unknown", "motif", "motif-001", "recurrences.scene_id", "scene-missing", lambda state: state["motifs"][0]["recurrences"][0].__setitem__("scene_id", "scene-missing")),
            ("motif recurrence scene wrong namespace", "motif", "motif-001", "recurrences.scene_id", "fact-001", lambda state: state["motifs"][0]["recurrences"][0].__setitem__("scene_id", "fact-001")),
            ("world rule evidence unknown", "world_rule", "world-rule-001", "evidence_fact_ids", "fact-missing", lambda state: state["world_rules"][0]["evidence_fact_ids"].__setitem__(0, "fact-missing")),
            ("world rule evidence wrong namespace", "world_rule", "world-rule-001", "evidence_fact_ids", "event-001", lambda state: state["world_rules"][0]["evidence_fact_ids"].__setitem__(0, "event-001")),
            ("decision supersedes unknown", "decision", "decision-004", "supersedes", "decision-missing", lambda state: state["decisions"][3]["supersedes"].__setitem__(0, "decision-missing")),
            ("decision supersedes wrong namespace", "decision", "decision-004", "supersedes", "fact-001", lambda state: state["decisions"][3]["supersedes"].__setitem__(0, "fact-001")),
            ("provisional source unknown", "provisional_idea", "provisional-idea-001", "source_id", "source-missing", lambda state: state["provisional_ideas"][0].__setitem__("source_id", "source-missing")),
            ("provisional source wrong namespace", "provisional_idea", "provisional-idea-001", "source_id", "character-001", lambda state: state["provisional_ideas"][0].__setitem__("source_id", "character-001")),
            ("cut source unknown", "cut_item", "cut-item-001", "source_id", "source-missing", lambda state: state["cut_archive"][0].__setitem__("source_id", "source-missing")),
            ("cut source wrong namespace", "cut_item", "cut-item-001", "source_id", "character-001", lambda state: state["cut_archive"][0].__setitem__("source_id", "character-001")),
        )
        for name, owner_kind, owner_id, field, target, mutate in cases:
            with self.subTest(name=name):
                state = copy.deepcopy(self.valid_state)
                mutate(state)
                errors = validate_state(state)["errors"]
                self.assertTrue(
                    any(
                        all(fragment in error for fragment in (owner_kind, owner_id, field, target))
                        for error in errors
                    ),
                    f"missing owner/field/target reference error for {name}: {errors}",
                )


class StateChronologyTests(StateFixtureTestCase):
    def test_sequence_requires_integer_and_rejects_boolean(self):
        for value in (True, 1.5, "1"):
            with self.subTest(value=value):
                state = copy.deepcopy(self.valid_state)
                state["events"][0]["sequence"] = value
                self.assertTrue(
                    any("sequence" in error and "integer" in error for error in validate_state(state)["errors"])
                )

    def test_malformed_sequence_uses_sentinel_for_chronology_error_ordering(self):
        state = copy.deepcopy(self.valid_state)
        malformed_event = state["events"][0]
        malformed_event["sequence"] = ["not", "orderable"]
        malformed_event["starts_at"] = "2042-04-04"
        well_formed_event = state["events"][1]
        well_formed_event["starts_at"] = "2042-04-05"

        first = VALIDATOR.validate_timeline(state)
        second = VALIDATOR.validate_timeline(copy.deepcopy(state))

        self.assertEqual(first, second)
        well_formed_position = next(
            index
            for index, error in enumerate(first)
            if all(fragment in error for fragment in ("event-002", "starts_at", "ends_at"))
        )
        malformed_position = next(
            index
            for index, error in enumerate(first)
            if all(
                fragment in error
                for fragment in ("event-001", "malformed sequence", "starts_at", "ends_at")
            )
        )
        self.assertLess(well_formed_position, malformed_position)

    def test_rejects_duplicate_sequence(self):
        state = copy.deepcopy(self.valid_state)
        state["events"][1]["sequence"] = state["events"][0]["sequence"]
        self.assertTrue(any("duplicate sequence 1" in error for error in validate_state(state)["errors"]))

    def test_rejects_inverted_iso_date_interval(self):
        state = copy.deepcopy(self.valid_state)
        state["events"][0]["starts_at"] = "2042-04-04"
        errors = validate_state(state)["errors"]
        self.assertTrue(any("starts_at" in error and "ends_at" in error for error in errors))

    def test_rejects_cause_that_occurs_later(self):
        state = copy.deepcopy(self.valid_state)
        state["events"][0]["cause_ids"].append("event-004")
        errors = validate_state(state)["errors"]
        self.assertTrue(any("cause" in error and "event-004" in error for error in errors))

    def test_accepts_equal_date_simultaneity_with_unique_sequences(self):
        event_one, event_two = self.valid_state["events"][:2]
        self.assertEqual((event_one["starts_at"], event_one["ends_at"]), (event_two["starts_at"], event_two["ends_at"]))
        self.assertNotEqual(event_one["sequence"], event_two["sequence"])
        self.assertEqual(validate_state(copy.deepcopy(self.valid_state))["errors"], [])


class StateTransitionAndFactUseTests(StateFixtureTestCase):
    def test_accepts_null_first_transition_and_interleaved_independent_fields(self):
        changes = [
            (event["sequence"], change)
            for event in self.valid_state["events"]
            for change in event["state_changes"]
            if change["entity_id"] == "character-001"
        ]
        self.assertIsNone(changes[0][1]["from"])
        self.assertEqual([change["field"] for _, change in changes[:3]], ["trust", "duty", "trust"])
        self.assertEqual(validate_state(copy.deepcopy(self.valid_state))["errors"], [])

    def test_transitions_sort_events_by_sequence_and_id_not_storage_order(self):
        state = copy.deepcopy(self.valid_state)
        state["events"] = list(reversed(state["events"]))
        self.assertEqual(validate_state(state)["errors"], [])

    def test_accepts_non_null_first_declared_transition(self):
        state = copy.deepcopy(self.valid_state)
        state["events"][0]["state_changes"][0]["from"] = "preexisting-value"
        self.assertEqual(validate_state(state)["errors"], [])

    def test_transition_tie_breaks_equal_sequence_by_event_id(self):
        state = copy.deepcopy(self.valid_state)
        lower_id_event = {
            "id": "event-tie-a",
            "sequence": 5,
            "time_label": "Tie-break lower ID",
            "starts_at": "2042-04-07",
            "ends_at": "2042-04-07",
            "location": "test-channel",
            "participant_ids": ["character-002"],
            "cause_ids": [],
            "consequence_ids": [],
            "fact_ids": [],
            "state_changes": [
                {
                    "entity_id": "character-002",
                    "field": "signal",
                    "from": "initial",
                    "to": "middle",
                }
            ],
        }
        higher_id_event = copy.deepcopy(lower_id_event)
        higher_id_event["id"] = "event-tie-b"
        higher_id_event["time_label"] = "Tie-break higher ID"
        higher_id_event["state_changes"][0]["from"] = "middle"
        higher_id_event["state_changes"][0]["to"] = "final"
        state["events"].extend([higher_id_event, lower_id_event])

        errors = validate_state(state)["errors"]

        self.assertTrue(any("duplicate sequence 5" in error for error in errors))
        self.assertFalse(any("transition" in error for error in errors), errors)

    def test_rejects_rejected_fact_used_by_canonical_event(self):
        state = copy.deepcopy(self.valid_state)
        state["events"][0]["fact_ids"].append("fact-005")
        errors = validate_state(state)["errors"]
        self.assertTrue(any("rejected" in error and "fact-005" in error for error in errors))

    def test_rejects_intentionally_unknown_fact_marked_known(self):
        state = copy.deepcopy(self.valid_state)
        knowledge = next(
            item for item in state["characters"][0]["knowledge"] if item["fact_id"] == "fact-003"
        )
        knowledge["status"] = "known"
        errors = validate_state(state)["errors"]
        self.assertTrue(any("intentionally-unknown" in error and "known" in error for error in errors))

    def test_rejects_closed_thread_without_closure_scene(self):
        state = copy.deepcopy(self.valid_state)
        thread = next(item for item in state["threads"] if item["status"] == "closed")
        thread["last_advanced_scene_id"] = ""
        errors = validate_state(state)["errors"]
        self.assertTrue(any("closed" in error and "last_advanced_scene_id" in error for error in errors))

    def test_rejects_paid_promise_without_payoff_candidate(self):
        state = copy.deepcopy(self.valid_state)
        promise = next(item for item in state["promises"] if item["status"] == "paid")
        promise["payoff_candidate_ids"] = []
        errors = validate_state(state)["errors"]
        self.assertTrue(any("paid" in error and "payoff_candidate_ids" in error for error in errors))

    def test_rejects_empty_motif_recurrence_meaning(self):
        state = copy.deepcopy(self.valid_state)
        state["motifs"][0]["recurrences"][0]["meaning"] = ""
        errors = validate_state(state)["errors"]
        self.assertTrue(any("meaning" in error and "nonempty" in error for error in errors))

    def test_rejects_rejected_decision_as_canonical_fact_source(self):
        state = copy.deepcopy(self.valid_state)
        state["facts"][0]["source_id"] = "decision-002"
        errors = validate_state(state)["errors"]
        self.assertTrue(any("rejected decision" in error and "decision-002" in error for error in errors))


class StateDeterminismAndReportTests(StateFixtureTestCase):
    def test_invalid_fixture_is_deterministic_and_malformed_nodes_do_not_crash(self):
        state = json.loads(INVALID_FIXTURE_PATH.read_text(encoding="utf-8"))
        first = validate_state(copy.deepcopy(state))
        second = validate_state(copy.deepcopy(state))
        self.assertEqual(first, second)
        self.assertGreater(len(first["errors"]), 5)

    def test_errors_follow_phase_order(self):
        state = json.loads(INVALID_FIXTURE_PATH.read_text(encoding="utf-8"))
        errors = validate_state(state)["errors"]
        phase_fragments = (
            ("$.project.planning_mode",),
            ("duplicate id fact-001",),
            ("unknown character",),
            ("duplicate sequence",),
            ("transition",),
            ("event", "event-001", "fact-002", "provisional"),
        )
        positions = [
            next(
                index
                for index, error in enumerate(errors)
                if all(fragment in error for fragment in fragments)
            )
            for fragments in phase_fragments
        ]
        self.assertEqual(positions, sorted(positions))

    def test_core_errors_follow_schema_duplicate_reference_phase_order(self):
        state = copy.deepcopy(self.valid_state)
        state["project"]["ending_status"] = "guaranteed"
        state["facts"].append(copy.deepcopy(state["facts"][0]))
        state["events"][0]["participant_ids"][0] = "character-missing"

        errors = validate_state(state)["errors"]

        schema = next(index for index, error in enumerate(errors) if "$.project.ending_status" in error)
        duplicate = errors.index("duplicate id fact-001")
        reference = next(
            index
            for index, error in enumerate(errors)
            if all(fragment in error for fragment in ("event", "event-001", "participant_ids", "character-missing"))
        )
        self.assertLess(schema, duplicate)
        self.assertLess(duplicate, reference)

    def test_schema_errors_sort_by_json_path(self):
        state = copy.deepcopy(self.valid_state)
        state["project"]["planning_mode"] = "improvised"
        state["project"]["ending_status"] = "guaranteed"
        errors = validate_state(state)["errors"]
        ending = next(index for index, error in enumerate(errors) if "$.project.ending_status" in error)
        planning = next(index for index, error in enumerate(errors) if "$.project.planning_mode" in error)
        self.assertLess(ending, planning)

    def test_duplicate_errors_sort_by_duplicated_id(self):
        state = copy.deepcopy(self.valid_state)
        scene_collision = copy.deepcopy(state["facts"][0])
        scene_collision["id"] = "scene-001"
        state["facts"].append(scene_collision)
        state["cut_archive"][0]["id"] = "fact-001"
        errors = validate_state(state)["errors"]
        fact_duplicate = errors.index("duplicate id fact-001")
        scene_duplicate = errors.index("duplicate id scene-001")
        self.assertLess(fact_duplicate, scene_duplicate)

    def test_reference_errors_sort_by_owner_kind_id_field_and_target(self):
        state = copy.deepcopy(self.valid_state)
        state["characters"].append(
            {
                "id": "zulu-owner",
                "display_name": "Synthetic late-sorting owner",
                "current_state": {},
                "knowledge": [
                    {
                        "fact_id": "middle-target",
                        "status": "suspected",
                        "learned_event_id": "event-001",
                    }
                ],
            }
        )
        alpha_owner = {
            "id": "alpha-owner",
            "sequence": 7,
            "time_label": "Lexically early event owner",
            "starts_at": "2042-04-09",
            "ends_at": "2042-04-09",
            "location": "test-channel",
            "participant_ids": ["zulu-target", "alpha-field-target"],
            "cause_ids": [],
            "consequence_ids": [],
            "fact_ids": ["zulu-field-target", "zulu-tie-target", "alpha-tie-target"],
            "state_changes": [],
        }
        omega_owner = copy.deepcopy(alpha_owner)
        omega_owner["id"] = "omega-owner"
        omega_owner["sequence"] = 8
        omega_owner["time_label"] = "Lexically late event owner"
        omega_owner["participant_ids"] = ["alpha-target"]
        omega_owner["fact_ids"] = []
        state["events"].extend([omega_owner, alpha_owner])
        errors = validate_state(state)["errors"]
        expected = (
            ("character", "zulu-owner", "knowledge.fact_id", "middle-target"),
            ("event", "alpha-owner", "fact_ids", "alpha-tie-target"),
            ("event", "alpha-owner", "fact_ids", "zulu-field-target"),
            ("event", "alpha-owner", "fact_ids", "zulu-tie-target"),
            ("event", "alpha-owner", "participant_ids", "alpha-field-target"),
            ("event", "alpha-owner", "participant_ids", "zulu-target"),
            ("event", "omega-owner", "participant_ids", "alpha-target"),
        )
        positions = [
            next(
                index for index, error in enumerate(errors)
                if all(fragment in error for fragment in fragments)
            )
            for fragments in expected
        ]
        self.assertEqual(positions, sorted(positions))

    def test_chronology_errors_sort_by_sequence_and_event_id_with_ties(self):
        state = copy.deepcopy(self.valid_state)
        zulu_time = {
            "id": "zulu-time",
            "sequence": 5,
            "time_label": "Lower sequence, later ID",
            "starts_at": "2042-04-10",
            "ends_at": "2042-04-09",
            "location": "test-channel",
            "participant_ids": ["character-002"],
            "cause_ids": [],
            "consequence_ids": [],
            "fact_ids": [],
            "state_changes": [],
        }
        alpha_time = copy.deepcopy(zulu_time)
        alpha_time["id"] = "alpha-time"
        alpha_time["sequence"] = 6
        alpha_time["time_label"] = "Higher sequence, earlier ID"
        alpha_time["starts_at"] = "2042-04-11"
        alpha_time["ends_at"] = "2042-04-10"
        zeta_tie = copy.deepcopy(zulu_time)
        zeta_tie["id"] = "zeta-tie"
        zeta_tie["sequence"] = 7
        zeta_tie["time_label"] = "Equal-sequence later ID"
        zeta_tie["starts_at"] = "2042-04-12"
        zeta_tie["ends_at"] = "2042-04-11"
        alpha_tie = copy.deepcopy(zeta_tie)
        alpha_tie["id"] = "alpha-tie"
        alpha_tie["time_label"] = "Equal-sequence earlier ID"
        state["events"].extend([alpha_time, zulu_time, zeta_tie, alpha_tie])
        errors = validate_state(state)["errors"]
        expected = (
            ("zulu-time", "sequence 5", "starts_at", "ends_at"),
            ("alpha-time", "sequence 6", "starts_at", "ends_at"),
            ("alpha-tie", "sequence 7", "starts_at", "ends_at"),
            ("zeta-tie", "sequence 7", "starts_at", "ends_at"),
        )
        positions = [
            next(
                index for index, error in enumerate(errors)
                if all(fragment in error for fragment in fragments)
            )
            for fragments in expected
        ]
        self.assertEqual(positions, sorted(positions))

    def test_transition_errors_sort_by_entity_id_field_and_sequence(self):
        state = copy.deepcopy(self.valid_state)
        state["events"] = list(reversed(state["events"]))
        event_four = next(event for event in state["events"] if event["id"] == "event-004")
        event_three = next(event for event in state["events"] if event["id"] == "event-003")
        event_four["state_changes"][0]["from"] = "wrong-later-value"
        event_three["state_changes"][0]["from"] = "wrong-earlier-value"
        event_four["state_changes"].append(
            {
                "entity_id": "character-001",
                "field": "duty",
                "from": "wrong-duty-value",
                "to": "resting",
            }
        )
        character_two_first = {
            "id": "event-005",
            "sequence": 5,
            "time_label": "Character two first signal",
            "starts_at": "2042-04-07",
            "ends_at": "2042-04-07",
            "location": "test-channel",
            "participant_ids": ["character-002"],
            "cause_ids": [],
            "consequence_ids": [],
            "fact_ids": [],
            "state_changes": [
                {
                    "entity_id": "character-002",
                    "field": "signal",
                    "from": "initial",
                    "to": "middle",
                }
            ],
        }
        character_two_later = copy.deepcopy(character_two_first)
        character_two_later["id"] = "event-006"
        character_two_later["sequence"] = 6
        character_two_later["time_label"] = "Character two mismatched signal"
        character_two_later["starts_at"] = "2042-04-08"
        character_two_later["ends_at"] = "2042-04-08"
        character_two_later["state_changes"][0]["from"] = "wrong-signal-value"
        character_two_later["state_changes"][0]["to"] = "final"
        state["events"].extend([character_two_later, character_two_first])
        errors = validate_state(state)["errors"]
        expected = (
            ("transition", "character-001", "duty", "event-004", "sequence 4"),
            ("transition", "character-001", "trust", "event-003", "sequence 3"),
            ("transition", "character-001", "trust", "event-004", "sequence 4"),
            ("transition", "character-002", "signal", "event-006", "sequence 6"),
        )
        positions = [
            next(
                index for index, error in enumerate(errors)
                if all(fragment in error for fragment in fragments)
            )
            for fragments in expected
        ]
        self.assertEqual(positions, sorted(positions))

    def test_fact_use_errors_sort_by_context_kind_id_and_fact_id(self):
        state = copy.deepcopy(self.valid_state)
        state["characters"].append(
            {
                "id": "zulu-context",
                "display_name": "Synthetic late-sorting context",
                "current_state": {},
                "knowledge": [
                    {
                        "fact_id": "fact-003",
                        "status": "known",
                        "learned_event_id": "event-001",
                    }
                ],
            }
        )
        alpha_context = {
            "id": "alpha-context",
            "sequence": 7,
            "time_label": "Lexically early fact-use context",
            "starts_at": "2042-04-09",
            "ends_at": "2042-04-09",
            "location": "test-channel",
            "participant_ids": ["character-002"],
            "cause_ids": [],
            "consequence_ids": [],
            "fact_ids": ["fact-005", "fact-002"],
            "state_changes": [],
        }
        omega_context = copy.deepcopy(alpha_context)
        omega_context["id"] = "omega-context"
        omega_context["sequence"] = 8
        omega_context["time_label"] = "Lexically late fact-use context"
        omega_context["fact_ids"] = ["fact-002"]
        state["events"].extend([omega_context, alpha_context])
        state = {"events": state["events"], **{key: value for key, value in state.items() if key != "events"}}
        errors = validate_state(state)["errors"]
        expected = (
            ("character", "zulu-context", "fact-003", "intentionally-unknown", "known"),
            ("event", "alpha-context", "fact-002", "provisional"),
            ("event", "alpha-context", "fact-005", "rejected"),
            ("event", "omega-context", "fact-002", "provisional"),
        )
        positions = [
            next(
                index for index, error in enumerate(errors)
                if all(fragment in error for fragment in fragments)
            )
            for fragments in expected
        ]
        self.assertEqual(positions, sorted(positions))

    def test_build_report_has_exact_shape_counts_and_sorted_lists(self):
        report = VALIDATOR.build_report(copy.deepcopy(self.valid_state))
        self.assertEqual(
            list(report),
            [
                "valid",
                "errors",
                "warnings",
                "counts",
                "open_threads",
                "open_promises",
                "intentionally_unresolved",
                "provisional_items",
                "resume_complete",
            ],
        )
        self.assertEqual(
            report["counts"],
            {
                "facts": 6,
                "characters": 2,
                "events": 4,
                "scenes": 3,
                "threads": 3,
                "promises": 3,
                "motifs": 1,
                "world_rules": 2,
                "decisions": 4,
                "provisional_ideas": 1,
                "cut_archive": 1,
            },
        )
        self.assertTrue(report["valid"])
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["warnings"], [])
        for field in ("open_threads", "open_promises", "intentionally_unresolved", "provisional_items"):
            self.assertEqual(report[field], sorted(report[field]))
        self.assertEqual(report["open_threads"], ["thread-001", "thread-002"])
        self.assertEqual(report["open_promises"], ["promise-001", "promise-002"])
        self.assertEqual(report["intentionally_unresolved"], ["fact-003"])
        self.assertEqual(report["provisional_items"], ["fact-002", "provisional-idea-001"])
        self.assertTrue(report["resume_complete"])

    def test_build_report_marks_structurally_incomplete_resume(self):
        state = copy.deepcopy(self.valid_state)
        state["resume"]["current_unit"] = ""
        report = VALIDATOR.build_report(state)
        self.assertFalse(report["resume_complete"])

    def test_cli_exit_zero_writes_parseable_valid_report(self):
        output = Path(self.temporary_directory.name) / "valid-report.json"
        completed = subprocess.run(
            [sys.executable, str(MODULE_PATH), str(self.valid_path), "--output", str(output)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue(json.loads(output.read_text(encoding="utf-8"))["valid"])

    def test_cli_exit_one_writes_parseable_invalid_report(self):
        output = Path(self.temporary_directory.name) / "invalid-report.json"
        completed = subprocess.run(
            [sys.executable, str(MODULE_PATH), str(INVALID_FIXTURE_PATH), "--output", str(output)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 1, completed.stderr)
        parsed = json.loads(output.read_text(encoding="utf-8"))
        self.assertFalse(parsed["valid"])
        self.assertGreater(len(parsed["errors"]), 0)

    def test_cli_exit_two_for_input_error(self):
        invalid_path = Path(self.temporary_directory.name) / "invalid.json"
        invalid_path.write_text("{not-json\n", encoding="utf-8")
        output = Path(self.temporary_directory.name) / "input-error-report.json"
        completed = subprocess.run(
            [sys.executable, str(MODULE_PATH), str(invalid_path), "--output", str(output)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertFalse(output.exists())
        self.assertIn(str(invalid_path), completed.stderr)

    def test_cli_exit_two_for_strict_utf8_output_serialization_error(self):
        state = copy.deepcopy(self.valid_state)
        state["provisional_ideas"][0]["id"] = "\ud800"
        input_path = Path(self.temporary_directory.name) / "escaped-surrogate.json"
        input_path.write_text(
            json.dumps(state, ensure_ascii=True, indent=2) + "\n",
            encoding="utf-8",
        )
        output = Path(self.temporary_directory.name) / "surrogate-report.json"

        completed = subprocess.run(
            [sys.executable, str(MODULE_PATH), str(input_path), "--output", str(output)],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(completed.returncode, 2)
        self.assertFalse(output.exists())
        self.assertEqual(completed.stdout, "")
        self.assertIn(f"error: {output}", completed.stderr)
        self.assertNotIn("Traceback", completed.stderr)


if __name__ == "__main__":
    unittest.main()
