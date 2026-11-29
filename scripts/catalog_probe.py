"""Bounded metadata and artwork availability probe; no identity approval."""
import argparse
import json
import re
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

UA = "RecordLabelWars/0.1 (https://github.com/GabsDevX/record-label-wars)"
MB = "https://musicbrainz.org/ws/2/"
CAA = "https://coverartarchive.org/release/"
ALIASES = {"Jorge Ben Jor": ["Jorge Ben"]}
MAX_RELEASES = 3

def normalize(value):
    return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize(
        "NFKD", value.casefold()).encode("ascii", "ignore").decode()))

def query_title(title):
    return re.sub(r"\s+-\s+(Ao Vivo|Single Version|\d{4} Remaster)$",
                  "", title, flags=re.I)

def quoted(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'

class Client:
    def __init__(self):
        self.cache = {}

    def get(self, url):
        if url in self.cache:
            return self.cache[url]
        for attempt in range(2):
            time.sleep(1.2)
            try:
                request = Request(url, headers={"User-Agent": UA,
                                                "Accept": "application/json"})
                with urlopen(request, timeout=15) as response:
                    result = {"status": "OK", "data": json.load(response)}
                break
            except HTTPError as exc:
                result = {"status": "NOT_FOUND" if exc.code == 404 else "ERROR",
                          "error": f"HTTP {exc.code}"}
                if exc.code not in (429, 502, 503, 504):
                    break
                # Stop on explicit throttling rather than trying to bypass it.
                if exc.code == 429 or exc.headers.get("Retry-After"):
                    break
            except (URLError, TimeoutError, ValueError) as exc:
                result = {"status": "ERROR", "error": type(exc).__name__}
            if attempt == 0:
                time.sleep(3)
        self.cache[url] = result
        return result

def artist_matches(recording, names):
    wanted = {normalize(name) for name in names}
    return any(normalize(name) in wanted
               for credit in recording.get("artist-credit", [])
               if isinstance(credit, dict)
               for name in (credit.get("name", ""),
                            credit.get("artist", {}).get("name", "")))

def release_priority(release, team):
    year = str(release.get("date", ""))[:4]
    return (not (year.isdigit() and 1971 <= int(year) <= 1973),
            release.get("country") != team, release.get("date") or "9999",
            release.get("id", ""))

def probe(candidate, client):
    names = [candidate["artist"], *ALIASES.get(candidate["artist"], [])]
    title = query_title(candidate["track"])
    query = "recording:" + quoted(title) + " AND (" + " OR ".join(
        "artist:" + quoted(name) for name in names) + ")"
    url = MB + "recording?" + urlencode({"query": query, "fmt": "json", "limit": 10})
    result = client.get(url)
    row = {key: candidate[key] for key in ("track_id", "artist", "track", "team")}
    row.update(search_url=url, search_status=result["status"], review_status="PENDING",
               recordings=[], artwork_checks=[])
    if result["status"] != "OK":
        row["error"] = result.get("error")
        return row
    data = result["data"]
    row["reported_search_count"] = data.get("count")
    releases = {}
    for recording in data.get("recordings", []):
        rid = recording.get("id")
        exact = (normalize(recording.get("title", "")) == normalize(title)
                 and artist_matches(recording, names))
        item = {"recording_mbid": rid, "title": recording.get("title"),
                "source": f"https://musicbrainz.org/recording/{rid}",
                "name_title_match": exact, "releases": []}
        for release in recording.get("releases", []):
            release_id = release.get("id")
            if not release_id:
                continue
            ref = {"release_mbid": release_id, "title": release.get("title"),
                   "date": release.get("date"), "country": release.get("country"),
                   "source": f"https://musicbrainz.org/release/{release_id}"}
            item["releases"].append(ref)
            if exact:
                releases[release_id] = release
        row["recordings"].append(item)
    # A name/title match is only a lead, not proof of recording version.
    row["matched_release_count"] = len(releases)
    team = "BR" if candidate["team"] == "BR" else "US"
    for release in sorted(releases.values(), key=lambda x: release_priority(x, team))[:MAX_RELEASES]:
        release_id = release["id"]
        url = CAA + release_id
        answer = client.get(url)
        check = {"release_mbid": release_id, "source": url,
                 "status": answer["status"], "rights_status": "UNKNOWN",
                 "front_references": []}
        if answer["status"] == "OK":
            for image in answer["data"].get("images", []):
                if image.get("front"):
                    check["front_references"].append({
                        "image_id": image.get("id"),
                        "url": image.get("thumbnails", {}).get("250") or image.get("image"),
                        "archive_approved": image.get("approved")})
        else:
            check["error"] = answer.get("error")
        row["artwork_checks"].append(check)
    return row

def summarize(rows):
    return {
        "entries": len(rows),
        "successful_searches": sum(r["search_status"] == "OK" for r in rows),
        "entries_with_name_title_match": sum(any(x["name_title_match"] for x in r["recordings"]) for r in rows),
        "entries_with_multiple_name_title_matches": sum(sum(x["name_title_match"] for x in r["recordings"]) > 1 for r in rows),
        "entries_with_reported_front_art": sum(any(x["front_references"] for x in r["artwork_checks"]) for r in rows),
        "entries_with_artwork_errors": sum(any(x["status"] == "ERROR" for x in r["artwork_checks"]) for r in rows),
        "historical_identities_approved": 0,
        "artwork_rights_approved": 0,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="experiments/rlw-002-eligibility.json")
    parser.add_argument("--output", default="catalog-probe.json")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    client = Client()
    rows = []
    for candidate in data["candidates"]:
        row = probe(candidate, client)
        rows.append(row)
        print(candidate["track_id"], row["search_status"],
              "leads:", sum(x["name_title_match"] for x in row["recordings"]),
              "front:", any(x["front_references"] for x in row["artwork_checks"]), flush=True)
    summary = summarize(rows)
    report = {"schema_version": "0.1", "experiment": data["experiment"],
              "queried_at": datetime.now(timezone.utc).isoformat(),
              "method": "First 10 recording search results, up to 3 release artwork checks per entry; not exhaustive.",
              "sources": ["https://musicbrainz.org/doc/MusicBrainz_API",
                          "https://musicbrainz.org/doc/About/Data_License",
                          "https://musicbrainz.org/doc/Cover_Art_Archive/API"],
              "summary": summary, "entries": rows}
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if summary["successful_searches"] == len(rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
