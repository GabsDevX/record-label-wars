import unittest
from scripts.catalog_probe import probe, query_title, summarize, MB

class FakeClient:
    def get(self, url):
        if url.startswith(MB):
            return {"status": "OK", "data": {"count": 1, "recordings": [{
                "id": "recording-1", "title": "Vapor Barato",
                "artist-credit": [{"name": "Gal Costa"}],
                "releases": [{"id": "release-1", "date": "1971", "country": "BR"}]
            }]}}
        return {"status": "OK", "data": {"images": [
            {"id": 1, "front": True, "approved": True,
             "thumbnails": {"250": "https://example.org/front.jpg"}},
            {"id": 2, "front": False}
        ]}}

class CatalogProbeTests(unittest.TestCase):
    def test_version_suffix_is_only_removed_for_search(self):
        self.assertEqual(query_title("Vapor Barato - Ao Vivo"), "Vapor Barato")

    def test_availability_does_not_approve_identity_or_rights(self):
        row = probe({"track_id": "test", "artist": "Gal Costa",
                     "track": "Vapor Barato - Ao Vivo", "team": "BR"}, FakeClient())
        self.assertEqual(row["track"], "Vapor Barato - Ao Vivo")
        self.assertEqual(row["review_status"], "PENDING")
        self.assertEqual(row["artwork_checks"][0]["rights_status"], "UNKNOWN")
        self.assertEqual(len(row["artwork_checks"][0]["front_references"]), 1)
        self.assertEqual(summarize([row])["historical_identities_approved"], 0)

    def test_network_failure_is_not_absence(self):
        class FailedClient:
            def get(self, url):
                return {"status": "ERROR", "error": "HTTP 503"}
        row = probe({"track_id": "test", "artist": "Gal Costa",
                     "track": "Vapor Barato", "team": "BR"}, FailedClient())
        self.assertEqual(row["search_status"], "ERROR")
        self.assertEqual(summarize([row])["successful_searches"], 0)

if __name__ == "__main__":
    unittest.main()
