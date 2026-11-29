# Catalog coverage diagnostic v0.2

First-run baseline (workflow 46204288906, 28 November 2026 local time): 18/22 searches succeeded, 17 entries had name/title leads and front-art references, four search errors, zero approved identities or artwork rights. The initial report is preserved in the original Actions artifact. The baseline uses one search per entry; v0.2 uses two, so complete-search coverage is also reported separately.

Run `python scripts/catalog_probe.py --cache catalog-response-cache.json --output catalog-probe.json`. Reuse the same cache file to retry failed calls; use a fresh cache path for a fresh snapshot. Successful responses and 404s are cached, not transient failures. The workflow uploads the report and cache for manual reuse. No cache is committed by the workflow.

The second search restricts release dates to the policy period. Up to four release candidates are enriched with label/catalog number and release-group data; up to three are checked for front artwork. Date, label and country are ranking signals, not identity proof. Search truncation, version ambiguity and source gaps remain. All identities remain pending and artwork rights unknown; archive approval is not a copyright license. A partial run produces a warning and report; no successful search returns a failing exit code. Unit tests remain independent of network availability.

Sources: [MusicBrainz API](https://musicbrainz.org/doc/MusicBrainz_API), [recording search](https://musicbrainz.org/doc/MusicBrainz_API/Search/RecordingSearch), [rate limiting](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting), [Cover Art Archive](https://musicbrainz.org/doc/Cover_Art_Archive/API).
