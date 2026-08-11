"""Validate Writing Studio project-state files."""

import argparse
import json
import os
import sys
import tempfile
from datetime import date
from pathlib import Path


class StateInputError(ValueError):
    """Raised when a state file cannot be loaded."""


ALLOWED_FACT_STATES = {
    "canonical",
    "provisional",
    "inferred",
    "contradicted",
    "rejected",
    "intentionally-unknown",
}

_ENTITY_COLLECTIONS = (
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
)
_TOP_LEVEL_FIELDS = ("schema_version", "project", *_ENTITY_COLLECTIONS, "resume")
_PROJECT_FIELDS = (
    "id",
    "title",
    "medium",
    "planning_mode",
    "ending_status",
    "north_star",
    "external_source_ids",
)
_NORTH_STAR_FIELDS = (
    "premise",
    "intended_experience",
    "central_question",
    "ending_vector",
    "formal_principle",
    "must_not_become",
)
_RESUME_FIELDS = (
    "current_unit",
    "active_threads",
    "next_decisions",
    "recent_changes",
    "known_risks",
)
_ENTITY_FIELDS = {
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

_ENUMS = {
    "planning_mode": {"discovery", "hybrid", "outline-heavy"},
    "ending_status": {"fixed", "directional", "candidates", "unknown"},
    "knowledge_status": {"known", "believed", "suspected", "concealed", "misremembered"},
    "scene_status": {"planned", "drafted", "revised", "cut"},
    "thread_status": {"open", "advancing", "dormant", "closed", "intentionally-unresolved"},
    "promise_status": {"open", "transformed", "paid", "deliberately-unresolved", "deleted"},
    "decision_status": {"proposed", "accepted", "rejected", "superseded"},
}


def load_state(path: Path) -> dict[str, object]:
    """Load a strict UTF-8 schema-1.0 state object from *path*."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeError:
        raise StateInputError(f"{path}: input is not valid UTF-8") from None
    except OSError as error:
        raise StateInputError(f"{path}: unable to read input ({error})") from None

    try:
        state = json.loads(text)
    except json.JSONDecodeError as error:
        raise StateInputError(
            f"{path}: invalid JSON at line {error.lineno}, column {error.colno}"
        ) from None

    if not isinstance(state, dict):
        raise StateInputError(f"{path}: JSON root must be an object")
    if state.get("schema_version") != "1.0":
        raise StateInputError(f"{path}: schema_version must be 1.0")
    return state


def collect_ids(state: dict) -> dict[str, set[str]]:
    """Collect well-formed IDs by namespace without hiding duplicates."""
    ids = {name: set() for name in ("project", "external_sources", *_ENTITY_COLLECTIONS)}
    project = state.get("project")
    if isinstance(project, dict):
        project_id = project.get("id")
        if isinstance(project_id, str) and project_id:
            ids["project"].add(project_id)
        external_ids = project.get("external_source_ids")
        if isinstance(external_ids, list):
            ids["external_sources"].update(
                item for item in external_ids if isinstance(item, str) and item
            )
    for collection in _ENTITY_COLLECTIONS:
        nodes = state.get(collection)
        if not isinstance(nodes, list):
            continue
        ids[collection].update(
            node["id"]
            for node in nodes
            if isinstance(node, dict)
            and isinstance(node.get("id"), str)
            and node["id"]
        )
    return ids


def validate_references(state: dict, ids: dict) -> list[str]:
    """Return deterministically ordered typed-reference errors."""
    errors: list[tuple[str, str, str, str, str]] = []

    def add(
        owner_kind: str,
        owner_id: object,
        field: str,
        target: object,
        namespace: str,
        label: str,
        *,
        self_source: bool = False,
    ) -> None:
        if not isinstance(owner_id, str) or not isinstance(target, str):
            return
        if self_source and target == owner_id:
            message = f"{owner_kind} {owner_id} {field} has invalid self-source {target}"
        elif target in ids.get(namespace, set()):
            return
        else:
            message = f"{owner_kind} {owner_id} {field} references unknown {label} {target}"
        errors.append((owner_kind, owner_id, field, target, message))

    def add_source(
        owner_kind: str, owner_id: object, field: str, target: object, *, self_source: bool = False
    ) -> None:
        if not isinstance(owner_id, str) or not isinstance(target, str):
            return
        if self_source and target == owner_id:
            message = f"{owner_kind} {owner_id} {field} has invalid self-source {target}"
        elif target in source_ids:
            return
        else:
            message = f"{owner_kind} {owner_id} {field} references unknown source {target}"
        errors.append((owner_kind, owner_id, field, target, message))

    def add_list(
        owner_kind: str,
        owner_id: object,
        field: str,
        targets: object,
        namespace: str,
        label: str,
    ) -> None:
        if not isinstance(targets, list):
            return
        for target in targets:
            add(owner_kind, owner_id, field, target, namespace, label)

    source_ids = set().union(
        ids.get("scenes", set()),
        ids.get("events", set()),
        ids.get("decisions", set()),
        ids.get("external_sources", set()),
        ids.get("facts", set()),
    )

    for fact in _object_nodes(state, "facts"):
        owner_id = fact.get("id")
        add_source("fact", owner_id, "source_id", fact.get("source_id"), self_source=True)
        add_list("fact", owner_id, "supersedes", fact.get("supersedes"), "facts", "fact")

    for character in _object_nodes(state, "characters"):
        owner_id = character.get("id")
        knowledge = character.get("knowledge")
        if not isinstance(knowledge, list):
            continue
        for item in knowledge:
            if not isinstance(item, dict):
                continue
            add("character", owner_id, "knowledge.fact_id", item.get("fact_id"), "facts", "fact")
            add(
                "character",
                owner_id,
                "knowledge.learned_event_id",
                item.get("learned_event_id"),
                "events",
                "event",
            )

    for event in _object_nodes(state, "events"):
        owner_id = event.get("id")
        add_list("event", owner_id, "participant_ids", event.get("participant_ids"), "characters", "character")
        add_list("event", owner_id, "cause_ids", event.get("cause_ids"), "events", "event")
        add_list("event", owner_id, "consequence_ids", event.get("consequence_ids"), "events", "event")
        add_list("event", owner_id, "fact_ids", event.get("fact_ids"), "facts", "fact")
        changes = event.get("state_changes")
        if isinstance(changes, list):
            for change in changes:
                if isinstance(change, dict):
                    add(
                        "event",
                        owner_id,
                        "state_changes.entity_id",
                        change.get("entity_id"),
                        "characters",
                        "character",
                    )

    for scene in _object_nodes(state, "scenes"):
        owner_id = scene.get("id")
        for field, namespace, label in (
            ("event_ids", "events", "event"),
            ("thread_ids", "threads", "thread"),
            ("promise_ids", "promises", "promise"),
            ("motif_ids", "motifs", "motif"),
        ):
            add_list("scene", owner_id, field, scene.get(field), namespace, label)
        add(
            "scene",
            owner_id,
            "viewpoint_character_id",
            scene.get("viewpoint_character_id"),
            "characters",
            "character",
        )

    for thread in _object_nodes(state, "threads"):
        owner_id = thread.get("id")
        add("thread", owner_id, "opened_scene_id", thread.get("opened_scene_id"), "scenes", "scene")
        add(
            "thread",
            owner_id,
            "last_advanced_scene_id",
            thread.get("last_advanced_scene_id"),
            "scenes",
            "scene",
        )
        add_list("thread", owner_id, "dependency_ids", thread.get("dependency_ids"), "threads", "thread")

    for promise in _object_nodes(state, "promises"):
        owner_id = promise.get("id")
        add("promise", owner_id, "created_scene_id", promise.get("created_scene_id"), "scenes", "scene")
        add_list(
            "promise",
            owner_id,
            "payoff_candidate_ids",
            promise.get("payoff_candidate_ids"),
            "scenes",
            "scene",
        )

    for motif in _object_nodes(state, "motifs"):
        owner_id = motif.get("id")
        recurrences = motif.get("recurrences")
        if isinstance(recurrences, list):
            for recurrence in recurrences:
                if isinstance(recurrence, dict):
                    add(
                        "motif",
                        owner_id,
                        "recurrences.scene_id",
                        recurrence.get("scene_id"),
                        "scenes",
                        "scene",
                    )

    for world_rule in _object_nodes(state, "world_rules"):
        add_list(
            "world_rule",
            world_rule.get("id"),
            "evidence_fact_ids",
            world_rule.get("evidence_fact_ids"),
            "facts",
            "fact",
        )

    for decision in _object_nodes(state, "decisions"):
        add_list(
            "decision",
            decision.get("id"),
            "supersedes",
            decision.get("supersedes"),
            "decisions",
            "decision",
        )

    for collection, owner_kind in (
        ("provisional_ideas", "provisional_idea"),
        ("cut_archive", "cut_item"),
    ):
        for node in _object_nodes(state, collection):
            add_source(owner_kind, node.get("id"), "source_id", node.get("source_id"))

    return [item[4] for item in sorted(errors, key=lambda item: item[:4])]


def validate_timeline(state: dict) -> list[str]:
    """Return chronology errors ordered by event sequence and ID."""
    events = []
    for event in _object_nodes(state, "events"):
        event_id = event.get("id")
        sequence = event.get("sequence")
        if not isinstance(event_id, str) or not event_id:
            continue
        valid_sequence = isinstance(sequence, int) and not isinstance(sequence, bool)
        sequence_key = (0, sequence) if valid_sequence else (1, 0)
        events.append((sequence_key, sequence if valid_sequence else None, event_id, event))

    errors: list[tuple[tuple[int, int], str, str]] = []
    sequences: dict[int, list[str]] = {}
    id_counts: dict[str, int] = {}
    for _, sequence, event_id, _ in events:
        if sequence is not None:
            sequences.setdefault(sequence, []).append(event_id)
        id_counts[event_id] = id_counts.get(event_id, 0) + 1

    for sequence, event_ids in sequences.items():
        if len(event_ids) > 1:
            for event_id in event_ids:
                errors.append(
                    (
                        (0, sequence),
                        event_id,
                        f"event {event_id} sequence {sequence}: duplicate sequence {sequence}",
                    )
                )

    unique_events = {
        event_id: (sequence, event_id)
        for _, sequence, event_id, _ in events
        if sequence is not None and id_counts[event_id] == 1
    }
    for sequence_key, sequence, event_id, event in events:
        sequence_label = f"sequence {sequence}" if sequence is not None else "malformed sequence"
        starts_at = _strict_iso_date(event.get("starts_at"))
        ends_at = _strict_iso_date(event.get("ends_at"))
        if isinstance(event.get("starts_at"), str) and starts_at is None:
            errors.append(
                (
                    sequence_key,
                    event_id,
                    f"event {event_id} {sequence_label} starts_at must be an ISO YYYY-MM-DD date or null",
                )
            )
        if isinstance(event.get("ends_at"), str) and ends_at is None:
            errors.append(
                (
                    sequence_key,
                    event_id,
                    f"event {event_id} {sequence_label} ends_at must be an ISO YYYY-MM-DD date or null",
                )
            )
        if starts_at is not None and ends_at is not None and starts_at > ends_at:
            errors.append(
                (
                    sequence_key,
                    event_id,
                    f"event {event_id} {sequence_label} starts_at occurs after ends_at",
                )
            )

        if sequence is None or id_counts[event_id] != 1:
            continue
        event_key = (sequence, event_id)
        cause_ids = event.get("cause_ids")
        if isinstance(cause_ids, list):
            for cause_id in cause_ids:
                if isinstance(cause_id, str) and unique_events.get(cause_id, event_key) > event_key:
                    errors.append(
                        (
                            sequence_key,
                            event_id,
                            f"event {event_id} sequence {sequence} cause {cause_id} occurs later",
                        )
                    )
        consequence_ids = event.get("consequence_ids")
        if isinstance(consequence_ids, list):
            for consequence_id in consequence_ids:
                if (
                    isinstance(consequence_id, str)
                    and unique_events.get(consequence_id, event_key) < event_key
                ):
                    errors.append(
                        (
                            sequence_key,
                            event_id,
                            f"event {event_id} sequence {sequence} consequence {consequence_id} occurs earlier",
                        )
                    )

    return [item[2] for item in sorted(errors, key=lambda item: (item[0], item[1], item[2]))]


def validate_state_transitions(state: dict) -> list[str]:
    """Validate continuity within each explicitly declared transition chain."""
    sortable_events = []
    event_id_counts: dict[str, int] = {}
    for event in _object_nodes(state, "events"):
        event_id = event.get("id")
        sequence = event.get("sequence")
        if (
            not isinstance(event_id, str)
            or not event_id
            or not isinstance(sequence, int)
            or isinstance(sequence, bool)
        ):
            continue
        sortable_events.append((sequence, event_id, event))
        event_id_counts[event_id] = event_id_counts.get(event_id, 0) + 1

    previous_values: dict[tuple[str, str], object] = {}
    errors: list[tuple[str, str, int, str, int, str]] = []
    for sequence, event_id, event in sorted(sortable_events, key=lambda item: item[:2]):
        if event_id_counts[event_id] != 1:
            continue
        changes = event.get("state_changes")
        if not isinstance(changes, list):
            continue
        for index, change in enumerate(changes):
            if not isinstance(change, dict):
                continue
            entity_id = change.get("entity_id")
            field = change.get("field")
            if not isinstance(entity_id, str) or not isinstance(field, str):
                continue
            chain = (entity_id, field)
            if chain in previous_values and change.get("from") != previous_values[chain]:
                errors.append(
                    (
                        entity_id,
                        field,
                        sequence,
                        event_id,
                        index,
                        f"transition {entity_id}.{field} at event {event_id} sequence {sequence} does not continue the previous declared value",
                    )
                )
            if "to" in change:
                previous_values[chain] = change["to"]

    return [item[5] for item in sorted(errors, key=lambda item: item[:5])]


def validate_fact_usage(state: dict) -> list[str]:
    """Validate canonical fact use and status-dependent structural rules."""
    fact_nodes = _unique_nodes_by_id(state, "facts")
    decision_nodes = _unique_nodes_by_id(state, "decisions")
    scene_ids = set(_unique_nodes_by_id(state, "scenes"))
    errors: list[tuple[str, str, str, str]] = []

    for event in _object_nodes(state, "events"):
        event_id = event.get("id")
        fact_ids = event.get("fact_ids")
        if not isinstance(event_id, str) or not event_id or not isinstance(fact_ids, list):
            continue
        for fact_id in fact_ids:
            if not isinstance(fact_id, str) or fact_id not in fact_nodes:
                continue
            fact_state = fact_nodes[fact_id].get("state")
            if isinstance(fact_state, str) and fact_state in ALLOWED_FACT_STATES and fact_state != "canonical":
                errors.append(
                    (
                        "event",
                        event_id,
                        fact_id,
                        f"event {event_id} fact {fact_id} uses {fact_state} fact as canon",
                    )
                )

    for character in _object_nodes(state, "characters"):
        character_id = character.get("id")
        knowledge = character.get("knowledge")
        if not isinstance(character_id, str) or not character_id or not isinstance(knowledge, list):
            continue
        for item in knowledge:
            if not isinstance(item, dict):
                continue
            fact_id = item.get("fact_id")
            if not isinstance(fact_id, str) or fact_id not in fact_nodes:
                continue
            if (
                fact_nodes[fact_id].get("state") == "intentionally-unknown"
                and item.get("status") == "known"
            ):
                errors.append(
                    (
                        "character",
                        character_id,
                        fact_id,
                        f"character {character_id} fact {fact_id} is intentionally-unknown and cannot be known",
                    )
                )

    for fact_id, fact in fact_nodes.items():
        if fact.get("state") != "canonical":
            continue
        source_id = fact.get("source_id")
        if (
            isinstance(source_id, str)
            and source_id in decision_nodes
            and decision_nodes[source_id].get("status") == "rejected"
        ):
            errors.append(
                (
                    "fact",
                    fact_id,
                    source_id,
                    f"fact {fact_id} cites rejected decision {source_id} as canonical source",
                )
            )

    for thread in _object_nodes(state, "threads"):
        thread_id = thread.get("id")
        if not isinstance(thread_id, str) or not thread_id or thread.get("status") != "closed":
            continue
        closure_scene = thread.get("last_advanced_scene_id")
        if not isinstance(closure_scene, str) or not closure_scene or closure_scene not in scene_ids:
            errors.append(
                (
                    "thread",
                    thread_id,
                    "",
                    f"closed thread {thread_id} requires a reference-valid last_advanced_scene_id",
                )
            )

    for promise in _object_nodes(state, "promises"):
        promise_id = promise.get("id")
        if not isinstance(promise_id, str) or not promise_id or promise.get("status") != "paid":
            continue
        candidates = promise.get("payoff_candidate_ids")
        has_valid_candidate = isinstance(candidates, list) and any(
            isinstance(candidate, str) and candidate in scene_ids for candidate in candidates
        )
        if not has_valid_candidate:
            errors.append(
                (
                    "promise",
                    promise_id,
                    "",
                    f"paid promise {promise_id} requires a reference-valid scene in payoff_candidate_ids",
                )
            )

    for motif in _object_nodes(state, "motifs"):
        motif_id = motif.get("id")
        recurrences = motif.get("recurrences")
        if not isinstance(motif_id, str) or not motif_id or not isinstance(recurrences, list):
            continue
        for index, recurrence in enumerate(recurrences):
            if not isinstance(recurrence, dict):
                continue
            meaning = recurrence.get("meaning")
            if isinstance(meaning, str) and not meaning:
                scene_id = recurrence.get("scene_id")
                recurrence_key = scene_id if isinstance(scene_id, str) else f"{index:08d}"
                errors.append(
                    (
                        "motif",
                        motif_id,
                        recurrence_key,
                        f"motif {motif_id} recurrence meaning must be a nonempty string",
                    )
                )

    return [item[3] for item in sorted(errors, key=lambda item: item[:3])]


def validate_state(state: dict[str, object]) -> dict[str, list[str]]:
    schema_errors = _validate_schema(state)
    duplicate_errors = _validate_duplicates(state)
    reference_errors = validate_references(state, collect_ids(state))
    chronology_errors = validate_timeline(state)
    transition_errors = validate_state_transitions(state)
    fact_usage_errors = validate_fact_usage(state)
    return {
        "errors": (
            schema_errors
            + duplicate_errors
            + reference_errors
            + chronology_errors
            + transition_errors
            + fact_usage_errors
        ),
        "warnings": [],
    }


def build_report(state: dict) -> dict[str, object]:
    """Build the deterministic resumable project-state summary."""
    validation = validate_state(state)
    errors = validation["errors"]
    warnings = validation["warnings"]
    counts = {
        collection: len(state.get(collection, []))
        if isinstance(state.get(collection), list)
        else 0
        for collection in _ENTITY_COLLECTIONS
    }
    open_threads = sorted(
        thread["id"]
        for thread in _object_nodes(state, "threads")
        if isinstance(thread.get("id"), str)
        and thread["id"]
        and thread.get("status") != "closed"
    )
    open_promises = sorted(
        promise["id"]
        for promise in _object_nodes(state, "promises")
        if isinstance(promise.get("id"), str)
        and promise["id"]
        and promise.get("status") != "paid"
    )
    intentionally_unresolved = sorted(
        fact["id"]
        for fact in _object_nodes(state, "facts")
        if isinstance(fact.get("id"), str)
        and fact["id"]
        and fact.get("state") == "intentionally-unknown"
    )
    provisional_items = sorted(
        [
            fact["id"]
            for fact in _object_nodes(state, "facts")
            if isinstance(fact.get("id"), str)
            and fact["id"]
            and fact.get("state") == "provisional"
        ]
        + [
            idea["id"]
            for idea in _object_nodes(state, "provisional_ideas")
            if isinstance(idea.get("id"), str) and idea["id"]
        ]
    )

    return {
        "valid": not errors,
        "errors": errors,
        "warnings": warnings,
        "counts": counts,
        "open_threads": open_threads,
        "open_promises": open_promises,
        "intentionally_unresolved": intentionally_unresolved,
        "provisional_items": provisional_items,
        "resume_complete": _resume_is_complete(state.get("resume")),
    }


class _ArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        raise StateInputError(f"arguments: {message}")


def _write_report(path: Path, report: dict[str, object]) -> None:
    try:
        payload = (
            json.dumps(
                report,
                ensure_ascii=False,
                allow_nan=False,
                indent=2,
            )
            + "\n"
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError):
        raise StateInputError(f"{path}: unable to serialize output as strict JSON UTF-8") from None
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as stream:
            temporary_path = Path(stream.name)
            stream.write(payload)
        os.replace(temporary_path, path)
    except OSError as error:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass
        raise StateInputError(f"{path}: unable to write output ({error})") from None


def _main(argv: list[str] | None = None) -> int:
    parser = _ArgumentParser(description="Validate a Writing Studio project-state file.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    try:
        arguments = parser.parse_args(argv)
        state = load_state(arguments.input)
        report = build_report(state)
        _write_report(arguments.output, report)
    except StateInputError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0 if report["valid"] else 1


def _add_type_error(errors: list[tuple[str, str]], path: str, expected: str) -> None:
    errors.append((path, f"{path}: expected {expected}"))


def _require_fields(
    node: dict, fields: tuple[str, ...], path: str, errors: list[tuple[str, str]]
) -> None:
    for field in fields:
        if field not in node:
            field_path = f"{path}.{field}"
            errors.append((field_path, f"{field_path}: required field is missing"))


def _require_string(
    node: dict, field: str, path: str, errors: list[tuple[str, str]], *, nonempty: bool = False
) -> None:
    if field not in node:
        return
    value = node[field]
    field_path = f"{path}.{field}"
    if not isinstance(value, str):
        _add_type_error(errors, field_path, "string")
    elif nonempty and not value:
        _add_type_error(errors, field_path, "nonempty string")


def _require_enum(
    node: dict, field: str, allowed: set[str], path: str, errors: list[tuple[str, str]]
) -> None:
    if field not in node:
        return
    value = node[field]
    field_path = f"{path}.{field}"
    if not isinstance(value, str) or value not in allowed:
        errors.append((field_path, f"{field_path}: invalid enum value {value!r}"))


def _require_string_list(
    node: dict, field: str, path: str, errors: list[tuple[str, str]], *, nonempty_items: bool = False
) -> None:
    if field not in node:
        return
    value = node[field]
    field_path = f"{path}.{field}"
    if not isinstance(value, list):
        _add_type_error(errors, field_path, "list")
        return
    for index, item in enumerate(value):
        item_path = f"{field_path}[{index}]"
        if not isinstance(item, str):
            _add_type_error(errors, item_path, "string")
        elif nonempty_items and not item:
            _add_type_error(errors, item_path, "nonempty string")


def _validate_schema(state: object) -> list[str]:
    errors: list[tuple[str, str]] = []
    if not isinstance(state, dict):
        return ["$: expected object"]

    _require_fields(state, _TOP_LEVEL_FIELDS, "$", errors)
    if "schema_version" in state:
        value = state["schema_version"]
        if not isinstance(value, str) or value != "1.0":
            errors.append(("$.schema_version", "$.schema_version: expected string value '1.0'"))

    project = state.get("project")
    if "project" in state and not isinstance(project, dict):
        _add_type_error(errors, "$.project", "object")
    elif isinstance(project, dict):
        _require_fields(project, _PROJECT_FIELDS, "$.project", errors)
        for field in ("id", "title", "medium"):
            _require_string(project, field, "$.project", errors, nonempty=(field == "id"))
        _require_enum(project, "planning_mode", _ENUMS["planning_mode"], "$.project", errors)
        _require_enum(project, "ending_status", _ENUMS["ending_status"], "$.project", errors)
        _require_string_list(project, "external_source_ids", "$.project", errors, nonempty_items=True)
        north_star = project.get("north_star")
        if "north_star" in project and not isinstance(north_star, dict):
            _add_type_error(errors, "$.project.north_star", "object")
        elif isinstance(north_star, dict):
            _require_fields(north_star, _NORTH_STAR_FIELDS, "$.project.north_star", errors)
            for field in _NORTH_STAR_FIELDS:
                _require_string(north_star, field, "$.project.north_star", errors)

    resume = state.get("resume")
    if "resume" in state and not isinstance(resume, dict):
        _add_type_error(errors, "$.resume", "object")
    elif isinstance(resume, dict):
        _require_fields(resume, _RESUME_FIELDS, "$.resume", errors)
        _require_string(resume, "current_unit", "$.resume", errors)
        for field in _RESUME_FIELDS[1:]:
            _require_string_list(resume, field, "$.resume", errors)

    for collection in _ENTITY_COLLECTIONS:
        nodes = state.get(collection)
        collection_path = f"$.{collection}"
        if collection not in state:
            continue
        if not isinstance(nodes, list):
            _add_type_error(errors, collection_path, "list")
            continue
        for index, node in enumerate(nodes):
            path = f"{collection_path}[{index}]"
            if not isinstance(node, dict):
                _add_type_error(errors, path, "object")
                _require_fields({}, _ENTITY_FIELDS[collection], path, errors)
                continue
            _require_fields(node, _ENTITY_FIELDS[collection], path, errors)
            _validate_entity_schema(collection, node, path, errors)

    return [message for _, message in sorted(errors, key=lambda item: (item[0], item[1]))]


def _validate_entity_schema(
    collection: str, node: dict, path: str, errors: list[tuple[str, str]]
) -> None:
    _require_string(node, "id", path, errors, nonempty=True)
    if collection == "facts":
        _require_enum(node, "state", ALLOWED_FACT_STATES, path, errors)
        for field in ("statement", "source_id"):
            _require_string(node, field, path, errors)
        if "effective_from" in node and node["effective_from"] is not None and not isinstance(node["effective_from"], str):
            _add_type_error(errors, f"{path}.effective_from", "string or null")
        if "confidence" in node and (not isinstance(node["confidence"], (int, float)) or isinstance(node["confidence"], bool)):
            _add_type_error(errors, f"{path}.confidence", "number")
        _require_string_list(node, "supersedes", path, errors)
    elif collection == "characters":
        _require_string(node, "display_name", path, errors)
        if "current_state" in node and not isinstance(node["current_state"], dict):
            _add_type_error(errors, f"{path}.current_state", "object")
        _validate_nested_objects(node, "knowledge", ("fact_id", "status", "learned_event_id"), path, errors, _validate_knowledge)
    elif collection == "events":
        if "sequence" in node and (not isinstance(node["sequence"], int) or isinstance(node["sequence"], bool)):
            _add_type_error(errors, f"{path}.sequence", "integer")
        for field in ("time_label", "location"):
            _require_string(node, field, path, errors)
        for field in ("starts_at", "ends_at"):
            if field in node and node[field] is not None and not isinstance(node[field], str):
                _add_type_error(errors, f"{path}.{field}", "string or null")
        for field in ("participant_ids", "cause_ids", "consequence_ids", "fact_ids"):
            _require_string_list(node, field, path, errors)
        _validate_nested_objects(node, "state_changes", ("entity_id", "field", "from", "to"), path, errors, _validate_state_change)
    elif collection == "scenes":
        _require_enum(node, "status", _ENUMS["scene_status"], path, errors)
        for field in ("event_ids", "thread_ids", "promise_ids", "motif_ids"):
            _require_string_list(node, field, path, errors)
        for field in ("viewpoint_character_id", "intended_change"):
            _require_string(node, field, path, errors)
    elif collection == "threads":
        _require_enum(node, "status", _ENUMS["thread_status"], path, errors)
        for field in ("opened_scene_id", "last_advanced_scene_id", "target_window"):
            _require_string(node, field, path, errors)
        _require_string_list(node, "dependency_ids", path, errors)
    elif collection == "promises":
        _require_enum(node, "status", _ENUMS["promise_status"], path, errors)
        for field in ("created_scene_id", "expected_scale", "due_window"):
            _require_string(node, field, path, errors)
        _require_string_list(node, "payoff_candidate_ids", path, errors)
    elif collection == "motifs":
        _validate_nested_objects(node, "recurrences", ("scene_id", "meaning"), path, errors, _validate_recurrence)
    elif collection == "world_rules":
        _require_enum(node, "state", ALLOWED_FACT_STATES, path, errors)
        for field in ("rule", "cost"):
            _require_string(node, field, path, errors)
        for field in ("exceptions", "evidence_fact_ids"):
            _require_string_list(node, field, path, errors)
    elif collection == "decisions":
        _require_enum(node, "status", _ENUMS["decision_status"], path, errors)
        for field in ("date", "owner", "choice", "reason"):
            _require_string(node, field, path, errors)
        _require_string_list(node, "supersedes", path, errors)
    elif collection in ("provisional_ideas", "cut_archive"):
        for field in ("description", "source_id"):
            _require_string(node, field, path, errors)
        _require_string(node, "status", path, errors, nonempty=True)


def _validate_nested_objects(
    node: dict,
    field: str,
    required: tuple[str, ...],
    path: str,
    errors: list[tuple[str, str]],
    validate_item,
) -> None:
    if field not in node:
        return
    value = node[field]
    field_path = f"{path}.{field}"
    if not isinstance(value, list):
        _add_type_error(errors, field_path, "list")
        return
    for index, item in enumerate(value):
        item_path = f"{field_path}[{index}]"
        if not isinstance(item, dict):
            _add_type_error(errors, item_path, "object")
            continue
        _require_fields(item, required, item_path, errors)
        validate_item(item, item_path, errors)


def _validate_knowledge(item: dict, path: str, errors: list[tuple[str, str]]) -> None:
    _require_string(item, "fact_id", path, errors)
    _require_enum(item, "status", _ENUMS["knowledge_status"], path, errors)
    _require_string(item, "learned_event_id", path, errors)


def _validate_state_change(item: dict, path: str, errors: list[tuple[str, str]]) -> None:
    for field in ("entity_id", "field"):
        _require_string(item, field, path, errors)


def _validate_recurrence(item: dict, path: str, errors: list[tuple[str, str]]) -> None:
    for field in ("scene_id", "meaning"):
        _require_string(item, field, path, errors)


def _strict_iso_date(value: object) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.isoformat() == value else None


def _resume_is_complete(resume: object) -> bool:
    if not isinstance(resume, dict) or any(field not in resume for field in _RESUME_FIELDS):
        return False
    current_unit = resume.get("current_unit")
    return (
        isinstance(current_unit, str)
        and bool(current_unit)
        and all(isinstance(resume.get(field), list) for field in _RESUME_FIELDS[1:])
    )


def _object_nodes(state: dict, collection: str):
    nodes = state.get(collection)
    if isinstance(nodes, list):
        yield from (node for node in nodes if isinstance(node, dict))


def _unique_nodes_by_id(state: dict, collection: str) -> dict[str, dict]:
    occurrences: dict[str, list[dict]] = {}
    for node in _object_nodes(state, collection):
        node_id = node.get("id")
        if isinstance(node_id, str) and node_id:
            occurrences.setdefault(node_id, []).append(node)
    return {
        node_id: nodes[0]
        for node_id, nodes in occurrences.items()
        if len(nodes) == 1
    }


def _iter_declared_ids(state: dict):
    project = state.get("project")
    if isinstance(project, dict):
        project_id = project.get("id")
        if isinstance(project_id, str) and project_id:
            yield project_id
        external = project.get("external_source_ids")
        if isinstance(external, list):
            for item in external:
                if isinstance(item, str) and item:
                    yield item
    for collection in _ENTITY_COLLECTIONS:
        nodes = state.get(collection)
        if not isinstance(nodes, list):
            continue
        for node in nodes:
            if isinstance(node, dict):
                entity_id = node.get("id")
                if isinstance(entity_id, str) and entity_id:
                    yield entity_id


def _validate_duplicates(state: dict) -> list[str]:
    counts: dict[str, int] = {}
    for entity_id in _iter_declared_ids(state):
        counts[entity_id] = counts.get(entity_id, 0) + 1
    return [f"duplicate id {entity_id}" for entity_id in sorted(key for key, count in counts.items() if count > 1)]


if __name__ == "__main__":
    raise SystemExit(_main())
