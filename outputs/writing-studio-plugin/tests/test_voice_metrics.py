import hashlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "writing-voice"
    / "scripts"
    / "voice_metrics.py"
)
SPEC = importlib.util.spec_from_file_location("voice_metrics", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load voice_metrics from {MODULE_PATH}")
VOICE_METRICS = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VOICE_METRICS
SPEC.loader.exec_module(VOICE_METRICS)

CorpusDocument = VOICE_METRICS.CorpusDocument
ManifestError = VOICE_METRICS.ManifestError
corpus_tier = VOICE_METRICS.corpus_tier
load_manifest = VOICE_METRICS.load_manifest
split_documents = VOICE_METRICS.split_documents
analyze_text = VOICE_METRICS.analyze_text
build_profile = VOICE_METRICS.build_profile
write_profile = VOICE_METRICS.write_profile
compare_candidate = VOICE_METRICS.compare_candidate
find_phrase_overlaps = VOICE_METRICS.find_phrase_overlaps
build_drift_report = VOICE_METRICS.build_drift_report
main = VOICE_METRICS.main


HEADER = (
    "document_id,path,date,topic,register,audience,context,authorization,"
    "editing_level,collaborators,translation,ai_involvement,include"
)


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.corpus_directory = Path(self.temporary_directory.name) / "corpus"
        self.corpus_directory.mkdir()

        contents = {
            "doc-1.txt": "first document. unique secret sentence",
            "doc-2.txt": "second document.",
            "doc-3.txt": "third document.",
            "doc-4.txt": "fourth document reserved for later profile holdout tests.",
        }
        for filename, text in contents.items():
            (self.corpus_directory / filename).write_text(text, encoding="utf-8")

        self.documents = [
            CorpusDocument(
                document_id=f"doc-{number}",
                path=self.corpus_directory / f"doc-{number}.txt",
                date=f"2024-01-0{number}",
                topic="product" if number < 3 else "support",
                register="professional",
                audience="customers",
                context="email" if number % 2 else "article",
                authorization="self-authored",
                editing_level="light",
                collaborators="none",
                translation="none",
                ai_involvement="none",
            )
            for number in range(1, 5)
        ]
        self.manifest_path = self.write_manifest(
            [self.valid_row(number) for number in range(1, 5)]
        )

    def valid_row(self, number, **overrides):
        row = {
            "document_id": f"doc-{number}",
            "path": f"corpus/doc-{number}.txt",
            "date": f"2024-01-0{number}",
            "topic": "product" if number < 3 else "support",
            "register": "professional",
            "audience": "customers",
            "context": "email" if number % 2 else "article",
            "authorization": "self-authored",
            "editing_level": "light",
            "collaborators": "none",
            "translation": "none",
            "ai_involvement": "none",
            "include": "true",
        }
        row.update(overrides)
        return row

    def write_manifest(self, rows):
        lines = [HEADER]
        for row in rows:
            lines.append(",".join(row.get(field, "") for field in HEADER.split(",")))
        self.manifest_path = Path(self.temporary_directory.name) / "manifest.csv"
        self.manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return self.manifest_path

    def test_loads_exact_header_with_metadata_only(self):
        loaded = load_manifest(self.manifest_path)
        self.assertEqual([document.document_id for document in loaded], ["doc-1", "doc-2", "doc-3", "doc-4"])
        self.assertEqual(loaded[0].path, self.corpus_directory / "doc-1.txt")
        self.assertFalse(hasattr(loaded[0], "text"))

    def test_rejects_missing_required_header_column(self):
        self.manifest_path.write_text(
            HEADER.replace(",authorization", "") + "\n", encoding="utf-8"
        )
        with self.assertRaisesRegex(ManifestError, "authorization"):
            load_manifest(self.manifest_path)

    def test_rejects_reordered_complete_header(self):
        fields = HEADER.split(",")
        fields[0], fields[1] = fields[1], fields[0]
        self.manifest_path.write_text(
            ",".join(fields) + "\n" + ",".join(self.valid_row(1).values()) + "\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ManifestError, "header"):
            load_manifest(self.manifest_path)

    def test_rejects_missing_authorization(self):
        self.write_manifest([self.valid_row(1, authorization="")])
        with self.assertRaisesRegex(ManifestError, "authorization"):
            load_manifest(self.manifest_path)

    def test_rejects_missing_source_file(self):
        self.write_manifest([self.valid_row(1, path="corpus/missing.txt")])
        with self.assertRaisesRegex(ManifestError, "does not exist"):
            load_manifest(self.manifest_path)

    def test_skips_excluded_row_before_requiring_source_file(self):
        self.write_manifest([self.valid_row(1, path="corpus/missing.txt", include="false")])
        self.assertEqual(load_manifest(self.manifest_path), [])

    def test_rejects_invalid_authorization(self):
        self.write_manifest([self.valid_row(1, authorization="unknown")])
        with self.assertRaisesRegex(ManifestError, "authorization"):
            load_manifest(self.manifest_path)

    def test_rejects_invalid_include(self):
        self.write_manifest([self.valid_row(1, include="True")])
        with self.assertRaisesRegex(ManifestError, "include"):
            load_manifest(self.manifest_path)

    def test_rejects_duplicate_included_document_ids(self):
        self.write_manifest([self.valid_row(1), self.valid_row(1, path="corpus/doc-2.txt")])
        with self.assertRaisesRegex(ManifestError, "duplicate.*doc-1"):
            load_manifest(self.manifest_path)

    def test_resolves_relative_source_paths_against_manifest_directory(self):
        self.write_manifest([self.valid_row(2)])
        loaded = load_manifest(self.manifest_path)
        self.assertEqual(loaded[0].path, self.corpus_directory / "doc-2.txt")

    def test_rejects_source_path_that_is_not_a_file(self):
        self.write_manifest([self.valid_row(1, path="corpus")])
        with self.assertRaisesRegex(ManifestError, "not a file"):
            load_manifest(self.manifest_path)

    def test_split_is_whole_document_and_deterministic(self):
        train_a, holdout_a = split_documents(self.documents, 0.25, 17)
        train_b, holdout_b = split_documents(self.documents, 0.25, 17)
        self.assertEqual([d.document_id for d in holdout_a], [d.document_id for d in holdout_b])
        self.assertFalse(set(d.document_id for d in train_a) & set(d.document_id for d in holdout_a))

    def test_split_rejects_empty_documents(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            split_documents([])

    def test_split_rejects_invalid_holdout_fraction(self):
        for fraction in (0, 1, -0.1, 1.1):
            with self.subTest(fraction=fraction):
                with self.assertRaises(ValueError):
                    split_documents(self.documents, fraction)

    def test_split_preserves_every_input_once_and_keeps_training_document(self):
        train, holdout = split_documents(self.documents, 0.5, 4)
        self.assertEqual(
            sorted(document.document_id for document in train + holdout),
            ["doc-1", "doc-2", "doc-3", "doc-4"],
        )
        self.assertGreaterEqual(len(train), 1)
        self.assertGreaterEqual(len(holdout), 1)

    def test_four_documents_at_quarter_fraction_has_one_holdout(self):
        _, holdout = split_documents(self.documents, 0.25, 17)
        self.assertEqual(len(holdout), 1)

    def test_three_documents_with_point_four_fraction_has_two_holdouts(self):
        train, holdout = split_documents(self.documents[:3], 0.4, 17)
        self.assertEqual(len(holdout), 2)
        self.assertEqual(len(train), 1)

    def test_five_documents_at_point_two_fraction_has_two_holdouts(self):
        fifth_document = CorpusDocument(
            document_id="doc-5",
            path=self.corpus_directory / "doc-4.txt",
            date="2024-01-05",
            topic="support",
            register="professional",
            audience="customers",
            context="email",
            authorization="self-authored",
            editing_level="light",
            collaborators="none",
            translation="none",
            ai_involvement="none",
        )
        train, holdout = split_documents(self.documents + [fifth_document], 0.2, 17)
        self.assertEqual(len(holdout), 2)
        self.assertEqual(len(train), 3)

    def test_two_holdouts_are_used_when_feasible_within_one_document(self):
        fifth_document = CorpusDocument(
            document_id="doc-5",
            path=self.corpus_directory / "doc-4.txt",
            date="2024-01-05",
            topic="support",
            register="professional",
            audience="customers",
            context="email",
            authorization="self-authored",
            editing_level="light",
            collaborators="none",
            translation="none",
            ai_involvement="none",
        )
        _, holdout = split_documents(self.documents + [fifth_document], 0.25, 17)
        self.assertEqual(len(holdout), 2)

    def test_tiny_corpus_is_provisional(self):
        self.assertEqual(corpus_tier(1200, 1, 1, 1), "provisional")

    def test_register_specific_tier_requires_five_thousand_words(self):
        self.assertEqual(corpus_tier(5000, 2, 1, 1), "register-specific")

    def test_reusable_tier_requires_all_diversity_thresholds(self):
        self.assertEqual(corpus_tier(15000, 12, 3, 2), "reusable")
        self.assertEqual(corpus_tier(15000, 11, 3, 2), "register-specific")

    def test_fiction_rich_tier_requires_reusable_diversity(self):
        self.assertEqual(corpus_tier(25000, 12, 3, 2), "fiction-rich")
        self.assertEqual(corpus_tier(25000, 12, 2, 2), "register-specific")


class VoiceMetricTests(unittest.TestCase):
    valid_row = ManifestTests.valid_row
    write_manifest = ManifestTests.write_manifest

    def setUp(self):
        ManifestTests.setUp(self)

    def test_analyze_text_returns_normalized_metrics(self):
        metrics = analyze_text("I wait. I wait; then I leave.\n\nDo you follow?")
        self.assertEqual(metrics["token_count"], 10)
        self.assertIn("sentence_length", metrics["distributions"])
        self.assertIn("semicolon_per_1000_tokens", metrics["rates"])
        self.assertIn("question_per_100_sentences", metrics["rates"])

    def test_public_analyze_text_form_feed_is_not_a_sentence_terminator(self):
        metrics = analyze_text("one\ftwo")
        self.assertEqual(metrics["token_count"], 2)
        self.assertEqual(metrics["sentence_count"], 1)

    def test_empty_text_has_exact_zero_safe_metric_schema(self):
        self.assertEqual(
            analyze_text(" \n\t"),
            {
                "coverage": {
                    "tokenizer": "latin-word-v1",
                    "reduced": False,
                    "reason": None,
                },
                "token_count": 0,
                "sentence_count": 0,
                "paragraph_count": 0,
                "distributions": {
                    name: {"mean": 0, "median": 0, "p10": 0, "p90": 0, "stdev": 0}
                    for name in ("sentence_length", "paragraph_length", "word_length")
                },
                "rates": {
                    "comma_per_1000_tokens": 0,
                    "semicolon_per_1000_tokens": 0,
                    "colon_per_1000_tokens": 0,
                    "dash_per_1000_tokens": 0,
                    "ellipsis_per_1000_tokens": 0,
                    "question_per_100_sentences": 0,
                    "exclamation_per_100_sentences": 0,
                    "contraction_per_1000_tokens": 0,
                    "first_person_per_1000_tokens": 0,
                },
                "diversity": {"mattr_window": 0, "mattr": 0},
                "function_words_per_1000": {},
                "sentence_starters_per_100": {},
            },
        )

    def test_distributions_use_linear_percentiles_and_population_stdev(self):
        distribution = analyze_text("A. One two three. One two three four five.")[
            "distributions"
        ]["sentence_length"]
        self.assertEqual(
            distribution,
            {
                "mean": 3,
                "median": 3,
                "p10": 1.4,
                "p90": 4.6,
                "stdev": 1.632993,
            },
        )

    def test_mattr_uses_available_window_and_is_deterministic(self):
        first = analyze_text("a b a c")
        second = analyze_text("a b a c")
        self.assertEqual(first["diversity"], {"mattr_window": 4, "mattr": 0.75})
        self.assertEqual(first, second)

    def test_mattr_caps_window_at_fifty_tokens(self):
        metrics = analyze_text(" ".join(["a"] * 50 + ["b"]))
        self.assertEqual(metrics["token_count"], 51)
        self.assertEqual(metrics["diversity"]["mattr_window"], 50)
        self.assertEqual(metrics["diversity"]["mattr"], 0.03)

    def test_tokenizer_keeps_internal_straight_and_curly_apostrophes(self):
        metrics = analyze_text("can't can’t")
        self.assertEqual(metrics["token_count"], 2)
        self.assertEqual(metrics["rates"]["contraction_per_1000_tokens"], 1000)

    def test_rates_count_supported_punctuation_and_first_person(self):
        metrics = analyze_text(
            "I, can't; wait: now - later – soon — done... What… Really?"
        )
        self.assertEqual(metrics["rates"]["comma_per_1000_tokens"], 111.111111)
        self.assertEqual(metrics["rates"]["semicolon_per_1000_tokens"], 111.111111)
        self.assertEqual(metrics["rates"]["colon_per_1000_tokens"], 111.111111)
        self.assertEqual(metrics["rates"]["dash_per_1000_tokens"], 333.333333)
        self.assertEqual(metrics["rates"]["ellipsis_per_1000_tokens"], 222.222222)
        self.assertEqual(metrics["rates"]["first_person_per_1000_tokens"], 111.111111)

    def test_question_and_exclamation_rates_use_sentence_denominator(self):
        rates = analyze_text("Really? Yes! Fine.")["rates"]
        self.assertEqual(rates["question_per_100_sentences"], 33.333333)
        self.assertEqual(rates["exclamation_per_100_sentences"], 33.333333)

    def test_function_words_and_sentence_starters_are_sorted(self):
        metrics = analyze_text("But I wait. And we leave.")
        self.assertEqual(list(metrics["function_words_per_1000"]), ["and", "but", "i", "we"])
        self.assertEqual(list(metrics["sentence_starters_per_100"]), ["and", "but"])

    def test_tokenizer_coverage_is_reduced_below_sixty_percent(self):
        coverage = analyze_text("ab天地")["coverage"]
        self.assertTrue(coverage["reduced"])
        self.assertIn("60%", coverage["reason"])

    def test_tokenizer_coverage_is_full_at_sixty_percent(self):
        self.assertEqual(
            analyze_text("abc天地")["coverage"],
            {"tokenizer": "latin-word-v1", "reduced": False, "reason": None},
        )

    def test_tokenizer_accepts_extended_unicode_latin_letters(self):
        metrics = analyze_text("Ꜳ ꜳ")
        self.assertEqual(metrics["token_count"], 2)
        self.assertEqual(
            metrics["coverage"],
            {"tokenizer": "latin-word-v1", "reduced": False, "reason": None},
        )

    def test_profile_excludes_holdout_text(self):
        profile = build_profile(self.documents, {"doc-4"})
        self.assertEqual(profile["holdout"]["document_ids"], ["doc-4"])
        self.assertNotIn("doc-4", profile["training"]["document_ids"])

    def test_profile_aggregate_coverage_uses_only_source_characters(self):
        self.documents[0].path.write_text("ab天地", encoding="utf-8")
        profile = build_profile(self.documents[:2], {"doc-2"})
        self.assertTrue(profile["training"]["metrics"]["coverage"]["reduced"])
        self.assertEqual(profile["training"]["metrics"]["token_count"], 1)

    def test_profile_aggregate_preserves_private_document_boundaries(self):
        self.documents[0].path.write_text("one", encoding="utf-8")
        self.documents[1].path.write_text("two", encoding="utf-8")
        metrics = build_profile(self.documents[:3], {"doc-3"})["training"]["metrics"]
        self.assertEqual(metrics["token_count"], 2)
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertEqual(metrics["paragraph_count"], 2)
        self.assertEqual(
            metrics["coverage"],
            {"tokenizer": "latin-word-v1", "reduced": False, "reason": None},
        )
        self.assertEqual(
            metrics["rates"],
            {
                "comma_per_1000_tokens": 0,
                "semicolon_per_1000_tokens": 0,
                "colon_per_1000_tokens": 0,
                "dash_per_1000_tokens": 0,
                "ellipsis_per_1000_tokens": 0,
                "question_per_100_sentences": 0,
                "exclamation_per_100_sentences": 0,
                "contraction_per_1000_tokens": 0,
                "first_person_per_1000_tokens": 0,
            },
        )

    def test_profile_aggregate_does_not_split_real_source_form_feed(self):
        self.documents[0].path.write_text("one\ftwo", encoding="utf-8")
        self.documents[1].path.write_text("three", encoding="utf-8")
        metrics = build_profile(self.documents[:3], {"doc-3"})["training"]["metrics"]
        self.assertEqual(metrics["token_count"], 3)
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertEqual(metrics["paragraph_count"], 2)
        self.assertEqual(
            metrics["distributions"]["sentence_length"],
            {
                "mean": 1.5,
                "median": 1.5,
                "p10": 1.1,
                "p90": 1.9,
                "stdev": 0.5,
            },
        )
        self.assertEqual(
            metrics["sentence_starters_per_100"],
            {
                "sha256:7692c3ad3540bb803c020b3aee66cd8887123234ea0c6e7143c0add73ff431ed": 50,
                "sha256:8b5b9db0c13db24256c829aa364aa90c6d2eba318b9232a4ab9313b954d3555f": 50,
            },
        )
        self.assertEqual(
            metrics["coverage"],
            {"tokenizer": "latin-word-v1", "reduced": False, "reason": None},
        )
        self.assertEqual(
            metrics["rates"],
            {
                "comma_per_1000_tokens": 0,
                "semicolon_per_1000_tokens": 0,
                "colon_per_1000_tokens": 0,
                "dash_per_1000_tokens": 0,
                "ellipsis_per_1000_tokens": 0,
                "question_per_100_sentences": 0,
                "exclamation_per_100_sentences": 0,
                "contraction_per_1000_tokens": 0,
                "first_person_per_1000_tokens": 0,
            },
        )

    def test_profile_has_exact_top_level_schema_and_split_metadata(self):
        profile = build_profile(self.documents, {"doc-4"})
        self.assertEqual(
            list(profile),
            [
                "schema_version",
                "created_at",
                "provenance",
                "corpus",
                "training",
                "holdout",
                "exclusions",
                "coverage",
                "confidence",
            ],
        )
        self.assertEqual(profile["schema_version"], "1.0")
        self.assertRegex(profile["created_at"], r"\+?\d{4}-.*Z$")
        self.assertEqual(profile["training"]["document_ids"], ["doc-1", "doc-2", "doc-3"])
        self.assertEqual(
            profile["exclusions"],
            {"document_ids": ["doc-4"], "reason": "reserved-for-validation"},
        )

    def test_profile_stores_hashes_not_raw_text_or_paths(self):
        profile = build_profile(
            self.documents,
            {"doc-4"},
            manifest_path=self.manifest_path,
        )
        serialized = json.dumps(profile)
        expected_hash = hashlib.sha256(
            (self.corpus_directory / "doc-1.txt").read_bytes()
        ).hexdigest()
        self.assertEqual(
            profile["provenance"]["documents"]["doc-1"],
            {"content_sha256": expected_hash},
        )
        self.assertNotIn("unique secret sentence", serialized)
        self.assertNotIn('"unique"', serialized.casefold())
        self.assertIn("sha256", serialized)
        escaped_source_path = json.dumps(str(self.corpus_directory.resolve()))[1:-1]
        escaped_manifest_path = json.dumps(str(self.manifest_path.resolve()))[1:-1]
        self.assertNotIn(escaped_source_path, serialized)
        self.assertNotIn(escaped_manifest_path, serialized)

    def test_profile_hashes_supplied_normalized_manifest_path(self):
        profile = build_profile(
            self.documents,
            {"doc-4"},
            manifest_path=self.manifest_path.parent / "." / self.manifest_path.name,
        )
        expected = hashlib.sha256(
            str(self.manifest_path.resolve()).encode("utf-8")
        ).hexdigest()
        self.assertEqual(
            profile["provenance"]["manifest_path_sha256"], expected
        )
        self.assertEqual(
            profile["provenance"]["manifest_path_hash_status"], "present"
        )

    def test_profile_marks_omitted_manifest_path_unavailable(self):
        provenance = build_profile(self.documents, {"doc-4"})["provenance"]
        self.assertIsNone(provenance["manifest_path_sha256"])
        self.assertEqual(provenance["manifest_path_hash_status"], "unavailable")

    def test_profile_aggregates_training_corpus_strata_and_metric_ranges(self):
        profile = build_profile(self.documents, {"doc-4"})
        self.assertEqual(
            profile["corpus"],
            {
                "tier": "provisional",
                "total_word_count": 9,
                "document_count": 3,
                "strata": {
                    "topic": {"product": 2, "support": 1},
                    "register": {"professional": 3},
                    "date": {"2024-01-01": 1, "2024-01-02": 1, "2024-01-03": 1},
                    "context": {"article": 1, "email": 2},
                },
            },
        )
        self.assertEqual(profile["confidence"]["level"], "low")
        ranges = profile["training"]["metric_ranges"]
        self.assertIn("distributions.sentence_length.mean", ranges)
        self.assertIn("rates.semicolon_per_1000_tokens", ranges)
        self.assertIn("diversity.mattr", ranges)
        self.assertEqual(
            list(ranges["diversity.mattr"]),
            ["min", "max", "mean", "p10", "p90", "stdev"],
        )
        self.assertEqual(
            list(profile["training"]["date_strata"]),
            ["2024-01-01", "2024-01-02", "2024-01-03"],
        )
        self.assertEqual(
            profile["training"]["date_strata"]["2024-01-02"]["document_ids"],
            ["doc-2"],
        )
        self.assertIn(
            "rates.semicolon_per_1000_tokens",
            profile["training"]["date_strata"]["2024-01-02"]["metric_ranges"],
        )

    def test_profile_metric_ranges_use_numeric_document_values(self):
        self.documents[0].path.write_text("One.", encoding="utf-8")
        self.documents[1].path.write_text("One two three.", encoding="utf-8")
        self.documents[2].path.write_text(
            "One two three four five.", encoding="utf-8"
        )
        ranges = build_profile(self.documents, {"doc-4"})["training"][
            "metric_ranges"
        ]["distributions.sentence_length.mean"]
        self.assertEqual(
            ranges,
            {
                "min": 1,
                "max": 5,
                "mean": 3,
                "p10": 1.4,
                "p90": 4.6,
                "stdev": 1.632993,
            },
        )

    def test_holdout_changes_do_not_change_training_baseline(self):
        original = build_profile(self.documents, {"doc-4"})
        self.documents[-1].path.write_text(
            "天地" * 100,
            encoding="utf-8",
        )
        self.documents[-1] = replace(self.documents[-1], date="2099-12-31")
        changed = build_profile(self.documents, {"doc-4"})
        self.assertEqual(changed["training"], original["training"])
        self.assertEqual(changed["corpus"], original["corpus"])
        self.assertEqual(changed["coverage"], original["coverage"])
        self.assertEqual(changed["confidence"], original["confidence"])
        self.assertNotEqual(changed["holdout"], original["holdout"])
        self.assertNotIn("2099-12-31", json.dumps(changed["training"]["date_strata"]))

    def test_register_specific_complete_coverage_has_medium_confidence(self):
        self.documents[0].path.write_text("word " * 5000, encoding="utf-8")
        profile = build_profile(self.documents[:2], {"doc-2"})
        self.assertEqual(profile["corpus"]["tier"], "register-specific")
        self.assertEqual(profile["confidence"]["level"], "medium")

    def test_reusable_complete_coverage_has_high_confidence(self):
        self.documents[0].path.write_text("word " * 1250, encoding="utf-8")
        training_documents = [
            replace(
                self.documents[0],
                document_id=f"train-{number:02d}",
                topic=f"topic-{number % 3}",
                context=f"context-{number % 2}",
            )
            for number in range(12)
        ]
        holdout = replace(self.documents[1], document_id="holdout")
        profile = build_profile(training_documents + [holdout], {"holdout"})
        self.assertEqual(profile["corpus"]["tier"], "reusable")
        self.assertEqual(profile["confidence"]["level"], "high")

    def test_profile_reports_reduced_training_coverage_and_lowers_confidence(self):
        self.documents[0].path.write_text(
            ("word " * 5000) + ("天地" * 10000),
            encoding="utf-8",
        )
        profile = build_profile(self.documents[:2], {"doc-2"})
        self.assertEqual(
            profile["coverage"],
            {
                "tokenizer": "latin-word-v1",
                "reduced": True,
                "reduced_document_ids": ["doc-1"],
            },
        )
        self.assertEqual(profile["corpus"]["tier"], "register-specific")
        self.assertEqual(profile["confidence"]["level"], "low")
        self.assertTrue(profile["confidence"]["heuristic"])
        self.assertTrue(any("reduced" in item for item in profile["confidence"]["basis"]))

    def test_profile_rejects_unknown_holdout_id(self):
        with self.assertRaisesRegex(ValueError, "unknown holdout"):
            build_profile(self.documents, {"missing"})

    def test_profile_rejects_duplicate_document_ids(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            build_profile(self.documents + [self.documents[0]], {"doc-4"})

    def test_profile_requires_holdout(self):
        with self.assertRaisesRegex(ValueError, "holdout"):
            build_profile(self.documents, set())

    def test_profile_requires_remaining_training_documents(self):
        with self.assertRaisesRegex(ValueError, "training"):
            build_profile(self.documents, {document.document_id for document in self.documents})

    def test_profile_rejects_non_file_source(self):
        directory_document = replace(self.documents[0], path=self.corpus_directory)
        with self.assertRaisesRegex(ValueError, "not a file"):
            build_profile([directory_document, self.documents[1]], {"doc-2"})

    def test_profile_rejects_non_utf8_source(self):
        self.documents[0].path.write_bytes(b"\xff\xfe")
        with self.assertRaises(UnicodeDecodeError):
            build_profile(self.documents[:2], {"doc-2"})

    def test_write_profile_emits_deterministic_utf8_json_and_round_trips(self):
        profile = {"z": "café", "a": {"value": 1}}
        output = Path(self.temporary_directory.name) / "nested" / "profile.json"
        write_profile(profile, output)
        expected = (
            json.dumps(profile, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        ).encode("utf-8")
        self.assertEqual(output.read_bytes(), expected)
        self.assertEqual(json.loads(output.read_bytes().decode("utf-8")), profile)


class VoiceComparisonOverlapDriftCliTests(unittest.TestCase):
    valid_row = ManifestTests.valid_row
    write_manifest = ManifestTests.write_manifest

    def setUp(self):
        ManifestTests.setUp(self)
        self.profile = {
            "schema_version": "1.0",
            "coverage": {
                "tokenizer": "latin-word-v1",
                "reduced": False,
                "reduced_document_ids": [],
            },
            "training": {
                "metric_ranges": {
                    "rates.colon_per_1000_tokens": {
                        "min": 0,
                        "max": 0,
                        "mean": 0,
                        "p10": 0,
                        "p90": 0,
                        "stdev": 0,
                    },
                    "rates.comma_per_1000_tokens": {
                        "min": 0,
                        "max": 2,
                        "mean": 1,
                        "p10": 0.5,
                        "p90": 1.5,
                        "stdev": 0.5,
                    },
                },
                "date_strata": {},
            },
            "holdout": {
                "metric_ranges": {
                    "rates.comma_per_1000_tokens": {
                        "min": -1,
                        "max": 1,
                        "mean": 0,
                        "p10": -0.5,
                        "p90": 0.5,
                        "stdev": 0.5,
                    }
                }
            },
        }

    def _write_json(self, name, value):
        path = Path(self.temporary_directory.name) / name
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def _write_candidate(self, text="Plain candidate words."):
        path = Path(self.temporary_directory.name) / "candidate.txt"
        path.write_text(text, encoding="utf-8")
        return path

    def _profile_with_training_range(self, feature_range):
        return {
            "schema_version": "1.0",
            "coverage": {"tokenizer": "latin-word-v1", "reduced": False},
            "training": {
                "metric_ranges": {
                    "rates.comma_per_1000_tokens": feature_range,
                },
                "date_strata": {},
            },
            "holdout": {"metric_ranges": {}},
        }

    def test_compare_has_exact_deterministic_schema_and_separate_range_fits(self):
        first = compare_candidate(self.profile, "Plain words.")
        second = compare_candidate(self.profile, "Plain words.")
        self.assertEqual(first, second)
        self.assertEqual(
            list(first),
            [
                "schema_version",
                "candidate_coverage",
                "features_evaluated",
                "features_inside_training_p10_p90",
                "features_inside_training_min_max",
                "features_inside_holdout_p10_p90",
                "features_inside_holdout_min_max",
                "deviations",
                "reminders",
            ],
        )
        self.assertEqual(first["features_evaluated"], 2)
        self.assertEqual(
            first["features_inside_training_p10_p90"],
            {"count": 1, "total": 2, "ratio": 0.5},
        )
        self.assertEqual(
            first["features_inside_training_min_max"],
            {"count": 2, "total": 2, "ratio": 1.0},
        )
        self.assertEqual(
            first["features_inside_holdout_p10_p90"],
            {"count": 1, "total": 1, "ratio": 1.0},
        )
        self.assertEqual(
            first["features_inside_holdout_min_max"],
            {"count": 1, "total": 1, "ratio": 1.0},
        )
        self.assertEqual(
            list(first["deviations"]),
            ["rates.colon_per_1000_tokens", "rates.comma_per_1000_tokens"],
        )

    def test_compare_reports_zero_variance_and_missing_holdout_explicitly(self):
        deviations = compare_candidate(self.profile, "Plain words.")["deviations"]
        colon = deviations["rates.colon_per_1000_tokens"]
        self.assertEqual(colon["candidate"], 0)
        self.assertEqual(
            colon["training"],
            {"min": 0, "max": 0, "mean": 0, "p10": 0, "p90": 0, "stdev": 0},
        )
        self.assertTrue(colon["inside_training_p10_p90"])
        self.assertTrue(colon["inside_training_min_max"])
        self.assertIsNone(colon["z_score"])
        self.assertIsNone(colon["holdout"])
        self.assertIsNone(colon["inside_holdout_p10_p90"])
        self.assertIsNone(colon["inside_holdout_min_max"])
        comma = deviations["rates.comma_per_1000_tokens"]
        self.assertEqual(comma["z_score"], -2.0)
        self.assertFalse(comma["inside_training_p10_p90"])
        self.assertTrue(comma["inside_training_min_max"])
        self.assertEqual(comma["holdout"]["p10"], -0.5)
        self.assertTrue(comma["inside_holdout_p10_p90"])
        self.assertTrue(comma["inside_holdout_min_max"])

    def test_compare_reports_required_reminders_and_reduced_candidate_warning(self):
        report = compare_candidate(self.profile, "天地天地天地")
        reminders = " ".join(report["reminders"]).casefold()
        self.assertTrue(report["candidate_coverage"]["reduced"])
        self.assertIn("semantic content", reminders)
        self.assertIn("human reading", reminders)
        self.assertIn("authorship", reminders)
        self.assertIn("identity", reminders)
        self.assertIn("personality", reminders)
        self.assertIn("universal", reminders)
        self.assertIn("permanent", reminders)
        self.assertIn("coverage is reduced", reminders)

    def test_compare_rejects_malformed_profile_structures_as_value_errors(self):
        malformed_profiles = [
            {},
            {"schema_version": "2.0"},
            {"schema_version": "1.0", "training": {}, "holdout": {}, "coverage": {}},
            {
                "schema_version": "1.0",
                "training": {"metric_ranges": []},
                "holdout": {"metric_ranges": {}},
                "coverage": {},
            },
            {
                "schema_version": "1.0",
                "training": {"metric_ranges": {"rates.x": {"min": 0}}},
                "holdout": {"metric_ranges": {}},
                "coverage": {},
            },
            {
                "schema_version": "1.0",
                "training": {
                    "metric_ranges": {
                        "rates.x": {
                            "min": 0,
                            "max": 1,
                            "mean": float("nan"),
                            "p10": 0,
                            "p90": 1,
                            "stdev": 0,
                        }
                    }
                },
                "holdout": {"metric_ranges": {}},
                "coverage": {"tokenizer": "latin-word-v1", "reduced": False},
            },
        ]
        for malformed in malformed_profiles:
            with self.subTest(profile=malformed):
                with self.assertRaises(ValueError):
                    compare_candidate(malformed, "candidate")

    def test_compare_rejects_mixed_feature_keys_as_value_error(self):
        valid_range = {
            "min": 0,
            "max": 1,
            "mean": 0.5,
            "p10": 0.1,
            "p90": 0.9,
            "stdev": 0.25,
        }
        profile = self._profile_with_training_range(valid_range)
        profile["training"]["metric_ranges"][1] = valid_range
        with self.assertRaises(ValueError):
            compare_candidate(profile, "Plain words.")

    def test_compare_rejects_all_invalid_range_invariants(self):
        invalid_ranges = {
            "boolean": {"min": True, "max": 1, "mean": 0.5, "p10": 0, "p90": 1, "stdev": 0.1},
            "negative-stdev": {"min": 0, "max": 1, "mean": 0.5, "p10": 0, "p90": 1, "stdev": -0.1},
            "inverted-min-max": {"min": 2, "max": 1, "mean": 1.5, "p10": 1.2, "p90": 1.8, "stdev": 0.1},
            "inverted-p10-p90": {"min": 0, "max": 2, "mean": 1, "p10": 1.5, "p90": 0.5, "stdev": 0.1},
            "p10-below-min": {"min": 0, "max": 2, "mean": 1, "p10": -0.1, "p90": 1.5, "stdev": 0.1},
            "p90-above-max": {"min": 0, "max": 2, "mean": 1, "p10": 0.5, "p90": 2.1, "stdev": 0.1},
            "mean-below-min": {"min": 0, "max": 2, "mean": -0.1, "p10": 0.5, "p90": 1.5, "stdev": 0.1},
            "mean-above-max": {"min": 0, "max": 2, "mean": 2.1, "p10": 0.5, "p90": 1.5, "stdev": 0.1},
        }
        for name, feature_range in invalid_ranges.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    compare_candidate(
                        self._profile_with_training_range(feature_range),
                        "Plain words.",
                    )

    def test_compare_rejects_nonfinite_derived_z_score(self):
        profile = self._profile_with_training_range(
            {
                "min": 0,
                "max": 2,
                "mean": 1,
                "p10": 0,
                "p90": 2,
                "stdev": 5e-324,
            }
        )
        with self.assertRaises(ValueError):
            compare_candidate(profile, "Plain words.")

    def test_overlap_flags_exactly_eight_normalized_tokens_without_returning_phrase(self):
        overlaps = find_phrase_overlaps(
            ["ONE two three four five six seven eight nine"],
            "zero\n one two THREE four five six seven eight end",
        )
        self.assertEqual(len(overlaps), 1)
        self.assertEqual(overlaps[0]["token_count"], 8)
        self.assertEqual(
            list(overlaps[0]),
            [
                "source_index",
                "source_start_token",
                "source_end_token",
                "candidate_start_token",
                "candidate_end_token",
                "token_count",
                "sha256",
            ],
        )
        self.assertEqual(overlaps[0]["source_start_token"], 0)
        self.assertEqual(overlaps[0]["source_end_token"], 8)
        self.assertEqual(overlaps[0]["candidate_start_token"], 1)
        self.assertEqual(overlaps[0]["candidate_end_token"], 9)
        self.assertEqual(
            overlaps[0]["sha256"],
            hashlib.sha256(b"one two three four five six seven eight").hexdigest(),
        )
        self.assertNotIn("one two three", json.dumps(overlaps))

    def test_overlap_rejects_seven_tokens_and_invalid_minimum(self):
        self.assertEqual(
            find_phrase_overlaps(
                ["one two three four five six seven"],
                "one two three four five six seven",
            ),
            [],
        )
        with self.assertRaisesRegex(ValueError, "min_tokens"):
            find_phrase_overlaps(["one"], "one", min_tokens=0)

    def test_overlap_excludes_exact_common_phrase_but_not_longer_distinctive_block(self):
        common = VOICE_METRICS.COMMON_PHRASES[0]
        self.assertGreaterEqual(len(common.split()), 8)
        self.assertEqual(find_phrase_overlaps([common], common), [])
        longer = f"distinctiveprefix {common} distinctivesuffix"
        overlaps = find_phrase_overlaps([longer], longer)
        self.assertEqual(len(overlaps), 1)
        self.assertEqual(overlaps[0]["token_count"], len(common.split()) + 2)

    def test_overlap_returns_deterministic_maximal_blocks_in_required_order(self):
        source = "aa bb cc dd ee ff gg hh gap ii jj kk ll mm nn oo pp"
        candidate = "aa bb cc dd ee ff gg hh other ii jj kk ll mm nn oo pp"
        first = find_phrase_overlaps([source], candidate)
        second = find_phrase_overlaps([source], candidate)
        self.assertEqual(first, second)
        self.assertEqual(
            [(item["candidate_start_token"], item["source_start_token"], item["token_count"]) for item in first],
            [(0, 0, 8), (9, 9, 8)],
        )
        repeated = " ".join(["repeat"] * 9)
        self.assertEqual(
            [item["token_count"] for item in find_phrase_overlaps([repeated], repeated)],
            [9],
        )

    def test_overlap_output_never_contains_source_prose(self):
        source = "secretalpha secretbeta secretgamma secretdelta secretepsilon secretzeta secreteta secrettheta"
        serialized = json.dumps(find_phrase_overlaps([source], source))
        for token in source.split():
            self.assertNotIn(token, serialized)

    def test_drift_uses_persisted_training_date_strata_and_reports_exact_changes(self):
        profile = {
            "schema_version": "1.0",
            "training": {
                "date_strata": {
                    "2024-12-31": {
                        "document_ids": ["late"],
                        "metrics": {
                            "distributions": {"sentence_length": {"mean": 12}},
                            "rates": {"comma_per_1000_tokens": 5},
                            "diversity": {"mattr": 0.5},
                        },
                    },
                    "2024-01-01": {
                        "document_ids": ["early"],
                        "metrics": {
                            "distributions": {"sentence_length": {"mean": 10}},
                            "rates": {"comma_per_1000_tokens": 0},
                            "diversity": {"mattr": 0.4},
                        },
                    },
                }
            },
            "provenance": {"source_path": "Z:/must-not-be-opened.txt"},
        }
        report = build_drift_report(profile)
        self.assertEqual(list(report), ["schema_version", "status", "date_order", "comparison", "caution"])
        self.assertEqual(report["status"], "descriptive-only")
        self.assertEqual(report["date_order"], ["2024-01-01", "2024-12-31"])
        self.assertEqual(report["comparison"]["from_date"], "2024-01-01")
        self.assertEqual(report["comparison"]["to_date"], "2024-12-31")
        self.assertEqual(
            report["comparison"]["changes"]["distributions.sentence_length.mean"],
            {"from": 10, "to": 12, "absolute_delta": 2, "relative_delta": 0.2},
        )
        self.assertIsNone(
            report["comparison"]["changes"]["rates.comma_per_1000_tokens"]["relative_delta"]
        )
        self.assertIn("topic", report["caution"].casefold())
        self.assertIn("identity", report["caution"].casefold())
        self.assertIn("psychological", report["caution"].casefold())

    def test_drift_reports_insufficient_data_for_fewer_than_two_usable_strata(self):
        profile = {
            "schema_version": "1.0",
            "training": {
                "date_strata": {
                    "2024-01-01": {
                        "document_ids": ["only"],
                        "metrics": {"distributions": {}, "rates": {}, "diversity": {}},
                    },
                    "2024-02-01": {"document_ids": [], "metrics": {}},
                }
            },
        }
        report = build_drift_report(profile)
        self.assertEqual(report["status"], "insufficient-data")
        self.assertEqual(report["date_order"], [])
        self.assertIsNone(report["comparison"])
        self.assertIn("fewer than two", report["caution"].casefold())

    def test_drift_rejects_missing_profile_structures_as_value_errors(self):
        malformed_profiles = (
            {},
            {"schema_version": "2.0"},
            {"schema_version": "1.0", "training": {}},
            {
                "schema_version": "1.0",
                "training": {
                    "date_strata": {
                        1: {"document_ids": ["one"], "metrics": {}},
                        "2024-01-01": {"document_ids": ["two"], "metrics": {}},
                    }
                },
            },
        )
        for malformed in malformed_profiles:
            with self.subTest(profile=malformed):
                with self.assertRaises(ValueError):
                    build_drift_report(malformed)

    def test_drift_rejects_mixed_nested_metric_keys_as_value_error(self):
        profile = {
            "schema_version": "1.0",
            "training": {
                "date_strata": {
                    "2024-01-01": {
                        "document_ids": ["one"],
                        "metrics": {
                            "distributions": {},
                            "rates": {1: 1, "comma_per_1000_tokens": 2},
                            "diversity": {},
                        },
                    }
                }
            },
        }
        with self.assertRaises(ValueError):
            build_drift_report(profile)

    def test_drift_rejects_nonfinite_derived_deltas(self):
        cases = {
            "absolute": (-1e308, 1e308),
            "relative": (1e-308, 1e308),
        }
        for name, (earlier, later) in cases.items():
            profile = {
                "schema_version": "1.0",
                "training": {
                    "date_strata": {
                        "2024-01-01": {
                            "document_ids": ["early"],
                            "metrics": {
                                "distributions": {},
                                "rates": {"comma_per_1000_tokens": earlier},
                                "diversity": {},
                            },
                        },
                        "2024-02-01": {
                            "document_ids": ["late"],
                            "metrics": {
                                "distributions": {},
                                "rates": {"comma_per_1000_tokens": later},
                                "diversity": {},
                            },
                        },
                    }
                },
            }
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    build_drift_report(profile)

    def test_write_profile_rejects_nonfinite_json_values(self):
        output = Path(self.temporary_directory.name) / "nonfinite.json"
        with self.assertRaises(ValueError):
            write_profile({"x": float("inf")}, output)
        self.assertFalse(output.exists())

    def test_profile_cli_returns_zero_and_writes_private_json_and_markdown(self):
        output = Path(self.temporary_directory.name) / "voice-profile.json"
        report = Path(self.temporary_directory.name) / "voice-profile.md"
        result = main(
            [
                "profile",
                "--manifest",
                str(self.manifest_path),
                "--output",
                str(output),
                "--report",
                str(report),
                "--holdout-fraction",
                "0.25",
                "--seed",
                "17",
            ]
        )
        self.assertEqual(result, 0)
        parsed = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(parsed["schema_version"], "1.0")
        self.assertEqual(parsed["corpus"]["document_count"], 3)
        report_text = report.read_text(encoding="utf-8")
        self.assertIn("provisional", report_text)
        combined = output.read_text(encoding="utf-8") + report_text
        self.assertNotIn("unique secret sentence", combined)
        self.assertNotIn(str(self.corpus_directory.resolve()), combined)
        self.assertNotIn(str(self.manifest_path.resolve()), combined)

    def test_compare_cli_returns_zero_and_writes_parseable_private_json(self):
        profile_path = self._write_json("profile.json", self.profile)
        candidate = self._write_candidate("candidate private phrase")
        output = Path(self.temporary_directory.name) / "comparison.json"
        result = main(["compare", "--profile", str(profile_path), "--input", str(candidate), "--output", str(output)])
        self.assertEqual(result, 0)
        parsed = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(parsed["schema_version"], "1.0")
        self.assertNotIn("candidate private phrase", output.read_text(encoding="utf-8"))

    def test_drift_cli_returns_zero_and_writes_parseable_json(self):
        profile = dict(self.profile)
        profile["training"] = dict(profile["training"])
        profile["training"]["date_strata"] = {
            "2024-01-01": {"document_ids": ["a"], "metrics": {"distributions": {}, "rates": {"comma_per_1000_tokens": 1}, "diversity": {}}},
            "2024-02-01": {"document_ids": ["b"], "metrics": {"distributions": {}, "rates": {"comma_per_1000_tokens": 2}, "diversity": {}}},
        }
        profile_path = self._write_json("profile.json", profile)
        output = Path(self.temporary_directory.name) / "drift.json"
        result = main(["drift", "--profile", str(profile_path), "--output", str(output)])
        self.assertEqual(result, 0)
        self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["status"], "descriptive-only")

    def test_cli_expected_input_failures_return_two_with_concise_stderr(self):
        candidate = self._write_candidate()
        malformed_json = Path(self.temporary_directory.name) / "malformed.json"
        malformed_json.write_text("{not-json", encoding="utf-8")
        missing = Path(self.temporary_directory.name) / "missing.txt"
        invalid_profile = self._write_json("invalid-profile.json", {"schema_version": "1.0"})
        output = Path(self.temporary_directory.name) / "output.json"
        cases = [
            ["compare", "--profile", str(malformed_json), "--input", str(candidate), "--output", str(output)],
            ["compare", "--profile", str(invalid_profile), "--input", str(missing), "--output", str(output)],
            ["drift", "--profile", str(invalid_profile), "--output", str(output)],
        ]
        for argv in cases:
            with self.subTest(argv=argv):
                stderr = io.StringIO()
                with redirect_stderr(stderr):
                    self.assertEqual(main(argv), 2)
                lines = stderr.getvalue().splitlines()
                self.assertEqual(len(lines), 1)
                self.assertTrue(lines[0].startswith("error: "))
                self.assertNotIn("Plain candidate words", lines[0])

    def test_profile_cli_invalid_manifest_returns_two(self):
        self.write_manifest([self.valid_row(1, authorization="")])
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            result = main(
                [
                    "profile",
                    "--manifest",
                    str(self.manifest_path),
                    "--output",
                    str(Path(self.temporary_directory.name) / "profile.json"),
                    "--report",
                    str(Path(self.temporary_directory.name) / "profile.md"),
                ]
            )
        self.assertEqual(result, 2)
        self.assertRegex(stderr.getvalue(), r"^error: .+\n$")

    def test_cli_invalid_arguments_keep_argparse_exit_two(self):
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as raised:
                main(["compare"])
        self.assertEqual(raised.exception.code, 2)

    def test_cli_does_not_swallow_unexpected_internal_exception(self):
        profile_path = self._write_json("profile.json", self.profile)
        candidate = self._write_candidate()
        output = Path(self.temporary_directory.name) / "output.json"
        with patch.object(VOICE_METRICS, "compare_candidate", side_effect=RuntimeError("boom")):
            with self.assertRaisesRegex(RuntimeError, "boom"):
                main(["compare", "--profile", str(profile_path), "--input", str(candidate), "--output", str(output)])


if __name__ == "__main__":
    unittest.main()
