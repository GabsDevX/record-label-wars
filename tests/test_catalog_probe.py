import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from scripts.catalog_probe import Client
from scripts.catalog_probe import (
    probe, query_title, summarize, normalize, release_priority, retry_delay, MB, CAA
)

CANDIDATE = {"track_id": "test", "artist": "Gal Costa",
             "track": "Vapor Barato - Ao Vivo", "team": "BR"}
POLICY = {"years": [1971, 1973], "allowed_labels": ["Philips"]}

class FakeClient:
    def get(self, url):
        if url.startswith(MB + "recording?"):
            return {"status": "OK", "data": {"count": 1, "recordings": [{
                "id": "recording-1", "title": "Vapor Barato",
                "artist-credit": [{"name": "Gal Costa"}],
                "releases": [{"id": "release-1", "date": "1971", "country": "BR"}]
            }]}}
        if url.startswith(MB + "release/"):
            return {"status": "OK", "data": {"date": "1971", "country": "BR",
                "label-info": [{"label": {"name": "Philips"}, "catalog-number": "123"}],
                "release-group": {"primary-type": "Album"}}}
        if url.startswith(CAA):
            return {"status": "OK", "data": {"images": [
                {"id": 1, "front": True, "approved": True,
                 "thumbnails": {"250": "https://example.org/front.jpg"}},
                {"id": 2, "front": False}
            ]}}
        raise AssertionError(url)

class CatalogProbeTests(unittest.TestCase):
    def test_version_suffix_is_only_removed_for_search(self):
        self.assertEqual(query_title(CANDIDATE["track"]), "Vapor Barato")

    def test_apostrophe_regression(self):
        self.assertEqual(normalize("Knockin’ on Heaven’s Door"),
                         normalize("Knockin' on Heaven's Door"))

    def test_availability_does_not_approve_identity_or_rights(self):
        row = probe(CANDIDATE, FakeClient(), POLICY)
        self.assertEqual(row["track"], CANDIDATE["track"])
        self.assertEqual(row["review_status"], "PENDING")
        self.assertEqual(row["artwork_checks"][0]["rights_status"], "UNKNOWN")
        self.assertEqual(len(row["artwork_checks"][0]["front_references"]), 1)
        self.assertEqual(summarize([row])["historical_identities_approved"], 0)
        self.assertEqual(summarize([row])["entries_with_period_front_art"], 1)
        self.assertEqual(row["release_checks"][0]["labels"][0]["name"], "Philips")
        self.assertEqual(len(row["recordings"]), 1)

    def test_network_failure_is_not_absence(self):
        class FailedClient:
            def get(self, url):
                return {"status": "ERROR", "error": "HTTP 503"}
        row = probe(CANDIDATE, FailedClient(), POLICY)
        self.assertEqual(row["search_status"], "ERROR")
        self.assertEqual(summarize([row])["successful_searches"], 0)

    def test_partial_search_is_preserved(self):
        class PartialClient(FakeClient):
            def get(self, url):
                if "date%3A" in url:
                    return {"status": "ERROR", "error": "HTTP 503"}
                return super().get(url)
        row = probe(CANDIDATE, PartialClient(), POLICY)
        self.assertEqual(row["search_status"], "PARTIAL")
        self.assertEqual(summarize([row])["successful_searches"], 1)

    def test_period_then_label_priority(self):
        good = {"date": "1972", "country": "BR", "labels": [{"name": "Philips"}]}
        later = {"date": "1983", "country": "BR", "labels": [{"name": "Philips"}]}
        other = {"date": "1972", "country": "BR", "labels": [{"name": "Other"}]}
        key = lambda x: release_priority(x, "BR", POLICY["years"], POLICY["allowed_labels"])
        self.assertLess(key(good), key(later))
        self.assertLess(key(good), key(other))

    def test_retry_after_numeric(self):
        self.assertEqual(retry_delay("15", 0), 15)
        self.assertEqual(retry_delay(None, 2), 20)

    @patch("scripts.catalog_probe.time.sleep")
    @patch("scripts.catalog_probe.time.monotonic", return_value=100)
    @patch("scripts.catalog_probe.urlopen")
    def test_long_retry_after_is_deferred_not_retried_immediately(self, open_url, clock, sleep):
        url = MB + "recording?test"
        open_url.side_effect = HTTPError(url, 503, "busy", {"Retry-After": "600"}, None)
        client = Client()
        first = client.get(url)
        second = client.get(MB + "recording?another")
        self.assertEqual(first["retry_after_seconds"], 600)
        self.assertEqual(second["error"], "HOST_COOLDOWN")
        self.assertEqual(open_url.call_count, 1)
        self.assertEqual(client.deferred_calls, 1)

    @patch("scripts.catalog_probe.time.sleep")
    @patch("scripts.catalog_probe.time.monotonic", return_value=100)
    @patch("scripts.catalog_probe.urlopen")
    def test_expired_cooldown_does_not_block_next_request(self, open_url, clock, sleep):
        client = Client()
        client.cooldowns["musicbrainz.org"] = 99
        url = MB + "recording?test"
        open_url.side_effect = HTTPError(url, 404, "missing", {}, None)
        self.assertEqual(client.get(url)["status"], "NOT_FOUND")
        self.assertEqual(open_url.call_count, 1)

if __name__ == "__main__":
    unittest.main()
