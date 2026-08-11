"""Deterministic, privacy-safe corpus measurements for writing-voice."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import re
import statistics
import sys
import unicodedata
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


MANIFEST_FIELDS = (
    "document_id",
    "path",
    "date",
    "topic",
    "register",
    "audience",
    "context",
    "authorization",
    "editing_level",
    "collaborators",
    "translation",
    "ai_involvement",
    "include",
)
ALLOWED_AUTHORIZATIONS = {"self-authored", "licensed", "explicit-permission"}
ALLOWED_INCLUDE_VALUES = {"true", "false"}

# Exact normalized boilerplate blocks are excluded from overlap findings. A longer
# match that merely contains one of these expressions remains reviewable.
COMMON_PHRASES = (
    "at the end of the day it is what it is",
    "for more information please contact us at your earliest convenience",
    "thank you for your time and consideration in this matter",
)

# Fixed, content-independent English function-word vocabulary. Profiles may safely
# retain these keys because they cannot reveal corpus-specific lexical choices.
ENGLISH_FUNCTION_WORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "are",
        "as",
        "at",
        "be",
        "been",
        "but",
        "by",
        "can",
        "could",
        "did",
        "do",
        "does",
        "for",
        "from",
        "had",
        "has",
        "have",
        "he",
        "her",
        "hers",
        "him",
        "his",
        "i",
        "if",
        "in",
        "into",
        "is",
        "it",
        "its",
        "may",
        "me",
        "might",
        "mine",
        "must",
        "my",
        "myself",
        "nor",
        "not",
        "of",
        "on",
        "or",
        "our",
        "ours",
        "ourselves",
        "shall",
        "she",
        "should",
        "so",
        "than",
        "that",
        "the",
        "their",
        "theirs",
        "them",
        "themselves",
        "then",
        "there",
        "these",
        "they",
        "this",
        "those",
        "to",
        "us",
        "was",
        "we",
        "were",
        "what",
        "when",
        "where",
        "which",
        "while",
        "who",
        "whom",
        "why",
        "will",
        "with",
        "would",
        "you",
        "your",
        "yours",
        "yourself",
        "yourselves",
    }
)
FIRST_PERSON_WORDS = frozenset(
    {"i", "me", "my", "mine", "myself", "we", "us", "our", "ours", "ourselves"}
)
_SENTENCE_SPLIT_RE = re.compile(r"[.!?]+")
_PARAGRAPH_SPLIT_RE = re.compile(r"(?:\r?\n[ \t]*){2,}")
_SUPPORTED_NONLETTER_CHARACTERS = frozenset(
    "0123456789'’.,;:!?-–—…\"“”‘’()[]{}<>/\\_«»"
)


@dataclass(frozen=True)
class CorpusDocument:
    document_id: str
    path: Path
    date: str
    topic: str
    register: str
    audience: str
    context: str
    authorization: str
    editing_level: str
    collaborators: str
    translation: str
    ai_involvement: str


class ManifestError(ValueError):
    pass


def load_manifest(path: Path) -> list[CorpusDocument]:
    """Load included, authorized, existing whole-document sources; reject duplicate IDs."""
    manifest_path = Path(path)
    with manifest_path.open("r", encoding="utf-8", newline="") as manifest_file:
        reader = csv.DictReader(manifest_file)
        fieldnames = reader.fieldnames
        if fieldnames != list(MANIFEST_FIELDS):
            missing = [field for field in MANIFEST_FIELDS if field not in (fieldnames or [])]
            if missing:
                raise ManifestError(f"missing required column: {missing[0]}")
            raise ManifestError("manifest header must match the required field order")

        documents: list[CorpusDocument] = []
        included_ids: set[str] = set()
        for row_number, row in enumerate(reader, start=2):
            include = row["include"]
            if include not in ALLOWED_INCLUDE_VALUES:
                raise ManifestError(f"invalid include value on row {row_number}: {include!r}")
            if include == "false":
                continue

            for field in MANIFEST_FIELDS[:-1]:
                if not row[field]:
                    raise ManifestError(f"missing required value for {field} on row {row_number}")

            authorization = row["authorization"]
            if authorization not in ALLOWED_AUTHORIZATIONS:
                raise ManifestError(
                    f"invalid authorization value on row {row_number}: {authorization!r}"
                )

            document_id = row["document_id"]
            if document_id in included_ids:
                raise ManifestError(f"duplicate included document_id: {document_id}")

            source_path = Path(row["path"])
            if not source_path.is_absolute():
                source_path = manifest_path.parent / source_path
            source_path = source_path.resolve()
            if not source_path.exists():
                raise ManifestError(f"source path does not exist: {source_path}")
            if not source_path.is_file():
                raise ManifestError(f"source path is not a file: {source_path}")

            included_ids.add(document_id)
            documents.append(
                CorpusDocument(
                    document_id=document_id,
                    path=source_path,
                    date=row["date"],
                    topic=row["topic"],
                    register=row["register"],
                    audience=row["audience"],
                    context=row["context"],
                    authorization=authorization,
                    editing_level=row["editing_level"],
                    collaborators=row["collaborators"],
                    translation=row["translation"],
                    ai_involvement=row["ai_involvement"],
                )
            )
    return documents


def split_documents(
    documents: list[CorpusDocument],
    holdout_fraction: float = 0.25,
    seed: int = 17,
) -> tuple[list[CorpusDocument], list[CorpusDocument]]:
    """Return deterministic whole-document train and holdout lists with at least two holdouts when feasible."""
    if not documents:
        raise ValueError("documents must not be empty")
    if not 0 < holdout_fraction < 1:
        raise ValueError("holdout_fraction must be between 0 and 1")

    shuffled = list(documents)
    random.Random(seed).shuffle(shuffled)
    requested_count = len(shuffled) * holdout_fraction
    holdout_count = max(1, round(requested_count))
    two_holdouts_within_one_document = (
        len(shuffled) >= 3 and abs(2 - requested_count) <= 1
    )
    four_document_quarter_exception = len(shuffled) == 4 and holdout_fraction == 0.25
    if two_holdouts_within_one_document and not four_document_quarter_exception:
        holdout_count = max(holdout_count, 2)
    holdout_count = min(holdout_count, len(shuffled) - 1)

    holdout = shuffled[:holdout_count]
    train = shuffled[holdout_count:]
    return train, holdout


def corpus_tier(total_words: int, document_count: int, topic_count: int, context_count: int) -> str:
    """Return provisional, register-specific, reusable, or fiction-rich using engineering heuristics."""
    reusable_diversity = document_count >= 12 and topic_count >= 3 and context_count >= 2
    if total_words >= 25_000 and reusable_diversity:
        return "fiction-rich"
    if total_words >= 15_000 and reusable_diversity:
        return "reusable"
    if total_words >= 5_000:
        return "register-specific"
    return "provisional"


def _rounded(value: float | int) -> float | int:
    raw_numeric = float(value)
    if not math.isfinite(raw_numeric):
        raise ValueError("numeric result must be finite")
    numeric = round(raw_numeric, 6)
    return int(numeric) if numeric.is_integer() else numeric


def _percentile(values: list[float | int], quantile: float) -> float | int:
    ordered = sorted(values)
    if not ordered:
        return 0
    position = (len(ordered) - 1) * quantile
    lower_index = int(position)
    upper_index = min(lower_index + 1, len(ordered) - 1)
    fraction = position - lower_index
    interpolated = ordered[lower_index] + (
        ordered[upper_index] - ordered[lower_index]
    ) * fraction
    return _rounded(interpolated)


def _distribution(values: list[float | int]) -> dict[str, float | int]:
    if not values:
        return {"mean": 0, "median": 0, "p10": 0, "p90": 0, "stdev": 0}
    return {
        "mean": _rounded(statistics.fmean(values)),
        "median": _rounded(statistics.median(values)),
        "p10": _percentile(values, 0.10),
        "p90": _percentile(values, 0.90),
        "stdev": _rounded(statistics.pstdev(values)) if len(values) > 1 else 0,
    }


def _rate(count: int, denominator: int, scale: int) -> float | int:
    if denominator == 0:
        return 0
    return _rounded(count * scale / denominator)


def _is_latin_letter(character: str) -> bool:
    return character.isalpha() and "LATIN" in unicodedata.name(character, "")


def _tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    current: list[str] = []
    for index, character in enumerate(text):
        if _is_latin_letter(character):
            current.append(character)
        elif (
            character in "'’"
            and current
            and index + 1 < len(text)
            and _is_latin_letter(text[index + 1])
        ):
            current.append(character)
        elif current:
            tokens.append("".join(current).casefold())
            current = []
    if current:
        tokens.append("".join(current).casefold())
    return tokens


def _tokenizer_coverage(text: str) -> dict[str, object]:
    characters = [character for character in text if not character.isspace()]
    if not characters:
        return {"tokenizer": "latin-word-v1", "reduced": False, "reason": None}

    supported_count = 0
    for character in characters:
        if _is_latin_letter(character) or character.isdigit() or character in _SUPPORTED_NONLETTER_CHARACTERS:
            supported_count += 1

    reduced = supported_count / len(characters) < 0.60
    return {
        "tokenizer": "latin-word-v1",
        "reduced": reduced,
        "reason": "supported-character coverage below 60% threshold" if reduced else None,
    }


def _moving_average_type_token_ratio(tokens: list[str], window: int) -> float | int:
    if not tokens or window == 0:
        return 0
    ratios = [
        len(set(tokens[start : start + window])) / window
        for start in range(len(tokens) - window + 1)
    ]
    return _rounded(statistics.fmean(ratios))


def _analyze_texts(texts: list[str]) -> dict[str, object]:
    tokens: list[str] = []
    sentence_tokens: list[list[str]] = []
    paragraph_tokens: list[list[str]] = []
    for text in texts:
        tokens.extend(_tokenize(text))
        sentence_tokens.extend(
            segment_tokens
            for segment in _SENTENCE_SPLIT_RE.split(text)
            if (segment_tokens := _tokenize(segment))
        )
        paragraph_tokens.extend(
            block_tokens
            for block in _PARAGRAPH_SPLIT_RE.split(text.strip())
            if (block_tokens := _tokenize(block))
        )

    token_count = len(tokens)
    sentence_count = len(sentence_tokens)
    window = min(50, token_count)
    function_word_counts = Counter(token for token in tokens if token in ENGLISH_FUNCTION_WORDS)
    sentence_starter_counts = Counter(sentence[0] for sentence in sentence_tokens)

    return {
        "coverage": _tokenizer_coverage(" ".join(texts)),
        "token_count": token_count,
        "sentence_count": sentence_count,
        "paragraph_count": len(paragraph_tokens),
        "distributions": {
            "sentence_length": _distribution([len(sentence) for sentence in sentence_tokens]),
            "paragraph_length": _distribution([len(paragraph) for paragraph in paragraph_tokens]),
            "word_length": _distribution([len(token) for token in tokens]),
        },
        "rates": {
            "comma_per_1000_tokens": _rate(
                sum(text.count(",") for text in texts), token_count, 1000
            ),
            "semicolon_per_1000_tokens": _rate(
                sum(text.count(";") for text in texts), token_count, 1000
            ),
            "colon_per_1000_tokens": _rate(
                sum(text.count(":") for text in texts), token_count, 1000
            ),
            "dash_per_1000_tokens": _rate(
                sum(text.count(character) for text in texts for character in "-–—"),
                token_count,
                1000,
            ),
            "ellipsis_per_1000_tokens": _rate(
                sum(text.count("...") + text.count("…") for text in texts),
                token_count,
                1000,
            ),
            "question_per_100_sentences": _rate(
                sum(text.count("?") for text in texts), sentence_count, 100
            ),
            "exclamation_per_100_sentences": _rate(
                sum(text.count("!") for text in texts), sentence_count, 100
            ),
            "contraction_per_1000_tokens": _rate(
                sum("'" in token or "’" in token for token in tokens), token_count, 1000
            ),
            "first_person_per_1000_tokens": _rate(
                sum(token in FIRST_PERSON_WORDS for token in tokens), token_count, 1000
            ),
        },
        "diversity": {
            "mattr_window": window,
            "mattr": _moving_average_type_token_ratio(tokens, window),
        },
        "function_words_per_1000": {
            word: _rate(function_word_counts[word], token_count, 1000)
            for word in sorted(function_word_counts)
        },
        "sentence_starters_per_100": {
            word: _rate(sentence_starter_counts[word], sentence_count, 100)
            for word in sorted(sentence_starter_counts)
        },
    }


def analyze_text(text: str) -> dict[str, object]:
    """Return deterministic normalized measurements without retaining source prose."""
    return _analyze_texts([text])


def _aggregate_metrics(texts: list[str]) -> dict[str, object]:
    return _analyze_texts(texts)


def _privacy_safe_metrics(metrics: dict[str, object]) -> dict[str, object]:
    safe_metrics = {
        key: value
        for key, value in metrics.items()
        if key != "sentence_starters_per_100"
    }
    starters = metrics["sentence_starters_per_100"]
    if not isinstance(starters, dict):
        raise TypeError("sentence starter metrics must be a mapping")
    safe_metrics["sentence_starters_per_100"] = {
        f"sha256:{hashlib.sha256(starter.encode('utf-8')).hexdigest()}": value
        for starter, value in sorted(starters.items())
    }
    return safe_metrics


def _flatten_numeric_metrics(metrics: dict[str, object]) -> dict[str, float | int]:
    flattened: dict[str, float | int] = {}

    def visit(prefix: str, value: object) -> None:
        if isinstance(value, dict):
            if any(not isinstance(key, str) or not key for key in value):
                raise ValueError("metric mapping keys must be nonempty strings")
            for key in sorted(value):
                visit(f"{prefix}.{key}" if prefix else key, value[key])
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            flattened[prefix] = value

    for section in ("distributions", "rates", "diversity"):
        visit(section, metrics[section])
    return flattened


def _metric_ranges(document_metrics: list[dict[str, object]]) -> dict[str, object]:
    flattened_documents = [_flatten_numeric_metrics(metrics) for metrics in document_metrics]
    feature_names = sorted(flattened_documents[0])
    ranges: dict[str, object] = {}
    for feature_name in feature_names:
        values = [metrics[feature_name] for metrics in flattened_documents]
        ranges[feature_name] = {
            "min": _rounded(min(values)),
            "max": _rounded(max(values)),
            "mean": _rounded(statistics.fmean(values)),
            "p10": _percentile(values, 0.10),
            "p90": _percentile(values, 0.90),
            "stdev": _rounded(statistics.pstdev(values)) if len(values) > 1 else 0,
        }
    return ranges


def _sorted_counts(values: list[str]) -> dict[str, int]:
    counts = Counter(values)
    return {value: counts[value] for value in sorted(counts)}


def _profile_section(
    documents: list[CorpusDocument],
    texts_by_id: dict[str, str],
    metrics_by_id: dict[str, dict[str, object]],
) -> dict[str, object]:
    ordered_documents = sorted(documents, key=lambda document: document.document_id)
    metrics = _aggregate_metrics([texts_by_id[document.document_id] for document in ordered_documents])
    return {
        "document_ids": [document.document_id for document in ordered_documents],
        "metrics": _privacy_safe_metrics(metrics),
        "metric_ranges": _metric_ranges(
            [metrics_by_id[document.document_id] for document in ordered_documents]
        ),
    }


def _training_date_strata(
    documents: list[CorpusDocument],
    texts_by_id: dict[str, str],
    metrics_by_id: dict[str, dict[str, object]],
) -> dict[str, object]:
    dates = sorted({document.date for document in documents if document.date})
    strata: dict[str, object] = {}
    for date in dates:
        date_documents = [document for document in documents if document.date == date]
        strata[date] = _profile_section(date_documents, texts_by_id, metrics_by_id)
    return strata


def build_profile(
    documents: list[CorpusDocument],
    holdout_ids: set[str],
    *,
    manifest_path: Path | None = None,
) -> dict[str, object]:
    """Build a training/holdout profile containing metrics and hashes, never prose or paths."""
    document_ids = [document.document_id for document in documents]
    if len(document_ids) != len(set(document_ids)):
        raise ValueError("duplicate document IDs are not allowed")
    if not holdout_ids:
        raise ValueError("at least one holdout document is required")
    unknown_holdout_ids = holdout_ids - set(document_ids)
    if unknown_holdout_ids:
        raise ValueError(f"unknown holdout IDs: {sorted(unknown_holdout_ids)}")

    training_documents = [
        document for document in documents if document.document_id not in holdout_ids
    ]
    holdout_documents = [
        document for document in documents if document.document_id in holdout_ids
    ]
    if not training_documents:
        raise ValueError("at least one training document must remain")

    texts_by_id: dict[str, str] = {}
    hashes_by_id: dict[str, str] = {}
    metrics_by_id: dict[str, dict[str, object]] = {}
    for document in sorted(documents, key=lambda item: item.document_id):
        if document.authorization not in ALLOWED_AUTHORIZATIONS:
            raise ValueError(f"document {document.document_id!r} is not authorized")
        source_path = Path(document.path)
        if not source_path.is_file():
            raise ValueError(f"source path is not a file: {source_path}")
        source_bytes = source_path.read_bytes()
        source_text = source_bytes.decode("utf-8")
        texts_by_id[document.document_id] = source_text
        hashes_by_id[document.document_id] = hashlib.sha256(source_bytes).hexdigest()
        metrics_by_id[document.document_id] = analyze_text(source_text)

    training_section = _profile_section(training_documents, texts_by_id, metrics_by_id)
    training_section["date_strata"] = _training_date_strata(
        training_documents, texts_by_id, metrics_by_id
    )
    holdout_section = _profile_section(holdout_documents, texts_by_id, metrics_by_id)

    training_metrics = training_section["metrics"]
    if not isinstance(training_metrics, dict):
        raise TypeError("training metrics must be a mapping")
    total_word_count = training_metrics["token_count"]
    if not isinstance(total_word_count, int):
        raise TypeError("training token count must be an integer")
    topic_counts = _sorted_counts([document.topic for document in training_documents])
    context_counts = _sorted_counts([document.context for document in training_documents])
    tier = corpus_tier(
        total_word_count,
        len(training_documents),
        len(topic_counts),
        len(context_counts),
    )

    reduced_document_ids = sorted(
        document.document_id
        for document in training_documents
        if metrics_by_id[document.document_id]["coverage"]["reduced"]
    )
    confidence_levels = {
        "provisional": "low",
        "register-specific": "medium",
        "reusable": "high",
        "fiction-rich": "high",
    }
    confidence_level = confidence_levels[tier]
    if reduced_document_ids:
        confidence_level = {"high": "medium", "medium": "low", "low": "low"}[
            confidence_level
        ]
    coverage_basis = (
        f"Training tokenizer coverage is reduced for {len(reduced_document_ids)} document(s)."
        if reduced_document_ids
        else "Training tokenizer coverage is complete."
    )

    if manifest_path is None:
        manifest_path_sha256 = None
        manifest_path_hash_status = "unavailable"
    else:
        normalized_manifest_path = str(Path(manifest_path).resolve())
        manifest_path_sha256 = hashlib.sha256(
            normalized_manifest_path.encode("utf-8")
        ).hexdigest()
        manifest_path_hash_status = "present"

    return {
        "schema_version": "1.0",
        "created_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "provenance": {
            "manifest_path_sha256": manifest_path_sha256,
            "manifest_path_hash_status": manifest_path_hash_status,
            "documents": {
                document_id: {"content_sha256": hashes_by_id[document_id]}
                for document_id in sorted(hashes_by_id)
            },
        },
        "corpus": {
            "tier": tier,
            "total_word_count": total_word_count,
            "document_count": len(training_documents),
            "strata": {
                "topic": topic_counts,
                "register": _sorted_counts(
                    [document.register for document in training_documents]
                ),
                "date": _sorted_counts([document.date for document in training_documents]),
                "context": context_counts,
            },
        },
        "training": training_section,
        "holdout": holdout_section,
        "exclusions": {
            "document_ids": sorted(holdout_ids),
            "reason": "reserved-for-validation",
        },
        "coverage": {
            "tokenizer": "latin-word-v1",
            "reduced": bool(reduced_document_ids),
            "reduced_document_ids": reduced_document_ids,
        },
        "confidence": {
            "level": confidence_level,
            "heuristic": True,
            "basis": [f"Training corpus tier is {tier}.", coverage_basis],
        },
    }


def write_profile(profile: dict, output: Path) -> None:
    """Write a deterministic UTF-8 JSON profile with one final newline."""
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(
        (
            json.dumps(
                profile,
                indent=2,
                sort_keys=True,
                ensure_ascii=False,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
    )


def _require_mapping(value: object, label: str) -> dict:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    return value


def _validate_schema_version(profile: object) -> dict:
    profile_mapping = _require_mapping(profile, "profile")
    if profile_mapping.get("schema_version") != "1.0":
        raise ValueError("profile schema_version must be '1.0'")
    return profile_mapping


def _validated_metric_ranges(value: object, label: str) -> dict[str, dict[str, float | int]]:
    ranges = _require_mapping(value, label)
    required = ("min", "max", "mean", "p10", "p90", "stdev")
    validated: dict[str, dict[str, float | int]] = {}
    if any(not isinstance(key, str) or not key for key in ranges):
        raise ValueError(f"{label} feature names must be nonempty strings")
    for feature_name in sorted(ranges):
        feature_range = _require_mapping(ranges[feature_name], f"{label}.{feature_name}")
        if any(key not in feature_range for key in required):
            raise ValueError(f"{label}.{feature_name} is missing required range values")
        normalized: dict[str, float | int] = {}
        for key in required:
            number = feature_range[key]
            if (
                not isinstance(number, (int, float))
                or isinstance(number, bool)
                or not math.isfinite(number)
            ):
                raise ValueError(f"{label}.{feature_name}.{key} must be numeric")
            normalized[key] = number
        if not (
            normalized["min"] <= normalized["p10"] <= normalized["p90"] <= normalized["max"]
        ):
            raise ValueError(f"{label}.{feature_name} has invalid percentile bounds")
        if not normalized["min"] <= normalized["mean"] <= normalized["max"]:
            raise ValueError(f"{label}.{feature_name}.mean must be within min and max")
        if normalized["stdev"] < 0:
            raise ValueError(f"{label}.{feature_name}.stdev must not be negative")
        validated[feature_name] = normalized
    return validated


def _fit_summary(count: int, total: int) -> dict[str, object]:
    return {
        "count": count,
        "total": total,
        "ratio": round(count / total, 6) if total else 0.0,
    }


def compare_candidate(profile: dict, text: str) -> dict[str, object]:
    """Compare a candidate to persisted training and holdout ranges without identity claims."""
    profile_mapping = _validate_schema_version(profile)
    training = _require_mapping(profile_mapping.get("training"), "profile.training")
    holdout = _require_mapping(profile_mapping.get("holdout"), "profile.holdout")
    coverage = _require_mapping(profile_mapping.get("coverage"), "profile.coverage")
    if not isinstance(coverage.get("tokenizer"), str) or not isinstance(
        coverage.get("reduced"), bool
    ):
        raise ValueError("profile.coverage must include tokenizer and reduced values")
    training_ranges = _validated_metric_ranges(
        training.get("metric_ranges"), "profile.training.metric_ranges"
    )
    holdout_ranges = _validated_metric_ranges(
        holdout.get("metric_ranges"), "profile.holdout.metric_ranges"
    )

    candidate_metrics = analyze_text(text)
    candidate_values = _flatten_numeric_metrics(candidate_metrics)
    if any(not math.isfinite(value) for value in candidate_values.values()):
        raise ValueError("candidate metric values must be finite")
    feature_names = sorted(set(candidate_values) & set(training_ranges))
    deviations: dict[str, object] = {}
    training_p10_count = 0
    training_min_max_count = 0
    holdout_p10_count = 0
    holdout_min_max_count = 0
    holdout_total = 0

    for feature_name in feature_names:
        candidate_value = candidate_values[feature_name]
        training_range = training_ranges[feature_name]
        inside_training_p10 = training_range["p10"] <= candidate_value <= training_range["p90"]
        inside_training_min_max = training_range["min"] <= candidate_value <= training_range["max"]
        training_p10_count += int(inside_training_p10)
        training_min_max_count += int(inside_training_min_max)
        stdev = training_range["stdev"]
        z_score = (
            None
            if stdev == 0
            else _rounded((candidate_value - training_range["mean"]) / stdev)
        )

        holdout_range = holdout_ranges.get(feature_name)
        if holdout_range is None:
            inside_holdout_p10 = None
            inside_holdout_min_max = None
        else:
            holdout_total += 1
            inside_holdout_p10 = holdout_range["p10"] <= candidate_value <= holdout_range["p90"]
            inside_holdout_min_max = holdout_range["min"] <= candidate_value <= holdout_range["max"]
            holdout_p10_count += int(inside_holdout_p10)
            holdout_min_max_count += int(inside_holdout_min_max)

        deviations[feature_name] = {
            "candidate": _rounded(candidate_value),
            "training": training_range,
            "inside_training_p10_p90": inside_training_p10,
            "inside_training_min_max": inside_training_min_max,
            "z_score": z_score,
            "holdout": holdout_range,
            "inside_holdout_p10_p90": inside_holdout_p10,
            "inside_holdout_min_max": inside_holdout_min_max,
        }

    reminders = [
        "Semantic content still requires a separate comparison.",
        "Naturalness requires human reading rather than metric optimization.",
        "This report does not determine authorship, identity, personality, or a universal or permanent voice.",
    ]
    candidate_coverage = _require_mapping(candidate_metrics.get("coverage"), "candidate coverage")
    if candidate_coverage.get("reduced") is True:
        reminders.append(
            "Candidate tokenizer coverage is reduced; metric comparisons may be incomplete."
        )

    return {
        "schema_version": "1.0",
        "candidate_coverage": candidate_coverage,
        "features_evaluated": len(feature_names),
        "features_inside_training_p10_p90": _fit_summary(
            training_p10_count, len(feature_names)
        ),
        "features_inside_training_min_max": _fit_summary(
            training_min_max_count, len(feature_names)
        ),
        "features_inside_holdout_p10_p90": _fit_summary(
            holdout_p10_count, holdout_total
        ),
        "features_inside_holdout_min_max": _fit_summary(
            holdout_min_max_count, holdout_total
        ),
        "deviations": deviations,
        "reminders": reminders,
    }


def find_phrase_overlaps(
    source_texts: Iterable[str],
    candidate: str,
    min_tokens: int = 8,
) -> list[dict[str, object]]:
    """Return hashes and positions for maximal overlaps, never the matched prose."""
    if not isinstance(min_tokens, int) or isinstance(min_tokens, bool) or min_tokens < 1:
        raise ValueError("min_tokens must be an integer of at least 1")

    candidate_tokens = _tokenize(candidate)
    candidate_positions: dict[str, list[int]] = {}
    for candidate_index, token in enumerate(candidate_tokens):
        candidate_positions.setdefault(token, []).append(candidate_index)
    common_phrases = frozenset(COMMON_PHRASES)
    raw_matches: list[dict[str, object]] = []

    for source_index, source_text in enumerate(source_texts):
        source_tokens = _tokenize(source_text)
        for source_start, token in enumerate(source_tokens):
            for candidate_start in candidate_positions.get(token, []):
                if (
                    source_start > 0
                    and candidate_start > 0
                    and source_tokens[source_start - 1] == candidate_tokens[candidate_start - 1]
                ):
                    continue
                token_count = 0
                while (
                    source_start + token_count < len(source_tokens)
                    and candidate_start + token_count < len(candidate_tokens)
                    and source_tokens[source_start + token_count]
                    == candidate_tokens[candidate_start + token_count]
                ):
                    token_count += 1
                if token_count < min_tokens:
                    continue
                normalized_phrase = " ".join(
                    source_tokens[source_start : source_start + token_count]
                )
                if normalized_phrase in common_phrases:
                    continue
                raw_matches.append(
                    {
                        "source_index": source_index,
                        "source_start_token": source_start,
                        "source_end_token": source_start + token_count,
                        "candidate_start_token": candidate_start,
                        "candidate_end_token": candidate_start + token_count,
                        "token_count": token_count,
                        "sha256": hashlib.sha256(normalized_phrase.encode("utf-8")).hexdigest(),
                    }
                )

    unique_matches: list[dict[str, object]] = []
    seen: set[tuple[int, int, int, int, int]] = set()
    for match in raw_matches:
        identity = (
            int(match["source_index"]),
            int(match["source_start_token"]),
            int(match["source_end_token"]),
            int(match["candidate_start_token"]),
            int(match["candidate_end_token"]),
        )
        if identity not in seen:
            seen.add(identity)
            unique_matches.append(match)

    maximal_matches = [
        match
        for match in unique_matches
        if not any(
            other is not match
            and other["source_index"] == match["source_index"]
            and other["token_count"] > match["token_count"]
            and other["source_start_token"] <= match["source_start_token"]
            and other["source_end_token"] >= match["source_end_token"]
            and other["candidate_start_token"] <= match["candidate_start_token"]
            and other["candidate_end_token"] >= match["candidate_end_token"]
            for other in unique_matches
        )
    ]
    return sorted(
        maximal_matches,
        key=lambda match: (
            match["source_index"],
            match["candidate_start_token"],
            match["source_start_token"],
            -match["token_count"],
        ),
    )


def _usable_date_strata(profile: dict) -> list[tuple[str, dict[str, float | int]]]:
    profile_mapping = _validate_schema_version(profile)
    training = _require_mapping(profile_mapping.get("training"), "profile.training")
    date_strata = _require_mapping(
        training.get("date_strata"), "profile.training.date_strata"
    )
    if any(not isinstance(date, str) or not date for date in date_strata):
        raise ValueError("profile.training.date_strata keys must be nonempty strings")
    usable: list[tuple[str, dict[str, float | int]]] = []
    for date in sorted(date_strata):
        stratum = date_strata[date]
        if not isinstance(stratum, dict):
            continue
        document_ids = stratum.get("document_ids")
        metrics = stratum.get("metrics")
        if not isinstance(document_ids, list) or not document_ids or not isinstance(metrics, dict):
            continue
        if any(not isinstance(metrics.get(section), dict) for section in ("distributions", "rates", "diversity")):
            continue
        flattened = _flatten_numeric_metrics(metrics)
        if flattened and all(math.isfinite(value) for value in flattened.values()):
            usable.append((date, flattened))
    return usable


def build_drift_report(profile: dict) -> dict[str, object]:
    """Describe earliest-to-latest changes using persisted training date strata only."""
    usable = _usable_date_strata(profile)
    date_order = [date for date, _ in usable]
    if len(usable) < 2:
        return {
            "schema_version": "1.0",
            "status": "insufficient-data",
            "date_order": date_order,
            "comparison": None,
            "caution": "Fewer than two usable nonempty training date strata are available for temporal comparison.",
        }

    from_date, from_metrics = usable[0]
    to_date, to_metrics = usable[-1]
    changes: dict[str, object] = {}
    for feature_name in sorted(set(from_metrics) & set(to_metrics)):
        from_value = from_metrics[feature_name]
        to_value = to_metrics[feature_name]
        delta = to_value - from_value
        changes[feature_name] = {
            "from": _rounded(from_value),
            "to": _rounded(to_value),
            "absolute_delta": _rounded(delta),
            "relative_delta": None if from_value == 0 else _rounded(delta / from_value),
        }
    return {
        "schema_version": "1.0",
        "status": "descriptive-only",
        "date_order": date_order,
        "comparison": {
            "from_date": from_date,
            "to_date": to_date,
            "changes": changes,
        },
        "caution": (
            "This is descriptive temporal variation and may reflect topic, register, or editing changes; "
            "it is not evidence of identity or psychological change."
        ),
    }


def _write_profile_markdown(profile: dict, report_path: Path) -> None:
    provenance = _require_mapping(profile.get("provenance"), "profile.provenance")
    documents = _require_mapping(provenance.get("documents"), "profile.provenance.documents")
    corpus = _require_mapping(profile.get("corpus"), "profile.corpus")
    training = _require_mapping(profile.get("training"), "profile.training")
    holdout = _require_mapping(profile.get("holdout"), "profile.holdout")
    coverage = _require_mapping(profile.get("coverage"), "profile.coverage")
    confidence = _require_mapping(profile.get("confidence"), "profile.confidence")
    content_hashes = sorted(
        str(_require_mapping(value, "document provenance").get("content_sha256"))
        for value in documents.values()
    )
    lines = [
        "# Writing Voice Profile",
        "",
        f"- Schema: {profile.get('schema_version')}",
        f"- Manifest path SHA-256: {provenance.get('manifest_path_sha256')}",
        f"- Content SHA-256 values: {', '.join(content_hashes)}",
        f"- Corpus tier: {corpus.get('tier')}",
        f"- Training documents: {len(training.get('document_ids', []))}",
        f"- Holdout documents: {len(holdout.get('document_ids', []))}",
        f"- Training token count: {corpus.get('total_word_count')}",
        f"- Tokenizer: {coverage.get('tokenizer')}",
        f"- Reduced coverage: {str(coverage.get('reduced')).lower()}",
        f"- Confidence: {confidence.get('level')}",
        "",
    ]
    report_path = Path(report_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def _build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Deterministic writing-voice metrics")
    subparsers = parser.add_subparsers(dest="command", required=True)

    profile_parser = subparsers.add_parser("profile")
    profile_parser.add_argument("--manifest", required=True, type=Path)
    profile_parser.add_argument("--output", required=True, type=Path)
    profile_parser.add_argument("--report", required=True, type=Path)
    profile_parser.add_argument("--holdout-fraction", type=float, default=0.25)
    profile_parser.add_argument("--seed", type=int, default=17)

    compare_parser = subparsers.add_parser("compare")
    compare_parser.add_argument("--profile", required=True, type=Path)
    compare_parser.add_argument("--input", required=True, type=Path)
    compare_parser.add_argument("--output", required=True, type=Path)

    drift_parser = subparsers.add_parser("drift")
    drift_parser.add_argument("--profile", required=True, type=Path)
    drift_parser.add_argument("--output", required=True, type=Path)
    return parser


def _read_json(path: Path) -> object:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    """Run the profile, compare, or drift command; return 2 for expected input failures."""
    args = _build_argument_parser().parse_args(argv)
    try:
        if args.command == "profile":
            documents = load_manifest(args.manifest)
            training, holdout = split_documents(
                documents, holdout_fraction=args.holdout_fraction, seed=args.seed
            )
            holdout_ids = {document.document_id for document in holdout}
            profile = build_profile(
                training + holdout,
                holdout_ids,
                manifest_path=args.manifest,
            )
            write_profile(profile, args.output)
            _write_profile_markdown(profile, args.report)
        elif args.command == "compare":
            profile = _read_json(args.profile)
            candidate = args.input.read_text(encoding="utf-8")
            comparison = compare_candidate(profile, candidate)
            write_profile(comparison, args.output)
        elif args.command == "drift":
            profile = _read_json(args.profile)
            drift = build_drift_report(profile)
            write_profile(drift, args.output)
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ManifestError, ValueError) as error:
        message = str(error).splitlines()[0] if str(error) else error.__class__.__name__
        print(f"error: {message}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
