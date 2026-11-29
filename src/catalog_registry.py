"""Build a documentary candidate registry from a frozen catalog probe, offline."""
import argparse
import hashlib
import json
from pathlib import Path

from src.eligibility import assess


def unique_index(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        if value in result:
            raise ValueError(f"Duplicate {key}: {value}")
        result[value] = row
    return result


def build_registry(report, pilot, source_sha256):
    if report["experiment"] != pilot["experiment"]:
        raise ValueError("Experiment mismatch")
    rows = unique_index(report["entries"], "track_id")
    candidates = unique_index(pilot["candidates"], "track_id")
    if set(rows) != set(candidates):
        raise ValueError("Report does not cover the declared pilot")
    entries = []
    for track_id, candidate in candidates.items():
        row = rows[track_id]
        if any(row[k] != candidate[k] for k in ("artist", "track", "team")):
            raise ValueError(f"Pilot identity mismatch: {track_id}")
        releases = {}
        recordings = []
        for rec in unique_index(row["recordings"], "recording_mbid").values():
            if not rec["name_title_match"]:
                continue
            rid = rec["recording_mbid"]
            recordings.append({
                "recording_mbid": rid, "title": rec["title"],
                "artist_credit": rec.get("artist_credit", []),
                "length_ms": rec.get("length_ms"),
                "disambiguation": rec.get("disambiguation"),
                "source": rec["source"],
                "release_mbids": sorted({x["release_mbid"] for x in rec["releases"]}),
            })
            for observation in rec["releases"]:
                release_id = observation["release_mbid"]
                release = releases.setdefault(release_id, {
                    "release_mbid": release_id, "observations": [],
                    "recording_mbids": [], "lookup": None, "artwork": None,
                    "eligibility": None,
                })
                release["observations"].append({"recording_mbid": rid, **observation})
                if rid not in release["recording_mbids"]:
                    release["recording_mbids"].append(rid)
        for field, destination in (("release_checks", "lookup"), ("artwork_checks", "artwork")):
            for release_id, check in unique_index(row[field], "release_mbid").items():
                if release_id not in releases:
                    raise ValueError(f"Unlinked {field}: {release_id}")
                releases[release_id][destination] = dict(check)
                if destination == "artwork":
                    releases[release_id][destination]["rights_status"] = "UNKNOWN"
                    releases[release_id][destination]["display_approved"] = False
        for release_id, release in releases.items():
            lookup = release["lookup"]
            if not lookup or lookup["status"] != "OK":
                continue
            claims = []
            date = str(lookup.get("date") or "")
            if len(date) >= 4 and date[:4].isdigit():
                claims.append({"field": "release_year", "value": int(date[:4]),
                               "source": lookup["source"], "reviewed": False})
            for label in lookup.get("labels", []):
                name = label.get("name")
                if isinstance(name, str) and name.strip() and name != "[no label]":
                    claims.append({"field": "release_label", "value": name,
                                   "source": lookup["source"], "reviewed": False})
            # Evaluate only one specific release. Never combine dates/labels across editions.
            proposed = {**candidate, "release_id": release_id, "claims": claims}
            release["eligibility"] = assess(proposed, pilot["policies"][candidate["team"]])
        entries.append({
            "track_id": track_id, "artist": candidate["artist"],
            "track": candidate["track"], "team": candidate["team"],
            "identity_status": "PENDING", "work_id": None,
            "selected_recording_mbid": None, "original_release_mbid": None,
            "digital_edition_id": None, "search_status": row["search_status"],
            "searches": row.get("searches", []),
            "recording_candidates": recordings,
            "release_candidates": list(releases.values()),
            "prior_claims": {"release_id": candidate.get("release_id"),
                             "claims": candidate.get("claims", [])},
        })
    return {
        "schema_version": "0.1", "experiment": pilot["experiment"],
        "source": {"report_sha256": source_sha256,
                   "queried_at": report.get("queried_at"),
                   "probe_schema_version": report["schema_version"]},
        "summary": {
            "entries": len(entries),
            "entries_with_recording_leads": sum(bool(e["recording_candidates"]) for e in entries),
            "recording_candidate_links": sum(len(e["recording_candidates"]) for e in entries),
            "release_candidate_links": sum(len(e["release_candidates"]) for e in entries),
            "release_eligibility_assessments": sum(
                r["eligibility"] is not None for e in entries for r in e["release_candidates"]),
            "entries_with_front_art_references": sum(
                any((r["artwork"] or {}).get("front_references") for r in e["release_candidates"])
                for e in entries),
            "resolved_identities": 0, "approved_artwork": 0,
        },
        "entries": entries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--pilot", type=Path, default=Path("experiments/rlw-002-eligibility.json"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--sha256", help="Optional expected SHA-256 of the exact probe bytes")
    args = parser.parse_args()
    raw = args.report.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if args.sha256 and digest != args.sha256.lower():
        parser.error("Probe digest mismatch")
    registry = build_registry(json.loads(raw), json.loads(args.pilot.read_bytes()), digest)
    args.output.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(registry["summary"], indent=2))


if __name__ == "__main__":
    main()
