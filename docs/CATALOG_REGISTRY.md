# Catalog identity registry — experimental v0.1

The registry converts a frozen v0.2 probe report into one identity record per pilot entry. It retains all name/title-matched recording candidates and the release observations that connect them, including disagreements. Detailed release lookups and artwork references attach to their exact release identifiers. Work identity, selected recording, original release and digital edition remain unresolved; no automatic choice is made.

The eligibility adapter evaluates each successful release lookup separately using Demo 01, with unreviewed release-year and label claims. It does not infer original-release status or correspondence with the streamed edition. Earlier claims remain separate until their proposed release identity is reconciled. Artwork availability never grants display permission.

```bash
python -m src.catalog_registry --report catalog-probe.json --sha256 8ea7efacdc86d62789bae339079fd47cf55cac24775aa8e0a864e3403411aa8c --output catalog-registry.json
python -m unittest discover -s tests -v
```

The initial reproducibility run uses the frozen report from [46207085982](https://github.com/GabsDevX/record-label-wars/actions/runs/46207085982), verified by its SHA-256. No new API calls or image downloads occur. The source artifact has finite retention; the maintainer should preserve the source and generated snapshot for long-term reproduction. The registry workflow supports explicit source run ID and digest. A branch-specific automatic restore is present for the initial development run only and should be removed before merging. No site changes or historical approvals are implied.
