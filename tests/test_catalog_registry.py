import copy
import unittest

from src.catalog_registry import build_registry


def fixture():
    candidate = {"track_id": "t1", "artist": "Artist", "track": "Song", "team": "BR",
                 "release_id": "prior", "claims": []}
    pilot = {"experiment": "test", "candidates": [candidate], "policies": {
        "BR": {"id": "p", "years": [1971, 1973], "allowed_labels": ["Philips"],
               "label_scope_complete": False}}}
    row = {k: candidate[k] for k in ("track_id", "artist", "track", "team")}
    row.update(search_status="PARTIAL", recordings=[
        {"recording_mbid": "rec-1", "title": "Song", "source": "https://example.org/rec-1",
         "name_title_match": True, "releases": [
            {"release_mbid": "rel-1", "date": "1971", "title": "Album"},
            {"release_mbid": "rel-2", "date": "1983", "title": "Collection"}]},
        {"recording_mbid": "rec-2", "title": "Song", "source": "https://example.org/rec-2",
         "name_title_match": True, "releases": [
            {"release_mbid": "rel-1", "date": "1972", "title": "Album"}]},
    ], release_checks=[
        {"release_mbid": "rel-1", "status": "OK", "date": "1971",
         "source": "https://example.org/rel-1", "labels": [{"name": "Philips"}]},
        {"release_mbid": "rel-2", "status": "OK", "date": "1983",
         "source": "https://example.org/rel-2", "labels": [{"name": "Other"}]},
    ], artwork_checks=[{"release_mbid": "rel-1", "status": "OK",
        "front_references": [{"url": "https://example.org/art", "archive_approved": True}]}])
    return {"experiment": "test", "schema_version": "0.2", "entries": [row]}, pilot


class RegistryTests(unittest.TestCase):
    def test_ambiguous_recordings_and_disagreeing_dates_are_retained(self):
        report, pilot = fixture()
        entry = build_registry(report, pilot, "hash")["entries"][0]
        self.assertEqual(entry["identity_status"], "PENDING")
        self.assertIsNone(entry["selected_recording_mbid"])
        self.assertIsNone(entry["original_release_mbid"])
        self.assertIsNone(entry["digital_edition_id"])
        self.assertEqual(len(entry["recording_candidates"]), 2)
        release = entry["release_candidates"][0]
        self.assertEqual(release["recording_mbids"], ["rec-1", "rec-2"])
        self.assertEqual([x["date"] for x in release["observations"]], ["1971", "1972"])

    def test_assessment_keeps_editions_separate_and_unreviewed(self):
        report, pilot = fixture()
        first, second = build_registry(report, pilot, "hash")["entries"][0]["release_candidates"]
        self.assertEqual(first["eligibility"]["checks"]["release_year"]["status"], "PASS")
        self.assertEqual(second["eligibility"]["checks"]["release_year"]["status"], "FAIL")
        self.assertEqual(first["eligibility"]["verdict"], "PENDING")
        self.assertEqual(second["eligibility"]["verdict"], "PENDING")
        self.assertEqual(first["eligibility"]["checks"]["same_recording"]["status"], "MISSING")
        self.assertFalse(first["artwork"]["display_approved"])
        self.assertEqual(first["artwork"]["rights_status"], "UNKNOWN")

    def test_identity_mismatch_is_rejected(self):
        report, pilot = fixture()
        report["entries"][0]["artist"] = "Someone else"
        with self.assertRaises(ValueError):
            build_registry(report, pilot, "hash")

    def test_duplicate_track_is_rejected(self):
        report, pilot = fixture()
        report["entries"].append(copy.deepcopy(report["entries"][0]))
        with self.assertRaises(ValueError):
            build_registry(report, pilot, "hash")

    def test_unlinked_artwork_is_rejected(self):
        report, pilot = fixture()
        report["entries"][0]["artwork_checks"][0]["release_mbid"] = "unknown"
        with self.assertRaises(ValueError):
            build_registry(report, pilot, "hash")

    def test_no_mutation_and_repeatability(self):
        report, pilot = fixture()
        original = copy.deepcopy((report, pilot))
        self.assertEqual(build_registry(report, pilot, "hash"),
                         build_registry(report, pilot, "hash"))
        self.assertEqual((report, pilot), original)


if __name__ == "__main__":
    unittest.main()
